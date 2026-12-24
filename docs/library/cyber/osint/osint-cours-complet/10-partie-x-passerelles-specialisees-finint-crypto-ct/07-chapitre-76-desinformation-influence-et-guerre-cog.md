---
title: Chapitre 76 — Désinformation, influence et guerre cognitive
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - 'PARTIE X — Passerelles spécialisées : FININT, Crypto, CTI, Influence'
  - index.md
---

## 76.1 La désinformation comme objet OSINT

La **désinformation** et les **opérations d'influence** sont devenues des objets centraux d'investigation OSINT. Volume massif, sophistication croissante (IA generative, deepfakes), enjeux politiques majeurs.

## 76.2 Typologie

**Misinformation.** Information fausse diffusée sans intention de nuire (erreur, rumeur).

**Disinformation.** Information fausse diffusée avec intention de nuire (manipulation délibérée).

**Malinformation.** Information vraie diffusée pour nuire (doxxing, fuites sélectives).

## 76.3 Coordinated Inauthentic Behavior (CIB)

**CIB** (terme Meta). Activités coordonnées simulant des opinions ou réactions organiques.

Voir Ch.35 pour méthodologie détaillée.

## 76.4 Amplification et narratifs

**Amplification.**

- Bots et faux comptes.
- Cluster de retweets / partages.
- Trolls coordonnés.
- Médias relais (sympathisants idéologiques ou agents).

![Quatre étapes : placement discret, média sympathisant, agences, grands médias](../../../../assets/osint-cours-complet-desinformation-diffusion.webp)

*La chaîne des relais, déjà décrite par le Pentagone en 2001. L’enquête la remonte de droite à gauche. Image : département américain de la Défense, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:How_Disinformation_Can_Be_Spread.jpg), domaine public.*

**Narratifs.**

- Histoire dominante propagée.
- Cohérence à travers comptes apparemment indépendants.
- Variations adaptées par audience.

## 76.5 Faux médias et faux experts

**Faux médias.** Sites imitant médias établis (Doppelgänger : imitation Le Monde, Bild, Welt, etc.).

**Faux experts.** Profils synthétiques (photo IA, bio fictive) présentés comme experts dans des domaines pour donner crédibilité.

**Cas d'usage MIRAGE.** Le faux média `info-finance-eu.com` créé pour amplifier le narratif diffamatoire contre Berthier.

## 76.6 Acteurs de référence à connaître

**Internet Research Agency (IRA, Russie).** Saint-Pétersbourg, 2013-2023, groupe Prigojine.

**Doppelgänger (Russie).** Faux médias imitant Le Monde, Bild, etc. Révélé par EU DisinfoLab en 2022, documenté par VIGINUM en 2023 sous le nom RRN.

**Spamouflage (Chine).** Campagnes pro-PRC sur X, YouTube, Facebook.

**Indian Chronicles (Inde, EU DisinfoLab 2019-2020).** Plus de 750 faux médias.

**Storm-1516** (Russie, nom donné par Microsoft). Actif depuis 2023, rapport de VIGINUM en mai 2025.

## 76.7 Méthodes de détection

Voir Ch.35 pour détail.

**Récap.**

- Cadence et patterns temporels.
- Réseaux d'amplification (Gephi).
- Narratifs convergents.
- Coordination de hashtags.
- Photos générées par IA.
- Métadonnées techniques (registrar, hosting).
- Infrastructure partagée (GA, tracker).

## 76.8 Cadre français : VIGINUM

**VIGINUM** (Service de vigilance et protection contre les ingérences numériques étrangères, SGDSN). Mission : détecter et caractériser les phénomènes inauthentiques affectant le débat public numérique.

**Publications.** Rapports techniques publics (notamment sur Doppelgänger).

**Coopération.** Avec acteurs européens, EU DisinfoLab.

## 76.9 Cadre européen : EEAS et DSA

**EEAS** (European External Action Service). EUvsDisinfo : monitoring désinformation Russie.

**DSA** (règlement européen, pleinement applicable depuis février 2024). Obligations plateformes sur modération, transparence, accès chercheurs.

## 76.10 Cas d'usage MIRAGE

Le volet désinformation MIRAGE intègre :

- Cluster 8 comptes X coordonnés.
- Cluster 9 canaux Telegram.
- 2 faux médias (`verites-technovert.com`, `info-finance-eu.com`).
- 3 fausses photographies (face swap + stock).
- 1 vidéo deepfake.
- Possible coordination via canal Telegram « social media boost » identifié.

**Attribution.** Cohérence d'éléments : narratifs convergents, infrastructure partagée (GA partagé), timing coordonné. **Attribution à Delaunay** : indirecte. Pas de lien direct identifiable Delaunay → service de désinformation. Cohérence d'intérêt (Delaunay cible Berthier qui l'a dénoncé). **Cotation B3** sur l'attribution à Delaunay : cohérent, non démontré, à approfondir judiciairement.

## 76.11 Cas Doppelgänger : étude détaillée

**Doppelgänger** (2022-2026, en cours) est l'opération d'influence russe la plus médiatisée depuis l'invasion de l'Ukraine. Documentée VIGINUM 2024, EU DisinfoLab, Recorded Future.

**Méthodologie.**

- Clonage de sites de médias établis (Le Monde, Bild, Welt, The Guardian, Fox News, etc.) avec domaines typosquattés.
- Production massive d'articles favorables à narratifs pro-russes.
- Diffusion via Twitter/X, Facebook, et notamment Telegram canaux russes.
- Amplification par bots et comptes coordonnés.

**Volume.** Plus de 1000 domaines typosquats identifiés. Production mensuelle de centaines d'articles. Touches multiples langues : anglais, français, allemand, espagnol, polonais, italien, hébreu.

**Attribution.** Selon le Conseil de l'UE (sanctions de juillet 2023) et le Trésor américain (mars 2024), opérée par sociétés russes Structura National Technology et Social Design Agency, liées au Kremlin.

**Indicateurs détectables.**

- Domaines typosquattés enregistrés en lot.
- Infrastructure d'hébergement commune (analyses passives DNS).
- Patterns linguistiques (traductions automatiques détectables).
- Coordination temporelle de publication.
- Cross-amplification entre comptes connus pro-russes.

## 76.12 Cas Spamouflage : étude détaillée

**Spamouflage** (aussi appelé Dragonbridge par Mandiant) est l'opération d'influence chinoise documentée depuis 2017, intensifiée 2019-2026.

**Méthodologie.**

- Volume massif de faux comptes sur YouTube, Twitter/X, Facebook, TikTok.
- Production en masse de contenu vidéo, infographies, articles.
- Targets : sujets sensibles à Beijing (Hong Kong, Taïwan, Xinjiang, COVID origines).
- Adaptations linguistiques multiples.

**Volume.** Centaines de milliers de comptes identifiés sur durée. Plateformes ont supprimé par vagues (Twitter en 2019, 2020, 2021 ; YouTube régulier ; Meta).

**Faiblesses opérationnelles** documentées :

- Erreurs linguistiques (traduction faible).
- Bots peu sophistiqués (cadence anormale, photos volées).
- Amplification mutuelle artificielle (faible engagement organique).

**Documentation.** Rapports de Graphika, du DFRLab, de Meta et de Microsoft ; archives de l'observatoire de Stanford.

## 76.13 Cas Storm-1516 : opérations 2024-2026

**Storm-1516** (Microsoft Threat Intelligence). Mode opératoire russe, actif depuis 2023.

**Caractéristiques.**

- Production de fausses vidéos « whistleblower » prétendument issues d'institutions ukrainiennes ou occidentales.
- Utilisation marquée de **deepfakes audio-vidéo** (IA générative).
- Cibles : élections, soutien à l'Ukraine.
- Distribution multi-plateformes.

**Sophistication.** Storm-1516 marque la **maturation de l'usage IA dans les opérations d'influence**. Distinction avec opérations précédentes : moins de comptes-zombies, plus de production de contenu synthétique convaincant.

**Pour OSINT.** Cas d'étude pour détection deepfakes (Partie VIII du cours). La méthode qui marche : retrouver l'acteur payé ou la vidéo d'origine, et la première publication, toujours sur un compte ou un faux site créé pour l'occasion. Attribution par Microsoft, VIGINUM et leurs partenaires.

## 76.14 Méthodologie de détection de campagne CIB

**Étape 1 — Identification du signal.** Pic anormal de mentions sur sujet. Patterns inhabituels.

**Étape 2 — Cartographie.** Liste des comptes / domaines / canaux. Taille du cluster.

**Étape 3 — Analyse temporelle.** Heatmap d'activité. Coordination détectable.

**Étape 4 — Analyse de profils.** Photos IA, bios génériques, dates de création groupées.

**Étape 5 — Analyse de contenu.** Narratifs convergents. Indices LLM-generated.

**Étape 6 — Analyse de réseau.** Communautés détectées (Gephi Louvain). Nœuds pivots.

**Étape 7 — Analyse d'infrastructure.** Pour les domaines : registrar commun, hosting, trackers partagés.

**Étape 8 — Hypothèses d'attribution.** Acteur étatique ? Officine privée ? Concurrent ? Activiste authentique amplifié ?

**Étape 9 — Cotation et formulation.** Prudence sur attribution finale. Faisceaux d'indices.

**Étape 10 — Signalement / publication.** Plateformes, VIGINUM si applicable, communauté (EU DisinfoLab, Information Laundromat).

## 76.15 Contre-mesures et résilience

Pour une organisation visée par campagne de désinformation :

**Détection.**

- Monitoring proactif des mentions (Brandwatch, Talkwalker).
- Veille sur acteurs connus.
- Alertes sur nouvelles campagnes.

**Documentation.**

- Captures et préservation rigoureuse.
- Analyse forensique des contenus.
- Documentation des liens entre acteurs.

**Réponse.**

- Signalement aux plateformes (X, Meta, Telegram, YouTube).
- Communication factuelle ciblée (pas amplification du narratif).
- Action judiciaire si caractérisée (diffamation, atteinte à l'image).
- **Signalement à VIGINUM** si une ingérence numérique étrangère est plausible. VIGINUM est un service de détection : il ne reçoit pas de plainte. La plainte va au procureur, à la police ou à la gendarmerie.

**Résilience long terme.**

- Surveillance continue.
- Construction d'une « bande son » authentique (présence médiatique légitime).
- Formation des porte-paroles.

## 76.16 Économie de la désinformation à louer

Un marché émergent : **désinformation as a service**. Officines proposent campagnes coordonnées clés en main.

**Acteurs documentés.**

- **Team Jorge** (Israël) : révélé par Forbidden Stories 2023. Campagnes ciblées politiques et corporates.
- **Cambridge Analytica** (UK, fermée 2018) : historique. Manipulation Brexit, Trump.
- **Officines russes** : Internet Research Agency (Prigojine, dissoute en 2023), Social Design Agency (Doppelgänger).
- **Officines diverses** au Moyen-Orient, Inde, Asie du Sud-Est, Afrique.

**Pour OSINT.** L'attribution à une officine commerciale (par opposition à étatique) est elle aussi complexe. Indicateurs : qualité technique commerciale, ciblage économique vs politique, mode opératoire.

## 76.17 Référentiels et bibliographies

**Référentiels CIB / désinformation 2026.**

- **DISARM Framework** (anciennement AMITT). Framework communautaire pour catégoriser désinformation, équivalent MITRE ATT&CK pour info-ops.
- **NATO StratCom Centre of Excellence** (Riga). Rapports techniques.
- **VIGINUM rapports** (France).
- **EU DisinfoLab** publications.
- Archives du **Stanford Internet Observatory** (jusqu'en 2024).
- **Graphika** rapports CIB.
- **Meedan**, et les guides archivés de **First Draft** (fermé en 2022).

> **MIRAGE — Épisode 17 : Campagne d'influence coordonnée**
>
> L'analyste synthétise le volet désinformation.
>
> **Architecture identifiée.**
>
> 1. Cluster X : 8 comptes coordonnés (créés en octobre 2025, activité concentrée sur diffamation Berthier).
> 2. Cluster Telegram : 9 canaux qui relaient et amplifient.
> 3. Faux médias : `verites-technovert.com` + `info-finance-eu.com`, Google Analytics partagé.
> 4. Fausses photographies : 3 face swap sur backgrounds Unsplash/Pexels.
> 5. Vidéo deepfake : audio-vidéo composite avec voice cloning.
> 6. Possible prestataire : canal Telegram `@socialmedia_boost_fr` propose explicitement ce type de service (cohérence des prix, timing).
>
> **Narratif central.** « Berthier est un employé malveillant ayant manipulé les comptes pour nuire à TechnoVert ».
>
> **Cohérence temporelle.** Démarrage octobre 2025 (4 à 5 semaines après le licenciement de Berthier). Pic en mars 2026 (avant audience prud'homale).
>
> **Attribution.**
>
> - Lien direct au commanditaire (Delaunay ou entourage TechnoVert) : non démontré directement.
> - Cohérence d'intérêt : forte (Berthier est le lanceur d'alerte des écritures suspectes liées à Delaunay).
> - Cohérence temporelle : forte.
> - Implication de Delaunay : **possible, non démontrée**. L'intérêt et le calendrier rendent l'hypothèse plausible, mais d'autres personnes y avaient intérêt aussi. Seule une réquisition (paiement du prestataire, connexions aux comptes, bureau d'enregistrement) peut trancher.
>
> **Pour le rapport.** « Une campagne de désinformation coordonnée a été identifiée, ciblant Antoine Berthier, lanceur d'alerte, articulée sur 8 comptes X, 9 canaux Telegram, 2 faux médias, 3 photographies fabriquées, 1 vidéo deepfake. La cohérence temporelle et thématique de cette campagne avec les intérêts de Marc Delaunay (mis en cause par le signalement Berthier) suggère un lien d'attribution probable, sans démonstration directe en sources ouvertes. Une expertise complémentaire dans le cadre judiciaire (réquisitions opérateurs Telegram et registrars) permettrait l'attribution formelle. »

-----
