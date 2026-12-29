---
title: 'Chapitre 8 — Préparation technique : outillage et télémétrie'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 8.1 Les outils qui doivent être en place AVANT l'incident

**EDR (Endpoint Detection and Response)** : déployé sur TOUS les endpoints — pas 85 %, pas 92 %, tous. Chaque machine non couverte est un angle mort dans lequel l'attaquant peut se cacher sans être détecté. L'EDR est le premier capteur de l'investigation (il fournit la telemetry qui reconstitue les actions de l'attaquant) et le premier outil de confinement (network containment, kill process). Parmi les solutions les plus répandues figurent CrowdStrike Falcon, Microsoft Defender for Endpoint, SentinelOne, et Palo Alto Cortex XDR. Le choix dépend du contexte (environnement, budget, intégration avec le SIEM), mais la couverture à 100 % est non négociable.

**SIEM (Security Information and Event Management)** : collecte centralisée des logs critiques avec capacité de recherche et de corrélation. Les sources minimales à collecter : Windows Event Logs (Security, System, PowerShell, Sysmon si déployé), logs Active Directory (réplication, modifications d'objets), logs pare-feu (flux autorisés et refusés), logs proxy (URLs, user-agents, volumes), logs DNS (résolutions), logs VPN (connexions), et logs des solutions de sécurité (EDR, antivirus). Les plateformes courantes : Splunk, Microsoft Sentinel, Elastic Security (ELK), QRadar, Chronicle (Google). Le choix dépend du volume de logs, du budget, et des compétences disponibles.

Une précaution s'impose, souvent oubliée : la copie centralisée doit rester **hors de portée d'un administrateur de domaine compromis**. Si le SIEM accepte les comptes de l'annuaire et que l'attaquant est administrateur, il peut effacer les preuves à la source et dans la copie. Des comptes séparés, avec MFA, coûtent peu et sauvent l'enquête.

Quand il faut choisir par quoi commencer, ce que chaque source permet de retrouver est un bon guide :

| Source | Ce qu'elle permet de retrouver |
|---|---|
| Journaux Windows Security, System, PowerShell, tâches planifiées, bureau à distance | Connexions, services, scripts, mouvements |
| Sysmon, s'il est déployé | Processus avec hash et ligne de commande |
| Contrôleurs de domaine | Kerberos, réplication, groupes, stratégies |
| VPN et équipements de bordure | L'entrée |
| Proxy, DNS, pare-feu | Serveur de commande, exfiltration |
| Entra ID et Microsoft 365 | Connexions cloud, règles de messagerie, applications |
| Hyperviseurs et sauvegardes | Suppressions, exports, connexions d'administration |
| Consoles EDR, antivirus, télédéploiement | Exclusions ajoutées, déploiements malveillants |

**NDR (Network Detection and Response)** : pas obligatoire mais extrêmement précieux. Le NDR capture et analyse le trafic réseau en temps réel, détecte les anomalies (beaconing, exfiltration, mouvement latéral), et fournit une visibilité que les logs endpoint et SIEM ne donnent pas (notamment sur les systèmes sans EDR — serveurs legacy, équipements réseau, systèmes OT).

**Outils de collecte forensic pré-packagés** : clés USB bootables contenant KAPE (collecte automatisée d'artefacts Windows), Velociraptor (collecte et hunting à grande échelle), DumpIt ou WinPmem (acquisition mémoire), et des scripts de triage personnalisés. Ces kits doivent être prêts à l'emploi, testés, et accessibles physiquement (pas sur un partage réseau qui sera chiffré).

Le contenu détaillé de cette trousse, et la façon de s'en servir, sont au chapitre 43.

## 8.2 Rétention des logs

La durée de rétention des logs détermine la profondeur de l'investigation. Le dwell time médian, c'est-à-dire le temps entre la compromission et la détection, était de **14 jours** en 2025, contre 11 en 2024, et il dépasse **quatre mois** pour l'espionnage[^c8-mt]. Si les logs ne sont conservés que 30 jours et que l'attaquant est dans le réseau depuis 5 semaines, les traces du patient zéro sont perdues.

Minimum recommandé : 6 mois de rétention sur le SIEM chaud (recherche immédiate), 12 mois en stockage froid (archivage consultable). Pour les environnements à risque élevé (OIV, secteur financier, défense) : 12 mois chaud, 24 mois froid.

Le SIEM ne fait pas tout. La limite cachée est souvent **locale** : tous les journaux ne remontent pas dans l'outil central, et ceux qui restent sur la machine ont une taille maximale. Un journal Security trop petit s'écrase en quelques heures sur un contrôleur de domaine actif. L'équipe découvre alors, au moment de la collecte, que le journal du serveur le plus important commence ce matin. La vérification prend une minute :

```powershell
Get-WinEvent -ListLog Security, System, 'Microsoft-Windows-PowerShell/Operational' |
  Select-Object LogName, @{n='TailleMaxMo';e={$_.MaximumSizeInBytes/1MB}}, RecordCount, LogMode
# Date du plus ancien événement encore présent
(Get-WinEvent -LogName Security -Oldest -MaxEvents 1).TimeCreated
```


La dernière ligne donne la date du plus ancien événement encore présent. Si elle remonte à moins d'une semaine sur un contrôleur de domaine, il faut agrandir le journal par stratégie de groupe, ou l'envoyer ailleurs.

Le cas de **Microsoft 365** mérite une attention particulière, parce que la rétention y dépend de la licence. Le journal d'audit unifié est conservé 180 jours par défaut, et jusqu'à un an pour certaines activités avec une licence E5[^c8-ual]. Cette différence est critique pour l'investigation, et elle est souvent découverte trop tard. En cas d'incident, l'export de ces journaux fait partie des premiers gestes : ils continuent de s'effacer pendant que l'on enquête.

## 8.3 Horodatage, sauvegardes, isolation et accès d'urgence

**Synchronisation NTP :** si les horloges des machines ne sont pas synchronisées, la corrélation des événements entre sources est impossible. La synchronisation NTP sur tous les systèmes est un prérequis trivial mais souvent négligé.

Il faut aussi choisir un fuseau pour la main courante, et s'y tenir. L'UTC évite les erreurs, car les journaux d'un serveur, d'un pare-feu et d'un service cloud ne sont presque jamais dans la même heure locale.

**Sauvegardes :** les sauvegardes doivent être segmentées du réseau principal (pas un NAS sur le même VLAN — le ransomware le chiffrera en même temps que les serveurs), testées régulièrement (une sauvegarde non testée est une promesse non vérifiée), et idéalement immuables (stockage WORM, cloud avec versioning et MFA delete protection) ou offline (bandes magnétiques, rotation hebdomadaire). Le ransomware cible systématiquement les sauvegardes — c'est même souvent sa première cible après la compromission de l'AD, car l'attaquant sait que la volonté de payer la rançon est directement proportionnelle à l'indisponibilité des sauvegardes.

Un point fait souvent la différence : le **serveur de sauvegarde ne doit pas être membre du domaine** Active Directory. S'il l'est, l'attaquant devenu administrateur du domaine l'est aussi des sauvegardes, et l'immuabilité promise par le logiciel s'arrête là où commence la console d'administration. Des comptes propres à cette infrastructure, protégés par une MFA, et une restauration réellement testée et chronométrée complètent le dispositif. Annoncer à la direction « nous restaurons en deux jours » n'a de sens que si quelqu'un l'a mesuré.

![Pile de cartouches de sauvegarde LTO dans leurs boîtiers en plastique](../../../../assets/reponse-a-incident-cartouches-lto.webp)

*Une bande rangée sur une étagère ne peut pas être chiffrée à distance. Photo : [Hannes Grobe](https://commons.wikimedia.org/w/index.php?curid=22033197), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

**Capacité d'isolation réseau :** VLAN de quarantaine pré-configuré, ACL pare-feu prêtes à être activées (pas à écrire en urgence à 3h du matin), capacité d'isolation via EDR (network containment à distance), et éventuellement un kill switch réseau (coupure totale de l'accès Internet en un clic — procédure documentée et testée).

Comme pour les sauvegardes, ce qui n'a pas été essayé ne marchera pas. L'isolation par l'EDR se teste sur un poste, puis sur un serveur. La procédure « couper Internet » s'écrit avec le nom des personnes qui peuvent la lancer, et se joue une fois en heures creuses : c'est là qu'on découvre le second lien opérateur que personne n'avait documenté.

**Comptes et accès d'urgence :** comptes d'administration « break glass » (non synchronisés avec l'AD principal, stockés de manière sécurisée — coffre-fort physique, gestionnaire de mots de passe hors SI), accès console aux équipements réseau (si le réseau est compromis, les accès in-band via SSH ou HTTPS peuvent être inaccessibles), et accès physique aux datacenters (badges, clés).

Ces comptes « bris de glace » concernent l'annuaire, le cloud, l'hyperviseur et les équipements réseau. Leur mot de passe est sous scellé, et chaque usage doit déclencher une alerte, sinon ils deviennent eux-mêmes une porte d'entrée. Il est utile d'y ajouter deux ou trois **postes de secours hors domaine**, tenus à jour, avec une connexion mobile : ce sont eux qui permettront d'écrire, d'appeler et de se connecter aux consoles quand le reste sera isolé.

## 8.4 Fil rouge — BLACKTIDE : forces et faiblesses techniques

> **🔍 BLACKTIDE — Épisode 8**
>
> **Forces :** EDR CrowdStrike Falcon déployé sur 92 % du parc (les 3 DC compromis sont couverts — c'est ce qui a permis la détection). SIEM Splunk avec 9 mois de rétention (suffisant pour remonter au patient zéro à J-35). Horodatage NTP synchronisé sur tout le parc. Logs pare-feu conservés 12 mois.
>
> **Faiblesses :** 8 % du parc sans EDR (postes legacy, serveurs OT, équipements réseau — autant d'angles morts). Pas de NDR (la visibilité réseau est limitée aux logs proxy et pare-feu). Microsoft 365 en licence E3 (rétention UAL de 180 jours — suffisant pour cet incident, mais pas pour un espionnage long terme). Sauvegardes quotidiennes sur NAS réseau, sur le même VLAN que les serveurs de fichiers (elles seront partiellement chiffrées par le ransomware). Sauvegardes hebdomadaires sur bandes offline (intactes — seule sauvegarde exploitable, mais avec 6 jours de perte de données). Comptes break glass : inexistants. PowerShell script block logging : non activé sur tous les postes (activé uniquement sur les serveurs — lacune sur les postes de travail).

[^c8-mt]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.
[^c8-ual]: Microsoft, [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

---
