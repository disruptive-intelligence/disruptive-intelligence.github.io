---
title: 'Chapitre 3 — Identifier un Windows : édition, version, build, UBR'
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
> - Le **registre** Windows est une base de configuration hiérarchique (clés et valeurs). `HKLM` (*HKEY_LOCAL_MACHINE*) contient les réglages de la machine.
> - **PowerShell** est le langage de commande et de script de Windows. Une commande s'appelle une *cmdlet* (`Get-ItemProperty`, `Get-CimInstance`…).
> - **WMI / CIM** est une interface standard pour interroger l'état d'une machine (système, matériel, logiciels).

## 3.1 Produit, édition, version, build, révision

cinq choses différentes

C'est la confusion n°1 des débutants. Ces cinq notions répondent à des questions distinctes.

| Terme | Exemple | Ce que ça désigne | Question à laquelle ça répond |
|---|---|---|---|
| **Produit** | Windows 11, Windows Server 2025 | la famille | « Quel système ? » |
| **Édition** | Famille, Professionnel, **Entreprise**, Éducation, LTSC ; Server Standard / Datacenter | les fonctions disponibles et la licence | « Quels droits, quelle durée de support ? » |
| **Version** | **24H2**, **25H2**, **26H2** | la mouture annuelle | « Quel millésime ? » |
| **Build** | 26200 | le numéro de compilation de cette version | « Quelle base de code ? » |
| **Révision (UBR)** | 26200.**10248** | le niveau de correctifs installé | « Quel mois de correctifs ? » |

Le numéro complet s'écrit `Majeur.Mineur.Build.UBR`, par exemple `10.0.26200.10248` (25H2 avec la cumulative de décembre 2026) :

- **Majeur.Mineur = 10.0** : resté figé depuis Windows 10, même sous Windows 11, pour des raisons de compatibilité des applications (beaucoup de logiciels testent « version ≥ 10 »). **Ce n'est donc pas lui qui distingue Windows 10 de Windows 11.**
- **Build** : distingue les versions. **Build ≥ 22000 = Windows 11.**
- **UBR** (*Update Build Revision*) : augmente à chaque mise à jour cumulative. C'est **la preuve technique** du niveau de correctifs d'une machine (Ch.5).

## 3.2 Que veut dire « 25H2 » ?

**AA H n** = année + semestre (*Half*). **25H2** = version du second semestre 2025. Microsoft a adopté ce format en 2020 ; avant, c'était **AAMM** (année + mois prévu).

| Époque | Versions | Rythme |
|---|---|---|
| Windows 10, 2015-2020 | 1507, 1511, 1607, 1703, 1709, 1803, 1809, 1903, 1909, 2004 | deux par an |
| Windows 10, 2020-2022 | 20H2, 21H1, 21H2, **22H2** (dernière) | deux puis une par an |
| Windows 11 | 21H2, 22H2, 23H2, **24H2**, **25H2**, **26H2** (+ 26H1, cas à part) | **une par an**, au second semestre |

## 3.3 Les builds de Windows 11 et le principe du « socle »

| Version | Build | Note |
|---|---|---|
| 21H2 | 22000 | première version de Windows 11 |
| 22H2 | 22621 | |
| 23H2 | 22631 | 22H2 + enablement package |
| **24H2** | **26100** | **nouveau socle** (nom de code « Germanium »), le même que Windows Server 2025 |
| **25H2** | **26200** | 24H2 + enablement package : **mêmes cumulatives** |
| **26H2** | **26300** | publiée le 29 septembre 2026, disponible pour tous les PC éligibles depuis le 21 octobre 2026 ; 24H2/25H2 + enablement package |
| 26H1 | 28000 | **autre socle**, réservé à certains PC neufs (puces Arm récentes, Snapdragon X2 notamment) ; pas de passage direct 26H1 → 26H2 |

**Le socle** (*platform release*) est la base de code commune. Quand plusieurs versions partagent le même socle, elles reçoivent **la même mise à jour cumulative**, et seul le build diffère.

> 💡 **Exemple — Même UBR, versions différentes**
>
> La préversion d'octobre 2026 (KB5127936) a porté 26H2 et 25H2 aux builds **26300.9818** et **26200.9818**. Le même UBR (9818) sur deux builds différents : c'est la signature de deux versions sur le même socle. La version 26H1, elle, a reçu un paquet distinct (KB5127653, build 28000.3365)[^w3-rel].

**Enablement package** (*eKB*) : un tout petit paquet (quelques centaines de Ko) qui **active** des fonctions déjà présentes, mais en sommeil, dans les cumulatives. Un seul redémarrage, et la version change (24H2 → 25H2 → 26H2). Ce n'est possible **que si les deux versions partagent le même socle**. Sinon, il faut une **mise à niveau complète** (réinstallation sur place, environ une heure, plusieurs Go) : par exemple 23H2 → 24H2.

## 3.4 Windows Server

| Version | Build | Canal | Particularité pour le patching |
|---|---|---|---|
| Windows Server 2016 | 14393 | LTSC | SSU encore séparées (Ch.5) |
| Windows Server 2019 | 17763 | LTSC | |
| Windows Server 2022 | 20348 | LTSC | |
| **Windows Server 2025** | **26100** | LTSC | dans WSUS : produit **« Microsoft Server Operating System-24H2 »** |

Server 2025 et Windows 11 24H2 partagent le socle 26100 : leurs cumulatives sont **distinctes** (KB différentes), publiées le même jour, avec des correctifs très proches. Une faille du socle touche donc souvent les deux.

La version suivante, **Windows Server 2028**, est en préversion publique depuis novembre 2026. Elle change la donne pour ce guide : le rôle WSUS n'y figure plus (Ch.13).

> ⚠️ **Piège — Le nom de produit dans WSUS**
>
> WSUS ne range pas toujours les mises à jour sous le nom commercial. Server 2025 apparaît comme *Microsoft Server Operating System-24H2* ; Windows 11 a des produits par version. Si le bon produit n'est pas coché, les mises à jour n'arrivent jamais dans WSUS et les machines apparaissent… à jour (rien d'applicable). Voir Ch.13.

## 3.5 Lire l'identité d'une machine

```powershell
# La source la plus fiable : le registre
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object ProductName, EditionID, DisplayVersion, CurrentBuild, UBR

# Résultat typique
# ProductName    : Windows 10 Enterprise     <-- piège, voir ci-dessous
# EditionID      : Enterprise
# DisplayVersion : 25H2
# CurrentBuild   : 26200
# UBR            : 10248

winver          # fenêtre « À propos de Windows » : version + build complet

# Construire le numéro complet
$cv = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
"10.0.$($cv.CurrentBuild).$($cv.UBR)"
```


| Source | Donne la version (25H2) ? | Donne l'UBR ? | Fiabilité |
|---|---|---|---|
| Registre `CurrentVersion` | oui (`DisplayVersion`) | **oui** (`UBR`) | **la référence** |
| `winver` | oui | oui | bonne, mais manuelle |
| `Get-CimInstance Win32_OperatingSystem` | non (Caption + BuildNumber) | **non** | partielle |
| `[Environment]::OSVersion` | non | **non** | partielle |
| Console WSUS (*OS Version*) | indirectement | oui | dépend du dernier rapport du client |

> ⚠️ **Pièges classiques**
>
> - `ProductName` affiche encore **« Windows 10 »** sur beaucoup de Windows 11. **Le build fait foi : ≥ 22000 = Windows 11.**
> - `ReleaseId` est figé à « 2009 » depuis Windows 10 20H2 : il ne faut plus l'utiliser. Utilisez `DisplayVersion`.
> - 24H2, 25H2 et 26H2 ont **le même UBR** pour un même mois : l'UBR seul ne dit pas la version ; il faut le couple **build + UBR**.
> - **Une machine en hotpatch a un UBR différent**, plus bas, pour le même niveau de sécurité. En décembre 2026, un poste 25H2 à jour affiche 26200.**10248** avec la cumulative classique, mais 26200.**10185** avec le hotpatch[^w3-hot]. Un rapport qui compare tout le parc à un seul UBR attendu déclare les postes en hotpatch « en retard » à tort. Il faut une valeur attendue **par canal**.
> - Un inventaire qui ne remonte que `Win32_OperatingSystem` ne peut pas prouver le niveau de correctifs (pas d'UBR).

## 3.6 Interroger tout un parc

La commande précédente répond pour une machine. Pour un parc, on l'envoie à toutes, puis on **regroupe** : l'intérêt est dans les écarts, pas dans la liste.

```powershell
# Lire la version de chaque machine, sans s'arrêter sur celles qui ne répondent pas
$machines = Get-Content C:\Temp\machines.txt
$releve = Invoke-Command -ComputerName $machines -ThrottleLimit 50 -ErrorAction SilentlyContinue -ErrorVariable absentes -ScriptBlock {
    $v = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
    [pscustomobject]@{
        Systeme = if ([int]$v.CurrentBuild -ge 22000 -and $v.InstallationType -eq 'Client') { 'Windows 11' } else { $v.ProductName }
        Edition = $v.EditionID
        Version = $v.DisplayVersion
        Niveau  = "$($v.CurrentBuild).$($v.UBR)"
        Archi   = $env:PROCESSOR_ARCHITECTURE
    }
}

# La vue utile : combien de machines à chaque niveau ?
$releve | Group-Object Systeme, Version, Niveau | Sort-Object Count -Descending | Select-Object Count, Name

"{0} interrogées, {1} réponses, {2} sans réponse" -f $machines.Count, @($releve).Count, @($absentes).Count
```


La dernière ligne évite l'erreur la plus courante : présenter le résultat des machines **qui ont répondu** comme celui du parc entier.

Les droits nécessaires et l'administration à distance (WinRM) ne sont pas toujours disponibles sur les postes. Dans ce cas, la même information se collecte par l'outil d'inventaire, l'EDR ou un script de démarrage qui écrit son résultat dans un partage. Peu importe le moyen, à condition que la donnée vienne du **registre** et porte une **date**.

## 3.7 Deux précisions : l'architecture et le canal LTSC

**x64 ou ARM64.** La plupart des machines ont un processeur Intel ou AMD (**x64**). Des portables récents utilisent une puce **ARM64**. Même version de Windows, même numéro de KB, mais **des fichiers différents** : un paquet `.msu` x64 refuse de s'installer sur ARM64 (« cette mise à jour n'est pas applicable à votre ordinateur »). Windows Update et WSUS choisissent tout seuls ; le piège n'existe que dans le catalogue, où l'on choisit la ligne à la main. Vérifier aussi que les pilotes et le client VPN existent en version ARM avant d'en acheter.

**LTSC.** Le *Long-Term Servicing Channel* est une édition de Windows Entreprise qui ne reçoit **aucune nouveauté** pendant plusieurs années, seulement des correctifs. Elle est destinée aux appareils à usage unique : automate, équipement médical, borne. Une LTSC s'identifie par son `EditionID` (`EnterpriseS`) et se rattache à une version ordinaire[^w3-ltsc] :

| Édition LTSC | Socle équivalent | Build |
|---|---|---|
| Windows 10 Enterprise LTSC 2019 | 1809 | 17763 |
| Windows 10 Enterprise LTSC 2021 | 21H2 | 19044 |
| Windows 11 Enterprise LTSC 2024 | 24H2 | 26100 |

L'installer sur des postes de bureau « pour être tranquille » se paie plus tard : certains logiciels ne la prennent pas en charge, et la mise à niveau suivante est un grand saut.

> 🧵 **Fil rouge — Semaine du 5 janvier 2026**
>
> Karim demande à Inès de compter les postes par version. Elle obtient trois chiffres différents : l'outil d'inventaire (basé sur `Win32_OperatingSystem`) voit « 1 200 Windows 10 », la console WSUS en voit 60, l'Active Directory en voit 410 (attribut `operatingSystem` mis à jour irrégulièrement). Le registre, interrogé à distance, tranche : 60 Windows 10 réels, tous les autres sont des Windows 11 dont `ProductName` est trompeur. Première leçon : **toujours savoir d'où vient un chiffre**.

> 📌 **À retenir**
>
> - Édition = droits et durée de support ; version = millésime ; build = base de code ; **UBR = niveau de correctifs**.
> - Build ≥ 22000 = Windows 11 ; 24H2/25H2/26H2 partagent le socle 26100 et les mêmes cumulatives.
> - La source fiable est le registre (`DisplayVersion`, `CurrentBuild`, `UBR`).

[^w3-rel]: Microsoft Learn, [Windows 11 release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information), consulté le 24 décembre 2026.
[^w3-hot]: Microsoft, [Release notes for Hotpatch on Windows 11 Enterprise](https://support.microsoft.com/en-us/topic/release-notes-for-hotpatch-public-preview-on-windows-11-version-24h2-enterprise-clients-c117ee02-fd35-4612-8ea9-949c5d0ba6d1), section 26H2 : KB5135659 du 8 décembre 2026, à comparer à [KB5135566](https://support.microsoft.com/help/5135566).
[^w3-ltsc]: Microsoft Learn, [Windows Enterprise LTSC](https://learn.microsoft.com/en-us/windows/whats-new/ltsc/overview).

---
