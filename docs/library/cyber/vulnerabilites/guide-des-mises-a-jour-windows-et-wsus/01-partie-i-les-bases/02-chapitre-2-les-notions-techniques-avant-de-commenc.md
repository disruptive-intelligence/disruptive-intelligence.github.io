---
title: Chapitre 2 — Les notions techniques avant de commencer
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie I — Les bases
  - index.md
---

> 🧱 **Les bases**
>
> - Ce chapitre rassemble le vocabulaire que tous les suivants utilisent : réseau, domaine, services, registre, PowerShell.
> - Il se lit une fois en entier si le sujet est nouveau, ou se consulte au besoin : chaque section est indépendante.

Gérer des mises à jour Windows demande un peu de tout : du réseau, parce que les correctifs voyagent ; de l'Active Directory, parce que les réglages sont distribués par le domaine ; du système, parce que l'installation se passe au cœur de Windows ; un peu de base de données et de serveur web, parce que WSUS est fait des deux. Aucun de ces sujets n'a besoin d'être maîtrisé à fond. Il faut seulement savoir ce que désigne chaque mot, et à quoi il sert ici.

## 2.1 Client, serveur, et le chemin entre les deux

Un **serveur** est une machine qui rend un service ; un **client** est une machine qui le demande. Le même ordinateur peut être les deux : un WSUS est un serveur pour les postes de l'entreprise, et un client de Microsoft quand il va chercher son catalogue. Un poste de travail, un serveur de fichiers et un contrôleur de domaine sont tous des clients du point de vue de WSUS, puisqu'ils viennent tous lui demander des mises à jour. C'est pourquoi le guide parle souvent de « machine » plutôt que de « poste ».

Pour se joindre, deux machines ont besoin de trois choses.

La première est une **adresse IP**, le numéro qui identifie la machine sur le réseau. Personne ne la retient, alors on utilise un **nom**, que le service **DNS** traduit en adresse. Quand un poste « ne trouve pas son WSUS », la première question est donc : le nom du serveur se traduit-il correctement ? On distingue le nom court (`wsus`) du nom complet, ou **FQDN** (*Fully Qualified Domain Name*, `wsus.orian.local`). La différence compte dès qu'on passe en HTTPS, car le certificat est établi pour un nom précis.

La deuxième est un **port**. Une même adresse IP peut héberger plusieurs services, et le port dit auquel on s'adresse, comme un numéro d'appartement dans un immeuble. WSUS écoute sur le port **8530** en HTTP et **8531** en HTTPS. Une URL comme `http://wsus.orian.local:8530` contient les trois informations : le protocole, le nom, le port.

La troisième est un **chemin autorisé**. Entre les deux machines se trouvent des **pare-feu**, sur le réseau et dans Windows lui-même, qui laissent passer certains ports et bloquent les autres. Beaucoup d'entreprises ajoutent un **proxy**, un intermédiaire obligé pour sortir vers Internet : le WSUS doit alors savoir le traverser pour joindre Microsoft.

```powershell
# Les trois vérifications, dans l'ordre
Resolve-DnsName wsus.orian.local                 # le nom se traduit-il ?
Test-NetConnection wsus.orian.local -Port 8530   # le port répond-il ?
netsh winhttp show proxy                         # un proxy est-il configuré pour le système ?
```


`TcpTestSucceeded : True` signifie que le chemin réseau est ouvert. Cela ne prouve pas que le service fonctionne bien, seulement qu'il écoute.

> 💡 **Exemple — Pourquoi ne pas se contenter de `ping`**
>
> `ping` teste un autre protocole (ICMP), souvent bloqué par les pare-feu. Un serveur qui ne répond pas au ping peut très bien servir ses mises à jour, et un serveur qui y répond peut avoir son port 8530 fermé. `Test-NetConnection` avec `-Port` pose la bonne question.

## 2.2 HTTP, HTTPS et certificat

**HTTP** est le protocole du web : le client envoie une requête, le serveur répond avec un **code**. WSUS l'utilise pour tout, si bien que beaucoup de ses erreurs sont des erreurs HTTP déguisées. Quatre codes suffisent pour commencer :

| Code | Sens | Ce que cela donne avec WSUS |
|---|---|---|
| **200** | tout va bien | le client a reçu sa réponse |
| **401 / 403** | accès refusé | droits, ou proxy qui exige une authentification |
| **404** | introuvable | un fichier de mise à jour manque sur le serveur |
| **503** | service indisponible | le moteur web de WSUS est arrêté ou saturé (Ch.16) |

**HTTPS** est le même protocole, chiffré par **TLS**. Il apporte deux garanties : personne ne lit ni ne modifie l'échange en route, et le client sait qu'il parle au bon serveur. Cette seconde garantie repose sur un **certificat** : une carte d'identité numérique du serveur, signée par une **autorité de certification** à laquelle le client fait confiance. En entreprise, cette autorité est souvent interne. Le cours [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) détaille le mécanisme ; ici, il suffit de retenir qu'un certificat porte un nom, une date de fin et une signature, et que les trois peuvent provoquer une panne.

La **signature numérique** sert aussi à autre chose : chaque paquet de mise à jour est signé par Microsoft. Windows vérifie cette signature avant d'installer, ce qui explique qu'un fichier modifié en route soit refusé.

## 2.3 Le domaine Active Directory et les GPO

Dans une entreprise, les machines ne sont pas configurées une par une. Elles sont rattachées à un **domaine Active Directory**, un annuaire central qui connaît les utilisateurs, les ordinateurs et les règles. Les serveurs qui portent cet annuaire sont les **contrôleurs de domaine**.

Dans l'annuaire, les ordinateurs sont rangés dans des **unités d'organisation** (OU), des dossiers qui suivent la structure de l'entreprise : une OU pour les postes de Lyon, une pour ceux de Nantes, une pour les serveurs. On attache ensuite à ces dossiers des **stratégies de groupe**, ou **GPO** (*Group Policy Objects*) : des paquets de réglages que chaque ordinateur de l'OU applique tout seul. C'est par une GPO qu'un poste apprend l'adresse de son WSUS, son groupe et ses horaires d'installation.

Une GPO n'agit pas à la seconde. Les ordinateurs relisent leurs stratégies au démarrage, puis environ toutes les 90 minutes, avec un décalage aléatoire. Une GPO modifiée à 10 h peut donc n'être appliquée partout qu'à midi, et seulement le lendemain sur un poste éteint. `gpupdate /force` demande une relecture immédiate, et `gpresult` montre ce qui a réellement été reçu.

Quand plusieurs GPO fixent le même réglage, elles s'appliquent dans un ordre : stratégie locale, site, domaine, puis OU de la plus haute à la plus basse. **La dernière appliquée l'emporte.** Une machine déplacée dans une autre OU change donc de comportement sans que personne ait touché à la GPO, ce qui explique bien des « ce poste ne se met plus à jour ».

> ⚠️ **Piège — Les contrôleurs de domaine sont rangés à part**
>
> Les contrôleurs de domaine vivent dans une OU qui leur est propre, *Domain Controllers*, et ils doivent y rester. Une GPO de mises à jour attachée à l'OU « Serveurs » ne les atteint donc pas. C'est ainsi qu'on découvre, parfois après des mois, que les machines les plus sensibles du parc ne reçoivent plus rien.

## 2.4 Services, SYSTEM et élévation

Un **service Windows** est un programme qui tourne en arrière-plan, sans fenêtre et sans utilisateur connecté. Windows Update en est un (`wuauserv`), WSUS en est un autre (`WsusService`). Un service a un **état** (en cours, arrêté) et un **mode de démarrage** (automatique, manuel, désactivé). « Manuel » ne veut pas dire « en panne » : `wuauserv` est lancé à la demande, et le trouver arrêté sur un poste au repos est normal. « Désactivé », en revanche, empêche tout.

Les services s'exécutent sous un compte. Beaucoup utilisent **SYSTEM**, le compte de la machine elle-même, plus puissant qu'un administrateur sur les composants du système. L'agent Windows Update tourne sous SYSTEM, et c'est ce qui rend la chaîne de mise à jour si sensible : celui qui la contrôle exécute du code avec les droits les plus élevés (Ch.19).

Un administrateur, lui, travaille par défaut avec des droits réduits. Pour agir sur le système, il doit ouvrir une console **en tant qu'administrateur** (élévation). La moitié des « Accès refusé » d'un débutant vient de là.

```powershell
# L'état et le mode de démarrage des services de mise à jour
Get-Service wuauserv, UsoSvc, BITS, CryptSvc, TrustedInstaller | Format-Table Name, Status, StartType

# Suis-je dans une console élevée ?
([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
```


## 2.5 Le registre et les journaux

Le **registre** est la base de réglages de Windows. Il se lit comme une arborescence de dossiers, les **clés**, qui contiennent des **valeurs**. Deux racines servent dans ce guide, toutes deux sous `HKLM` (*HKEY_LOCAL_MACHINE*, les réglages de la machine) :

- `HKLM\SOFTWARE\Policies\…` : ce que les **stratégies** ont écrit. Une valeur présente ici vient d'une GPO et s'impose à l'utilisateur ;
- `HKLM\SOFTWARE\Microsoft\…` : ce que Windows écrit pour **lui-même**, comme sa version ou un redémarrage en attente.

Cette séparation a une conséquence pratique : on **lit** la clé *Policies* pour comprendre ce qu'une machine a reçu, mais on ne la modifie pas à la main sur un poste du domaine, car la GPO réécrira sa valeur au prochain passage.

Les **journaux d'événements** (`eventvwr.msc`) enregistrent ce qui s'est passé. Chaque événement a une date, une **source**, un **identifiant** numérique et un niveau. Retenir quelques identifiants fait gagner un temps considérable : 19 pour une installation réussie, 20 pour un échec. À côté de ces journaux, Windows écrit des **fichiers texte** beaucoup plus bavards, comme `CBS.log`, qu'on ouvre seulement quand l'événement n'explique pas tout (Ch.10).

## 2.6 PowerShell, juste ce qu'il faut

**PowerShell** est la ligne de commande d'administration de Windows. Ses commandes, les **cmdlets**, suivent toutes le modèle *verbe-nom* : `Get-Service` lit, `Set-Service` modifie, `Restart-Service` redémarre. Cette régularité permet une règle de prudence simple : **une commande en `Get-` ne modifie rien**. On peut l'essayer sans risque.

Les commandes s'enchaînent avec le caractère `|`, qui passe le résultat de l'une à la suivante. Trois maillons reviennent sans cesse :

```powershell
Get-Service |                                   # prends tous les services
  Where-Object Status -eq 'Running' |           # garde ceux qui tournent
  Select-Object Name, StartType |               # ne montre que deux colonnes
  Export-Csv C:\Temp\services.csv -NoTypeInformation   # écris le résultat dans un fichier
```


Dans les exemples, `$_` désigne « l'élément en cours », une ligne qui commence par `#` est un commentaire, et ce qui figure entre chevrons (`<serveur>`) est à remplacer. L'**interrogation à distance** se fait avec `Invoke-Command -ComputerName <machine> { … }`, qui exécute le bloc sur une autre machine et rapporte le résultat, à condition que l'administration à distance (WinRM) y soit autorisée.

> ⚠️ **Piège — Deux PowerShell sur la même machine**
>
> Windows contient **Windows PowerShell 5.1** (`powershell.exe`) ; **PowerShell 7** (`pwsh.exe`) s'installe à côté. Le module d'administration de WSUS, `UpdateServices`, est fait pour la version **5.1**. Si `Get-WsusServer` se comporte étrangement ou renvoie des objets sans leurs méthodes, vérifier la version avec `$PSVersionTable.PSVersion`.

## 2.7 Une base de données et un site web

WSUS est composé de deux briques génériques qu'on retrouve partout en entreprise.

**IIS** (*Internet Information Services*) est le serveur web de Microsoft. Il héberge des **sites**, et chaque site s'exécute dans un **pool d'applications**, un processus séparé avec ses propres limites de mémoire. Si un pool dépasse sa limite ou échoue trop souvent, IIS l'arrête, et le site répond 503. WSUS a son site (*WSUS Administration*) et son pool (*WsusPool*).

**SQL Server** est la base de données de Microsoft : des informations rangées en **tables**, interrogées dans un langage, **SQL**. WSUS y garde tout ce qu'il sait : catalogue, groupes, approbations, états. Il peut utiliser un vrai SQL Server ou **WID** (*Windows Internal Database*), une version gratuite, locale et sans interface. Une base s'entretient : ses **index**, qui accélèrent les recherches comme l'index d'un livre, se fragmentent avec le temps, et il faut les reconstruire régulièrement.

## 2.8 Machines physiques, machines virtuelles, images

Une grande partie des serveurs sont des **machines virtuelles** (VM) : des ordinateurs simulés, plusieurs par machine physique. Elles offrent un filet de sécurité précieux avant une mise à jour, l'**instantané** (*snapshot* ou *checkpoint*), qui fige l'état du disque et permet d'y revenir. Ce n'est pas une sauvegarde : l'instantané vit sur le même stockage que la machine, et un instantané oublié finit par le remplir.

Les postes, eux, sont rarement installés à la main. On prépare une **image** de référence (*master*) que l'on copie sur chaque machine. Cette image doit être « généralisée » avec l'outil **Sysprep**, qui efface les identifiants uniques. Quand cette étape est oubliée, des dizaines de postes portent la même identité, et WSUS n'en voit plus qu'un (Ch.13).

Enfin, au-dessous de Windows, la carte mère possède son propre logiciel, le **firmware** (UEFI, l'ancien BIOS). C'est lui qui démarre la machine et vérifie, avec **Secure Boot**, que le chargeur de Windows est bien signé. Il se met à jour lui aussi, par un canal différent (Ch.23).

> 🧵 **Fil rouge — Mardi 6 janvier 2026**
>
> Deuxième jour d'Inès. Karim ne lui montre pas WSUS, il lui donne une feuille blanche : « Dessine le chemin d'un correctif, de Microsoft jusqu'au poste de l'accueil. » Elle trace un trait. Karim ajoute dessus, un par un, tout ce qui peut le couper : le proxy, le pare-feu, le DNS, IIS, la base, la GPO, le service, l'espace disque, le redémarrage. « Neuf endroits. Quand quelqu'un te dira *ça ne marche pas*, tu prendras cette feuille et tu avanceras dans l'ordre. » La feuille est toujours accrochée au-dessus de son bureau.

> 📌 **À retenir**
>
> - Un nom (DNS), un port (8530/8531), un chemin ouvert (pare-feu, proxy) : les trois premières vérifications.
> - Une GPO écrit sous `HKLM\SOFTWARE\Policies` ; on la lit sur le poste, on la modifie dans le domaine.
> - `wuauserv` arrêté au repos est normal ; désactivé, non.
> - Une commande `Get-` ne modifie rien.
> - Un instantané n'est pas une sauvegarde.

---
