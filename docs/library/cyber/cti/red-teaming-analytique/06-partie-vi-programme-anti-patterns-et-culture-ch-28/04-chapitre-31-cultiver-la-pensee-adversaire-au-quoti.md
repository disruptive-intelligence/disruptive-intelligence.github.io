---
title: Chapitre 31 — Cultiver la pensée adversaire au quotidien
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VI — Programme, anti-patterns et culture (ch.28-31)
  - index.md
---

## Synopsis

Le red teaming analytique ne peut pas être qu'un événement — il doit devenir un état d'esprit permanent.

**Les micro-exercices :** « 5 minutes Red Team » intégrés aux réunions régulières. À chaque décision de sécurité : « Si j'étais l'adversaire, comment contournerais-je cette mesure ? » Ce n'est pas un exercice formel, c'est un réflexe.

**Le « Red Team of One » :** l'analyste qui applique les TAS individuellement dans son travail quotidien. Devil's Advocacy sur ses propres analyses, pre-mortem sur ses propres recommandations, What-If sur ses propres hypothèses.

**La culture de la critique constructive :** développement progressif d'une culture où le désaccord argumenté est valorisé, où les hypothèses sont explicitement formulées, où les erreurs sont sources d'apprentissage, où le doute méthodique est signe de professionnalisme.

**Limites à reconnaître :** paralysie par l'analyse, cynisme (tout critiquer sans rien proposer), instrumentalisation (bloquer des décisions qu'on n'aime pas). Le red teaming est un outil de décision éclairée, pas un outil de blocage.

## Cinq minutes, mode d'emploi

À la fin d'une décision ordinaire, une personne pose l'une de ces questions, à tour de rôle.

- Que devrait-il se passer pour que nous regrettions cette décision ?
- Quelle information avons-nous choisie parce qu'elle était facile à trouver ?
- Qui n'est pas dans la pièce et verrait un problème ?
- Si un concurrent prenait cette décision, que penserions-nous de lui ?
- À quel signe saurons-nous qu'il faut changer d'avis ?

Une seule question par réunion suffit. La rotation compte beaucoup : si la même personne la pose toujours, elle devient « celle qui critique », et le groupe cesse de l'entendre.

## Travailler seul, puis avec une machine

Le red teamer solitaire a un adversaire difficile, puisqu'il connaît déjà ses propres arguments. Quelques artifices aident. Écrivez votre conclusion, laissez passer une nuit, puis rédigez la critique qu'en ferait un collègue sévère. Donnez une probabilité à vos prévisions et relisez-les dans trois mois. Changez de support : une erreur invisible à l'écran apparaît parfois sur le papier.

Un modèle de langage peut servir de partenaire. Demandez-lui les cinq meilleures objections à votre raisonnement, ou le point de vue d'un métier que vous connaissez mal. Il produira rapidement des idées, parfois utiles, parfois creuses. Deux limites doivent rester présentes à l'esprit. Il tend à suivre la direction suggérée par votre question ; demandez donc explicitement la thèse contraire, dans une conversation nouvelle. Et il n'a aucune conviction : comme l'avocat du diable, il ne remplace pas la personne qui voit réellement un danger. Ne lui confiez jamais un plan de défense confidentiel dans un service que votre organisation n'a pas autorisé.

## Savoir s'arrêter

La culture du doute a besoin d'une fin. Une fois la décision prise, on l'exécute sincèrement, y compris lorsqu'on l'avait contestée. On la réexamine à la date prévue ou lorsqu'un signal défini apparaît. Sans cette règle, la contradiction permanente épuise tout le monde et donne raison à ceux qui la jugeaient inutile. Le désaccord avant la décision et la loyauté après elle ne s'opposent pas. Ils se rendent mutuellement possibles.

> **🪞 MIRRORGATE — Épisode 31 :** Six mois plus tard. Le SOC manager a spontanément intégré un « round Red Team » dans son daily standup. Le RSSI inclut un slide « hypothèses et limites » dans chaque présentation au COMEX. Et le DG, lors du dernier board, a demandé au DAF : « Quel est le pre-mortem de cette acquisition ? Quels sont les scénarios d'échec que personne ne veut évoquer ? » Diane réalise que le plus grand succès de MIRRORGATE n'est pas les exercices — c'est le changement de posture intellectuelle.

---
