---
title: Chapitre 18 — Cartographie des sources de données
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

*Ce chapitre est un référentiel : il recense et décrit les sources de données disponibles pour l'investigation IR, avec leurs forces, leurs limites, et leur localisation. Il ne traite pas de l'analyse concrète des artefacts (c'est l'objet des chapitres 19 à 22, et les commandes sont aux chapitres 43 à 45) mais de la cartographie de ce qui existe et de ce qu'on peut en attendre.*

## 18.1 Sources endpoint (Windows)

Les **Windows Event Logs** sont la source primaire pour l'investigation Windows. Les Event IDs critiques pour l'IR sont référencés en Annexe D avec leur interprétation détaillée. Les catégories les plus importantes : Security (authentification 4624/4625, privilèges 4672, création de processus 4688, création de compte 4720, modification de groupe 4728/4732), System (installation de service 7045), PowerShell (script block logging 4104, module logging 4103), Sysmon (si déployé — fournit une granularité très supérieure aux Event Logs natifs : création de processus avec hash et ligne de commande, connexions réseau par processus, chargement de DLL).

Les **artefacts forensic Windows** incluent le Prefetch (historique des exécutions de programmes), l'Amcache et le ShimCache (programmes ayant existé sur la machine), la MFT et le USN Journal (journal du système de fichiers — création, modification, suppression), le registre (persistence, configuration, activité utilisateur), le SRUM (consommation réseau par processus), et les Jump Lists et Shellbags (activité de navigation dans l'explorateur). Ces artefacts sont détaillés au Ch.19.

Les **logs EDR** fournissent une telemetry riche et centralisée : exécution de processus avec arbre de parenté, connexions réseau par processus, modifications système, et détections comportementales. La rétention varie selon l'EDR (typiquement 7 à 90 jours selon la licence).

Chaque source a sa limite, et c'est elle qu'il faut connaître avant de conclure :

| Source | Répond à | Limite |
|---|---|---|
| Security, System | Qui s'est connecté, quel service, quel compte créé | Dépend de la stratégie d'audit et de la taille du journal |
| PowerShell 4104 | Quel script a tourné | À activer |
| Sysmon | Processus, réseau, fichiers, avec hash | À déployer avant |
| Prefetch | Programme exécuté, huit dernières dates | **Désactivé par défaut sur Windows Server** |
| Amcache, ShimCache | Fichier **présent** sur la machine | Ne prouvent pas l'exécution ; hash dans l'Amcache seulement |
| MFT, journal USN | Fichiers créés, renommés, supprimés | Le journal USN tourne vite |
| Registre | Persistance, programmes, périphériques USB | |
| SRUM | Volume réseau par processus, 30 à 60 jours | Écriture différée |
| EDR | Arbre de processus et connexions | Durée de conservation du contrat |

Le détail est dans [Analyse des journaux d'événements Windows (Event Logs)](../../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md) et [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md).

## 18.2 Sources endpoint (Linux)

Sur Linux, les traces sont plus dispersées et varient selon la distribution. Il faut réunir les fichiers de log système (`/var/log/auth.log` sur Debian et Ubuntu, `/var/log/secure` sur Red Hat, `/var/log/syslog`, et le journal de systemd lu par `journalctl`), les journaux d'authentification (`wtmp`, `btmp`, `lastlog`), les historiques de commandes (`bash_history`, `zsh_history`), les tâches planifiées (`crontab`, minuteurs systemd), et les fichiers de configuration modifiés récemment.

L'historique des commandes est tentant, mais fragile : il n'est le plus souvent pas daté, il s'efface d'une commande, et il ne s'écrit qu'à la fermeture de la session. Un historique vide sur un serveur administré tous les jours est en revanche une information en soi.

| Source | Répond à |
|---|---|
| `/var/log/auth.log` ou `/var/log/secure`, `journalctl` | Connexions, `sudo` |
| `wtmp`, `btmp`, `lastlog` | Sessions, échecs |
| `~/.bash_history` et équivalents | Commandes, sans date le plus souvent |
| `cron`, `systemd` (services et minuteurs), `authorized_keys`, `rc.local`, `ld.so.preload` | Persistance |
| Journaux des services web, bases, conteneurs | Entrée |

## 18.3 Sources réseau

Les logs pare-feu (flux autorisés et refusés, volumes, destinations), les logs proxy (URLs visitées, user-agents, volumes de données sortantes, codes de retour HTTP), les logs DNS (résolutions vers des domaines suspects, patterns DGA, tunneling DNS), les logs VPN (connexions, géolocalisation, durée), le NetFlow (profils de communication entre IP internes et externes, volumes), et les PCAP (captures complètes de paquets — si le NDR ou une capacité de capture existe).

On oublie souvent le **DHCP**, qui n'a rien d'un outil de sécurité. Il est pourtant le seul à pouvoir dire à quelle machine appartenait telle adresse IP ce jour-là, à cette heure-là. Sans lui, toutes les autres sources réseau désignent une adresse que trois postes différents ont pu porter dans la semaine.

## 18.4 Sources Active Directory

Les Event Logs des contrôleurs de domaine (authentification, réplication, modifications d'objets), les logs de Microsoft Entra Connect, l'ancien Azure AD Connect (si synchronisation hybride), et les métadonnées AD (date de création et de modification des objets, membres des groupes, ACL, GPO).

Il faut collecter les journaux de **tous** les contrôleurs de domaine, car chacun ne garde que ce qu'il a traité lui-même. Une connexion absente du premier contrôleur peut figurer sur le troisième. Les métadonnées de réplication sont une source précieuse et méconnue : elles disent quand un attribut a changé, et sur quel contrôleur, même quand les journaux ont été effacés. Enfin, si l'organisation a une autorité de certification (AD CS), la liste des certificats délivrés doit être examinée : un certificat obtenu par l'attaquant survit à tous les changements de mots de passe.

## 18.5 Sources cloud

Microsoft 365 : Unified Audit Log (rétention variable selon licence), Sign-in Logs (Entra ID), Azure Activity Log, Mailbox Audit Log. AWS : CloudTrail (API calls), VPC Flow Logs, S3 Access Logs. GCP : Cloud Audit Logs, VPC Flow Logs. Azure IaaS : Activity Log, NSG Flow Logs.

Deux vérifications s'imposent avant l'incident, pour chacun de ces environnements : ce qui est réellement **activé**, et pour combien de temps les journaux sont conservés. Beaucoup de sources cloud existent sur le papier mais ne sont pas enregistrées tant que personne ne l'a demandé.

## 18.6 Sources externes

Les feeds de threat intelligence (IoC partagés par la communauté), les bases de malware (VirusTotal, MalwareBazaar, ANY.RUN), les rapports d'éditeurs CTI (Mandiant, CrowdStrike, Recorded Future, Secureworks), et les notifications du CERT-FR et des CSIRT sectoriels. Les sites de revendication des groupes criminels en font aussi partie, mais leur consultation se confie à une personne formée ou à un prestataire.

> **Piège fréquent :** déposer un fichier de l'incident sur un service public. Il devient consultable par d'autres, y compris l'attaquant. Chercher **le hash** d'abord.

## 18.7 Fil rouge — BLACKTIDE : les sources mobilisées

> **🔍 BLACKTIDE — Épisode 18**
>
> Sources disponibles et exploitées : EDR CrowdStrike Falcon (telemetry 90 jours sur 92 % du parc), SIEM Splunk (9 mois de rétention — Event Logs Windows, proxy Squid, DNS Infoblox, pare-feu Palo Alto, VPN Fortinet), logs VPN Fortinet (180 jours), logs pare-feu Palo Alto (12 mois), Microsoft 365 UAL (180 jours — licence E3).
>
> Sources manquantes : pas de NDR (la visibilité réseau est limitée aux logs proxy et pare-feu — pas de capture de paquets, pas de détection de beaconing sur le trafic chiffré). Pas de Sysmon (les Event Logs natifs sont moins granulaires). PowerShell script block logging activé sur les serveurs mais pas sur les postes de travail (angle mort sur l'exécution de scripts sur les postes).

---
