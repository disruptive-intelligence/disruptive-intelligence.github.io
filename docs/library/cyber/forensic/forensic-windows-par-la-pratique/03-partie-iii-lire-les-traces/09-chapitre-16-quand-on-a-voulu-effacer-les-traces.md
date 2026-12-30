---
title: Chapitre 16 — Quand on a voulu effacer les traces
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 16.1 L'effacement est une trace

On craint souvent l'attaquant qui « efface tout ». En pratique, l'effacement parfait n'existe presque pas, parce qu'il faudrait connaître tous les témoins, les atteindre tous et ne laisser aucun signe de son passage. Le ménage lui-même produit des événements, crée des vides et trahit une intention.[^c16-t1070] Un utilisateur ordinaire n'efface pas le journal de sécurité.

## 16.2 Ce que chaque geste laisse derrière lui

| Geste | Ce qui disparaît | Ce qui reste |
|---|---|---|
| Effacer le journal `Security` | Les événements locaux | Un 1102, avec le compte ; les copies centralisées |
| Effacer un autre journal | Les événements locaux | Un 104 dans `System` |
| Falsifier les dates | Les dates affichées | Les dates 0x30, le journal USN, le Prefetch |
| Supprimer un fichier | L'entrée visible | La fiche MFT, le journal USN, les raccourcis, l'Amcache |
| Vider le dossier Prefetch | L'historique d'exécution | Les suppressions dans l'USN, UserAssist, BAM, SRUM |
| Effacer l'historique du navigateur | Les pages visitées | La marque du web, le cache DNS, le serveur mandataire |
| Supprimer les clichés instantanés | Les anciennes versions | La commande dans les journaux ou le Prefetch |
| Supprimer un compte | Le compte | Le 4726, le profil sur le disque, un trou dans la suite des SID |

Lire ce tableau de droite à gauche donne une méthode. Quand une source est vide, on se demande laquelle de ses voisines aurait dû enregistrer la même action.

## 16.3 Manipulation : le journal effacé

Dans la collecte, ouvrir `System.evtx` et chercher l'événement **104**. Il indique quel journal a été effacé et par quel compte, avec l'heure. L'événement suit immédiatement l'effacement : il est donc le premier, ou l'un des tout premiers, du nouveau journal.

EvtxECmd peut tenter de retrouver d'anciens événements dans l'espace laissé libre à l'intérieur du fichier.

```powershell
.\EvtxECmd.exe -f "$logs\System.evtx" --rr --csv $sortie --csvf system_recupere.csv
```


L'option `--rr` ajoute les enregistrements retrouvés, signalés dans la colonne `HiddenRecord`. Il n'y en a pas toujours. S'il y en a, on le mentionne, en précisant qu'ils viennent d'une zone libérée.

## 16.4 Les trous qui parlent

Un attaquant plus habile n'efface pas le journal : il l'empêche d'écrire, en bloquant le service. Aucun événement ne le signale. Deux vérifications le révèlent.

La première porte sur les numéros. Chaque événement a un numéro d'enregistrement qui augmente de un. S'il en manque, des événements ont été retirés.

La seconde porte sur le temps. Un poste allumé écrit sans cesse. Si le journal `Security` s'arrête de 10 h 12 à 11 h 40 alors que d'autres sources montrent une activité à 10 h 50, il s'est passé quelque chose. Cette petite requête cherche les plus longs silences.

```powershell
$e = Get-WinEvent -Path "$logs\Security.evtx" -Oldest
$precedent = $null
$e | ForEach-Object {
    if ($precedent) {
        [pscustomobject]@{
            Minutes = [math]::Round(($_.TimeCreated - $precedent.TimeCreated).TotalMinutes, 1)
            De = $precedent.TimeCreated.ToUniversalTime(); A = $_.TimeCreated.ToUniversalTime()
            NumerosManquants = $_.RecordId - $precedent.RecordId - 1
        }
    }
    $precedent = $_
} | Sort-Object Minutes -Descending | Select-Object -First 10
```


La nuit et le week-end donneront de longs silences parfaitement normaux. On les explique avec les événements d'arrêt et de mise en veille du journal `System`, quand il existe encore.

## 16.5 Remonter le temps avec les clichés

Windows conserve parfois des **clichés instantanés** du volume, créés avant une mise à jour ou par une sauvegarde. Ils contiennent l'état ancien des fichiers, y compris des journaux et des ruches effacés depuis.

```powershell
vssadmin list shadows
```


Sur un disque monté, l'option `--vss` des outils Zimmerman examine aussi ces clichés. C'est souvent là que l'on retrouve le journal `System` d'avant le nettoyage. Les rançongiciels le savent bien, et les suppriment presque toujours en premier ; la commande qu'ils utilisent est donc un signal d'alerte en elle-même.

## 16.6 Manipulation : la version difficile

Revenir au point de contrôle « avant attaque » et rejouer le scénario, mais finir par un nettoyage plus complet.

```powershell
wevtutil cl Security
wevtutil cl System
wevtutil cl Microsoft-Windows-PowerShell/Operational
wevtutil cl Microsoft-Windows-Sysmon/Operational
Remove-Item (Get-PSReadLineOption).HistorySavePath
Remove-Item C:\Windows\Prefetch\MAJFACTURE*
```


Refaire l'enquête sans relire ses notes. On doit encore pouvoir établir le téléchargement, le lancement, la copie, la persistance, le compte et l'archive. Écrire, pour chacun, la source utilisée. C'est l'exercice le plus formateur du cours : il montre que l'on ne dépend jamais d'un seul témoin.

## 16.7 Prudence avant d'accuser

Tout vide n'est pas un effacement volontaire. Un journal trop petit recouvre ses anciens événements. Un logiciel de nettoyage vide le Prefetch. Une réinstallation remet tout à zéro. Avant d'écrire « l'attaquant a effacé ses traces », on cherche l'événement qui le prouve. À défaut, on écrit que la source est absente, depuis quand, et quelles explications restent possibles.

## 16.8 À retenir

- Effacer un journal crée un événement ; ne rien trouver est aussi une information.
- Quand une source manque, chercher sa voisine.
- Les numéros d'enregistrement et les silences révèlent ce que personne n'a signalé.
- Vide ne veut pas dire effacé.

[^c16-t1070]: MITRE ATT&CK, [Indicator Removal (T1070)](https://attack.mitre.org/techniques/T1070/).

---
