---
title: Annexe F — Tableau d'outils de référence IR
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

Un outil ne remplace pas une méthode, et il vaut mieux en maîtriser quatre que d'en installer vingt. Le tableau indique pour chacun à quoi il sert et ce qu'il ne fait pas.

**Pour commencer sans budget** : Velociraptor, KAPE ou DFIR-ORC pour collecter ; Hayabusa, les outils d'Eric Zimmerman et Timeline Explorer pour analyser ; PingCastle pour l'annuaire.

| Catégorie | Outil | Coût | Usage | Limites |
|---|---|---|---|---|
| **EDR** | CrowdStrike Falcon, Microsoft Defender for Endpoint, SentinelOne | Payant | Détecter, isoler, enquêter | Ne voit que les machines équipées |
| **SIEM** | Splunk, Microsoft Sentinel | Payant | Corréler, chercher | Coût lié au volume |
| **SIEM** | Elastic Security, Wazuh | Base gratuite | Corréler, chercher | Demande du temps d'exploitation |
| **Réseau** | Zeek, Suricata | Gratuit, libre | Journaux de flux, signatures | Compétence nécessaire |
| **Réseau** | Vectra AI et équivalents | Payant | Détection comportementale | Coût |
| **Collecte** | Velociraptor | Gratuit, libre | Parc entier ou collecteur hors ligne | Prise en main |
| **Collecte** | KAPE | Gratuit en interne ; licence pour un usage commercial chez un tiers | Triage Windows rapide | Windows seulement |
| **Collecte** | DFIR-ORC (ANSSI) | Gratuit, libre | Triage Windows configurable | Configuration à préparer avant |
| **Collecte** | UAC | Gratuit, libre | Triage Linux, macOS, ESXi | Ligne de commande |
| **Disque** | FTK Imager | Gratuit | Image et montage | |
| **Disque** | Autopsy | Gratuit, libre | Analyse complète | Lent sur gros volumes |
| **Mémoire** | WinPmem, DumpIt (Magnet) | Gratuit | Acquisition Windows | Pilote parfois bloqué par l'EDR ou l'intégrité de la mémoire |
| **Mémoire** | AVML, LiME | Gratuit, libre | Acquisition Linux | LiME doit être compilé pour le noyau |
| **Mémoire** | Volatility 3 | Gratuit, libre | Analyse | Symboles à télécharger pour Windows |
| **Journaux** | Hayabusa, Chainsaw | Gratuit, libre | Chronologie et règles Sigma sur des `.evtx` | Dépendent des journaux activés |
| **Artefacts** | Outils d'Eric Zimmerman | Gratuit | MFT, Prefetch, Amcache, registre, SRUM | Windows |
| **Chronologie** | Plaso, Timesketch | Gratuit, libre | Fusion et travail à plusieurs | Long sur gros volumes |
| **Microsoft 365** | Microsoft-Extractor-Suite, Hawk | Gratuit, libre | Export des journaux | Droits à préparer |
| **Annuaire** | PingCastle, Purple Knight | Gratuit pour un usage interne | Audit rapide | Ne remplace pas une enquête |
| **Annuaire** | BloodHound | Édition libre | Chemins d'attaque | Collecte visible par l'EDR |
| **Malware** | VirusTotal | Version gratuite | Recherche par empreinte | Fichiers envoyés partagés |
| **Malware** | ANY.RUN, Joe Sandbox | Gratuit limité, payant | Exécution contrôlée | Analyses publiques en version gratuite |
| **Orchestration** | Cortex XSOAR, Shuffle | Payant, libre | Automatiser les gestes répétitifs | À maintenir |

---
