---
title: Annexe I — Les cinq actions et leurs emplacements
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

| Action | Où c'est possible | Où c'est difficile ou impossible |
|---|---|---|
| **Observer** | Pare-feu, proxy, reverse proxy, switchs, postes, serveurs | Un flux chiffré que l'on ne termine pas, un tiers |
| **Filtrer** | Pare-feu, proxy, reverse proxy, entre segments | Dans un segment sans mécanisme dédié, chez un tiers |
| **Authentifier** | Reverse proxy, applicatif, annuaire, accès distant | Entre serveurs qui se font confiance par adresse |
| **Segmenter** | Entre zones, entre segments, sur le poste | Dans un segment, sans mesure explicite |
| **Journaliser** | Tout composant qui voit ou qui décide | Là où aucun composant ne journalise |

Les deux points les plus riches sont le **reverse proxy**, qui voit en clair, filtre, authentifie et journalise, mais seulement ce qui le traverse, et l'**applicatif**, le seul à connaître à la fois l'utilisateur réel et l'action métier.

Face à un emplacement impossible, on déplace l'action, on la remplace, ou l'on déclare la zone non couverte. Sur un service en ligne, « impossible » signifie « pas sur ses couches internes » : il vous reste la configuration, les identités, les données et les journaux exposés.
