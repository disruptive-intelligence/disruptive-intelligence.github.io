---
title: OSINT — synthèse
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
format: synthese
revue: '2027-01-02'
---

*Investiguer • Collecter • Analyser • Documenter*

**Synthèse — 30 chapitres • 7 parties • 7 annexes**

*Investigation numérique • SOCMINT • GEOINT • IMINT • DARKINT • FININT • Crypto • Vérification • Rapport*

---

## Fil rouge : Opération MIRAGE

> **Contexte narratif : ce fil rouge traverse les 25 premiers chapitres et se conclut au Ch.26.** Le cours complet le développe en 21 épisodes ; cette fiche en garde l'essentiel. Personnes et sociétés sont fictives.
>
> Un cabinet d'avocats parisien, **Legrand & Associés**, mandate une investigation OSINT sur **Marc Delaunay**, né en 1976, directeur financier **salarié** de **TechnoVert SAS** (recyclage industriel, 450 personnes, CA 85 M€). Le client est un actionnaire minoritaire (12 %). Il soupçonne un détournement de fonds vers des structures offshore, un blanchiment en crypto-actifs et une campagne de désinformation contre un lanceur d'alerte, **Antoine Berthier**.
>
> Sélecteurs initiaux fournis par le client : nom complet (Marc Delaunay), poste (DAF TechnoVert SAS), email professionnel (m.delaunay@technovert.fr).

---

## Sommaire

- [Partie I — Fondations et posture de l'investigateur](01-partie-i-fondations-et-posture-de-l-investigateur.md)
    - [Chapitre 1 — L'OSINT](01-partie-i-fondations-et-posture-de-l-investigateur.md#chapitre-1-losint)
    - [Chapitre 2 — Cadre juridique et éthique](01-partie-i-fondations-et-posture-de-l-investigateur.md#chapitre-2-cadre-juridique-et-ethique)
    - [Chapitre 3 — OPSEC : sécurité opérationnelle de l'investigateur](01-partie-i-fondations-et-posture-de-l-investigateur.md#chapitre-3-opsec-securite-operationnelle-de-linvestigateur)
    - [Chapitre 4 — Méthodologie, outillage et gestion de l'investigation](01-partie-i-fondations-et-posture-de-l-investigateur.md#chapitre-4-methodologie-outillage-et-gestion-de-linvestigation)
- [Partie II — Investigation sur les personnes et les réseaux sociaux](02-partie-ii-investigation-sur-les-personnes-et-les-r.md)
    - [Chapitre 5 — Moteurs de recherche et Google Dorking](02-partie-ii-investigation-sur-les-personnes-et-les-r.md#chapitre-5-moteurs-de-recherche-et-google-dorking)
    - [Chapitre 6 — Investigation sur les personnes](02-partie-ii-investigation-sur-les-personnes-et-les-r.md#chapitre-6-investigation-sur-les-personnes)
    - [Chapitre 7 — SOCMINT : investigation sur les réseaux sociaux](02-partie-ii-investigation-sur-les-personnes-et-les-r.md#chapitre-7-socmint-investigation-sur-les-reseaux-sociaux)
    - [Chapitre 8 — Telegram : investigation en profondeur](02-partie-ii-investigation-sur-les-personnes-et-les-r.md#chapitre-8-telegram-investigation-en-profondeur)
- [Partie III — Sources techniques, données exposées et dark web](03-partie-iii-sources-techniques-donnees-exposees-et.md)
    - [Chapitre 9 — Investigation corporate et structures juridiques](03-partie-iii-sources-techniques-donnees-exposees-et.md#chapitre-9-investigation-corporate-et-structures-juridiques)
    - [Chapitre 10 — Investigation sur les domaines, DNS et infrastructure](03-partie-iii-sources-techniques-donnees-exposees-et.md#chapitre-10-investigation-sur-les-domaines-dns-et-infrastructure)
    - [Chapitre 11 — Breaches, leaks et exploitation de données fuitées](03-partie-iii-sources-techniques-donnees-exposees-et.md#chapitre-11-breaches-leaks-et-exploitation-de-donnees-fuitees)
    - [Chapitre 12 — Dark Web et DARKINT](03-partie-iii-sources-techniques-donnees-exposees-et.md#chapitre-12-dark-web-et-darkint)
- [Partie IV — IMINT, GEOINT et vérification visuelle](04-partie-iv-imint-geoint-et-verification-visuelle.md)
    - [Chapitre 13 — IMINT : analyse d'images et recherche inversée](04-partie-iv-imint-geoint-et-verification-visuelle.md#chapitre-13-imint-analyse-dimages-et-recherche-inversee)
    - [Chapitre 14 — Contenus AI-generated et deepfakes](04-partie-iv-imint-geoint-et-verification-visuelle.md#chapitre-14-contenus-ai-generated-et-deepfakes)
    - [Chapitre 15 — GEOINT](04-partie-iv-imint-geoint-et-verification-visuelle.md#chapitre-15-geoint)
- [Partie V — Crypto, finance, CTI et analyse](05-partie-v-crypto-finance-cti-et-analyse.md)
    - [Chapitre 16 — Crypto-actifs et blockchain OSINT](05-partie-v-crypto-finance-cti-et-analyse.md#chapitre-16-crypto-actifs-et-blockchain-osint)
    - [Chapitre 17 — OSINT financier, corporate avancé et compliance](05-partie-v-crypto-finance-cti-et-analyse.md#chapitre-17-osint-financier-corporate-avance-et-compliance)
    - [Chapitre 18 — OSINT et cybersécurité : Threat Intelligence](05-partie-v-crypto-finance-cti-et-analyse.md#chapitre-18-osint-et-cybersecurite-threat-intelligence)
    - [Chapitre 19 — Restrictions de plateformes, techniques avancées et automatisation](05-partie-v-crypto-finance-cti-et-analyse.md#chapitre-19-restrictions-de-plateformes-techniques-avancees-et-automatisation)
    - [Chapitre 20 — Analyse, vérification et production de renseignement](05-partie-v-crypto-finance-cti-et-analyse.md#chapitre-20-analyse-verification-et-production-de-renseignement)
- [Partie VI — Du renseignement à l'action](06-partie-vi-du-renseignement-a-l-action.md)
    - [Chapitre 21 — Rédaction du rapport d'investigation OSINT](06-partie-vi-du-renseignement-a-l-action.md#chapitre-21-redaction-du-rapport-dinvestigation-osint)
    - [Chapitre 22 — OSINT et investigation judiciaire](06-partie-vi-du-renseignement-a-l-action.md#chapitre-22-osint-et-investigation-judiciaire)
    - [Chapitre 23 — Veille opérationnelle et monitoring continu](06-partie-vi-du-renseignement-a-l-action.md#chapitre-23-veille-operationnelle-et-monitoring-continu)
    - [Chapitre 24 — Désinformation, influence et fact-checking](06-partie-vi-du-renseignement-a-l-action.md#chapitre-24-desinformation-influence-et-fact-checking)
    - [Chapitre 25 — Adapter la méthodologie OSINT aux contextes spécialisés](06-partie-vi-du-renseignement-a-l-action.md#chapitre-25-adapter-la-methodologie-osint-aux-contextes-specialises)
- [Partie VII — Cas de synthèse et référence](07-partie-vii-cas-de-synthese-et-reference.md)
    - [Chapitre 26 — Cas complet : synthèse Opération MIRAGE](07-partie-vii-cas-de-synthese-et-reference.md#chapitre-26-cas-complet-synthese-operation-mirage)
    - [Chapitre 27 — Cas complet : investigation GEOINT](07-partie-vii-cas-de-synthese-et-reference.md#chapitre-27-cas-complet-investigation-geoint)
    - [Chapitre 28 — Cas complet : dé-anonymisation d'un compte pseudonyme](07-partie-vii-cas-de-synthese-et-reference.md#chapitre-28-cas-complet-de-anonymisation-dun-compte-pseudonyme)
    - [Chapitre 29 — Cas complet : vérification d'une campagne de désinformation](07-partie-vii-cas-de-synthese-et-reference.md#chapitre-29-cas-complet-verification-dune-campagne-de-desinformation)
    - [Chapitre 30 — Exercice : un dossier en quatre remises](07-partie-vii-cas-de-synthese-et-reference.md#chapitre-30-exercice-un-dossier-en-quatre-remises)
- [Annexes](08-annexes.md)
    - [Annexe A — Glossaire OSINT](08-annexes.md#annexe-a-glossaire-osint)
    - [Annexe B — Cheat sheets par plateforme](08-annexes.md#annexe-b-cheat-sheets-par-plateforme)
    - [Annexe C — Outils OSINT : référence à date (2025-2026)](08-annexes.md#annexe-c-outils-osint-reference-a-date-2025-2026)
    - [Annexe D — Templates d'investigation](08-annexes.md#annexe-d-templates-dinvestigation)
    - [Annexe E — Workflow d'enquête en 10 étapes](08-annexes.md#annexe-e-workflow-denquete-en-10-etapes)
    - [Annexe F — Mapping de la bibliothèque](08-annexes.md#annexe-f-mapping-de-la-bibliotheque)
    - [Annexe G — Ressources, formations et lab](08-annexes.md#annexe-g-ressources-formations-et-lab)
