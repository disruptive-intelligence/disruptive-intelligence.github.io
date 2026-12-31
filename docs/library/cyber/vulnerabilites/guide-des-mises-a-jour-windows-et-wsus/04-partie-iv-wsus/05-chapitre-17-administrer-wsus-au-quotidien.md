---
title: Chapitre 17 — Administrer WSUS au quotidien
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
> - Une **vue** de la console est un filtre enregistré sur la liste des mises à jour.
> - L'**API** de WSUS est l'ensemble des fonctions que la console utilise ; PowerShell y accède aussi, et peut faire tout ce que fait la console, et davantage.
> - Une **tâche planifiée** exécute un programme à heure fixe, même sans utilisateur connecté.

Le chapitre précédent décrit le rythme du mois. Celui-ci rassemble les gestes qui reviennent entre-temps : retrouver une mise à jour parmi des milliers, sortir un chiffre fiable, traiter une demande imprévue, et automatiser ce qui peut l'être sans perdre la main.

## 17.1 Se faire une console utile

Par défaut, la console montre toutes les mises à jour dans l'ordre où elles sont venues. Deux aménagements la rendent exploitable en cinq minutes.

D'abord, les **colonnes** : clic droit sur l'en-tête de la liste, puis ajouter *Remplacement* (l'icône qui indique si la mise à jour en remplace d'autres ou est elle-même remplacée), *Date de publication* et *Numéro de l'article de la Base de connaissances*. Ensuite, des **vues personnalisées** (*Mises à jour > Nouvelle vue*), qui combinent classification, produit, groupe approuvé et date de synchronisation :

| Vue | Critères | Sert à |
|---|---|---|
| Sécurité du mois | classification *Sécurité* + synchronisées depuis 30 jours | le Patch Tuesday |
| Edge | produit *Microsoft Edge* | les deux passes hebdomadaires |
| Serveurs | produits *Windows Server* | la préparation des fenêtres |
| Approuvées pour le pilote | approuvées pour `Postes-Pilote` | ce qui attend une décision de production |

Dans chaque vue, le filtre du haut croise **approbation** et **état**. Le couple *Non approuvées* + *Nécessaires* répond à la question de tous les jours : qu'est-ce que mes machines réclament et que je n'ai pas encore décidé ?

L'icône de remplacement se lit d'un coup d'œil : un carré bleu **au sommet** signifie que la mise à jour en remplace d'autres sans être remplacée, donc que c'est **la bonne**. Au milieu ou en bas, elle est dépassée.

## 17.2 Le socle PowerShell

Le module `UpdateServices` compte une quinzaine de commandes[^w17-mod]. Les plus utiles se retiennent par paire : ce qu'on lit, ce qu'on change.

| Objet | Lire | Modifier |
|---|---|---|
| Serveur | `Get-WsusServer` | `Set-WsusServerSynchronization` |
| Mises à jour | `Get-WsusUpdate` | `Approve-WsusUpdate`, `Deny-WsusUpdate` |
| Machines | `Get-WsusComputer` | `Add-WsusComputer` (ajout à un groupe) |
| Produits | `Get-WsusProduct` | `Set-WsusProduct` |
| Classifications | `Get-WsusClassification` | `Set-WsusClassification` |
| Entretien | | `Invoke-WsusServerCleanup` |

Pour le reste (créer un groupe, chercher par titre, lire l'état d'une machine), on passe par l'objet que renvoie `Get-WsusServer`, qui donne accès à toute l'API. C'est le cas des exemples ci-dessous.

```powershell
# Depuis un poste d'administration, vers un serveur en HTTPS
$wsus = Get-WsusServer -Name wsus.orian.local -PortNumber 8531 -UseSsl

# Une mise à jour précise, avec ses liens de remplacement
$kb = $wsus.SearchUpdates('5135566') | Where-Object { -not $_.IsDeclined }
$kb | Select-Object Title, CreationDate, IsSuperseded, IsApproved, State
$kb[0].GetRelatedUpdates('UpdatesSupersededByThisUpdate') | Select-Object Title   # ce qu'elle remplace

# Qui a approuvé quoi, et pour quel groupe ?
$kb[0].GetUpdateApprovals() | Select-Object CreationDate, AdministratorName, Action,
    @{n='Groupe'; e={ $wsus.GetComputerTargetGroup($_.ComputerTargetGroupId).Name }}
```


Cette dernière commande répond à une question d'audit fréquente. Elle suppose que chacun travaille avec **son propre compte** : si tout le monde se connecte avec le compte partagé `admin`, l'historique ne prouve rien.

## 17.3 Un rapport de conformité que l'on comprend

Les rapports intégrés conviennent pour regarder une machine ou une mise à jour. Pour un indicateur mensuel, mieux vaut construire le tableau soi-même, afin de savoir exactement ce qu'il compte.

```powershell
# Par machine : que manque-t-il parmi ce qui est APPROUVÉ pour son groupe ?
$wsus   = Get-WsusServer
$limite = (Get-Date).ToUniversalTime().AddDays(-14)

$rapport = foreach ($g in $wsus.GetComputerTargetGroups() | Where-Object Name -match '^(Postes|Serveurs)-') {
    $portee = New-Object Microsoft.UpdateServices.Administration.UpdateScope
    $portee.ApprovedStates = 'LatestRevisionApproved'
    [void]$portee.ApprovedComputerTargetGroups.Add($g)

    foreach ($m in $g.GetComputerTargets()) {
        $s = $m.GetUpdateInstallationSummary($portee)
        $manque = $s.NotInstalledCount + $s.DownloadedCount
        [pscustomobject]@{
            Groupe  = $g.Name
            Machine = $m.FullDomainName
            Etat    = if     ($m.LastReportedStatusTime -lt $limite) { 'muette' }
                      elseif ($s.FailedCount)                        { 'échec' }
                      elseif ($s.InstalledPendingRebootCount)        { 'redémarrage attendu' }
                      elseif ($manque)                               { 'en cours' }
                      else                                           { 'conforme' }
            Manque  = $manque
            Echecs  = $s.FailedCount
            Rapport = $m.LastReportedStatusTime.ToLocalTime()
        }
    }
}

$rapport | Group-Object Groupe, Etat | Select-Object Count, Name | Sort-Object Name
$rapport | Where-Object Etat -ne 'conforme' |
    Export-Csv C:\Rapports\ecarts.csv -NoTypeInformation -Delimiter ';' -Encoding UTF8
```


L'ordre des tests n'est pas indifférent. Une machine **muette** est classée ainsi avant toute autre chose, parce que ses autres chiffres sont périmés : une machine « conforme » dont le dernier rapport date de deux mois ne l'est pas, elle l'était. Et les machines *en cours* ne sont pas des échecs ; elles le deviennent si elles y sont encore après l'échéance.

> ⚠️ **Piège — Le pourcentage qui baisse quand on travaille bien**
>
> Le jour d'une approbation, la conformité **chute** : hier, rien ne manquait ; aujourd'hui, tout le monde a une mise à jour en attente. Un indicateur se mesure donc toujours **à la même date du cycle** (J+22 chez ORIAN) ; sinon, la courbe ne montre que le calendrier.

## 17.4 Importer une mise à jour depuis le catalogue

Certaines mises à jour, notamment des correctifs hors cycle ou des préversions, ne sont publiées que sur le **Microsoft Update Catalog**. WSUS sait les importer, mais il n'accepte pas un fichier `.msu` téléchargé à la main : il faut lui donner l'**UpdateID**, l'identifiant de la mise à jour dans le catalogue.

L'ancien bouton d'import de la console reposait sur Internet Explorer et ne fonctionne plus. Microsoft le remplace par un script, `ImportUpdateToWSUS.ps1`, fourni dans sa documentation[^w17-cat] :

1. ouvrir le catalogue, chercher la KB, cliquer sur le titre de la ligne qui correspond à la bonne version et à la bonne architecture ;
2. relever l'**UpdateID** dans l'onglet *Vue d'ensemble* ou dans l'adresse de la page ;
3. exécuter le script sur le WSUS amont.

```powershell
.\ImportUpdateToWSUS.ps1 -WsusServer wsus.orian.local -PortNumber 8531 -UseSsl -UpdateId '<GUID>'
```


La mise à jour apparaît ensuite dans la console comme les autres : elle reste à approuver. Une erreur de connexion à cette étape vient souvent de TLS : le serveur doit autoriser .NET à utiliser le chiffrement récent (`SchUseStrongCrypto=1`), puis redémarrer les services WSUS et IIS.

## 17.5 Les règles d'approbation automatique

Une règle dit : « quand une mise à jour de telle classification et de tel produit arrive, l'approuver pour tel groupe ». Bien utilisée, elle supprime un geste répétitif. Mal utilisée, elle supprime le contrôle. Le critère est simple : **automatiser ce que l'on approuverait toujours sans lire**.

| Automatiser | Laisser manuel |
|---|---|
| définitions Defender, tous les groupes | cumulatives pour la production |
| Edge vers le groupe test Edge | tout ce qui vise les serveurs |
| cumulatives vers l'équipe informatique (quelques postes) | *Upgrades*, *Drivers* |

```powershell
$regle = $wsus.CreateInstallApprovalRule('Edge vers groupe test')

$cat = New-Object Microsoft.UpdateServices.Administration.UpdateCategoryCollection
[void]$cat.Add(($wsus.GetUpdateCategories() | Where-Object Title -eq 'Microsoft Edge'))
$regle.SetCategories($cat)

$grp = New-Object Microsoft.UpdateServices.Administration.ComputerTargetGroupCollection
[void]$grp.Add(($wsus.GetComputerTargetGroups() | Where-Object Name -eq 'Test-Edge'))
$regle.SetComputerTargetGroups($grp)

$regle.Enabled = $true
$regle.Save()          # agit sur les prochaines synchronisations
# $regle.ApplyRule()   # l'appliquerait aussi à tout ce qui est déjà dans la base
```


`ApplyRule()` est la ligne dangereuse : elle applique la règle **rétroactivement**, donc approuve potentiellement des centaines de mises à jour anciennes. Elle est ici en commentaire volontairement.

## 17.6 Regarder dans SUSDB sans l'abîmer

La base contient plus d'informations que la console n'en montre, et certains diagnostics passent par elle. La règle est de **lire** par des requêtes, de **modifier** par la console, l'API ou les scripts publiés par Microsoft, jamais par une écriture improvisée.

```powershell
# Interroger SUSDB sur WID, sans installer d'outil SQL
function Invoke-SusDb([string]$Sql) {
    $cn = New-Object System.Data.SqlClient.SqlConnection `
        'Server=np:\\.\pipe\MICROSOFT##WID\tsql\query;Database=SUSDB;Integrated Security=True'
    $cn.Open()
    try {
        $cmd = $cn.CreateCommand(); $cmd.CommandText = $Sql; $cmd.CommandTimeout = 0
        $t = New-Object System.Data.DataTable; $t.Load($cmd.ExecuteReader()); $t
    } finally { $cn.Close() }
}

# Taille des fichiers de la base
Invoke-SusDb "SELECT name, CAST(size * 8 / 1024 AS int) AS Mo FROM sys.database_files"

# Mises à jour remplacées et pas encore refusées : le thermomètre de l'entretien
Invoke-SusDb "SELECT COUNT(UpdateID) AS remplacees FROM vwMinimalUpdate WHERE IsSuperseded = 1 AND Declined = 0"
```


Le second nombre résume l'état de santé du serveur. Microsoft situe le seuil d'alerte autour de **1 500** : au-delà, les recherches des clients ralentissent nettement[^w17-maint]. Pour savoir quelle base un serveur utilise, lire la valeur `SQLServerName` sous `HKLM\SOFTWARE\Microsoft\Update Services\Server\Setup`.

## 17.7 Refuser les remplacées avec un délai de sécurité

L'assistant de nettoyage refuse les mises à jour remplacées, mais selon des critères prudents qui en laissent beaucoup. Le script de Microsoft `Decline-SupersededUpdatesWithExclusionPeriod.ps1` va au bout, avec un paramètre utile : il **épargne les plus récentes**, le temps que la production ait reçu la nouvelle version[^w17-maint].

```powershell
# D'abord compter, sans rien refuser
.\Decline-SupersededUpdatesWithExclusionPeriod.ps1 -UpdateServer wsus.orian.local -Port 8530 -SkipDecline

# Puis refuser celles qui sont remplacées depuis plus de 60 jours
.\Decline-SupersededUpdatesWithExclusionPeriod.ps1 -UpdateServer wsus.orian.local -Port 8530 -ExclusionPeriod 60
```


![Sortie du script en mode simulation : 2 017 mises à jour, 956 remplacées, 893 depuis plus de 60 jours, aucune refusée](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-refus-simulation.webp)

*Le premier passage, en simulation. Le script compte 893 mises à jour à refuser et ne touche à rien (« SkipDecline flag is set to True »). Il écrit aussi la liste dans un fichier CSV, à relire avant de recommencer sans l'option. Image : Microsoft, documentation [WSUS maintenance guide](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-maintenance-guide), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Le délai a une raison concrète. Le lendemain du Patch Tuesday, la cumulative du mois précédent devient « remplacée », alors que la production l'attend peut-être encore. La refuser ce jour-là laisserait ces machines sans aucune mise à jour approuvée. En cas d'erreur, un refus s'annule : *Approuver*, puis *Non approuvée*.

Dans une hiérarchie, l'ordre est contre-intuitif : on **refuse du haut vers le bas** (l'amont d'abord, les réplicas suivent) et l'on **nettoie du bas vers le haut** (les réplicas d'abord).

## 17.8 Planifier l'entretien

Les trois opérations du mois s'automatisent bien, à condition qu'elles ne se chevauchent pas et qu'aucune synchronisation ne tombe au milieu.

| Heure | Tâche | Où |
|---|---|---|
| 22 h | sauvegarde de SUSDB | tous |
| 0 h | refus des remplacées | amont |
| 1 h | nettoyage | réplicas, puis amont |
| 4 h | réindexation | tous |

```powershell
$action = New-ScheduledTaskAction -Execute 'powershell.exe' `
    -Argument '-NoProfile -ExecutionPolicy Bypass -File C:\Scripts\Entretien-WSUS.ps1'
$quand  = New-ScheduledTaskTrigger -Daily -At 22:00
Register-ScheduledTask -TaskName 'WSUS - entretien' -Action $action -Trigger $quand -User 'SYSTEM' -RunLevel Highest
```


La tâche est lancée **tous les soirs**, et c'est le script qui décide s'il est temps d'agir. Le planificateur de Windows ne sait pas dire « 22 jours après le Patch Tuesday », et « le quatrième mercredi » tomberait à côté certains mois (Ch.6). Quelques lignes en tête de script règlent la question :

```powershell
# En tête de Entretien-WSUS.ps1 : ne continuer qu'à J+22
$il22 = (Get-Date).Date.AddDays(-22)
$estPatchTuesday = $il22.DayOfWeek -eq 'Tuesday' -and $il22.Day -in 8..14
if (-not $estPatchTuesday) { return }
```


Une tâche planifiée qui échoue ne prévient personne. Faire écrire au script un **journal daté** et vérifier sa présence dans la checklist mensuelle : une ligne à cocher, dix secondes. Sans cela, on découvre l'arrêt de l'entretien un an plus tard, par une erreur 503.

## 17.9 `wsusutil`, les commandes à connaître

L'outil se trouve dans `C:\Program Files\Update Services\Tools`[^w17-util].

| Commande | Usage |
|---|---|
| `checkhealth` | lance un bilan complet ; **le résultat est dans le journal *Application***, pas à l'écran |
| `reset` | vérifie chaque fichier attendu et retélécharge les manquants ; long, sans danger pour les approbations |
| `movecontent <dossier> <journal>` | déplace WsusContent vers un autre volume |
| `configuressl <nom>` | enregistre le nom du certificat après le passage en HTTPS |
| `listinactiveapprovals` / `removeinactiveapprovals` | approbations devenues sans effet après un changement de langues |
| `export` / `import` | réseau isolé (Ch.18) |

```powershell
& 'C:\Program Files\Update Services\Tools\wsusutil.exe' checkhealth
Get-WinEvent -FilterHashtable @{LogName='Application'; ProviderName='Windows Server Update Services'} -MaxEvents 10 |
    Format-Table TimeCreated, Id, LevelDisplayName, Message -Wrap
```


> 🧵 **Fil rouge — Mercredi 22 avril 2026**
>
> Claire demande « le taux de conformité » pour le comité du lendemain. La console donne 88 %, le tableur de Karim 97 %, le scanner du SOC 91 %. Personne n'a tort : la console compte toutes les mises à jour, y compris non approuvées ; Karim ne compte que les approuvées ; le scanner cherche des vulnérabilités, pas des KB. Inès écrit la définition au-dessus du tableau : *machines vues depuis moins de 14 jours, ayant installé toutes les mises à jour approuvées pour leur groupe, redémarrage compris, mesurées à J+22*. Le chiffre tombe à 94 %. Claire préfère ce 94 % expliqué au 97 % de la veille.

> 📌 **À retenir**
>
> - Quatre vues bien choisies et la colonne *Remplacement* rendent la console utilisable.
> - Un indicateur = une définition écrite, mesurée toujours au même jour du cycle.
> - Import du catalogue : UpdateID et script Microsoft, pas de `.msu`.
> - Automatiser seulement ce qu'on approuverait sans lire ; se méfier de `ApplyRule()`.
> - Refuser de haut en bas, nettoyer de bas en haut ; seuil d'alerte : 1 500 remplacées non refusées.

[^w17-mod]: Microsoft Learn, [Module UpdateServices](https://learn.microsoft.com/en-us/powershell/module/updateservices/).
[^w17-cat]: Microsoft Learn, [WSUS and the Microsoft Update Catalog](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/manage/wsus-and-the-catalog-site), qui contient le script complet.
[^w17-maint]: Microsoft Learn, [WSUS maintenance guide](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-maintenance-guide).
[^w17-util]: Microsoft, [Manage WSUS from the command line](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd939838(v=ws.10)). Page ancienne ; les commandes citées existent toujours.

---
