---
title: Chapitre 82 — Opérateurs d'importance vitale
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIII — État, défense et santé
  - index.md
---

Un matin, le directeur d'une compagnie des eaux reçoit une décision administrative. Son entreprise est désignée opérateur d'importance vitale. Le courrier précise que la désignation ne se publie pas. À partir de ce jour, il ne peut plus raisonner seulement en client, en facture et en concurrent.

## 82.1 Un changement de nature

Le chapitre 80 présente le cadre de résilience issu de la directive européenne et de la loi du 23 décembre 2026. Celui-ci regarde le travail de sécurité informatique chez un **OIV**.

![Les deux tours de refroidissement de la centrale nucléaire de Golfech vues de loin](../../../../assets/grc-tome-iv-maitriser-les-reglementations-centrale-de-golfech.webp)

*La centrale nucléaire de Golfech. L'énergie compte parmi les secteurs d'importance vitale. Photo : John Seb Barber, CC BY 2.0, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Golfech_NPP_view_from_afar.jpg).*

Trois choses changent par rapport à une entreprise ordinaire. L'intérêt protégé est celui de la **Nation**, pas celui de l'entreprise. L'État fixe une partie des mesures, contrôle et peut imposer une action en cas de crise. Et une part des informations devient confidentielle, parfois classifiée. On ne met pas sur un profil professionnel que l'on « sécurise les SIIV » de tel opérateur.

Jusqu'à l'entrée en vigueur des nouvelles dispositions, fixée par décret et au plus tard un an après la promulgation de la loi, le dispositif antérieur continue de structurer le travail. Les équipes préparent donc la transition sans relâcher l'existant.

## 82.2 Trouver les systèmes d'importance vitale

Un **SIIV** est un système dont l'atteinte ou l'arrêt compromettrait gravement l'activité vitale, ou pourrait mettre la population en danger. L'opérateur établit la liste et la déclare à l'ANSSI.

L'exercice se mène à l'envers de l'habitude. On ne part pas du parc informatique. On part du robinet. Pour que l'eau coule et soit potable, quelles pompes, quelles vannes, quels capteurs, quelles décisions ? Quels systèmes les commandent ? Lesquels peuvent être remplacés par une action manuelle, et pendant combien de temps ?

Une liste trop courte cache un risque. Une liste trop longue dilue l'effort et le budget. On écrit surtout pourquoi un système a été **écarté**.

## 82.3 Vingt règles et leur logique

Depuis la loi de programmation militaire de 2013, des arrêtés par secteur imposent une vingtaine de règles aux SIIV. Elles se regroupent en cinq familles.

| Famille | Ce que l'on y trouve |
|---|---|
| **Gouverner** | Politique de sécurité, homologation, indicateurs |
| **Connaître** | Cartographie, maintien en condition de sécurité |
| **Protéger** | Identification, authentification, droits, administration dédiée, cloisonnement, filtrage, accès à distance, installation maîtrisée |
| **Défendre** | Journalisation, corrélation, détection, traitement des incidents et des alertes |
| **Résister** | Gestion de crise, capacité à appliquer des mesures demandées par l'État |

Deux points surprennent ceux qui viennent du privé. L'**administration** se fait depuis un système dédié, sans messagerie ni navigation. Et la **détection** passe par des équipements et des prestataires qualifiés, placés à des endroits précis.

## 82.4 Les relations avec l'État

L'opérateur désigne un interlocuteur joignable à tout moment. Il déclare les incidents à l'ANSSI, qui peut l'assister. Il reçoit aussi des alertes, souvent assorties d'une mention de diffusion. Recevoir une information protégée sans savoir qui peut la lire est un problème en soi : on règle les habilitations et les moyens d'échange **avant** la crise.

Des contrôles vérifient le respect des règles. Ils sont réalisés par l'ANSSI, un service de l'État ou un prestataire qualifié, aux frais de l'opérateur.

## 82.5 Travailler pour un OIV

Beaucoup de lecteurs seront plus souvent prestataires qu'opérateurs. Attendez-vous à des vérifications sur les personnes, à des accès surveillés, à des délais d'alerte très courts et à une interdiction de communiquer sur la mission. Ne demandez pas « êtes-vous OIV ? ». Votre interlocuteur ne devrait pas répondre. Demandez quelles exigences s'appliquent à votre prestation. Cela suffit pour travailler.
