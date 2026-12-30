---
title: Chapitre 21 — Le serveur de fichiers
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 21.1 À quoi ça sert

Le serveur de fichiers stocke des documents accessibles depuis les postes, avec des droits par dossier. Malgré la progression des outils collaboratifs en ligne, le partage de fichiers reste le socle documentaire de nombreuses organisations. Il est simple, universel, et ne demande aucun apprentissage.

## 21.2 Ce qu'il fait à la donnée

Il la conserve sans la structurer. C'est ce qui le rend à la fois indispensable et difficile à maîtriser : personne ne sait exactement ce qu'il contient. On y trouve des contrats, des exports de bases, des fichiers de mots de passe et des documents que plus personne n'ouvre.

## 21.3 Le problème des droits

L'histoire est presque toujours la même. La première année, l'arborescence est propre et les droits sont accordés par service. La deuxième, Marie a besoin d'un dossier particulier, et on lui donne un droit individuel. La troisième, un projet transverse crée son propre groupe. La quatrième, le projet est fini, mais le groupe existe toujours. La cinquième, Marie change de service et garde son droit. La huitième, plus personne ne sait qui a accès à quoi.

Les droits sur un partage se réduisent rarement d'eux-mêmes. Chaque exception ajoutée y reste, et l'arborescence devient impossible à auditer en quelques années. C'est le même mécanisme que pour les règles de pare-feu, avec la même conclusion : ce qui s'accumule sans processus de retrait devient ingérable.

## 21.4 S'il disparaît

Les utilisateurs perdent leurs documents partagés. Une distinction s'impose ici : le service métier ne s'arrête pas toujours, mais le travail, si. Un site de commande en ligne continue de tourner sans le partage de fichiers ; l'équipe qui le pilote ne peut plus travailler. Le [§35.4](../05-partie-v-les-flux/07-chapitre-35-du-serveur-au-service.md#354-la-methode-en-cinq-etapes) distinguera l'arrêt et la dégradation.

### Scénario — le partage est chiffré par un rançongiciel

Les fichiers sont illisibles, mais le serveur fonctionne. On croit que le serveur a été compromis. Bien souvent, l'attaque vient d'un poste, avec les droits de son utilisateur, ou d'un compte d'administration dérobé. Le schéma aurait dû montrer les postes.

Ce qui décide de la suite est une autre question : *la sauvegarde est-elle atteignable depuis le compte compromis ?* Si oui, elle sera probablement chiffrée ou effacée aussi, et l'incident deviendra une catastrophe. La question de conception à poser est donc : la sauvegarde est-elle accessible depuis le réseau bureautique, et avec quel compte ?

## 21.5 Sur un schéma

C'est une boîte isolée en zone interne, souvent sans trait, comme l'annuaire. Tous les postes s'y connectent, et personne ne le dessine.

### Contrainte et coût

Le serveur de fichiers partage des documents avec des droits, les centralise pour la sauvegarde et offre un accès simple. En échange, l'arborescence des droits devient vite impossible à auditer, le volume croît sans limite naturelle, et l'ensemble forme une cible de choix pour un rançongiciel ou un vol de données.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est sur le P: » | Un lecteur réseau est monté | Vers quel serveur ? Avec quels droits ? |
| « Tout le monde y a accès » | Les droits sont larges | « Tout le monde » inclut-il les comptes de service et les prestataires ? |
| « On a des snapshots » | Des états antérieurs existent | Un compte compromis peut-il les supprimer ? |
