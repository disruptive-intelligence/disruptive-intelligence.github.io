---
title: Chapitre 19 — Tabletop
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

discussion structurée, coordination et procédures

## Synopsis

**La promesse du tabletop** : vérifier que les procédures existent, sont connues, et produisent une coordination fluide quand on les suit — dans un format de discussion structurée où personne n'exécute réellement d'action.

Ce qui est propre au tabletop : la discussion structurée (les participants parlent de ce qu'ils feraient, n'exécutent pas), le focus sur les processus et la coordination (pas sur la prise de décision adversaire dynamique), l'accessibilité (2-4h, 8-20 participants, pas d'infrastructure technique).

**Ce que le tabletop teste :** connaissance des processus, coordination entre les rôles, qualité de la prise de décision sur scénario scripté, identification des angles morts procéduraux.

**Ce que le tabletop ne teste PAS :** compétences techniques individuelles, performance sous stress extrême (le stress d'un tabletop n'est pas celui d'un incident réel), capacité réelle à exécuter (dire « je confine le serveur » dans un tabletop ne prouve pas qu'on sait le faire techniquement), adaptation adversaire (le Red ne s'adapte pas dans un tabletop — il déroule le scénario).

Les trois niveaux : technique (SOC/CERT/IT), stratégique (COMEX/juridique/communication), hybride (couvert au Ch.21).

## La question qui change tout

La différence entre une réunion et un tabletop tient souvent à une relance. Un participant annonce : « Nous prévenons le prestataire. » L'animateur demande : « Avec quel numéro ? Qui appelle ? Montrez-moi. » La personne ouvre son ordinateur et découvre que l'annuaire se trouve sur le serveur que l'on vient d'éteindre. En vingt secondes, on a appris davantage qu'avec un questionnaire de dix pages.

Employez cette relance avec douceur et régularité. « Comment le savez-vous ? », « De qui dépend cette autorisation ? », « Combien de temps cela prend-il réellement ? » Le verbe *vérifier* est toujours préférable au verbe *supposer*. Quand la vérification est simple, faites-la pendant la séance : appelez le numéro, ouvrez le document, cherchez la clé du local.

## Trois heures bien employées

| Moment | Contenu |
|---|---|
| 0 h 00 | Objectifs, règles, rappel que l'on teste le dispositif et non les personnes |
| 0 h 15 | Situation initiale et première série de décisions |
| 0 h 50 | Aggravation : une information arrive en retard, une autre est fausse |
| 1 h 30 | Pause courte |
| 1 h 40 | Conséquences externes : client, autorité, presse |
| 2 h 15 | Saut dans le temps : trois jours plus tard, équipes fatiguées, reprise partielle |
| 2 h 35 | Débriefing à chaud, puis choix de trois actions |

Le saut dans le temps mérite une place permanente. La plupart des exercices s'arrêtent lorsque la situation devient stable. Or les difficultés les plus longues commencent à ce moment : relèves, commandes en retard, saisies manuelles à reprendre, salariés épuisés.

## Savoir ce que l'on n'a pas prouvé

Une équipe qui a parfaitement parlé n'a pas parfaitement agi. Complétez donc la discussion par de petites vérifications réelles, les jours suivants. On restaure un serveur, on appelle l'astreinte un dimanche, on isole un poste de test. Le tabletop indique *quoi* vérifier ; ces gestes établissent si cela fonctionne. Ensemble, ils coûtent peu et évitent la confiance trompeuse que laisse une belle réunion.

> **🪞 MIRRORGATE — Épisode 19 :** Diane analyse les « exercices » passés d'Hélio — en réalité des présentations PowerPoint. « Ce n'était pas un tabletop. C'était une réunion d'information. Un tabletop fait mal : les participants doivent prendre des décisions, affronter des dilemmes, réaliser qu'ils ne savent pas quelque chose qu'ils auraient dû savoir. »

---
