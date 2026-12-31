---
title: Chapitre 31 — Graphes relationnels FININT
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie V — Cartographier les réseaux financiers
  - index.md
---

## Objectif du chapitre

Comprendre la **représentation graphique** d’un réseau financier : nœuds (personnes, entités, actifs, flux), arcs (liens typés), et les usages opérationnels de cette représentation.

## Le concept

Un graphe relationnel FININT est une représentation visuelle d’un réseau. Les **nœuds** sont des entités (personnes, sociétés, comptes, actifs, transactions). Les **arcs** (ou arêtes) sont les liens (capital, mandat, virement, propriété, etc.).

Les arcs sont typés : capital, mandat, paiement, propriété, parenté, adresse partagée. Chaque type a sa logique et son intensité.

**Outils** :

- **Maltego** : référence pour l’OSINT et le FININT, transforms multiples.
- **i2 Analyst’s Notebook** : standard du renseignement, lourd mais puissant.
- **Linkurious** : web-based, neo4j-backed, professionnel.
- **Gephi** : open source, analytique (centralités, communautés).
- **Graphistry** : web-based, GPU-accelerated, exploration interactive.
- **Neo4j** : base de données graphe sous-jacente.
- **Outils intégrés à Sayari, Orbis, Dow Jones** : graphes pré-construits sur leur référentiel.

## L’utilité opérationnelle

Le graphe permet :

- **Détection de patterns** : clusters, structures en étoile, chaînes longues, ponts.
- **Identification de nœuds centraux** : qui est le « hub » du réseau ? — souvent l’UBO réel.
- **Détection de liens cachés** : ponts entre clusters apparemment indépendants.
- **Présentation visuelle** : un graphe bien construit communique en quelques secondes ce qui exige des pages de description.

## Méthode — construire un graphe FININT

1. **Définir le périmètre** : périmètre initial (entités cibles), puis périmètres d’extension.
1. **Choisir les types de nœuds et d’arcs** :
- Nœuds : personnes, sociétés, comptes bancaires, adresses physiques, actifs significatifs, transactions clés.
- Arcs : capital (avec %), mandat (avec rôle), UBO (avec niveau de confiance), virement (avec montant et date), parenté (conjoint, enfant, fratrie), adresse partagée, employeur, contact réseau social.
1. **Charger les données** depuis les fiches (Ch.27-30) et les sources.
1. **Annoter** : libeller chaque arc avec son type, sa date, son intensité.
1. **Calculer des métriques** quand pertinent : centralité (degré, betweenness), communautés (Louvain), shortest paths.
1. **Itérer** : enrichir, déplacer, simplifier pour lisibilité.

## Mini-walkthrough — graphe CLEARFLOW (description)

Le graphe central du dossier Haddad compte ~40 nœuds (14 sociétés, 12 personnes physiques, 11 actifs, et quelques nœuds techniques de transaction). Une fois construit dans Linkurious avec les liens typés, les patterns suivants émergent visuellement :

- **Cluster français** (4 SAS + dirigeants prête-noms probables) — fortement connecté en interne, faiblement à l’extérieur sauf via 1 arc capital vers le cluster chypriote.
- **Cluster chypriote** (NEXUS HOLDINGS + trust OMEGA) — au sommet, avec arc UBO probable vers Karim Haddad.
- **Cluster émirats / asiatique** (sociétés free zone, contacts à Dubaï) — autour de M. Y (PSC des Limited UK).
- **Branche Liban** — entités libanaises, faiblement visible mais positionnée à l’origine.
- **Branche Afrique de l’Ouest** (Bénin, Côte d’Ivoire) — débouchés opérationnels.
- **Karim Haddad** au centre : nœud de plus haute centralité dans le graphe (intuition confirmée par calcul de betweenness).

Cette représentation, présentée en réunion, communique en quelques secondes ce que 30 pages de note racontent.

## Un graphe doit répondre à une seule question

Le premier graphe d’un débutant contient tout et ressemble à une pelote de laine. Écrivez d’abord une question en haut de la page : « Qui contrôle les sociétés françaises ? » Supprimez ensuite tout ce qui n’y répond pas. Vous pourrez produire un autre graphe pour les virements et un troisième pour les adresses. Trois images simples valent mieux qu’une carte impossible à lire.

Méfiez-vous de la beauté du résultat. Un logiciel place au centre l’élément qui possède le plus de liens. Il peut s’agir du chef, mais aussi du comptable, du domiciliataire ou de la grande banque utilisée par tous. Demandez toujours *pourquoi* un point est central. Retirez-le provisoirement : si tout le réseau se sépare, il jouait un rôle de passage ; si rien ne change, il était seulement très connu.

![Graphe coloré du rouge au bleu selon la centralité d’intermédiarité](../../../../assets/finint-investigation-financiere-centralite-intermediarite.webp)

*La centralité d’intermédiarité en couleurs : du rouge (nulle) au bleu (maximale). Les nœuds bleus sont les points de passage obligés, donc les brokers. Image : Claudio Rocchini, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Graph_betweenness.svg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/deed.fr).*

![Grand graphe social : un noyau dense, des grappes périphériques et de nombreux nœuds isolés](../../../../assets/finint-investigation-financiere-reseau-gephi.webp)

*Un grand graphe bien mis en page : les métadonnées des archives de la Société des Nations. Les communautés et les nœuds de liaison se voient d’un coup d’œil. Image : Martin Grandjean, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Social_Network_Analysis_Visualization.png), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

Un graphe s’appuie enfin sur les données collectées. L’absence d’une ligne signifie parfois « aucun lien », et beaucoup plus souvent « lien non recherché ». Représentez en pointillé les liens supposés, avec leur source et leur date dans un tableau joint. Le lecteur pourra ainsi distinguer le dessin de la preuve.

## Erreurs fréquentes

- **Graphe trop chargé** : illisible. Limiter à 30-50 nœuds visibles à la fois.
- **Arcs non typés** : ambiguïté.
- **Pas de date** : un lien actuel et un lien obsolète sont traités à l’identique.
- **Confondre forte connexité et causalité** : un nœud central peut être un facilitateur, pas un contrôleur.

## Limites

Le graphe **résume** ; il ne **prouve** pas. Une représentation peut renforcer une hypothèse erronée si les nœuds sont mal qualifiés. Il doit accompagner une analyse écrite, jamais la remplacer.

## Lien avec le fil rouge

> **CLEARFLOW — Le graphe en réunion de bilan**
> 
> Lors de la réunion de bilan du dossier, Nassim présente le graphe en première intention. En 2 minutes, le coordinateur et les collègues comprennent la structure du réseau, l’architecture du contrôle, et les zones d’incertitude. Le graphe accompagne la note dans le dossier transmis au PNF.

## Points clés à retenir

- Graphe = représentation, pas preuve.
- Nœuds + arcs typés + dates + niveaux de confiance.
- Outils : Maltego, i2, Linkurious, Gephi, Graphistry.
- Métriques utiles : centralité (qui est central ?), communautés (clusters ?).

-----
