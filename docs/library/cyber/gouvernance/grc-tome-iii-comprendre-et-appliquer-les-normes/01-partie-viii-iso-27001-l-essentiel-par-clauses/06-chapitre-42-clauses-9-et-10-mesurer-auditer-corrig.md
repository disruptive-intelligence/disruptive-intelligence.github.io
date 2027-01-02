---
title: 'Chapitre 42 — Clauses 9 et 10 : mesurer, auditer, corriger'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

C'est ici que l'on perd le plus de points. Les outils sont achetés, les politiques signées, l'équipe est fière. Puis l'auditeur demande : « Comment savez-vous que cela marche ? » Un silence s'installe.

## 42.1 Surveiller et mesurer (9.1)

Il faut déterminer ce que l'on mesure, avec quelle méthode, quand, qui le fait, et qui analyse les résultats. La norme demande aussi d'évaluer deux choses distinctes : la performance de la sécurité, et l'efficacité du système de management.

Un exemple éclaire la différence. « 97 % des postes ont reçu les correctifs du mois » parle de sécurité. « 8 actions sur 10 du plan de traitement ont été réalisées dans les délais » parle du système. Le chapitre 36 traite des indicateurs et de leurs pièges. Pour la certification, six à huit mesures réellement analysées suffisent. Un tableau de quarante courbes que personne ne commente ne répond pas à l'exigence, car c'est l'analyse qui est demandée.

## 42.2 L'audit interne (9.2)

L'organisation s'audite elle-même, à intervalles planifiés, pour vérifier que le système respecte la norme, respecte ses propres règles, et fonctionne. Elle établit un **programme** qui tient compte de l'importance des processus et des résultats précédents. Les auditeurs sont objectifs et impartiaux.

Trois questions reviennent toujours.

*Qui peut auditer ?* Toute personne compétente qui ne juge pas son propre travail. Marine ne peut pas auditer le SMSI qu'elle a construit. La responsable qualité peut le faire, après une formation. Un consultant aussi, s'il n'a pas rédigé les documents.

*Tout auditer chaque année ?* Non. Toutes les clauses et les mesures retenues doivent être couvertes sur le cycle de trois ans. Avant la certification initiale, en revanche, mieux vaut avoir fait un tour complet.

*Un audit interne sans écart est-il bon signe ?* Rarement. Il indique en général un auditeur pressé ou trop poli. Le certificateur préfère voir douze écarts trouvés par vous que zéro.

La méthode est expliquée aux chapitres 92 et 93.

## 42.3 La revue de direction (9.3)

La direction examine le système à intervalles planifiés. La norme fixe les sujets d'entrée. On les transforme en ordre du jour.

1. Où en sont les décisions de la dernière fois ?
2. Qu'est-ce qui a changé autour de nous, et chez ceux qui attendent quelque chose de nous ?
3. Que disent les résultats : écarts et actions, mesures, audits, objectifs ?
4. Quels retours avons-nous reçus des clients, des autorités, des salariés ?
5. Où en est l'appréciation des risques, et le plan de traitement ?
6. Que pouvons-nous améliorer ?

Les **sorties** sont des décisions. C'est la partie que l'on rate. Un compte rendu qui se termine par « la direction prend note » ne démontre rien. Il doit contenir au moins un arbitrage : un budget accordé ou refusé, un risque accepté, un objectif modifié.

Une heure et demie, une fois par an, peut suffire à une petite structure. Beaucoup préfèrent quatre points trimestriels de trente minutes, qui couvrent ensemble tous les sujets. C'est permis, à condition de garder les quatre comptes rendus.

## 42.4 S'améliorer (10.1) et corriger (10.2)

La clause 10.1 demande d'améliorer en continu la pertinence et l'efficacité du système. La 10.2 dit quoi faire quand quelque chose ne va pas. Le mot **non-conformité** fait peur à tort. C'est simplement une exigence non satisfaite. Une entreprise qui n'en déclare aucune n'est pas parfaite, elle est aveugle.

Le traitement suit cinq étapes : **réagir** pour limiter les dégâts, **chercher la cause**, regarder **si le même problème existe ailleurs**, **agir** sur la cause, puis **vérifier l'efficacité** après un délai.

La recherche de cause est l'étape bâclée. On écrit « erreur humaine » et l'on passe à la suite. Or une erreur humaine est un point de départ. Un technicien a supprimé la mauvaise base. Pourquoi était-ce possible ? Parce que les deux environnements se ressemblent à l'écran. Pourquoi avait-il ce droit ? Parce que tous les techniciens l'ont. Pourquoi personne ne l'a vu ? Parce que la suppression n'alerte pas. Voilà trois causes sur lesquelles on peut agir. « Rappeler les consignes » n'en traite aucune.

## 42.5 La fiche d'écart, en pratique

| Champ | Exemple rempli |
|---|---|
| **Écart** | 4 comptes sur 25 encore actifs plus de 24 h après le départ |
| **Exigence** | Procédure de départ, mesure A.6.5 |
| **Origine** | Audit interne du 3 juillet |
| **Correction immédiate** | 4 comptes fermés le jour même, connexions vérifiées : aucune |
| **Ailleurs ?** | Recherche étendue : 11 comptes de prestataires dans le même cas |
| **Cause** | Les fins de mission d'intérim ne passent pas par les ressources humaines |
| **Action corrective** | Date de fin obligatoire à la création du compte, désactivation automatique |
| **Responsable, date** | Responsable des identités, 30 septembre |
| **Vérification** | Nouvel échantillon de 30 départs le 15 décembre : 0 écart |

La ligne « ailleurs ? » distingue une équipe mûre. Quatre comptes étaient un incident. Onze de plus révélaient un processus cassé.

> **📋 COMPLIANCE — la première revue de direction**
>
> Marine a préparé 34 diapositives. Le directeur général l'arrête à la sixième : « Qu'attendez-vous de moi ? » Elle referme l'ordinateur et pose trois questions. Accepte-t-on le risque de l'ancien module de facturation jusqu'en décembre ? Finance-t-on la deuxième salle ? Qui remplace l'administrateur de base de données en août ? La réunion produit trois décisions et dure quarante minutes. Le compte rendu fait une page. C'est lui que l'auditeur citera en exemple.
