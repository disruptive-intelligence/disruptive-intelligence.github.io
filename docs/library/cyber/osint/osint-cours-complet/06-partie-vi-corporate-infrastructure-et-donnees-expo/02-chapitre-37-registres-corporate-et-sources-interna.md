---
title: Chapitre 37 — Registres corporate et sources internationales
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VI — Corporate, infrastructure et données exposées
  - index.md
---

## 37.1 Tour d'horizon

Ce chapitre détaille les **registres officiels** et **sources internationales** par juridiction, en se concentrant sur ceux qui sont accessibles en source ouverte gratuite ou semi-gratuite.

## 37.2 France — l'écosystème complet

**Pappers** (pappers.fr). Interface publique gratuite (limitée) et payante. Combine RNE, comptes annuels, BODACC et marques. C'est le point d'entrée le plus pratique pour la France. L'**Annuaire des entreprises** (annuaire-entreprises.data.gouv.fr), service public gratuit, permet de vérifier à la source.

**Infogreffe** (infogreffe.fr). Registre officiel des greffes. Fiche d'identité gratuite ; extrait Kbis et actes payants. Les mêmes actes sont souvent gratuits sur le site de l'INPI.

**RNE — Registre National des Entreprises.** Depuis 2023, registre unifié qui remplace le répertoire des métiers et le registre des actifs agricoles. Le **RCS**, lui, subsiste, tenu par les greffes. Statuts, actes et comptes déposés se téléchargent gratuitement sur data.inpi.fr.

**Adresses personnelles.** Depuis 2025, un dirigeant peut demander que son adresse personnelle soit masquée au registre. Une adresse absente n'est donc pas une anomalie, et une adresse trouvée dans un acte ancien n'a pas à figurer dans votre rapport sans nécessité.

**RBE — Registre des Bénéficiaires Effectifs.** Accès sur demande motivée (Ch.36). Précisez la société, l'objet de l'enquête et le lien avec la lutte contre le blanchiment ou la fraude. Conservez la réponse, y compris un refus : c'est une lacune à mentionner.

**BODACC** (bodacc.fr). Bulletin Officiel des Annonces Civiles et Commerciales. Création, modifications, ventes, procédures collectives. Recherchable en ligne.

**INPI**. Marques, brevets, dessins.

**societe.com**, **manageo.fr**, **verif.com**. Agrégateurs gratuits, données partielles.

## 37.3 Royaume-Uni — Companies House

**Companies House** (gov.uk/government/organisations/companies-house). Registre officiel UK, **entièrement gratuit** et très bien documenté. Standard mondial de transparence.

**Données accessibles.**

- Identité légale complète.
- Dirigeants et anciens dirigeants.
- UBO (depuis 2016, registre PSC — People with Significant Control).
- Comptes annuels publiés.
- Filings (statuts, modifications).
- **Fiabilité** : longtemps déclaratif, donc truffé de faux dirigeants. La vérification d'identité est obligatoire depuis le 18 novembre 2025, avec une montée en charge progressive.[^chouse] Une fiche ancienne reste à vérifier.

**API gratuite** disponible.

## 37.4 États-Unis — fragmentation par état

L'enregistrement des sociétés est **étatique** aux US, pas fédéral.

**Delaware** : juridiction préférée. Search via Delaware Department of State.

**Californie, Nevada, Texas, New York, Floride** : portails dédiés par état.

**Pour les sociétés cotées.** **SEC EDGAR** (sec.gov/edgar) : référence pour filings boursiers (10-K, 10-Q, 8-K, proxy statements). Mine d'information sur dirigeants, rémunérations, transactions internes.

**Limites US.**

- Registres étatiques souvent peu transparents (Delaware notamment).
- Pas de registre des bénéficiaires effectifs exploitable : depuis mars 2025, le Corporate Transparency Act ne vise plus les sociétés créées aux États-Unis, seulement des sociétés étrangères qui s'y enregistrent, et ses données ne sont pas publiques.
- Coût d'accès aux comptes détaillés.

## 37.5 Union Européenne — registres nationaux

**Belgique** : Banque-Carrefour des Entreprises (BCE / CBE), gratuit.

**Allemagne** : Handelsregister, gratuit depuis août 2022, documents compris ; les comptes sont publiés sur Unternehmensregister.

**Pays-Bas** : KvK (Kamer van Koophandel), payant la plupart des données.

**Italie** : Registro Imprese, accès payant pour la plupart des fonctions.

**Espagne** : Registro Mercantil, payant.

**Irlande** : Companies Registration Office (CRO), gratuit.

**Luxembourg** : RCS (Registre de Commerce et des Sociétés), gratuit base.

**Malte** : Companies Registry, gratuit (recherche), payant (extracts).

**Chypre** : Department of Registrar of Companies, gratuit base.

## 37.6 Paradis fiscaux et juridictions opaques

Les juridictions opaques varient en transparence.

**Plus accessibles.** Malte, Chypre et Luxembourg : le registre des **sociétés** y est consultable (dirigeants, actionnaires déclarés, actes, parfois contre paiement). Le registre des **bénéficiaires effectifs**, non : Malte a encore vu des refus d'accès confirmés en 2026, et l'Irlande n'a ouvert son guichet d'intérêt légitime que le 10 novembre 2026.[^rbemalte]

**Difficiles.** BVI, Cayman Islands, Bermuda, Liechtenstein. Registres existants mais accès très restreint.

**Très difficiles.** Panama (avant Panama Papers), Belize, Seychelles, certaines juridictions Pacifique.

**Pour ces juridictions opaques :**

- **ICIJ leaks** sont la principale source (Panama, Paradise, Pandora, Cyprus Confidential).
- **Aleph Pro** (OCCRP) agrège.
- Documents internes leakés sur dark web (à manier avec déontologie).

## 37.7 OpenCorporates : méta-agrégateur

**OpenCorporates** (opencorporates.com) agrège les registres officiels de **140+ juridictions**.

**Forces.**

- Recherche cross-juridiction.
- Graph d'officiers (dirigeants partagés).
- API.
- Données mises à jour.

**Limites.**

- Couverture variable selon registres (parfois superficielle).
- API payante au-delà du freemium.
- Pas tous les UBO (dépend des registres sources).

## 37.8 ICIJ Offshore Leaks Database

L'**ICIJ Offshore Leaks Database** (offshoreleaks.icij.org) est un agrégateur public des grands leaks.

**Inclus.**

- Panama Papers (2016).
- Paradise Papers (2017).
- Pandora Papers (2021).
- FinCEN Files (2020) — partiel.
- Cyprus Confidential (2023).
- Other leaks plus anciens (Offshore Leaks 2013).

**Forces.**

- Recherche par nom, juridiction.
- Visualisation des liens.
- Sources documentaires partielles consultables.

**Limites.**

- Ce qui est leaké ≠ exhaustif.
- Recoupements nécessaires.
- Données d'années diverses.

## 37.9 OCCRP Aleph

**Aleph Pro** est la plateforme d'enquête de l'OCCRP, réécrite et relancée fin 2025.

**Contenu.**

- Registres corporate (sélection).
- Leaks (sélection des ICIJ et autres).
- Documents publics (filings, contrats publics).
- Listes sanctions, PEP.
- Documents OCCRP propres.

**Accès.**

- Données publiques ouvertes à tous.
- Accès élargi sur demande, gratuit pour le journalisme non lucratif, payant pour les autres.[^aleph-2]

## 37.10 Bureau van Dijk Orbis et alternatives payantes

Pour les usages corporate intensifs :

- **Orbis** (Bureau van Dijk / Moody's) : 400+ M de sociétés mondiales, données financières profondes. Abonnement institutionnel, souvent consultable en bibliothèque universitaire.
- **Sayari** : alternative orientée OSINT, fortes capacités sur Chine, Russie, Iran.
- **Dun & Bradstreet** : standard credit reporting.
- **Moody's, LSEG, Dow Jones** : offres de conformité qui regroupent sanctions, PEP et presse négative.

Réservés aux cabinets professionnels avec budget.

## 37.11 Synthèse — quelle source pour quel besoin

| Besoin | Source prioritaire |
|---|---|
| Société française | Pappers + Infogreffe + BODACC |
| Société UK | Companies House (gratuit, complet) |
| Société UE | OpenCorporates + registre national |
| Société US cotée | SEC EDGAR |
| Société US non cotée | Registre étatique (Delaware, etc.) |
| Paradis fiscal | OpenCorporates + ICIJ leaks + Aleph Pro |
| UBO multi-juridictions | Aleph Pro + Orbis (si dispo) + Pappers + ICIJ |
| Cross-juridiction rapide | OpenCorporates |
| Investigation journalistique | Aleph Pro + ICIJ |

[^chouse]: GOV.UK, [Identity verification is making the UK's company register more trustworthy](https://www.gov.uk/government/news/identity-verification-is-making-the-uks-company-register-more-trustworthy), 2026.
[^rbemalte]: Médiateur de Malte, [Alleged lack of legitimate interest to access register of beneficial owners](https://ombudsman.org.mt/case-work/case-study-alleged-lack-of-legitimate-interest-to-access-register-of-beneficial-owners/), 2026 ; Law Society of Ireland, [RBO legitimate-interest portal now open](https://www.lawsociety.ie/gazette/top-stories/2026/november/rbo-legitimate-interest-portal-now-open/), novembre 2026.
[^aleph-2]: GIJN, [Aleph Pro : tutoriel](https://gijn.org/stories/aleph-pro-tutorial-occrp-updated-investigative-data-platform/) ; OCCRP, [annonce d'Aleph Pro](https://occrp.org/en/announcement/occrp-announces-a-new-chapter-for-its-investigative-data-platform-aleph-pro).

-----
