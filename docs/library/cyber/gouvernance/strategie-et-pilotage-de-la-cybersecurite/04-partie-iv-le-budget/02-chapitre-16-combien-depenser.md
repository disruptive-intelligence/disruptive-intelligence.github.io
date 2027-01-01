---
title: Chapitre 16 — Combien dépenser
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie IV — Le budget
  - index.md
---

## 16.1 Les comparaisons

La question arrive toujours : « combien dépensent les autres ? » On dispose de quelques repères.

| Source | Mesure | Valeur |
|---|---|---|
| Baromètre du CESIN, 397 RSSI français, janvier 2026 | Entreprises consacrant 5 % ou plus de leur budget informatique à la cybersécurité | 42 %, contre 48 % un an plus tôt[^c16-cesin] |
| IANS et Artico, 587 responsables, surtout nord-américains, 2025 | Part moyenne de la sécurité dans la dépense informatique | 10,9 %, contre 11,9 % en 2024[^c16-ians] |
| Cour des comptes, hôpitaux français, 2025 | Part du numérique **entier** dans le budget d'exploitation | 1,7 %[^c16-cc] |

Ces trois lignes ne se comparent pas entre elles : pays, tailles et périmètres diffèrent. La troisième ne parle même pas de sécurité, et elle est parfois citée à tort comme si c'était le cas.

Un ratio a aussi un défaut de construction. Une entreprise qui réduit son informatique voit sa part de sécurité monter sans dépenser un euro de plus. Une entreprise très en retard a besoin d'un effort supérieur à la moyenne. Le ratio sert à vérifier que l'on n'est pas absurde, et à répondre en une phrase. Ardelane passe de 4,6 % à environ 10 % de son budget informatique.

![Entrée de la Cour des comptes, rue Cambon à Paris](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-16-cour-des-comptes.webp)

*La Cour des comptes, à Paris, dont les rapports publics donnent des ordres de grandeur vérifiables. Crédit : Boubloub, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cambon.jpg), CC BY-SA 4.0, recadrée.*

## 16.2 Le modèle de Gordon et Loeb

En 2002, deux économistes de l'université du Maryland, Lawrence Gordon et Martin Loeb, ont posé la question autrement. Combien faut-il investir pour que le dernier euro dépensé rapporte encore un euro de perte évitée ?

![Courbe de la perte évitée et de la dépense dans le modèle de Gordon et Loeb](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-16-gordon-loeb.svg)

*Les premières dépenses évitent beaucoup de pertes, les suivantes de moins en moins. L'optimum se trouve là où l'écart entre les deux courbes est le plus grand.*

Le raisonnement repose sur les **rendements décroissants** : la première mesure évite beaucoup, la dixième presque rien. Les auteurs montrent que, pour de larges familles d'hypothèses, l'investissement optimal ne dépasse pas environ 37 % de la perte attendue, c'est-à-dire de la probabilité de l'incident multipliée par son coût. Des chercheurs de la même université ont réappliqué le modèle en 2026 aux attaques facilitées par l'intelligence artificielle, en recommandant d'actualiser régulièrement les estimations[^c16-gl].

Le résultat surprend, et il est sain. Dépenser plus que la perte attendue n'a pas de sens, et s'arrêter bien avant est souvent raisonnable.

## 16.3 Ses limites

Trois réserves accompagnent toujours ce chiffre. Le modèle suppose connues des grandeurs que l'on estime très mal. Il raisonne en moyenne, alors qu'une entreprise ne vit qu'une seule fois et peut disparaître sur un événement rare. Enfin, il ignore les dommages subis par les autres : clients, patients, fournisseurs. Un hôpital ne peut pas s'en tenir à sa propre perte.

On l'utilise donc comme garde-fou contre les demandes extravagantes. Au-dessus du plafond, il faut une autre raison : une obligation légale, la survie, un engagement envers des tiers.

## 16.4 Raisonner par niveaux

La méthode la plus efficace devant une direction consiste à présenter des niveaux de résultat plutôt que des montants.

| Niveau | Ce que l'on obtient | Coût annuel stabilisé |
|---|---|---:|
| Actuel | Arrêt de 12 jours, attaque vue le lundi matin | 480 K€ |
| Socle | Arrêt de 6 jours, attaque vue la nuit | 750 K€ |
| Proposé | Arrêt de 2 à 4 jours, limité à un site | 1 000 K€ |
| Renforcé | Arrêt de 1 à 2 jours, second centre prêt à prendre le relais | 1 700 K€ |

La discussion change de nature. La direction ne juge plus si la sécurité demande trop. Elle choisit la durée d'arrêt qu'elle est prête à expliquer à ses clients.

[^c16-cesin]: CESIN et OpinionWay, [11e baromètre annuel de la cybersécurité des entreprises](https://www.opinion-way.com/wp-content/uploads/2026/01/CP_Barometre_Opinionway_CESIN_Janvier2026.pdf), 26 janvier 2026.
[^c16-ians]: IANS Research, [Security Budget Benchmark Report](https://www.iansresearch.com/resources/press-releases/detail/ians-research-and-artico-search-release-security-budget-benchmark-report), août 2025.
[^c16-cc]: Cour des comptes, [La sécurité informatique des établissements de santé](https://www.ccomptes.fr/fr/publications/la-securite-informatique-des-etablissements-de-sante), janvier 2025.
[^c16-gl]: Université du Maryland, [Smith researchers produce new framework for smarter cybersecurity budgeting](https://www.rhsmith.umd.edu/research/smith-researchers-produce-new-framework-smarter-cybersecurity-budgeting), septembre 2026. Article d'origine : L. Gordon et M. Loeb, « The Economics of Information Security Investment », *ACM TISSEC*, 2002.

---
