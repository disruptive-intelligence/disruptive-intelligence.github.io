---
title: Chapitre 14 — Installer et configurer WSUS pas à pas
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
> - Un **rôle** est une fonction qu'on ajoute à Windows Server (serveur web, DNS, WSUS). On l'installe par le *Gestionnaire de serveur* ou par PowerShell.
> - La **synchronisation** est la copie du catalogue de Microsoft vers la base de WSUS.
> - Les commandes de ce chapitre se lancent sur le serveur WSUS, dans une console **Windows PowerShell 5.1 élevée**.

Monter un WSUS une fois, même sur une machine virtuelle jetable, apprend plus sur son fonctionnement que des mois à cliquer dans une console installée par un autre. Le chapitre suit l'ordre réel : prévoir, installer, finaliser, choisir ce qu'on synchronise, contrôler.

## 14.1 Prévoir avant d'installer

**La machine.** Un serveur membre du domaine, dédié à ce rôle, sur **Windows Server 2025** pour une installation neuve : c'est la dernière version à le proposer, et elle est prise en charge jusqu'en 2034 (Ch.13). On n'installe WSUS ni sur un contrôleur de domaine, ni sur un serveur qui héberge déjà une application web.

**Les ressources.** Les minimums de Microsoft sont modestes (un processeur à 1,4 GHz, 2 Go de mémoire en plus de ceux du système)[^w14-plan]. Pour un usage confortable :

| Parc | Processeur | Mémoire | Disque de contenu | Base |
|---|---|---|---|---|
| maquette, quelques machines | 2 cœurs | 6 à 8 Go | 60 à 100 Go | WID |
| jusqu'à 500 postes | 4 cœurs | 12 à 16 Go | 200 à 300 Go | WID |
| jusqu'à quelques milliers | 4 à 8 cœurs | 16 à 32 Go | 400 Go et plus | WID ou SQL Server |

Ces valeurs sont des ordres de grandeur issus de la pratique ; seul le disque est vraiment difficile à corriger après coup. Microsoft demande de prévoir **10 Go de plus par version de Windows et par architecture** depuis le passage au format UUP[^w14-plan].

**Le disque.** Mettre le contenu sur un **volume séparé** (par exemple `D:`), formaté en NTFS. Si WsusContent remplit le disque système, c'est tout le serveur qui s'arrête, pas seulement les mises à jour.

**La base.** WID convient à plusieurs milliers de clients, avec des performances comparables à SQL Server sur un serveur unique. SQL Server se justifie si l'entreprise en a déjà un administré et sauvegardé, ou si plusieurs WSUS doivent partager une base. SQL Server Express est à éviter : sa base est limitée à 10 Go.

**Le réseau.** Seul le premier serveur a besoin d'Internet, en sortie, sur les ports 80 et 443. Donner à l'équipe réseau des **noms de domaine**, jamais des adresses IP, car celles-ci changent sans préavis[^w14-conf] :

```
*.windowsupdate.microsoft.com      *.update.microsoft.com
*.windowsupdate.com                *.delivery.mp.microsoft.com
download.microsoft.com             go.microsoft.com
wustat.windows.com                 ntservicepack.microsoft.com
```


Si le proxy de l'entreprise **déchiffre le trafic** pour l'inspecter, ces domaines doivent en être exclus.

## 14.2 Installer le rôle

Dans le *Gestionnaire de serveur*, l'assistant d'ajout de rôles suffit. Deux écrans demandent un choix : les **services de rôle** (*WID Connectivity* ou *SQL Server Connectivity*, jamais les deux) et le **chemin du contenu**.

![Assistant d’ajout de rôles : la case Windows Server Update Services est cochée dans la liste des rôles](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-install-role.webp)

*L'ajout du rôle. Le serveur web IIS et les autres dépendances sont proposés automatiquement : les accepter. Image : Microsoft, documentation [Configure a shared SUSDB](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-configure-shared-database), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

![Assistant d’ajout de rôles : choix entre WID Connectivity et SQL Server Connectivity](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-install-base.webp)

*Le choix de la base, ici SQL Server. Pour une installation simple, cocher « WID Connectivity » à la place. Image : Microsoft, même source, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

En PowerShell, la même chose tient en deux commandes. La seconde, `postinstall`, est l'étape qu'on oublie : elle crée la base, le site web et le dossier de contenu. Sans elle, le rôle est installé mais rien ne fonctionne.

```powershell
# 1. Le rôle, avec sa console et son module PowerShell (base WID par défaut)
Install-WindowsFeature UpdateServices -IncludeManagementTools

# 2. La finalisation : quelques minutes
New-Item D:\WSUS -ItemType Directory -Force | Out-Null
& 'C:\Program Files\Update Services\Tools\wsusutil.exe' postinstall CONTENT_DIR=D:\WSUS
```


Avec un SQL Server, installer `UpdateServices-Services` et `UpdateServices-DB` à la place de `UpdateServices`, puis indiquer l'instance à la finalisation :

```powershell
Install-WindowsFeature UpdateServices-Services, UpdateServices-DB -IncludeManagementTools
& 'C:\Program Files\Update Services\Tools\wsusutil.exe' postinstall SQL_INSTANCE_NAME="<serveur>\<instance>" CONTENT_DIR=D:\WSUS
```


> ⚠️ **Piège — « Post-installation » en échec**
>
> Le message à l'écran est vague, le journal ne l'est pas : il se trouve dans `%TEMP%`, sous le nom `WSUS_PostInstall_*.log`. Les causes habituelles sont une réinstallation sur une base existante, un chemin de contenu inaccessible, ou une restriction de sécurité sur le compte de WID. Lire ce journal avant de désinstaller quoi que ce soit.

## 14.3 Contrôler que tout est en place

```powershell
# Les services
Get-Service WsusService, W3SVC, 'MSSQL$MICROSOFT##WID' | Format-Table Name, Status, StartType

# Le site et son pool
Import-Module WebAdministration
Get-WebBinding -Name 'WSUS Administration' | Select-Object protocol, bindingInformation
Get-WebAppPoolState WsusPool

# Le port écoute, et le pare-feu de Windows l'autorise
Get-NetTCPConnection -LocalPort 8530 -State Listen
Get-NetFirewallRule | Where-Object DisplayName -match 'Update Services|WSUS' | Format-Table DisplayName, Enabled, Direction

# Le serveur répond à PowerShell
Get-WsusServer
```


Le module affiche le nom du serveur et le port : la base, le site et l'API fonctionnent. Appliquer ensuite tout de suite les **réglages du pool IIS** du Ch.16, sans attendre la première panne, puis installer les dernières cumulatives **sur le serveur lui-même**.

## 14.4 La première configuration

Au premier lancement, la console ouvre un assistant. Il pose les questions dans cet ordre, et aucune réponse n'est définitive.

1. **Source** : Microsoft Update pour un serveur seul ou en tête, un autre WSUS pour un serveur aval.
2. **Proxy**, si nécessaire. Attention : un proxy réservé au HTTPS se déclare à part, avec `wsusutil ConfigureSSLproxy`.
3. **Connexion** : *Start Connecting* télécharge la liste des produits. Quelques minutes.
4. **Langues** : l'**anglais toujours**, plus celles du parc. Beaucoup de mises à jour n'existent qu'en anglais ou « toutes langues ». Restreindre les langues sur un serveur amont les restreint aussi pour tous les serveurs aval.
5. **Produits** : le minimum. C'est le choix qui pèse le plus sur la santé future de la base.
6. **Classifications** : voir Ch.5 et Ch.13. Ni *Drivers*, ni *Upgrades* au départ.
7. **Planification** : manuelle au début, automatique une fois le contenu vérifié.

Deux noms de produits déroutent. Windows Server 2022 s'appelle *Microsoft Server operating system-21H2* et Server 2025 *Microsoft Server Operating System-24H2* ; et les cumulatives **.NET Framework** arrivent avec le produit Windows correspondant, pas sous un nom à part.

```powershell
# La même configuration en PowerShell, reproductible
$wsus = Get-WsusServer
Set-WsusServerSynchronization -SyncFromMU

$conf = $wsus.GetConfiguration()
$conf.AllUpdateLanguagesEnabled = $false
$conf.SetEnabledUpdateLanguages([string[]]@('en', 'fr'))
$conf.OobeInitialized = $true          # marque l'assistant comme terminé
$conf.Save()

# Récupérer d'abord la seule liste des produits
$sync = $wsus.GetSubscription()
$sync.StartSynchronizationForCategoryOnly()
while ($sync.GetSynchronizationStatus() -ne 'NotProcessing') { Start-Sleep 10 }

# Tout décocher, puis cocher le nécessaire
Get-WsusProduct | Set-WsusProduct -Disable
$produits = 'Windows 11', 'Microsoft Server Operating System-24H2', 'Microsoft Edge', 'Microsoft Defender Antivirus'
Get-WsusProduct | Where-Object { $_.Product.Title -in $produits } | Set-WsusProduct

Get-WsusClassification | Set-WsusClassification -Disable
$classes = 'Critical Updates', 'Security Updates', 'Updates', 'Update Rollups', 'Definition Updates'
Get-WsusClassification | Where-Object { $_.Classification.Title -in $classes } | Set-WsusClassification

# Relire ce qui est réellement coché
$sync = $wsus.GetSubscription()
$sync.GetUpdateCategories()      | Select-Object Title
$sync.GetUpdateClassifications() | Select-Object Title
```


Sur un serveur en français, les titres des classifications sont **traduits** (« Mises à jour de la sécurité »). Afficher la liste avec `Get-WsusClassification` avant de filtrer, sinon le script décoche tout et ne recoche rien, sans erreur.

## 14.5 La première synchronisation

```powershell
$sync.StartSynchronization()
$sync.GetSynchronizationProgress()        # avancement
$sync.GetLastSynchronizationInfo() | Select-Object StartTime, EndTime, Result, Error

# Combien de mises à jour dans la base ?
$wsus.GetUpdateCount((New-Object Microsoft.UpdateServices.Administration.UpdateScope))
```


La première dure **d'une à plusieurs heures** : WSUS reçoit des années de catalogue. Les suivantes ne rapportent que les nouveautés et prennent quelques minutes. À ce stade, le dossier de contenu est **presque vide**, ce qui surprend toujours : seules les métadonnées sont arrivées. Les fichiers viendront avec les approbations.

Profiter de cette base neuve pour **refuser** d'emblée ce qui ne servira jamais : architectures absentes du parc (ARM64, x86), préversions, versions de Windows disparues. Une base qui commence propre reste rapide des années.

```powershell
# Voir ce que l'on refuserait, avant de le faire
$aRefuser = $wsus.GetUpdates() | Where-Object {
    -not $_.IsDeclined -and $_.Title -match 'arm64|x86-based|Preview' }
$aRefuser | Group-Object { $_.ProductTitles -join ', ' } | Select-Object Count, Name

# Puis seulement, après relecture :
# $aRefuser | ForEach-Object { $_.Decline() }
```


## 14.6 Les autres réglages à ne pas oublier

- **Synchronisation automatique** : une à quatre fois par jour, dont une en soirée. L'heure est donnée en **UTC** dans l'API, en heure locale dans la console.
- **Notifications par courriel** (*Options > Notifications par courrier électronique*) : un message à chaque synchronisation qui apporte du nouveau, et un rapport d'état hebdomadaire. C'est aussi le moyen le plus simple d'apprendre qu'une synchronisation ne se fait plus.
- **Ciblage** : *Options > Ordinateurs > Utiliser les paramètres de stratégie de groupe*, si les groupes viennent des GPO.
- **Approbations automatiques** : laisser seulement les définitions Defender ; vérifier la règle présente par défaut, désactivée, et la laisser ainsi.
- **Compte d'administration** : ajouter les personnes au groupe local *WSUS Administrators*, et celles qui ne font que lire à *WSUS Reporters*. Personne n'a besoin d'être administrateur du serveur pour approuver.
- **HTTPS** : à prévoir dès l'installation, bien plus facilement qu'après avoir raccordé 3 000 postes (Ch.19).
- **Rapports** : la console demande *Microsoft Report Viewer 2012 Runtime* et son prérequis, les *System CLR Types for SQL Server 2012*. Sans eux, l'entrée *Rapports* affiche une erreur ; le reste fonctionne.

> ✅ **Bonne pratique — Une fiche d'installation**
>
> Noter sur une page : version du système, base et emplacement, chemin du contenu, produits et classifications cochés **avec leur raison**, ports, certificat et date de fin, comptes, tâches planifiées, sauvegarde. C'est cette page qu'on cherchera le jour où il faudra reconstruire le serveur.

> 🧵 **Fil rouge — Vendredi 27 février 2026**
>
> « Tu ne toucheras pas à la production avant d'en avoir cassé un », avait dit Karim. Inès monte donc un WSUS de test sur une VM. Premier essai : elle oublie `postinstall` et cherche une heure pourquoi la console refuse de s'ouvrir. Deuxième essai : elle garde les produits cochés par défaut, et la synchronisation tourne encore le lundi matin. Troisième essai : quatre produits, cinq classifications, deux langues ; la base est prête avant le déjeuner. Elle compare avec la production et compte **61 produits cochés**, dont Windows 7 et Office 2010. La liste de ceux à retirer part au CAB de mars.

> 📌 **À retenir**
>
> - Serveur dédié, Server 2025, contenu sur un volume séparé.
> - Le rôle ne suffit pas : `wsusutil postinstall` crée la base et le site.
> - L'anglais toujours, le moins de produits possible, ni *Drivers* ni *Upgrades*.
> - Première synchronisation : des heures, et un dossier de contenu vide. C'est normal.
> - Régler le pool IIS, HTTPS et les notifications **le jour de l'installation**.

[^w14-plan]: Microsoft Learn, [Plan your WSUS deployment](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/plan/plan-your-wsus-deployment). Les minimums sont ceux de Microsoft ; le tableau par taille de parc est une estimation pratique.
[^w14-conf]: Microsoft Learn, [Configure WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus).

---
