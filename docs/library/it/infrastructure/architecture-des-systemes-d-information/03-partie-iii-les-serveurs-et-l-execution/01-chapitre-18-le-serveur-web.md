---
title: Chapitre 18 — Le serveur web
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 18.1 À quoi ça sert

Le serveur web reçoit une demande venue d'un navigateur, sert ce qui est statique, comme une image ou une feuille de style, et transmet le reste à ce qui sait le traiter.

Pourquoi en faire une couche séparée ? Parce que servir un fichier et exécuter une logique métier n'ont ni les mêmes contraintes, ni le même rythme de mise à jour, ni la même charge. Les séparer permet de redonder l'un sans redonder l'autre. C'est exactement l'arbitrage du schéma 1.1.

## 18.2 Ce qu'il fait à la donnée

Il la met en forme et la transporte.

Une précision compte ici. Un serveur web n'est pas, par nature, dépourvu d'état. L'absence d'état est une *décision de conception*, prise pour le rendre interchangeable. Un serveur web qui conserve des sessions, des fichiers envoyés par les utilisateurs ou un cache applicatif possède un état, et n'est donc plus interchangeable, quelle que soit la façon dont le schéma le représente.

## 18.3 Trois architectures de frontal

```mermaid
flowchart TB
  subgraph A["A. Tout sur une machine"]
    A1["Web + application + base"]
  end
  subgraph B["B. Web séparé de l'application"]
    B1[Web 1] --> B3[Application]
    B2[Web 2] --> B3 --> B4[(Base)]
  end
  subgraph C["C. Contenu statique séparé"]
    C1["Diffusion de contenu<br/>images, scripts, fichiers"]
    C2["Web x2<br/>pages dynamiques"] --> C3[Application]
  end
```


Tout mettre sur une machine est simple : un seul composant à exploiter. Mais une mise à jour de l'application impose d'arrêter l'ensemble. Cela convient à une petite application interne, comme on le verra au [§48.1](../09-partie-ix-concevoir/03-chapitre-48-quatre-conceptions-guidees.md#481-le-deroule-en-dix-etapes).

Séparer le web de l'application permet de redonder facilement le premier, pas forcément la seconde, et de les mettre à jour indépendamment. La redondance s'arrête à mi-parcours, et c'est un arbitrage. Séparer aussi le contenu statique éloigne de vos serveurs le trafic le plus volumineux, au prix d'une dépendance à un tiers.

Ce qui fait passer de A à B est rarement la charge. C'est souvent le besoin de mettre à jour l'un sans arrêter l'autre. Beaucoup d'architectures à trois niveaux existent pour cette raison, et non pour la performance.

## 18.4 S'il disparaît

S'il en reste d'autres derrière un répartiteur, rien ne se passe. S'il est seul, le service s'arrête.

### Scénario — un serveur sur trois tombe, et un tiers des utilisateurs est déconnecté

Un serveur redémarre, et environ un tiers des utilisateurs perd sa session en cours. On conclut que la répartition ne fonctionne pas. Elle fonctionne très bien : ce sont les sessions qui étaient conservées localement, sur chaque serveur. Le schéma aurait dû dire où elles vivent. Un espace de sessions partagé aurait évité le problème, avec le composant supplémentaire que cela suppose.

La redondance protégeait donc les nouveaux venus, pas les utilisateurs en plein travail. Un schéma classique n'exprime pas cette distinction.

## 18.5 Sur un schéma

Il se trouve en haut du groupe applicatif, souvent en plusieurs exemplaires. Trois boîtes identiques côte à côte désignent très souvent des serveurs web.

### Contrainte et coût

Le serveur web sert des contenus à grande échelle, se redonde facilement s'il a été conçu sans état, et sépare les cycles de mise à jour. Il ajoute une couche dans le chemin et un composant de plus à exploiter.

Surtout, l'état que l'on retire du frontal doit vivre ailleurs. Ce déplacement crée de nouvelles dépendances, souvent un composant supplémentaire. L'absence d'état n'est pas une propriété magique : c'est un compromis qui déplace le problème.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le frontal » | Le serveur web, ou le mandataire inverse | Lequel des deux ? Ce sont souvent deux composants distincts |
| « C'est du stateless » | Le serveur ne garde pas de session | Et le panier, les fichiers envoyés, le cache ? |
| « On a scalé horizontalement » | Des exemplaires ont été ajoutés | Sur des hôtes différents ? Les sessions suivent-elles ? |
