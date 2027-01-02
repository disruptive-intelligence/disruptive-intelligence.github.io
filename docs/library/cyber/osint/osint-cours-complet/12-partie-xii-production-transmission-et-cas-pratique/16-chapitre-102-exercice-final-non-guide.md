---
title: Chapitre 102 — Exercice final non guidé
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XII — Production, transmission et cas pratiques
  - index.md
---

## 102.1 Présentation de l'exercice

Cet exercice **non guidé** est conçu comme un test de synthèse complet du master OSINT. L'apprenant le conduit en autonomie, avant consultation du corrigé (Ch.103).

**Scénario fictif.** Un cabinet d'avocats vous mandate (cabinet « Marchand & Partenaires », spécialisé en contentieux corporate) pour conduire une enquête OSINT préalable à un audit comptable. La cible est **Solène Faure**, directrice générale d'une société française « VenturaTech SAS » (PME dans la transition énergétique, CA 18 M€, 65 employés).

Les soupçons portés par un actionnaire minoritaire qui mandate le cabinet :

1. Mme Faure aurait organisé des conventions réglementées avec une société de conseil « Lumière Stratégie » dont elle serait elle-même bénéficiaire indirecte.
2. Cette société de conseil aurait été créée à Luxembourg pour bénéficier d'un régime fiscal favorable, mais pourrait être en réalité un véhicule de détournement.
3. Plusieurs communiqués positifs récents sur VenturaTech sembleraient avoir été amplifiés artificiellement sur réseaux sociaux.
4. Le compagnon de Mme Faure (M. Vidal) aurait pu utiliser des informations privilégiées pour des opérations boursières (VenturaTech non cotée mais détient participation dans société cotée).

## 102.2 Mandat formel

Cabinet **Marchand & Partenaires** mandate l'analyste pour :

- **Périmètre.** Investigation OSINT sur Solène Faure (DG VenturaTech), VenturaTech SAS, Lumière Stratégie (Luxembourg), et M. Pierre Vidal (compagnon). Sources ouvertes exclusivement.
- **Durée.** 3 semaines.
- **Livrable.** Rapport complet + fiches entités + recommandations actionnables.
- **Cadre.** Préparation procédure civile (action sociétaire) avec saisine éventuelle PNF si éléments le justifient.
- **TLP.** AMBER+STRICT.

## 102.3 Tâche pour l'apprenant

**Formuler.**

- 5 questions de renseignement (IR) couvrant les 4 soupçons.
- Inventaire de sources prioritaires par IR.
- Plan de collecte sur 3 semaines.
- Identification des risques juridiques et éthiques.
- Configuration OPSEC initiale.

**Conduire mentalement / par écrit.**

- Pour chaque IR, identification des outils et méthodes mobilisés.
- Critères de cotation : qu'est-ce qui ferait passer cette source de C à B ? La cote se donne une fois la pièce lue.
- Identification des limites et zones d'ombre.
- Préparation des escalades possibles (cours spécialisés).

**Produire.**

- Structure du rapport final.
- Executive summary anticipé (BLUF).
- Plan des annexes.

## 102.4 Aide minimale

L'exercice est **non guidé**. Cependant, quelques jalons sont fournis pour cadrage :

- L'enquête doit articuler les chapitres précédents (cadrage Ch.12, sources Ch.13, méthodologie Ch.18, identité Ch.26, SOCMINT Ch.31-35, sociétés Ch.36-38, infrastructure Ch.39-41, breaches Ch.42-43, deepfakes / désinfo Ch.53-59 et 76, FININT Ch.70-71, raisonnement Ch.79-86, production Ch.87-92).
- Le candidat doit utiliser le vocabulaire Admiralty + WEP systématiquement.
- Le candidat doit identifier explicitement les points d'escalade vers les cours [FININT — investigation financière](../../finint-investigation-financiere/index.md) et [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md) (si applicable).

## Les pièces du dossier

Une fois votre plan écrit, travaillez sur ces pièces fictives. Lisez les quatre premières et rédigez un résumé provisoire. Ouvrez ensuite V05 et V06, qui arrivent **après** la livraison de ce résumé.

| Pièce | Source | Contenu |
|---|---|---|
| V01 | Registre luxembourgeois, statuts de 2023 | Lumière Stratégie Sàrl : Pierre Vidal 60 %, Hugo Lenoir 40 %. Gérant : Hugo Lenoir |
| V02 | Rapport spécial du commissaire aux comptes, exercice 2025, remis par le client | Convention de conseil avec Lumière Stratégie, autorisée par le conseil le 14 février 2025. Solène Faure n'a pas pris part au vote. Montant facturé : 96 k€ |
| V03 | X, mars 2025 | Onze comptes reprennent le même communiqué en deux minutes. Trois appartiennent à l'agence de presse de VenturaTech |
| V04 | Presse locale, mai 2025 | « La directrice verse 96 k€ à la société de son compagnon » |

??? note "Pièces reçues après le résumé provisoire"

    | Pièce | Source | Contenu |
    |---|---|---|
    | V05 | Registre luxembourgeois, acte déposé en juillet 2024 | Pierre Vidal a cédé ses 60 % à Hugo Lenoir le 30 juin 2024 |
    | V06 | Annexe des comptes 2025 | Transactions avec Lumière Stratégie : 76 k€, après un avoir de 20 k€ |

Rendez alors une version corrigée, la liste des paragraphes et des schémas touchés, et le message envoyé à ceux qui avaient reçu la première.

## 102.5 Critères d'évaluation

L'évaluation porte sur :

**Cadrage (15 %).**

- IR formulées correctement (précises, vérifiables, couvrant le périmètre).
- Bornes explicites.
- OPSEC adaptée.

**Méthodologie (25 %).**

- Outils et sources pertinents par IR.
- Plan de collecte réaliste.
- Anticipation des limites.

**Cotation (15 %).**

- Application Admiralty / WEP.
- Discipline (pas de surenchère, pas de timidité).

**Anti-biais (15 %).**

- ACH sur IR principales.
- Identification des biais.
- Devil's advocate.

**Production (20 %).**

- Structure du rapport.
- Executive summary calibré.
- Recommandations actionnables.

**Éthique (10 %).**

- Respect des bornes.
- Posture défensive.
- Signalements éventuels (lanceur d'alerte ?).

## 102.6 Recommandations pratiques

**Avant de commencer.**

- Prenez 1 heure pour structurer le cadrage.
- Identifiez les pivots probables avant de plonger dans la collecte mentale.
- Soyez réaliste sur les durées (3 semaines).

**Pendant.**

- Conservez un journal de votre raisonnement.
- Hiérarchisez les priorités (les 4 soupçons ne sont pas équivalents).
- Identifiez tôt les escalades probables.

**Après.**

- Comparez avec le corrigé (Ch.103).
- Identifiez les écarts et les leçons.

## 102.7 Conditions de réalisation

L'exercice peut être conduit :

- **En totalité « papier »** : raisonnement écrit sans outils.
- **Avec outils mais sans cible réelle** : structuration d'un plan d'enquête avec les outils, sans investiguer une vraie personne (l'exercice est fictif).
- **En atelier collectif** : équipe d'apprenants discute et compare.

**Durée recommandée.** 4-6 heures pour cadrage et plan, sans aller jusqu'à exécution complète.

## 102.8 Synthèse

Cet exercice met l'apprenant face à la **complexité réelle** d'une enquête OSINT multi-dimensionnelle. Il oblige à mobiliser **simultanément** ce qui a été appris au fil du cours. Le corrigé qui suit (Ch.103) propose une lecture détaillée des choix attendus.

-----
