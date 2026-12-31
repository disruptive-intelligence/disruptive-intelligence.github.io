---
title: 'Chapitre 14 — L''accès conditionnel : décider à chaque demande'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

Un vigile qui laisse entrer tout porteur de badge fait mal son travail. Un bon vigile remarque que le badge est utilisé à trois heures du matin par quelqu'un qui ne ressemble pas à la photo. L'**accès conditionnel** donne ce discernement à la machine.

## 14.1 Les signaux et les décisions

À chaque demande, le système examine des **signaux** : l'identité et ses groupes, l'appareil et son état, le réseau et le pays, l'application visée, le niveau de risque calculé d'après le comportement. Il rend ensuite une **décision** qui n'est pas binaire. Il peut autoriser, refuser, exiger une authentification plus forte, demander un appareil géré, ou n'ouvrir qu'une version limitée qui permet de lire sans télécharger.

Cette logique est l'application concrète du *zero trust*, dont le NIST a posé les principes en 2020 : aucune confiance accordée du seul fait de l'emplacement réseau, une décision prise par ressource et par session, fondée sur l'état observé de l'identité et de l'appareil.[^nist207] L'expression a tellement servi à vendre des boîtiers qu'on l'emploie avec méfiance. Les principes, eux, tiennent bien.

## 14.2 Un socle de règles

Une bonne politique contient peu de règles, chacune lisible par quelqu'un qui ne l'a pas écrite. Voici un socle qui convient à la majorité des organisations.

|Règle|Pour qui|Ce qu'elle empêche|
|-----|--------|------------------|
|Bloquer les protocoles anciens|Tous|Les connexions qui ignorent le second facteur|
|Exiger plusieurs facteurs|Tous, toutes applications|L'usage d'un mot de passe volé|
|Exiger une méthode résistante à l'hameçonnage|Administrateurs, finance, direction|Le relais en temps réel|
|Exiger un appareil géré et conforme|Accès aux données sensibles|L'usage d'un jeton ou d'un compte depuis la machine de l'attaquant|
|Bloquer la connexion par code d'appareil|Tous, sauf exceptions nommées|L'hameçonnage par code|
|Protéger l'ajout d'une méthode et l'enregistrement d'un appareil|Tous|La prise de contrôle durable|
|Bloquer ou exiger une remédiation en cas de risque élevé|Tous|Les identifiants déjà en circulation|
|Raccourcir la session|Appareils non gérés|Le vol de session sur une machine personnelle|

L'exigence d'un **appareil géré** est sans doute la règle la plus sous-estimée. Elle arrête la plupart des attaques décrites jusqu'ici, y compris certaines qui franchissent l'authentification, parce que l'attaquant opère depuis une machine qui n'est pas la vôtre. Encore faut-il protéger l'enregistrement des appareils, comme l'a montré la campagne de novembre 2026.

## 14.3 Les trous dans la clôture

Les politiques sont rarement mauvaises. Ce sont les **exceptions** qui les vident. Un groupe « exclusions temporaires », créé pendant une migration, compte trois ans plus tard quatre-vingts personnes dont le directeur général. Des règles énumèrent les applications protégées au lieu de protéger tout sauf une liste, si bien que chaque application nouvelle naît sans protection. Les emplacements « de confiance » incluent la plage d'adresses d'un ancien prestataire.

Il faut donc écrire les règles en négatif, tout le monde et toutes les applications sauf exception. Chaque exception reçoit un motif, un propriétaire et une date de fin. Et l'on teste avec un compte ordinaire, en essayant réellement de passer, plutôt qu'en relisant l'écran de configuration.

## 14.4 Déployer sans enfermer tout le monde dehors

Toutes les plateformes sérieuses proposent un mode d'observation, où la règle est évaluée sans être appliquée. Deux semaines de ce régime montrent qui serait bloqué et pourquoi. On active ensuite par groupes, un matin de début de semaine, avec un compte de secours exclu de toutes les règles et **vérifié la veille** (chapitre 26). L'histoire de l'administrateur qui bloque tout le monde, lui compris, un vendredi à 18 heures, se répète chaque année.

## 14.5 Ce que vaut un appareil

Puisque l'état de l'appareil pèse dans la décision, il faut savoir ce que l'on mesure. Un appareil **enregistré** est seulement connu : quelqu'un l'a déclaré. Un appareil **géré** reçoit les réglages de l'entreprise. Un appareil **conforme** a prouvé récemment qu'il les respecte, avec un disque chiffré, un système à jour et une protection active. Seul le dernier mérite qu'on lui fasse confiance, et beaucoup de politiques se satisfont par erreur du premier.

La preuve elle-même a des limites. L'appareil répond de lui-même, et une machine compromise peut mentir. On renforce la mesure en croisant plusieurs sources : l'outil de gestion, la protection du poste, l'attestation de la puce. Quand la protection signale une infection, l'accès aux données se ferme automatiquement, puis se rouvre une fois la machine nettoyée. Cette boucle entre le poste et l'identité est l'un des meilleurs investissements possibles, parce qu'elle agit sans attendre qu'un analyste lise l'alerte.

Les téléphones personnels demandent une solution intermédiaire. Plutôt que de gérer l'appareil entier, ce que peu de salariés acceptent, on protège **les seules applications professionnelles**, avec leur propre code et un effacement limité à leurs données.

[^nist207]: NIST, SP 800-207, [*Zero Trust Architecture*](https://csrc.nist.gov/pubs/sp/800/207/final), 2020.

---
