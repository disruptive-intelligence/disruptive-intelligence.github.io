---
title: Chapitre 2 — Windows vu par l'enquêteur
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie I — Comprendre avant de toucher
  - index.md
---

## 2.1 Une ville et ses registres

On peut se représenter Windows comme une petite ville. Il y a un cadastre qui recense chaque bâtiment : c'est la table des fichiers. Une mairie qui conserve les réglages de tous les services : c'est le registre. Un poste de garde qui note les entrées et les incidents : ce sont les journaux d'événements. Chaque habitant a sa maison, avec ses papiers et ses habitudes : c'est le profil utilisateur. Enfin il y a ce qui se passe dans la rue en ce moment, et que personne n'écrit : c'est la mémoire vive.

L'enquêteur visite ces cinq endroits, toujours les mêmes. Le reste du cours consiste à apprendre ce que chacun sait raconter.

```mermaid
flowchart TB
    A["Une action de l'utilisateur ou de l'attaquant"] --> B["Mémoire vive<br/>processus, connexions en cours"]
    A --> C["Système de fichiers<br/>création, modification, suppression"]
    A --> D["Registre<br/>réglages, habitudes, démarrage"]
    A --> E["Journaux d'événements<br/>sessions, comptes, services"]
    A --> F["Profil utilisateur<br/>documents récents, navigateur"]
```


## 2.2 Le disque et NTFS

Un disque est découpé en **partitions**, dont chacune porte un **volume** : `C:` en est un. Sur Windows, le volume est presque toujours formaté en **NTFS**. Ce système de fichiers tient à jour une grande table, la **MFT** (*Master File Table*), où chaque fichier et chaque dossier occupe au moins une fiche. La fiche contient le nom, la taille, les dates, l'emplacement des données et le dossier parent.

Pour l'enquêteur, un point change tout : quand on supprime un fichier, sa fiche n'est pas effacée. Elle est seulement marquée comme libre. Tant qu'un nouveau fichier n'a pas pris la place, le nom et les dates restent lisibles. Le chapitre 8 exploite cette propriété.

NTFS tient aussi deux journaux de travail. Le **journal USN** note chaque changement sur un fichier (créé, renommé, supprimé) et couvre souvent plusieurs jours. Le **`$LogFile`**, plus technique, sert à réparer le volume après une coupure et couvre une période bien plus courte.

## 2.3 Les dossiers à connaître

Quelques emplacements reviennent dans presque toutes les enquêtes.

| Dossier | Contenu habituel | Pourquoi l'enquêteur y va |
|---|---|---|
| `C:\Users\<compte>\` | Le profil de l'utilisateur | Téléchargements, bureau, documents, réglages personnels |
| `C:\Users\<compte>\AppData\Local` et `Roaming` | Données des applications | Navigateur, fichiers récents ; lieu favori des programmes malveillants, car aucun droit particulier n'est nécessaire |
| `C:\ProgramData\` | Données communes aux applications | Dossier caché par défaut, souvent utilisé pour s'installer |
| `C:\Windows\Temp\` et `AppData\Local\Temp\` | Fichiers temporaires | Outils déposés puis oubliés |
| `C:\Windows\System32\` | Programmes de Windows | Un programme de Windows situé ailleurs est suspect |
| `C:\Windows\System32\config\` | Ruches du registre | Réglages de la machine, comptes locaux |
| `C:\Windows\System32\winevt\Logs\` | Journaux d'événements | Sessions, services, comptes, PowerShell |
| `C:\Windows\Prefetch\` | Traces de lancement | Programmes exécutés |
| `C:\Windows\System32\Tasks\` | Tâches planifiées | Retour après redémarrage |

Le deuxième dossier du tableau mérite un commentaire. Un utilisateur sans droits d'administration ne peut pas écrire dans `C:\Program Files`, mais il peut toujours écrire dans son profil. Un programme malveillant lancé par erreur se retrouve donc très souvent dans `AppData`. Des logiciels légitimes font la même chose, ce qui oblige à regarder la signature et l'origine, pas seulement l'emplacement.

## 2.4 Le registre en deux minutes

Le **registre** est la base de réglages de Windows. Il ressemble à une arborescence de dossiers : les **clés** contiennent d'autres clés ou des **valeurs**, et chaque valeur a un nom, un type et une donnée. L'outil `regedit` l'affiche comme un seul arbre, mais sur le disque il est réparti dans plusieurs fichiers appelés **ruches**.

Les ruches de la machine se trouvent dans `C:\Windows\System32\config\` : `SYSTEM` pour les services et le matériel, `SOFTWARE` pour les programmes, `SAM` pour les comptes locaux, `SECURITY` pour la politique de sécurité. Chaque utilisateur a les siennes dans son profil : `NTUSER.DAT` pour ses réglages, et `UsrClass.dat` pour une partie de l'affichage des dossiers.

Deux noms reviennent sans cesse. `HKLM` (*HKEY_LOCAL_MACHINE*) désigne les réglages de la machine, valables pour tous. `HKCU` (*HKEY_CURRENT_USER*) désigne ceux de l'utilisateur connecté, donc son `NTUSER.DAT`. Un attaquant sans droits d'administration écrit dans `HKCU` ; s'il écrit dans `HKLM`, c'est qu'il a obtenu ces droits. L'emplacement d'une clé renseigne donc déjà sur le niveau d'accès.

## 2.5 Comptes, SID et sessions

Windows ne raisonne pas avec des noms de comptes mais avec des identifiants, les **SID**. Un compte local ressemble à `S-1-5-21-…-1001`. La dernière partie est un numéro propre au compte : 500 pour l'administrateur intégré, 1000 et au-delà pour les comptes créés ensuite. Les numéros se suivent et ne sont pas réutilisés, si bien qu'un trou dans la suite indique un compte supprimé.

Beaucoup d'artefacts ne donnent que le SID. Pour retrouver le nom, on consulte la clé `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList`, qui associe chaque SID à un dossier de profil.

Quand quelqu'un se connecte, Windows ouvre une **session** et lui attribue un numéro, le *Logon ID*. Tout ce qui est fait pendant cette session porte ce numéro dans le journal Security. C'est le fil qui relie une connexion à un programme lancé, puis à un compte créé. On l'utilisera au chapitre 12.

## 2.6 Processus, services et tâches

Un **processus** est un programme en cours d'exécution. Il a un numéro, le PID, et un parent, c'est-à-dire le processus qui l'a lancé. Quand Léa double-clique sur un fichier, le parent est `explorer.exe`. Quand un document Word piégé lance une commande, le parent est `WINWORD.EXE`, ce qui n'a rien de normal. Cette généalogie est l'une des lectures les plus parlantes d'une enquête. La fiche [Repérer une relation parent-enfant anormale](../../../../../cheatsheets/windows/reperer-une-attaque/reperer-une-relation-parent-enfant-anormale.md) en donne les cas courants.

Un **service** est un programme que Windows lance tout seul, souvent avant toute ouverture de session, avec des droits élevés. Une **tâche planifiée** est un programme lancé à une heure ou lors d'un événement donné. Les deux sont utiles au système, et les deux servent à l'attaquant pour revenir après un redémarrage.

## 2.7 Manipulation : la visite guidée

Avant de créer le laboratoire, on peut se promener sur son propre ordinateur, en lecture seule. Ouvrir PowerShell et essayer ces commandes ; aucune ne modifie quoi que ce soit.

```powershell
# Qui suis-je, et quel est mon SID ?
whoami /user

# Les profils connus de la machine
Get-ChildItem 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList' |
    ForEach-Object { [pscustomobject]@{ SID = $_.PSChildName; Profil = $_.GetValue('ProfileImagePath') } }

# Les dates d'un fichier, en UTC
Get-Item C:\Windows\System32\notepad.exe | Select-Object CreationTimeUtc, LastWriteTimeUtc

# Le parent de chaque processus
Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, CommandLine | Format-Table

# Le fuseau horaire et l'heure UTC
Get-TimeZone; (Get-Date).ToUniversalTime()
```


Prendre le temps de retrouver le parent de PowerShell lui-même : on lit son PID dans la variable `$PID`, puis on cherche la ligne correspondante. On vient de faire, en petit, ce que l'on fera au chapitre 12 sur une machine compromise.

## 2.8 À retenir

- Cinq endroits à visiter : mémoire, système de fichiers, registre, journaux, profils.
- La suppression d'un fichier laisse sa fiche dans la MFT, au moins un temps.
- `HKCU` ne demande aucun droit particulier, `HKLM` demande d'être administrateur.
- Le SID identifie un compte, le *Logon ID* identifie une session.
- Le parent d'un processus dit souvent plus que son nom.

---
