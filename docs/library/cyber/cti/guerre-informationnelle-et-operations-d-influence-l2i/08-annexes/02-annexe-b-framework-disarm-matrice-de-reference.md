---
title: 'Annexe B — Framework DISARM : matrice de référence'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Annexes
  - index.md
---

DISARM (ex-AMITT) reprend la logique d'ATT&CK : 4 phases, 16 tactiques, plusieurs centaines de techniques. Identifiants de la version 1.6 (novembre 2024). VIGINUM publie une traduction française d'une version antérieure : vérifier les codes avant de les échanger[^disarm-2].

**Phase 1 — Planifier**

- **TA01** Planifier la stratégie
- **TA02** Planifier les objectifs
- **TA13** Analyser les publics cibles

**Phase 2 — Préparer**

- **TA14** Élaborer les récits : exploiter l'actualité (T0068), exiger des preuves impossibles (T0040), créer de nouveaux récits (T0082)
- **TA06** Produire le contenu
- **TA15** Mettre en place les ressources : comptes (T0146), infrastructure (T0149)
- **TA16** Établir la légitimité : endosser un personnage (T0097), créer de faux sites d'information (T0098)
- **TA05** Microcibler
- **TA07** Choisir les canaux et leurs fonctions

**Phase 3 — Exécuter**

- **TA08** Amorcer la diffusion
- **TA09** Livrer le contenu, dont la publicité (T0114)
- **TA17** Maximiser l'exposition : saturer l'espace (T0049), manipuler l'algorithme (T0121)
- **TA18** Provoquer des dommages en ligne
- **TA10** Provoquer des actions hors ligne
- **TA11** Durer dans l'environnement

**Phase 4 — Évaluer**

- **TA12** Mesurer l'efficacité

**Exemple codé : une opération type de Storm-1516.** TA14 / T0082 (récit de corruption inventé), TA06 (vidéo d'un faux témoin), TA16 / T0098 (site créé pour l'occasion), TA15 / T0146 (comptes relais), TA17 / T0049 (saturation sur X).

> **Limite.** Un code décrit **ce qui est fait**, pas qui le fait. Deux acteurs partagent la plupart des techniques : une ressemblance DISARM n'est pas une attribution.

**Mapping vers les chapitres du cours :**

| Tactique DISARM | Chapitre(s) du cours |
|----------------|---------------------|
| Planifier la stratégie / Analyser les publics cibles | Ch.6, Ch.10 |
| Élaborer les récits | Ch.14 |
| Fabriquer du contenu | Ch.8, Ch.15 |
| Mettre en place les ressources / Établir la légitimité | Ch.7, Ch.9 |
| Microcibler | Ch.10 |
| Livrer / Maximiser l'exposition | Ch.7, Ch.9 |
| Provoquer des actions hors ligne | Ch.26 |
| Mesurer l'efficacité | Ch.14 |

**En complément, la *kill chain* des opérations en ligne** (Nimmo et Hutchins) suit l'ordre d'une opération, en dix étapes[^killchain-2] :

1. acquérir des ressources ;
2. les déguiser ;
3. recueillir de l'information ;
4. coordonner et planifier ;
5. tester les défenses des plateformes ;
6. échapper à la détection ;
7. diffuser sans cibler ;
8. diffuser en ciblant ;
9. compromettre des comptes ou des systèmes ;
10. durer malgré les suppressions.

**Laquelle choisir :** DISARM pour échanger des données, la *kill chain* pour décider où couper, ABCDE pour rédiger une note.

[^disarm-2]: DISARM Foundation, [DISARM Red Framework](https://github.com/DISARMFoundation/DISARMframeworks/blob/main/generated_pages/disarm_red_framework.md), dépôt consulté en décembre 2026.
[^killchain-2]: Ben Nimmo et Eric Hutchins, [Phase-based Tactical Analysis of Online Operations](https://carnegieendowment.org/research/2023/03/phase-based-tactical-analysis-of-online-operations), Carnegie Endowment, mars 2023.

---
