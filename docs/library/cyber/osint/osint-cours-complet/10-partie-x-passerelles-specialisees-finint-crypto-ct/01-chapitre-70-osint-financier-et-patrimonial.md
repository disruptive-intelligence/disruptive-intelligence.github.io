---
title: Chapitre 70 — OSINT financier et patrimonial
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - 'PARTIE X — Passerelles spécialisées : FININT, Crypto, CTI, Influence'
  - index.md
---

## 70.1 Vue d’ensemble

L'**OSINT financier** consiste à investiguer le patrimoine, les flux et la santé financière d'une personne ou entité à partir de sources ouvertes. C'est un pan majeur de l'OSINT moderne, mobilisé pour due diligence, investigation de fraude, asset recovery, journalisme économique.

Ce chapitre présente les bases. Pour approfondir (UBO complexes, schémas de blanchiment, AML/CFT, asset recovery international, expertise comptable forensique), **voir [FININT — investigation financière](../../finint-investigation-financiere/index.md)**.

## 70.2 Patrimoine visible : sources publiques

**Patrimoine immobilier.**

- **Cadastre.gouv.fr** : plan et références de parcelle, **sans** le nom du propriétaire.
- **Fichier des parcelles des personnes morales** (DGFiP, données ouvertes) : propriétaires sociétés, SCI comprises.
- **DVF** (demandes de valeurs foncières) : prix de vente, sans noms.
- **Relevé de propriété** : communicable au propriétaire, ou à un tiers de façon ponctuelle et limitée à une parcelle ou à une commune, auprès de la mairie ou du service des impôts fonciers.[^cadastre]
- **Service de la publicité foncière** : copie d'actes sur demande payante. C'est la seule source qui prouve la propriété d'un particulier.
- **SCI** : statuts et cession de parts téléchargeables sur data.inpi.fr, avec les associés et leurs parts.
- **Registres fonciers internationaux** (Land Registry UK, etc.).

**Patrimoine corporate.**

- Sociétés détenues (Pappers, OpenCorporates).
- Parts dans filiales (Ch.36-37).

**Patrimoine mobilier visible.**

- Véhicules de luxe (presse spécialisée, photos publiques).
- Yachts (MarineTraffic, Ch.52).
- Jets privés (ADS-B Exchange, Ch.52).
- Œuvres d'art (catalogues de ventes, ArtPrice).

## 70.3 Indicateurs de revenus déclarés

**Sources directes (limitées en OSINT).**

- Comptes annuels publiés (sociétés cotées : EDGAR, AMF).
- Rémunérations dirigeants (proxy statements US, RemCo UK).
- Déclarations PEP (HATVP en France pour élus).

**Indicateurs indirects.**

- Train de vie apparent vs estimation revenus.
- Patrimoine visible vs revenus déclarés.
- Cohérence des trajectoires (un DAF d'ETI ne possède pas un yacht 50m sans explication).

## 70.4 Détection d'incohérences

**Méthode.** Comparer patrimoine et train de vie visibles avec revenus plausibles.

**Indicateurs d'alerte.**

- Patrimoine très supérieur à revenus accumulés théoriques.
- Acquisitions massives sur court délai.
- Train de vie incompatible avec revenus plausibles (les revenus déclarés, couverts par le secret fiscal, vous sont inconnus).
- Structures écrans massives.

**Pour MIRAGE.** Le patrimoine Delaunay identifié (mas Provence 1.8 M€, villa Marrakech 800 k€, deux appartements parisiens, SCI) cumule ~3-4 M€. Avec un salaire estimé de 180 à 250 k€ brut par an sur 7 ans, l'épargne possible tourne autour de 400 à 700 k€ (calcul au 70.10). **Cohérence faible** entre patrimoine visible et revenus déclarés → indicateur d'alerte.

## 70.5 ICIJ leaks et FININT

Les **leaks ICIJ** (Panama, Paradise, Pandora, Cyprus Confidential) sont la source publique de référence pour FININT international. Voir Ch.37.

## 70.6 Aperçu des outils d’OSINT financier

**Gratuit.**

- Pappers, OpenCorporates.
- OpenSanctions.
- ICIJ Offshore Leaks Database.
- Aleph Pro (OCCRP).
- HATVP (PEP France).

**Payant accessible.**

- Pappers Pro.
- FullCircl (Royaume-Uni, ex-DueDil).
- Sayari.

**Institutionnel.**

- Orbis (Bureau van Dijk).
- World-Check (LSEG).
- Dow Jones Risk.

## 70.7 Approfondir l’investigation financière

Pour la profondeur opérationnelle :

- UBO complexes (nominees imbriqués, fondations, fiducies).
- Schémas de blanchiment (placement, empilement, intégration).
- AML/CFT (méthodologie, indicateurs).
- Asset recovery (méthodologie internationale).
- Comptabilité forensique.
- Analyse de transactions visibles (mention dans leaks, comptes consolidés).

**→ Cours [FININT — investigation financière](../../finint-investigation-financiere/index.md).**

## 70.8 Workflow triage OSINT financier

Pour un triage rapide (ce qui est dans le périmètre du master OSINT) :

1. **Identification entité** (corporate, personne).
2. **Patrimoine corporate visible** (Pappers, OpenCorporates).
3. **Patrimoine immobilier** (cadastre, registres fonciers).
4. **ICIJ leaks** (recherche Offshore Leaks Database).
5. **Sanctions et PEP** (OpenSanctions).
6. **Indicateurs d'incohérence** (revenus vs patrimoine).
7. **Synthèse triage**.
8. **Décision escalade** : si éléments suffisants pour approfondissement, consulter **[FININT — investigation financière](../../finint-investigation-financiere/index.md)** ou faire appel à un partenaire spécialisé.

## 70.9 Signaux d'alerte financiers typiques

L'analyste OSINT doit savoir reconnaître, dans les sources publiques, les **signaux d'alerte financiers** justifiant approfondissement FININT.

**Signaux corporate.**

- Capital social symbolique pour société à activité significative déclarée.
- Adresse de domiciliation partagée avec centaines d'autres entités (registered agent).
- Director ou UBO unique apparent sans cohérence avec activité.
- Activité déclarée vague (« consulting », « services », « trading ») sans précision.
- Forte croissance ou décroissance inexpliquée du capital.
- Changements fréquents de dirigeants ou commissaires aux comptes.
- Domiciliation dans juridiction à risque (paradis fiscal classé).
- Comptes annuels non publiés malgré obligation.
- Conventions réglementées avec parties liées non détaillées.

**Signaux flux.**

- Ligne comptable inhabituelle ou disproportionnée (« services consulting externes », « commissions », « honoraires »).
- Forte croissance de cette ligne sur courte période.
- Bénéficiaire des flux non identifiable publiquement.
- Pattern cyclique suspect (versements répétitifs réguliers).
- Cohérence temporelle avec création d'entités opaques.

**Signaux patrimoniaux.**

- Acquisitions massives sur courte période.
- Patrimoine très supérieur aux revenus cumulés (avec marge fiscale et charges).
- Multiplication d'entités SCI avec immobilier diversifié géographiquement.
- Présence d'actifs visibles (yacht, jet, œuvres d'art, voitures de luxe) non justifiés.
- Donations familiales suspectes sur courte période.

**Signaux comportementaux.**

- Discrétion publique anormale.
- Empreinte SOCMINT volontairement faible.
- Changements de domiciliation fiscale en série.
- Investissements crypto significatifs sans expertise sectorielle documentée.

**Où trouver des indicateurs reconnus.** Le GAFI publie des rapports de typologies par secteur (immobilier, crypto-actifs, bénéficiaires effectifs, commerce international). Tracfin publie chaque année ses tendances et des cas types. Citez le rapport précis dont vient votre indicateur : il n'existe pas de liste unique ni de barème officiel.

## 70.10 Investigation patrimoniale méthodologique

**Inventaire des sources patrimoniales (France).**

| Type de patrimoine | Source OSINT |
|---|---|
| Immobilier d'une société | Fichier DGFiP des parcelles des personnes morales |
| Associés d'une SCI | Statuts et actes déposés (data.inpi.fr) |
| Immobilier d'un particulier | Publicité foncière, sur demande payante |
| Prix d'un bien comparable | DVF |
| Sociétés détenues | Pappers + OpenCorporates |
| Comptes-titres / OPCVM | AMF déclarations seuils + presse |
| Œuvres d'art | Catalogues ventes (Christie's, Sotheby's archives publiques) |
| Yachts | MarineTraffic, registres de pavillon (Equasis ne couvre que les navires de commerce) |
| Jets privés | ADS-B Exchange + registres FAA/DGAC |
| Voitures de luxe | Très limité OSINT (photos publiques, presse) |
| Crypto-actifs | Pivots Etherscan, Walletexplorer (limité, voir crypto cours) |
| Actifs déclarés HATVP (PEP) | hatvp.fr, consultation des déclarations |

**Méthodologie estimation cohérence revenus / patrimoine.**

1. **Estimation revenus accumulés.** Standards sectoriels par poste et secteur (baromètres APEC, cabinet RH). Pour un DAF d'ETI : 180 à 250 k€ brut par an, soit 1,3 à 1,8 M€ brut sur 7 ans.
2. **Passage au net.** Cotisations salariales, puis impôt sur le revenu selon le nombre de parts. Pour un couple avec un seul salaire, il reste environ 0,8 à 1,1 M€ sur la période.
3. **Soustraction charges courantes.** Train de vie cohérent avec poste (60-70 k€/an pour cadre supérieur). Sur 7 ans : 420-490 k€.
4. **Reste disponible épargne.** environ 400 à 700 k€ sur 7 ans.
5. **Comparaison avec l'apport, pas avec la valeur du bien.** Un mas de 1,8 M€ payé à 80 % par emprunt ne demande que 360 k€ d'apport. Sans connaître les crédits, vous comparez des choses différentes.

**Hypothèses alternatives à tester systématiquement.**

- Héritage familial substantiel (vérifiable presse, généalogie publique).
- Mariage avec personne fortunée (LinkedIn conjoint, presse).
- Gains crypto exceptionnels (rare mais possible).
- Activité parallèle déclarée (auteur, formateur, etc.).
- Stock-options exercées (si société cotée — déclarations AMF).
- **Emprunts** : le premier facteur à examiner, et le moins visible. Une hypothèque figure à la publicité foncière.
- **Épargne et patrimoine antérieurs** à la période étudiée.

**Ce que vous pouvez écrire.** « Le patrimoine visible dépasse ce que les revenus professionnels estimés permettraient d'épargner. Un héritage, un emprunt ou les revenus du conjoint pourraient l'expliquer ; ces éléments ne sont pas vérifiables en source ouverte. »

## 70.11 Investigation du dispositif offshore

Un **dispositif offshore** repose souvent sur l'un de ces trois mécanismes. Aucun n'est illégal en soi : c'est l'absence de prestation réelle, ou la dissimulation, qui pose problème.

**Mécanisme 1 — Fausse facturation.** Une société française paie une entité offshore, contrôlée par l'un de ses cadres, pour « services de conseil » non rendus. La dépense est déduite du résultat. L'UBO bénéficie via dividendes ou structures suivantes.

*Indicateurs OSINT.* Ligne comptable « services consulting » disproportionnée. Filiale offshore avec activité non démontrable. Cohérence temporelle entre création offshore et augmentation de la ligne.

**Mécanisme 2 — Structures empilées.** Société française → société intermédiaire (UE : Malte, Luxembourg) → société finale (BVI, Cayman). L'empilement masque l'UBO final.

*Indicateurs OSINT.* Plusieurs sociétés liées par dirigeants partagés ou registered agent commun. Nominees identifiables. Documents leaks (ICIJ) révélant les couches.

**Mécanisme 3 — Trusts et fondations.** Trust dans juridiction de droit anglo-saxon ou fondation familiale. L'UBO formel disparaît au profit du trust / fondation.

*Indicateurs OSINT.* Mention de trust dans documents. Settlor / trustee / beneficiary identifiables. Leaks ICIJ Pandora notamment riches en trusts.

## 70.12 Outils OSINT financier 2026 spécialisés

**Gratuit avancé.** OpenSanctions (sanctions, PEP), Aleph Pro (registres et documents), ICIJ Offshore Leaks Database, Pappers freemium France, Companies House UK gratuit complet, OpenCorporates freemium cross-juridictions.

**Freemium ou bas coût.** FullCircl (Royaume-Uni), Sayari (OSINT corporate moderne), Pappers Pro abonnement France.

**Institutionnel haut coût.** Bureau van Dijk Orbis (Moody's, 400M+ sociétés mondial), World-Check (LSEG, filtrage), Dow Jones Risk & Compliance, LSEG Workspace (données de marché, ex-Eikon), Bloomberg Terminal (référence).

## 70.13 Limites OSINT financier

**Ce que l'OSINT financier seul ne fait pas.**

- Accès aux comptes bancaires individuels.
- Identification des bénéficiaires économiques cachés derrière fiducies opaques.
- Reconstruction de flux entre comptes sans réquisitions.
- Qualification fiscale ou comptable des opérations.
- Évaluation forensique des écritures.

**Pour ces dimensions.** Réquisitions judiciaires (PNF, juge d'instruction), Tracfin (déclarations de soupçon, réservées aux professions assujetties : votre client banquier ou notaire peut en faire une, pas vous), expertise comptable judiciaire, coopération internationale (entraide pénale, FATF, Egmont Group).

L'analyste OSINT identifie les **faisceaux d'indices** justifiant ces démarches. Il ne s'y substitue pas.

> **MIRAGE — Épisode 13 : Signaux financiers ouverts**
>
> Le triage OSINT financier sur Delaunay identifie :
>
> - Patrimoine immobilier visible : ~3-4 M€ (SCI La Provence Familiale + villa Marrakech + 2 appartements parisiens détenus par une SCI).
> - Patrimoine corporate offshore : Delta Consulting (Malte) + Verde Holdings (Chypre).
> - Revenus DAF TechnoVert : ~180-250 k€/an, cumul 7 ans = 1.3-1.8 M€ brut.
> - Incohérence : patrimoine visible de 3 à 4 M€, pour une épargne possible de 400 à 700 k€. Emprunts, héritage et revenus du conjoint inconnus.
> - Indicateurs ICIJ Cyprus Confidential : un flux entrant de Delta vers Verde (B2). Le maillon TechnoVert → Delta reste une hypothèse.
> - Aucune sanction / PEP active sur les entités identifiées.
>
> **Synthèse triage.** Faisceau d'indices compatible avec l'hypothèse H1 (fonds sortis vers des structures offshore), sans exclure une explication patrimoniale légitime. **Recommandation : escalade vers [FININT — investigation financière](../../finint-investigation-financiere/index.md)** pour approfondir (schéma de blanchiment précis, asset recovery potentiel, analyse comptable forensique des comptes consolidés TechnoVert pour identification écritures suspectes).
>
> Cette enquête MIRAGE produit un rapport OSINT avec ce niveau de triage. Le PNF saisi pourra mandater expertise comptable judiciaire pour profondeur.

[^cadastre]: Direction générale des finances publiques, [Comment puis-je accéder à la documentation cadastrale ?](https://www.impots.gouv.fr/particulier/questions/comment-puis-je-acceder-la-documentation-cadastrale) ; CEDEF, [Plans et parcelles du cadastre : qui peut les consulter ?](https://www.economie.gouv.fr/cedef/fiches-pratiques/plans-parcelles-du-cadastre-qui-peut-les-consulter).

-----
