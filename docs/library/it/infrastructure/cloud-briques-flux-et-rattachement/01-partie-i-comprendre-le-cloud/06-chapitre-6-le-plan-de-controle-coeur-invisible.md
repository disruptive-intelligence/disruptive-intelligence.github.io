---
title: Chapitre 6 — Le plan de contrôle, cœur invisible
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 6.1 Deux plans

Voici la notion la plus importante de ce cours, et la plus souvent oubliée.

Tout service cloud possède deux faces. Le **plan de données** est celui de l'usage : lire un fichier, répondre à un visiteur, interroger une base. Le **plan de contrôle** est celui de la gestion : créer une machine, ouvrir un port, donner un droit, supprimer une base.

```mermaid
flowchart TB
  H["Administrateur<br/>console web"] --> API["Interface de programmation<br/>du fournisseur"]
  O["Outils : Terraform, scripts, pipeline"] --> API
  API --> I["Vérifier l'identité et les droits"]
  I --> J["Écrire dans le journal d'audit"]
  J --> K["Créer, modifier, supprimer<br/>des ressources"]
  U["Visiteur"] --> D["Application en service"]
  K -.->|configure| D
```


## 6.2 Tout est un appel

Quand vous cliquez sur « créer une machine » dans la console, votre navigateur envoie une requête à une **interface de programmation**, ou API. La ligne de commande fait la même chose. Terraform aussi. Et un attaquant aussi.

![Console web d'AWS affichant les propriétés d'une table DynamoDB](../../../../assets/cloud-briques-flux-et-rattachement-console.webp)

*La console d'AWS, en 2020. Chaque bouton envoie un appel à l'API ; tout en bas, l'*Amazon Resource Name* est l'identifiant utilisé dans les politiques de droits. Image : Vitaly Zdanevich, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Aws-dynamodb-web-console-overview.png), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

Il n'existe donc pas de « porte de service » distincte : la console n'est qu'un habillage. Celui qui possède une clé valide peut agir de n'importe où dans le monde, sans franchir un seul de vos pare-feu, puisque cette interface se trouve sur Internet.

Cette idée bouleverse les habitudes. Dans une salle interne, l'administration se protège en isolant un réseau. Dans le cloud, *l'identité est la première frontière*. Le réseau vient ensuite.

## 6.3 Ce que cela rend possible

Le même mécanisme apporte des avantages remarquables. Puisque tout passe par une seule porte, tout peut être *enregistré* : qui a fait quoi, quand et d'où. Tout peut être *refusé* par une règle générale, comme l'interdiction de créer une ressource hors d'Europe. Et tout peut être *reconstruit*, puisque l'infrastructure se décrit dans un fichier.

Aucune salle informatique traditionnelle n'offre un tel inventaire, à jour à la seconde. Beaucoup d'organisations passent à côté de cette richesse, parce qu'elles administrent leur cloud comme une salle.

## 6.4 Quand le plan de contrôle tombe

Les deux plans peuvent tomber séparément. Lors de plusieurs grandes pannes, les machines déjà en marche ont continué de fonctionner, mais il était impossible d'en créer de nouvelles ou de modifier quoi que ce soit.

Un plan de secours qui consiste à « créer des machines dans l'autre zone le jour venu » dépend donc du plan de contrôle au pire moment. Une ressource de secours déjà en marche n'en dépend pas. Cette nuance sépare les architectures qui résistent de celles qui espèrent.

> **À retenir.** Dans le cloud, détenir le bon identifiant équivaut à se trouver dans la salle des machines, avec toutes les clés.

## 6.5 Voir l'API de ses propres yeux

Vous pouvez constater ce mécanisme sans rien installer. Ouvrez la console d'un fournisseur, puis les outils de développement du navigateur, à l'onglet *Réseau*. Cliquez sur une liste de machines. Des requêtes défilent, avec leurs réponses au format JSON. La page n'est qu'un programme qui interroge l'interface et met le résultat en forme.

Beaucoup de consoles offrent aussi un bouton qui montre la commande équivalente. Prenez l'habitude de le regarder. En quelques semaines, vous reconnaîtrez les verbes habituels : *create*, *describe*, *list*, *update*, *delete*. Ils se retrouvent tels quels dans les journaux d'audit, ce qui rend une enquête bien plus lisible.

## 6.6 Trois familles de plans à protéger

Le plan de contrôle du fournisseur n'est pas le seul. Votre **annuaire** en est un : celui qui l'administre décide de tous les accès. Votre **outil d'automatisation** en est un autre : celui qui modifie le code d'infrastructure modifie l'infrastructure. Votre **chaîne de livraison** en est un troisième.

Une analyse sérieuse les réunit sur un même dessin. HELIOMED avait très bien protégé sa console. Le dépôt contenant son code Terraform, lui, était ouvert en écriture à quarante personnes, dont trois prestataires partis. Il suffisait de proposer une modification et d'attendre qu'un collègue pressé l'approuve.

> **À retenir encore.** Pour savoir qui dirige vraiment un système, ne demandez pas la liste des administrateurs. Demandez qui peut modifier ce qui le modifie.
