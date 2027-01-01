---
title: Chapitre 23 — Une équipe en bon état
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie V — L'équipe
  - index.md
---

## 23.1 La fatigue est un risque

Dans la même étude, 48 % des professionnels se disent épuisés par l'effort nécessaire pour rester à jour, et 47 % se sentent souvent débordés par leur charge de travail. En France, l'enquête du CESIN et d'Advens relevait en 2021 qu'environ 60 % des responsables de sécurité étaient stressés. La proportion était descendue à 50 % en 2024[^c23-stress].

Il y a là une question humaine, et aussi une question de sécurité. Une personne épuisée ferme des alertes sans les lire, évite les conversations difficiles, puis s'en va avec ce qu'elle savait. Un décideur qui laisse son équipe s'user crée une vulnérabilité que nul scanner ne signalera.

## 23.2 Ce qui use

Le volume de travail compte moins qu'on ne le croit. Trois situations usent davantage. **La responsabilité sans pouvoir** : on reproche à l'analyste des vulnérabilités que seuls d'autres peuvent corriger. **Le bruit** : des centaines d'alertes dont aucune n'a d'importance. **L'absence de fin** : un travail où rien n'est jamais terminé.

Chacune a un remède de gestion. Le tableau des vulnérabilités porte le nom du service qui doit corriger. Une règle d'alerte qui n'a rien donné d'utile en trois mois est modifiée ou supprimée. Et l'on marque les fins : un chantier clos se fête, même modestement.

## 23.3 Après une erreur

Un jour, quelqu'un de l'équipe manquera une alerte ou coupera le mauvais serveur. La réaction du responsable dans l'heure qui suit décide de ce qu'il saura pendant les cinq années suivantes. S'il cherche un coupable, on lui cachera les erreurs. S'il cherche comment une personne compétente a pu en arriver là, on les lui apportera.

L'analyse **sans recherche de faute** (*blameless*) suit une règle simple : on reconstitue ce que la personne voyait et savait au moment d'agir, puis l'on modifie la situation. Chez Ardelane, une analyste a fermé une alerte réelle parce qu'elle ressemblait à vingt fausses alertes de la journée. On a corrigé la règle qui produisait les vingt autres. Cette approche ne couvre ni la malveillance ni la dissimulation, et il faut le dire.

## 23.4 La personne qui dirige

Le responsable est le plus exposé à l'isolement : il porte des risques que les autres ne veulent pas entendre, et il ne peut pas tout raconter à son équipe. Un cercle de pairs, comme le CESIN, le CLUSIF ou un groupe sectoriel, donne un endroit où parler. Il organise aussi sa propre absence. Deux semaines de congé sans téléphone, avec un remplaçant qui décide vraiment, constituent le meilleur test de l'organisation.

[^c23-stress]: Le Monde Informatique, [Chez les RSSI, le stress existe, mais il est mieux vécu](https://www.lemondeinformatique.fr/actualites/lire-chez-les-rssi-le-stress-existe-mais-il-est-mieux-vecu-95574.html), sur l'étude CESIN-Advens ; ISC2, étude citée au chapitre 22.

---
