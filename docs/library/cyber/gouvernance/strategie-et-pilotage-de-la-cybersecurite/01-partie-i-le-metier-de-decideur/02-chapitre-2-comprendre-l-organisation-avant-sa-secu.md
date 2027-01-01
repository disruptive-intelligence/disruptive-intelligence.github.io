---
title: Chapitre 2 — Comprendre l'organisation avant sa sécurité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie I — Le métier de décideur
  - index.md
---

## 2.1 De quoi vit l'entreprise

La première erreur d'un expert technique nommé à un poste de direction est de regarder d'abord les serveurs. Il faut commencer par l'argent, ou par la mission lorsqu'il s'agit d'un service public. Qui paie, pour quoi, à quel moment, et qu'est-ce qui arrêterait ce mouvement ?

Chez Ardelane, Sofia Renard découvre en deux semaines que les machines représentent 70 % des ventes, mais que les pièces détachées et la maintenance font plus de la moitié du bénéfice. Or le service des pièces repose sur un seul logiciel, hébergé sur un site, que personne n'avait cité parmi les systèmes sensibles. Aucun outil d'inventaire ne lui aurait appris cela. Un responsable commercial l'a dit en passant.

## 2.2 Lire les comptes sans être comptable

Quelques notions suffisent pour suivre une conversation financière.

| Terme | Ce que c'est | Pourquoi cela concerne la sécurité |
|---|---|---|
| **Chiffre d'affaires** | Total des ventes de l'année | Divisé par les jours travaillés, il donne l'ordre de grandeur d'une journée d'arrêt |
| **Marge sur coûts variables** | Ce qui reste d'une vente après avoir payé les matières, l'énergie, le transport | C'est elle que l'on perd vraiment quand une vente n'a pas lieu |
| **Résultat d'exploitation** | Ce que l'activité rapporte une fois toutes les charges courantes payées | Une perte s'apprécie par rapport à lui |
| **Trésorerie** | L'argent disponible tout de suite | Une entreprise rentable peut mourir faute d'argent pour payer les salaires du mois |
| **Investissement** (*Capex*) | Dépense dont l'usage dure plusieurs années, étalée dans les comptes | Un projet, un équipement |
| **Dépense d'exploitation** (*Opex*) | Dépense consommée dans l'année | Un abonnement, un prestataire, un salaire |
| **Amortissement** | Répartition comptable d'un investissement sur sa durée d'usage | Explique pourquoi un achat pèse encore trois ans plus tard |

La différence entre Capex et Opex n'est pas un détail de comptable. Certaines directions acceptent volontiers un investissement ponctuel et refusent une dépense récurrente identique sur trois ans. La sécurité moderne s'achète surtout par abonnement : il faut donc préparer cette conversation.

## 2.3 Combien coûte une journée d'arrêt

Sofia Renard fait le calcul avec le contrôleur de gestion. Les ventes représentent 420 M€ sur environ 250 jours travaillés, soit 1,68 M€ par jour. La marge sur coûts variables est de 35 %, donc 588 K€ par jour. La moitié des commandes retardées sera rattrapée en heures supplémentaires ou livrée plus tard. Il reste **environ 300 K€ perdus par jour d'arrêt complet**.

Ce chiffre vaut plus que tous les scores de vulnérabilité, pour deux raisons. Il est exprimé dans l'unité de la direction. Et il a été calculé avec la direction financière, qui le défendra à sa place.

On note les limites à côté du résultat. Un arrêt de deux jours coûte moins que le calcul ne l'indique, parce que les stocks amortissent. Un arrêt de vingt jours coûte davantage, parce que les clients partent.

## 2.4 Les services publics et les associations

Une mairie ou un hôpital ne perd pas de marge. On remplace alors la question « combien » par « qui attend, et combien de temps peut-il attendre ? ». Une paie en retard d'une semaine, un état civil fermé deux jours, des urgences détournées vers un autre hôpital n'ont pas le même poids. La Cour des comptes rapporte tout de même des ordres de grandeur financiers : une cyberattaque peut coûter à un hôpital jusqu'à 10 M€ de gestion de crise et de remise en état, et jusqu'à 20 M€ de recettes perdues[^c2-ccomptes].

## 2.5 Qui compte, et que veut-il

On dresse pour finir la carte des personnes : la direction générale, la finance, la production, les ressources humaines, le juridique, les représentants du personnel, les deux ou trois cadres que tout le monde écoute sans qu'ils figurent en haut de l'organigramme. Pour chacun, on note ce qu'il cherche à obtenir cette année et ce qui l'empêche de dormir.

La démarche n'a rien de cynique. Une mesure de sécurité demande presque toujours un effort à quelqu'un d'autre. Connaître les contraintes de cette personne permet de proposer une mesure qu'elle pourra tenir.

[^c2-ccomptes]: Cour des comptes, [La sécurité informatique des établissements de santé](https://www.ccomptes.fr/fr/publications/la-securite-informatique-des-etablissements-de-sante), janvier 2025, synthèse.

---
