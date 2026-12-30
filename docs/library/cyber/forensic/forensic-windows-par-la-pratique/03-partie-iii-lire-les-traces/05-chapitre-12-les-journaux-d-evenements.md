---
title: Chapitre 12 — Les journaux d'événements
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 12.1 Un journal par sujet

Windows range ses journaux dans `C:\Windows\System32\winevt\Logs\`, un fichier `.evtx` par sujet. On en compte plus de trois cents sur un poste, dont une dizaine servent vraiment. Chaque événement porte une date en UTC, un numéro qui désigne son type, et des champs structurés.

Contrairement aux artefacts précédents, ceux-ci ont été conçus pour être lus. Ils donnent des phrases claires et des heures exactes. En contrepartie, ils sont limités en taille, donc en durée, et l'attaquant connaît leur existence.

| Journal | Ce qu'il raconte |
|---|---|
| `Security` | Sessions, comptes, groupes, processus si l'audit est activé |
| `System` | Services, démarrages, arrêts, pilotes, journaux effacés |
| `Application` | Erreurs des programmes, installations |
| `Microsoft-Windows-PowerShell/Operational` | Contenu des scripts (4104) |
| `Microsoft-Windows-TaskScheduler/Operational` | Vie des tâches planifiées, si activé |
| `Microsoft-Windows-Windows Defender/Operational` | Détections (1116), actions (1117), réglages modifiés (5007) |
| `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` | Sessions Bureau à distance |
| `Microsoft-Windows-Sysmon/Operational` | Tout ce que Sysmon a été chargé d'enregistrer |

La note [Analyse des journaux d'événements Windows (Event Logs)](../../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md) détaille la lecture de chacun. Ici, on s'en sert pour résoudre l'affaire.

## 12.2 Première vérification : que couvre le journal ?

Avant de chercher quoi que ce soit, on regarde **de quand à quand** le journal s'étend. C'est le geste que les débutants oublient, et il conditionne toutes les conclusions négatives.

```powershell
$logs = "$brut\C\Windows\System32\winevt\Logs"
foreach ($n in 'Security', 'System', 'Microsoft-Windows-PowerShell%4Operational') {
    $f = "$logs\$n.evtx"
    $debut = Get-WinEvent -Path $f -Oldest -MaxEvents 1
    $fin   = Get-WinEvent -Path $f -MaxEvents 1
    [pscustomobject]@{
        Journal = $n
        Debut   = $debut.TimeCreated.ToUniversalTime()
        Fin     = $fin.TimeCreated.ToUniversalTime()
        Premier = $debut.RecordId; Dernier = $fin.RecordId
    }
}
```


Pour `System`, le résultat saute aux yeux : le journal commence au moment exact du nettoyage. Un poste utilisé depuis des semaines dont le journal débute à 9 h 40 ce matin a été vidé. Nous savons déjà quelque chose, avant même d'avoir lu une ligne.

Remarquer l'appel à `ToUniversalTime()`. `Get-WinEvent` affiche l'heure locale de la **station d'analyse**, alors que le fichier contient de l'UTC. EvtxECmd, lui, écrit de l'UTC. Mélanger les deux sorties sans conversion est une source d'erreur classique.

## 12.3 Manipulation : tout convertir en tableau

```powershell
cd C:\Outils\EZ\net10\EvtxeCmd
.\EvtxECmd.exe --sync
.\EvtxECmd.exe -d $logs --csv $sortie --csvf evenements.csv
```


La première commande met à jour les *maps*, de petits fichiers qui expliquent à l'outil comment lire chaque type d'événement. Le CSV réunit tous les journaux dans un seul tableau, avec des colonnes communes : date, numéro, description, compte, programme, et six colonnes de détails.[^c12-evtx]

Dans Timeline Explorer, filtrer d'abord sur la période de l'attaque, puis trier par date. On lit alors l'histoire comme un livre, tous journaux confondus.

## 12.4 Suivre une session

L'événement **4624** marque une ouverture de session réussie. Son champ *Logon Type* dit comment.

| Type | Signification | Exemple |
|---|---|---|
| 2 | Devant la machine | Léa tape son mot de passe |
| 3 | Par le réseau | Accès à un dossier partagé |
| 4 | Tâche planifiée | Sauvegarde nocturne |
| 5 | Service | Démarrage d'un service |
| 7 | Déverrouillage | Retour de pause |
| 10 | Bureau à distance | Connexion RDP |
| 11 | Identifiants en cache | Portable hors du réseau de l'entreprise |

Chaque 4624 contient un `TargetLogonId`, le numéro de la session. Les processus lancés pendant cette session portent le même numéro dans leur événement 4688, tout comme les comptes créés dans l'événement 4720. En filtrant sur ce numéro, on obtient tout ce qui s'est passé dans une session donnée, et rien d'autre.

Un détail déroute souvent. Un administrateur qui ouvre une session obtient **deux** numéros : l'un ordinaire, l'autre avec les droits élevés. Un même événement les relie par le champ `TargetLinkedLogonId`. Si la session de Léa semble s'interrompre au moment où l'attaque commence, on cherche donc la session jumelle.

```mermaid
flowchart TB
    S["4624 : ouverture de session<br/>Logon ID 0x5A3F1"] --> P["4672 : droits élevés"]
    S --> A["4688 : programmes lancés"]
    S --> C["4720 et 4732 :<br/>compte créé, ajouté au groupe"]
    S --> T["4698 : tâche planifiée créée"]
    S --> F["4634 ou 4647 : fin de session"]
```


## 12.5 Manipulation : le compte de secours

Chercher les événements de gestion des comptes.

```powershell
Get-WinEvent -FilterHashtable @{ Path = "$logs\Security.evtx"; Id = 4720, 4722, 4724, 4732 } |
    Sort-Object TimeCreated |
    Select-Object @{ n = 'UTC'; e = { $_.TimeCreated.ToUniversalTime() } }, Id,
        @{ n = 'Resume'; e = { ($_.Message -split "`n")[0] } }
```


La séquence raconte la création : 4720, le compte est créé ; 4722, il est activé ; 4724, son mot de passe est défini ; 4732, il entre dans un groupe. Ouvrir le 4732 en entier. Le membre ajouté est parfois désigné par son seul SID. Il faut alors rapprocher ce SID de celui du 4720, ou de la clé `SAM`. Le compte qui a fait l'opération figure dans la partie « Sujet », avec le numéro de session.

## 12.6 Manipulation : décoder PowerShell

Filtrer le journal PowerShell sur l'événement **4104**. Le bloc de script apparaît en clair, même si la commande avait été encodée. C'est tout l'intérêt de cet enregistrement : il a lieu après le décodage, au moment de l'exécution.

Si ce journal n'est pas disponible, la ligne de commande du 4688 contient encore le texte encodé. On le décode à la main, sur la station.

```powershell
$code = 'RwBlAHQALQBEAGEAdABlAA=='
[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($code))
```


Cet exemple donne `Get-Date`. On ne copie jamais une commande suspecte dans une console sans la comprendre : décoder n'est pas exécuter, mais une erreur de copie peut transformer l'un en l'autre. Pour un contenu inconnu, on travaille dans la VM isolée.

Un script long est découpé en plusieurs événements. Les champs `MessageNumber` et `MessageTotal` donnent l'ordre, et `ScriptBlockId` permet de les regrouper.

## 12.7 Manipulation : le crible Hayabusa

Lire trois cents journaux à la main n'est pas réaliste. **Hayabusa** applique des milliers de règles de détection et produit une chronologie des événements remarquables, classés par gravité.[^c12-haya]

```powershell
cd C:\Outils\hayabusa
.\hayabusa.exe update-rules
.\hayabusa.exe dfir-timeline -d $logs -o "$sortie\hayabusa.csv" -H "$sortie\hayabusa.html" -w -m low -U
```


Le nom du programme contient le numéro de version ; l'adapter ou le renommer. `-d` désigne le dossier des journaux, `-o` le fichier de sortie, `-H` un rapport à ouvrir dans un navigateur, `-m low` le niveau minimal, `-U` impose l'UTC, et `-w` saute les questions interactives.

Dans les anciens tutoriels, la commande s'appelle `csv-timeline`. Elle a été remplacée par `dfir-timeline` : si une commande trouvée en ligne échoue, consulter d'abord l'aide de sa propre version.

On doit retrouver la création du compte, son ajout aux administrateurs, le PowerShell encodé, l'effacement du journal, sans doute la tâche planifiée et la clé `Run`. Mais il faut aussi regarder ce que l'outil **n'a pas** signalé : l'envoi de l'archive par un programme signé, par exemple, peut passer inaperçu. Un crible accélère la lecture ; il ne remplace pas l'enquêteur. Et une règle qui ne se déclenche pas ne prouve rien si l'événement correspondant n'était pas enregistré.

## 12.8 Les événements à connaître par cœur

| Événement | Journal | Signification |
|---|---|---|
| **4624**, **4625** | Security | Session ouverte, échec |
| **4634**, **4647** | Security | Session fermée |
| **4648** | Security | Utilisation d'autres identifiants |
| **4672** | Security | Session avec droits élevés |
| **4688** | Security | Programme lancé, si l'audit est activé |
| **4698**, **4702**, **4699** | Security | Tâche créée, modifiée, supprimée, si l'audit est activé |
| **4720**, **4726** | Security | Compte créé, supprimé |
| **4732** | Security | Ajout à un groupe local |
| **1102** | Security | Journal Security effacé |
| **104** | System | Un autre journal a été effacé |
| **7045** | System | Service installé |
| **6005**, **6006**, **6008** | System | Démarrage, arrêt normal, arrêt brutal |
| **4104** | PowerShell | Bloc de script |
| **1116**, **1117** | Windows Defender | Menace détectée, action effectuée |

L'annexe C donne la liste complète, avec la question à laquelle chaque événement répond.

## 12.9 À retenir

- Toujours commencer par la période couverte par le journal.
- Le *Logon ID* relie une session à tout ce qui s'y est passé.
- `Get-WinEvent` affiche en heure locale, EvtxECmd en UTC.
- Une règle muette ne prouve rien si l'audit était désactivé.

[^c12-haya]: Yamato Security, [documentation de Hayabusa](https://yamato-security.github.io/hayabusa/).
[^c12-evtx]: Eric Zimmerman, [documentation d'EvtxECmd](https://github.com/EricZimmerman/evtx).

---
