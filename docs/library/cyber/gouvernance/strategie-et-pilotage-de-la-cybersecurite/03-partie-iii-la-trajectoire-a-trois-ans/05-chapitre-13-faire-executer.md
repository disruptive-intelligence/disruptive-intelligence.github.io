---
title: Chapitre 13 — Faire exécuter
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie III — La trajectoire à trois ans
  - index.md
---

## 13.1 L'exécution est un travail à part entière

Maersk n'a pas manqué de stratégie, mais de quelqu'un qui demande chaque mois où en était le chantier, et d'une raison personnelle de le finir. Un programme approuvé entre en concurrence avec tout ce qui arrive le lendemain : une panne, un nouveau client, un départ. Sans entretien, il perd chaque fois.

## 13.2 Un nom, une date, un résultat

Chaque chantier a **une** personne responsable. Deux responsables se reposent l'un sur l'autre. Cette personne appartient le plus souvent à une autre équipe que la sécurité, puisque ce sont l'exploitation, les sites ou les achats qui transforment réellement les choses. Il faut alors que son propre chef inscrive ce résultat dans ses objectifs de l'année.

Ce point se négocie au moment où la direction approuve le programme, jamais après. Sofia Renard a demandé que trois résultats du plan figurent dans les objectifs annuels du directeur informatique, du directeur de production et de la directrice financière. L'entreprise Microsoft a suivi un raisonnement comparable en 2024 : après un rapport officiel américain jugeant sa culture de sécurité inadéquate, elle a annoncé qu'une partie de la rémunération de ses dirigeants dépendrait de l'avancement en matière de sécurité[^c13-ms].

![Vue aérienne du campus de Microsoft à Redmond en travaux](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-13-microsoft.webp)

*Le siège de Microsoft à Redmond. Une commission américaine a analysé sa culture d'entreprise comme cause d'un incident. Crédit : Atomic Taco, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Microsoft_Redmond_Campus_redevelopment_aerial_view,_Sept._2021.jpg), CC BY-SA 2.0.*

## 13.3 Le rendez-vous mensuel

Trente minutes, toujours le même jour, avec les responsables de chantier. Chacun répond à trois questions : qu'est-ce qui est **fini** depuis la dernière fois, qu'est-ce qui le sera au prochain rendez-vous, de quoi ai-je besoin ? On ne lit pas de diapositives. On ne discute pas de technique.

Les couleurs méritent une définition commune. Dans beaucoup d'organisations, un chantier reste vert jusqu'au mois précédant l'échéance, puis devient rouge d'un coup. Ardelane a donc fixé des règles : **orange** si un jalon a glissé de plus de deux semaines, **rouge** si la date finale n'est plus tenable ou si le résultat a été réduit. Et l'on remercie publiquement la première personne qui passe son chantier en rouge, car toutes les autres regardent ce qui lui arrive.

## 13.4 Le déploiement à 80 %

Presque tous les chantiers avancent vite jusqu'aux quatre cinquièmes, puis ralentissent. Le reste se compose de cas particuliers : la filiale étrangère, le serveur que personne n'ose toucher, le dirigeant qui refuse la double authentification. C'est aussi là que se trouve le risque, comme l'ont montré Change Healthcare et la British Library.

On prévoit donc dès le départ un budget et une date pour les vingt derniers pour cent. Et l'on présente toujours la liste nominative de ce qui reste, à côté du pourcentage. « 97 % » rassure. « Il reste onze serveurs, dont celui de la paie » fait agir.

## 13.5 Savoir arrêter

Un chantier peut perdre sa raison d'être : la menace a changé, le système va disparaître, le résultat coûte trop cher. L'argent déjà dépensé ne reviendra pas, quelle que soit la décision ; il ne doit donc pas entrer dans le raisonnement. Les économistes parlent de **coût irrécupérable**. La seule question est : en partant d'aujourd'hui, mettrait-on le reste de l'argent là ?

Chez Ardelane, un projet de chiffrement automatique des documents a été arrêté après 60 K€ de dépenses. Les ateliers n'arrivaient plus à lire les plans. La décision a pris dix minutes, parce que la fiche du chantier prévoyait dès l'origine : « abandon si plus de 5 % des documents posent problème après deux mois ».

## 13.6 Le calendrier de l'année

Un programme tient mieux s'il suit un rythme connu de tous. Voici celui d'Ardelane, qui exerce sur l'année civile.

| Période | Rendez-vous | Ce qui en sort |
|---|---|---|
| Janvier | Revue annuelle de la stratégie, deux heures | Diagnostic corrigé, objectifs de l'année |
| Mars | Premier tableau de bord, exercice sur table avec la direction | Liste des décisions que personne ne savait prendre |
| Mai | Revue des fournisseurs vitaux | Contrats à renégocier avant l'été |
| Juin | Restauration d'un système vital, deuxième tableau de bord | Durée prouvée, à comparer à la limite |
| Août | Travaux dans les ateliers pendant l'arrêt | Cloisonnements, remplacements |
| Septembre | Préparation du budget, entretiens individuels avec la direction | Dossier accepté avant la réunion |
| Octobre | Attaque simulée, troisième tableau de bord | Corrections demandées au prestataire |
| Novembre | Décision budgétaire | Montants, et risques acceptés par écrit |
| Décembre | Revue des dérogations, comptes inutilisés, congés et astreintes | Quatrième tableau de bord, relève organisée |

Les attaquants apprécient les veilles de fête et les week-ends prolongés, quand les équipes sont réduites. Décembre se termine donc toujours par la même vérification : chaque numéro de la liste d'astreinte est appelé, et quelqu'un répond.

[^c13-ms]: GeekWire, [Microsoft will base part of senior exec comp on security](https://www.geekwire.com/2024/microsoft-will-base-part-of-senior-exec-comp-on-security-add-deputy-cisos-to-product-groups/), mai 2024 ; Cyber Safety Review Board, [Review of the Summer 2023 Microsoft Exchange Online Intrusion](https://www.cisa.gov/sites/default/files/2025-03/CSRBReviewOfTheSummer2023MEOIntrusion508.pdf), mars 2024.

---
