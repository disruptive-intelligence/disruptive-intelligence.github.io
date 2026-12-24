---
title: 'Chapitre 93 — Cas complet : synthèse MIRAGE'
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XII — Production, transmission et cas pratiques
  - index.md
---

## 93.1 Présentation du cas

Ce chapitre clôt l'épopée MIRAGE en rassemblant les 21 épisodes vus au fil du cours et en produisant la synthèse finale du dossier, telle qu'elle serait remise au cabinet Legrand & Associés.

L'objectif pédagogique est triple : (1) montrer comment des épisodes apparemment disparates s'assemblent en une enquête cohérente, (2) illustrer la production d'un livrable mature dans toutes ses dimensions, (3) servir de modèle de référence pour les enquêtes complexes que l'analyste sera amené à conduire.

## 93.2 Rappel du mandat

**Cabinet** Legrand & Associés, conseil d'un actionnaire minoritaire (12 %) de TechnoVert SAS. Le client envisage une plainte auprès du Parquet national financier.

**Périmètre.** Investigation OSINT sur Marc Delaunay (DAF de TechnoVert) et son entourage corporate proche, dans le cadre de 5 soupçons : détournement, blanchiment crypto, désinformation contre lanceur d'alerte Berthier, cluster faux comptes, vidéo deepfake.

**Bornes.** Sources ouvertes exclusivement, OPSEC stricte, déontologie défensive, escalade vers expertise forensique et procédure judiciaire pour profondeur.

**Durée.** 6 semaines.

## 93.3 Architecture de l'enquête conduite

L'enquête s'est articulée en **5 volets** correspondant aux 5 IR formulées au cadrage (Ch.12 / MIRAGE 0).

**Volet 1 — Structures offshore (IR1).** Investigation sur Delta Consulting Ltd (Malte) et Verde Holdings (Chypre) : existence, contrôle, UBO, liens organiques.

**Volet 2 — Flux financiers visibles (IR2).** Indicateurs ouverts de transferts TechnoVert vers offshore.

**Volet 3 — Patrimoine et cohérence (IR3).** Patrimoine visible de Delaunay et cohérence avec revenus estimés.

**Volet 4 — Désinformation contre Berthier (IR4).** Cluster X, Telegram, faux médias, contenu IA.

**Volet 5 — Contenus IA et attribution (IR5).** Authenticité des fausses photos et vidéo deepfake, attribution au commanditaire.

## 93.4 Synthèse Volet 1 — Structures offshore

**Faits saillants cotés.**

| Fait | Source | Cot. |
|---|---|---|
| Delta Consulting Ltd immatriculée Malte 03/2020 | Companies Registry Malta | A1 |
| Director unique Marc Delaunay | Companies Registry Malta | A1 |
| Adresse domiciliation type registered agent | OpenCorporates | A1 |
| Verde Holdings Chypre 01/2022 | Companies Registry CY | A1 |
| Actionnaire déclaré de Verde : Delta Consulting Ltd | Registre des sociétés CY | A1 |
| Marina Constantinidou administratrice locale | Registre CY | A1 |
| Cyprus Confidential mémo flux Delta → Verde | ICIJ leak | B2 |
| Aucune sanction / PEP active | OpenSanctions | B2 |
| Déclaration française de ces entités | Non vérifiable (secret fiscal) | — |

**Conclusion.** **Très probable** : Marc Delaunay contrôle depuis 2020 deux structures offshore (Delta Consulting et Verde Holdings). L'origine des fonds n'est pas établie. **ACH résiduellement ouverte** sur l'hypothèse alternative « nominee pour tiers ». L'hypothèse « aucun lien réel » est contredite par les registres.

**Limites.** Registres des bénéficiaires effectifs non consultés. Comptes Verde non publiés. Flux financiers réels demandent expertise comptable judiciaire.

## 93.5 Synthèse Volet 2 — Flux financiers visibles

**Faits saillants.**

| Fait | Source | Cot. |
|---|---|---|
| Poste « autres achats et charges externes » en hausse chez TechnoVert | Comptes annuels déposés | A2 |
| Part des prestations de conseil dans ce poste | Inconnue : les comptes déposés ne la détaillent pas | — |
| Cohérence temporelle avec création Delta (03/2020) | Comparaison de dates | C3 |
| Cyprus Confidential mentionne flux Delta → Verde | ICIJ leak | B2 |
| Aucune trace publique d'une activité de conseil de Delta | Recherches | C3 |

**Conclusion.** Le flux Delta → Verde est documenté. Un flux TechnoVert → Delta est **plausible, à peine plus probable que non** : le calendrier et l'absence d'activité connue de Delta vont dans ce sens, mais aucun document ne le montre. **Démonstration formelle** demande accès aux factures Delta émises à TechnoVert (hors OSINT, requérable judiciairement).

## 93.6 Synthèse Volet 3 — Patrimoine et cohérence

**Faits saillants.**

| Fait | Source | Cot. |
|---|---|---|
| SCI La Provence Familiale, mas Goult (Vaucluse) | Fichier DGFiP des parcelles, statuts de la SCI | A1 |
| Estimation mas : 1,5-2,1 M€ | Ventes comparables (DVF) | B2 |
| Villa Marrakech | Cyprus Confidential mention | B2 |
| Appartements parisiens (SCI nominee) | Indices Pappers | C3 |
| Compte Binance personnel | Hudson Rock | C3 |
| Revenus DAF TechnoVert estimés 180-250 k€/an | Standards sectoriels | B2 |
| Cumul revenus 2019-2025 (avant fiscalité) ~1.3-1.8 M€ | Estimation | B3 |
| Patrimoine visible estimé 3-4 M€ | Cumul | B3 |

**Conclusion.** **Probable** : le patrimoine visible de Delaunay (estimation 3-4 M€) est en **incohérence apparente** avec l'épargne que permettent ses revenus estimés (environ 400 à 700 k€ sur 7 ans). L'écart peut venir d'emprunts, d'un héritage, des revenus du conjoint ou de moyens non identifiés. Une expertise patrimoniale judiciaire serait nécessaire pour conclure.

**Hypothèses concurrentes.** Emprunt, héritage, patrimoine du conjoint, gains exceptionnels : toutes plausibles, aucune vérifiable en source ouverte.

## 93.7 Synthèse Volet 4 — Désinformation contre Berthier

**Faits saillants.**

| Fait | Source | Cot. |
|---|---|---|
| Cluster X : 8 comptes coordonnés | Analyse graphe + temporelle | B2 |
| Cluster Telegram : 9 canaux amplifiant | Observation passive | A1 |
| Domaine `verites-technovert.com` créé 12/10/2025 | RDAP | A1 |
| Domaine `info-finance-eu.com` créé 18/10/2025 | RDAP | A1 |
| GA partagé entre les deux domaines | Code source des deux pages | A1 |
| Création concentrée après licenciement Berthier (15/09/2025) | Cross-références | A1 |
| Cohérence narrative entre les supports | Lecture humaine | B2 |
| Existence de prestataire potentiel (canal Telegram « social media boost ») | Observation passive | C3 |
| Lien direct avec Delaunay non démontré | (négatif) | — |

**Conclusion.** **Très probable** : une **campagne de désinformation coordonnée** vise Antoine Berthier, articulée sur 8 comptes X, 9 canaux Telegram, 2 faux médias, contenus IA, avec démarrage chronologiquement consécutif à son licenciement et pic d'amplification avant l'audience prud'homale. **Non déterminable** : l'identité du commanditaire. L'intérêt de Delaunay est réel, mais il ne suffit pas à désigner Delaunay ou son entourage comme commanditaire le plus plausible. **Démonstration directe** non disponible en OSINT.

## 93.8 Synthèse Volet 5 — Contenus IA

**Faits saillants.**

| Fait | Source | Cot. |
|---|---|---|
| 3 fausses photographies « Berthier en soirée privée » | Captures + recherche inversée | A1 |
| Faces swappés sur backgrounds Unsplash / Pexels | Originaux retrouvés | A1 |
| Vidéo deepfake « Berthier confessant » | yt-dlp capture | A1 |
| Vidéo d'origine de 2024 retrouvée, même image, autre discours | Chaîne YouTube de TechnoVert | A1 |
| Voice cloning probable | Écoute comparée, détecteur en appoint | C3 |
| Incompatibilité avec déclarations publiques Berthier | Presse régionale | B1 |
| Pic publication avant audience prud'homale | Chronologie | A1 |

**Conclusion.** **Presque certain** : les trois fausses photographies et la vidéo deepfake de Berthier sont des **contenus synthétiques fabriqués**, dans le cadre d'une campagne de discrédit. La cohérence avec le calendrier procédural (avant audience) suggère une intention, sans désigner d'auteur.

**Recommandation.** Expertise judiciaire complémentaire (expert numérique inscrit) pour validation officielle. Le rapport OSINT fournit le substrat technique.

## 93.9 Synthèse intégrée

Les **cinq volets convergent** :

- **Architecture économique** : montage offshore Delta-Verde sous contrôle Delaunay, dont l'alimentation par TechnoVert reste une hypothèse.
- **Manifestation patrimoniale** : patrimoine visible supérieur à l'épargne estimée, explications licites non exclues.
- **Réaction au signalement** : audit interne en avril 2025, signalement de Berthier en mai, licenciement en septembre.
- **Campagne défensive** : à partir d'octobre 2025, déploiement coordonné d'une campagne de désinformation et de discrédit contre Berthier, intensifiée avant l'audience prud'homale.
- **Sophistication** : usage d'IA générative (deepfakes, faces swap, voice cloning), infrastructure technique mature, possible prestataire externe.

**Lecture d'ensemble.** Les éléments sont compatibles avec un dispositif de sortie de fonds et une campagne destinée à discréditer celui qui l'a signalé. **Une histoire cohérente n'est pas une histoire vraie** : chaque maillon garde sa propre probabilité, et la chaîne entière est moins probable que son maillon le plus faible.

**Probabilités.** Contrôle de Delta et de Verde : très probable. Alimentation par TechnoVert : à peine plus probable que non. Fabrication des images et de la vidéo : presque certaine. Commanditaire de la campagne : non déterminable. **Confiance globale dans le dossier : modérée.**

## 93.10 Recommandations actionnables

**Immédiat (sous 7 jours).**

- Préservation des pièces (intégrité maintenue, archive 3-2-1 chiffrée).
- Remise au cabinet, qui décide avec son client d'une plainte auprès du PNF.
- **Pas** de transmission à Berthier ni à son avocat par l'analyste. Si le client veut l'aider, c'est son avocat qui organise l'échange.

**Court terme (1 mois).**

- Demander en justice une expertise de gestion ou une mesure d'instruction (art. 145 du code de procédure civile) : un actionnaire minoritaire y a accès, et elle seule ouvrira les factures.
- Mandater expertise numérique sur les contenus IA identifiés (vidéo deepfake, fausses photos).
- Si une enquête est ouverte, demande d'entraide par le parquet avec autorités maltaises et chypriotes.

**Moyen terme (3 mois).**

- Investigation crypto forensique professionnelle (clustering, attribution wallet, cashout patterns) — voir [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md).
- Approfondissement réseau d'amplification (réquisitions Telegram, X).

**Suivi.**

- Veille post-rapport sur acteurs (TechnoVert, Delaunay, Berthier procédures).
- Mises à jour mensuelles au cabinet.

## 93.11 Limites globales du rapport

**Périmètre OSINT.** Démonstration directe de détournement, qualification pénale, accès aux flux financiers réels demandent expertise judiciaire et procédure pénale.

**Attribution désinformation.** Lien direct Delaunay → service de désinformation non démontré en sources ouvertes. Réquisitions opérateurs permettraient confirmation.

**Crypto.** Triage limité, expertise dédiée requise.

**Sources opaques.** La fuite publiée par l'ICIJ et le signalement de Hudson Rock orientent la recherche. Ils ne sont pas présentés comme preuves.

**Temporalité.** Enquête conduite en 6 semaines. Approfondissement à 3-6 mois pourrait révéler éléments supplémentaires.

## 93.12 Le rapport délivré

Le **rapport MIRAGE** finalisé fait :

- 47 pages (corps + executive summary).
- 134 pages d'annexes (fiches, matrices ACH, timeline détaillée, graphe export, catalogue de pièces).
- 287 pièces archivées avec hash, captures Hunchly.
- Signature électronique PAdES-LT, horodatage qualifié.
- Classification TLP:AMBER+STRICT.

Transmis au seul cabinet Legrand & Associés, qui le joindra ou non à une plainte.

> **MIRAGE — Épisode 20 : Rapport final intégré**
>
> Le rapport MIRAGE clôt formellement l'enquête de 6 semaines. Il documente deux structures offshore contrôlées par Delaunay, une origine des fonds non établie, et une campagne de désinformation contre le lanceur d'alerte dont le commanditaire reste inconnu. Il fournit le substrat factuel et méthodologique au cabinet pour les actions ultérieures (audits forensiques, expertise numérique, entraide judiciaire internationale).
>
> Le rapport ne « prouve » pas un délit ; il **documente** un faisceau cohérent que la procédure judiciaire confirmera ou non. C'est exactement le rôle de l'OSINT : produire le matériau structuré sur lequel les autorités compétentes prennent des décisions qualifiantes.

## 93.13 Pédagogie du cas MIRAGE

À travers les 21 épisodes répartis sur le cours, MIRAGE a illustré :

- Le cadrage initial (Ch.12 / MIRAGE 0).
- La cartographie des sources et fiches initiales (Ch.13-14 / MIRAGE 1-2).
- La méthodologie d'enquête (Ch.18 / MIRAGE 3).
- L'identification de personne (Ch.26 / MIRAGE 4).
- Les pseudonymes et identités numériques (Ch.28 / MIRAGE 5).
- Le SOCMINT multi-plateformes (Ch.32 / MIRAGE 6).
- Telegram et forums (Ch.33 / MIRAGE 7).
- Sociétés, dirigeants, UBO (Ch.37 / MIRAGE 8).
- Infrastructure web (Ch.39 / MIRAGE 9).
- Breaches et stealer logs (Ch.43 / MIRAGE 10).
- Image suspecte et vérification (Ch.47 / MIRAGE 11).
- GEOINT et chronolocation (Ch.49 / MIRAGE 12).
- Signaux financiers ouverts (Ch.70 / MIRAGE 13).
- Piste crypto avec renvoi cours dédié (Ch.72 / MIRAGE 14).
- Piste dark web avec renvoi cours dédié (Ch.44 / MIRAGE 15).
- Deepfake et contenu synthétique (Ch.59 / MIRAGE 16).
- Campagne d'influence coordonnée (Ch.76 / MIRAGE 17).
- Graphe et timeline (Ch.83 / MIRAGE 18).
- Hypothèses concurrentes ACH (Ch.79 / MIRAGE 19).
- Rapport final intégré (Ch.93 / MIRAGE 20).

Chaque épisode illustre un aspect méthodologique. Le tout forme un parcours pédagogique complet.

-----
