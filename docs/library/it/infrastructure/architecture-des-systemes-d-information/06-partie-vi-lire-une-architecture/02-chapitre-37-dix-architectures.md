---
title: Chapitre 37 — Dix architectures
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VI — Lire une architecture
  - index.md
---

Les architectures qui suivent sont de complexité croissante. Pour chacune, regardez le schéma, répondez aux questions, puis lisez le commentaire. Les quatre premières sont développées ici, avec deux mauvais exemples ; les six suivantes se trouvent en annexe F.

## 37.1 Architecture 1 — Une application interne, trois composants

```mermaid
flowchart LR
  P["40 postes"] --> A["Serveur applicatif"] --> B[("Base")]
```


Où s'authentifie-t-on ? Qu'est-ce qui n'est pas dessiné ? Quel est le point de rupture ?

C'est l'architecture d'Atelier Martin. Il y a deux serveurs, aucun n'est doublé, et chacun est un point de rupture. *C'est un choix cohérent* : avec quarante utilisateurs et une interruption d'une journée tolérable, la contrainte ne justifie pas le coût d'une redondance.

**Ce qu'il fallait observer.** L'authentification n'est pas représentée. Soit l'application a sa propre base d'utilisateurs, et les mots de passe y vivent, avec une protection qui dépend de l'éditeur. Soit elle interroge un annuaire, qui devient un troisième point de rupture, invisible celui-là.

## 37.2 Architecture 2 — Un site web public

```mermaid
flowchart LR
  I((Internet)) --> F[Pare-feu] --> M[Mandataire inverse] --> W[Web] --> B[(Base)]
```


Où passe la seconde frontière ? Qui voit le contenu en clair ? Que se passe-t-il si le certificat expire ?

Le mandataire termine le chiffrement : il voit donc tout en clair. C'est le point le plus sensible du schéma, et il se trouve dans la zone dont on suppose qu'elle sera compromise.

**Ce qu'il fallait observer.** Aucune frontière n'est représentée entre le mandataire et le serveur web. Si elle n'existe pas, un mandataire compromis atteint le web, puis la base. La zone démilitarisée n'en est alors pas une.

## 37.3 Architecture 3 — Trois niveaux, avec redondance partielle

C'est le schéma 1.1, celui d'HELIOMED. Où s'arrête la redondance ? Combien y a-t-il de points de rupture invisibles ? Pourquoi un seul applicatif ?

Les principaux points de rupture sont l'applicatif et la base, visibles, puis la résolution de noms, l'annuaire et les certificats, invisibles. La redondance affichée, avec ses trois serveurs web, porte sur le composant le plus facile à redonder et le moins critique.

**Ce qu'il fallait observer.** La rupture de symétrie est une information, pas une erreur. Trois serveurs web et un applicatif signalent un arbitrage : ici, le coût de licence de 2021. Un lecteur exercé demande l'histoire, un débutant conclut à une incohérence.

## 37.4 Architecture 4 — Un système hérité mal documenté

```mermaid
flowchart TB
  P[Postes] --> A["AS400-PROD"]
  A --> X["?"]
  A --> H["HERMES"]
  U["Automates de l'usine"] --> H
  H --> E["Export nocturne"] --> D["Décisionnel"]
```


Que fait `HERMES` ? Qui l'administre ? Que se passe-t-il s'il tombe ?

C'est le cas présenté au [§4.6](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md#46-fil-rouge-decembre-2025-pourquoi-cest-bizarre) : un composant de 2011, reste d'un ancien outil de gestion de production, qui reçoit chaque jour un flux de l'usine. Personne ne sait plus exactement ce qu'il fait.

**Ce qu'il fallait observer.** Trois signes convergent : un nom hors convention, une position à cheval entre deux mondes, un flux nocturne. Ensemble, ils désignent une strate ancienne. La bonne réaction n'est pas de proposer sa suppression, mais de demander sa date et son motif. Il porte peut-être une intégration que plus personne ne saurait refaire.

## 37.5 Deux mauvaises architectures

Elles sont aussi formatrices que les bonnes. Repérer un excès d'architecture est aussi important que d'en repérer l'insuffisance.

### Architecture 4 bis — l'insuffisance

```mermaid
flowchart TB
  I((Internet)) --> F[Pare-feu]
  F --- P[Postes]
  F --- A[Outils d'administration]
  F --- S[Application]
  F --- B[(Base)]
```


Qu'est-ce qui vous gêne ? D'abord, il n'y a qu'*une seule zone* : le pare-feu ne protège que du dehors, et tout est joignable de partout à l'intérieur. Ensuite, *l'administration se trouve au même niveau que les postes* : un poste compromis atteint les outils d'administration. *La base est joignable depuis les postes* : on peut contourner l'application. *Il n'y a pas de zone démilitarisée* : si un service est publié, il l'est depuis l'intérieur. Restent les absents habituels : résolution, annuaire, sauvegarde, journalisation.

Et pourtant, cette architecture n'est pas forcément fautive. Dans une organisation de trente personnes, sans service publié ni données sensibles, avec un informaticien à mi-temps, elle peut se défendre. Elle devient fautive dans une organisation de sept cents personnes qui publie un portail pour ses clients.

> **La question n'est pas « cette architecture est-elle bonne ? », mais « pour quelle contrainte a-t-elle été conçue, et cette contrainte est-elle encore la bonne ? »**

### Architecture 4 ter — l'excès

L'organisation compte quarante salariés, un site, une application métier et un informaticien. Son architecture comprend deux centres de données, quatre pare-feu, une orchestration de conteneurs, un maillage de services, douze microservices et deux fournisseurs cloud. Qu'est-ce qui justifie chacune de ces briques ?

| Brique | Raison invoquée | Contrainte réelle |
|---|---|---|
| Deux centres de données | Continuité | Personne n'a chiffré l'interruption tolérable |
| Quatre pare-feu | Sécurité | Combien de frontières y a-t-il à contrôler ? |
| Orchestration de conteneurs | Modernité | Aucune : une application, une charge stable |
| Maillage de services | Observabilité | Aucune : douze services que rien n'obligeait à séparer |
| Douze microservices | Agilité | Aucune : une équipe, un seul rythme de livraison |
| Deux fournisseurs cloud | Résilience | Deux plateformes à maîtriser au lieu d'une |

Une telle architecture demanderait plusieurs exploitants à plein temps, là où l'organisation n'en a qu'un. Elle se dégradera jusqu'au niveau de compétence réellement disponible, après avoir coûté le prix de l'ambition.

En réunion, un lecteur exercé dirait : « Je ne vois pas laquelle de ces briques répond à une contrainte chiffrée. Pouvez-vous me dire, pour chacune, quelle interruption ou quelle perte elle évite ? »

**Ce qu'il fallait observer, dans les deux cas.** Devant l'architecture insuffisante, le débutant conclut « c'est mal fait » sans demander la taille, l'exposition ni les moyens. Devant l'excessive, il conclut « c'est bien fait » parce que les briques sont modernes. C'est la même erreur : juger sans connaître la contrainte.

## 37.6 Les six architectures suivantes

Elles sont développées en annexe F, avec le même format :

- l'**architecture 5**, en haute disponibilité complète, montre le coût de la symétrie et ce qu'elle ne couvre pas ;
- l'**architecture 6**, multi-sites, montre ce qui manque souvent à l'autonomie locale ;
- l'**architecture 7**, hybride, montre un point de fragilité récurrent ;
- l'**architecture 8**, industrielle, montre l'inversion des priorités ;
- l'**architecture 9**, réelle et désordonnée, montre vingt ans d'accumulation sans documentation ;
- l'**architecture 10** est le système complet d'HELIOMED.

La neuvième est la plus formatrice. C'est celle que vous rencontrerez en arrivant quelque part.
