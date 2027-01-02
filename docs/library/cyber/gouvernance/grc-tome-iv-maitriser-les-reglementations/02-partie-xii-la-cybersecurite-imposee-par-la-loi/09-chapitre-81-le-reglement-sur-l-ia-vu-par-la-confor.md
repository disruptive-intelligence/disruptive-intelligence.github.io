---
title: Chapitre 81 — Le règlement sur l'IA vu par la conformité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

Trois services de Néoforma utilisent l'IA. Les développeurs ont un assistant de code. Le support résume les tickets. Les ressources humaines testent un outil qui classe les candidatures. Le premier pose des questions de sécurité, le deuxième de confidentialité. Le troisième change de catégorie juridique.

## 81.1 Classer l'usage, pas la technologie

Le règlement (UE) 2024/1689 ne juge pas un modèle en soi. Il regarde à quoi il sert.

| Catégorie | Exemples | Ce que cela entraîne |
|---|---|---|
| **Interdit** | Notation sociale, manipulation, reconnaissance des émotions au travail sauf raison médicale ou de sécurité | On arrête |
| **Haut risque** | Recrutement, accès au crédit, éducation, composant de sécurité d'un produit réglementé | Exigences lourdes, avant et après la mise en service |
| **Transparence** | Robot conversationnel, image ou voix générée | Informer, marquer |
| **Autres** | Filtre antispam, correction de texte | Peu d'obligations propres. Le RGPD et le reste du droit s'appliquent |

L'outil de tri des candidatures tombe dans le haut risque. « L'humain décide à la fin » n'y change en général rien, dès lors que l'outil évalue des personnes.

## 81.2 Le calendrier après les modifications de 2026

Un règlement de juillet 2026, souvent appelé *omnibus IA*, a retouché les dates[^c81-omni].

| Date | Ce qui s'applique |
|---|---|
| 2 février 2025 | Interdictions ; obligation de favoriser la maîtrise de l'IA |
| 2 août 2025 | Obligations des fournisseurs de modèles à usage général |
| 2 août 2026 | Transparence |
| 2 décembre 2026 | Deux interdictions supplémentaires ; fin du délai accordé aux systèmes déjà sur le marché pour marquer les contenus générés |
| 2 décembre 2027 | Haut risque par l'usage (annexe III) |
| 2 août 2028 | Haut risque intégré à des produits réglementés (annexe I) |

Le report ne vide pas le texte. Il laisse un an de plus à ceux qui développent ou achètent ces systèmes. Un contrat signé aujourd'hui pour cinq ans traversera l'échéance. C'est donc maintenant que l'on demande au fournisseur comment il s'y prépare.

## 81.3 Fournisseur ou déployeur ?

Le **fournisseur** développe un système, ou le met sur le marché sous son nom. Le **déployeur** l'utilise dans son activité. La plupart des entreprises sont déployeurs. Elles doivent utiliser le système selon sa notice, organiser un contrôle humain par des personnes compétentes, surveiller son fonctionnement, garder les journaux et informer les salariés concernés. Certains déployeurs, surtout publics, évaluent aussi l'effet sur les droits fondamentaux.

On peut changer de rôle sans s'en rendre compte. Mettre sa marque sur un outil à haut risque, le modifier en profondeur, ou détourner un outil ordinaire vers un usage à haut risque fait devenir fournisseur. Le service informatique qui « adapte un peu » un modèle pour noter les candidats vient de franchir la ligne.

## 81.4 L'inventaire, encore lui

On recense les usages avec cinq colonnes : à quoi cela sert, qui est concerné, quelles données, quel rôle, quelle catégorie. On y ajoute les fonctions d'IA glissées dans des logiciels déjà en place. Elles arrivent par une mise à jour, sans achat ni validation.

Le premier passage chez Néoforma donne quatorze usages déclarés. Après trois entretiens et une lecture des journaux d'accès web, il y en a trente et un. Marine ne sanctionne personne. Elle demande à chacun ce que l'outil lui apporte, et cherche une version autorisée.

## 81.5 Cinq clauses à demander

Le rôle de chaque partie et la catégorie retenue. L'usage, ou non, de vos données pour entraîner un modèle. La notice, les limites connues et les résultats d'essais. L'information en cas de changement de modèle. L'assistance en cas de contrôle ou d'incident.

Un vendeur affirme : « Notre IA est conforme à l'IA Act. » La bonne réponse est une question : « Pour quel usage, dans quel rôle, et sur la base de quel document ? »

## 81.6 Se tenir à sa place

Le RSSI n'est pas le gardien unique de l'IA. Il apporte l'inventaire, l'analyse des menaces et les exigences techniques. Le DPO s'occupe des données et des personnes, le juriste qualifie, le métier justifie l'usage. Un petit comité mensuel de quatre personnes suffit à beaucoup d'entreprises. Le chapitre 34 décrit son fonctionnement, et le cours « IA et sécurité » traite les attaques.

[^c81-omni]: [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=fr), modifié par le règlement (UE) 2026/1744 ; synthèses de [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act) et de [Cuatrecasas](https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published), juillet 2026.
