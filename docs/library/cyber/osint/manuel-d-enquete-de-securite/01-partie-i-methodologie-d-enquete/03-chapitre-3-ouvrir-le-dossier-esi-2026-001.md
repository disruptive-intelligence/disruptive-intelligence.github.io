---
title: Chapitre 3 — Ouvrir le dossier ESI-2026-001
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie I — Méthodologie d'enquête
  - index.md
---

La méthode va maintenant s'incarner dans une affaire. Nous la suivrons jusqu'au chapitre 24. L'entreprise, les personnes, les écoles, les sociétés et les documents sont inventés.

## 3.1 La situation

**Orvane Défense** emploie neuf cents personnes et conçoit des systèmes de surveillance maritime. Elle cherche une personne pour diriger l'ingénierie des systèmes. Le poste donne accès à des informations techniques sensibles et participe au **choix des sous-traitants**.

Le candidat retenu s'appelle **Alexandre Martin**. Il est ingénieur systèmes et travaille dans une société fictive, Arcadine Systèmes. La procédure d'habilitation relève de l'État et suit son cours séparément. De son côté, Orvane doit vérifier les éléments qui lui appartiennent : l'exactitude du parcours, les intérêts susceptibles d'interférer avec le poste, l'exposition publique d'informations professionnelles.

**Bruno Tessier**, responsable de la sûreté, commande le travail. **Salomé Kerdoncuff**, analyste, le réalise. **Ilan Morvan**, délégué à la protection des données, le contrôle. **Claire Vauquelin**, directrice des ressources humaines, prendra la décision. Quatre rôles, quatre personnes. Salomé n'a jamais travaillé avec Alexandre Martin et l'écrit.

## 3.2 Phase 1 : le cadrage

> **Mandat ESI-2026-001 — 12 janvier 2026**
>
> **Finalité.** Éclairer la décision de confier à M. Alexandre Martin le poste de responsable de l'ingénierie des systèmes, à compter du 1er avril 2026.
>
> **Questions.** 1. Le diplôme et les fonctions déclarés sont-ils exacts ? 2. Quels mandats et participations sont en rapport avec le poste ? 3. Ces intérêts créent-ils un conflit avec le choix des sous-traitants ? 4. Des informations professionnelles sensibles sont-elles inutilement accessibles au public ? 5. La personne a-t-elle connu des sollicitations inhabituelles liées à son activité ? 6. Quelles mesures permettraient de maîtriser les risques constatés ?
>
> **Sources autorisées.** Documents remis par la personne ; confirmations d'employeurs et d'école, après information ; registres d'entreprises ; annonces légales et marchés publics ; publications scientifiques et professionnelles ; profil professionnel ; entretien.
>
> **Exclusions.** Comptes personnels, santé, opinions, religion, patrimoine privé, vie des proches. Toute situation familiale déclarée est examinée uniquement sous l'angle du conflit d'intérêts.
>
> **Arrêt.** Le 20 février 2026, ou plus tôt si les six questions ont reçu une réponse ou une limite explicite. Suspension et retour au commanditaire en cas d'élément grave étranger au mandat.
>
> **Données.** Intérêt légitime, balance documentée. Destinataires : les quatre personnes citées. Destruction des notes de travail un mois après la décision ; conservation du rapport selon la durée fixée au registre.

La cinquième question est formulée avec soin. On ne demande pas « avez-vous été approché par une puissance étrangère ? ». On demande s'il y a eu des sollicitations inhabituelles, ce qui permet à une personne honnête de répondre sans se sentir accusée.

## 3.3 Informer la personne

Le 13 janvier, Alexandre Martin reçoit une lettre simple. Elle explique pourquoi une vérification a lieu, ce qui sera examiné, ce qui ne le sera pas, qui lira le résultat, combien de temps les données seront gardées et comment exercer ses droits. Elle annonce un entretien. Elle précise que d'éventuelles divergences lui seront soumises **avant** toute conclusion.

Cette transparence a un effet mesurable sur la qualité du travail. Une personne informée apporte des documents, explique les dates étranges et signale d'elle-même une situation délicate. Une personne qui découvre une enquête secrète se ferme. On perd alors la meilleure source du dossier : celle qui connaît le mieux son propre parcours.

## 3.4 Les pièces de départ

Le 14 janvier, le candidat remet un curriculum vitæ détaillé et une copie de son diplôme. Le 20, il remet une déclaration d'intérêts. Salomé crée un numéro pour chaque pièce dès son arrivée.

| Référence | Pièce | Origine | Reçue le |
|---|---|---|---|
| DOC-001 | Parcours déclaré | Candidat | 14 janvier |
| DOC-002 | Copie du diplôme | Candidat | 14 janvier |
| DOC-010 | Déclaration d'intérêts | Candidat | 20 janvier |

Les numéros intermédiaires sont réservés aux confirmations demandées. On ne renumérote jamais un dossier en cours de route. Un numéro sauté s'explique d'une ligne. Un numéro réattribué détruit la confiance.

Que déclare le candidat ? Un diplôme d'ingénieur obtenu en 2015. Un premier emploi chez Dorsale Études, d'octobre 2015 à août 2016. Un deuxième chez Bastelle Ingénierie, de 2016 à 2020. Un troisième chez Arcadine Systèmes depuis 2020, avec une fonction de « directeur des essais depuis 2021 ». La présidence d'une petite société, Cobaltine Conseil, « terminée en 2023 ». Une participation de 8 % dans Estuaire Capteurs. Il signale enfin que son conjoint est responsable commercial dans une entreprise de maintenance navale, Fennel Maintenance, susceptible de répondre à des consultations d'Orvane.

Cette dernière information n'a pas été cherchée. Elle a été **donnée**, parce que le formulaire posait une question neutre et expliquait pourquoi.

## 3.5 Les catégories de données

Salomé remplit un petit tableau avant toute recherche.

| Catégorie | Nécessaire ? | Pourquoi |
|---|---|---|
| Diplôme, emplois, fonctions, dates | Oui | Question 1 |
| Mandats et participations professionnels | Oui | Questions 2 et 3 |
| Mois et année de naissance | Oui, de façon limitée | Écarter les homonymes dans les registres |
| Adresse personnelle | Non | Aucune question ne l'exige |
| Identité du conjoint | Non | Son employeur et sa fonction suffisent |
| Revenus, crédits | Non | Hors du mandat |
| Photographies | Non | Aucune utilité |

Les lignes « non » sont les plus utiles. Elles donnent à l'analyste une raison de refermer une page sans la copier.

## 3.6 Exercice

**Mission.** Un hôpital fictif confie à une prestataire l'administration de sa pharmacie automatisée. Rédigez les questions, les exclusions et deux critères d'arrêt d'un mandat de vérification.

**Éléments de corrigé.** Questions possibles : les qualifications requises sont-elles détenues ? La prestataire a-t-elle un intérêt dans un fournisseur de médicaments ou d'équipements ? A-t-elle exercé des fonctions comparables aux dates indiquées ? Quels accès sont réellement nécessaires ? Exclusions : santé, vie familiale, opinions, situation financière personnelle. Critères d'arrêt : une réponse ou une limite pour chaque question ; dix jours ouvrés au plus. Une bonne copie remarque que la quatrième question ne porte pas sur la personne. Réduire un accès protège souvent mieux qu'une enquête plus longue.
