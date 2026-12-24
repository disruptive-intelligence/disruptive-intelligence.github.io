---
title: Chapitre 36 — Investigation corporate généraliste
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VI — Corporate, infrastructure et données exposées
  - index.md
---

## 36.1 Cadre et enjeux

L'**investigation corporate** OSINT consiste à comprendre une personne morale : sa raison sociale, ses dirigeants, ses actionnaires, ses bénéficiaires effectifs (UBO), ses filiales, son activité, ses signaux de risque.

Les cas d'usage sont multiples : due diligence pré-transaction, KYC/KYB, investigation de fraude, vérification de partenaire commercial, application des sanctions, conformité CSDDD, journalisme financier, recherche d'actifs (asset recovery).

Ce chapitre présente les bases. Pour approfondir les UBO complexes, les schémas de blanchiment, l’asset recovery et l’AML/CFT, voir **[FININT — investigation financière](../../finint-investigation-financiere/index.md)**.

## 36.2 Anatomie d'une société

Une société est définie par plusieurs dimensions à investiguer.

**Identité légale.**

- Raison sociale (et sigles, marques, dénominations commerciales).
- Forme juridique (SARL, SAS, SA, Ltd, GmbH, LLC, etc.).
- Juridiction d'enregistrement.
- Numéro d'enregistrement (SIREN, registration number, EIN).
- Date de création, dates de modifications statutaires.
- Capital social, évolution.
- Adresse de siège (et changements).

**Gouvernance.**

- Dirigeants (président, DG, DAF, etc.).
- Conseil d'administration / surveillance.
- Commissaires aux comptes.
- Procurations.

**Actionnariat.**

- Capital social, structure.
- Actionnaires identifiés (souvent partiellement public).
- Pactes d'actionnaires (rarement publics).
- **UBO** (Ultimate Beneficial Owner) : personne physique contrôlant in fine.

**Activité.**

- Code activité (NAF en France, NACE en UE, NAICS US).
- Description d'activité réelle.
- Marchés, produits, clients (selon disponibilité).
- Filiales et participations.

**Indicateurs financiers.**

- Comptes annuels publiés (obligation variable selon juridiction et taille).
- Chiffre d'affaires, résultat, dette.
- Évolution sur 3-5 ans.

**Indicateurs de risque.**

- Procédures judiciaires.
- Sanctions.
- Adverse media.
- Liens avec personnalités politiquement exposées (PEP).
- Juridictions à risque.

## 36.3 Méthodologie générale

**Phase 1 — Identification fiable.** Confirmer qu'on parle de la bonne entité. Numéro d'enregistrement unique = sélecteur fort.

**Phase 2 — Profil de base.** Identité légale, gouvernance, activité, taille.

**Phase 3 — Structure capitalistique.** Actionnaires, UBO, participations.

**Phase 4 — Indicateurs financiers.** Comptes, évolution.

**Phase 5 — Risque.** Sanctions, PEP, adverse media, contentieux.

**Phase 6 — Network.** Dirigeants partagés, sociétés liées (cluster).

**Phase 7 — Cotation et synthèse.**

## 36.4 Bénéficiaire effectif (UBO) : concept central

L'**UBO** (Ultimate Beneficial Owner — Bénéficiaire Effectif) est la **personne physique** qui détient ou contrôle in fine une entité.

**Définition standard (FATF, UE).**

- Détention directe ou indirecte de **plus de 25 %** du capital ou des droits de vote. Le règlement européen anti-blanchiment, applicable en juillet 2027, passera à « 25 % ou plus ».
- Ou exercice du contrôle par tout autre moyen.

**Pourquoi central.** Une investigation corporate qui ne remonte pas à l'UBO est incomplète. Les structures écrans (nominees, fiducies, fondations) existent précisément pour masquer l'UBO.

**Sources UBO.**

- **France** : registre des bénéficiaires effectifs (RBE), tenu par l'INPI. **Fermé au grand public** depuis le 31 juillet 2024 : il faut justifier d'un intérêt légitime, selon la procédure fixée en avril 2026.[^rbefr-2]
- **UE** : même logique partout depuis l'arrêt de la Cour de justice du 22 novembre 2022. Les journalistes et ONG qui travaillent sur le blanchiment ont un accès facilité ; un cabinet privé doit argumenter dossier par dossier.
- **UK** : Companies House (registre UBO public depuis 2016).
- **OpenCorporates, ICIJ leaks** : sources complémentaires.

## 36.5 Sources principales — vue d'ensemble

**Registres officiels FR.** Pappers (interface), Infogreffe, RNE (Registre National des Entreprises), RBE (UBO), BODACC (annonces).

**Registres officiels en Europe.** Companies House (Royaume-Uni), Handelsregister (Allemagne), CRO (Irlande), et le portail européen **e-Justice (BRIS)**, qui interroge les registres des sociétés de tous les États membres. OpenCorporates les agrège, avec un décalage.

**Registres officiels internationaux.** SEC EDGAR (US), Companies Bureau (CA), ASIC (AU), MCA (IN), Companies Registry (HK, SG, MT, CY).

**Bases agrégées.** OpenCorporates, Sayari, Bureau van Dijk Orbis, Dun & Bradstreet (qui a absorbé Bisnode en 2021).

**Sources journalistiques.** Aleph Pro (OCCRP), ICIJ Offshore Leaks Database (Panama, Paradise, Pandora, Cyprus Confidential).

**Sanctions et risque.** OpenSanctions (gratuit hors usage commercial), liste SDN de l'OFAC, EU Sanctions Map, UK Sanctions List, ONU, registre français des gels des avoirs.

**Adverse media et PEP.** OpenSanctions inclut, World-Check (LSEG), Dow Jones Risk & Compliance, Sayari.

## 36.6 Méthodologie de désambiguation

**Piège.** Une société peut avoir plusieurs entités (raison sociale identique, juridictions différentes). Une « TechnoVert » en France, une « TechnoVert Ltd » à Malte, une « TechnoVert SA » au Luxembourg peuvent être totalement indépendantes ou liées.

**Méthode.**

- **Numéro unique** (SIREN, registration) = discriminant.
- Cross-recherche sur OpenCorporates qui agrège.
- Vérification des dirigeants : si même dirigeant sur plusieurs entités → lien probable.

## 36.7 Hiérarchie corporative : groupe, mère, filiales

Une enquête corporate sérieuse cartographie :

- **Société cible** : entité directement concernée.
- **Société mère** : entité contrôlant.
- **Filiales** : entités contrôlées.
- **Affiliées** : entités liées sans contrôle pur.
- **Holding** : entité de structure capitalistique.

**Outils.**

- **Pappers** : graphe de participations partiel.
- **OpenCorporates** : cross-juridictions.
- **Orbis** (Bureau van Dijk, payant) : graphes capitalistiques massifs.

## 36.8 Indicateurs de risque corporate

**Signaux d'alerte.**

- Capital symbolique (1 euro, 1 livre).
- Dirigeant unique ou prête-nom apparent (nominee détectable).
- Adresse de domiciliation partagée par centaines d'entités (registered agents typiques de Malte, BVI, Delaware).
- Activité déclarée vague (« consulting », « services »).
- Activité réelle non documentée.
- Juridiction à risque (paradis fiscal classé).
- Liens PEP (politiquement exposés).
- Contentieux multiples.
- Évolutions statutaires fréquentes.

## 36.9 Adresse de domiciliation comme sélecteur

Une **adresse de domiciliation** partagée est un sélecteur très puissant.

**Cas type.** Plusieurs centaines de sociétés enregistrées à la même adresse en Malte, BVI, Belize → registered agent commun. Si on identifie une société à cette adresse, on peut investiguer les centaines d'autres (peut-être détenues par les mêmes UBO ou prête-noms).

**Outils.**

- **OpenCorporates** : recherche par adresse.
- Registres locaux pour la juridiction.

## 36.10 Investigation corporate dans les grandes lignes

le périmètre du cours

Pour les cas complexes, consulter les sections spécialisées suivantes.

- Schémas de blanchiment multi-juridictions → [FININT — investigation financière](../../finint-investigation-financiere/index.md).
- UBO multi-couches (fiducies, fondations, nominees imbriqués) → [FININT — investigation financière](../../finint-investigation-financiere/index.md).
- Asset recovery international → [FININT — investigation financière](../../finint-investigation-financiere/index.md).
- Forensic comptable → cours dédié.

Le master OSINT donne les bases. La spécialisation FININT prend le relais.

[^rbefr-2]: Lefebvre Dalloz, [Registre des bénéficiaires effectifs : nouvelles règles d'accès depuis le 26 avril 2026](https://formation.lefebvre-dalloz.fr/actualite/registre-des-beneficiaires-effectifs-nouvelles-regles-dacces-et-procedure-renforcee-depuis-le-26-avril-2026) (décret n° 2026-310 du 24 avril 2026) ; Transparency International, [Countdown to New EU Beneficial Ownership Rules](https://www.transparency.org/en/news/countdown-to-new-eu-beneficial-ownership-rules).

-----
