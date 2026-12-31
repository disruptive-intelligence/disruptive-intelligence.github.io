---
title: Annexe B — Cheat sheet
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Annexes
  - index.md
---

**Identifier une machine**

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' | Select-Object ProductName, EditionID, DisplayVersion, CurrentBuild, UBR
winver
```


**État des mises à jour**

```powershell
Get-WindowsPackage -Online | Where-Object PackageName -match 'ServicingStack|RollupFix' | Select-Object PackageName, InstallTime
DISM /Online /Get-Packages /Format:Table
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
```


**Installer / retirer**

```powershell
wusa C:\Temp\<fichier>.msu /quiet /norestart
DISM /Online /Add-Package /PackagePath:C:\Temp\<fichier>.msu
DISM /Online /Remove-Package /PackageName:<Package_for_RollupFix~…>
```


**Journaux**

```powershell
Get-WindowsUpdateLog
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-WindowsUpdateClient'; Id=19,20} -MaxEvents 20
Select-String -Path C:\Windows\Logs\CBS\CBS.log -Pattern 'error|failed' | Select-Object -Last 30
```


**Réparer**

```powershell
DISM /Online /Cleanup-Image /AnalyzeComponentStore
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```


**Client WSUS**

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate'
Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU'
gpresult /r /scope computer
Test-NetConnection <serveur-wsus> -Port 8531
(New-Object -ComObject Microsoft.Update.AutoUpdate).DetectNow()
```


**Serveur WSUS**

```powershell
Get-WsusUpdate -Classification Security -Approval Unapproved -Status FailedOrNeeded
Get-WsusUpdate -UpdateId '<GUID>' | Approve-WsusUpdate -Action Install -TargetGroupName '<groupe>'
Get-WsusComputer -All | Where-Object { $_.LastReportedStatusTime -lt (Get-Date).AddDays(-14) }
(Get-WsusServer).GetComputerTargets() | Group-Object OSDescription | Select-Object Count, Name
Invoke-WsusServerCleanup -DeclineSupersededUpdates -DeclineExpiredUpdates -CleanupObsoleteUpdates -CleanupUnneededContentFiles -CompressUpdates -CleanupObsoleteComputers
```


```cmd
"C:\Program Files\Update Services\Tools\wsusutil.exe" checkhealth
"C:\Program Files\Update Services\Tools\wsusutil.exe" reset
sqlcmd -S np:\\.\pipe\MICROSOFT##WID\tsql\query -i C:\Scripts\WsusDBMaintenance.sql
```


**Machine en difficulté**

```powershell
reagentc /info                                             # WinRE est-il actif ?
manage-bde -protectors -get C:                             # protecteurs BitLocker (la clé s'affiche : ne pas la diffuser)
Suspend-BitLocker -MountPoint C: -RebootCount 1            # avant une mise à jour de firmware
Get-ItemProperty 'HKLM:\SYSTEM\Setup\SetupDiag\Results' -ErrorAction SilentlyContinue | Format-List *   # échec de mise à niveau
```


**Autres logiciels**

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Office\ClickToRun\Configuration' | Select-Object VersionToReport, UpdateChannel
dotnet --list-runtimes
winget upgrade
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\SecureBoot\Servicing' | Select-Object UEFICA2023Status, UEFICA2023Error
```


**Repères**

| Repère | Valeur |
|---|---|
| Patch Tuesday | 2e mardi, ~19 h Paris |
| Préversion non sécurité | 4e semaine, sauf décembre |
| Ports WSUS | 8530 (HTTP), **8531 (HTTPS)** |
| Événements client (journal *Système*) | 19 réussite, 20 échec, 43 installation, 44 téléchargement |
| Edge | Stable : 2 semaines ; Extended Stable : 8 semaines |
| Build Windows 11 | ≥ 22000 ; 24H2 = 26100, 25H2 = 26200, 26H2 = 26300, 26H1 = 28000 |
| Server 2016 / 2019 / 2022 / 2025 | 14393 / 17763 / 20348 / 26100 |
| Bases hotpatch | janvier, avril, juillet, octobre (+ imprévues) |

---
