---
title: Chapitre 59 — NIST CSF 2.0, SP 800-53 et SP 800-171
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Le **NIST** est l'institut américain des normes et de la technologie. Ses documents sont gratuits, clairs et traduits dans beaucoup d'outils. Une entreprise européenne n'y est pas soumise. Elle a pourtant de bonnes raisons de les connaître.

## 59.1 Le CSF, un langage pour parler à tout le monde

Le **Cybersecurity Framework** tient en six verbes. Sa version 2.0, de février 2024, a ajouté le premier[^c59-csf].

| Fonction | La question | Exemple |
|---|---|---|
| **Gouverner** | Qui décide, selon quelle stratégie ? | Un budget arbitré sur un risque |
| **Identifier** | Qu'avons-nous, et que peut-il arriver ? | Inventaire, analyse de risques |
| **Protéger** | Comment l'éviter ? | Accès, formation, chiffrement |
| **Détecter** | Comment le voir ? | Surveillance, alertes |
| **Répondre** | Que faire tout de suite ? | Confinement, communication |
| **Rétablir** | Comment revenir ? | Restauration, retour d'expérience |

Chaque fonction se divise en catégories, puis en résultats attendus. Le document dit **quoi** atteindre, jamais avec quel outil. C'est sa force devant un comité de direction. Six mots suffisent à montrer où l'entreprise est forte et où elle est nue.

## 59.2 Profils et niveaux

Un **profil** décrit les résultats visés. On dessine le profil actuel, puis le profil cible, et l'écart devient un plan. Les **niveaux**, de 1 à 4, qualifient la rigueur avec laquelle on gère le risque : partiel, informé, reproductible, adaptatif. Le niveau 4 n'est pas un idéal pour tous. Une petite entreprise peut viser 2 et s'y tenir, en toute connaissance de cause.

Chez Néoforma, le profil tient sur une page. Protéger est à moitié rempli, Détecter est presque vide, Gouverner n'existe pas. Le directeur général comprend en trente secondes ce que deux audits n'avaient pas réussi à dire.

## 59.3 SP 800-53, le grand catalogue

Le **SP 800-53** contient plus de mille mesures et améliorations, rangées en vingt familles. Il s'impose aux administrations fédérales américaines. Sa révision 5 a reçu une mise à jour en août 2025, numérotée 5.2.0, consacrée notamment aux correctifs et aux mises à jour logicielles[^c59-53].

On ne l'applique pas en bloc. On l'ouvre comme un dictionnaire, quand ISO 27002 reste trop vague. Il précise, par exemple, ce qu'un journal doit contenir, champ par champ. Un document voisin, le SP 800-53A, explique comment vérifier chaque mesure. Il rend de grands services à un auditeur interne débutant.

## 59.4 SP 800-171 et CMMC, pour les fournisseurs de la défense américaine

Le **SP 800-171** liste les exigences que doivent respecter les entreprises privées qui manipulent des informations fédérales sensibles mais non classifiées. Sa révision 3 date de mai 2024.

Le ministère américain de la Défense a bâti dessus un programme de vérification, le **CMMC**, à trois niveaux. Une première phase, fondée surtout sur l'auto-évaluation, a commencé le 10 novembre 2025. La deuxième, qui devait rendre obligatoire la certification par un tiers à partir du 10 novembre 2026, a été **suspendue** le 13 juillet 2026, le temps d'un réexamen[^c59-cmmc]. Les obligations de protection inscrites dans les contrats, elles, n'ont pas disparu.

Un sous-traitant français de l'aéronautique peut recevoir ces clauses par son client. Avant de signer, il doit savoir quelle révision est visée, quelles informations sont concernées, et si elles peuvent légalement être traitées hors des États-Unis.

## 59.5 Et le reste de la bibliothèque du NIST

Trois autres documents reviennent souvent : le SP 800-30 sur l'appréciation des risques, le SP 800-61 sur la réponse aux incidents, et le SP 800-207 sur l'architecture *zero trust*. Tous sont téléchargeables sans inscription. C'est une excellente école pour lire l'anglais technique du métier.

[^c59-csf]: NIST, [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), février 2024.
[^c59-53]: NIST, [Revision to SP 800-53 Controls, Release 5.2.0](https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls), août 2025.
[^c59-cmmc]: Département américain de la Défense, [About CMMC](https://dodcio.defense.gov/CMMC/About/), consulté le 2 janvier 2027.
