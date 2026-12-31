---
title: Chapitre 7 — Cartographie de la surface d'attaque du point de vue adversaire
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie II — Penser comme l'adversaire
  - index.md
---

## Synopsis

Regarder sa propre organisation avec les yeux de l'adversaire — pas la surface d'attaque technique (pentest), mais la **surface d'attaque stratégique**.

La matrice exposition × valeur × accessibilité. Les vecteurs non techniques : surface humaine (lien cours HUMINT & SE), surface informationnelle (lien cours OSINT), surface juridique/réglementaire (forcer une divulgation publique via RGPD, par exemple).

L'exercice **Crown Jewels Analysis** : identifier les 5-10 actifs que l'adversaire ciblerait en priorité, les chemins d'accès, les défenses à chaque étape.

## Conduire un atelier Crown Jewels sans perdre une demi-journée

L'atelier échoue lorsqu'on demande aux participants : « Quels sont vos actifs critiques ? » Chacun cite les siens, et la liste atteint quatre-vingts lignes. Commencez plutôt par une mise en scène. « Vous êtes payé par un concurrent. Vous pouvez emporter un seul dossier. Lequel ? » Puis : « Vous voulez nous arrêter pendant dix jours. Que cassez-vous ? » Et enfin : « Vous voulez nous faire honte. Que publiez-vous ? » Ces trois questions correspondent au vol, à la perturbation et à la réputation. Elles produisent rarement plus de dix réponses.

Notez ensuite, pour chaque réponse, le chemin le plus court. Il est inutile de décrire toutes les possibilités. Qui possède légitimement un accès ? À travers quel système ? Une personne extérieure en possède-t-elle un ? Terminez par la défense rencontrée à chaque étape et par la trace qu'elle laisserait. Une étape sans défense ni trace mérite d'être entourée.

## La valeur change selon celui qui regarde

La comptabilité considère le fichier des salaires comme très sensible. Un service de renseignement étranger s'y intéresse peu ; il préférera la liste des ingénieurs, avec leur spécialité et leurs voyages. Le procédé de fabrication paraît secret, tandis que le nom du fournisseur unique d'un composant se trouve dans un appel d'offres public. C'est pourtant ce nom qui permet d'arrêter l'usine.

Faites l'exercice à partir de l'extérieur. Consacrez une heure à chercher, dans des sources ouvertes, ce que l'on peut apprendre sur votre organisation : offres d'emploi, marchés publics, présentations, comptes professionnels. Les méthodes du cours OSINT suffisent. Ne cherchez que des informations utiles à la question, et ne constituez pas de fiches sur vos collègues.

## La loi comme surface

Certains rançonneurs menacent de prévenir l'autorité à la place de la victime. En novembre 2023, le groupe ALPHV a annoncé avoir signalé l'une de ses victimes au régulateur boursier américain. L'obligation légale devient alors un levier. Cela n'invite évidemment pas à cacher un incident. La meilleure réponse consiste au contraire à supprimer le levier, en étant prêt à notifier soi-même, vite et correctement. L'adversaire ne peut pas menacer de révéler ce que l'on a déjà déclaré.

> **🪞 MIRRORGATE — Épisode 7 :** Exercice Crown Jewels. Les actifs protégés par l'IT (AD, messagerie) ne correspondent pas aux actifs ciblés par l'adversaire (plans de propulsion, données de simulation, poste OT). « L'IT protège ce qui fait tourner l'IT. L'adversaire cible ce qui a de la valeur pour son commanditaire. »

---
