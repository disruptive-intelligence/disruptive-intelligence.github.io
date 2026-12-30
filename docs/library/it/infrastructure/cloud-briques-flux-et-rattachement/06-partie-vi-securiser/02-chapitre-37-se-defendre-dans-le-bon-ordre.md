---
title: Chapitre 37 — Se défendre dans le bon ordre
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VI — Sécuriser
  - index.md
---

## 37.1 Les dix premières mesures

Les catalogues de contrôles comptent des centaines de lignes. On n'en sort jamais si l'on commence par la première. Voici un ordre qui réduit le risque le plus vite possible.

1. Second facteur résistant à l'hameçonnage pour tous les administrateurs, puis pour tous.
2. Comptes racines et de secours protégés, rangés et surveillés.
3. Journal d'audit actif partout, envoyé dans un compte séparé et verrouillé.
4. Accès public au stockage bloqué au niveau de l'organisation.
5. Suppression des clés permanentes, ou à défaut rotation et restriction d'origine.
6. Aucun port d'administration ouvert vers Internet.
7. Sauvegardes verrouillées dans un compte séparé, avec un essai de restauration.
8. Régions inutilisées interdites, alertes de budget.
9. Inventaire et correction de tout ce qui est exposé à Internet.
10. Revue des droits et des applications connectées, chaque trimestre.

Une petite équipe peut en faire la moitié en deux semaines.

## 37.2 Les couches

La défense suit les briques. **L'identité** : droits étroits, accès temporaires, conditions. **Le réseau** : sous-réseaux privés, points d'accès privés, sorties filtrées. **Les données** : classification, clés, versions. **Les charges** : images à jour, machines remplacées et non réparées. **Le plan de contrôle** : garde-fous et journaux.

Aucune couche ne suffit. Un groupe de sécurité parfait n'arrête pas une clé volée. Une identité parfaite ne protège pas une application vulnérable qui agit en votre nom.

## 37.3 Les outils de posture

Des outils nommés **CSPM** comparent vos réglages à des référentiels et dressent une liste d'écarts. D'autres examinent les droits, les images ou les charges en fonctionnement. On les réunit souvent sous le sigle **CNAPP**. Les fournisseurs en proposent, comme *Security Hub* et *Defender for Cloud*.

Leur premier rapport est décourageant : quatre mille anomalies. On ne les traite pas dans l'ordre. On cherche les *combinaisons* : une machine exposée à Internet, avec une faille exploitable, qui possède un rôle puissant, et qui atteint des données sensibles. Il y en a peut-être six. Commencez par là. Le cours [Vulnerability management & intelligence](../../../../cyber/vulnerabilites/vulnerability-management-intelligence/index.md) explique ce tri.

## 37.4 L'informatique confidentielle

Les données sont chiffrées sur les disques et sur le réseau. Elles restent en clair dans la mémoire pendant le calcul. L'**informatique confidentielle** chiffre aussi cette mémoire, grâce à des fonctions du processeur, et permet de *prouver* à distance quel programme fonctionne.

Elle réduit la confiance accordée au fournisseur, sans la supprimer. Il faut encore croire le fabricant du processeur, et des chercheurs trouvent régulièrement des faiblesses. C'est une couche utile pour des traitements très sensibles, et non un remède au droit applicable.

## 37.5 Fixer un niveau de base

On ne réinvente pas la liste des réglages. Le *Center for Internet Security* publie des référentiels par fournisseur, et chaque fournisseur propose le sien. On en choisit un, on retient d'abord son premier niveau, et l'on justifie les écarts par écrit.

Un écart justifié est légitime. « Ce stockage est public, car il contient les images du site ; responsable : l'équipe du portail ; revue en juin. » Cette phrase vaut mieux qu'un tableau entièrement vert dont personne ne sait comment il a été obtenu.

## 37.6 Traiter une anomalie comme un défaut

Une anomalie relevée par un outil suit le même chemin qu'un défaut logiciel : un responsable, une priorité, une échéance et une correction *dans le code*, faute de quoi elle réapparaîtra au prochain déploiement. Quand le même défaut revient trois fois, on ne corrige plus les cas : on modifie le modèle ou l'on ajoute un garde-fou.

Ce passage du cas à la cause est la vraie mesure de maturité. HELIOMED a fermé en un an quatre mille anomalies, dont trois mille deux cents avec sept modifications de modèles.

## 37.7 Sécurité et liberté

Les garde-fous sont souvent vécus comme une punition. Leur présentation compte. « Vous n'avez pas le droit de créer de stockage public » irrite. « Utilisez ce modèle, il est déjà conforme et prêt en deux minutes » aide. Les deux aboutissent au même réglage.

On prévoit aussi une voie d'exception rapide, avec une date de fin. Une règle sans exception possible se contourne, et ce contournement est invisible.
