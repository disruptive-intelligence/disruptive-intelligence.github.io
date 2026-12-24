---
title: Chapitre 2 — Histoire et doctrine OSINT 2024-2026
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE I — Doctrine, cadre et posture
  - index.md
---

## 2.1 Brève histoire

L'OSINT n'est pas née avec Internet. Pendant la Seconde Guerre mondiale, les Alliés analysaient quotidiennement la presse allemande, les émissions radio, les bulletins officiels pour reconstituer l'état des forces de l'Axe. Le **FBIS** (Foreign Broadcast Information Service, créé en 1941) est l'ancêtre direct des structures OSINT contemporaines. Pendant la Guerre froide, l'analyse de presse étrangère, de revues techniques, de bulletins officiels a fourni une part significative du renseignement disponible.

L'irruption d'Internet à la fin des années 1990 et la généralisation du web 2.0 dans les années 2000 ont transformé l'OSINT. La masse de données accessibles publiquement a explosé. Les techniques se sont diversifiées : SOCMINT (réseaux sociaux), IMINT en sources ouvertes (Google Earth en 2005), GEOINT citoyen (méthode Bellingcat à partir de 2014), DARKINT (à mesure que Tor s'est structuré).

La **guerre en Ukraine depuis 2022** a marqué une rupture doctrinale. L'OSINT citoyenne et professionnelle a livré, en temps quasi-réel, du renseignement de qualité sur les mouvements de troupes russes, l'attribution des crimes de guerre, la documentation des violations du droit international. Bellingcat, le **Conflict Intelligence Team**, **Oryx** (tracking des pertes matérielles), **GeoConfirmed**, des centaines de comptes individuels ont composé un écosystème de renseignement parallèle, parfois plus rapide et plus précis que les sources classifiées.

Cette guerre a aussi montré les **limites** : surconsommation d'informations partielles, bulles de filtrage des observateurs, manipulation de l'OSINT par les belligérants (faux comptes, faux documents, deepfakes), risque de surinterprétation. L'OSINT n'est pas une garantie de vérité, c'est un outil — et comme tout outil, il peut être retourné.

## 2.2 L'IC OSINT Strategy 2024-2026 (États-Unis)

L'**ODNI** (Office of the Director of National Intelligence) et la **CIA** ont publié en mars 2024 la première stratégie OSINT formelle de la communauté du renseignement américaine. Elle structure quatre piliers.

**Coordonner l'acquisition et le partage des données.** Éviter que chaque agence achète le même jeu de données, et partager ce qui est acquis.

**Établir une gestion intégrée de la collecte.** Répartir l'effort de collecte ouverte entre les agences au lieu de le dupliquer.

**Accélérer l'innovation.** Doter les analystes de nouvelles capacités, notamment en apprentissage automatique, avec le secteur privé, l'université et les partenaires étrangers.

**Développer la main-d'œuvre et le métier.** Actualiser et standardiser les méthodes de travail, former et retenir des spécialistes.[^icosint]

Cette stratégie reconnaît officiellement l'OSINT comme INT structurante et lui donne un statut institutionnel comparable au HUMINT, SIGINT, IMINT historiques. Elle est citée comme document de référence par les services alliés.

**Le complément technique : l'ICS 206-01.** Signée le 2 décembre 2024, cette norme fixe la manière de **citer** une information publique (PAI), une information achetée (CAI) et un produit OSINT.[^ics206] Elle demande de pouvoir remonter à la source d'origine, et de dire si un contenu a été produit par une IA. C'est un bon modèle pour vos propres notes de bas de page.

**L'horizon.** La stratégie couvre 2024-2026. Au 24 décembre 2026, aucune stratégie publique ne lui a succédé.

## 2.3 La doctrine française émergente

La France a longtemps été en retard sur l'OSINT institutionnelle. Cette situation a basculé entre 2023 et 2026.

**Création du B2RS** (bataillon de réserve de renseignement spécialisé). L'idée naît à l'été 2023 ; la première compagnie, à Strasbourg, livre ses premières fiches en juin 2024. L'unité rassemble des réservistes experts en sources ouvertes, dont les productions rejoignent le **Centre du renseignement Terre** (CRT) pour y être croisées avec les autres capteurs.[^b2rs]

**Intégration au Commandement des actions dans la profondeur et du renseignement (CAPR)**. Le B2RS est rattaché à cette structure qui centralise drones, renseignement humain, et OSINT. L'OSINT n'est plus marginale, elle est un capteur parmi les autres.

**Services d'État.** DGSE, DRM, DGSI, DRSD ont structuré des cellules OSINT. La **DNRED** (douanes) mobilise l'OSINT pour les enquêtes de trafic. L'**Unité nationale cyber** de la gendarmerie (UNC, héritière du C3N) et l'**Office anti-cybercriminalité** de la police (OFAC, héritier de l'OCLCTIC) intègrent l'OSINT dans leurs méthodes.

**Création de VIGINUM** (Service de vigilance et protection contre les ingérences numériques étrangères) — rattaché au SGDSN, opérationnel depuis 2021, monté en puissance 2022-2026. Mission officielle : détecter et caractériser les phénomènes inauthentiques, comportements anormaux ou coordonnés affectant le débat public numérique. VIGINUM publie des rapports techniques (notamment sur l'opération **Doppelgänger** russe) qui sont devenus une référence.

**Forum InCyber** (anciennement Forum International de la Cybersécurité, FIC). Journée OSINT annuelle. Communauté professionnelle française structurée.

## 2.4 La doctrine alliée et OTAN

**Royaume-Uni.** Le **RUSI** (Royal United Services Institute) a publié en 2022 « The Future of Open Source Intelligence for UK National Security », un papier de référence sur l'intégration PAI/OSINT au renseignement national britannique. Le **GCHQ**, **MI5**, **MI6**, **NCA** mobilisent largement l'OSINT.

**OTAN.** L'OSINT est désormais intégrée dans la doctrine de renseignement de l'Alliance, avec des manuels dédiés (NATO OSINT Handbook, NATO OSINT Reader). L'OTAN organise des exercices d'OSINT inter-alliés.

- **La future plateforme de l'OTAN.** Le 23 octobre 2026, l'agence d'achat de l'Alliance (NCIA) a consulté le marché pour une capacité OSINT commune, avec un appel d'offres prévu au premier trimestre 2027 et une mise à disposition à partir de 2028.
- **Ce que le besoin révèle.** Il porte d'abord sur l'achat de données (publiques et commerciales) et sur l'**attribution gérée**, c'est-à-dire la capacité de naviguer sans révéler qui l'on est. L'IA vient ensuite. L'analyse détaillée est dans [OTAN : la future plateforme OSINT](https://disruptive-intelligence.github.io/analyses/otan-la-future-plateforme-osint-un-achat-de-donnees-et-d-anonymat-plus-qu-un-projet-d-ia/).

**ICRC** (Croix-Rouge internationale). Son blog a publié en décembre 2023 l'article « Deploying OSINT in Armed Conflict Settings: Law, Ethics, and the Need for a New Theory of Harm » qui pose les questions juridiques et éthiques de l'usage de l'OSINT en conflit armé.

**Australie.** L'**ONI** (Office of National Intelligence) et l'**ASIO** intègrent l'OSINT. Le **chef de l'ASIO Mike Burgess** a publiquement averti en 2024-2025 sur l'usage de l'IA et des données ouvertes par les services étrangers contre le personnel de défense australien.

**Allemagne, Pays-Bas, Pays nordiques.** Structures OSINT établies, intégrées aux services civils et militaires.

## 2.5 Acteurs civils et journalistiques de référence

**Bellingcat.** Fondée par Eliot Higgins en 2014. Référence mondiale du journalisme d'investigation OSINT. Méthodologie publique, formations, communauté Discord, archives de cas. Investigations majeures : MH17, Skripal, Navalny, vol PS752.

**ICIJ** (International Consortium of Investigative Journalists). Coordination des grandes enquêtes mondiales : Offshore Leaks, Panama Papers (2016), Paradise (2017), FinCEN Files (2020), Pandora (2021), Cyprus Confidential (2023).

**OCCRP** (Organized Crime and Corruption Reporting Project). Centré sur la criminalité organisée transnationale et la corruption. Plateforme **Aleph Pro**, réécrite et lancée en décembre 2025 : les données publiques sont ouvertes à tous, l'accès élargi se demande et reste gratuit pour le journalisme non lucratif.[^aleph]

**EU DisinfoLab.** ONG bruxelloise spécialisée dans la détection et l'analyse des opérations d'influence. Référence sur l'opération **Indian Chronicles** (2019-2020, plus de 750 faux médias).

**Stanford Internet Observatory.** Référence historique sur les opérations d'influence (Spamouflage, IRA). L'équipe a été démantelée en 2024 : ses rapports restent utiles, mais la veille se fait aujourd'hui auprès de VIGINUM, du DFRLab, de Graphika, d'EU DisinfoLab et d'Alliance4Europe.

**Graphika.** Société américaine d'analyse de réseaux sociaux et d'opérations d'influence. Rapports publics réguliers.

## 2.6 La communauté OSINT francophone

**OSINT-FR.** Communauté en ligne (Discord, réseaux sociaux, conférences et exercices).

**Forum InCyber** (ex-FIC). Lille, au printemps (fin mars ou avril). Journée OSINT dédiée.

**OSMOSIS Association.** Communauté professionnelle internationale (présence francophone). Conférences annuelles.

**Universités.** Plusieurs universités françaises offrent désormais des modules OSINT (sciences politiques, écoles de journalisme, formations en cybersécurité).

**Acteurs privés français.** Cabinets de due diligence, cellules OSINT internes de grands groupes, sociétés spécialisées.

## 2.7 Tendances doctrinales 2026

Quelques tendances structurantes pour les années à venir.

**Fusion all-source.** L'OSINT s'intègre dans des architectures de renseignement « all-source » où elle est fusionnée avec les autres INTs. La frontière entre OSINT et autres disciplines s'estompe partiellement.

**Automatisation et agentic AI.** Les agents autonomes deviennent des outils standards (Ch.67). L'analyste devient orchestrateur d'agents, pas exécutant manuel.

**Encadrement éthique et légal renforcé.** L'**AI Act** européen, les régulations sur les données biométriques, l'évolution jurisprudentielle sur l'usage des leaks et stealer logs imposent un cadrage juridique de plus en plus exigeant.

**Professionnalisation et certification.** Les certifications se structurent. Les formations universitaires se développent. La discipline gagne en reconnaissance.

**Tension entre fragmentation et concentration.** Les plateformes se ferment (X, Meta, LinkedIn). Mais simultanément, de nouvelles plateformes émergent (Bluesky, Mastodon, Threads). L'écosystème se fragmente, augmentant la complexité de la collecte.

**Course IA défensive vs offensive.** L'IA permet à la fois de mieux investiguer et de mieux mentir. L'analyste doit maîtriser les deux faces.

[^icosint]: ODNI et CIA, [The IC OSINT Strategy 2024-2026](https://www.dni.gov/index.php/newsroom/reports-publications/reports-publications-2024/3785-the-ic-osint-strategy-2024-2026), mars 2024 ; lecture du CSIS, [The IC's New OSINT Strategy Gets the Basics Right](https://www.csis.org/analysis/ics-new-osint-strategy-gets-basics-right).
[^ics206]: ODNI, [ICS 206-01, Citation and Reference for Publicly Available Information, Commercially Available Information, and Open Source Intelligence](https://www.dni.gov/files/documents/ICD/ICS-206-01.pdf), 2 décembre 2024.
[^b2rs]: FMES, [Le B2RS](https://fmes-france.org/wp-content/uploads/2026/03/b2rs.pdf), mars 2026 ; Defence Network, [Frankreich implementiert OSINT als All-Source-Intelligence](https://defence-network.com/frankreich-osint-all-source-intelligence/).
[^aleph]: GIJN, [Aleph Pro : tutoriel](https://gijn.org/stories/aleph-pro-tutorial-occrp-updated-investigative-data-platform/) ; OCCRP, [annonce d'Aleph Pro](https://occrp.org/en/announcement/occrp-announces-a-new-chapter-for-its-investigative-data-platform-aleph-pro).

-----
