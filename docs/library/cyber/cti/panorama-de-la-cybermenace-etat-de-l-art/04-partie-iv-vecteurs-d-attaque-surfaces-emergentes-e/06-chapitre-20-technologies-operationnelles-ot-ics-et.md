---
title: Chapitre 20 — Technologies opérationnelles (OT/ICS) et convergence IT-OT
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE IV — Vecteurs d'attaque, surfaces émergentes et tendances transversales
  - index.md
---

## 20.1 — Le ciblage des systèmes industriels

Les systèmes OT (Operational Technology) et ICS (Industrial Control Systems) contrôlent les processus physiques dans les secteurs énergie, eau, transport, industrie manufacturière et infrastructures critiques. Leur compromission peut avoir des conséquences physiques directes — coupures d'électricité, perturbation de la distribution d'eau, arrêt de lignes de production.

Le ciblage OT émane de trois catégories d'acteurs. Les **acteurs étatiques** (Sandworm/GRU, Volt Typhoon/Chine, Cyber Av3ngers/Iran) ciblent l'OT pour le prépositionnement ou le sabotage. Les **hacktivistes** (Z-PENTEST-ALLIANCE, IDS) ciblent l'OT pour l'impact psychologique et la démonstration de capacité. Les **ransomware** ciblent l'OT comme extension de la compromission IT — le chiffrement de systèmes IT de gestion peut paralyser les opérations OT même sans ciblage direct des contrôleurs.

## 20.2 — L'attaque destructive contre les infrastructures électriques polonaises

L'attaque de fin 2025 contre les infrastructures électriques polonaises est l'événement OT le plus significatif de la période. L'ANSSI la décrit comme « une première pour un État membre de l'Union européenne » — un seuil franchi qui matérialise le scénario de cyberattaque destructive sur les infrastructures critiques européennes. L'objectif était de « provoquer des coupures d'électricité et de chauffage pour un nombre conséquent de citoyens ».

Cet événement place la menace OT dans une catégorie différente du hacktivisme démonstratif : il s'agit d'une tentative de **sabotage à effet physique**, potentiellement attribuable à un acteur étatique. L'ANSSI note que la France se prépare à une « augmentation massive — d'ici 2030 — des attaques hybrides avec des effets concrets voire destructeurs sur nos infrastructures critiques ».

**Ce que les rapports de 2026 ont établi.** L'attaquant a touché des équipements qui relient les parcs au gestionnaire du réseau. La surveillance à distance a disparu, la production a continué.[^certpl-2] Les accès exposés utilisaient des identifiants par défaut ou n'avaient pas de second facteur. Dans la petite centrale de chauffage, il est passé par le réseau mobile privé reliant les équipements de terrain, dans lequel rien n'empêchait un appareil d'en joindre un autre. Selon le CERT polonais, cette configuration est courante, bien au-delà de la Pologne.

**Trois vérifications que tout exploitant peut mener.** Depuis un appareil raccordé au réseau mobile privé, essayez d'en joindre un second : si cela fonctionne, demandez l'isolement à l'opérateur. Cherchez les comptes d'usine sur chaque équipement de communication. Et répétez la marche manuelle, car c'est elle qui a évité la coupure de chauffage à 50 000 habitants. Les opérateurs présents ont compté davantage que n'importe quel logiciel.

## 20.3 — Convergence IT-OT : risques et remédiation

La convergence IT-OT — l'interconnexion croissante des réseaux industriels avec les réseaux informatiques d'entreprise — crée de nouvelles surfaces d'attaque. Un attaquant qui compromet le réseau IT corporate peut potentiellement pivoter vers le réseau OT si la segmentation est insuffisante. Les cas documentés par l'ANSSI incluent des ransomware déployés sur les réseaux IT de prestataires qui ont impacté les opérations OT de leurs clients.

Les particularités de la sécurité OT compliquent la remédiation : les systèmes ont des cycles de vie longs (15-30 ans), utilisent des protocoles propriétaires ou legacy, ne supportent pas toujours les mises à jour de sécurité, et fonctionnent sous des contraintes de disponibilité extrêmes (24/7, pas de fenêtre de maintenance). L'ASD australien opère des programmes spécifiques de cybersécurité OT — le Critical Infrastructure Uplift Program (CI-UP) — qui fournissent des services d'audit, de durcissement et de formation aux opérateurs d'infrastructures critiques.

![Trois modèles côte à côte : Purdue avec DMZ, ISA/IEC 62443 et IIC](../../../../assets/panorama-de-la-cybermenace-etat-de-l-art-purdue-iec62443.webp)

*À gauche, le modèle Purdue et ses deux DMZ. Au centre, l’approche ISA/IEC 62443, par zones reliées par des conduits contrôlés. Figure : NIST, [SP 800-82r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), figure 16 (recadrée).*

**Dans un atelier, l'ordre des priorités s'inverse.** Sur un ordinateur de bureau, on coupe d'abord et l'on réfléchit ensuite. Couper un automate peut arrêter une pompe de refroidissement. Le responsable de la production doit donc participer à la décision avant l'incident, et non le découvrir. Préparez avec lui une liste courte : ce que l'on peut isoler sans prévenir, ce que l'on isole après son accord, ce que l'on ne coupe jamais sans procédure d'arrêt.

## 20.4 — 🔴 Fil rouge : scan OT par Z-PENTEST-ALLIANCE

> **📌 FIL ROUGE — Épisode 20**
>
> En octobre 2025, le SOC d'EuroDefense détecte des scans réseau ciblant les interfaces de gestion d'un système SCADA dans l'usine de production aéronautique du groupe. Les adresses IP source correspondent à un range associé à Z-PENTEST-ALLIANCE dans un feed CTI. Le système SCADA est accessible depuis un segment réseau qui n'aurait pas dû être exposé — une erreur de configuration découverte lors de l'incident.
>
> Sophie évalue : l'impact potentiel est limité (les scans n'ont pas abouti à une intrusion), mais le risque réputationnel est élevé (Z-PENTEST-ALLIANCE publie des vidéos de ses intrusions OT sur Telegram). Elle recommande : correction immédiate de la segmentation réseau, audit complet de la surface OT exposée, et mise en place d'un monitoring spécifique OT (IDS industriel). Elle note dans son CTL : « La menace hacktiviste sur l'OT d'EuroDefense est réelle mais actuellement limitée en impact. Le risque principal n'est pas le hacktivisme lui-même mais les déficiences de segmentation qu'il révèle — déficiences qui pourraient être exploitées par un acteur étatique avec des capacités et des intentions très différentes. »

> **🎯 CAPSTONE Partie IV** : Pour une organisation industrielle multi-sectorielle (défense/spatial/industrie), cartographier les 10 vecteurs d'attaque les plus pertinents, évaluer les 3 tendances émergentes les plus préoccupantes (horizon 18 mois), et formuler 5 recommandations d'anticipation priorisées P0/P1/P2 avec justification fondée sur la menace réelle.

[^certpl-2]: CERT Polska, [rapport du 30 janvier 2026](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/) et [rapport complémentaire du 8 août 2026](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/).

---
