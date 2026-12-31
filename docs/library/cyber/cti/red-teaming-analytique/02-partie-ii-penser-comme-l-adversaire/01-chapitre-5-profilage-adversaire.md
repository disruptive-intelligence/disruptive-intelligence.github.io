---
title: Chapitre 5 — Profilage adversaire
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie II — Penser comme l'adversaire
  - index.md
---

## Synopsis

Modèle en 6 dimensions : identité/attribution, motivation, capacités, contraintes, historique, adaptabilité.

Sources : CTI (cours CTI Ch.3, Ch.13-19), RETEX des incidents passés, OSINT sur les acteurs, renseignement dark web, rapports sectoriels.

**Le piège de l'adversaire omniscient** : l'erreur la plus fréquente est de modéliser un attaquant sans contraintes. L'adversaire réel fait des erreurs, a des ressources limitées, fait des arbitrages. Le red teaming crédible modélise **les contraintes autant que les capacités**.

## Les six dimensions appliquées à un cas

Un profil utile ne commence pas par un nom. Il commence par une question : que devons-nous décider ? Supposons que l'entreprise veuille savoir si un groupe d'espionnage qui l'a déjà visée peut revenir. On remplit alors les six dimensions avec ce que l'on sait, et surtout avec ce que l'on ignore.

| Dimension | Ce que l'on écrit | Ce que l'on en déduit |
|---|---|---|
| Identité | Groupe lié à un État, confiance modérée | Les conclusions ne doivent pas dépendre du pays exact |
| Motivation | Obtenir des plans techniques | Il reviendra tant que ces plans évolueront |
| Capacités | Outils propres, bonne connaissance d'Active Directory | Nos contrôles habituels ne suffiront pas |
| Contraintes | Doit rester discret ; horaires de bureau visibles | Le bruit et la surveillance le gênent réellement |
| Historique | Est passé par un sous-traitant | Cette voie doit être examinée en premier |
| Adaptabilité | A changé d'infrastructure en deux semaines | Bloquer ses adresses n'achète que peu de temps |

La troisième colonne justifie toutes les autres. Un profil dont on ne tire aucune conséquence reste une fiche de lecture.

## Les contraintes, partie la plus rentable

Un attaquant possède un budget, des chefs, des congés et des collègues maladroits. Les conversations internes du groupe Conti, publiées en 2022, montraient des salariés qui se plaignaient de leur paie et demandaient de l'aide pour des tâches simples. Les groupes étatiques ont d'autres limites : une faille rare ne s'utilise pas contre n'importe qui, car elle se perd une fois découverte, et une opération trop visible peut embarrasser un gouvernement.

Chaque contrainte suggère une défense. S'il doit rester discret, augmentez le risque d'être vu. S'il doit aller vite, ralentissez-le. S'il dépend d'un intermédiaire pour l'accès, cherchez l'intermédiaire. Un modèle fait uniquement de capacités ne suggère rien d'autre que la peur.

## Dater et borner le profil

Le profil vieillit. Indiquez la date de chaque information et la confiance que vous lui accordez, avec les mots utilisés dans le cours CTI. Séparez l'observation (« connexions entre 8 h et 17 h, heure de Moscou ») de l'interprétation (« ils travaillent probablement depuis cette région »). Un fuseau horaire se falsifie. Et prévoyez une ligne que l'on oublie presque toujours : « Qu'est-ce qui nous ferait changer d'avis ? » Un profil que rien ne peut contredire n'est plus un outil d'analyse.

> **🪞 MIRRORGATE — Épisode 5 :** Premier profilage. Cluster attribué avec confiance modérée à un acteur étatique. Motivations (espionnage industriel), capacités (TTP sophistiquées, pas de zero-day observé), contraintes (OPSEC stricte, objectif de discrétion = acteur patient).

---
