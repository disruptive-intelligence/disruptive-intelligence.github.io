---
title: Chapitre 13 — Audits et certification ISO 27001
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie III — Conformité réglementaire
  - index.md
---

## 13.1 Types d'audits

L'**audit interne** est une vérification conduite par l'organisation elle-même. ISO 27001 l'exige à intervalles planifiés ; la pratique est de couvrir tout le périmètre sur le cycle de trois ans, avec au moins un audit par an. L'auditeur doit être impartial : il n'audite pas son propre travail. Dans une petite équipe, on échange avec une autre entreprise ou l'on fait appel à un consultant.

L'**audit de certification** est mené par un organisme extérieur accrédité, en deux étapes. L'**audit réglementaire** est celui d'une autorité, comme la CNIL ou l'ANSSI, qui vérifie le respect de la loi. L'**audit client** prend la forme d'un questionnaire ou d'une visite, prévue par le contrat ; il est de plus en plus fréquent dans les appels d'offres.

L'**audit technique** complète les précédents : test d'intrusion, audit de configuration, d'architecture ou de code. La distinction avec un audit organisationnel est importante. L'audit organisationnel vérifie que la règle existe et qu'elle est suivie. L'audit technique vérifie qu'elle résiste. Les deux sont nécessaires, car une procédure peut être parfaitement suivie et parfaitement inefficace.

## 13.2 Dire vs prouver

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

## 13.3 La certification ISO 27001 pas à pas

**Avant.** On définit le périmètre, on conduit l'analyse de risques, on rédige la déclaration d'applicabilité, on met en œuvre les mesures, puis on fait vivre le système assez longtemps pour produire des enregistrements : au moins un audit interne et une revue de direction. Un SMSI sans historique n'est pas certifiable.

**Étape 1.** L'auditeur vérifie que la documentation est complète et cohérente, et que l'organisation est prête. Il examine la politique, l'analyse de risques, la déclaration d'applicabilité, le plan de traitement et les comptes rendus de revue. Il signale les points à corriger avant la suite. Pour une ETI, comptez un ou deux jours.

**Étape 2.** Quelques semaines plus tard, il revient vérifier que les mesures sont réellement en place : entretiens avec les responsables, observation, examen de preuves sur un échantillon. Pour la même ETI, comptez trois à cinq jours.

Les constats se classent en trois catégories. Une **non-conformité majeure** signale une exigence absente ou une défaillance systématique ; elle bloque la certification tant qu'elle n'est pas corrigée. Une **non-conformité mineure** est un écart ponctuel qui appelle un plan d'action. Une **observation** est une piste d'amélioration sans conséquence immédiate. Une surveillance annuelle suit, puis un audit complet au bout de trois ans.

## 13.4 Bien vivre un audit

L'auditeur n'est pas un adversaire, et l'audit n'est pas un examen oral. Quelques habitudes évitent les mauvaises surprises : répondre à la question posée sans élargir, dire « je ne sais pas, je vous mets en relation avec la bonne personne » au lieu d'improviser, montrer le système et non une présentation. Dissimuler un écart connu est la pire stratégie. Un écart identifié par l'organisation, inscrit au registre et assorti d'un plan est traité avec bienveillance ; le même écart découvert par l'auditeur fait douter de tout le reste.

Il faut enfin savoir ce que le certificat ne dit pas. Il atteste qu'un système de management fonctionne sur un périmètre donné. Il ne garantit ni l'absence de vulnérabilité ni l'absence d'incident. Quand un fournisseur en présente un, on demande donc deux pièces de plus : le périmètre exact et la déclaration d'applicabilité.

---
