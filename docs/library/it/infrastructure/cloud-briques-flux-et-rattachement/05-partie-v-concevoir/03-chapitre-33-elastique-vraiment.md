---
title: Chapitre 33 — Élastique, vraiment ?
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie V — Concevoir
  - index.md
---

## 33.1 Ce qui grandit et ce qui ne grandit pas

On peut **agrandir** une machine, ce que l'on appelle la croissance verticale. C'est simple, limité, et demande souvent un redémarrage. On peut en **ajouter**, ce que l'on appelle la croissance horizontale. C'est presque illimité, à condition que l'application soit sans état.

Dans une application classique, les serveurs web grandissent facilement. La base, non. Ajouter vingt serveurs web devant une base saturée ne fait que l'achever plus vite. *On cherche toujours le composant qui grandit le moins bien* : c'est lui qui fixe la limite.

## 33.2 Régler l'automatisme

L'ajustement automatique réagit avec retard : il faut détecter, démarrer, préparer. Une vente qui commence à midi pile n'attend pas quatre minutes. On augmente donc *avant* les pics prévisibles, avec un calendrier, et l'on garde l'automatisme pour l'imprévu.

On fixe toujours un **maximum**. Il protège le portefeuille contre une attaque ou une boucle, et la base contre une armée de clients trop zélés.

## 33.3 Les quotas

Chaque compte a des limites : nombre de processeurs, d'adresses, de fonctions simultanées. Elles sont invisibles jusqu'au jour où on les atteint, de préférence pendant un incident. On les consulte à l'avance, on demande leur relèvement et on les surveille.

## 33.4 Mesurer avant d'agrandir

Une application est lente. L'ajout de machines est tentant, puisqu'il suffit d'un clic. On cherche pourtant d'abord *où* passe le temps.

Une trace montre qu'une page met 1,8 seconde. Le calcul en occupe 0,1. Le reste est partagé entre quarante petites requêtes vers la base et un appel à un service externe. Doubler les machines ne changerait rien. Regrouper les requêtes ramène la page à 0,4 seconde, et la facture baisse.

Le cloud rend cette paresse coûteuse. Une salle limitée oblige à optimiser. Une ressource infinie permet de payer chaque mois le prix d'un défaut que deux jours de travail auraient corrigé.

## 33.5 Essayer la charge

Un essai de charge simule des visiteurs, en augmentant progressivement leur nombre. On ne cherche pas seulement le maximum. On regarde *comment* le système se dégrade. S'il ralentit doucement et refuse poliment les visiteurs en trop, tout va bien. S'il s'effondre d'un coup et ne se relève pas seul, il faut agir.

On prévient le fournisseur si l'essai est important, car certains l'exigent, et l'on n'essaie jamais sur un service tiers sans son accord.

## 33.6 L'élasticité vers le bas

On parle toujours de grandir. L'économie vient de la *réduction*. Une application qui grandit le matin et ne rétrécit jamais coûte le prix du pic en permanence. On vérifie donc, sur un graphique d'une semaine, que la courbe des machines suit celle des visiteurs dans les deux sens. Beaucoup de graphiques montrent un escalier qui ne descend pas.
