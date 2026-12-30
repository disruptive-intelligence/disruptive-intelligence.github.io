---
title: Chapitre 2 — Les modèles de service
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 2.1 Ce que l'on confie

La question la plus utile devant un service cloud est celle-ci : *jusqu'où le fournisseur s'en occupe-t-il ?* Prenons l'image d'un repas. On peut cuisiner chez soi, louer une cuisine équipée, se faire livrer un plat, ou aller au restaurant. À chaque étape, on fait moins et l'on choisit moins.

Avec l'**infrastructure à la demande**, ou **IaaS**, on loue des machines virtuelles, des disques et des réseaux. Le système d'exploitation est à vous, avec ses correctifs.

Avec la **plateforme à la demande**, ou **PaaS**, on apporte son application ou ses données, et le fournisseur gère le système, la base de données ou l'environnement d'exécution.

Avec le **logiciel à la demande**, ou **SaaS**, on utilise une application terminée, comme une messagerie ou un outil de gestion commerciale. On ne gère que les comptes, les réglages et les données.

## 2.2 Les étages intermédiaires

La réalité a ajouté des étages. Les **conteneurs gérés**, ou CaaS, demandent d'apporter une image ; un orchestrateur, souvent Kubernetes, est exploité par le fournisseur. Les **fonctions à la demande**, ou FaaS, exécutent un petit morceau de code quand un événement se produit, puis disparaissent. On parle aussi de *serverless* : il y a bien des serveurs, mais vous ne les voyez pas et ne payez pas leur attente.

```mermaid
flowchart TB
  A["Salle interne<br/>tout est à vous"] --> B["IaaS<br/>vous gérez à partir du système"]
  B --> C["Conteneurs gérés<br/>vous gérez à partir de l'image"]
  C --> D["PaaS<br/>vous gérez l'application et les données"]
  D --> E["Fonctions<br/>vous gérez un morceau de code"]
  E --> F["SaaS<br/>vous gérez les comptes, les réglages, les données"]
```


## 2.3 Comment choisir

Plus on monte, moins on exploite. On gagne du temps, et l'on perd en liberté : versions imposées, réglages absents, dépendance plus forte. Plus on descend, plus on contrôle, et plus il faut de bras.

Une règle pratique consiste à prendre *le niveau le plus haut qui convienne vraiment*. Exploiter soi-même un serveur de messagerie n'a plus guère d'intérêt pour la plupart des organisations. Exploiter soi-même une application métier très particulière en a souvent.

La plus grande erreur est de prendre de l'IaaS par habitude. HELIOMED a commencé ainsi : quarante machines virtuelles recopiées à l'identique. Elle paie désormais un loyer pour des serveurs qu'elle continue de corriger, de sauvegarder et de surveiller comme avant. Le travail n'a pas diminué, il a changé d'adresse.

## 2.4 Un même besoin, trois réponses

| Besoin | En IaaS | En PaaS | En SaaS |
|---|---|---|---|
| Un site web | Une VM avec un serveur web | Un service d'hébergement d'applications | Un constructeur de sites |
| Une base de données | Une VM avec PostgreSQL | Un PostgreSQL géré | La base cachée dans un logiciel |
| Des fichiers partagés | Une VM serveur de fichiers | Un partage de fichiers géré | Un espace collaboratif |
| La relation client | Une VM avec un progiciel | Une plateforme de développement | Un CRM en ligne |

## 2.5 Suivre une même application à travers les étages

Prenons une petite application de réservation de salles, avec une page web et une base de données, et observons ce que l'équipe fait chaque mois.

En IaaS, elle applique les correctifs du système sur deux machines, met à jour le serveur web, surveille l'espace disque, vérifie les sauvegardes de la base, renouvelle un certificat et change la taille des machines avant la rentrée. En PaaS, elle met à jour son code et ses bibliothèques, surveille les erreurs et vérifie qu'une restauration fonctionne. En SaaS, elle crée des salles, gère les droits et exporte les données une fois par trimestre.

Aucune colonne n'est vide. Même en SaaS, il reste du travail, et surtout des décisions. En revanche, la *nature* du travail change : il passe de l'entretien de machines à l'administration d'un service. Les compétences nécessaires changent aussi, ce que les plans de migration oublient fréquemment.

## 2.6 Les faux SaaS

Certains éditeurs ont simplement installé leur ancien logiciel sur une machine par client et l'ont rebaptisé. Rien d'illégitime, à condition de le savoir. Les mises à jour se font alors client par client, les interruptions sont plus fréquentes, l'intégration à l'annuaire est parfois absente.

Trois questions les distinguent. Tous les clients utilisent-ils la même version ? Une mise à jour demande-t-elle un rendez-vous ? Existe-t-il une interface de programmation documentée ? Deux réponses gênantes sur trois indiquent un hébergement classique, dont il faut juger la qualité comme telle.

> **À noter.** Un même produit peut combiner plusieurs étages. Une base gérée est un PaaS, elle tourne sur de l'IaaS, et sa console de gestion est un SaaS. Ne perdez pas de temps à classer : listez qui fait quoi.

> **À retenir.** Le sigle importe peu. La question est de savoir qui corrige, qui sauvegarde, qui surveille et qui répond la nuit, pour *ce* service.
