---
title: Chapitre 10 — Devil's Advocacy
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

## Synopsis

La technique la plus ancienne et la plus fondamentale. Le Devil's Advocate n'exprime pas son opinion personnelle — il défend systématiquement la position contraire pour tester la solidité de l'hypothèse dominante.

Protocole en 5 étapes. Applications cyber : challenger la stratégie, les conclusions CTI, les décisions de crise. Règles de facilitation : mandaté (pas auto-proclamé), temporaire (pas un rôle permanent), dépersonnalisé (challenge l'argument, pas la personne). Pièges : DA de façade, complaisant, toxique.

## Le protocole, étape par étape

1. **Écrire la position dominante en une phrase,** et la faire approuver par ceux qui la défendent. Si elle change pendant la séance, on recommence. Beaucoup de désaccords disparaissent déjà ici, parce que chacun défendait une phrase différente.
2. **Lister ce qui la soutient.** On distingue les faits, les suppositions et les habitudes.
3. **Construire la meilleure position contraire.** Elle doit être assez solide pour qu'une personne intelligente puisse la soutenir de bonne foi.
4. **Débattre pendant un temps fixé,** en répondant aux arguments et non aux intentions.
5. **Conclure par écrit.** La position est maintenue, modifiée ou abandonnée, avec la raison, et l'on note ce qui pourrait la remettre en cause.

La dernière étape est la plus souvent sautée. Sans elle, la contradiction devient un divertissement, et chacun repart avec son avis initial, un peu plus convaincu.

## Un exemple mené jusqu'au bout

La position dominante est la suivante : « Il faut externaliser notre surveillance de nuit. » Ses défenseurs avancent le coût, le manque de candidats et l'expérience du prestataire. L'avocat du diable ne répond pas que le prestataire est mauvais, ce qu'il ignore. Il construit une autre thèse : la nuit, le problème n'est pas de *voir*, mais de *décider*. Un prestataire qui détecte à 3 heures une attaque en cours devra réveiller quelqu'un, et personne ne lui a donné le droit de couper un serveur.

La décision initiale n'est pas renversée. Elle s'enrichit d'une condition : le contrat est signé uniquement si une liste d'actions autorisées sans validation y est jointe. L'organisation paie le même prix et reçoit un service utile. Voilà à quoi ressemble une contradiction réussie, dans laquelle personne n'a gagné le débat.

## Ce que dit la recherche

La technique possède une faiblesse connue. Dans une étude publiée en 2001, Charlan Nemeth et ses collègues ont comparé plusieurs formes d'avocat du diable avec la présence d'une personne qui croyait réellement à une opinion minoritaire. Cette dernière faisait mieux réfléchir le groupe que toutes les versions jouées.[^nemeth] Un rôle attribué s'écoute poliment ; une conviction oblige à répondre.

Tirez-en deux conséquences. Cherchez d'abord s'il existe dans l'organisation quelqu'un qui pense vraiment le contraire, et donnez-lui la parole avec les moyens de préparer son argument. N'utilisez l'avocat du diable que si cette personne n'existe pas ou ne peut pas parler librement. Dans ce cas, laissez-lui le temps de se convaincre elle-même : deux jours de préparation valent mieux qu'un rôle distribué en début de réunion.

> **🪞 MIRRORGATE — Épisode 10 :** Diane joue le DA au comité de revue stratégique. Le RSSI : « Priorité Zero Trust et SOC 24/7. » Diane : « Votre Zero Trust couvre l'IT. L'attaquant est passé par l'OT. Votre SOC analyse les logs Windows. L'attaquant a utilisé des protocoles ICS. En quoi cette roadmap empêche le scénario qui s'est déjà produit ? »

[^nemeth]: C. Nemeth, K. Brown et J. Rogers, [Devil's advocate versus authentic dissent](https://onlinelibrary.wiley.com/doi/10.1002/ejsp.58), *European Journal of Social Psychology*, 2001.

---
