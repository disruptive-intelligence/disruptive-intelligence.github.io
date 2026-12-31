---
title: Chapitre 21 — Mettre à jour les serveurs
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie V — Notre pratique
  - index.md
---

> 🧱 **Les bases**
>
> - Une **fenêtre de maintenance** est un créneau convenu avec le métier, pendant lequel un service peut s'arrêter.
> - Une **dépendance** est un lien entre serveurs : l'application a besoin de la base, qui a besoin de l'annuaire.
> - Un **cluster** est un groupe de serveurs (« nœuds ») qui se relaient : si l'un s'arrête, un autre reprend son service.

Un poste qui rate son redémarrage gêne une personne. Un serveur qui rate le sien arrête un service, parfois à 23 h, avec une équipe réduite pour le relancer. La méthode reste celle du Ch.20 ; ce qui change, c'est la préparation, l'ordre, et la vérification **après**.

## 21.1 Connaître avant de toucher

Quatre informations par serveur suffisent à organiser les vagues. Elles tiennent dans un tableur et valent mieux qu'un outil vide.

| Information | Exemple | Pourquoi |
|---|---|---|
| **Rôle et propriétaire** | paie, Mme X | savoir qui prévenir et qui valide |
| **Criticité** | arrêt toléré : 30 minutes | choisir le créneau |
| **Dépendances** | base SQL-02, partage FS-01 | fixer l'ordre |
| **Retour arrière** | instantané possible, sauvegarde nocturne | savoir quoi faire si ça échoue |

Un serveur dont personne ne connaît le propriétaire n'est pas un serveur sans risque. C'est souvent celui qu'on découvre indispensable vingt minutes après l'avoir redémarré.

## 21.2 Les vagues

L'ordre des vagues combine deux logiques. La **prudence** voudrait commencer par ce qui compte le moins ; l'**exposition** demande de protéger d'abord ce qui est attaquable depuis Internet. Un déroulé qui concilie les deux :

| Vague | Serveurs | Moment |
|---|---|---|
| **1** | test, préproduction, WSUS lui-même | J+8 |
| **2** | exposés à Internet, peu critiques | J+9 à J+10 |
| **3** | applications et fichiers, un site après l'autre | J+15 |
| **4** | critiques : bases, messagerie, clusters | J+15 à J+20, fenêtre dédiée |
| **5** | contrôleurs de domaine, étalés | sur plusieurs nuits |

Ne jamais mettre dans la même vague deux serveurs qui **se remplacent** : les deux contrôleurs d'un même site, les deux nœuds d'un cluster, les deux serveurs derrière le même répartiteur de charge.

À l'intérieur d'une application, l'ordre d'arrêt est l'inverse de l'ordre de démarrage : on arrête le web, puis l'application, puis la base ; on redémarre la base, puis l'application, puis le web.

## 21.3 Avant la fenêtre

La moitié des incidents de maintenance existaient déjà avant. Un contrôle la veille les fait apparaître au bon moment.

- **Redémarrage à blanc** : un serveur qui n'a pas redémarré depuis 300 jours réserve des surprises. S'il est critique, le redémarrer **sans** mise à jour, une semaine plus tôt, sépare les deux risques.
- **Espace libre** : au moins 15 Go sur le volume système.
- **Redémarrage déjà en attente** : à solder d'abord.
- **Sauvegarde** : date et résultat de la dernière, pas seulement son existence.
- **Instantané** pour les machines virtuelles, sauf contrôleurs de domaine et serveurs de bases de données, où l'on suit la méthode de l'éditeur.
- **Supervision** mise en pause, pour ne pas réveiller l'astreinte, et **prévue pour être réactivée**.
- **Accès de secours** : console de l'hyperviseur ou carte d'administration (iLO, iDRAC). Si le réseau ne remonte pas, le Bureau à distance ne servira à rien.

```powershell
# Photographie « avant », à refaire après et à comparer
$dest = 'C:\Maintenance'; New-Item $dest -ItemType Directory -Force | Out-Null
Get-Service | Where-Object Status -eq 'Running' | Select-Object Name |
    Export-Csv "$dest\services-avant.csv" -NoTypeInformation
Get-NetTCPConnection -State Listen | Select-Object LocalPort -Unique | Sort-Object LocalPort |
    Export-Csv "$dest\ports-avant.csv" -NoTypeInformation
Get-PSDrive C | Select-Object @{n='LibreGo'; e={[math]::Round($_.Free/1GB, 1)}}
```


## 21.4 Installer dans la fenêtre

Sur un serveur en « télécharger et notifier », l'administrateur déclenche. Pour quelques machines, la page Windows Update ou, sur une installation *Core*, l'outil **SConfig** suffisent.

![SConfig : menu texte, avec les options 5 Update setting et 6 Install updates](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-sconfig-menu.webp)

*SConfig sur un serveur sans interface graphique. L'option 5 règle le mode, l'option 6 cherche et installe. Image : Microsoft, documentation [Configure Server Core with SConfig](https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-sconfig), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Pour des dizaines de serveurs, on passe par un script. Une difficulté surprend tout le monde la première fois : l'agent Windows Update **refuse de télécharger et d'installer depuis une session PowerShell distante**, avec l'erreur `0x80070005`. La recherche fonctionne, l'installation non. On contourne proprement en créant, sur chaque serveur, une **tâche planifiée locale** exécutée par SYSTEM.

```powershell
# C:\Scripts\Installer-MAJ.ps1 : installe ce que WSUS a approuvé pour ce serveur
param([switch]$Redemarrer)
$session = New-Object -ComObject Microsoft.Update.Session
$trouve  = $session.CreateUpdateSearcher().Search("IsInstalled=0 and IsHidden=0 and Type='Software'")
if ($trouve.Updates.Count -eq 0) { 'Rien à installer'; return }

$liste = New-Object -ComObject Microsoft.Update.UpdateColl
foreach ($u in $trouve.Updates) {
    if (-not $u.EulaAccepted) { $u.AcceptEula() }
    [void]$liste.Add($u); $u.Title
}
$t = $session.CreateUpdateDownloader(); $t.Updates = $liste; [void]$t.Download()
$i = $session.CreateUpdateInstaller();  $i.Updates = $liste; $r = $i.Install()

"Résultat : $($r.ResultCode) (2 = réussite, 3 = partielle, 4 = échec) ; redémarrage : $($r.RebootRequired)"
if ($r.RebootRequired -and $Redemarrer) { shutdown.exe /r /t 60 /c 'Maintenance : mises à jour' }
```


```powershell
# Depuis le poste d'administration : programmer la fenêtre de ce soir sur une vague
$vague = Get-Content C:\Maintenance\vague3.txt
Invoke-Command -ComputerName $vague -ScriptBlock {
    $a = New-ScheduledTaskAction -Execute 'powershell.exe' `
         -Argument '-NoProfile -ExecutionPolicy Bypass -File C:\Scripts\Installer-MAJ.ps1 -Redemarrer'
    $q = New-ScheduledTaskTrigger -Once -At '21:00'
    Register-ScheduledTask -TaskName 'Maintenance-MAJ' -Action $a -Trigger $q -User 'SYSTEM' -RunLevel Highest -Force | Out-Null
}
```


Le dossier `C:\Scripts` doit être **modifiable par les seuls administrateurs** : un script exécuté par SYSTEM et modifiable par un utilisateur est une élévation de privilèges offerte.

## 21.5 Après : la vérification qui compte

« Le serveur répond au ping » n'est pas une vérification. Trois niveaux sont nécessaires : le **système** a redémarré avec le bon niveau de correctif, les **services** sont revenus, l'**application** répond à un vrai utilisateur.

```powershell
$vague = Get-Content C:\Maintenance\vague3.txt
Invoke-Command -ComputerName $vague -ErrorAction SilentlyContinue -ErrorVariable injoignables -ScriptBlock {
    $v  = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
    $os = Get-CimInstance Win32_OperatingSystem
    [pscustomobject]@{
        Niveau      = "$($v.CurrentBuild).$($v.UBR)"
        Demarrage   = $os.LastBootUpTime
        EnAttente   = Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
        # services automatiques qui ne tournent pas, hors ceux dont c'est le fonctionnement normal
        ServicesKO  = (Get-CimInstance Win32_Service -Filter "StartMode='Auto' AND State<>'Running'" |
                       Where-Object Name -notmatch 'sppsvc|gupdate|edgeupdate|RemoteRegistry|MapsBroker').Name -join ', '
        Erreurs     = @(Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2; StartTime=$os.LastBootUpTime} -ErrorAction SilentlyContinue).Count
    }
} | Sort-Object Niveau | Format-Table PSComputerName, Niveau, Demarrage, EnAttente, ServicesKO, Erreurs -AutoSize

$injoignables | ForEach-Object { "INJOIGNABLE : $($_.TargetObject)" }
```


La dernière ligne est la plus importante. Un tableau tout vert de 38 serveurs, quand la vague en compte 40, cache deux machines arrêtées.

Le contrôle applicatif revient au propriétaire, avec un test court convenu à l'avance : ouvrir l'application, faire une recherche, éditer un document. Sa réponse écrite clôt la fenêtre. Ensuite seulement, supprimer l'instantané (sous 48 à 72 heures) et réactiver la supervision.

## 21.6 Les contrôleurs de domaine

Ils demandent des précautions propres. Tout le reste dépend d'eux : l'ouverture de session, le DNS, les GPO.

1. **Un seul à la fois** ; le suivant attend que le premier soit vérifié.
2. Commencer par un contrôleur qui ne porte **pas** les rôles uniques (FSMO, `netdom query fsmo`).
3. Après chaque redémarrage, contrôler la réplication et l'état général.
4. **Pas de retour à un instantané** comme sur un serveur ordinaire : préférer la sauvegarde de l'état du système, ou la reconstruction.

```powershell
repadmin /replsummary              # aucun échec, délais courts
dcdiag /q                          # silencieux = tout va bien
Get-Service NTDS, DNS, Netlogon, Kdc, W32Time | Format-Table Name, Status
Get-SmbShare SYSVOL, NETLOGON      # les deux partages doivent être présents
```


Certaines mises à jour modifient l'authentification **progressivement** : un premier mois journalise, un second avertit, un troisième bloque. Kerberos et le durcissement des certificats ont suivi ce schéma. Lire les étapes à venir dans la page de la KB et traiter les avertissements des journaux **avant** la date de blocage évite une panne générale annoncée six mois plus tôt.

## 21.7 Les clusters

Un cluster existe pour qu'on puisse arrêter un nœud sans arrêter le service. La mise à jour consiste à vider un nœud de ses rôles, le mettre à jour, le redémarrer, le remettre en service, puis passer au suivant. ***Cluster-Aware Updating*** (CAU) automatise cette ronde[^w21-cau].

![Fenêtre Cluster-Aware Updating : quatre nœuds, l’un entre en maintenance, les autres attendent](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-cau-console.webp)

*CAU au travail sur un cluster de quatre nœuds : un seul est en maintenance, les autres attendent leur tour. Le journal du bas suit les installations. Image : Microsoft, documentation [Apply out-of-band updates to CPS](https://learn.microsoft.com/en-us/troubleshoot/azure/general/apply-out-of-band-updates-to-cps), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

```powershell
Test-CauSetup -ClusterName CLU-01                       # prérequis
Invoke-CauScan -ClusterName CLU-01                      # ce qui serait installé
Invoke-CauRun  -ClusterName CLU-01 -MaxFailedNodes 0 -RequireAllNodesOnline   # la ronde
Get-CauReport  -ClusterName CLU-01 -Last -Detailed      # le compte rendu
```


CAU s'appuie sur l'agent Windows Update, donc sur WSUS et ses approbations. Avant de lancer, vérifier que les nœuds restants ont **assez de mémoire** pour porter tous les rôles : c'est la cause d'échec la plus courante.

## 21.8 Exchange et SQL Server

Deux produits suivent leurs propres règles, et les traiter comme de simples mises à jour Windows mène à l'incident.

**Exchange Server** reçoit des mises à jour **cumulatives** (CU) et des mises à jour de **sécurité** (SU). Une CU est une réinstallation complète : elle ne se désinstalle pas, dure souvent plusieurs heures et peut écraser des personnalisations[^w21-ex]. Une SU ne s'installe que sur une CU récente ; un serveur en retard doit donc d'abord rattraper sa CU, au pire moment. La règle : rester toujours à **une CU de retard au plus**. Avant : sauvegarde, copie des fichiers `web.config` modifiés, redémarrage ; pendant : console élevée, serveur sorti du groupe de disponibilité ; après : redémarrage, `HealthChecker.ps1`, test d'envoi et de réception.

**SQL Server** propose deux branches : **CU** (tous les correctifs) et **GDR** (sécurité seulement)[^w21-sql]. Une instance passée sur la branche CU ne revient pas simplement à la branche GDR : le choix se fait une fois, pour tout le parc. WSUS distribue les deux, il faut donc savoir laquelle on suit avant d'approuver. Les bases des **groupes de disponibilité** se mettent à jour en commençant par le réplica secondaire, puis on bascule.

## 21.9 Le cas des serveurs « qu'on ne peut pas redémarrer »

Toute entreprise en possède un. La phrase signifie en général l'une de ces trois choses, et chacune a une réponse :

| Ce qu'on entend | Ce que cela veut dire | Réponse |
|---|---|---|
| « Le métier travaille jour et nuit » | pas de créneau négocié | négocier un créneau trimestriel, ou redonder |
| « La dernière fois, il n'est pas reparti » | personne ne maîtrise le démarrage | redémarrage à blanc avec l'éditeur, procédure écrite |
| « L'éditeur interdit les mises à jour » | contrat ou certification | demande écrite, isolement réseau, dérogation datée |

Le **hotpatch** sur Server 2025 réduit le nombre de redémarrages à quatre par an (Ch.5). Il ne supprime pas le problème : un serveur qu'on ne sait pas redémarrer reste un serveur qu'on ne saura pas relancer après une panne électrique.

> 🧵 **Fil rouge — Nuit du 18 au 19 juin 2026**
>
> Première fenêtre serveurs menée par Inès, avec Thomas : 42 serveurs, deux heures. À 22 h 50, le tableau est vert, elle s'apprête à écrire « terminé ». Thomas compte les lignes : 41. L'absent est le serveur d'éditions ; il attend devant un message de vérification de disque, visible seulement depuis la console de l'hyperviseur. À 23 h 20, il est revenu. Le lendemain, elle ajoute deux choses au script : le nombre de réponses **attendues** en tête du tableau, et la liste des injoignables en rouge à la fin. « Le vert, dit Thomas, ce n'est pas ce que tu vois. C'est ce que tu as compté. »

> 📌 **À retenir**
>
> - Rôle, criticité, dépendances, retour arrière : quatre colonnes avant toute vague.
> - Jamais deux serveurs qui se remplacent dans la même vague.
> - Installer par une tâche locale en SYSTEM ; une session distante est refusée (`0x80070005`).
> - Compter les réponses attendues ; valider l'application, pas le ping.
> - Contrôleurs de domaine un par un, réplication vérifiée ; CAU pour les clusters ; CU d'Exchange non désinstallable.

[^w21-cau]: Microsoft Learn, [Cluster-Aware Updating overview](https://learn.microsoft.com/en-us/windows-server/failover-clustering/cluster-aware-updating).
[^w21-ex]: Microsoft Learn, [Upgrade Exchange to the latest cumulative update](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/install-cumulative-updates).
[^w21-sql]: Microsoft Learn, [Servicing models for SQL Server](https://learn.microsoft.com/en-us/troubleshoot/sql/releases/servicing-models-sql-server).

---
