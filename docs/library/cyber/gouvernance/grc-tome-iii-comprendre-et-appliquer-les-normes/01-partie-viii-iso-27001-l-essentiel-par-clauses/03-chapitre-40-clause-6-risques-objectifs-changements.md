---
title: 'Chapitre 40 — Clause 6 : risques, objectifs, changements'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

Si l'on ne devait lire qu'une clause, ce serait celle-ci. Elle relie ce que l'on craint à ce que l'on fait. Une entreprise qui installe des outils sans passer par elle peut être bien protégée. Elle ne pourra pas expliquer pourquoi.

## 40.1 Deux sortes de risques (6.1.1)

La norme demande d'abord de réfléchir aux **risques et opportunités du système lui-même**. Que se passerait-il si la seule personne qui connaît le SMSI partait ? Si la direction changeait ? Si le rachat d'une société doublait le périmètre ? Cette réflexion tient en un quart de page. Elle est souvent oubliée, parce qu'on la confond avec l'étape suivante.

## 40.2 Apprécier les risques de sécurité (6.1.2)

Il faut définir une méthode, l'écrire, puis l'appliquer. La norme n'impose aucune méthode particulière. EBIOS RM, ISO 27005 ou une approche maison conviennent toutes (partie VI), à condition de contenir cinq éléments.

D'abord des **critères** : à partir de quel niveau accepte-t-on un risque, et quand faut-il refaire l'exercice ? Ensuite une **répétabilité** : deux personnes appliquant la méthode au même cas arrivent à des résultats comparables. Puis l'**identification** des risques pesant sur la confidentialité, l'intégrité et la disponibilité, avec un **propriétaire** pour chacun. Vient l'**analyse**, qui estime les conséquences et la vraisemblance. Enfin l'**évaluation**, qui compare aux critères et classe.

L'auditeur s'attarde sur la répétabilité. Il choisit un risque coté « faible » et demande pourquoi. La bonne réponse cite un fait : « Nous avons eu deux cas en cinq ans, sans conséquence, et la mesure X est en place depuis. » La mauvaise est : « C'est notre ressenti. »

Le propriétaire du risque est celui qui a le pouvoir de décider. Quand le registre de Néoforma désignait Marine pour les 42 lignes, il était faux. Le risque d'erreur dans les prescriptions appartient à la directrice des produits. Elle seule peut retarder une version.

## 40.3 Traiter les risques (6.1.3)

Pour chaque risque trop élevé, on choisit entre le réduire, l'éviter, le partager ou l'accepter. Quand on le réduit, on détermine les mesures nécessaires, **d'où qu'elles viennent**. L'annexe A n'est pas un menu obligatoire. On peut prendre une mesure dans un guide de l'ANSSI, dans un autre référentiel, ou l'inventer.

C'est après seulement que l'on ouvre l'annexe A, pour une vérification : avons-nous oublié quelque chose ? Cet ordre surprend. La plupart des entreprises partent des 93 mesures et fabriquent ensuite des risques pour les justifier. Un bon auditeur le voit tout de suite, parce que tous les risques ont la même forme et que rien n'est écarté.

Trois documents sortent de cette étape : la **déclaration d'applicabilité** (chapitre 43), le **plan de traitement** avec un responsable et une date par action, et l'**accord des propriétaires** sur ce plan et sur les risques qui restent. Cet accord doit être une trace. Un compte rendu de réunion suffit s'il cite les risques un par un.

## 40.4 Fixer des objectifs (6.2)

Un **objectif de sécurité** est mesurable si possible, suivi, communiqué. On doit savoir qui s'en charge, avec quels moyens, pour quand, et comment on jugera le résultat.

| Formulation faible | Formulation utile |
|---|---|
| Améliorer la sensibilisation | Passer de 4 % à 30 % de signalements aux simulations d'ici décembre |
| Renforcer les sauvegardes | Restaurer la plateforme complète en moins de 4 h, testé chaque semestre |
| Mieux gérer les fournisseurs | Avoir une évaluation de moins d'un an pour les 12 fournisseurs critiques |

Cinq objectifs bien suivis valent mieux que vingt. Et un objectif manqué n'est pas une non-conformité. Ce qui en serait une, c'est de ne pas l'avoir remarqué, ou de n'avoir rien décidé ensuite.

## 40.5 Planifier les changements (6.3)

Cette exigence est apparue en 2022. Quand le système de management doit changer, on le fait de façon organisée. Il ne s'agit pas des changements informatiques, couverts par la mesure A.8.32, mais de ceux du SMSI : un nouveau site, une réorganisation, un changement de certificateur.

Concrètement, on ajoute une ligne à l'ordre du jour du comité : « Qu'est-ce qui change dans les six mois et touche notre périmètre ? » Chez Néoforma, cette question a révélé un projet de déménagement du support que personne n'avait signalé.

## 40.6 Ce que l'on montre à l'auditeur

Quatre pièces suffisent : la méthode, le registre, le plan de traitement et la déclaration d'applicabilité. Le plus important est le fil entre elles. L'auditeur prend le risque n° 7, cherche la mesure qui lui répond, trouve l'action dans le plan, puis demande à voir la réalisation sur le terrain. S'il peut suivre ce fil sur trois exemples sans vous interroger, la clause 6 est gagnée.
