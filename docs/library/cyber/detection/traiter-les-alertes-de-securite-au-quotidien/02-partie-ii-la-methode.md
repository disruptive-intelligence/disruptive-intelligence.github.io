---
title: Partie II — La méthode
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

Une méthode unique pour toutes les alertes. Les procédures des parties IV à VI ne font que l'appliquer.


## Chapitre 6 — Le triage en quatre questions

### L'arbre de décision

```mermaid
flowchart TD
    A["Alerte reçue<br/>dix champs relevés"] --> B{"1. La détection<br/>est-elle réelle ?"}
    B -- "Non, prouvé" --> FP["Faux positif<br/>corriger la détection"]
    B -- "Oui ou doute" --> C{"2. Y a-t-il eu<br/>exécution ?"}
    C -- "Non, prouvé" --> D["Supprimer, trouver l'origine,<br/>chercher ailleurs, clore"]
    C -- "Oui ou doute" --> E{"3. Est-ce encore<br/>actif ?"}
    E -- "Oui ou doute" --> F["Isoler la machine<br/>bloquer le compte"]
    E -- "Non" --> G{"4. Est-ce présent<br/>ailleurs ?"}
    F --> G
    G -- "Non" --> H["Enquêter, nettoyer<br/>ou réinstaller"]
    G -- "Oui, ou serveur,<br/>ou compte à privilèges" --> I["Escalader :<br/>incident"]
```


### Comment répondre à chaque question

| Question | Preuve recherchée | Où |
|---|---|---|
| **Réelle ?** | Signature, réputation, emplacement, contexte | Chapitres 5 et 14 |
| **Exécutée ?** | Un processus porte ce nom ou ce hash ; le fichier a un enfant, une connexion, une trace d'exécution | EDR, événement 4688, Sysmon 1, Prefetch |
| **Active ?** | Processus vivant, connexion en cours, persistance, alerte qui se répète | EDR, chapitre 9 |
| **Ailleurs ?** | Même hash, même domaine, même expéditeur, même compte | Chapitre 10 |

La deuxième question est **la plus importante**. Entre « le fichier est passé » et « le fichier a tourné », la charge de travail n'a rien à voir.

### Se fixer une limite de temps

- **Premier avis en 10 à 15 minutes** : réelle ou non, exécutée ou non.
- Au-delà de **30 minutes sans réponse** à la question de l'exécution : traiter comme une exécution, demander de l'aide.
- Les fiches réflexes du CERT-FR vont dans ce sens. Pour un vol d'identifiants, elles demandent une qualification en 30 minutes, une heure au maximum. Des réponses approximatives sont acceptées, « je ne sais pas » aussi.[^c6-rfxinfo]

[^c6-rfxinfo]: CERT-FR, fiches réflexes *Infostealer*, 11 décembre 2026 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-001/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-002/)


## Chapitre 7 — Gravité et isolement

### Évaluer la gravité

La gravité vient de l'**impact possible**, pas de la couleur affichée par la console.

| Niveau | Situation | Exemple | Délai |
|---|---|---|---|
| **Courant** | Bloqué, non exécuté, un poste standard | Trojan bloqué dans `Downloads` | Dans la journée |
| **Mineur** | Exécution contenue, un poste, un compte standard | PUA exécuté, mot de passe saisi puis changé | Dans l'heure |
| **Majeur** | Exécution confirmée, plusieurs postes, serveur, ou compte à privilèges | Porte dérobée active, C2 | Immédiat, escalade |
| **Crise** | L'activité est menacée | Chiffrement en cours, contrôleur de domaine touché | Immédiat, direction |

Quatre facteurs font monter d'un cran :

- la machine est un **serveur**, un **contrôleur de domaine** ou un poste d'administration ;
- le compte a des **privilèges** ou accès à des données sensibles ;
- **plusieurs machines** montrent la même chose ;
- l'alerte survient **en dehors des heures** de travail de l'utilisateur.

### Isoler ou ne pas isoler ?

| Isoler tout de suite | Vérifier d'abord |
|---|---|
| Exécution confirmée d'un malware | Fichier bloqué sans exécution |
| Connexion vers un C2 | Détection dans le cache du navigateur |
| Chiffrement ou suppression en masse | PUA, barre d'outils, publicité |
| Outil d'attaquant (vol de mots de passe, tunnel) | Outil d'administration, administrateur joignable |
| Protection désactivée sans explication | Serveur critique : appeler le responsable dans la minute |

**Dans le doute, sur un poste utilisateur : isoler.** Une heure d'arrêt coûte moins qu'une propagation. Sur un **serveur de production**, la décision se prend à deux, avec le responsable du service.

### Comment isoler

Par ordre de préférence :

1. **Isolation par l'EDR** : la machine est coupée du réseau, mais reste joignable depuis la console. L'enquête continue.
2. **Port du commutateur ou VLAN de quarantaine**, ou règle de pare-feu.
3. **Câble débranché et Wi-Fi coupé.** Penser aux deux, et au partage de connexion du téléphone.

Garder la machine **allumée** : la mémoire contient des preuves. Le CERT-FR recommande de figer : mise en pause pour une machine virtuelle, veille prolongée pour une machine physique. L'extinction vient en dernier recours.[^c7-rfxsys]

!!! warning "Piège de l'isolation Defender"
    Un appareil placé derrière un VPN en tunnel complet ou un proxy PAC peut devenir injoignable, même pour la console. Microsoft prévoit une isolation sélective pour ces cas.[^c7-mdeiso]

### Isoler aussi le compte

Isoler le poste ne coupe pas les sessions cloud de l'utilisateur. Si un mot de passe ou un cookie a pu partir :

1. **révoquer les sessions** ;
2. **réinitialiser le mot de passe**, depuis un poste sain ;
3. **contrôler la MFA** : méthodes et appareils enregistrés.

[^c7-rfxsys]: CERT-FR, fiches réflexes *Compromission système*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-005/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-006/)
[^c7-mdeiso]: Microsoft, [Take response actions on a device in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts)


## Chapitre 8 — Garder les preuves avant de nettoyer

### Collecter du plus fragile au plus durable

| Ordre | Élément | Disparaît quand |
|---|---|---|
| 1 | Mémoire, processus, connexions | Extinction, redémarrage |
| 2 | Cache DNS, sessions ouvertes | Quelques minutes ou heures |
| 3 | Fichier suspect | Nettoyage par l'antivirus |
| 4 | Journaux Windows | Quand le journal est plein : parfois quelques heures |
| 5 | Prefetch, registre, historique du navigateur | Réinstallation |

### Le minimum à garder

- [ ] Capture ou export de l'alerte complète
- [ ] Hash, chemin, nom et taille du fichier
- [ ] Arbre de processus (capture de l'EDR)
- [ ] Journaux exportés : Security, System, PowerShell, Defender, Sysmon s'il existe
- [ ] Mail d'origine au format `.eml` ou `.msg`
- [ ] Heure de chaque action réalisée, et par qui

La plupart des EDR savent faire l'essentiel en un clic. Le **paquet d'investigation** de Defender for Endpoint contient programmes au démarrage, connexions, processus, tâches planifiées, services, sessions SMB, fichiers Prefetch et journal Security.[^c8-mdeiso]

Sans EDR, exporter les journaux à la main (console administrateur) :

```powershell
$dst = "C:\Collecte\$env:COMPUTERNAME"; New-Item -ItemType Directory -Force $dst | Out-Null
wevtutil epl Security   "$dst\Security.evtx"
wevtutil epl System     "$dst\System.evtx"
wevtutil epl "Microsoft-Windows-PowerShell/Operational"       "$dst\PowerShell.evtx"
wevtutil epl "Microsoft-Windows-Windows Defender/Operational" "$dst\Defender.evtx"
Get-FileHash "$dst\*.evtx" | Export-Csv "$dst\empreintes.csv" -NoTypeInformation
```


### La main courante

Une ligne par action : **heure, auteur, action, résultat**. Elle se tient hors de la machine et du système compromis.[^c8-rfxsys]

```text
09:42  C.  Alerte EDR reçue, poste PC-042
09:47  C.  Isolation demandée, confirmée 09:48
09:55  C.  Appel de l'utilisateur : clé USB trouvée à l'accueil, branchée vers 09:35
10:05  C.  Hash recherché sur le parc : aucune autre machine
```


### Ce qu'il ne faut pas faire

- **Redémarrer** pour voir si le problème disparaît.
- Se connecter en **session interactive** (locale ou RDP) avec un compte d'administrateur de domaine : ses identifiants resteraient en mémoire, à portée de l'attaquant. Passer par l'EDR, puis par un compte administrateur **local**.[^c8-rfxsys]
- **Lancer un nettoyeur** avant d'avoir relevé les traces.
- **Double-cliquer** sur le fichier « pour voir ».
- **Restaurer** un fichier de la quarantaine sur un poste connecté.

[^c8-mdeiso]: Microsoft, [Take response actions on a device in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts)
[^c8-rfxsys]: CERT-FR, fiches réflexes *Compromission système*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-005/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-006/)


## Chapitre 9 — Enquêter sur le poste

Tout se joue autour du **T0**, l'heure de l'alerte : on regarde **15 minutes avant** pour trouver l'origine, **15 minutes après** pour trouver les conséquences.

### Avec l'EDR : six étapes

1. **Remonter l'arbre** : qui a lancé le processus, jusqu'à l'action humaine.
2. **Descendre l'arbre** : quels enfants, quelles commandes.
3. **Fichiers** écrits par ces processus.
4. **Connexions** ouvertes : domaines, IP, volumes.
5. **Persistance** créée : registre, tâches, services.
6. **Comptes** utilisés : ouverture de session, élévation, accès à d'autres machines.

### Sans EDR : les mêmes étapes en PowerShell

**1. Les processus, avec parent et ligne de commande**

```powershell
$p = Get-CimInstance Win32_Process
$p | Select-Object CreationDate, ProcessId, ParentProcessId, Name,
  @{n='Parent';e={ $id=$_.ParentProcessId; ($p | Where-Object ProcessId -eq $id).Name }},
  CommandLine | Sort-Object CreationDate -Descending | Out-GridView
```


**2. Les processus déjà terminés** (journal Security, événement 4688, si l'audit est activé)

```powershell
$T0 = Get-Date '2026-12-29 09:40'
Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4688
  StartTime=$T0.AddMinutes(-15); EndTime=$T0.AddMinutes(15) } |
  Select-Object TimeCreated, Message | Out-GridView
```


Journal : `C:\Windows\System32\winevt\Logs\Security.evtx`. La ligne de commande n'y figure que si la stratégie « Inclure la ligne de commande » est active. Avec Sysmon, utiliser l'événement 1 : [Sysmon et ETW](../../../it/windows/sysmon-et-etw/index.md).

**3. Les connexions et leur processus**

```powershell
Get-NetTCPConnection -State Established |
  Select-Object RemoteAddress, RemotePort, OwningProcess,
  @{n='Processus';e={ (Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue).Path }} |
  Sort-Object Processus
Get-DnsClientCache | Select-Object Entry, Data
```


**4. Les fichiers créés autour du T0**

```powershell
$T0 = Get-Date '2026-12-29 09:40'
Get-ChildItem C:\Users, C:\ProgramData -Recurse -File -Force -ErrorAction SilentlyContinue |
  Where-Object { $_.CreationTime -gt $T0.AddMinutes(-15) -and $_.CreationTime -lt $T0.AddMinutes(15) } |
  Select-Object CreationTime, Length, FullName | Sort-Object CreationTime
```


**5. La persistance**

```powershell
Get-ItemProperty 'HKLM:\Software\Microsoft\Windows\CurrentVersion\Run',
                 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -ErrorAction SilentlyContinue
Get-ScheduledTask | Where-Object { $_.TaskPath -notlike '\Microsoft\*' } |
  Select-Object TaskName, State, @{n='Action';e={ "$($_.Actions.Execute) $($_.Actions.Arguments)" }}
Get-CimInstance Win32_Service | Where-Object { $_.PathName -notmatch 'Windows\\System32' } |
  Select-Object Name, State, PathName
Get-CimInstance -Namespace root\subscription -ClassName __EventFilter
```


**Autoruns**, de Sysinternals, montre tout cela dans une seule fenêtre et masque les entrées signées Microsoft.[^c9-autoruns]

**6. Les ouvertures de session** : événements 4624 et 4625, voir [Analyse des journaux d'événements Windows (Event Logs)](../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md).

!!! note "HKCU, c'est l'utilisateur qui lance la commande"
    Dans une console ouverte avec un autre compte, `HKCU` montre **le registre de l'administrateur**, pas celui de la victime. Passer par `Registry::HKEY_USERS\<SID>\…`. Le SID s'obtient avec `Get-CimInstance Win32_UserProfile | Select-Object LocalPath, SID`.

### Prouver l'exécution

| Trace | Où | Ce qu'elle prouve |
|---|---|---|
| Processus dans l'EDR, 4688, Sysmon 1 | Console, journaux | Exécution, avec l'heure |
| **Prefetch** | `C:\Windows\Prefetch\NOM.EXE-XXXXXXXX.pf` | Exécution. Souvent désactivé sur un serveur |
| **BAM** | `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\<SID>` | Exécution, avec l'utilisateur |
| **Amcache** | `C:\Windows\AppCompat\Programs\Amcache.hve` | Présence du fichier, pas toujours l'exécution |

```powershell
Get-ChildItem C:\Windows\Prefetch -Filter '*FACTURE*' | Select-Object Name, CreationTime, LastWriteTime
```


L'absence de trace n'est pas une preuve d'absence. Écrire « **aucune trace d'exécution trouvée** dans telle source », pas « non exécuté ».

[^c9-autoruns]: Microsoft Sysinternals, [Autoruns](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns)


## Chapitre 10 — Élargir au parc

Une alerte traitée sur un seul poste est à moitié traitée. Il faut chercher **la même chose ailleurs**, sur 30 jours si les données le permettent.

### Quoi chercher

| Élément trouvé | Recherche |
|---|---|
| Hash | Même fichier, autres machines |
| Nom et chemin | Variantes dont le hash a changé |
| Domaine, IP, URL | Autres postes qui l'ont contacté |
| Expéditeur, objet du mail | Autres destinataires |
| Ligne de commande | Même technique, autres comptes |
| Compte | Autres machines où il s'est connecté |

### Dans Defender XDR (KQL)

```kusto
// Un fichier sur tout le parc
DeviceFileEvents
| where Timestamp > ago(30d) and SHA256 == "<hash>"
| summarize Premier=min(Timestamp), Dernier=max(Timestamp), Chemins=make_set(FolderPath, 10) by DeviceName
```


```kusto
// Qui a contacté ce domaine, et avec quel programme ?
DeviceNetworkEvents
| where Timestamp > ago(30d) and RemoteUrl has "domaine-suspect.example"
| summarize Nb=count(), Premier=min(Timestamp) by DeviceName, InitiatingProcessFileName, InitiatingProcessAccountName
```


```kusto
// Qui a reçu ce mail ?
EmailEvents
| where Timestamp > ago(30d) and SenderFromAddress == "expediteur@domaine.example"
| project Timestamp, RecipientEmailAddress, Subject, DeliveryAction, DeliveryLocation
```


### Dans Splunk (SPL)

Les noms d'index et de champs dépendent de l'installation.

```text
index=proxy url="*domaine-suspect.example*" earliest=-30d
| stats count min(_time) as premier by user, src_ip
| convert ctime(premier)

index=wineventlog EventCode=4688 New_Process_Name="*\\powershell.exe" earliest=-7d
| search Process_Command_Line="* -enc*"
| table _time host Account_Name Creator_Process_Name Process_Command_Line
```


### Sans EDR ni SIEM

- **Console antivirus** : filtrer par nom de menace ou par hash, sur 30 jours.
- **Proxy, DNS, pare-feu** : chercher le domaine et l'IP.
- **Messagerie** : suivi des messages par expéditeur et objet.
- **PowerShell à distance**, sur une liste de machines autorisées :

```powershell
Invoke-Command -ComputerName (Get-Content .\postes.txt) -ErrorAction SilentlyContinue -ScriptBlock {
  Get-ChildItem C:\Users\*\Downloads -Filter 'facture*.zip' -ErrorAction SilentlyContinue |
    Get-FileHash } | Select-Object PSComputerName, Hash, Path
```


### Bloquer ce qui a été trouvé

| Élément | Où bloquer | Durée de vie utile |
|---|---|---|
| Hash | EDR, antivirus | Courte |
| URL, domaine | Proxy, DNS, protection réseau de l'EDR | Quelques jours à semaines |
| IP | Pare-feu | Prudence : une IP de CDN sert des milliers de sites |
| Expéditeur, domaine d'envoi | Messagerie | Courte, sauf domaine dédié à l'attaque |

Ne **jamais** bloquer un hébergeur ou un service entier (stockage cloud, CDN) sans vérifier qui l'utilise.


## Chapitre 11 — Nettoyer, réinstaller, clore

### Nettoyer ou réinstaller ?

| Situation | Décision |
|---|---|
| Fichier bloqué, aucune exécution | Supprimer, analyse complète, clore |
| PUA ou publiciel exécuté | Désinstaller, nettoyer navigateur et persistance |
| Malware exécuté, chaîne **entièrement** comprise | Réinstallation conseillée, nettoyage acceptable s'il est prouvé |
| Infostealer, porte dérobée, exécution avec droits administrateur | **Réinstaller**, et traiter les comptes |
| Rançongiciel, plusieurs machines | Ne rien réinstaller avant l'accord de l'équipe de réponse |

Un poste réinstallé coûte une demi-journée. Un poste mal nettoyé coûte un incident. **La réinstallation vient après la collecte des preuves**, jamais avant.

### Cinq vérifications avant de clore

1. [ ] L'**origine** est connue : mail, site, clé, partage, compte.
2. [ ] L'**exécution** est tranchée, preuve à l'appui.
3. [ ] La **persistance** a été recherchée.
4. [ ] Le **parc** a été interrogé : autres machines, autres destinataires.
5. [ ] Les **comptes** exposés sont traités.

Si une case reste vide, le ticket le dit. Prévoir un contrôle : l'alerte est-elle revenue **48 heures** plus tard ?

### Corriger un faux positif sans ouvrir une brèche

Une exclusion mal faite est une porte ouverte, et les attaquants cherchent ces portes. Microsoft le rappelle : chaque exclusion réduit la protection.[^c11-mdefp]

| Préférer | Éviter |
|---|---|
| Signaler le fichier à l'éditeur | Exclure un dossier entier (`C:\Temp\`, `C:\Users\`) |
| Autoriser **un hash** ou un éditeur signé | Exclure une extension (`.exe`, `.ps1`) |
| Limiter à un groupe de machines | Exclure un outil (`powershell.exe`) |
| Fixer une date de fin et un responsable | Une exclusion permanente sans nom |
| Tenir un registre, relu tous les trimestres | « On l'a mise en 2019, on ne sait plus pourquoi » |

[^c11-mdefp]: Microsoft, [Address false positives/negatives in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/defender-endpoint-false-positives-negatives)


## Chapitre 12 — Utilisateur, ticket, escalade

### Appeler l'utilisateur

Appeler plutôt qu'écrire : si la boîte est compromise, l'attaquant lit la réponse. Utiliser un numéro de l'annuaire, pas celui du message.

**Le ton compte plus que la question.** Un utilisateur qui craint une sanction cache le détail qui manque.

| Dire | Éviter |
|---|---|
| « Merci, ça nous aide beaucoup. » | « Pourquoi avez-vous cliqué ? » |
| « Racontez-moi ce que vous faisiez vers 9 h 35. » | « Vous avez lancé un virus ? » |
| « Qu'est-ce qui s'est affiché ensuite ? » | « Vous êtes sûr de ne rien avoir fait ? » |

Les huit questions utiles :

1. Que faisiez-vous juste avant ?
2. D'où venait le fichier, le lien, la clé ?
3. L'avez-vous ouvert ? Combien de fois ?
4. Qu'est-ce qui s'est affiché ?
5. Avez-vous saisi un mot de passe, un code, validé une notification ?
6. Avez-vous collé quelque chose dans une fenêtre, ou rappelé un numéro ?
7. L'avez-vous transmis à quelqu'un, ouvert sur un autre appareil ?
8. Ce mot de passe sert-il ailleurs ?

Puis donner la consigne : **ne pas éteindre, ne rien supprimer, ne plus toucher au poste**.

!!! note "Rester dans le cadre"
    L'enquête porte sur l'alerte, pas sur la personne. Se limiter aux éléments utiles, suivre la charte informatique, et ne pas ouvrir de fichiers identifiés comme personnels sans l'avis du responsable compétent.

### Un bon ticket

```text
TITRE      Trojan bloqué au téléchargement, PC-042, non exécuté
VERDICT    Vrai positif, contenu
RÉSUMÉ     Le 29/12 à 09:40, l'antivirus a mis en quarantaine facture.zip,
           téléchargé depuis un faux portail. Aucune trace d'exécution.
FAITS      Fichier, chemin, SHA-256, URL d'origine, utilisateur
VÉRIFIÉ    EDR : aucun processus enfant. Prefetch : rien. Parc : 1 machine sur 30 jours.
ACTIONS    Fichier supprimé, domaine bloqué au proxy, analyse complète sans résultat
RESTE      Rien / ou : contrôle prévu le 31/12
```


Séparer **les faits** (« le fichier a été téléchargé à 09:39 ») des **hypothèses** (« probablement via une publicité »).

### Quand escalader

Escalader **sans attendre d'avoir tout compris** si :

- un **serveur**, un **contrôleur de domaine** ou un **compte à privilèges** est touché ;
- **plusieurs machines** montrent le même comportement ;
- une **connexion vers un C2** ou une prise de contrôle à distance est confirmée ;
- des données ont pu **sortir** ;
- il y a **chiffrement** ou suppression en masse ;
- une **protection a été désactivée** sans explication ;
- l'enquête dépasse **une heure** sans réponse claire.

Un message d'escalade tient en cinq lignes : **ce qui se passe, depuis quand, sur quoi, ce qui est déjà fait, ce qu'on demande**.

Si des données personnelles sont concernées, prévenir aussi le **délégué à la protection des données** : la notification à la CNIL doit partir dans les 72 heures lorsqu'elle est requise.[^c12-cnil] La suite relève du cours [Réponse à incident](../reponse-a-incident/index.md).

[^c12-cnil]: CNIL, [Notifier une violation de données personnelles](https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles)

---
