---
title: Chapitre 8 — La dette de sécurité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie II — Le diagnostic
  - index.md
---

## 8.1 Une dette avec des intérêts

La **dette technique** désigne le coût futur d'un raccourci pris aujourd'hui. La **dette de sécurité** en est la part qui expose l'organisation : systèmes sans correctifs, comptes anciens, réseaux à plat, applications dont plus personne ne connaît le fonctionnement. Comme un emprunt, elle se rembourse ou produit des intérêts. Les intérêts sont ici le temps passé à contourner, les exceptions, et un jour la durée de la reconstruction.

## 8.2 Le cas de la British Library

En octobre 2023, la bibliothèque nationale britannique est frappée par un rançongiciel. Son compte rendu public, rare par sa franchise, attribue la durée de la reprise avant tout à la dépendance envers de vieux systèmes : beaucoup ne pouvaient plus être remis en service, parce que leur éditeur avait disparu ou qu'ils ne fonctionnaient pas sur une infrastructure moderne[^c8-bl].

Un autre passage intéresse directement le décideur. En 2020, la bibliothèque déploie l'authentification multifacteur sur ses services en ligne, mais en exclut l'accès à son domaine interne, « pour des raisons de praticité, de coût et d'impact », en attendant un renouvellement de l'infrastructure. Le risque est signalé à ce moment, et ses conséquences « peut-être sous-estimées ». Les attaquants sont probablement entrés par là.

La décision de 2020 était défendable. Il lui manquait une date de fin. Attendre le grand projet suivant est la forme la plus courante de la dette de sécurité.

![Bâtiment en brique de la British Library à Londres](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-08-british-library.webp)

*La British Library, à Londres, dont le compte rendu d'incident est devenu une référence. Crédit : fsse8info from UK, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:British_library_%282825447785%29.jpg), CC BY-SA 2.0.*

## 8.3 La mesurer simplement

On ne cherche pas la précision. Un tableau d'une page suffit, avec cinq colonnes : le système, ce qui l'expose, l'activité qui en dépend, le coût pour en sortir, la date à laquelle on en sort.

| Système | Exposition | Activité | Coût de sortie | Échéance |
|---|---|---|---|---|
| Gestion des pièces, version de 2014 | Plus de correctif depuis 2023 | La moitié du bénéfice | 340 K€ | Décembre, année 2 |
| 22 postes de pilotage de machines | Système d'exploitation abandonné | Lignes 1 à 4 | 180 K€, ou isolement à 25 K€ | Isolement : mars, année 1 |
| Ancien portail fournisseurs | Mot de passe seul | 60 fournisseurs actifs | 15 K€ | Fermeture : janvier, année 1 |

La Cour des comptes estime que plus de 20 % des équipements informatiques des hôpitaux sont obsolètes, et relie ce constat au sous-investissement : 1,7 % du budget d'exploitation va au numérique, contre 9 % dans la banque[^c8-cc]. La dette se fabrique dans les budgets bien avant d'apparaître dans les audits.

## 8.4 Quatre façons d'en sortir

On peut **retirer** le système, ce qui est toujours la meilleure réponse et la moins envisagée. On peut le **remplacer**. On peut l'**isoler**, c'est-à-dire ne laisser passer que les échanges indispensables et surveiller le reste. On peut enfin **accepter**, par écrit, avec une date.

Pour éviter que la dette se reconstitue, une règle vaut mieux qu'un programme : aucun projet n'est déclaré terminé tant que le système qu'il remplace n'est pas éteint. Chez Ardelane, la règle a fait échouer deux clôtures de projet la première année. À la fin de la deuxième, onze applications avaient disparu.

[^c8-bl]: British Library, [Learning lessons from the cyber-attack](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf), mars 2024.
[^c8-cc]: Cour des comptes, [La sécurité informatique des établissements de santé](https://www.ccomptes.fr/sites/default/files/2024-12/20250103-S2024-1456-La-securite-informatique-des-etablissements-de-sante.pdf), janvier 2025, synthèse.

---
