---
title: Chapitre 16 — Le cycle mensuel dans WSUS et son entretien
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
> - Un **groupe d'ordinateurs** WSUS rassemble des machines qui reçoivent les mêmes approbations. Il existe toujours *Tous les ordinateurs* et *Ordinateurs non attribués* (les nouvelles machines sans groupe).
> - Une **échéance** (*deadline*) est une date après laquelle l'installation est forcée, même si l'utilisateur repousse.

## 16.1 Les approbations

| Action | Effet |
|---|---|
| **Approuvée pour installation** | les machines du groupe qui en ont besoin l'installent (selon leur stratégie AUOptions) |
| avec **échéance** | installation **forcée** à la date, puis redémarrage forcé selon la stratégie |
| **Approuvée pour suppression** | désinstallation, si la mise à jour le permet (rarement pour les cumulatives combinées) |
| **Non approuvée** | aucune action pour ce groupe |
| **Refusée** (*declined*) | masquée partout, **plus évaluée** par les clients ; **ne désinstalle rien** |

Les approbations s'**héritent** des groupes parents vers les groupes enfants. Approuver sur *Tous les ordinateurs* revient à approuver pour **tout le parc** : c'est l'erreur la plus coûteuse qu'on puisse faire dans la console.

![Fenêtre Approve Updates : All Computers sélectionné, Unassigned Computers hérite](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-approbation-groupes.webp)

*La fenêtre d’approbation. La ligne sélectionnée par défaut est « All Computers » : vérifier le groupe avant de cliquer. Image : Microsoft, documentation [WSUS maintenance guide](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-maintenance-guide), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

```powershell
# Les mises à jour de sécurité non approuvées, nécessaires à au moins une machine
Get-WsusUpdate -Classification Security -Approval Unapproved -Status FailedOrNeeded

# Approuver une mise à jour pour le groupe pilote
Get-WsusUpdate -UpdateId '<GUID>' | Approve-WsusUpdate -Action Install -TargetGroupName 'Postes-Pilote'

# Refuser une mise à jour
Get-WsusUpdate -UpdateId '<GUID>' | Deny-WsusUpdate
```


**Règles d'approbation automatique.** Une règle associe des classifications et des produits à des groupes, avec une échéance optionnelle. Elles sont **adaptées aux définitions Defender** (plusieurs fois par jour, risque faible, sécurité immédiate). Pour les cumulatives, elles suppriment l'étape de décision : à n'utiliser que pour le **groupe pilote**, et en sachant qu'une règle s'applique aussi aux **OOB** et aux **préversions** si leur classification correspond.

> ⚠️ **Piège** — L'option *Approuver automatiquement les nouvelles révisions des mises à jour déjà approuvées* est généralement souhaitable (correction de métadonnées). L'option qui approuve **automatiquement toute une classification pour Tous les ordinateurs**, elle, ne l'est presque jamais.

## 16.2 Les états d'une machine pour une mise à jour

| État | Sens |
|---|---|
| Inconnu (*Unknown*) | la machine n'a pas encore rapporté pour cette mise à jour |
| Non applicable | ne la concerne pas (autre version, déjà plus récent…) |
| Nécessaire (*Not installed*) | applicable, pas encore installée |
| Téléchargée | fichiers sur la machine, pas installée |
| Installée, redémarrage en attente | installée mais **pas encore active** |
| Installée | OK |
| Échec | l'installation a échoué (code dans l'événement 20 du poste) |

> ⚠️ **Piège** — « Non applicable » n'est pas « protégé » : une machine en version hors support ne trouve **aucune** cumulative applicable (Ch.4). Et un état « Inconnu » qui dure signifie souvent que la machine **ne contacte plus WSUS**.

## 16.3 Remplacement, expiration, révision

- **Remplacée** (*superseded*) : à **refuser** quand plus aucune machine n'en a besoin. Garder des centaines de cumulatives remplacées non refusées **ralentit fortement** les recherches des clients (chaque client évalue toutes les mises à jour non refusées).
- **Expirée** : retirée par Microsoft. À refuser.
- **Révision** : nouvelle version des métadonnées d'une même mise à jour ; les anciennes révisions sont supprimées par le nettoyage.

L'assistant de nettoyage refuse les remplacées **avec prudence** : seulement celles qui sont remplacées par une mise à jour approuvée, non approuvées depuis au moins 30 jours, et qu'aucun client ne déclare nécessaires.

## 16.4 Le rapport de conformité

```powershell
# Vue d'ensemble : machines avec des mises à jour en échec ou nécessaires
Get-WsusComputer -All | Select-Object FullDomainName, OSDescription, LastReportedStatusTime |
    Sort-Object LastReportedStatusTime

# Machines qui n'ont pas rapporté depuis 14 jours (fantômes ou postes hors réseau)
Get-WsusComputer -All | Where-Object { $_.LastReportedStatusTime -lt (Get-Date).AddDays(-14) } |
    Select-Object FullDomainName, LastReportedStatusTime
```


Les rapports intégrés de la console nécessitent l'installation de *Microsoft Report Viewer* (composant ancien) ; beaucoup d'équipes préfèrent PowerShell ou des requêtes SQL sur les vues de SUSDB. Dans tous les cas, un rapport WSUS mesure **ce que les clients ont déclaré**, à la date de leur dernier rapport (Ch.20).

## 16.5 La maintenance

Un WSUS non entretenu se dégrade : recherches clients de plus en plus longues, console qui plante, pool IIS qui s'arrête → erreur HTTP 503 côté client (**0x80244022**). Chaque mois (après le déploiement en production, à J+22 dans le cycle d'ORIAN) :

1. **Sauvegarder SUSDB** : un nettoyage raté sur une base jamais entretenue se rattrape par une restauration.
2. **Refuser** les mises à jour remplacées et expirées.
3. Lancer l'**assistant de nettoyage** (console : *Options > Assistant de nettoyage du serveur*) ou son équivalent PowerShell.
4. **Réindexer SUSDB** avec le script fourni par Microsoft (*Reindex the WSUS database*).
5. **Surveiller** l'espace disque de WsusContent et la santé du pool IIS.

L'ordre compte : la sauvegarde et la réindexation d'abord sur une base négligée, sinon le nettoyage expire avant la fin. Suspendre les synchronisations pendant l'opération, et commencer par les serveurs aval[^w16-guide].

![Assistant de nettoyage du serveur WSUS avec ses cinq cases à cocher](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-assistant-nettoyage.webp)

*L’assistant de nettoyage. Sur un serveur jamais entretenu, cocher une case à la fois : la première est la plus longue. Image : Microsoft, documentation [WSUS maintenance guide](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-maintenance-guide), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

```powershell
# Nettoyage complet (peut être long la première fois : des heures sur un WSUS jamais nettoyé)
Invoke-WsusServerCleanup -DeclineSupersededUpdates -DeclineExpiredUpdates `
    -CleanupObsoleteUpdates -CleanupUnneededContentFiles -CompressUpdates -CleanupObsoleteComputers
```


```cmd
:: Réindexation de SUSDB sur WID (Windows Server 2012 et ultérieurs)
sqlcmd -S np:\\.\pipe\MICROSOFT##WID\tsql\query -i C:\Scripts\WsusDBMaintenance.sql
```


**Réglages IIS du pool WsusPool** couramment recommandés par la documentation Microsoft de maintenance (à adapter) :

| Paramètre | Valeur par défaut | Valeur courante |
|---|---|---|
| *Queue Length* | 1000 | 2000 |
| *Idle Time-out* | 20 min | 0 |
| *Ping Enabled* | True | False |
| *Private Memory Limit* | ~1,8 Go | 0 (illimité) ou nettement augmenté (4 à 8 Go) |
| *Regular Time Interval* (recyclage) | 1740 min | 0 |

L'automatisation de cet entretien, avec un délai de sécurité avant refus, est au Ch.17.

## 16.6 Les pannes classiques

| Symptôme | Cause fréquente | Action |
|---|---|---|
| Clients en **0x80244022** (503) | pool **WsusPool arrêté** (mémoire dépassée) | redémarrer le pool, puis corriger la cause (réglages IIS, nettoyage) |
| Console qui expire ou plante | SUSDB jamais réindexée, trop de mises à jour non refusées | nettoyage + réindexation ; *Réinitialiser le nœud du serveur* dans la console |
| Synchronisation en échec | proxy, certificat, accès à Microsoft Update, base saturée | **la console n'affiche plus le détail de l'erreur** (voir ci-dessous) : `C:\Program Files\Update Services\LogFiles\SoftwareDistribution.log` sur le serveur |
| Une machine « clignote » entre deux noms | **SusClientId dupliqué** (clone) | §13.4 |
| Machines qui ne rapportent plus | GPO non appliquée, DNS, pare-feu, agent cassé | `gpresult`, `Test-NetConnection -Port 8530`, journaux client |
| Fichiers manquants après restauration | WsusContent incomplet | `wsusutil reset` (revérifie et retélécharge) |
| Disque plein | fichiers express, produits/langues en trop, absence de nettoyage | revoir la configuration, nettoyer |
| Recherches en **0x80244010**, synchronisations interminables depuis juillet 2026 | métadonnées de test publiées par erreur par Microsoft | nettoyage manuel décrit dans KB5121986 |
| Windows 11 en **0x80244019**, Windows 10 sans problème | types MIME `.wim` et `.msu` absents dans IIS | §8.1 |

**Le détail des erreurs a disparu, et c'est voulu.** Depuis le correctif d'octobre 2025 pour CVE-2025-59287, WSUS n'affiche plus le détail des erreurs de synchronisation : Microsoft a retiré la fonction parce qu'elle faisait partie du chemin d'attaque. En décembre 2026, elle est toujours absente[^w16-580]. Ce n'est donc pas une panne à réparer ; il faut lire les journaux du serveur.

> 💡 **Étude de cas — Juillet 2026 : quand la panne vient de Microsoft**
>
> À partir du 13 juillet 2026, la veille du Patch Tuesday, des WSUS du monde entier ne finissent plus leurs synchronisations. Côté postes, les recherches échouent. La cause : une accumulation de **détecteurs de test** publiés dans le canal WSUS. Ce sont de petites règles qui servent à repérer un produit ; chaque client devait toutes les évaluer.
>
> - **18 juillet** : Microsoft corrige de son côté. Les serveurs neufs ou reconstruits ne sont plus touchés.
> - **Les serveurs existants gardent les métadonnées en base.** Il faut les retirer soi-même, en suivant la procédure de Microsoft : sauvegarde de chaque SUSDB, réplicas compris, suppression, retour aux réglages d'origine, réindexation[^w16-986].
>
> **La leçon** : une panne simultanée sur tous les sites, sans changement chez vous, se vérifie d'abord sur *Windows release health*. Et un serveur « qui remarche » peut rester lent tant que la base n'a pas été nettoyée.

> 🧵 **Fil rouge — Lundi 16 mars 2026**
>
> Le lendemain d'une grosse synchronisation, les postes de Nantes remontent 0x80244022. Inès trouve le pool WsusPool arrêté sur le réplica : limite de mémoire atteinte. Karim reconnaît que le nettoyage mensuel sautait « quand on n'avait pas le temps » depuis un an : 2 300 cumulatives remplacées non refusées. Inès lance le nettoyage (six heures la première fois), réindexe SUSDB, applique les réglages IIS recommandés et inscrit la maintenance **dans le cycle mensuel**, à date fixe (J+22), avec une case dans la checklist. La recherche des clients passe de 9 minutes à 40 secondes.

> 📌 **À retenir**
>
> - Approuver **par groupe**, jamais sur *Tous les ordinateurs* par réflexe ; refuser ne désinstalle rien.
> - États à surveiller : *Échec*, *Redémarrage en attente*, *Inconnu* qui dure.
> - Chaque mois : sauvegarde de SUSDB, refus des remplacées/expirées, nettoyage, réindexation, surveillance du pool IIS et du disque.
> - Panne générale et soudaine sans changement chez soi : consulter *Windows release health* avant de toucher au serveur.

[^w16-guide]: Microsoft Learn, [The complete guide to WSUS and Configuration Manager SUP maintenance](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/wsus-maintenance-guide).
[^w16-580]: Microsoft, [December 10, 2026, KB5143580](https://support.microsoft.com/help/5143580), section *Known issues*.
[^w16-986]: Microsoft, [Windows Server Update Services sync operations issues and timeouts](https://support.microsoft.com/help/5121986) (KB5121986), juillet 2026.

---
