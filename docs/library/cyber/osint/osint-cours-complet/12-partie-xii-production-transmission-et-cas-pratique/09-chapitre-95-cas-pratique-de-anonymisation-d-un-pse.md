---
title: 'Chapitre 95 — Cas pratique : dé-anonymisation d''un pseudonyme'
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XII — Production, transmission et cas pratiques
  - index.md
---

## 95.1 Le mandat que l'on refuse

Un compte X pseudonyme `@whistleblower_fr` publie depuis 6 mois des allégations détaillées de fraude contre une grande entreprise française, en se présentant comme un ancien employé. Le cabinet d'avocats de l'entreprise demande à l'analyste **d'identifier l'auteur**, en vue d'une action en diffamation.

**Décision : non, pas cette question-là.** L'auteur a toutes les apparences d'un **lanceur d'alerte**, et le demandeur est l'entreprise mise en cause.

Le droit protège d'abord **la confidentialité**. Divulguer l'identité d'un lanceur d'alerte dont on a eu connaissance dans le circuit d'un signalement est puni de 2 ans et 30 000 € (loi du 9 décembre 2016, art. 9).[^lanceur] Faire **obstacle à un signalement** est puni d'un an et 15 000 € (art. 13), et une action abusive expose à une amende civile qui peut atteindre 60 000 €. Les **représailles** sont interdites, et votre rapport en serait l'instrument.

Le contexte récent joue dans le même sens. Depuis le décret du 30 avril 2026 sur les **procédures-bâillons**, le juge civil peut rejeter rapidement une action destinée à faire taire, et faire avancer les frais par le demandeur.[^slapp]

Cette protection a une limite : elle suppose une personne physique de bonne foi, et des conditions pour une divulgation **publique**. Mais ce n'est pas à l'analyste d'en juger, et c'est précisément pourquoi il ne répond pas à la question posée.

**Ce que l'on propose à la place.** Vérifier si les **allégations** sont étayées par des sources publiques. C'est utile au client, à ses avocats, et sans danger pour l'auteur. Le refus et la contre-proposition sont écrits.

## 95.2 Le mandat que l'on accepte

**Le cas retenu.** Une chercheuse est harcelée depuis 6 mois par un compte X pseudonyme, `@verite_labo`, qui a publié son adresse et la photo de son immeuble. Son avocat mandate l'analyste. La question n'est pas « qui est-ce ? » mais : **« quels éléments rendront la plainte exploitable, et le compte peut-il être rattaché à d'autres comptes ? »**

**Pourquoi c'est légitime.** La demandeuse est la victime, les faits sont des délits (harcèlement en ligne, art. 222-33-2-2 ; divulgation d'informations mettant en danger, art. 223-1-1), et le résultat va à son avocat puis à l'enquêteur.

**Règles fixées d'avance.**

- Aucun contact avec le compte, aucun lien piégé.
- Un nom éventuel reste une **hypothèse**, dans une annexe remise à l'avocat seul.
- Rien n'est publié, même « pour aider ».

**Profil.**

- `@verite_labo`, créé en juillet 2025, 287 messages en 6 mois.
- Avatar : visage généré par IA (yeux alignés, aucun double en recherche inversée).
- « À propos de ce compte » : basé en France, un changement de pseudonyme.

**Premier geste : préserver.** Export des messages, captures avec adresse et heure, hash, et constat de commissaire de justice pour les trois messages les plus graves. Le signalement à la plateforme vient **après** : une suspension efface l'accès aux preuves.

## 95.3 Étape 2 — Analyse des posts

**Patterns.**

- 287 messages en 6 mois, environ 1,6 par jour.
- Horaires : surtout 19 h-23 h, heure française.
- Jours : très peu le week-end.
- Détails précis sur le laboratoire (réunions, calendrier d'un appel à projets).
- Ancien pseudonyme retrouvé dans des réponses archivées : `labo_verites`.

**Conclusion préliminaire.** Une personne, probablement proche du milieu professionnel de la victime. Rien de plus.

## 95.4 Étape 3 — Stylométrie légère

**Échantillonnage de 30 posts longs.**

**Indicateurs récurrents.**

- Tournures spécifiques (« j'ajoute », « il faut savoir que », « rappelons que »).
- Ponctuation : usage généreux du point-virgule.
- Émojis : aucune utilisation.
- Capitalisations : sobre.
- Vocabulaire : « gouvernance », « processus », « conformité », « éthique ».

**Hypothèse.** Auteur diplômé, à l'aise avec le vocabulaire administratif. Cela décrit des milliers de personnes : utile pour écarter, pas pour désigner.

## 95.5 Étape 4 — Recherche cross-plateformes

**Recherche des deux pseudonymes.** Rien pour `verite_labo`. `labo_verites` existe sur un forum universitaire, avec des messages de 2023.

**Comparaison.** Même sujet, mêmes griefs, mêmes tournures, et une phrase reprise mot pour mot.

**Portée.** Le lien entre les deux comptes est **probable** : le pseudonyme est peu courant et le contenu concorde.

**Arrêt volontaire.** Le profil du forum affiche une ville et un domaine d'activité. L'analyste les note, sans chercher de nom.

## 95.6 Étape 5 — Le piège du groupe de suspects

**La tentation.** Chercher sur LinkedIn les collègues et anciens collègues de la victime dans ce domaine, et comparer.

**Ce que cela donnerait.** Vingt-trois profils correspondants, dont un « qui colle bien ».

**Pourquoi c'est un mauvais raisonnement.** On a construit soi-même la liste, à partir de critères larges. Dans un groupe de vingt-trois personnes, il y en aura **toujours** une qui colle mieux que les autres, y compris si le coupable n'y figure pas.

**Ce que cela coûterait.** Vingt-deux innocents profilés, et peut-être un vingt-troisième désigné à tort.

## 95.7 Étape 6 — Ce qui permettrait vraiment d'identifier

**Par la justice, avec des données que l'OSINT n'a pas.**

- Adresses IP de connexion et numéro ou adresse d'inscription, demandés à X et au forum sur réquisition.
- Identité de l'abonné chez l'opérateur, avec date, heure et port source.
- Exploitation du téléphone et de l'ordinateur en cas de perquisition.

**Le temps presse.** Ces données ne sont gardées que pour une durée limitée, souvent un an. La plainte doit donc partir vite, avec les identifiants numériques des comptes et l'adresse exacte de chaque message.

## 95.8 Étape 7 — Vérifications complémentaires

**Avant conclusion, vérifications.**

**Explication rivale.** Deux personnes peuvent partager un pseudonyme et des griefs, ou l'une copier l'autre. La phrase identique peut venir d'un texte commun : recherche faite, aucun texte source trouvé.

**Chronologie.** Le premier message agressif suit de quatre jours la publication d'un résultat contesté. Élément de contexte pour l'enquêteur.

**Sécurité de la victime.** Son adresse circule : demande de retrait à la plateforme, déréférencement, alerte aux proches, et conseils du cours [OPSEC & privacy](../../../cti/opsec-privacy/index.md).

## 95.9 Étape 8 — Cotation finale et formulation

**Conclusion.** Lien entre les deux comptes : probable. Confiance dans l'analyse : modérée. Identité de l'auteur : **non déterminable** en source ouverte.

**Formulation pour rapport.**

> Le compte `@verite_labo` a publié, entre juillet et décembre 2025, 41 messages visant la plaignante, dont 3 divulguent son adresse (pièces 1 à 41). Il a porté auparavant le pseudonyme `labo_verites`, également utilisé sur un forum universitaire en 2023 (pièces 42 à 47). Il est probable que les deux comptes aient le même auteur. L'identification de celui-ci relève de réquisitions, dont la liste est proposée en annexe.

## 95.10 Étape 9 — Discussion éthique

**Pour tout mandat d'identification, trois questions.**

- Qui demande, et que fera-t-il du nom ?
- La personne recherchée a-t-elle un droit à l'anonymat (alerte, source, victime, opposant) ?
- Si je me trompe de personne, que lui arrive-t-il ?

Une réponse gênante à l'une des trois suffit pour refuser ou réorienter.

## 95.11 Pédagogie

Ce cas illustre :

- Refus argumenté, avec une contre-proposition utile.
- Préservation avant signalement.
- Rattachement de comptes entre eux, plutôt que d'un compte à une personne.
- Piège du groupe de suspects que l'on a soi-même constitué.
- Passage de relais à la justice, avec des identifiants exploitables.

[^lanceur]: Le Club des juristes, [Lanceurs d'alerte : qui protège ceux qui nous alertent ?](https://www.leclubdesjuristes.com/droit/lanceurs-dalerte-qui-protege-ceux-qui-nous-alertent-17842/).
[^slapp]: Banque des Territoires, [Liberté d'expression : un décret transpose la directive sur les procédures-bâillons](https://www.banquedesterritoires.fr/liberte-dexpression-un-decret-transpose-la-directive-sur-les-procedures-baillons), mai 2026.

-----
