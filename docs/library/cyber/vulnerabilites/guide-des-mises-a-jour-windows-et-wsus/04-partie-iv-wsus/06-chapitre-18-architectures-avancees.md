---
title: Chapitre 18 — Architectures avancées
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie IV — WSUS
  - index.md
---

plusieurs serveurs, réseau isolé, sauvegarde, migration

> 🧱 **Les bases**
>
> - **Amont** : le WSUS qui donne. **Aval** : celui qui reçoit. **Réplica** : un aval qui recopie aussi les décisions.
> - Un réseau **isolé** (ou « déconnecté », *air gap*) n'a aucune liaison avec Internet, parfois aucune avec le reste de l'entreprise.
> - Une **sauvegarde** ne vaut que si l'on a déjà essayé de la **restaurer**.

Un seul WSUS suffit à beaucoup d'entreprises. Ce chapitre concerne les autres, et toutes celles qui devront un jour changer de serveur, c'est-à-dire tout le monde : WSUS survivra souvent à la machine qui l'héberge.

## 18.1 Faut-il plusieurs serveurs ?

Un second WSUS a un coût : une base de plus à entretenir, un serveur de plus à corriger, un rapport de plus à consolider. Il se justifie dans quatre cas.

| Besoin | Réponse |
|---|---|
| un site distant sature sa ligne | un **réplica** sur place, ou Delivery Optimization si elle suffit (Ch.9) |
| une filiale décide elle-même de ses correctifs | un aval **autonome** |
| un réseau n'a pas accès à Internet | un aval relié à l'amont si un flux interne est permis, sinon un WSUS **déconnecté** |
| plusieurs dizaines de milliers de clients | répartition de charge avec une base SQL Server partagée |

Pour une petite agence avec une bonne ligne, une option peu connue évite le serveur local : un WSUS central configuré pour que les clients **téléchargent chez Microsoft**. Les approbations viennent de l'entreprise, les fichiers viennent d'Internet, et la liaison entre sites ne transporte presque rien.

## 18.2 Mettre en place un réplica

Installer le rôle comme au Ch.14, puis, au lieu de Microsoft Update, désigner l'amont.

![Fenêtre Source des mises à jour et serveur proxy : nom du serveur amont, port 8530, case réplica cochée](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-source-replica.webp)

*Le réglage d'un réplica. Les options sont grisées parce que le serveur est déjà un réplica : tout se décide en amont. En HTTPS, cocher aussi « Use SSL » et indiquer le port 8531. Image : Microsoft, documentation [Troubleshoot software update synchronization](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/troubleshoot-software-update-synchronization), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

```powershell
Set-WsusServerSynchronization -UssServerName wsus.orian.local -PortNumber 8531 -UseSsl -Replica
(Get-WsusServer).GetSubscription().StartSynchronization()
```


Un réplica hérite des **approbations** et des **noms de groupes**, mais **pas de la liste des machines** de chaque groupe[^w18-rep]. C'est une raison supplémentaire de préférer le ciblage par GPO : chaque machine annonce son groupe au serveur qu'elle contacte, quel qu'il soit.

Quelques règles, toutes issues de la documentation de Microsoft : pas plus de **trois niveaux** ; l'aval est de version égale ou **antérieure** à l'amont, donc on met à niveau **l'amont d'abord** ; décaler les heures de synchronisation des réplicas, pour qu'ils n'interrogent pas l'amont en même temps ; restreindre les langues sur l'amont les restreint partout.

Pour voir tout le parc depuis l'amont, activer la remontée d'états : *Options > Cumul de rapports*. Les détails arrivent à chaque synchronisation du réplica, donc avec du retard.

> ⚠️ **Piège — Le délai qui s'additionne**
>
> Une approbation faite à 10 h sur l'amont descend au réplica à sa prochaine synchronisation, puis au poste à sa prochaine recherche. Avec un réplica synchronisé une fois par jour, il peut se passer **près de deux jours** avant qu'un poste voie la décision. En voie d'urgence, lancer la synchronisation des réplicas à la main fait partie de la procédure.

## 18.3 Le réseau isolé

Des ateliers industriels, des laboratoires ou des environnements classifiés n'ont pas de liaison vers l'extérieur. Leurs machines ont pourtant les mêmes failles, et une clé USB suffit à y faire entrer une menace. Le montage repose sur **deux WSUS** : un connecté, qui télécharge, et un isolé, qui distribue. Entre les deux, un support physique contrôlé.

```mermaid
flowchart LR
    MU["Microsoft<br/>Update"] --> E["WSUS<br/>connecté"]
    E -- "export" --> S["Support<br/>dédié"]
    S --> C["Sas de contrôle<br/>antivirus,<br/>empreintes"]
    C -- "import" --> I["WSUS<br/>isolé"]
    I --> P["Machines<br/>isolées"]
```


Deux choses voyagent séparément : les **fichiers** (le dossier WsusContent) et les **métadonnées** (un export de la base). Les approbations, les groupes et les réglages ne sont **pas** transportés : ils se font sur le serveur isolé.

Avant le premier transfert, aligner les deux serveurs sur les **langues** et sur l'option **fichiers express**. Une différence sur l'un des deux rend l'import inutilisable, sans message clair[^w18-iso]. Ensuite, chaque mois :

```powershell
# --- Sur le WSUS connecté : les mises à jour voulues doivent être approuvées (donc téléchargées)
$outil = 'C:\Program Files\Update Services\Tools\wsusutil.exe'
& $outil export E:\transfert\meta.xml.gz E:\transfert\export.log
robocopy D:\WSUS\WsusContent E:\transfert\WsusContent /MIR /R:2 /W:5 /LOG:E:\transfert\copie.log

# Empreintes, pour vérifier à l'arrivée que rien n'a changé
Get-ChildItem E:\transfert\WsusContent -Recurse -File | Get-FileHash -Algorithm SHA256 |
    Export-Csv E:\transfert\empreintes.csv -NoTypeInformation

# --- Sur le WSUS isolé : les FICHIERS d'abord, les métadonnées ensuite
robocopy E:\transfert\WsusContent D:\WSUS\WsusContent /E /R:2 /W:5
& $outil import E:\transfert\meta.xml.gz C:\Temp\import.log
```


**L'ordre est impératif.** Si les métadonnées arrivent avant les fichiers, WSUS considère les téléchargements comme échoués. Pendant l'export et l'import, le service WSUS est arrêté, et l'import peut occuper le serveur trois ou quatre heures.

Il reste ce que WSUS ne transporte pas : les **définitions Defender**, publiées plusieurs fois par jour, qui demandent un transfert plus fréquent ; les fonctionnalités à la demande et .NET 3.5, à installer depuis l'ISO ; et Delivery Optimization, à placer en mode 99.

> ✅ **Bonne pratique — Écrire le rythme**
>
> Un réseau isolé ne peut pas suivre le calendrier J+8 / J+15. Mieux vaut un délai **réaliste et tenu** (par exemple un transfert par mois, installation sous trente jours) qu'un délai théorique jamais respecté. L'écart est compensé par d'autres mesures : contrôle des supports, comptes limités, journalisation.

## 18.4 Sauvegarder et restaurer

Que perd-on si le serveur disparaît ? Le catalogue se resynchronise, les fichiers se retéléchargent. En revanche, les **approbations, les refus, les groupes et l'historique** n'existent que dans la base. C'est donc elle qu'on sauvegarde en priorité, avec le contenu en second, si la ligne est lente.

| Élément | Priorité | Pourquoi |
|---|---|---|
| **SUSDB** | indispensable | décisions et historique |
| Certificat et sa clé privée | élevée | remettre HTTPS en service |
| GPO | élevée | sauvegardées avec l'Active Directory |
| Scripts, tâches planifiées, fiche d'installation | moyenne | gagner des heures |
| WsusContent | facultative | se reconstitue seul, au prix du temps |

```powershell
# Sauvegarde de la base WID (le dossier doit être accessible au service de la base)
$jour = Get-Date -Format yyyyMMdd
sqlcmd -S np:\\.\pipe\MICROSOFT##WID\tsql\query -Q "BACKUP DATABASE SUSDB TO DISK = N'D:\Sauvegardes\SUSDB-$jour.bak' WITH INIT, CHECKSUM"

# Vérifier que le fichier est lisible
sqlcmd -S np:\\.\pipe\MICROSOFT##WID\tsql\query -Q "RESTORE VERIFYONLY FROM DISK = N'D:\Sauvegardes\SUSDB-$jour.bak' WITH CHECKSUM"
```


Pour restaurer, l'enchaînement est : arrêter le service WSUS et IIS, restaurer la base, redémarrer, puis demander à WSUS de vérifier que chaque fichier attendu est présent.

```powershell
Stop-Service WsusService, W3SVC
sqlcmd -S np:\\.\pipe\MICROSOFT##WID\tsql\query -Q "ALTER DATABASE SUSDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE; RESTORE DATABASE SUSDB FROM DISK = N'D:\Sauvegardes\SUSDB-20261202.bak' WITH REPLACE; ALTER DATABASE SUSDB SET MULTI_USER"
Start-Service W3SVC, WsusService
& 'C:\Program Files\Update Services\Tools\wsusutil.exe' reset
```


Un **instantané** de la VM est commode avant une opération risquée, mais il ne remplace pas cette sauvegarde. Et restaurer se **répète** une fois par an, sur une machine de test : la première restauration ne doit pas avoir lieu le jour de la panne.

## 18.5 Changer de serveur

C'est l'opération à prévoir pour tous les WSUS encore sur **Server 2016**, dont le support s'arrête le 12 janvier 2027. Trois méthodes existent.

| Méthode | Principe | Avantages | Limites |
|---|---|---|---|
| **Mise à niveau sur place** | Server 2016 → 2025 sur la même machine | rien à reconfigurer | on garde une vieille base et un vieux système ; sauvegarde et instantané obligatoires |
| **Repartir de zéro** | serveur neuf, groupes recréés, approbations refaites | base propre, rapide | l'historique est perdu ; à préparer hors période de Patch Tuesday |
| **Passer par un réplica** | le nouveau serveur recopie l'ancien, puis devient autonome | groupes et approbations conservés, bascule progressive | l'ancien doit fonctionner correctement |

Microsoft ne publie pas de guide récent pour les versions actuelles : sa procédure détaillée date de Server 2012 et repose sur la sauvegarde et la restauration de SUSDB[^w18-mig]. La troisième méthode est aujourd'hui la plus pratiquée ; elle demande en revanche un essai préalable. Une réserve la concerne : la règle « l'aval est de version égale ou antérieure » n'est pas respectée pendant la transition, puisque le nouveau serveur est plus récent. On l'accepte **le temps de la migration**, pas comme architecture durable.

1. **Nettoyer l'ancien** : refuser, nettoyer, réindexer. On ne déménage pas ses déchets.
2. **Installer le nouveau** sur Server 2025, avec son certificat HTTPS, ses réglages IIS et les derniers correctifs.
3. **Le déclarer réplica** de l'ancien et synchroniser jusqu'à ce que les nombres d'approbations correspondent.
4. **Le rendre autonome** : source = Microsoft Update, case « réplica » décochée. Vérifier produits, classifications, langues, planification et règles automatiques.
5. **Basculer un groupe pilote** en changeant l'adresse dans une GPO, contrôler que les machines arrivent et rapportent.
6. **Basculer le reste** par paliers, à distance du Patch Tuesday.
7. **Faire pointer les réplicas** vers le nouveau serveur.
8. **Garder l'ancien allumé** quelques semaines, sans machines, puis le retirer proprement : rôle, compte, DNS, certificat, règles de pare-feu.

```powershell
# Étape 3 : comparer les approbations des deux serveurs
$portee = New-Object Microsoft.UpdateServices.Administration.UpdateScope
$portee.ApprovedStates = 'LatestRevisionApproved'
foreach ($s in 'wsus-ancien', 'wsus-nouveau') {
    $w = Get-WsusServer -Name $s -PortNumber 8530
    '{0} : {1} approuvées, {2} groupes' -f $s, $w.GetUpdateCount($portee), $w.GetComputerTargetGroups().Count
}
```


**Si l'on restaure la base** sur le nouveau serveur au lieu de passer par un réplica, il faut lui donner une nouvelle identité, sinon les deux serveurs portent le même identifiant :

```powershell
$conf = (Get-WsusServer).GetConfiguration()
$conf.ServerId = [guid]::NewGuid()
$conf.Save()
& 'C:\Program Files\Update Services\Tools\wsusutil.exe' postinstall
```


> 💡 **Exemple — Un alias pour la prochaine fois**
>
> Si les GPO désignent `wsus.orian.local`, un simple **alias DNS** (CNAME) vers le serveur du moment, la bascule suivante tient en une modification DNS. En HTTPS, le certificat doit porter cet alias dans ses noms alternatifs (SAN). C'est le bon moment pour le mettre en place.

## 18.6 Un cas particulier : Server 2025 et les très vieux clients

Depuis septembre 2025, un WSUS installé sur Server 2025 n'embarque plus les fichiers d'**auto-mise à jour** de l'agent (*SelfUpdate*). Les clients Windows 10 et suivants, Server 2016 et suivants, n'en ont pas besoin. Les machines Server 2012 et 2012 R2 sous ESU, si[^w18-self]. Leurs ESU ayant pris fin en octobre 2026, le sujet ne concerne plus que des machines hors support. Mais il explique une fausse alerte : le vieux test `http://<wsus>:8530/selfupdate/wuident.cab`, présent dans quantité de procédures, **répond 404** sur un Server 2025 sain.

> 🧵 **Fil rouge — Fin novembre et décembre 2026**
>
> Le WSUS déconnecté de l'imprimerie est le premier chantier d'Inès seule. Le premier import échoue sans raison apparente : 1 900 mises à jour marquées « échec de téléchargement ». Elle avait importé les métadonnées avant de copier les fichiers. Deuxième essai dans le bon ordre, trois heures d'import, tout est vert. Elle écrit une procédure d'une page, avec les deux étapes numérotées en gras, et la fait exécuter par le technicien de l'imprimerie sans l'aider. Il bute sur un seul point, la lettre du lecteur USB. Elle corrige la page. En décembre, le transfert se fait sans elle, le troisième mercredi, en une demi-journée.

> 📌 **À retenir**
>
> - Un réplica recopie les approbations et les groupes, pas l'appartenance des machines.
> - Réseau isolé : mêmes langues et mêmes options des deux côtés ; **fichiers d'abord, métadonnées ensuite**.
> - Sauvegarder SUSDB et essayer la restauration une fois par an.
> - Migration : nettoyer, réplica, autonome, bascule par paliers ; un alias DNS pour la fois suivante.
> - Un 404 sur `selfupdate` est normal sur Server 2025.

[^w18-rep]: Microsoft Learn, [Running WSUS replica mode](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/manage/running-wsus-replica-mode).
[^w18-iso]: Microsoft, [Configure a disconnected network to receive updates](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd939873(v=ws.10)). Page ancienne, toujours la seule procédure détaillée ; le principe à deux serveurs est repris dans [Configure WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus).
[^w18-mig]: Microsoft, [Migrate WSUS](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh852349(v=ws.11)), procédure prévue pour Server 2012 et 2012 R2.
[^w18-self]: Microsoft, [KB5067349](https://support.microsoft.com/help/5067349), septembre 2025.

---
