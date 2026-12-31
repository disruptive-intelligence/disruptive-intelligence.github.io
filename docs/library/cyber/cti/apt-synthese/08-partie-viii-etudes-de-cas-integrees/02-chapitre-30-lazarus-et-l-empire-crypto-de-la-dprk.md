---
title: Chapitre 30 — Lazarus et l'empire crypto de la DPRK
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

Le paradigme unique du financement étatique par le cybervol — le seul cas connu d'un État qui se finance à cette échelle par le vol de cryptomonnaies.

**Acteur :** Lazarus Group / Diamond Sleet et sous-groupes (APT38/BlueNoroff). **Attribution publique :** FBI, DOJ, Treasury/OFAC (multiples entre 2018 et 2026). Confiance : élevée.

**Chronologie des vols majeurs :** Bangladesh Bank 2016 ($81M, SWIFT), échanges de crypto 2017-2021 (centaines de millions cumulés), Ronin Network 2022 ($620M, bridge Ethereum), Harmony Bridge 2022 ($100M), Atomic Wallet 2023 ($100M), Bybit 2025 (~$1,5 Mrd) et **Binance 2026 (~$6,3 Mrd)**, le plus gros vol crypto connu. Cumul depuis 2017 : environ $12,8 Mrd (TRM Labs).

**Le pipeline complet :** accès initial (social engineering LinkedIn — fausses offres d'emploi ciblant les développeurs et les employés d'exchanges ; supply chain — 3CX ; exploitation de vulnérabilités DeFi) → compromission des clés privées ou des systèmes de signature (Bybit : la page du prestataire Safe est modifiée, les signataires valident une transaction qui n'est pas celle affichée) → transfert des fonds → blanchiment (mixeurs — Tornado Cash, sanctionné par l'OFAC de 2022 à 2025 —, ponts cross-chain, conversion via des exchanges à KYC faible, mules, et OTC desks en Chine).

**L'impact géopolitique :** l'ONU et ses successeurs relient ces fonds au programme nucléaire et balistique nord-coréen. Le rapport entre coût et gain est sans équivalent connu. Mais voler n'est pas encaisser : une partie des fonds est gelée, perdue ou cédée aux blanchisseurs.

**Contexte DIMEFIL :** Financial (contournement de sanctions, financement du régime), Economic (substitut aux exportations légales bloquées par les sanctions).

**Suivre l'argent, avec ses limites.** Les transactions sont publiques, et des spécialistes ont suivi une partie des fonds en temps réel. Le FBI a publié les adresses liées au vol de Bybit pour que les plateformes les bloquent.[^bybit] Les voleurs répondent par la vitesse : des milliers de petits transferts, plusieurs réseaux, des changements de monnaie. Suivre n'est pas récupérer. La saisie devient possible lorsque les fonds passent par une entreprise qui accepte de les geler, et elle se joue souvent dans les premières heures.

[^bybit]: FBI, [attribution du vol de Bybit à la Corée du Nord](https://www.ic3.gov/PSA/2025/PSA250226), 26 février 2025.

---
