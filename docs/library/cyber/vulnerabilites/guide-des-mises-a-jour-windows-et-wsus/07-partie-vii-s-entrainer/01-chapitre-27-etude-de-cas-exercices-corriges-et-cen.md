---
title: Chapitre 27 — Étude de cas, exercices corrigés et cent premiers jours
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie VII — S'entraîner
  - index.md
---

> 🧱 **Les bases**
>
> - Les exercices se font avec le guide ouvert : le but est de savoir **où chercher et dans quel ordre**, pas de réciter.
> - Un **laboratoire** (*lab*) est un petit réseau de machines virtuelles sans enjeu, que l'on peut casser et remettre à zéro.

Lire suffit pour comprendre ; il faut faire pour retenir. Ce chapitre propose d'abord un cycle complet raconté pas à pas, puis des situations à résoudre, un laboratoire à monter chez soi, et un plan pour les premiers mois dans une équipe.

## 27.1 Un cycle complet : décembre 2026

Le mois de décembre 2026 rassemble presque tout ce que le guide a présenté. Les dates, les KB et les CVE sont réelles ; les décisions sont celles d'une équipe comme celle d'ORIAN.

**Mardi 8, 19 h 30. La publication.** Plus de mille CVE d'un coup. Personne ne les lit. On applique le filtre du Ch.7 : lesquelles sont exploitées ? Deux : Exchange Server, corrigée dès le 6, et Azure API Management, un service cloud. *Question : avons-nous un Exchange sur site ?* Non. Aucune urgence ce soir. Priorité **P2**, cycle normal.

**Mercredi 9. Le statut change.** Microsoft révise l'avis d'une faille de **.NET Framework** corrigée la veille, CVE-2026-142748 : il dispose désormais de preuves d'exploitation. Le KEV l'ajoute le même jour[^w27-net]. Le correctif n'a pas changé, **c'est l'information qui a changé**. Composant présent sur toutes les machines, exécution de code à distance, exploitation confirmée : la qualification est à refaire. Les serveurs qui exposent une application .NET passent en **P0**, le reste en **P1**. Les cumulatives .NET, prévues en pilote ce mercredi, partent en production dès le vendredi 11 au lieu du 16.

**Jeudi 10. Un hors calendrier.** Microsoft corrige une faille d'IIS, exploitée et publique. Les postes n'ont pas IIS. Les serveurs web, si, **et les WSUS aussi**. On traite d'abord les serveurs exposés, dans la nuit du 11 au 12, WSUS compris. Les postes attendent leur tour normal.

**Vendredi 11. Une régression.** Nouvelle cumulative pour les postes, qui répare les appels Bluetooth cassés le 8. Puisque les postes n'ont encore rien reçu, il n'y a rien à refaire : le pilote partira directement avec cette version. C'est l'avantage du décalage J+8.

**Lundi 14.** Correctif réservé aux machines en hotpatch. Seuls les postes déjà passés au cloud sont concernés (Ch.26).

**Mercredi 16. Le pilote, et un second changement de statut.** La cumulative du 11 part sur le pilote. Le même jour, Microsoft signale l'exploitation d'une autre faille du 8, dans **HTTP.sys**, le composant réseau sur lequel repose IIS. Elle est corrigée par les cumulatives déjà installées sur les serveurs web. *Il n'y a rien à faire, mais il faut le vérifier et l'écrire.*

**Mercredi 23. La production**, à l'avant-veille de Noël, avec une équipe réduite. Le CAB l'avait arbitré en novembre : les postes, oui ; les serveurs critiques, le 5 janvier, avec une analyse de risque écrite.

**Mercredi 30. Le bilan.** Conformité, écarts, une amélioration. Celle du mois s'impose : **relire chaque matin, pendant huit jours, les avis révisés**, pas seulement les nouveaux.

> 💡 **Exemple — Ce que ce mois enseigne**
>
> Une équipe qui n'aurait lu les avis que le mardi soir aurait classé la faille .NET en P2 et l'aurait oubliée. **La qualification n'est pas un acte unique**, c'est un état à maintenir. Le script du Ch.7, lancé chaque matin, signale ces changements en une minute.

## 27.2 Exercices

Chercher la réponse avant d'ouvrir la correction.

**Exercice 1 — Lire une machine.** Un poste renvoie : `ProductName : Windows 10 Pro`, `DisplayVersion : 24H2`, `CurrentBuild : 26100`, `UBR : 1742`. Le collègue qui vous l'envoie écrit : « encore un Windows 10 à remplacer, mais il est à jour ». Que répondez-vous ?

<details markdown="1"><summary>Correction</summary>

Deux erreurs. C'est un **Windows 11** : le build 26100 est supérieur à 22000, et `ProductName` est trompeur (Ch.3). Et il n'est **pas** à jour : 26100.1742 est un niveau de l'automne 2024, soit plus de deux ans de retard. Enfin, 24H2 en édition **Pro** n'est plus corrigée depuis le 13 octobre 2026 (Ch.4). La réponse : pas de remplacement de matériel, mais une mise à niveau vers 26H2 par enablement package après avoir installé la cumulative récente, et une enquête sur les deux ans de silence.

</details>

**Exercice 2 — Compter les jours.** Une procédure dit : « le pilote est approuvé le troisième mercredi du mois ». Est-ce équivalent à J+8 ? Vérifier avec les mois de juillet 2026 et de décembre 2026.

<details markdown="1"><summary>Correction</summary>

Pas toujours. En décembre 2026, le Patch Tuesday est le 8 et le troisième mercredi le 16 : c'est bien J+8. En juillet 2026, le mois commence un mercredi : le Patch Tuesday est le 14, mais le troisième mercredi est le **15**, soit J+1. Le pilote partirait sept jours trop tôt, sans que personne ne s'en aperçoive (Ch.6).

</details>

**Exercice 3 — Qualifier.** Trois failles le même mardi : (a) CVSS 9.8, exécution de code dans un service de téléphonie Windows jamais activé chez vous, non exploitée ; (b) CVSS 7.8, élévation de privilèges locale dans le noyau, *Exploited: Yes* ; (c) CVSS 7.5, déni de service sur le DNS, non exploitée, vos contrôleurs de domaine font DNS. Dans quel ordre ?

<details markdown="1"><summary>Correction</summary>

**(b)** d'abord, en **P1** : exploitée, présente partout, et c'est l'étape qui suit une première intrusion ; P0 si une campagne vise votre secteur ou si des serveurs partagés par de nombreux utilisateurs sont touchés. **(c)** ensuite, en **P2** avec attention : composant critique, mais non exploité et accessible seulement en interne. **(a)** en dernier, **P2** : la cumulative la corrigera avec le reste, l'urgence est nulle puisque le service est absent. La note la plus haute arrive en dernière position (Ch.7).

</details>

**Exercice 4 — Le poste qui ne reçoit rien.** Le poste PC-042 n'a rien installé depuis deux mois. `WUServer` est correct, `Test-NetConnection` sur 8531 réussit, la console le montre dans *Ordinateurs non attribués*. Quelle est la cause la plus probable, et comment la confirmer en une commande ?

<details markdown="1"><summary>Correction</summary>

Le poste dialogue avec WSUS, mais il n'est dans aucun groupe approuvé. Confirmer avec `Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate' | Select-Object TargetGroup, TargetGroupEnabled`. Soit la valeur est absente (la GPO de ciblage ne s'applique pas à cette OU), soit le nom ne correspond pas exactement à un groupe existant (Ch.15).

</details>

**Exercice 5 — Lundi matin.** 300 postes du site de Nantes échouent avec `0x80244022` depuis 7 h. Les autres sites vont bien. Que regardez-vous, dans quel ordre, et que ne faites-vous **pas** ?

<details markdown="1"><summary>Correction</summary>

Le code correspond à une erreur HTTP **503** : le serveur répond, mais son service est indisponible. Un seul site est touché, donc c'est son réplica. Dans l'ordre : état du pool `WsusPool` (`Get-WebAppPoolState`), journal *Système* du serveur (arrêt pour dépassement de mémoire ?), redémarrage du pool, puis la cause de fond : réglages IIS et entretien de la base (Ch.16). On ne touche à **aucun poste** : 300 machines n'ont pas eu la même panne au même instant.

</details>

**Exercice 6 — L'échec d'installation.** Événement 20, code `0x800f0831`. `CBS.log` contient : *Store corruption, manifest missing for package: Package_for_RollupFix…26100.4349…*. Quelle est la prochaine action ?

<details markdown="1"><summary>Correction</summary>

Il manque au magasin des éléments de la cumulative **26100.4349**. Trouver la KB correspondante dans l'historique des versions, la télécharger dans le catalogue pour la bonne architecture, l'installer, puis relancer la mise à jour du mois. Si cela échoue, `DISM /RestoreHealth` avec une source du même build (Ch.10 et Ch.11). Supprimer `SoftwareDistribution` n'apporterait rien : le problème est dans le magasin, pas dans le cache.

</details>

**Exercice 7 — Le rapport trop beau.** Votre prédécesseur annonçait 99,2 % de conformité. Vous trouvez 3 400 postes dans l'annuaire, 2 910 dans WSUS, dont 180 sans rapport depuis plus de 14 jours. Que vaut réellement le chiffre ?

<details markdown="1"><summary>Correction</summary>

Les 99,2 % portent sur les 2 910 machines connues, y compris 180 dont l'état est périmé. On ne peut affirmer quelque chose que pour 2 730 machines, soit **80 % du parc**. Au mieux, environ 2 708 postes sont conformes de façon vérifiée (99,2 % de 2 730), donc **près de 80 %** des 3 400. Présenter les deux nombres : la couverture (86 % vus par WSUS), puis la conformité sur les machines vues. Et commencer par chercher les 490 absents (Ch.24).

</details>

**Exercice 8 — La demande du directeur.** « Désactivez les redémarrages automatiques, un client a vu mon écran s'éteindre en pleine réunion. » Que proposez-vous ?

<details markdown="1"><summary>Correction</summary>

Ne pas désactiver : un correctif sans redémarrage ne protège pas (Ch.8). Chercher d'abord ce qui s'est passé : échéance dépassée ? Trois avertissements ignorés ? Puis agir sur la cause : notification plus précoce, grâce de deux jours, conseil de choisir son horaire. Pour quelques fonctions exposées, un groupe avec une échéance plus longue est acceptable **s'il est écrit, limité et suivi**. Et proposer un essai de hotpatch, qui réduit réellement les redémarrages (Ch.26).

</details>

## 27.3 Monter son laboratoire

Une machine avec 16 Go de mémoire, 150 Go libres et Hyper-V (inclus dans Windows 11 Pro et Entreprise) ou VirtualBox suffit. Microsoft fournit des **versions d'évaluation** gratuites de Windows Server (180 jours) et de Windows 11 Entreprise (90 jours).

| Machine | Rôle | Mémoire |
|---|---|---|
| **SRV-WSUS** | Windows Server 2025, rôle WSUS sur WID | 6 à 8 Go |
| **PC-PILOTE** | Windows 11 Entreprise | 4 Go |
| **PC-PROD** | Windows 11 Entreprise | 4 Go |
| **DC** (facultatif) | contrôleur de domaine, pour les GPO | 2 à 4 Go |

Sans domaine, les stratégies se règlent dans `gpedit.msc` sur chaque poste. Ajouter le contrôleur dans un second temps évite d'apprendre deux sujets à la fois.

Un parcours en huit séances d'une à deux heures :

1. Installer WSUS, `postinstall`, contrôles (Ch.14).
2. Choisir quatre produits, synchroniser, explorer la base.
3. Raccorder un poste, vérifier son groupe (Ch.15).
4. Approuver Edge, suivre chaque étape jusqu'à l'événement 19.
5. Approuver la cumulative au pilote ; relever l'UBR **avant et après** ; provoquer un redémarrage en attente.
6. Désinstaller la cumulative, puis la remettre (Ch.11).
7. Dérouler un vrai cycle, du Patch Tuesday à J+22, avec bilan écrit.
8. Casser et réparer : la liste ci-dessous.

**Six pannes à provoquer**, sur une machine dont on a pris un instantané. Noter le symptôme **avant** de réparer : c'est lui qu'on reconnaîtra plus tard.

| Panne à provoquer | Symptôme attendu |
|---|---|
| arrêter `WsusPool` | `0x80244022` sur le poste, console en erreur |
| bloquer le port dans le pare-feu du serveur | `0x80072EE2` ou `0x80072EFD` |
| faute de frappe dans `TargetGroup` | poste dans « non attribués », aucune erreur |
| copier le `SusClientId` d'un poste sur l'autre | une seule machine dans la console, au nom changeant |
| approuver pour le mauvais groupe | rien ne se passe, aucune erreur |
| supprimer un fichier de WsusContent | échec de téléchargement (404), réparé par `wsusutil reset` |

Quatre de ces six pannes ne produisent **aucun message explicite**. C'est la leçon principale du laboratoire.

## 27.4 Les cent premiers jours

Un ordre de marche pour qui rejoint une équipe ou reprend le sujet. Il se résume en une règle : **observer, puis mesurer, puis changer**.

**Jours 1 à 30 : comprendre.**

- Dessiner l'architecture : serveurs WSUS, hiérarchie, bases, GPO, groupes.
- Suivre un cycle entier **sans rien modifier**, en notant chaque geste et sa raison.
- Rencontrer l'exploitation, le support, la sécurité et deux métiers. Une question suffit : « qu'est-ce qui vous gêne dans les mises à jour ? »
- Lire la politique, les dérogations en cours, les trois derniers bilans.
- Demander des droits **de lecture** d'abord.

**Jours 31 à 60 : mesurer.**

- Établir la couverture : annuaire, WSUS, inventaire, et les écarts.
- Dresser la carte des canaux et des responsables (Ch.23), le tableau des fins de support (Ch.4).
- Vérifier la santé de WSUS : date du dernier nettoyage, remplacées non refusées, espace disque, sauvegarde, version du système hôte.
- Conduire un cycle **avec** quelqu'un, puis un cycle seul, relu.

**Jours 61 à 100 : améliorer.**

- Choisir **une** amélioration visible et peu risquée : les redémarrages en attente, ou les machines muettes.
- Écrire ou corriger la procédure d'urgence, et la **jouer à blanc**.
- Automatiser le rapport mensuel.
- Présenter un bilan d'une page : ce qui va, ce qui inquiète, ce qui est proposé.

> ⚠️ **Piège — Réparer la première semaine**
>
> Une approbation étrange, un groupe sans logique, une GPO en double : il y a presque toujours une histoire derrière. Demander « pourquoi est-ce ainsi ? » avant de corriger. La moitié du temps, c'est un oubli. L'autre moitié, c'est ce qui empêche une application de tomber.

## 27.5 Vérifier ses acquis

Le guide a rempli son rôle si l'on sait répondre, sans l'ouvrir, à ces dix questions :

1. Que signifie 26200.10248, et comment le lire sur une machine ?
2. Pourquoi une machine « 100 % conforme » peut-elle être dangereuse ?
3. Quelle différence entre une préversion, un Patch Tuesday et un hors calendrier ?
4. Qui décide qu'une mise à jour est applicable : WSUS ou le client ?
5. Où regarder en premier quand une installation échoue ?
6. Quand le redémarrage devient-il forcé ?
7. Que se passe-t-il si l'on refuse une mise à jour déjà installée ?
8. Pourquoi nettoyer WSUS, et dans quel ordre sur une hiérarchie ?
9. Quels logiciels de votre parc WSUS ne voit-il pas ?
10. Comment prouver, à une date donnée, qu'une faille précise est corrigée partout ?

La dernière est la plus difficile, et c'est la seule que posera un auditeur. La réponse tient en une chaîne : CVE → KB → build minimal → UBR relevé sur **chaque** machine de l'inventaire → liste des exceptions, avec leurs dérogations.

> 🧵 **Fil rouge — Jeudi 31 décembre 2026**
>
> Dernier jour de l'année, bureau presque vide. Inès range ses douze bilans dans un dossier. En janvier : 96 % de conformité, « de quoi ? ». En décembre : 96,4 % des postes et tous les serveurs, avec la liste des absents, la raison de chacun et une date. Le chiffre n'a presque pas bougé. Tout ce qu'il y a derrière, si. Karim passe la tête : « Une nouvelle arrive lundi. Tu lui montres ? » Elle décroche la feuille au-dessus de son bureau, celle avec les neuf endroits où un correctif peut s'arrêter, et en sort une blanche.

> 📌 **À retenir**
>
> - La qualification se maintient : relire les avis **révisés** pendant la semaine qui suit.
> - La plupart des pannes de WSUS sont silencieuses : les avoir provoquées une fois apprend à les reconnaître.
> - Observer, mesurer, puis changer une chose à la fois.
> - La question finale : prouver qu'une faille précise est corrigée partout.

[^w27-net]: Microsoft, *Security Update Guide*, [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748), révision 2.1 du 9 décembre 2026, et [CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705), révision du 16 décembre 2026 ; CISA, [Known Exploited Vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).

---
