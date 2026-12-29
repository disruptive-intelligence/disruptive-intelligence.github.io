---
title: Chapitre 18 — Décoder une commande suspecte
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

Une ligne de commande illisible n'est pas une impasse. **Décoder n'est pas exécuter**, à condition de ne traiter que du texte.

## PowerShell encodé

`-EncodedCommand` (ou `-enc`, `-e`) reçoit du Base64 en UTF-16. Le décodage :

```powershell
$b64 = 'VwByAGkAdABlAC0ASABvAHMAdAAgACIARQB4AGUAcgBjAGkAYwBlACAAOgAgAGEAdQBjAHUAbgAgAGQAYQBuAGcAZQByACAAaQBjAGkAIgA='
[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($b64))
# Write-Host "Exercice : aucun danger ici"
```


Dans CyberChef : *From Base64*, puis *Decode text* en *UTF-16LE (1200)*.

!!! danger "Ne jamais laisser la commande s'exécuter"
    Copier **seulement la chaîne encodée**, entre apostrophes simples. Ne jamais recopier `IEX`, `Invoke-Expression`, `&` ou `|` avec le résultat. En cas de doute, travailler dans CyberChef.

## Reconnaître les intentions

| Élément | Intention |
|---|---|
| `-w hidden`, `-nop`, `-ep bypass` | Fenêtre cachée, profil ignoré, stratégie contournée |
| `IEX`, `Invoke-Expression` | Exécuter du texte reçu |
| `DownloadString`, `DownloadFile`, `iwr`, `curl` | Télécharger |
| `FromBase64String`, `-bxor`, `[char]`, `-join` | Masquer |
| `Add-MpPreference -ExclusionPath` | Aveugler l'antivirus |
| `Register-ScheduledTask`, `New-Service`, `\Run` | S'installer |
| `Start-Process … -Verb RunAs` | Obtenir les droits administrateur |

Trois informations suffisent : **l'adresse contactée**, **le fichier écrit**, **la persistance créée**. Elles se cherchent ensuite sur le parc.

## Lire ce que PowerShell a réellement exécuté

L'événement **4104** enregistre le script **décodé**, au moment de l'exécution. C'est souvent plus simple que de décoder soi-même.

```powershell
Get-WinEvent -FilterHashtable @{ LogName='Microsoft-Windows-PowerShell/Operational'; Id=4104
  StartTime=(Get-Date).AddDays(-1) } |
  Where-Object Message -match 'http|FromBase64|Hidden|MpPreference' |
  Select-Object TimeCreated, Message | Format-List
```


Journal : `C:\Windows\System32\winevt\Logs\Microsoft-Windows-PowerShell%4Operational.evtx`

Sans la stratégie « Activer la journalisation des blocs de scripts », Windows n'enregistre que les blocs qu'il juge suspects.
