---
title: 'Chapitre 27 — Forensic readiness : préparer l''organisation'
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VII — Finalisation et production
  - index.md
---

Le forensic readiness est la capacité de l'organisation à mener une investigation forensic efficace quand un incident survient. C'est l'investissement préventif le plus rentable en forensic.

**La question de départ :** si l'on découvrait aujourd'hui une intrusion commencée il y a six mois, que pourrait-on encore lire ?

| Source | Par défaut | Objectif raisonnable |
|---|---|---|
| **Security, contrôleurs de domaine** | Heures à jours | 12 mois dans le SIEM |
| **PowerShell 4104, 4688 avec ligne de commande** | Inactif | Activé, 6 à 12 mois |
| **Entra ID, connexions** | 7 ou 30 jours | Export continu, 12 mois |
| **Audit Microsoft 365** | 180 jours | 12 mois (Premium ou export) |
| **CloudTrail** | 90 jours, gestion seulement | Trail vers un compte séparé, événements de données sur les buckets sensibles |
| **VPN, pare-feu, proxy, DNS** | Selon l'équipement | 12 mois |
| **Télémétrie EDR brute** | Souvent 7 à 30 jours | 90 jours ou plus |

Ces objectifs sont des ordres de grandeur. La CNIL recommande en général de garder les journaux de **six mois à un an** : aller plus loin doit être justifié par un risque précis et inscrit au registre des traitements.[^fo-cnil-log]

**Les autres composantes :**

- **Intégrité** : journaux centralisés hors de portée d'un administrateur du domaine, stockage non modifiable.
- **Heure** : une même source NTP partout, et des journaux en UTC.
- **Outils prêts** : KAPE, UAC, un outil de dump mémoire et Velociraptor, déjà autorisés par l'antivirus, à jour, avec un stockage chiffré de taille suffisante.
- **Clés de récupération** BitLocker et FileVault réellement enregistrées, et testées.
- **Documentation** : schéma réseau, inventaire, comptes à privilèges, propriétaire de chaque application cloud.
- **Contrats** : prestataire d'investigation choisi **avant**, accès aux journaux prévu dans les contrats cloud et d'infogérance.
- **Droit** : charte et registre qui couvrent l'enquête interne (voir 2.8).
- **Réflexes** : les équipes IT savent qu'on n'éteint pas, qu'on ne nettoie pas, et qui appeler.

> **Le test qui compte.** Une fois par an, choisir un poste au hasard et demander : « que faisait-il il y a 60 jours à 15 h ? » Le temps passé et les réponses manquantes donnent la vraie liste de travaux.

Sysmon est la recommandation de forensic readiness la plus impactante : son déploiement (gratuit, léger, configurable via XML, et désormais proposé comme fonctionnalité de Windows, voir 14.2) transforme la visibilité forensic d'une machine Windows en fournissant des Event IDs riches (processus avec hash et parenté, connexions réseau par processus, modifications de registre, chargement de DLL, accès à LSASS).

[^fo-cnil-log]: CNIL, [recommandation sur la journalisation](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation).

---
