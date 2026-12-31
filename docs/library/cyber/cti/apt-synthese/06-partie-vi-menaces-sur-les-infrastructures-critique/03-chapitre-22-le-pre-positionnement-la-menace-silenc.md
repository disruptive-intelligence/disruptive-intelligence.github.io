---
title: 'Chapitre 22 — Le pré-positionnement : la menace silencieuse'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VI — Menaces sur les infrastructures critiques et l'OT
  - index.md
---

Le pré-positionnement est le maintien d'un accès dormant dans des infrastructures critiques, sans action immédiate, pour une utilisation future en cas de conflit. C'est le scénario le plus inquiétant pour les États car il transforme le cyberespace en un terrain de pré-conflit permanent.

**Volt Typhoon** est le cas d'école : depuis 2021 au moins (probablement plus tôt), des opérateurs liés à la Chine ont maintenu des accès dans des infrastructures critiques américaines (télécoms, énergie, eau, transport) en utilisant un LotL dominant (LOLBins, credentials légitimes, très peu de malware). Aucun sabotage connu ; des vols limités et utiles à une attaque (schémas, annuaire Active Directory, données d'exploitation). La signification stratégique est celle d'une **capacité de dissuasion/représailles** : « si vous intervenez militairement à Taïwan, nous pouvons frapper vos infrastructures critiques ».

La difficulté de détection est maximale : peu d'IoC (presque pas de malware à hasher), pas de traffic anormal (les communications utilisent les outils légitimes), et pas de comportement distinctif (les actions ressemblent à de l'administration normale). La détection repose entièrement sur les anomalies comportementales (un compte admin qui se connecte à un serveur inhabituel, un LOLBin exécuté dans un contexte anormal) et la corrélation multi-sources.

Les implications pour l'Europe : les opérateurs d'énergie, de télécom, et de transport européens sont des cibles potentielles de pré-positionnement — pas seulement par la Chine, mais aussi par la Russie (Pologne fin 2025, énergie britannique en 2026). La préparation passe par la visibilité (EDR sur les postes OT, monitoring réseau OT, segmentation IT/OT physique), la détection comportementale (pas de signatures), et la coordination avec les agences nationales (ANSSI, BSI, NCSC).

> **⚡ BLACKOUT — Épisode 5**
>
> BLACKOUT est un cas de pré-positionnement : trois mécanismes de persistance, lecture des procédures industrielles, copie de quelques dizaines de Mo (schémas, annuaire), aucune action sur les automates. Restent un service russe (GRU **ou** FSB), un cluster chinois, ou un inconnu. L'intention change selon l'acteur, mais pas la décision : l'accès donne sur 12 postes haute tension, donc **éradication**, coordonnée avec l'ANSSI.

**Le dilemme de l'observateur.** Laisser l'intrus en place permet d'apprendre ce qu'il cherche. Cela suppose de le voir vraiment, de pouvoir le couper à tout instant et de ne mettre personne en danger. Dans un réseau industriel, la troisième condition est rarement remplie. La surveillance prolongée relève alors d'une décision prise avec l'autorité nationale, pour quelques jours, avec une limite écrite. « On va attendre un peu » n'est pas une stratégie de renseignement.

---
