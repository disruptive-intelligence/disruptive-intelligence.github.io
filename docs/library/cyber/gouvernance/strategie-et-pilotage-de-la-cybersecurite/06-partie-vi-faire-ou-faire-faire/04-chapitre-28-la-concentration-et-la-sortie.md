---
title: Chapitre 28 — La concentration et la sortie
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VI — Faire ou faire faire
  - index.md
---

## 28.1 Voir ses dépendances cachées

Dix fournisseurs différents peuvent reposer sur le même hébergeur, le même outil d'accès à distance ou la même petite société de maintenance. On parle de **concentration** : une seule panne en touche plusieurs à la fois. L'arrêt de Jaguar Land Rover, en septembre 2025, montre l'effet inverse, celui d'un client sur ses fournisseurs. Les usines sont restées arrêtées environ six semaines. Le gouvernement britannique a accordé une garantie de prêt de 1,5 milliard de livres pour éviter des faillites dans la chaîne d'approvisionnement, et le coût pour l'économie a été estimé entre 1,6 et 2,1 milliards[^c28-jlr].

Sofia Renard pose deux questions à chaque fournisseur important. Sur qui reposez-vous pour nous servir ? Combien de temps tenons-nous sans vous ? Le tableau obtenu a révélé que quatre prestataires d'Ardelane utilisaient le même logiciel de prise en main à distance.

## 28.2 Une sortie se répète

Un **plan de sortie** décrit comment quitter un fournisseur sans interrompre l'activité, de façon choisie ou subie. Écrit et jamais essayé, il vaut ce que valent les sauvegardes jamais restaurées. On n'a pas besoin de tout déménager pour l'éprouver. Il suffit d'exporter une partie des données, de vérifier qu'un autre outil les lit, et de chronométrer.

Trois éléments à récupérer sont régulièrement oubliés : les **règles** de détection ou de configuration mises au point pendant des années, l'**historique** nécessaire aux enquêtes, et les **accès** du prestataire, à fermer le jour même.

## 28.3 Ce qui change avec les lois

Le règlement européen sur les données facilite désormais le changement de fournisseur d'informatique en nuage : les frais de changement, sortie des données comprise, sont interdits à partir du 12 janvier 2027. Les pénalités de résiliation anticipée et le travail de migration restent à prévoir au budget. La loi Résilience et le règlement DORA demandent, chacun pour son public, de maîtriser les risques liés aux fournisseurs. Le cours GRC détaille ces textes aux chapitres 76, 77, 80, 98 et 114, et le cours « Géopolitique du numérique et souveraineté » traite des dépendances entre États.

[^c28-jlr]: Computer Weekly, [Jaguar Land Rover profit slumps after cyber attack](https://www.computerweekly.com/news/366643119/Jaguar-Land-Rover-profit-slumps-after-cyber-attack), mai 2026. L'estimation vient du Cyber Monitoring Centre, qui n'exclut pas un coût supérieur.

---
