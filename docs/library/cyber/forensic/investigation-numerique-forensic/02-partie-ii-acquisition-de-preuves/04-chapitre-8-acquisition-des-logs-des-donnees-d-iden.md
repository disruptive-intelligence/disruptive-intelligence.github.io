---
title: Chapitre 8 — Acquisition des logs, des données d'identité et du cloud
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie II — Acquisition de preuves
  - index.md
---

## 8.1 Acquisition des Event Logs Windows

Les Event Logs Windows (format `.evtx`) sont stockés dans `C:\Windows\System32\winevt\Logs\`. Méthodes d'acquisition : copie des fichiers `.evtx` depuis l'image disque (sur une machine allumée ils sont verrouillés), export via PowerShell (`wevtutil epl Security C:\export\Security.evtx`), collecte via KAPE (target `EventLogs` — collecte automatiquement tous les fichiers evtx), ou collecte centralisée depuis le SIEM (si les logs ont été envoyés à un SIEM, ils y sont préservés même si l'attaquant efface les logs locaux — c'est l'une des défenses les plus efficaces contre l'anti-forensics).

Les canaux critiques à collecter : Security (authentification, audit), System (services, pilotes), Application, PowerShell/Operational (script block logging — Event ID 4104), Microsoft-Windows-Sysmon/Operational (si Sysmon est déployé), Microsoft-Windows-TerminalServices-RemoteConnectionManager/Operational (RDP), Microsoft-Windows-TaskScheduler/Operational (tâches planifiées), Microsoft-Windows-WMI-Activity/Operational, Microsoft-Windows-Windows Defender/Operational et Microsoft-Windows-TerminalServices-LocalSessionManager/Operational. Le plus simple est de prendre tout le dossier : quelques centaines de Mo, et l'on découvre souvent après coup qu'un canal oublié était utile.

## 8.2 Acquisition des logs Linux

Les logs Linux sont stockés dans `/var/log/` et via systemd-journald. Les fichiers clés : `auth.log` ou `secure` (authentifications, sudo, SSH), `syslog` (événements système), `kern.log` (événements noyau), les logs applicatifs (`/var/log/apache2/`, `/var/log/nginx/`, `/var/log/mysql/`), et les fichiers de session (`wtmp`, `btmp`, `lastlog`).

> **`auth.log` a disparu de beaucoup de serveurs.** Depuis Debian 12, `rsyslog` n'est plus installé par défaut : les événements sont seulement dans le journal binaire de systemd (`/var/log/journal/`).[^fo-debian12] Depuis Debian 13, les connexions passent de `wtmp` et `lastlog` à des bases SQLite (`wtmpdb`, `lastlog2`), et les sessions SSH n'y sont pas enregistrées par défaut.[^fo-debian13] Un fichier absent n'est donc pas forcément un fichier effacé.

Pour le journald : `journalctl --since "2026-01-01" --until "2026-03-08" -o json > journal_export.json` exporte les logs systemd au format JSON, exploitable par les outils de timeline.

Sans fichier exporté, copier aussi `/var/log/journal/` tel quel : le format binaire contient plus de champs que l'export.

La collecte des historiques de commandes (`.bash_history`, `.zsh_history`) doit inclure non seulement les fichiers dans les home directories mais aussi la recherche dans la mémoire et les fichiers supprimés — l'attaquant supprime souvent son historique, mais des traces peuvent persister en mémoire, dans le swap, ou dans les secteurs non alloués du disque.

## 8.3 Acquisition des données Active Directory

L'AD est une source critique souvent sous-exploitée en forensic. Le fichier **ntds.dit** (la base de données AD, stockée sur les DC dans `C:\Windows\NTDS\`) contient tous les objets AD (utilisateurs, groupes, GPO, ACL) et les hashes NTLM de tous les comptes. Son acquisition se fait via volume shadow copy (`vssadmin create shadow /for=C:`) puis copie du ntds.dit depuis le shadow, ou via `ntdsutil` en mode snapshot. Il faut aussi la ruche **SYSTEM** du même contrôleur : elle contient la clé qui déchiffre les empreintes. L'analyse avec `secretsdump.py` (Impacket) ou DSInternals (PowerShell) permet d'extraire les hashes et de comprendre la compromission AD (Ch.20).

> **Une copie du ntds.dit est l'objet le plus sensible de l'enquête.** Elle contient les empreintes de tous les comptes du domaine. Support chiffré, accès nominatif, destruction datée en fin de mission. L'antivirus ou l'EDR va probablement alerter pendant l'extraction : prévenir le SOC, et noter l'heure pour ne pas la confondre avec l'attaquant.

- **Événement 4662** avec les GUID de réplication : la trace d'un DCSync (voir 20.3).
- **Métadonnées de réplication** (`repadmin /showobjmeta`, ADTimeline) : la date, le contrôleur d'origine et le nombre de modifications de chaque attribut.

**ADTimeline** (outil de l'ANSSI)[^adtimeline] produit une timeline des modifications AD à partir des métadonnées de réplication — c'est l'outil de référence pour comprendre chronologiquement ce que l'attaquant a fait dans l'AD. Limite importante : pour chaque attribut, l'annuaire ne garde que la **dernière** modification. Un compte ajouté à un groupe, retiré, puis ajouté de nouveau ne montre pas les trois étapes de la même façon qu'un journal.

## 8.4 Acquisition des données cloud

**Microsoft 365 et Entra ID.** Le **journal d'audit unifié** (UAL) s'exporte par le portail Purview, par `Search-UnifiedAuditLog` ou par l'API Graph. Sa rétention est de 180 jours en standard, et d'un an pour Entra ID, Exchange, SharePoint et OneDrive avec Audit Premium.[^m365-audit] La commande `Search-UnifiedAuditLog` limite le nombre de résultats par requête : il faut découper par tranche horaire et contrôler les totaux, car un export tronqué ne prévient pas toujours.

Les **journaux de connexion Entra ID** disparaissent bien plus vite : **30 jours** avec une licence P1 ou P2, **7 jours** en gratuit. Prendre une licence après coup ne rend pas les anciennes données.[^fo-entra-ret] C'est donc la première source à exporter, avant même l'image disque.

Les **journaux d'activité Microsoft Graph** montrent les appels d'API d'une application malveillante, mais ils n'existent que si l'export a été activé avant l'incident. La **conservation légale** (*legal hold*), enfin, se pose sur les boîtes concernées pour bloquer les suppressions.

**AWS :** CloudTrail enregistre par défaut les appels API de gestion (exportables en JSON — `aws cloudtrail lookup-events`, 90 jours).[^cloudtrail] Les accès aux données, comme `GetObject` sur S3, sont des *data events* : ils ne sont journalisés que si un trail a été configuré pour les capturer, et n'apparaissent jamais dans `lookup-events`. CloudTrail Lake, qui servait à les interroger, est fermé aux nouveaux clients depuis le 31 mai 2026 ; AWS oriente vers CloudWatch.[^fo-ctlake] Les VPC Flow Logs capturent les métadonnées réseau. Les S3 Access Logs tracent les accès aux buckets. Les EBS Snapshots permettent de capturer l'état d'un volume sans arrêter l'instance.

Les **limitations de rétention** sont un piège fréquent : si le dwell time dépasse la rétention des logs cloud, les premières actions de l'attaquant sont perdues. La vérification de la rétention effective (pas théorique) doit être faite dès le début de l'investigation.

**Ordre d'export conseillé, du plus court au plus long :**

| Source | Conservation par défaut | Se perd en premier |
|---|---|---|
| Conteneur, fonction serverless | Minutes à heures | ●●●●● |
| Journal unifié macOS | Moins d'un jour à quelques jours | ●●●●● |
| Entra ID, connexions (gratuit / P1-P2) | 7 jours / 30 jours | ●●●● |
| Security.evtx d'un serveur actif | Heures à jours, selon la taille | ●●●● |
| SRUM | 30 à 60 jours | ●●● |
| CloudTrail, historique d'événements | 90 jours | ●● |
| Audit Microsoft 365 standard | 180 jours | ● |

![Barres horizontales : de moins d’un jour pour le journal d’un Mac à 180 jours pour l’audit Microsoft 365, avec deux repères à 14 et 122 jours](../../../../assets/investigation-numerique-forensic-conservation-journaux.webp)

*La plupart des sources par défaut couvrent une intrusion ordinaire. Presque aucune ne couvre une affaire d’espionnage. Graphique du cours, d’après Mandiant, Microsoft, AWS et The Eclectic Light Company.*

## 8.5 Fil rouge — MUSIC BOX : les logs AD et cloud

> **🔬 MUSIC BOX — Épisode 8**
>
> Samedi 10h00. Claire lance la collecte des données d'identité et cloud.
>
> **AD :** Export des Event Logs Security et System de DC01 via PowerShell (wevtutil). Snapshot volume shadow copy de DC01 pour acquisition du ntds.dit. Exécution d'ADTimeline pour reconstituer la chronologie des modifications AD.
>
> **Cloud :** NovaPharma utilise AWS pour le stockage des données R&D (S3) et Microsoft 365 (E3) pour la messagerie. Export du UAL M365 via PowerShell (180 jours disponibles — suffisant pour couvrir la fenêtre J-60 à J). Export de CloudTrail AWS (90 jours d'événements de gestion par défaut, mais NovaPharma avait configuré un trail vers S3 avec rétention longue, data events S3 inclus — les 12 derniers mois sont disponibles, accès aux objets compris).
>
> Premier résultat CloudTrail : 347 appels `GetObject` sur le bucket `projets-molecule-np427` en 5 jours (J-5 à J-1), par l'utilisateur IAM légitime `svc-backup`, mais depuis l'IP externe `103.xx.xx.xx` — le C2. Ses clés d'accès permanentes ont été volées sur le serveur R&D Linux. L'équipe exporte aussi, en priorité, les journaux de connexion Entra ID : la rétention de 30 jours a déjà effacé la période J-60 à J-30.

[^adtimeline]: ANSSI, [dépôt ADTimeline](https://github.com/ANSSI-FR/ADTimeline).
[^m365-audit]: Microsoft, [solutions d'audit de Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) : 180 jours pour Audit Standard, un an pour Audit Premium.
[^cloudtrail]: AWS, [historique des événements CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).
[^fo-debian12]: Debian, [notes de publication de Debian 12](https://www.debian.org/releases/bookworm/amd64/release-notes/ch-information.en.html), section 5.1.7.
[^fo-debian13]: Debian, [notes du paquet wtmpdb](https://metadata.ftp-master.debian.org/changelogs/main/w/wtmpdb/stable_README.Debian).
[^fo-entra-ret]: Microsoft, [conservation des données de Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention).
[^fo-ctlake]: AWS, [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).

---
