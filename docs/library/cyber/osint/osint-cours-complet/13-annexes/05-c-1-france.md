---
title: C.1 — France
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - Annexes
  - index.md
---

**Identités personnes.**

- Pages Jaunes / Annuaire.
- Société.com (croisement personnes-sociétés).
- Avis de naissance / mariage / décès dans presse régionale (archives partiellement payantes).
- Généalogie : Geneanet, FamilySearch.

**Sociétés.**

- **Annuaire des entreprises** (annuaire-entreprises.data.gouv.fr) : service de l'État, gratuit, sans compte. Le premier réflexe.
- **Pappers** (pappers.fr) : standard, agrège RNE, BODACC, comptes et actes. Freemium.
- **Infogreffe** : service des greffes des tribunaux de commerce (actes payants).
- **RNE** (data.inpi.fr) : statuts, actes et comptes gratuits. Depuis août 2025, un dirigeant peut faire masquer son adresse personnelle.
- **RBE** (Registre Bénéficiaires Effectifs) : fermé au public depuis juillet 2024, sur demande avec intérêt légitime.
- **BODACC** (bodacc.fr) : annonces légales.
- **societe.com**, **manageo.fr**, **verif.com** : agrégateurs gratuits.

**Patrimoine immobilier.**

- **Cadastre.gouv.fr** : visualisation parcelles, sans le nom du propriétaire. Fichier DGFiP des **personnes morales** en données ouvertes. Pour une personne physique : relevé de propriété en mairie, au cas par cas.
- **DVF (Demandes de Valeurs Foncières)** sur data.gouv.fr : transactions immobilières historiques sur cinq ans glissants.
- **Géoportail** (IGN) : cartographie complète France.
- SCI propriétaires : par les mandats du dirigeant, puis le fichier des personnes morales.
- Notaires : annonces ventes immobilières publiques.

**Justice et contentieux.**

- **Légifrance** (legifrance.gouv.fr) : jurisprudence officielle, lois, codes.
- **Doctrine.fr** : jurisprudence enrichie (payant institutionnel).
- **Judilibre** (courdecassation.fr) : décisions judiciaires pseudonymisées, dont les cours d'appel et, peu à peu, les tribunaux.
- **Conseil d'État** et **opendata.justice-administrative.fr** : décisions administratives.

**PEP et transparence.**

- **HATVP** (hatvp.fr) : Haute Autorité Transparence Vie Publique. Déclarations d'intérêts et de patrimoine, et **répertoire des représentants d'intérêts** (lobbying).
- **Déclarations de patrimoine des parlementaires** : consultables en préfecture, sans copie ni publication permise.
- **data.assemblee-nationale.fr** et **data.senat.fr** : votes, amendements, questions. NosDéputés.fr sert surtout pour les législatures passées.

**Marchés publics.**

- **BOAMP** (Bulletin Officiel des Annonces de Marchés Publics).
- **PLACE** (Plateforme des Achats de l'État).
- **DECP** (Données Essentielles de la Commande Publique) sur data.gouv.fr.

**Brevets et marques.**

- **INPI** : brevets et marques France.
- **Espacenet** (EPO) : brevets Europe.

**Données ouvertes.**

- **data.gouv.fr** : portail open data français.
- **api.gouv.fr** : APIs publiques.

**Régulateurs sectoriels.**

- **AMF** (financier).
- **ACPR** (banque, assurance).
- **ARCEP** (télécom).
- **CRE** (énergie).
- **ARCOM** (audiovisuel et numérique, ex-CSA + Hadopi).
- **CNIL** (protection données).

**Médias et presse.**

- **AFP**, **Reuters France**, **Le Monde**, **Le Figaro**, **Les Échos**, **Libération**.
- **Mediapart**, **Disclose** : investigations.
- **Presse régionale** (Ouest-France, La Voix du Nord, etc.) — précieuse pour mentions locales.
- **Archives presse** : Europresse, Cafeyn (souvent via abonnement bibliothèque).


## C.2 — Royaume-Uni (post-Brexit)

**Sociétés.**

- **Companies House** (gov.uk/government/organisations/companies-house) : **gratuit** et complet, bénéficiaires effectifs compris (PSC). Identité des dirigeants vérifiée progressivement depuis novembre 2025.
- **GOV.UK companies search**.
- API gratuite mature.

**Justice.**

- **BAILII** (bailii.org) : jurisprudence gratuite.
- **GOV.UK Tribunals**.
- **Courts and Tribunals Judiciary**.

**Sanctions.**

- **UK Sanctions List** (FCDO) : liste unique depuis le 28 janvier 2026. L'ancienne liste consolidée de l'OFSI n'est plus tenue.

**Patrimoine.**

- **HM Land Registry** (gov.uk/government/organisations/land-registry).

**Brevets.**

- **UK Intellectual Property Office** (gov.uk/government/organisations/intellectual-property-office).

**PEP.**

- **MPs Register of Members' Financial Interests**.
- **Register of Lords Interests**.

**Médias.**

- BBC, The Guardian, The Times, Financial Times, Telegraph, Daily Mail.
- Reuters UK, Bloomberg UK.


## C.3 — États-Unis

**Sociétés (fragmentation étatique).**

- **Delaware Department of State** : juridiction préférée pour incorporation (corp.delaware.gov).
- **California Secretary of State**, **New York Department of State**, **Texas, Nevada, Florida** : portails dédiés par état.
- **Corporate Transparency Act** : depuis mars 2025, les sociétés américaines en sont exemptées. Aucun registre fédéral utile des bénéficiaires effectifs.

**Sociétés cotées.**

- **SEC EDGAR** (sec.gov/edgar) : référence absolue. Filings 10-K, 10-Q, 8-K, proxy statements, Form 4 (transactions insider).

**Justice.**

- **PACER** (pacer.uscourts.gov) : standard fédéral, payant par document.
- **CourtListener** (courtlistener.com) : agrégateur gratuit.
- **Justia** (justia.com) : alternative.
- **Caselaw Access Project** (Harvard).

**Sanctions.**

- **OFAC SDN List** (sanctionssearch.ofac.treas.gov).
- **BIS Entity List** (contrôle des exportations, Ch.71).

**Patrimoine immobilier.**

- **Recorder of Deeds** par comté (variable).
- **Zillow, Redfin, Realtor.com** : recherches immobilières.

**Personnes.**

- **TruePeopleSearch**, **FastPeopleSearch**, **Whitepages**, **BeenVerified**, **Spokeo**, **Intelius** (attention RGPD pour cibles UE).

**Marchés publics fédéraux.**

- **SAM.gov** (System for Award Management).
- **USAspending.gov**.

**Médias.**

- New York Times, Washington Post, Wall Street Journal, Reuters US, Bloomberg, AP, NPR.
- ProPublica (investigations), The Intercept.
