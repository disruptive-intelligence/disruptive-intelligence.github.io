---
title: Chapitre 33 — Le plan de sortie
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 33.1 Un document de quatre pages

Un **plan de sortie** décrit comment quitter un fournisseur. Il n'annonce pas un départ. Il sert à rester dans de bonnes conditions. On en écrit un pour chaque dépendance de la case « agir maintenant », et il répond à huit questions.

1. Quelles données faut-il récupérer, et quel volume ?
2. Dans quel format sortent-elles, et avec quel outil ?
3. Vers quoi va-t-on ? Une solution précise, avec son nom et son prix.
4. Que perd-on en route : fonctions, historique, automatisations ?
5. Qui fait le travail, et avec quelles compétences ?
6. En combien de temps : en urgence, puis proprement ?
7. Combien cela coûte-t-il ?
8. Qu'est-ce qui déclenche le plan, et qui décide ?

## 33.2 Deux vitesses

On distingue la **sortie préparée**, sur plusieurs mois, et la **sortie d'urgence**, en quelques jours. La seconde n'essaie pas de tout remplacer. Elle rétablit le minimum : pouvoir écrire, se joindre, accéder aux documents essentiels. Les sept cas du chapitre 17 réclamaient la seconde, et la plupart des plans ne décrivent que la première.

## 33.3 L'essai, seule preuve

Un plan qui n'a pas été essayé est une hypothèse. L'essai minimal tient en une journée : on exporte un échantillon réel, on l'importe dans la solution de rechange, et l'on demande à un utilisateur de travailler avec.

Yann Kerbrat le fait avec la base de données des pompes. L'export prend onze heures au lieu des deux prévues. Trois types de champs n'existent pas dans la base d'arrivée. Une des procédures d'alerte s'appuyait sur une fonction propre au fournisseur, et personne ne s'en souvenait. Coût de l'essai : deux personnes, un jour. Coût de la même découverte pendant une crise : incalculable.

## 33.4 Éviter de se lier davantage

La sortie se prépare dès la construction. Quatre habitudes suffisent à la garder possible :

- préférer un service fondé sur un **standard ouvert** (PostgreSQL, Kubernetes, S3, OpenID Connect) à son équivalent propriétaire ;
- isoler ce qui est propriétaire derrière une couche que l'on maîtrise ;
- décrire l'infrastructure par du code, pour pouvoir la reconstruire ;
- **noter la raison** chaque fois que l'on choisit quand même le propriétaire.

La dernière n'interdit rien. Elle évite que le verrou s'installe sans que personne l'ait décidé.

> **À retenir.** Le plan de sortie tient en quatre pages et répond à huit questions. Il en faut une version d'urgence. Un essai d'une journée révèle ce que le document cache. On préserve sa liberté en choisissant des standards ouverts et en notant les exceptions.

---
