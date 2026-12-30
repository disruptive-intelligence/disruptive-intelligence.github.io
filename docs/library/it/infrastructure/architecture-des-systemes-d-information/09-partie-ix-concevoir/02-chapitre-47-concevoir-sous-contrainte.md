---
title: Chapitre 47 — Concevoir sous contrainte
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IX — Concevoir
  - index.md
---

## 47.1 Les arbitrages classiques, et ce qu'ils coûtent

| Arbitrage | Ce qu'on gagne | Ce qu'on paie | Quand il est juste |
|---|---|---|---|
| **Redonder** | La continuité | Un coût au moins doublé, de la complexité | Quand l'interruption tolérable est plus courte que le délai de remise en service |
| **Segmenter finement** | Une propagation limitée | Des flux à maintenir, un dépannage plus long | Quand les conséquences d'une propagation sont graves |
| **Centraliser** | De la simplicité, des économies | Une dépendance au lien | Quand le lien est fiable |
| **Externaliser** | Des compétences | De la maîtrise | Selon ce que l'organisation sait exploiter |
| **Chiffrer partout** | De la confidentialité | De la visibilité, des clés à gérer | Selon la sensibilité et la capacité à observer aux extrémités |
| **Authentifier une seule fois** | Du confort | Un jeton qui ouvre tout | Selon la sensibilité des étapes |

## 47.2 L'architecture qui optimise tout n'existe pas

Le réflexe du débutant est de cocher toutes les cases. Son architecture est redondée, segmentée, chiffrée, journalisée, authentifiée à chaque étape. Voici ce qui se passe souvent ensuite.

Le premier mois, l'architecture est validée ; elle est excellente sur le papier. Au bout de six mois, le déploiement a pris du retard, car il y a trop de composants à intégrer. Au bout d'un an, l'exploitation ne suit plus : deux personnes pour quinze composants. Six mois plus tard, des contournements apparaissent pour tenir les délais. À deux ans, la segmentation est partiellement désactivée « en attendant ». À trois ans, l'architecture réelle ressemble à celle que l'on voulait éviter, avec le coût de celle que l'on avait conçue.

> **Une architecture qu'une organisation ne sait pas exploiter se dégrade jusqu'à son niveau réel de compétence, après avoir coûté le prix de l'ambition.**

Ce principe permet de répondre à plusieurs affirmations courantes. « L'orchestration de conteneurs est plus moderne » : peut-être, mais elle introduit un système distribué à exploiter. « Les microservices sont un signe de maturité » : la maturité est de savoir les exploiter. « Plusieurs fournisseurs cloud, c'est plus résilient » : ce sont surtout deux plateformes à maîtriser. « Plus de segmentation, c'est plus sûr » : oui, jusqu'au point où les flux deviennent ingérables et sont contournés. « Nous avons de la haute disponibilité » : une redondance non testée est une croyance.

Un composant techniquement excellent que personne ne sait exploiter dégrade l'architecture au lieu de l'améliorer. Posez donc la question : *combien de personnes faudra-t-il pour tenir cette architecture, et les avons-nous ?*

## 47.3 Concevoir pour ce qu'on sait exploiter

Quatre signes trahissent une architecture trop ambitieuse. Si elle exige une compétence que personne n'a, il faut la simplifier, ou acquérir la compétence *avant*. Si elle comporte trop de composants pour l'équipe, il faut réduire, ou externaliser une partie. Si elle suppose des procédures qui n'existent pas, il faut les écrire, ou choisir un modèle qui s'en passe. Si sa bascule ne peut être testée que rarement, il faut choisir un modèle testable.

Le dernier signe se découvre tard. Une redondance que l'on ne peut tester qu'une fois par an, pendant une fenêtre difficile à obtenir, finit par ne pas l'être.
