---
title: Chapitre 33 — Le tableau de bord d'une page
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VII — Mesurer sans se tromper
  - index.md
---

## 33.1 La composition

![Exemple d'un tableau de bord de direction sur une page](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-33-tableau-de-bord.svg)

*Le tableau de bord trimestriel d'Ardelane, fin de la première année. La décision attendue se trouve en haut.*

Une page, quatre zones. En haut, **ce que l'on demande** ce trimestre, ou la mention « aucune décision attendue ». Ensuite, **les trois scénarios**, avec le sens de leur évolution et une phrase. Puis **cinq mesures**, chacune avec sa limite et sa valeur précédente. En bas, **ce qui a changé** : incidents, chantiers finis ou en retard, découvertes.

Les détails existent, en annexe, pour ceux qui les demandent. Ils sont rarement ouverts. Leur existence rassure tout de même.

## 33.2 Écrire les phrases

Le commentaire vaut plus que le graphique. Comparons.

> Le taux de couverture EDR progresse de 7 points et s'établit à 91 %.

> 91 % de nos machines nous envoient maintenant leurs alertes. Les 9 % restants sont presque tous dans l'atelier de Nantes ; ils seront traités pendant l'arrêt d'août.

La seconde version dit ce que le chiffre signifie, où est le problème et quand il finit. Elle ne contient aucun sigle.

## 33.3 Garder les mêmes chiffres

On présente les mêmes mesures au même endroit, trimestre après trimestre. Un indicateur qui disparaît le jour où il devient mauvais détruit la confiance pour longtemps. Si l'on doit en changer, on l'annonce, on explique pourquoi et l'on montre les deux pendant une période.

Le tableau de bord se relit enfin à l'envers. Après chaque comité, on note quelles lignes ont provoqué une question ou une décision. Une ligne qui n'en a provoqué aucune en un an n'a pas sa place sur la page.

## 33.4 À chaque niveau son tableau

Le tableau d'une page ne convient ni à l'équipe ni au conseil d'administration. On construit trois niveaux à partir des mêmes données, et chaque niveau résume celui du dessous.

| Qui | Fréquence | Ce qu'il y trouve | Question à laquelle il répond |
|---|---|---|---|
| L'équipe et l'exploitation | Chaque semaine | Listes nominatives : serveurs, comptes, alertes ouvertes | Que faisons-nous lundi ? |
| Le comité de sécurité | Chaque mois | Les dix indicateurs, les chantiers, les dérogations | Qui est bloqué, et par quoi ? |
| La direction | Chaque trimestre | La page unique | Devons-nous décider quelque chose ? |
| Le conseil d'administration | Une à deux fois par an | Les trois scénarios, la trajectoire, les épreuves réussies ou non | Pouvons-nous nous fier à ce dispositif ? |

Un dirigeant doit pouvoir descendre : « montrez-moi les quatre dérogations échues ». Si la réponse demande une semaine de recherche, les chiffres de la page n'étaient reliés à rien.

---
