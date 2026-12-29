---
title: 'Chapitre 36 — Le SOC en 2026 : tendances et évolutions'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VII — SOC avancé et maturité
  - index.md
---

Derrière les annonces commerciales, quelques évolutions réelles changent le travail quotidien.

La première est l'arrivée de **l'IA comme assistant**. Selon SANS, 79 % des SOC utilisent l'IA ou l'apprentissage automatique, mais 36 % seulement l'ont intégrée à une façon de travailler définie[^s36-sans]. Autrement dit, beaucoup s'en servent, et peu ont décidé comment. L'usage est mûr pour attribuer un score et prioriser, comme le font l'alerte par le risque de Splunk ou les règles de fusion de Sentinel. Il est utile pour résumer une alerte, suggérer une requête ou préparer un ticket. Il devient risqué quand on confie le verdict à un modèle de langage, qui peut se tromper avec beaucoup d'assurance.

| Usage | Avis |
|---|---|
| Expliquer une commande, résumer un cas, proposer une requête | Utile, **à vérifier** |
| Rédiger un ticket ou un compte rendu | Utile, à relire |
| Regrouper et enrichir les alertes | Utile |
| Clore seul une alerte | Risqué sans contrôle ni échantillon relu |

Trois demandes rendent de bons services au SOC, chacune avec son contrôle :

| Demande | Contrôle indispensable |
|---|---|
| « Explique cette ligne de commande, morceau par morceau » | Vérifier chaque option dans la documentation |
| « Traduis cette requête SPL en KQL » | Comparer les résultats sur une période connue |
| « Quelles hypothèses ai-je oubliées ? » | Garder celles que les données peuvent tester |

Deux précautions s'imposent. On ne **colle jamais** de données internes dans un service non autorisé : on remplace d'abord les noms, adresses, domaines et identifiants par des valeurs neutres, ou l'on utilise un outil approuvé par l'organisation. Et l'on se souvient que **l'injection d'instructions** est un vrai risque : un attaquant peut écrire, dans un e-mail ou un nom de fichier, un texte destiné à l'assistant qui le lira. Voir [IA et sécurité](../../../ia/ia-et-securite/index.md).

La deuxième évolution est le **déplacement du terrain**. Les journaux, le SIEM et la gestion des postes sont passés en grande partie dans le cloud. L'**identité** devient le premier sujet : sessions volées, applications autorisées, faux appels au support informatique. Les **équipements de bordure**, VPN et pare-feu, sont exposés à Internet et ne portent pas d'EDR, ce qui en fait des cibles de choix. Les **systèmes industriels** entrent dans le périmètre, avec une contrainte forte : surveiller sans perturber, parce qu'un automate arrêté par un scan arrête une usine.

La troisième concerne les **méthodes**. Le coût des données oblige à trier entre les journaux chers, que l'on interroge vite, et les archives bon marché, que l'on garde longtemps. La **détection se gère comme du code** : les règles sont versionnées, relues et testées automatiquement. Enfin, le renseignement sur la menace entre dans le quotidien de l'analyste, avec les profils d'attaquants et les analyses d'écart, au lieu de rester dans des rapports que personne n'ouvre.

[^s36-sans]: SANS, [2026 SOC Survey Insights](https://www.sans.org/white-papers/2026-sans-soc-survey-insights-decade-evolution-cyber-defense). Chiffres repris de la présentation publique de l'enquête.

---
