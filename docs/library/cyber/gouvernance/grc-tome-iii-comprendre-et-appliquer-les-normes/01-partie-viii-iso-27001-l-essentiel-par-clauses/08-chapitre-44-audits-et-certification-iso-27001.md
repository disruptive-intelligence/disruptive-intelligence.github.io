---
title: Chapitre 44 — Audits et certification ISO 27001
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

## 44.1 Types d'audits

L'**audit interne** est une vérification conduite par l'organisation elle-même. ISO 27001 l'exige à intervalles planifiés ; la pratique est de couvrir tout le périmètre sur le cycle de trois ans, avec au moins un audit par an. L'auditeur doit être impartial : il n'audite pas son propre travail. Dans une petite équipe, on échange avec une autre entreprise ou l'on fait appel à un consultant.

L'**audit de certification** est mené par un organisme extérieur accrédité, en deux étapes. L'**audit réglementaire** est celui d'une autorité, comme la CNIL ou l'ANSSI, qui vérifie le respect de la loi. L'**audit client** prend la forme d'un questionnaire ou d'une visite, prévue par le contrat ; il est de plus en plus fréquent dans les appels d'offres.

L'**audit technique** complète les précédents : test d'intrusion, audit de configuration, d'architecture ou de code. La distinction avec un audit organisationnel est importante. L'audit organisationnel vérifie que la règle existe et qu'elle est suivie. L'audit technique vérifie qu'elle résiste. Les deux sont nécessaires, car une procédure peut être parfaitement suivie et parfaitement inefficace.

## 44.2 Dire vs prouver

Qu'une politique existe ne prouve pas qu'elle est appliquée. L'auditeur demande des preuves :

| Affirmation | Preuve attendue |
|---|---|
| « Nous avons la MFA » | Export de l'annuaire avec le taux d'activation et la liste des exceptions |
| « Nous corrigeons les vulnérabilités » | Rapport de scan et tickets de remédiation clos, avec leurs dates |
| « Nous revoyons les accès » | Compte rendu signé, liste avant et après |
| « Nous sauvegardons » | Procès-verbal de test de restauration daté |
| « Nous sensibilisons » | Attestations et résultats des simulations |
| « Nous gérons les incidents » | Fiches traitées et retour d'expérience |
| « Nous surveillons » | Liste des sources connectées et alertes traitées |

L'annexe C fournit le tableau complet. Une preuve est recevable si elle est datée, si l'on sait qui l'a produite et si elle provient du système lui-même. Une capture d'écran recadrée et sans date ne convainc personne. Le plus efficace est de collecter les preuves au fil de l'eau, lorsqu'un processus se déroule, et non dans les deux semaines qui précèdent l'audit.

## 44.3 La certification ISO 27001 pas à pas

**Avant.** On définit le périmètre, on conduit l'analyse de risques, on rédige la déclaration d'applicabilité, on met en œuvre les mesures, puis on fait vivre le système assez longtemps pour produire des enregistrements : au moins un audit interne et une revue de direction. Un SMSI sans historique n'est pas certifiable.

**Étape 1.** L'auditeur vérifie que la documentation est complète et cohérente, et que l'organisation est prête. Il examine la politique, l'analyse de risques, la déclaration d'applicabilité, le plan de traitement et les comptes rendus de revue. Il signale les points à corriger avant la suite. Pour une ETI, comptez un ou deux jours.

**Étape 2.** Quelques semaines plus tard, il revient vérifier que les mesures sont réellement en place : entretiens avec les responsables, observation, examen de preuves sur un échantillon. Pour la même ETI, comptez trois à cinq jours.

Les constats se classent en trois catégories. Une **non-conformité majeure** signale une exigence absente ou une défaillance systématique ; elle bloque la certification tant qu'elle n'est pas corrigée. Une **non-conformité mineure** est un écart ponctuel qui appelle un plan d'action. Une **observation** est une piste d'amélioration sans conséquence immédiate. Une surveillance annuelle suit, puis un audit complet au bout de trois ans.

## 44.4 Bien vivre un audit

L'auditeur n'est pas un adversaire, et l'audit n'est pas un examen oral. Quelques habitudes évitent les mauvaises surprises : répondre à la question posée sans élargir, dire « je ne sais pas, je vous mets en relation avec la bonne personne » au lieu d'improviser, montrer le système et non une présentation. Dissimuler un écart connu est la pire stratégie. Un écart identifié par l'organisation, inscrit au registre et assorti d'un plan est traité avec bienveillance ; le même écart découvert par l'auditeur fait douter de tout le reste.

Il faut enfin savoir ce que le certificat ne dit pas. Il atteste qu'un système de management fonctionne sur un périmètre donné. Il ne garantit ni l'absence de vulnérabilité ni l'absence d'incident. Quand un fournisseur en présente un, on demande donc deux pièces de plus : le périmètre exact et la déclaration d'applicabilité.

## 44.5 ISO 27001, clause par clause

La norme compte dix articles. Les trois premiers sont introductifs. Les sept suivants contiennent toutes les exigences, et se lisent comme une suite de questions posées à la direction. L'annexe A, avec ses 93 mesures, vient après : on y pioche selon les risques.

| Clause | La question posée | Ce que l'auditeur regarde |
|---|---|---|
| **4. Contexte** | Qui êtes-vous, qui attend quoi de vous, quel périmètre ? | Parties intéressées, périmètre écrit avec ses interfaces |
| **5. Leadership** | La direction est-elle engagée ? | Politique signée, rôles attribués, entretien avec un dirigeant |
| **6. Planification** | Quels risques, quels objectifs, quels changements ? | Méthode, appréciation des risques, plan de traitement, déclaration d'applicabilité |
| **7. Support** | Avez-vous les moyens ? | Compétences, sensibilisation, maîtrise des documents |
| **8. Fonctionnement** | Faites-vous ce que vous avez prévu ? | Traitement des risques réalisé, prestataires maîtrisés |
| **9. Évaluation** | Comment savez-vous que cela marche ? | Indicateurs, audit interne, revue de direction |
| **10. Amélioration** | Que faites-vous des écarts ? | Non-conformités, analyse des causes, corrections vérifiées |

Une lecture attentive réserve deux surprises. La norme ne parle presque pas de technique dans ses clauses. Et l'essentiel des non-conformités relevées dans une jeune organisation vient des clauses 9 et 10, parce qu'on a installé des mesures sans prouver qu'on les évaluait. Depuis 2024, un amendement demande aussi de déterminer si le changement climatique est un enjeu pertinent. Pour un centre de données exposé aux inondations, la réponse est oui.

## 44.6 Conduire un audit interne

Un audit interne se prépare en une journée, se déroule en deux et se rédige en une. Il commence par un **plan** d'une page : périmètre, critères (les clauses et les mesures vérifiées), personnes rencontrées, horaires.

Sur place, l'auditeur suit un fil plutôt qu'une liste de cases. Il prend un salarié arrivé il y a trois mois et remonte : demande d'accès, validation, droits réels, formation reçue. Il prend un incident clos et vérifie l'analyse des causes. En suivant un cas réel d'un bout à l'autre, il traverse cinq mesures et voit les raccords, là où les processus cassent. Le chapitre 94 explique comment choisir un échantillon.

Un constat bien écrit contient quatre éléments : **l'exigence**, **le fait observé**, **la preuve**, **la conséquence**. Comparons deux rédactions.

- « La gestion des départs est perfectible. » Personne ne sait quoi corriger ni pourquoi.
- « La procédure prévoit la désactivation des comptes sous 24 heures. Sur 25 départs tirés au sort entre janvier et juin, 4 comptes étaient encore actifs le 3 juillet, dont un avec un accès VPN. Un ancien salarié pourrait se connecter à distance. » Le responsable sait quoi faire l'après-midi même.

La réponse distingue ensuite la **correction** (fermer les quatre comptes) et l'**action corrective** (traiter la cause : les ressources humaines n'informaient pas la DSI des fins de contrat d'intérim). On vérifie l'efficacité de la seconde quelques mois plus tard, sur un nouvel échantillon. Sans cette vérification, le même constat revient à l'audit suivant.

## 44.7 Les normes voisines

ISO 27001 appartient à une famille de normes qui partagent la même structure. Une seule revue de direction et un seul programme d'audit peuvent en couvrir plusieurs.

| Norme | Objet | Quand l'envisager |
|---|---|---|
| **ISO 22301** | Management de la continuité d'activité | Les clients exigent une preuve de résilience |
| **ISO/IEC 27701** | Management de la protection des données personnelles | Un sous-traitant veut démontrer son sérieux sur le RGPD |
| **ISO/IEC 42001** | Management de l'intelligence artificielle | On développe ou l'on vend des fonctions d'IA (Ch.34) |
| **ISO/IEC 27017 et 27018** | Mesures propres au cloud et aux données personnelles dans le cloud | Fournisseur de cloud |

ISO/IEC 27701 a changé de nature le 14 octobre 2025. Sa nouvelle édition peut être suivie et certifiée sans ISO 27001, alors que la précédente en était une extension[^c13-27701]. Un certificat de ce type ne vaut pas certification au sens du RGPD : il aide à démontrer une démarche, sans lier la CNIL.

[^c13-27701]: DNV, [Updated version of ISO/IEC 27701 standard released](https://www.dnv.com/news/2025/iso-iec-27701-standard-update-release/), octobre 2025.
