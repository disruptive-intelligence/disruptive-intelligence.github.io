---
title: Chapitre 3 — Public, privé, hybride et les autres
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 3.1 À qui sert l'infrastructure

Un **cloud public** est ouvert à tous les clients, qui partagent l'infrastructure. « Public » ne veut pas dire que vos données sont publiques : l'autobus est public, votre sac ne l'est pas.

Un **cloud privé** est réservé à une organisation. Il peut se trouver chez elle ou chez un prestataire. Il offre du contrôle, et demande des compétences rares. Une plateforme de virtualisation sans libre-service ni automatisation n'en est pas un, même si la plaquette le prétend.

Un **cloud communautaire** sert un groupe d'organisations aux exigences communes, comme des hôpitaux ou des administrations.

## 3.2 Hybride et multicloud

Un **cloud hybride** relie au moins deux de ces mondes, par exemple une salle interne et un cloud public, avec des flux entre les deux. C'est la situation de presque toutes les organisations de taille moyenne, souvent sans l'avoir choisie.

Le **multicloud** consiste à utiliser plusieurs fournisseurs. On distingue deux cas très différents. Dans le premier, chaque application se trouve chez un seul fournisseur, et l'organisation en a plusieurs. C'est banal. Dans le second, *une même application* fonctionne chez plusieurs fournisseurs, ou peut basculer de l'un à l'autre. C'est rare, coûteux et souvent décevant : il faut renoncer aux services propres à chacun, doubler les compétences et synchroniser les données.

Quand quelqu'un demande du multicloud « pour ne pas dépendre d'un fournisseur », on examine d'abord des moyens plus simples : des formats ouverts, des sauvegardes récupérables ailleurs et un plan de sortie testé.

## 3.3 La souveraineté ajoute un axe

Un autre classement se superpose : quel droit s'applique au fournisseur, qui peut l'obliger à livrer des données, et qui peut lui ordonner d'arrêter le service ? Un centre de données situé à Paris peut appartenir à un groupe étranger. Une technologie étrangère peut être exploitée par une société française. Le [chapitre 42](../07-partie-vii-decider-et-gouverner/02-chapitre-42-la-souverainete-sans-slogan.md) examine ces nuances, qui sont devenues un sujet de direction.

## 3.4 Quatre portraits

**Une jeune entreprise** de vingt personnes n'a ni salle ni administrateur. Elle utilise des SaaS pour tout ce qui est commun et un seul cloud public pour son produit. Un cloud privé serait absurde à cette taille.

**Un hôpital** possède des équipements médicaux qui ne peuvent pas dépendre d'une liaison extérieure, et des données de santé soumises à des règles précises. Il garde une salle, utilise un hébergeur certifié pour certaines applications et quelques SaaS. Il est hybride par nécessité.

**Une banque** exploite des applications centrales vieilles de trente ans, très fiables, et des applications mobiles modifiées chaque semaine. Elle garde un cloud privé important, utilise deux clouds publics et consacre une équipe entière à relier le tout.

**Une commune** de dix mille habitants n'a que deux informaticiens. Son meilleur choix est souvent un service mutualisé, proposé par une structure intercommunale ou un éditeur. Le cloud communautaire n'est pas un concept de manuel : c'est parfois la seule façon d'atteindre un niveau de sécurité correct.

## 3.5 Le prolongement chez vous

Les fournisseurs vendent aussi des équipements à installer dans *vos* locaux, pilotés depuis leur console. On obtient les mêmes services et la même interface, à côté de ses machines. *Outposts*, *Azure Local* et *Google Distributed Cloud* suivent cette idée.

Le modèle convient à une usine ou à un site éloigné, quand la latence ou la réglementation interdit l'envoi des données. Il faut vérifier un point avant de signer : que se passe-t-il quand la liaison avec le fournisseur est coupée ? Certaines versions continuent de fonctionner sans pouvoir être modifiées. D'autres se dégradent au bout d'un délai. D'autres enfin sont conçues pour vivre sans aucune connexion.

> **À retenir.** Hybride n'est pas une étape honteuse avant le « vrai » cloud. Pour beaucoup d'organisations, c'est la destination.
