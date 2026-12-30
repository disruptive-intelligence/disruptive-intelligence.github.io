---
title: Chapitre 14 — Les bases de données
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 14.1 Géré ne veut pas dire sans travail

Avec une base **gérée**, le fournisseur installe, corrige, sauvegarde et bascule en cas de panne. Il reste au client le modèle de données, les droits, les requêtes, le dimensionnement et la vérification des restaurations.

On accepte en échange des contraintes : pas d'accès au système, une liste limitée d'extensions, des fenêtres de maintenance, et des versions qui finissent par ne plus être prises en charge. Ce dernier point provoque des surprises de calendrier, et parfois une facture de support prolongé.

## 14.2 Les grandes familles

Une base **relationnelle** range les données en tables liées et garantit la cohérence. C'est le bon choix par défaut. *RDS*, *Azure SQL* et *Cloud SQL* proposent les moteurs habituels.

Une base **clé-valeur** ou **documentaire**, comme *DynamoDB*, *Cosmos DB* ou *Firestore*, répond en quelques millisecondes à une échelle immense, à condition d'avoir prévu les questions qu'on lui posera. Elle s'adapte mal aux analyses improvisées.

Un **cache**, comme Redis ou Valkey, garde en mémoire les réponses fréquentes. Il accélère tout et ajoute un problème : la réponse gardée n'est plus toujours juste.

Un **entrepôt de données**, comme *Redshift*, *Synapse*, *BigQuery* ou Snowflake, sert à interroger des milliards de lignes pour des analyses. On ne fait pas fonctionner une boutique avec lui.

Une base **vectorielle** retrouve des textes ou des images proches par le sens. Elle accompagne les assistants fondés sur l'intelligence artificielle, et existe souvent comme simple extension d'une base relationnelle.

## 14.3 Haute disponibilité et lecture

Deux mécanismes sont souvent confondus. Une copie **de secours** dans une autre zone reçoit chaque écriture en même temps ; elle prend le relais en une ou deux minutes, mais ne sert à rien d'autre. Une copie **de lecture** reçoit les données avec un léger retard et décharge la base principale ; elle n'est pas forcément prête à la remplacer.

Demander « la base est-elle redondée ? » ne suffit donc pas. On demande *vers où, avec quel retard, et combien de temps dure la bascule*.

## 14.4 Choisir sans se tromper de bataille

On discute longtemps du moteur, et trop peu des questions qui décident vraiment. Voici celles que l'on pose au début.

Les données ont-elles des liens forts entre elles, comme des commandes, des clients et des factures ? Une base relationnelle convient. Faut-il répondre à une seule question très simple, des millions de fois par minute ? Une base clé-valeur excelle. Veut-on explorer librement des années d'historique ? Il faut un entrepôt, à côté de la base de production. Les données tiennent-elles sur un ordinateur portable ? Alors presque tout conviendra, et l'on choisit ce que l'équipe connaît.

Ce dernier cas est de loin le plus fréquent. Beaucoup d'architectures impressionnantes protègent trois gigaoctets.

## 14.5 Les connexions, une limite inattendue

Une base relationnelle accepte un nombre limité de connexions simultanées, quelques centaines ou milliers. Des fonctions à la demande peuvent se multiplier par milliers en quelques secondes et ouvrir chacune la leur. La base refuse alors tout le monde, y compris l'application principale.

On place entre les deux un **répartiteur de connexions**, qui en partage un petit nombre entre tous. C'est l'exemple parfait d'une difficulté née de l'assemblage : chaque brique fonctionne parfaitement, et l'ensemble tombe.

## 14.6 Restaurer une base

Les bases gérées permettent souvent de revenir à un instant précis, à la seconde près, dans une fenêtre de quelques jours. Trois détails se découvrent mieux avant le jour de l'accident.

La restauration crée une *nouvelle* base, avec une nouvelle adresse. Il faut donc reconnecter l'application. Les réglages, les droits et les tâches planifiées ne reviennent pas toujours. Et la durée dépend du volume : pour plusieurs téraoctets, elle se compte en heures. On chronomètre une fois, et l'on inscrit le résultat dans la procédure.

## 14.7 Protéger l'accès

Une base ne reçoit jamais d'adresse publique. L'application s'y connecte avec un compte limité à ses tables. Les humains y accèdent par un outil qui enregistre leurs requêtes, avec un droit temporaire. Le compte d'administration créé à l'installation est rangé, et non partagé dans un canal de discussion.

On active aussi le journal des requêtes sensibles, quand le moteur le permet. Après une fuite, savoir *quelles lignes* ont été lues change tout : on prévient deux cents personnes au lieu de deux millions.
