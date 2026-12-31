---
title: Chapitre 15 — Raccorder les machines et réussir le premier déploiement
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie IV — WSUS
  - index.md
---

> 🧱 **Les bases**
>
> - Un **groupe d'ordinateurs** WSUS est la cible d'une approbation : « installer cette mise à jour sur ce groupe ».
> - Le **ciblage** est la façon dont une machine arrive dans son groupe : annoncé par la machine (GPO) ou décidé dans la console.
> - La console **GPMC** (`gpmc.msc`) sert à créer et à lier les GPO ; elle s'installe sur un poste d'administration.

Le serveur est prêt, le catalogue est là, et pourtant rien ne se passe : aucune machine ne sait encore que ce WSUS existe. Ce chapitre fait le lien, puis suit une première mise à jour de l'approbation jusqu'à la preuve.

## 15.1 Dessiner les groupes

Les groupes traduisent les anneaux (Ch.20). Une structure simple tient mieux dans le temps qu'une structure fine. Pour un premier déploiement, quatre suffisent : pilote et production, pour les postes et pour les serveurs.

```mermaid
flowchart LR
    T["Tous les<br/>ordinateurs"] --> P1["Postes-Pilote"]
    T --> P2["Postes-Prod"]
    T --> S1["Serveurs-Pilote"]
    T --> S2["Serveurs-Prod"]
    T --> N["Ordinateurs<br/>non attribués"]
```


On ajoute un groupe quand une **population a besoin d'un calendrier ou d'une décision différente** : contrôleurs de domaine, postes sous ESU, groupe test Edge. On n'en crée pas par site ou par service si tous reçoivent la même chose au même moment.

*Ordinateurs non attribués* n'est pas un groupe de rangement. C'est la salle d'attente des machines que WSUS ne sait pas classer, donc **une alerte** : en ciblage côté client, il doit être vide.

```powershell
$wsus = Get-WsusServer
'Postes-Pilote', 'Postes-Prod', 'Serveurs-Pilote', 'Serveurs-Prod' |
    ForEach-Object { [void]$wsus.CreateComputerTargetGroup($_) }

# Les machines annoncent elles-mêmes leur groupe
$conf = $wsus.GetConfiguration()
$conf.TargetingMode = 'Client'
$conf.Save()
```


Avec le ciblage côté client, le nom annoncé doit correspondre **exactement** à celui du groupe. `Poste-Pilote` au lieu de `Postes-Pilote`, et la machine part dans les non attribués sans message d'erreur. Les noms se copient, ils ne se retapent pas. Une machine peut appartenir à plusieurs groupes, séparés par un point-virgule dans la stratégie.

## 15.2 Construire les GPO

La tentation est de faire une GPO par cas, avec tous les réglages dedans. Au bout d'un an, il en existe douze, presque identiques, et personne ne sait laquelle fait quoi. Séparer ce qui est commun de ce qui varie rend l'ensemble lisible :

| GPO | Contenu | Liée à |
|---|---|---|
| **MAJ-Commun** | adresse du WSUS, interdiction de contourner, source par type, fréquence de recherche | le domaine, ou postes + serveurs + contrôleurs |
| **MAJ-Postes** | installation à midi, échéances, grâce | OU des postes |
| **MAJ-Serveurs** | télécharger et notifier (3 ou 7) | OU des serveurs, OU *Domain Controllers* |
| **MAJ-Cible-…** | le seul nom du groupe | l'OU correspondante, ou un groupe de sécurité |

Dans l'éditeur, les réglages se trouvent sous *Configuration ordinateur > Stratégies > Modèles d'administration > Composants Windows > Windows Update*. Le même résultat en PowerShell, utile pour une maquette ou pour documenter :

```powershell
Import-Module GroupPolicy
$wu = 'HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate'
$au = "$wu\AU"
$url = 'https://wsus.orian.local:8531'

function Set-Reglage($Gpo, $Cle, $Nom, $Type, $Valeur) {
    Set-GPRegistryValue -Name $Gpo -Key $Cle -ValueName $Nom -Type $Type -Value $Valeur | Out-Null
}

# --- MAJ-Commun
New-GPO 'MAJ-Commun' | Out-Null
Set-Reglage 'MAJ-Commun' $wu 'WUServer'       String $url
Set-Reglage 'MAJ-Commun' $wu 'WUStatusServer' String $url
Set-Reglage 'MAJ-Commun' $au 'UseWUServer'    DWord  1
Set-Reglage 'MAJ-Commun' $wu 'DoNotConnectToWindowsUpdateInternetLocations' DWord 1
foreach ($t in 'Feature', 'Quality', 'Driver', 'Other') {      # tout vient de WSUS
    Set-Reglage 'MAJ-Commun' $wu "SetPolicyDrivenUpdateSourceFor${t}Updates" DWord 1
}

# --- MAJ-Postes : installation chaque jour à 12 h, puis échéance
New-GPO 'MAJ-Postes' | Out-Null
Set-Reglage 'MAJ-Postes' $au 'NoAutoUpdate'         DWord 0
Set-Reglage 'MAJ-Postes' $au 'AUOptions'            DWord 4
Set-Reglage 'MAJ-Postes' $au 'ScheduledInstallDay'  DWord 0
Set-Reglage 'MAJ-Postes' $au 'ScheduledInstallTime' DWord 12

# --- MAJ-Serveurs : télécharger, puis attendre une décision
New-GPO 'MAJ-Serveurs' | Out-Null
Set-Reglage 'MAJ-Serveurs' $au 'NoAutoUpdate' DWord 0
Set-Reglage 'MAJ-Serveurs' $au 'AUOptions'    DWord 3

# --- Le groupe WSUS, un par GPO de ciblage
New-GPO 'MAJ-Cible-Postes-Pilote' | Out-Null
Set-Reglage 'MAJ-Cible-Postes-Pilote' $wu 'TargetGroupEnabled' DWord  1
Set-Reglage 'MAJ-Cible-Postes-Pilote' $wu 'TargetGroup'        String 'Postes-Pilote'

# --- Lier
New-GPLink 'MAJ-Commun' -Target 'OU=Postes,DC=orian,DC=local'
```


Les échéances se règlent plus sûrement dans l'éditeur que par registre, car leurs noms ont changé avec Windows 11 22H2 (Ch.9). Si les réglages récents n'apparaissent pas, le **magasin central** des modèles d'administration du domaine est trop ancien : y copier les fichiers ADMX de la dernière version de Windows 11.

> ⚠️ **Piège — Écrire le réglage de source sans l'éditeur**
>
> Les valeurs `SetPolicyDrivenUpdateSourceFor…` posées directement dans le registre local d'une machine ne suffisent pas : il faut aussi `UseUpdateClassPolicySource=1` sous la clé `AU`[^w15-mix]. L'éditeur de stratégie s'en charge tout seul. C'est un cas typique de réglage visible dans le registre et pourtant sans effet.

## 15.3 Raccorder une première machine

Commencer par **une seule** machine, dont on suit chaque étape, avant d'attacher la GPO à une OU entière.

```powershell
# Sur le poste
gpupdate /force
gpresult /scope computer /r | Select-String 'MAJ-'       # les GPO attendues sont-elles là ?
Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate' |
    Select-Object WUServer, TargetGroup, TargetGroupEnabled
Test-NetConnection wsus.orian.local -Port 8531
Test-NetConnection wsus.orian.local -Port 8530           # nécessaire aussi, même en HTTPS
(New-Object -ComObject Microsoft.Update.AutoUpdate).DetectNow()
```


En HTTPS, **les deux ports** doivent être joignables : les échanges passent par le port sécurisé 8531, mais les fichiers eux-mêmes sont téléchargés en HTTP sur 8530. Ce n'est pas une faiblesse, car leur empreinte a été reçue par le canal chiffré et chaque paquet est signé[^w15-tls].

La machine apparaît dans la console en quelques minutes, d'abord sans état, « pas encore signalé ». Elle envoie son premier rapport après une recherche complète, qui peut prendre une heure. Vérifier alors trois choses : elle est **dans le bon groupe**, sa **version** est la bonne, son **dernier rapport** est récent.

```powershell
# Sur le serveur
Get-WsusComputer -NameIncludes 'PC-TEST' |
    Select-Object FullDomainName, OSDescription, RequestedTargetGroupName, LastSyncTime, LastReportedStatusTime
```


## 15.4 La première mise à jour, de bout en bout

Choisir une mise à jour **sans risque et sans redémarrage** pour éprouver la chaîne, par exemple Microsoft Edge ou une cumulative .NET. Puis suivre le trajet, en vérifiant chaque étape à l'endroit où elle se passe :

| Étape | Où regarder | Ce qu'on doit voir |
|---|---|---|
| 1. Approuver pour `Postes-Pilote` | console, clic droit > *Approuver* | *Installer* sur ce groupe seul |
| 2. Téléchargement par le serveur | volet de détail, puis `D:\WSUS\WsusContent` | l'icône de téléchargement disparaît |
| 3. Recherche du poste | *Paramètres > Windows Update* | la mise à jour est listée |
| 4. Téléchargement par le poste | événement **44** (journal *Système*) | début du téléchargement |
| 5. Installation | événements **43** puis **19** | début, puis réussite |
| 6. Rapport | console, état du poste | *Installée* |

Le délai entre 5 et 6 étonne : le poste envoie son rapport après coup, parfois au contact suivant. Une console qui affiche encore « nécessaire » deux heures après une installation réussie n'est pas en panne.

```powershell
# Approuver en PowerShell, pour un groupe précis
$maj = $wsus.SearchUpdates('.NET Framework') |
    Where-Object { -not $_.IsSuperseded -and -not $_.IsDeclined -and $_.Title -match 'Windows 11' } |
    Sort-Object CreationDate | Select-Object -Last 1
$groupe = $wsus.GetComputerTargetGroups() | Where-Object Name -eq 'Postes-Pilote'
$maj.Title                                   # relire avant d'approuver
$maj.Approve('Install', $groupe)
```


Seulement quand cette première mise à jour est passée, approuver la **cumulative** du mois pour le pilote, laisser la machine redémarrer et contrôler la preuve qui compte : le numéro **UBR** (Ch.3).

## 15.5 Étendre au reste du parc

Le raccordement se fait par paliers : la machine de test, puis une dizaine, puis une OU, puis le reste. Entre chaque palier, une journée d'attente permet de voir les recherches arriver. Brancher 3 000 machines le même matin provoque 3 000 **premières recherches**, les plus lourdes, au même moment.

À la fin, la question n'est plus « combien de machines dans WSUS ? » mais « **lesquelles manquent ?** ». La réponse vient d'un croisement avec une liste indépendante, l'annuaire ou l'inventaire :

```powershell
# Machines actives dans l'annuaire mais inconnues de WSUS
$limite = (Get-Date).AddDays(-30)
$ad = Get-ADComputer -Filter { Enabled -eq $true -and LastLogonDate -gt $limite } -Properties LastLogonDate |
    ForEach-Object { $_.Name.ToLower() }
$connues = (Get-WsusServer).GetComputerTargets() | ForEach-Object { ($_.FullDomainName -split '\.')[0].ToLower() }
Compare-Object $ad $connues | Where-Object SideIndicator -eq '<=' | Select-Object -ExpandProperty InputObject
```


Avec des réplicas, exécuter la comparaison en réunissant les machines de **tous** les serveurs, faute de quoi les postes des autres sites paraîtront absents.

## 15.6 Si une machine n'apparaît pas

Reprendre la chaîne dans l'ordre, sans sauter d'étape :

1. **La stratégie est-elle reçue ?** `gpresult`. Sinon : mauvaise OU, filtrage, poste hors ligne.
2. **L'adresse est-elle exacte ?** `http` ou `https`, port, `UseWUServer=1`.
3. **Le serveur est-il joignable ?** DNS, 8530 et 8531, pare-feu, certificat approuvé.
4. **IIS répond-il ?** pool démarré, code 200 dans les journaux IIS.
5. **Le poste cherche-t-il ?** `Get-WindowsUpdateLog`, ligne du serveur utilisé.
6. **Est-il masqué par un autre ?** Même `SusClientId` qu'un poste cloné (Ch.13).
7. **Est-il rangé ailleurs ?** Groupe des non attribués, autre réplica.

> 🧵 **Fil rouge — Mardi 24 mars 2026**
>
> Un lot de 80 portables neufs arrive au siège. Une semaine plus tard, WSUS n'en montre que trois, dont le nom change à chaque actualisation. Inès pense à un problème de réseau ; la liste de vérification l'arrête au point 6 : les 80 machines partagent le même `SusClientId`. Le prestataire qui a préparé l'image n'avait pas exécuté Sysprep. La correction prend un script de quatre lignes poussé par GPO, et la cause une phrase dans le contrat : « image généralisée, preuve à l'appui ». Elle ajoute un contrôle mensuel qui compare l'annuaire à WSUS. Le premier passage révèle 47 machines dont personne n'avait remarqué l'absence.

> 📌 **À retenir**
>
> - Peu de groupes ; « non attribués » doit rester vide.
> - Une GPO commune, une par population, une par groupe cible ; ne pas oublier *Domain Controllers*.
> - En HTTPS, les clients ont besoin de 8531 **et** de 8530.
> - Raccorder par paliers ; suivre une première mise à jour étape par étape.
> - Le vrai contrôle : les machines que l'annuaire connaît et que WSUS ne voit pas.

[^w15-mix]: Microsoft Learn, [Use Windows Update client policies and WSUS together](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-wsus).
[^w15-tls]: Microsoft Learn, [Configure WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus), section consacrée à TLS.

---
