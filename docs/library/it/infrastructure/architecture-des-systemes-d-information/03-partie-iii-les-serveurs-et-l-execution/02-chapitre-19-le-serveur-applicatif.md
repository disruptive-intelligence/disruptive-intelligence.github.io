---
title: Chapitre 19 — Le serveur applicatif
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 19.1 À quoi ça sert

Le serveur applicatif exécute la logique métier : il calcule, décide, enchaîne des opérations et appelle la base.

En sécurité, c'est l'un des composants les plus intéressants du chemin, parce qu'il connaît en même temps l'*utilisateur réel* et l'*action métier*. Un journal de pare-feu dit : « une adresse a ouvert une connexion ». Un journal applicatif peut dire : « Marie a exporté quatre mille lignes ». À condition, bien sûr, que quelqu'un ait demandé qu'il l'écrive.

## 19.2 Ce qu'il fait à la donnée

Il la traite, la transforme et décide qui a le droit de la voir. C'est là que réside, le plus souvent, la logique d'autorisation. Le compromettre permet donc de contourner les règles métier.

Une conséquence est mal connue. L'applicatif interroge très souvent la base avec un *compte de service unique*, et non avec l'identité de l'utilisateur. Le journal de la base ne voit donc pas la personne réelle. Pour relier une requête à quelqu'un, il faut rapprocher deux journaux, ce qui suppose des horloges synchronisées. Le [§34.1](../05-partie-v-les-flux/06-chapitre-34-suivre-un-journal.md#341-dou-nait-un-journal-et-ce-que-chacun-voit) y reviendra.

## 19.3 Pourquoi il est souvent le point de rupture

D'abord, il porte souvent de l'état : sessions, files de traitement, caches. Il est donc difficile à redonder, puisque deux exemplaires supposent que cet état soit partagé ou placé ailleurs. Ensuite, les licences le limitent : un second exemplaire est parfois facturé au prix du premier. Enfin, certains traitements planifiés ne doivent s'exécuter qu'une seule fois.

Ce dernier point est un piège classique. Une application qui lance un traitement chaque nuit, doublée sans précaution, le lance deux fois. Des factures partent en double, des commandes aussi. La redondance applicative est plus difficile qu'elle n'en a l'air.

### Exemple — ce que cache le bouton « Valider »

Un client valide une commande. L'applicatif vérifie sa session, relit le panier, contrôle le stock dans la base, calcule le prix avec les remises, appelle le prestataire de paiement, enregistre la commande, prévient l'entrepôt et envoie un courriel. Sur le schéma, c'est une boîte et deux traits.

Demandez ce qui se passe si l'appel numéro six échoue. Le client a payé, et la commande n'existe pas. Une bonne application le prévoit : elle note son intention avant de payer, puis rapproche. Une architecture bien dessinée ne le garantit pas, mais le schéma devrait au moins montrer que ce chemin dépend d'un tiers, le paiement, dont la lenteur bloquera tout le reste.

## 19.4 S'il disparaît

Le site s'affiche, et plus rien ne fonctionne. La page se charge, les boutons ne répondent plus, des erreurs apparaissent.

### Scénario — le site s'affiche, rien ne marche

On annonce que « le site est tombé ». En réalité, le serveur web va bien : c'est ce qui est derrière qui ne répond plus. Le schéma aurait dû montrer la séparation entre le web et l'applicatif, ainsi que le contrôle de santé entre les deux.

Le diagnostic prend trente secondes et ne demande aucun accès technique. Si la page statique s'affiche, le serveur web répond. Si une action échoue, il faut chercher du côté de l'applicatif ou de la base. Peu de gestes sont aussi rentables.

## 19.5 Sur un schéma

Il se trouve entre le web et la base, souvent en un seul exemplaire là où le web en compte trois.

Cette rupture de symétrie est une information, pas une erreur. Trois web et un applicatif signalent un arbitrage ; chez HELIOMED, c'était le coût de licence de 2021. Un lecteur exercé voit la rupture et demande son histoire. Un débutant conclut à une incohérence.

### Contrainte et coût

Le serveur applicatif sépare la logique de la présentation, la partage entre plusieurs frontaux et concentre les règles d'autorisation. Il ajoute une couche et un délai. Difficile à redonder, il devient souvent un point de rupture, et sa compromission donne accès aux données métier.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le backend » | L'applicatif, la base, ou les deux | Lequel exactement ? |
| « L'appli est down » | Le service ne remplit plus son objet | Le web répond-il encore ? Cela oriente le diagnostic |
| « On ne peut pas le doubler » | Un second exemplaire est impossible | Pour quelle raison : licence, état local ou traitement planifié ? |
