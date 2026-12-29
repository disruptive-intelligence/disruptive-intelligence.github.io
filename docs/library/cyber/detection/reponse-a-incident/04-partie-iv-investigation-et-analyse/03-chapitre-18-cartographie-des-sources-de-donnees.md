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

*Ce chapitre recense les sources, avec leurs forces et leurs limites. L'analyse est aux chapitres 19 à 22, les commandes aux chapitres 43 à 45.*

## 18.1 Sources endpoint (Windows)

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

Détail dans [Analyse des journaux d'événements Windows (Event Logs)](../../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md) et [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md).

## 18.2 Sources endpoint (Linux)

| Source | Répond à |
|---|---|
| `/var/log/auth.log` ou `/var/log/secure`, `journalctl` | Connexions, `sudo` |
| `wtmp`, `btmp`, `lastlog` | Sessions, échecs |
| `~/.bash_history` et équivalents | Commandes, sans date le plus souvent |
| `cron`, `systemd` (services et minuteurs), `authorized_keys`, `rc.local`, `ld.so.preload` | Persistance |
| Journaux des services web, bases, conteneurs | Entrée |

## 18.3 Sources réseau

- **Pare-feu** : flux et volumes, autorisés et refusés.
- **Proxy** : adresses, volumes, agent utilisateur.
- **DNS** : quelle machine a demandé quel nom, et quand.
- **VPN** : compte, adresse source, durée, appareil.
- **NetFlow** : qui parle à qui, combien. Très utile pour l'exfiltration.
- **Captures** : tout le contenu, si elles existent.
- **DHCP** : à qui était cette adresse IP ce jour-là.

## 18.4 Sources Active Directory

- journaux de **tous** les contrôleurs de domaine : chacun ne garde que ce qu'il a traité ;
- métadonnées de réplication : quand un attribut a changé, et sur quel contrôleur ;
- dossier SYSVOL et stratégies de groupe ;
- serveur Microsoft Entra Connect (ancien Azure AD Connect) ;
- autorité de certification (AD CS) : certificats délivrés.

## 18.5 Sources cloud

| Environnement | Journaux |
|---|---|
| **Microsoft 365, Entra ID** | Audit unifié, connexions, audit Entra, audit de boîte aux lettres |
| **Azure** | Activity Log, flux réseau |
| **AWS** | CloudTrail, VPC Flow Logs, accès S3 |
| **Google Cloud** | Cloud Audit Logs, VPC Flow Logs |

À vérifier avant l'incident : ce qui est **activé**, et pour combien de temps.

## 18.6 Sources externes

- indicateurs partagés : CERT-FR, CSIRT sectoriel, MISP ;
- réputation : VirusTotal, MalwareBazaar, abuse.ch ;
- rapports d'éditeurs sur le groupe ;
- sites de revendication, consultés par une personne formée ou un prestataire.

> **Piège fréquent :** déposer un fichier de l'incident sur un service public. Il devient consultable par d'autres, y compris l'attaquant. Chercher **le hash** d'abord.

## 18.7 Fil rouge — BLACKTIDE : les sources mobilisées

> **🔍 BLACKTIDE — Épisode 18**
>
> Sources disponibles et exploitées : EDR CrowdStrike Falcon (telemetry 90 jours sur 92 % du parc), SIEM Splunk (9 mois de rétention — Event Logs Windows, proxy Squid, DNS Infoblox, pare-feu Palo Alto, VPN Fortinet), logs VPN Fortinet (180 jours), logs pare-feu Palo Alto (12 mois), Microsoft 365 UAL (180 jours — licence E3).
>
> Sources manquantes : pas de NDR (la visibilité réseau est limitée aux logs proxy et pare-feu — pas de capture de paquets, pas de détection de beaconing sur le trafic chiffré). Pas de Sysmon (les Event Logs natifs sont moins granulaires). PowerShell script block logging activé sur les serveurs mais pas sur les postes de travail (angle mort sur l'exécution de scripts sur les postes).

---
