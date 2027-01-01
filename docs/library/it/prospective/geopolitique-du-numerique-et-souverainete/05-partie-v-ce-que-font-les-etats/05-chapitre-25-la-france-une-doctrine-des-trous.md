---
title: 'Chapitre 25 — La France : une doctrine, des trous'
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie V — Ce que font les états
  - index.md
---

## 25.1 Une tradition

La France pense sa technologie en termes d'indépendance depuis les années 1960. Le refus américain de livrer un ordinateur puissant pour son programme nucléaire a suscité le *Plan Calcul* en 1966. L'effort a produit des réussites durables, dans l'aéronautique, le nucléaire, l'espace, et des échecs coûteux dans l'informatique grand public. Cette histoire explique un réflexe (l'État doit agir) et un soupçon (l'État choisit mal).

Aujourd'hui, le pays dispose d'atouts réels : une agence de sécurité reconnue, l'**ANSSI** ; des hébergeurs importants, OVHcloud et Scaleway ; un acteur de l'IA, Mistral ; STMicroelectronics ; Alcatel Submarine Networks ; une électricité abondante et peu carbonée.

## 25.2 La règle pour l'État

Trois textes forment le cadre.

**La doctrine « cloud au centre »** demande depuis 2021 aux administrations d'utiliser le cloud par défaut, et de choisir une offre qualifiée pour les données sensibles.

**L'article 31 de la loi du 21 mai 2024** (dite SREN) a donné force de loi à cette exigence : les données *d'une sensibilité particulière*, dont la violation menacerait l'ordre public, la santé ou la vie des personnes, doivent être hébergées chez un prestataire protégé contre l'accès d'autorités étrangères. Le **décret n° 2026-272 du 14 avril 2026** l'applique à l'État, à ses opérateurs et à six groupements d'intérêt public, avec le référentiel SecNumCloud[^c25-daj-sren]. Un projet déjà engagé peut obtenir une dérogation ; dès qu'une offre conforme existe, l'organisme a dix-huit mois pour y passer[^c25-lextenso-sren].

**La circulaire du 5 février 2026** fixe l'ordre des réflexes pour un achat numérique : réutiliser ce que l'administration possède déjà ; sinon, acheter sur le marché, français puis européen ; ne développer soi-même qu'en dernier recours[^c25-bdt-circ].

## 25.3 Ce que disent les contrôleurs

La Cour des comptes a publié en octobre 2025 un rapport sur la souveraineté des systèmes d'information civils de l'État. Elle décrit un pilotage dispersé et des initiatives mal coordonnées, et constate qu'aucune carte des données sensibles n'existe, administration par administration[^c25-ccomptes].

La **commission d'enquête de l'Assemblée nationale** sur les dépendances numériques, présidée par Philippe Latombe avec Cyrielle Chatelain pour rapporteure, a rendu en juillet 2026 plus de 400 pages et 47 recommandations. Quelques constats[^c25-bdt-an] :

- 79 % des dépenses de logiciels passées en 2025 par l'UGAP, la grande centrale d'achat publique, vont à des éditeurs américains, et leur montant a augmenté de 20 % en un an ;
- les achats publics de logiciels américains sont estimés à 1,5 milliard d'euros par an, dont un milliard « substituable » par du logiciel libre selon la rapporteure ;
- au second semestre 2025, Microsoft a reçu 5 587 demandes de divulgation au titre des lois américaines, satisfaites à 75 % ;
- **plus une administration externalise son informatique, plus elle est dépendante.** La gendarmerie, qui a gardé une équipe technique solide et utilise du logiciel libre depuis vingt ans, sert de contre-exemple.

Cette dernière observation est peut-être la plus importante du rapport. Elle dit que la souveraineté commence par des personnes compétentes à l'intérieur.

## 25.4 L'affaire de la plateforme des données de santé

Créée en 2019 pour faciliter la recherche, la **Plateforme des données de santé** (*Health Data Hub*) choisit dans l'urgence le cloud de Microsoft. Le choix est rapide, techniquement défendable, et politiquement explosif : il s'agit des données médicales de 67 millions de personnes. Pendant six ans, les recours et la méfiance des hôpitaux freinent le projet. La copie principale des données de l'assurance maladie n'y sera jamais versée.

Le 23 avril 2026, la plateforme annonce le choix de Scaleway, filiale du groupe Iliad. La bascule est prévue entre la fin de 2026 et le début de 2027[^c25-pds-scaleway].

Le cas enseigne trois choses. **Un choix provisoire dure six ans.** **La confiance des partenaires est une exigence technique comme une autre** : sans elle, la plateforme n'a pas reçu ses données. **Et la voie de sortie aurait dû être prévue dès le premier jour.**

## 25.5 Ce qui manque

Le diagnostic est partagé, les textes existent, et la pratique avance lentement, pour quatre raisons : l'obligation ne touche ni les entreprises ni la plupart des collectivités ; les offres européennes restent moins complètes ; le budget de la migration et celui des licences ne sont pas gérés par les mêmes personnes ; enfin, il n'existe pas de sanction quand on ne fait rien.

> **À retenir.** La France a une doctrine cohérente pour les données sensibles de l'État, avec force de loi depuis 2024 et un décret depuis avril 2026. Les contrôleurs décrivent un pilotage dispersé et une dépendance qui augmente encore. Leur constat le plus utile : garder des compétences en interne protège mieux qu'un label.

[^c25-daj-sren]: [Direction des affaires juridiques de Bercy, fiche technique sur l'article 31 de la loi du 21 mai 2024, 6 mai 2026](https://www.economie.gouv.fr/daj/nouvelle-fiche-technique-sur-la-mise-en-oeuvre-de-larticle-31-de-la-loi-du-21-mai-2024-visant-securiser-et-reguler-lespace-numerique-associee-des).
[^c25-lextenso-sren]: [Acteurs publics, sur le décret du 14 avril 2026, 16 avril 2026](https://acteurspublics.fr/articles/letat-clarifie-enfin-la-liste-des-entites-concernees-par-la-loi-sren/).
[^c25-bdt-circ]: [Banque des Territoires, sur la circulaire du 5 février 2026 relative aux achats numériques](https://www.banquedesterritoires.fr/les-administrations-incitees-acheter-des-solutions-numeriques-souveraines).
[^c25-ccomptes]: [Cour des comptes, « Les enjeux de souveraineté des systèmes d'information civils de l'État », octobre 2025](https://www.ccomptes.fr/fr/publications/les-enjeux-de-souverainete-des-systemes-dinformation-civils-de-letat).
[^c25-bdt-an]: [Banque des Territoires, sur le rapport de la commission d'enquête de l'Assemblée nationale, juillet 2026](https://www.banquedesterritoires.fr/souverainete-numerique-la-mission-de-lassemblee-nationale-appelle-letat-reprendre-la-main).
[^c25-pds-scaleway]: [Plateforme des données de santé, communiqué sur le choix de Scaleway, avril 2026](https://health-data-hub.fr/sites/default/files/2026-04/20260420%20CP%20La%20PDS%20engage%20sa%20migration%20.pdf).

---
