---
title: Chapitre 7 — Ce que fait un architecte, ce que fait un lecteur
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

## 7.1 Deux métiers, deux temporalités

L'**architecte** intervient *avant*, au moment de décider. Son objet n'existe pas encore. Il choisit sans tout savoir et livre une décision, avec ses justifications. Son erreur type est d'optimiser une contrainte au détriment des autres.

Le **lecteur** intervient *après*, sur ce qui existe. Il n'a pas conçu le système et doit le comprendre, souvent sans documentation fiable. Il livre une compréhension et des questions. Son erreur type est de juger sans connaître l'histoire.

Ce cours forme d'abord le second, puis le premier. L'ordre a son importance : on conçoit mal ce que l'on ne sait pas lire.

## 7.2 Ce qu'un lecteur peut décider

Contrairement à une idée répandue, lire une architecture permet de décider beaucoup de choses sans être architecte. Vous pouvez dire :

- où placer un dispositif de sécurité, en repérant les points de passage réels ;
- si une vulnérabilité vous concerne, en regardant l'exposition du composant touché ;
- ce que l'on peut isoler pendant un incident, en suivant les dépendances ;
- ce que l'on peut arrêter pour une maintenance, en sachant ce qui tombera avec ;
- ce qu'il faut inventorier en priorité, à partir des points de rupture ;
- si une demande d'ouverture de flux est légitime, en voyant ce qu'elle traverse ;
- ce qu'il faut journaliser, là encore à partir des points de passage.

Ces sept décisions sont la valeur pratique du cours pour la plupart de ses lecteurs.

## 7.3 Ce que ce cours ne rendra pas capable de faire

Autant le dire tout de suite, pour que la Partie IX soit lue avec les bonnes attentes. Vous ne saurez pas *dimensionner* une infrastructure : cela exige des mesures, des essais et une expérience des produits. Vous ne saurez pas *choisir entre deux produits*, car cela dépend du contexte, des contrats et des compétences disponibles. Vous ne saurez pas *concevoir un système à très forte contrainte*, temps réel ou très grande échelle. Et vous ne pourrez pas *garantir* qu'une architecture fonctionnera, puisque seul l'essai le démontre.

En revanche, vous saurez poser les bonnes questions, proposer une architecture justifiée pour un besoin courant, énoncer ses compromis et identifier ce qu'il reste à vérifier. Celui qui terminera en pensant « je sais concevoir une architecture » aura mal lu ce cours. Celui qui pensera « je sais quoi demander, quoi proposer et quoi vérifier » en aura tiré l'essentiel.

## 7.4 Comment progresser après ce cours

La lecture ne suffit pas, il faut pratiquer. Demandez les schémas de votre organisation et posez-leur les questions du [chapitre 36](../06-partie-vi-lire-une-architecture/01-chapitre-36-la-grille-de-lecture-en-sept-passes.md). Assistez à une revue d'architecture, en silence s'il le faut, pour écouter les arbitrages se faire. Demandez à une personne ancienne pourquoi tel composant est là : vous reconstituerez une histoire. Dessinez vous-même ; le [chapitre 50](../09-partie-ix-concevoir/05-chapitre-50-ce-qu-un-schema-ne-dira-jamais.md) en fait un exercice.

Surtout, suivez un flux de bout en bout, une fois, en vrai, avec l'exploitation. Observer une requête depuis la frappe au clavier jusqu'à l'écriture en base, étape par étape, apprend en une journée ce qu'aucun cours ne transmet.

## 7.5 🔴 FIL ROUGE — décembre 2025 : la question d'Amélie

Le 19 décembre, Amélie rend compte à Claire Nadeau de sa première semaine. Elle n'a rien inventorié. Elle apporte une liste de vingt-trois questions et une observation :

> « Le schéma qu'on m'a donné date de mars 2023. Il ne mentionne pas le site de Nantes, il ne montre ni les postes, ni la zone d'administration, ni les services en ligne, ni les prestataires. Il n'est pas faux. Il a été fait pour montrer à un client que nous avons une zone démilitarisée. »

Puis elle demande : « Est-ce que tu veux que je compte ce qui est sur le schéma, ou que je découvre ce qui existe ? »

Claire répond : « Les deux, mais dans cet ordre-là : d'abord comprendre, ensuite compter. Sinon, tu vas compter des choses dont tu ne sauras pas si elles comptent. »

Quelques jours plus tôt, le 11 décembre, Sonia Weber avait demandé : « Bon. Combien on en a, alors ? » Claire avait reconnu qu'elle ne pouvait pas encore le dire. Le 19, la raison devient claire. Ce n'est pas un problème de comptage, c'est un problème de compréhension, puis de définition. L'inventaire démarrera officiellement le 5 janvier 2026, et Amélie consacrera ses premières semaines à comprendre.

## Ce que vous savez à la fin de la Partie I

Vous savez que toute architecture est un compromis entre six contraintes, et que l'histoire est souvent la plus puissante. Vous distinguez trois familles de flux. Vous pouvez poser quatre questions devant n'importe quel schéma. Vous savez que « serveur », « application » et « service » désignent chacun plusieurs choses, qu'une boîte et un trait sont ambigus, et qu'il faut plusieurs vues pour représenter un système.

Vous avez en tête onze éléments rarement dessinés, dont le poste utilisateur est l'un des plus importants. Vous savez qu'une anomalie a une histoire qu'il faut demander avant de critiquer, qu'une zone se définit par ce qu'il faut traverser, et qu'un schéma est toujours fait pour quelqu'un.

Vous ne savez pas encore à quoi servent les composants que vous avez appris à repérer, ce qui se passe quand ils disparaissent, ni à partir de quelle contrainte ils deviennent nécessaires. C'est l'objet de la Partie II.

---
