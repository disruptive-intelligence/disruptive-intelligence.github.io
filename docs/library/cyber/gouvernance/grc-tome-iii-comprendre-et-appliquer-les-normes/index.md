---
title: GRC — Tome III, Comprendre et appliquer les normes
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
format: cours
resume: 'Troisième tome : ISO 27001 clause par clause, les 93 mesures d''ISO 27002 expliquées, puis NIST, CIS, PCI DSS, SOC 2, 62443, TISAX, COBIT et les autres.'
revue: '2027-01-02'
---

*ISO 27001, ses 93 mesures, et toutes les autres*

**Tome III du cursus « Gouvernance, risques et conformité (GRC) » — chapitres 38 à 67 • 3 parties • 5 ateliers corrigés**

*ISO 27001 • ISO 27002 • 22301 • 27701 • 42001 • NIST • CIS • SOC 2 • PCI DSS • IEC 62443 • TISAX • SWIFT • COBIT • SecNumCloud*

---

## Avant-propos

> « Nous sommes ISO 27001. » D'accord. Sur quel périmètre, avec quelles exclusions, et depuis quand ?

Une norme est un accord entre des gens qui ont connu les mêmes ennuis. On gagne à la lire comme un recueil d'expérience, et non comme un règlement intérieur.

**La partie VIII** traverse ISO 27001 clause par clause, puis raconte un projet de certification sur douze mois.

**La partie IX** explique les 93 mesures une par une, toujours de la même façon : le but, la preuve, l'erreur fréquente. Elle se consulte plus qu'elle ne se lit d'une traite.

**La partie X** fait le tour des autres référentiels. Un chapitre par famille, pour savoir en dix minutes si elle vous concerne.

Les normes ISO sont protégées et payantes. Ce tome les explique avec d'autres mots et ne les remplace pas. Pour une certification, il faut acheter ISO 27001 et ISO 27002.

*Versions des normes vérifiées le 2 janvier 2027.*

## Fil rouge : Marine et Néoforma

**Marine Vasseur** est la première RSSI de **Néoforma**, éditeur fictif de logiciels médicaux : 1 200 salariés, 200 établissements clients, 3 millions de patients. Le premier jour, elle ne trouve ni politique de sécurité, ni analyse de risques, ni sauvegarde testée. Elle a dix-huit mois et 400 000 euros par an. Son histoire, l'opération **COMPLIANCE**, se suit dans les encadrés. Le récit complet de départ ouvre le [tome I](../grc-tome-i-gouverner-la-securite/index.md), et la conclusion se trouve au chapitre 110.

## Sommaire

- [Partie VIII — ISO 27001, l'essentiel par clauses](01-partie-viii-iso-27001-l-essentiel-par-clauses/index.md)
    - [Chapitre 38 — La famille ISO 27000](01-partie-viii-iso-27001-l-essentiel-par-clauses/01-chapitre-38-la-famille-iso-27000.md)
    - [Chapitre 39 — Clauses 4 et 5 : le contexte et la direction](01-partie-viii-iso-27001-l-essentiel-par-clauses/02-chapitre-39-clauses-4-et-5-le-contexte-et-la-direc.md)
    - [Chapitre 40 — Clause 6 : risques, objectifs, changements](01-partie-viii-iso-27001-l-essentiel-par-clauses/03-chapitre-40-clause-6-risques-objectifs-changements.md)
    - [Atelier 6 — Remonter le fil d'un risque](01-partie-viii-iso-27001-l-essentiel-par-clauses/04-atelier-6-remonter-le-fil-d-un-risque.md)
    - [Chapitre 41 — Clauses 7 et 8 : les moyens et l'exécution](01-partie-viii-iso-27001-l-essentiel-par-clauses/05-chapitre-41-clauses-7-et-8-les-moyens-et-l-executi.md)
    - [Chapitre 42 — Clauses 9 et 10 : mesurer, auditer, corriger](01-partie-viii-iso-27001-l-essentiel-par-clauses/06-chapitre-42-clauses-9-et-10-mesurer-auditer-corrig.md)
    - [Chapitre 43 — Déclaration d'applicabilité et gestion des exceptions](01-partie-viii-iso-27001-l-essentiel-par-clauses/07-chapitre-43-declaration-d-applicabilite-et-gestion.md)
    - [Chapitre 44 — Audits et certification ISO 27001](01-partie-viii-iso-27001-l-essentiel-par-clauses/08-chapitre-44-audits-et-certification-iso-27001.md)
    - [Chapitre 45 — Un projet de certification en douze mois](01-partie-viii-iso-27001-l-essentiel-par-clauses/09-chapitre-45-un-projet-de-certification-en-douze-mo.md)
- [Partie IX — ISO 27002, les 93 mesures expliquées](02-partie-ix-iso-27002-les-93-mesures-expliquees/index.md)
    - [Chapitre 46 — Lire ISO 27002 sans la réciter](02-partie-ix-iso-27002-les-93-mesures-expliquees/01-chapitre-46-lire-iso-27002-sans-la-reciter.md)
    - [Chapitre 47 — Mesures 5.1 à 5.14 : diriger, connaître, classer](02-partie-ix-iso-27002-les-93-mesures-expliquees/02-chapitre-47-mesures-5-1-a-5-14-diriger-connaitre-c.md)
    - [Chapitre 48 — Mesures 5.15 à 5.23 : les accès et les fournisseurs](02-partie-ix-iso-27002-les-93-mesures-expliquees/03-chapitre-48-mesures-5-15-a-5-23-les-acces-et-les-f.md)
    - [Atelier 7 — La revue des accès qui n'a rien retiré](02-partie-ix-iso-27002-les-93-mesures-expliquees/04-atelier-7-la-revue-des-acces-qui-n-a-rien-retire.md)
    - [Chapitre 49 — Mesures 5.24 à 5.37 : incidents, continuité, obligations](02-partie-ix-iso-27002-les-93-mesures-expliquees/05-chapitre-49-mesures-5-24-a-5-37-incidents-continui.md)
    - [Chapitre 50 — Mesures 6.1 à 6.8 : les personnes](02-partie-ix-iso-27002-les-93-mesures-expliquees/06-chapitre-50-mesures-6-1-a-6-8-les-personnes.md)
    - [Chapitre 51 — Mesures 7.1 à 7.14 : les lieux et le matériel](02-partie-ix-iso-27002-les-93-mesures-expliquees/07-chapitre-51-mesures-7-1-a-7-14-les-lieux-et-le-mat.md)
    - [Chapitre 52 — Mesures 8.1 à 8.12](02-partie-ix-iso-27002-les-93-mesures-expliquees/08-chapitre-52-mesures-8-1-a-8-12.md)
    - [Chapitre 53 — Mesures 8.13 à 8.24](02-partie-ix-iso-27002-les-93-mesures-expliquees/09-chapitre-53-mesures-8-13-a-8-24.md)
    - [Chapitre 54 — Mesures 8.25 à 8.34 : développer, tester, changer](02-partie-ix-iso-27002-les-93-mesures-expliquees/10-chapitre-54-mesures-8-25-a-8-34-developper-tester.md)
    - [Atelier 8 — Choisir vingt mesures pour une petite structure](02-partie-ix-iso-27002-les-93-mesures-expliquees/11-atelier-8-choisir-vingt-mesures-pour-une-petite-st.md)
- [Partie X — Les autres normes et référentiels](03-partie-x-les-autres-normes-et-referentiels/index.md)
    - [Chapitre 55 — ISO 22301 : la continuité d'activité](03-partie-x-les-autres-normes-et-referentiels/01-chapitre-55-iso-22301-la-continuite-d-activite.md)
    - [Chapitre 56 — ISO 27701 : la protection des données personnelles](03-partie-x-les-autres-normes-et-referentiels/02-chapitre-56-iso-27701-la-protection-des-donnees-pe.md)
    - [Chapitre 57 — ISO 42001 et EN 18286 : l'intelligence artificielle](03-partie-x-les-autres-normes-et-referentiels/03-chapitre-57-iso-42001-et-en-18286-l-intelligence-a.md)
    - [Chapitre 58 — Les guides ISO par sujet](03-partie-x-les-autres-normes-et-referentiels/04-chapitre-58-les-guides-iso-par-sujet.md)
    - [Chapitre 59 — NIST CSF 2.0, SP 800-53 et SP 800-171](03-partie-x-les-autres-normes-et-referentiels/05-chapitre-59-nist-csf-2-0-sp-800-53-et-sp-800-171.md)
    - [Chapitre 60 — CIS Controls : commencer par le plus utile](03-partie-x-les-autres-normes-et-referentiels/06-chapitre-60-cis-controls-commencer-par-le-plus-uti.md)
    - [Chapitre 61 — SOC 2 et les rapports d'assurance](03-partie-x-les-autres-normes-et-referentiels/07-chapitre-61-soc-2-et-les-rapports-d-assurance.md)
    - [Atelier 9 — Un rapport, un certificat et une décision](03-partie-x-les-autres-normes-et-referentiels/08-atelier-9-un-rapport-un-certificat-et-une-decision.md)
    - [Chapitre 62 — PCI DSS : les cartes bancaires](03-partie-x-les-autres-normes-et-referentiels/09-chapitre-62-pci-dss-les-cartes-bancaires.md)
    - [Chapitre 63 — IEC 62443 : les systèmes industriels](03-partie-x-les-autres-normes-et-referentiels/10-chapitre-63-iec-62443-les-systemes-industriels.md)
    - [Chapitre 64 — TISAX, SWIFT et les exigences de filière](03-partie-x-les-autres-normes-et-referentiels/11-chapitre-64-tisax-swift-et-les-exigences-de-filier.md)
    - [Chapitre 65 — COBIT et ITIL](03-partie-x-les-autres-normes-et-referentiels/12-chapitre-65-cobit-et-itil.md)
    - [Chapitre 66 — Certifier un produit ou un service](03-partie-x-les-autres-normes-et-referentiels/13-chapitre-66-certifier-un-produit-ou-un-service.md)
    - [Chapitre 67 — Un seul système pour plusieurs normes](03-partie-x-les-autres-normes-et-referentiels/14-chapitre-67-un-seul-systeme-pour-plusieurs-normes.md)
    - [Atelier 10 — Quatre demandes, un seul plan](03-partie-x-les-autres-normes-et-referentiels/15-atelier-10-quatre-demandes-un-seul-plan.md)
