---
title: Chapitre 13 — Le load balancer (répartiteur de charge)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 13.1 À quoi ça sert

Le load balancer, ou *répartiteur de charge*, distribue les demandes entre plusieurs exemplaires d'un même rôle et retire automatiquement ceux qui ne répondent plus.

Dès que l'on veut que la panne d'un serveur passe inaperçue, il faut quelqu'un qui sache que ce serveur ne répond plus et qui envoie les demandes ailleurs. C'est le rôle du *contrôle de santé*, et c'est la vraie fonction du load balancer, davantage que la répartition elle-même.

## 13.2 Le contrôle de santé : ce qui décide de tout

À intervalles réguliers, le load balancer interroge chaque membre. Il peut le faire à trois niveaux de profondeur.

Le **test de connexion** vérifie que le port répond. Il détecte une machine éteinte, mais pas une application bloquée. Le **test applicatif** demande une page de contrôle et vérifie qu'elle est correcte. Il détecte une application en erreur, mais pas forcément une base inaccessible derrière elle. Le **test de bout en bout** envoie une requête qui traverse toute la chaîne. Il détecte presque tout, coûte plus cher, et cache un piège.

![Un load balancer répartit les clients entre trois serveurs web et n'envoie plus rien au troisième, qui ne répond pas à la sonde](../../../../assets/architecture-des-systemes-d-information-ch13-load-balancer.svg){ width="638" }

*Web 3 ne répond plus à la sonde : il est sorti de la répartition.*

Le réglage se chiffre. Supposons une sonde toutes les cinq secondes et un retrait après trois échecs. Un serveur mort reste donc en service une quinzaine de secondes, et pendant ce temps une demande sur trois échoue. Avec 90 demandes par seconde, cela fait environ 450 erreurs. Sonder plus vite réduit ce nombre, mais un serveur simplement lent risque d'être exclu à tort ; ses demandes retombent alors sur les deux autres, qui ralentissent à leur tour. Le retour en service mérite le même soin : on attend plusieurs réponses correctes avant de lui renvoyer du trafic.

Imaginez que la base de données tombe. Le test de bout en bout échoue sur tous les serveurs à la fois. Le load balancer les retire tous, et le service ne répond plus du tout, alors qu'il aurait pu afficher une page d'attente ou continuer à servir ce qui ne dépend pas de la base. Un contrôle de santé trop profond transforme une dégradation en arrêt.

## 13.3 Le paradoxe du composant de disponibilité

> **Il crée un point de rupture en résolvant un point de rupture.**

C'est pourquoi on le trouve presque toujours en double, et cette redondance pose les mêmes questions que celle du pare-feu au [§10.5](04-chapitre-10-le-pare-feu.md#105-paire-redondee-ce-que-cela-signifie-reellement) : configuration commune, version commune, alimentation commune.

## 13.4 La session, et pourquoi elle limite tout

Répartir des demandes indépendantes est simple. Répartir des demandes qui appartiennent à une même session l'est moins.

Si l'application ne garde aucun état, n'importe quel membre convient. Si la session est conservée dans un espace partagé, c'est également le cas. Mais si chaque serveur garde ses sessions dans sa propre mémoire, le load balancer doit renvoyer chaque utilisateur toujours sur le même membre. On parle de *persistance de session*.

Ce dernier cas est très répandu, et il annule une partie du bénéfice. Quand un serveur tombe, ses utilisateurs sont déconnectés et perdent leur travail en cours. La redondance protège les nouveaux venus, pas ceux qui étaient déjà là. Le [§31.2](../05-partie-v-les-flux/03-chapitre-31-suivre-une-session.md#312-les-trois-emplacements-possibles) y reviendra.

## 13.5 Trois architectures de répartition

La première est la **répartition par la résolution de noms** : le nom renvoie plusieurs adresses, et le client en choisit une. Elle ne demande aucun équipement. Mais dans sa forme la plus simple, elle ne vérifie rien, si bien qu'un serveur mort continue de recevoir des demandes, et les caches retardent tout changement. Certains services de noms y ajoutent un contrôle de santé, sans supprimer le problème des caches.

La deuxième est le **load balancer dédié**, matériel ou logiciel, placé devant les serveurs. Il contrôle leur santé et retire automatiquement ceux qui échouent. C'est un composant de plus, à redonder.

La troisième est la **répartition intégrée à la plateforme** : l'orchestrateur ou le fournisseur cloud s'en charge. Il n'y a presque rien à exploiter ni à dessiner, mais on dépend de la plateforme et l'on voit moins ce qui se passe.

La première explique un incident courant. Trois adresses se trouvent derrière un nom, un serveur tombe, et environ un tiers des utilisateurs obtient une erreur ou une longue attente, parce que rien ne retire l'adresse morte. Sur un schéma, pourtant, les trois architectures se ressemblent.

## 13.6 Ce qu'il fait à la donnée

Il l'achemine. Selon son niveau, il ne regarde que les adresses et les ports, ou bien il lit le contenu. Dans ce second cas, il fait aussi office de reverse proxy.

## 13.7 S'il disparaît

### Scénario — tout tombe alors que tous les serveurs vont bien

Le service est inaccessible, et pourtant les trois serveurs web répondent normalement quand on les interroge directement. On soupçonne l'application. En réalité, c'est le load balancer : le seul composant du chemin qui n'était pas redondé. Le schéma aurait dû dire s'il était seul ou en paire. On peut le doubler, ou prévoir un chemin de secours documenté vers un serveur.

C'est l'une des pannes les plus contre-intuitives : le composant a été ajouté pour la disponibilité, et son absence arrête tout.

## 13.8 Sur un schéma

Il se place juste avant un groupe de boîtes identiques. Si trois serveurs web apparaissent sans load balancer, posez la question. Soit il existe et n'est pas représenté, soit la répartition passe par la résolution de noms, qui n'a pas les mêmes propriétés.

### Contrainte et coût

Le load balancer permet de continuer malgré la panne d'un membre, d'absorber une charge croissante et de retirer un serveur pour maintenance sans coupure. Il faut en échange le redonder lui-même, régler un contrôle de santé qui aggrave les choses s'il est trop profond, et traiter la question des sessions.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Ça passe par le load balancer » | Un répartiteur de charge est sur le chemin | Est-il redondé ? Quel contrôle de santé applique-t-il ? |
| « On a de la persistance de session » | L'utilisateur est renvoyé sur le même serveur | La redondance ne protège donc pas les sessions en cours |
| « On a mis deux nœuds » | Il y a deux membres derrière le load balancer | Sont-ils sur des hôtes différents ? |
