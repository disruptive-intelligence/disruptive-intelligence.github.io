---
title: Chapitre 28 — Construire un programme de red teaming analytique en entreprise
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VI — Programme, anti-patterns et culture (ch.28-31)
  - index.md
---

## Synopsis

Le passage de l'exercice ponctuel au programme structuré.

**Les composantes :** cadence d'exercices (cycle annuel type : 1 wargame stratégique, 2 tabletop hybrides, 4 tabletop techniques, sessions de Devil's Advocacy intégrées aux revues trimestrielles, stress-tests ponctuels sur les plans révisés), progression des scénarios (pas les mêmes chaque année), suivi des recommandations (chaque exercice en produit — un programme mature les implémente et vérifie), gouvernance (qui mandate, qui valide les scénarios, qui reçoit les résultats, à quel niveau).

**L'ancrage organisationnel :** connexions SOC, CTI, RSSI, COMEX, juridique, communication.

**Le budget et les ressources :** estimation réaliste (personnel interne, consultants externes, temps des participants, logistique). Argumentation du ROI.

**Commencer petit :** première année = 1 wargame ciblé + 2 tabletop + Devil's Advocacy sur une décision majeure. Ne pas essayer de tout faire d'emblée.

## Les cent premiers jours

**Pendant le premier mois,** n'organisez aucun exercice. Écoutez. Rencontrez ceux qui ont vécu le dernier incident, lisez les anciens rapports et vérifiez où en sont les recommandations. Vous obtiendrez ainsi une première liste d'hypothèses et vous comprendrez les susceptibilités.

**Pendant le deuxième mois,** réalisez un stress-test court sur un document modeste, avec un responsable volontaire. L'objectif est une amélioration visible en quinze jours. Cette petite réussite convaincra davantage qu'une présentation de la méthode.

**Pendant le troisième mois,** conduisez un tabletop de deux heures et présentez à la direction trois constats, avec trois demandes. Une demande concrète et peu coûteuse, comme une délégation écrite pour isoler un serveur, permet de vérifier si le mandat est réel.

## Une année équilibrée

| Trimestre | Exercice | Travail d'analyse | Vérification |
|---|---|---|---|
| T1 | Tabletop technique | Stress-test du plan d'incident | Appel de tous les contacts |
| T2 | Tabletop stratégique | Pre-mortem du plus grand projet | Restauration d'un service |
| T3 | — | Révision des profils et scénarios | Contrôle des accès des prestataires |
| T4 | Wargame ou exercice hybride | Bilan, choix de l'année suivante | Réessai des échecs du T1 |

La dernière case est essentielle. Rejouer ce qui a échoué constitue le seul moyen honnête de savoir si l'on a progressé.

## Et pour une petite organisation ?

Une structure de trente personnes n'a besoin ni d'un service dédié ni d'un budget important. Une réunion de quatre-vingt-dix minutes par trimestre suffit : un pre-mortem en hiver, un tabletop au printemps, l'essai d'une sauvegarde en été et la relecture des actions en automne. Demandez à une entreprise voisine d'animer votre séance, et rendez-lui le même service. Le regard extérieur est alors gratuit, et chacun découvre en prime les solutions de l'autre.

> **🪞 MIRRORGATE — Épisode 28 :** Diane présente MIRRORGATE au COMEX. Cycle annuel défini. Budget : 280K€/an (dont 180K€ de temps interne). Le DAF : « Comment mesure-t-on le retour ? » Diane : « Le dernier incident a coûté 12M€. Toutes les défaillances révélées par le wargame étaient déjà présentes lors de l'incident. »

---
