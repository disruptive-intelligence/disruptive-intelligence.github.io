---
title: Chapitre 16 — Panorama des formats d'exercice adversarial
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

## Synopsis

**La promesse de ce chapitre** : donner au lecteur une carte claire des formats d'exercice adversarial et des critères pour choisir entre eux.

Les trois familles : wargame, tabletop, hybride. Pour chaque famille : ce qu'elle permet d'observer, ce qu'elle ne permet pas, durée typique, public, coûts de préparation, logistique.

**Tableau de choix — quel format pour quel objectif ?**

| Objectif | Format recommandé | Pourquoi |
|----------|-------------------|----------|
| Tester la prise de décision sous pression évolutive | Wargame | Dynamique compétitive, adaptation Red/Blue, tours successifs |
| Tester la connaissance et l'application des playbooks | Tabletop technique | Discussion structurée, vérification des procédures |
| Tester la gouvernance de crise et les décisions exécutives | Tabletop stratégique | Focus sur les décisions non techniques, accessible au COMEX |
| Tester la coordination technique/stratégique | Exercice hybride | Deux salles, canal contrôlé, révèle les frictions |
| Anticiper une campagne longue durée | Wargame géopolitique | Horizon 6-18 mois simulés, multi-couches |
| Tester la résilience supply chain | Wargame supply chain | Modélise l'opacité des tiers |
| Évaluer rapidement une hypothèse défensive | Devil's Advocacy / pre-mortem | TAS légère, 1-3h, pas d'infrastructure |

Les trois rôles fondamentaux communs à tous les formats : Blue, Red, White/Control.

**Relation avec les autres formats d'exercices** (compliance NIS 2, TLPT DORA, exercices sectoriels) : un exercice adversarial de qualité peut satisfaire la compliance — mais la compliance seule ne produit pas un exercice adversarial de qualité. Cette distinction est fondamentale.

## Commencer par la question, terminer par le format

L'erreur la plus fréquente consiste à choisir d'abord un format, parce qu'on l'a vu ailleurs, puis à lui chercher un objectif. Essayez l'ordre inverse, avec une phrase à compléter : « À la fin, nous voulons savoir si… » Si la suite est « si l'astreinte connaît la procédure », une discussion de deux heures suffit. Si elle devient « si la direction sait choisir entre la livraison et la sécurité quand la situation se dégrade », il faut de la pression, du temps et un adversaire.

Un exercice ne peut pas tout tester. Écrivez également ce que l'on *n'apprendra pas*. Cette phrase évite que le rapport soit utilisé plus tard comme une preuve de préparation générale.

## Le coût caché

La journée elle-même représente la petite partie du travail. Un tabletop simple demande souvent trois à cinq jours de préparation et deux jours d'analyse. Un wargame ambitieux peut occuper une petite équipe pendant plusieurs semaines. Le temps des participants est le poste le plus lourd, ce qui explique les réticences. Répondez-y honnêtement : mieux vaut deux heures très bien préparées avec les huit bonnes personnes qu'une journée entière avec quarante spectateurs.

## S'appuyer sur ce qui existe

Rien n'oblige à partir d'une page blanche. L'ANSSI publie un guide pour organiser un exercice de crise.[^anssiex] Elle a aussi rendu disponible le matériel de REMPAR25, un exercice national organisé le 18 septembre 2025, auquel ont participé environ 5 680 personnes de 1 263 structures.[^rempar] Le National Cyber Security Centre britannique propose, de son côté, des scénarios courts dans *Exercise in a Box*.[^exbox] Ces supports conviennent parfaitement à une première expérience. Remplacez les noms, retirez ce qui ne vous concerne pas et ajoutez une difficulté propre à votre organisation. Un kit utilisé sans adaptation teste surtout l'entreprise imaginaire de son auteur.

Le bilan de REMPAR25 contient d'ailleurs un enseignement précieux. Environ la moitié des participants venait de métiers extérieurs au numérique, et les points les plus faiblement traités concernaient l'anticipation, la continuité et la sortie de crise. Autrement dit, on s'entraîne volontiers à réagir, et beaucoup moins à durer.

![Cinq personnes réunies autour d'un ordinateur portable pendant un exercice de cyberdéfense](../../../../assets/red-teaming-analytique-exercice-cyber.webp)

*Exercice de cyberdéfense de la Garde nationale de Géorgie, aux États-Unis. On apprend surtout à se répartir les rôles. Photo : [Georgia National Guard](https://www.flickr.com/photos/40994485@N04/14420620353), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

> **🪞 MIRRORGATE — Épisode 16 :** Diane présente au COMEX. Le DG : « Ce n'est pas un war game style jeu vidéo ? » Diane : « Non. Les armées font ça depuis deux cents ans. Vos concurrents commencent à le faire. Vous n'avez jamais testé vos décisions autrement que dans une diapo PowerPoint. »

[^anssiex]: ANSSI, [Organiser un exercice de gestion de crise cyber](https://messervices.cyber.gouv.fr/guides/organiser-un-exercice-de-gestion-de-crise-cyber).
[^rempar]: Banque des Territoires, [bilan de REMPAR25 et kit de l'ANSSI](https://www.banquedesterritoires.fr/lanssi-publie-un-bilan-de-son-exercice-rempar25-et-met-disposition-un-kit-pour-le-dupliquer), d'après l'ANSSI ; Le Monde Informatique, [enseignements de l'exercice](https://www.lemondeinformatique.fr/actualites/lire-l-anssi-livre-les-enseignements-de-l-exercice-de-crise-rempar25-98825.html), décembre 2025.
[^exbox]: NCSC (Royaume-Uni), [Exercise in a Box](https://www.ncsc.gov.uk/section/exercise-in-a-box/overview).

---
