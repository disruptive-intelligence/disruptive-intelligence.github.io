---
title: Chapitre 38 — Due diligence, sanctions, PEP et adverse media
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VI — Corporate, infrastructure et données exposées
  - index.md
---

## 38.1 Du registre à l'évaluation de risque

L'investigation corporate ne se limite pas à l'identification structurelle. L'**évaluation de risque** intègre sanctions, PEP, adverse media, contentieux. C'est le cœur de la due diligence moderne.

## 38.2 Sanctions : tour d'horizon

**OFAC (US Treasury).** Liste SDN (Specially Designated Nationals). Extraterritorialité forte. Sanctions secondaires possibles. ofac.treasury.gov

**UE.** Liste consolidée de la Commission européenne, consultable sur **sanctionsmap.eu**. Effet direct dans tous les États membres.

**Royaume-Uni.** Depuis le 28 janvier 2026, une seule liste fait foi : la **UK Sanctions List**, tenue par le ministère des Affaires étrangères. L'ancienne liste consolidée de l'OFSI n'est plus mise à jour : un outil qui s'appuie encore dessus rate toutes les désignations récentes.[^uksl]

**ONU.** Sanctions ONU obligatoires pour tous États membres. un.org/securitycouncil/sanctions

**France.** Registre national des gels des avoirs, tenu par la direction générale du Trésor.

**Sanctions sectorielles.** Iran, Corée du Nord, Russie (régime complexe depuis 2022), Belarus, Syrie, Venezuela, autres.

**La règle des 50 %, l'erreur la plus fréquente.** Une société absente de toutes les listes peut être bloquée quand même, si une personne sanctionnée la détient.

- **États-Unis (OFAC)** : 50 % ou plus, en **additionnant** les parts de plusieurs personnes sanctionnées.
- **UE** : plus de 50 %, ou contrôle par un autre moyen.
- **Conséquence** : cherchez le nom de la société **et** celui de chaque actionnaire, en remontant.

## 38.3 Outils de screening sanctions

**OpenSanctions** (opensanctions.org). Agrège les listes principales. Gratuit pour un usage non commercial, licence payante pour un cabinet. API disponible.

**OFAC search engine** (sanctionssearch.ofac.treas.gov). Lookup direct OFAC.

**EU Sanctions Map** : recherche dans les régimes et les listes de l'UE.

**Outils payants.**

- **World-Check** (LSEG, ex-Refinitiv) : standard institutionnel.
- **Dow Jones Risk & Compliance** : équivalent.
- **LexisNexis Risk Solutions** (qui a absorbé Accuity) : transactional screening.
- **Sayari**, **Sigma Ratings**, **ComplyAdvantage** : alternatives modernes.

## 38.4 PEP — Politically Exposed Persons

**PEP** (Politiquement Exposées) : personnes occupant ou ayant occupé des fonctions publiques importantes. Risque accru de corruption.

**Catégories.**

- PEP étrangères (chefs d'État, ministres, hauts fonctionnaires, juges supérieurs, militaires hauts gradés, dirigeants d'entreprises d'État).
- PEP nationales.
- PEP des organisations internationales (Commission UE, ONU, FMI).
- Membres de famille et associés proches (1er degré famille + business partners).

**Obligation AMLD UE.** Toute transaction avec PEP impose vigilance renforcée.

**Outils.**

- **OpenSanctions** intègre PEP.
- **Wikidata** : listes structurées de PEP.
- **WorldCheck** : standard institutionnel.

**Méthode.** Cross-référencer dirigeants/UBO d'une cible avec listes PEP. Tout match = approfondissement.

## 38.5 Adverse media — la presse négative

L'**adverse media screening** recherche les mentions négatives dans la presse, blogs, sources publiques.

**Méthode manuelle.**

- Recherche Google `"[nom entité]" (fraude OR scandale OR corruption OR enquête OR sanctions)`.
- Filtres dates.
- Multi-langues.
- Couverture sources locales.

**Outils dédiés.**

- **Google Alerts** (gratuit, suivi continu).
- **Mention.com**.
- **Brandwatch** / **Talkwalker** (payant).
- **LexisNexis** / **Nexis Diligence** (payant institutionnel).
- **NewsBank** (archives presse).

**OpenSanctions ne couvre pas la presse** : il contient des listes, des PEP et des personnes recherchées. La recherche d'articles défavorables reste un travail à part.

## 38.6 Contentieux et procédures

**Sources contentieux.**

**France.**

- **Judilibre** (Cour de cassation) et **Légifrance** : décisions publiées en accès libre, noms des particuliers masqués.
- **Doctrine.fr** (jurisprudence enrichie).
- BODACC (procédures collectives).
- Presse spécialisée (Les Échos Patrimoine, AGEFI).

**International.**

- **PACER** (US judiciaire).
- **CourtListener** (US).
- **CaseLaw Access** (US).
- **GOV.UK Tribunals** (UK).
- Sources judiciaires nationales.

## 38.7 KYC, KYB et CSDDD

**KYC** (Know Your Customer). Vigilance client en finance.

**KYB** (Know Your Business). Vigilance partenaire commercial.

**CSDDD** (directive européenne sur le devoir de vigilance). Réduite en 2026 aux très grands groupes, applicable en juillet 2029 (Ch.7). En attendant, la loi française de 2017 et les exigences contractuelles des donneurs d'ordre portent l'essentiel de la demande.

## 38.8 Méthodologie due diligence complète

Pour une **due diligence corporate intégrée** :

1. **Identification fiable** : numéro d'enregistrement, juridiction.
2. **Profil structurel** : forme, capital, dirigeants, actionnaires, UBO.
3. **Activité réelle** : croisement déclaration / activité observable.
4. **Indicateurs financiers** : comptes, évolution, ratio.
5. **Network** : groupe, filiales, sociétés liées via dirigeants partagés.
6. **Screening sanctions** : OFAC, UE, UK, ONU sur entité + dirigeants + UBO.
7. **Screening PEP** : sur dirigeants et UBO.
8. **Adverse media** : multi-langues, multi-périodes.
9. **Contentieux** : recherches juridictions pertinentes.
10. **Risque géographique** : juridictions à risque (paradis fiscaux, pays sanctionnés).
11. **Risque sectoriel** : industrie à risque (extractives, défense, casinos).
12. **Synthèse cotée** : feu vert / orange / rouge avec justification.

## 38.9 Limites de la due diligence OSINT

- **Incomplétude** : ce qu'on ne trouve pas peut exister.
- **Faux négatifs** : absence de match sanctions ne prouve pas absence de risque.
- **Adverse media biaisé** : couverture variable selon langues / pays.
- **Temporalité** : info datée.

## 38.10 Synthèse — workflow due diligence

| Étape | Source(s) |
|---|---|
| Identification | OpenCorporates + registre national |
| UBO | RBE (intérêt légitime) + Companies House PSC + leaks |
| Sanctions | OpenSanctions + OFAC + UE + UK |
| PEP | OpenSanctions + Wikidata |
| Adverse media | Google + agrégateurs presse |
| Contentieux | Légifrance + PACER + presse |
| Synthèse | Fiche entité + cotation Admiralty + WEP |

> **MIRAGE — Épisode 8 : Sociétés, dirigeants et UBO**
>
> L'analyste investigue les sociétés liées à Delaunay.
>
> **TechnoVert SAS (France).** Pappers : SIREN identifié, créée 2008, capital 8M €, siège Paris 8e. Mandataire social : Pierre Dubois (président). Le DAF et la DRH, salariés, n'apparaissent pas au registre ; ils sont connus par les communiqués. Activité : 38.32Z (récupération de déchets triés). Comptes 2024 : CA 84.7M €, résultat +3.2M €. Capital, d'après les documents fournis par le client : Pierre Dubois 67,3 %, le client 12 %, salariés et divers 20,7 %. Dubois est donc seul bénéficiaire effectif au titre du seuil de 25 %. Aucune participation connue de Delaunay. OK pour TechnoVert.
>
> **Pivot vers Delta Consulting Ltd (Malte).** Companies Registry Malte : identifiée. Créée 03/2020. Capital 1200 €. Director unique : Marc Delaunay. Siège à La Valette, chez un domiciliataire (OpenCorporates y recense 47 autres entités). Activité déclarée : « consulting services ». Pas de comptes publiés détaillés. Actionnaire unique déclaré au registre des sociétés : Marc Delaunay. Le registre des bénéficiaires effectifs, lui, n'a pas été consulté : il faut une demande motivée.
>
> **Cross-search adresse domiciliation.** Les 47 autres entités à la même adresse à Valletta sont listées via OpenCorporates. Examen rapide : 12 d'entre elles ont des directors avec des prénoms français. Cluster de domiciliation française à Malte. Attention à la portée de l'indice : partager un domiciliataire ne crée **aucun** lien entre ses clients. Sauf autre point commun, ces personnes n'entrent pas dans l'enquête.
>
> **Verde Holdings (Chypre).** Companies Registry Chypre : identifiée. Créée 01/2022. Capital symbolique. Directors : « Marina Constantinidou » (apparemment locale, possiblement nominee chypriote), « Marc Delaunay ». Actionnaire déclaré : Delta Consulting Ltd. Le registre chypriote des bénéficiaires effectifs n'est pas accessible au public. Adresse de siège : Limassol, dans un building qui héberge 230 autres sociétés (registered agent classique).
>
> **Recherche complémentaire ICIJ Offshore Leaks Database.** Recherche « Marc Delaunay » : un hit dans Cyprus Confidential (leak 2023). Document publié : un mémo d'un cabinet d'avocats chypriote détaillant la structure de Verde Holdings et mentionnant un flux entrant de Delta Consulting Ltd. **Pièce majeure** — cotation B2 (fuite authentifiée par l'ICIJ, contenu non recoupé).
>
> **Screening sanctions et PEP.** OpenSanctions sur Marc Delaunay, Delta Consulting, Verde Holdings : aucun match. OK.
>
> **Adverse media.** Recherches Google sur ces entités : aucun article négatif identifié. Delaunay n'est pas connu publiquement (DAF de groupe ETI, pas de profil médiatique).
>
> **Cluster identifié.** TechnoVert (employeur) → Delta Consulting (Malte) → Verde Holdings (Chypre). Hypothèse de travail : Delta reçoit des contrats consulting de TechnoVert (à confirmer par les comptes déposés et, à terme, par une réquisition : le BODACC ne publie pas les contrats), puis transfère partie vers Verde, qui détient probablement des actifs (immobilier, crypto). Le tout sous contrôle Delaunay.
>
> Ce cluster sera approfondi sur le volet flux (MIRAGE 13 — signaux financiers ouverts), patrimoine, et crypto (MIRAGE 14 — renvoi OSINT Crypto).

[^uksl]: GOV.UK, [Moving to a single list for UK sanctions designations, 28 January 2026](https://www.gov.uk/guidance/moving-to-a-single-list-for-uk-sanctions-designations-28-january-2026).

-----
