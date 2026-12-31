---
title: Chapitre 30 — Métriques, évaluation et retour sur investissement
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VI — Programme, anti-patterns et culture (ch.28-31)
  - index.md
---

## Synopsis

**Métriques de processus :** nombre d'exercices, taux de participation des décideurs, nombre de recommandations produites, taux d'implémentation, délai moyen d'implémentation.

**Métriques d'impact :** angles morts identifiés et corrigés, amélioration de la coordination de crise (temps d'escalade, complétude des notifications), amélioration de la connaissance des processus (testée avant/après).

**Métriques de maturité :** modèle en 5 niveaux — Initial, Réactif, Défini, Géré, Optimisé. Le niveau 5 se caractérise par l'intégration de la pensée adversaire dans les décisions quotidiennes, pas seulement dans les exercices formels.

**Le piège de la métrique de vanité :** « on a fait 4 exercices » ne dit rien sur leur qualité. Lien direct avec les anti-patterns du Ch.29.

**La métrique ultime :** le « temps de surprise » lors d'un incident réel. L'organisation qui a pratiqué le red teaming est-elle moins surprise quand le réel arrive ?

## Cinq mesures qui disent quelque chose

1. **Le délai avant la première décision utile,** mesuré avec le même scénario à un an d'intervalle.
2. **La part des actions closes *et vérifiées*.** Une action déclarée terminée sans essai compte pour zéro.
3. **Le nombre d'hypothèses passées de « fragile » à « vérifiée »,** qui représente directement le travail accompli.
4. **Le taux de répétition :** combien de constats figuraient déjà dans le rapport précédent ?
5. **Les décisions modifiées** à la suite d'une contradiction. Zéro sur une année entière signale que la fonction est décorative.

N'additionnez pas ces chiffres dans une note globale. Une moyenne cacherait précisément ce qui ne va pas.

## Parler du retour sur investissement sans tricher

Personne ne peut démontrer qu'un incident évité aurait eu lieu. Annoncer « nous avons économisé quatre millions » est donc fragile, et un bon directeur financier le verra immédiatement. Une autre présentation résiste mieux : « Cet exercice a coûté 18 000 euros. Il a montré que notre reprise demande cinq jours et non un. Chaque jour d'arrêt coûte environ 200 000 euros. La correction proposée en coûte 40 000 et ramène la durée estimée à trois jours. » Les hypothèses sont visibles, et chacun peut les contester. La direction choisit alors en connaissance de cause, ce qui constitue le but de toute la discipline.

## Quand un chiffre s'améliore trop vite

Méfiez-vous des progrès spectaculaires. Le temps d'activation est passé de deux heures à dix minutes ? Vérifiez si les participants connaissaient la date. Toutes les recommandations sont closes ? Regardez si elles n'ont pas été rédigées plus facilement. Une mesure devient trompeuse dès qu'elle sert à récompenser. Réservez-la à l'apprentissage, et gardez toujours, à côté du nombre, une phrase qui raconte ce qui s'est réellement passé.

> **🪞 MIRRORGATE — Épisode 30 :** Bilan à un an. 87 recommandations, 52 implémentées. Temps d'activation de la cellule de crise : de « jamais testé » à 45 minutes. Lors d'un incident mineur réel en octobre (phishing ciblé avec compromission de 2 postes), le SOC escalade en 12 minutes, le confinement en 35 minutes, le RSSI active le canal de crise prédéfini sans qu'on le demande. Diane : « Ça, c'est la métrique qui compte. »

---
