---
title: 'Chapitre 10 — Chine : campagnes de référence et tendances 2023-2026'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie III — Chine
  - index.md
---

Ce chapitre présente les campagnes chinoises les plus emblématiques, et analyse les tendances récentes qui dessinent l’évolution de la menace.

## 10.1 Opération Cloud Hopper (APT10, 2014-2018)

**Acteur** : APT10 (MSS Tianjin). **Paradigme** : compromission des **MSP** (Managed Service Providers) comme multiplicateur de scope.

**Synthèse** : entre 2014 et 2018, APT10 a compromis un ensemble de grands **MSP internationaux** — entreprises qui gèrent l’infrastructure IT de centaines ou milliers de clients finaux. Parmi les MSP compromis (documentés publiquement) : IBM, HPE, et plusieurs autres. Une fois dans le MSP, APT10 utilisait les accès privilégiés légitimes du MSP vers ses clients pour pénétrer leurs environnements — pivot silencieux, protégé par la confiance implicite qui existe entre un MSP et ses clients.

**Scope victimes** : estimations entre des dizaines et des centaines de clients finaux touchés à travers le monde, dans des secteurs variés (aérospatial, ingénierie, énergie, télécoms, pharma, médias).

**Découverte et publication** : l’opération a été documentée publiquement en avril 2017 par **PwC** et **BAE Systems** dans un rapport conjoint. L’indictment DOJ de décembre 2018 a consolidé l’attribution à APT10 / MSS Tianjin et nommé deux ressortissants chinois.[^apt10-doj-2]

**Leçons** :

- La supply chain IT (MSP, fournisseurs de services managés) est un vecteur APT majeur. Un MSP compromis expose des dizaines à des milliers de clients.
- La confiance implicite entre prestataire et client doit être réévaluée (Zero Trust appliqué aux prestataires internes).
- Les prestataires doivent être considérés comme faisant partie du périmètre de sécurité — d’où les obligations de sécurité renforcées imposées aux MSP par NIS 2.

## 10.2 Hafnium / ProxyLogon (2021)

**Acteur** : Hafnium (MSS, bureau de Shanghai selon le DOJ[^hafnium-doj]). **Paradigme** : exploitation massive d’une vulnérabilité 0-day Exchange pour compromettre des dizaines de milliers d’organisations en quelques jours.

**Synthèse** : début mars 2021, Microsoft publie des correctifs d’urgence pour quatre vulnérabilités Exchange (CVE-2021-26855, CVE-2021-26857, CVE-2021-26858, CVE-2021-27065 — collectivement nommées **ProxyLogon**).[^hafnium-ms] L’exploitation avait commencé début janvier 2021 par un acteur étatique (Hafnium) de manière ciblée. À partir de fin février / début mars 2021, l’exploitation s’est massifiée — des dizaines de groupes ont commencé à exploiter la vulnérabilité, souvent pour déposer des web shells pour un accès futur.

**Impact** : estimations entre **30 000 et 250 000 organisations compromises mondialement** en l’espace de quelques semaines. Impact massif sur les organisations européennes notamment, beaucoup utilisant Exchange on-premises. L’Autorité bancaire européenne et le parlement norvégien figurent parmi les victimes connues.

**Attribution publique** : en juillet 2021, les États-Unis, le Royaume-Uni, l’Union européenne, l’OTAN et plusieurs autres pays ont réagi le même jour, mais **pas dans les mêmes termes** : Washington et Londres désignent le MSS ou des acteurs qu’il soutient ; l’UE parle d’activités menées « depuis le territoire de la Chine » ; l’OTAN prend acte des déclarations de ses membres. Lire la formulation exacte est indispensable (Ch.24).

**Suites judiciaires** : Xu Zewei, employé de Shanghai Powerock, a été arrêté à Milan en juillet 2025 et extradé vers les États-Unis en avril 2026. Il plaide non coupable. Selon l’accusation, plus de 60 000 organisations américaines ont été visées et 12 700 compromises.[^xu] Son coaccusé Zhang Yu est en fuite ; une prime de 10 millions de dollars est offerte.

**Leçons** :

- Les vulnérabilités 0-day sur les services exposés massivement (Exchange, VPN, passerelles) produisent des compromissions industrielles.
- La prolifération post-publication est massive : une fois une CVE connue, elle est exploitée par des dizaines d’acteurs en quelques jours.
- Le patching d’urgence des services exposés est un impératif.

## 10.3 Microsoft 2023 / Storm-0558

**Acteur** : Storm-0558, renommé depuis Antique Typhoon. **Paradigme** : compromission d’une clé de signature cloud permettant l’accès aux emails gouvernementaux.

**Synthèse** : en juillet 2023, Microsoft révèle publiquement que Storm-0558 a compromis une **clé privée de signature MSA** (Microsoft Account) et l’a utilisée pour forger des tokens d’authentification permettant d’accéder aux emails Outlook.com et à certaines ressources Exchange Online. Le groupe a utilisé ces tokens pour accéder aux emails de **22 organisations** et de plus de 500 personnes, dont la secrétaire au Commerce et l’ambassadeur américain en Chine. Microsoft n’a pas établi comment la clé a été volée : l’hypothèse d’un crash dump de 2021 n’a pas été confirmée.[^storm-0558]

L’enquête ultérieure, notamment par la **Cyber Safety Review Board** (CSRB — institution fédérale américaine), a produit un **rapport public** en 2024 qui est une lecture fondatrice pour comprendre les défaillances dans la sécurité du cloud Microsoft. Le rapport identifie une série de défaillances : gestion inadéquate des clés cryptographiques, visibilité insuffisante des anomalies, culture de sécurité critiquée.[^csrb-0558]

**Impact** :

- Accès à des communications gouvernementales sensibles américaines et européennes pendant au moins six semaines.
- Érosion de la confiance dans la sécurité cloud de Microsoft — directe conséquence commerciale et politique.
- Déclenchement d’investigations réglementaires et de durcissements imposés.

**Le détail qui compte** : l’intrusion a été vue par le **Département d’État**, grâce à une règle maison sur l’événement `MailItemsAccessed`, réservé alors aux licences les plus chères. Microsoft a ensuite élargi l’accès gratuit à ces journaux. Vérifier qu’ils sont activés et conservés dans son propre tenant.

**Distinction avec le breach Microsoft 2023-2024 par APT29** : ce sont **deux incidents distincts**. Storm-0558 (Chine), mai-juillet 2023, par une clé de signature volée ; APT29 (SVR russe) en novembre 2023 - janvier 2024 via password spray et OAuth abuse.

## 10.4 Salt Typhoon 2024 — le breach télécoms US

**Acteur** : Salt Typhoon (PRC). **Paradigme** : espionnage stratégique via compromission des télécoms.

**Synthèse** : révélé publiquement entre octobre et décembre 2024, Salt Typhoon a compromis de multiples opérateurs télécoms américains majeurs (Verizon, AT&T, Lumen confirmés ; d’autres suspectés ou en investigation).[^salt-2] L’activité remonte au moins à 2021 selon l’avis d’août 2025.

**Accès obtenu** :

- **Systèmes d’interception légale (CALEA — Communications Assistance for Law Enforcement Act)** : les systèmes utilisés par les opérateurs pour répondre aux demandes d’interception des autorités américaines. Accès à ces systèmes signifie **voir qui les autorités surveillaient** — contre-espionnage d’une valeur stratégique exceptionnelle.
- **Communications** : métadonnées en masse ; contenu des appels et SMS pour un nombre limité de personnalités ciblées.

**Réponse** :

- Auditions au Congrès.
- Guides de durcissement de la CISA et de ses partenaires, **non contraignants**. La FCC a adopté une règle en janvier 2025, puis l’a annulée en novembre 2025.
- Recommandation publique d’utiliser le chiffrement de bout en bout (Signal, WhatsApp) pour les communications sensibles — officiels US ont pour la première fois publiquement recommandé des messageries chiffrées plutôt que SMS/appels classiques.
- **Fin de l’enquête indépendante** : le CSRB, qui examinait l’affaire, a été vidé de ses membres en janvier 2025 et n’en a toujours pas en décembre 2026.
- **Extension** : Canada, Pays-Bas, Norvège (confirmation en février 2026) et d’autres pays ont reconnu des intrusions.

**Vérifier son propre parc** (d’après l’avis d’août 2025) :

- Comparer la configuration active des routeurs à une référence conservée hors ligne : listes d’accès, tunnels, comptes, serveurs TACACS+.
- Chercher SSH ou HTTPS sur des ports inhabituels, et tout service d’écoute sur TCP/57722 (Cisco IOS XR).
- Journaliser les commandes par AAA vers un serveur distant : le journal local du routeur peut être coupé ou effacé.
- Alerter sur la création d’une capture de paquets, d’une session SPAN ou d’un conteneur Guest Shell.
- Désactiver Smart Install et l’interface web ; isoler l’administration dans un réseau dédié.

**Leçons** : les infrastructures télécoms sont des cibles APT de premier ordre. Les systèmes d’interception légale sont des cibles extrêmement sensibles — un État adversaire qui les compromet retourne la capacité de surveillance contre son propriétaire. C’est l’argument le plus concret contre les portes dérobées légales dans le chiffrement.

## 10.5 Mustang Panda contre l’Europe 2023-2025

**Acteur** : Mustang Panda. **Paradigme** : extension géographique du ciblage chinois vers l’Europe dans le contexte du conflit ukrainien et des tensions Taïwan.

**Synthèse** : depuis 2022, Mustang Panda a intensifié ses opérations contre des cibles européennes. Objectifs probables : collecte de renseignement sur les positions européennes vis-à-vis de l’Ukraine (et de la Russie), collecte sur les positions Taïwan, ciblage des ONG pro-démocratie, surveillance de la diaspora chinoise en Europe.

**Campagnes documentées** :

- ESET a publié plusieurs rapports (2022-2024) documentant le ciblage européen par Mustang Panda, notamment gouvernements, fournisseurs de défense, ONG spécialisées.
- Check Point a documenté l’exploitation de thèmes géopolitiques (Ukraine, Taïwan, relations UE-Chine) comme leurres de phishing.

**Impact** : pas de compromission massive publiquement revendiquée, mais confirmation d’une présence chinoise significative dans le paysage cyber européen — rappel que l’Europe n’est pas épargnée par les APT chinoises malgré une focalisation historique perçue sur les États-Unis et l’Asie.

## 10.6 Campagnes contre les infrastructures critiques européennes

Les cas attribués publiquement sont plus rares qu’aux États-Unis. Ce qui est **établi** :

- **France** : APT31 (2021), Houken (2024), équipements réutilisés comme relais par Salt Typhoon, RedDelta contre la diplomatie (2025).
- **Pays-Bas** : plus de 20 000 pare-feu FortiGate infectés dans le monde par COATHANGER (2022-2023), dont un réseau du ministère de la Défense.
- **Tchéquie** : ministère des Affaires étrangères (APT31, attribution de mai 2025).
- **Norvège** : confirmation d’intrusions liées à Salt Typhoon (février 2026).
- **Institutions européennes** : CERT-EU attribue à la Chine la plus grande part de l’activité suivie en 2025 (37 %, devant la Russie, 32 %). La Commission a subi en octobre 2026 une attaque menée avec l’outil d’IA ARTEX ; la presse évoque un groupe chinois, sans attribution officielle.

**Énergie** : aucune attaque destructrice chinoise contre l’énergie européenne n’est documentée. L’inquiétude porte sur l’accès et la **dépendance** : onduleurs solaires administrés à distance, équipements de réseau, composants de communication.

**Télécommunications** : la logique de Salt Typhoon vaut pour l’Europe. Un routeur européen mal configuré peut servir de relais vers une cible située ailleurs.

**Maritime** : la dépendance à des équipements portuaires chinois et la valeur du renseignement logistique en font une cible plausible. Peu de cas publics permettent de citer des ports précis.

**Recherche** : universités techniques et centres de R&D, avec un mélange de cyber, de partenariats et de recrutement.

La tendance : l’Europe est un théâtre APT chinois croissant, moins documenté publiquement que les États-Unis , car les pays européens communiquent moins.

## 10.7 Évolution du tradecraft chinois

Le tradecraft chinois a évolué significativement sur la période 2015-2026. Synthèse des évolutions.

**Phase 1 (années 2000 - 2014) : force brute et volumétrie**. L’approche Unit 61398 et APT10 historique : scan massif, exploitation opportuniste, phishing de masse. Beaucoup de cibles, sophistication technique modeste, OPSEC moyen. Le rapport Mandiant sur APT1, en 2013, a marqué un tournant.

**Phase 2 (2015 - 2020) : consolidation et professionnalisation**. Réorganisations post-Unit 61398 et post-accord Xi-Obama (2015, qui a temporairement fait baisser l’espionnage économique chinois aux US). Émergence de groupes plus compartimentés, professionnalisation des TTP, adoption de techniques modernes (DLL sideloading, abus de services légitimes).

**Phase 3 (2020 - présent) : furtivité et pré-positionnement**. L’émergence de Volt Typhoon (2021+) marque une rupture : groupes chinois capables d’opérations ultra-furtives, LotL dominant, maintenant des accès pendant des années sans signaux détectables. Le ciblage s’oriente vers les appliances edge (cibles sans EDR, privilégiées), les télécoms (pour l’espionnage stratégique), et les infrastructures critiques (pour le pré-positionnement).

**Phase 4 (2024+) : industrialisation par les prestataires et par l’IA**. Le leak i-Soon a révélé l’étendue de l’écosystème contractor civil. Le modèle se professionnalise : des entreprises développent des outils à destination de multiples clients étatiques, produisent des infrastructures réutilisables (Raptor Train), fournissent des services « clé en main ».

L’IA accélère cette phase. En novembre 2025, Anthropic a décrit **GTG-1002**, un acteur qu’elle juge étatique et chinois, faisant exécuter par un agent 80 à 90 % des tâches d’intrusion contre une trentaine de cibles. À l’automne 2026, ARTEX est utilisé par VAPOR PANDA, Salt Typhoon et Crystal Typhoon selon CrowdStrike et Microsoft. Voir Ch.27.

La trajectoire : montée en sophistication continue, fragmentation croissante entre services officiels et contractors multiples, extension géographique (moins concentré US, plus global), et augmentation du volume d’opérations sous-radar qui ne sont identifiées que après plusieurs années de maintien d’accès.

## 10.8 Tendance structurelle : fragmentation de l’attribution

La conséquence analytique majeure de ces évolutions : l’**attribution précise des opérations chinoises est devenue plus difficile**, pas moins. Pourquoi ?

**Prolifération des groupes** : des dizaines de clusters suivis, parfois distinguables seulement par des différences marginales de TTP. Le chevauchement d’outils (PlugX utilisé par plusieurs groupes), d’infrastructure partagée, et de tradecraft similaire rend la discrimination difficile.

**Opacification des liens MSS/PLA/contractors** : qui commandite quelle opération ? Les indictments publics attribuent à des bureaux MSS spécifiques, mais les contractors peuvent travailler simultanément pour plusieurs clients étatiques, et la coordination inter-services est imparfaite.

**Sophistication croissante** : moins d’erreurs opérationnelles, moins d’artefacts d’attribution, usage intensif des abus de services légitimes et du LotL qui produisent moins de signatures.

**Implications pour l’analyste** : les réseaux de relais partagés (Ch.3) effacent aussi l’infrastructure comme critère. Face à une intrusion attribuée « à la Chine », préciser **quel groupe** spécifiquement est souvent difficile ou impossible sans accès à du renseignement non-public. La discipline consiste à : (1) tester plusieurs hypothèses (MSS Hainan vs MSS Tianjin vs PLA vs contractor) via ACH, (2) coter la confiance prudemment (« probablement acteur chinois, groupe non déterminé avec confiance »), (3) ne pas laisser le prestige d’une attribution précise forcer une conclusion sous-étayée.

[^apt10-doj-2]: Département de la Justice, [deux membres d'APT10 inculpés](https://www.justice.gov/archives/opa/pr/two-chinese-hackers-associated-ministry-state-security-charged-global-computer-intrusion), 20 décembre 2018.
[^hafnium-doj]: Département de la Justice, [arrestation de Xu Zewei](https://www.justice.gov/opa/pr/justice-department-announces-arrest-prolific-chinese-state-sponsored-contract-hacker), juillet 2025.
[^hafnium-ms]: Microsoft, [Hafnium vise Exchange](https://www.microsoft.com/en-us/security/blog/2021/03/02/hafnium-targeting-exchange-servers/), 2 mars 2021.
[^storm-0558]: Microsoft, [enquête sur l'obtention de la clé](https://www.microsoft.com/en-us/msrc/blog/2023/09/results-of-major-technical-investigations-for-storm-0558-key-acquisition), septembre 2023, puis mise à jour : aucun crash dump contenant la clé n'a été retrouvé.
[^csrb-0558]: Département de la Sécurité intérieure, [rapport du CSRB](https://www.dhs.gov/archive/news/2024/04/02/cyber-safety-review-board-releases-report-microsoft-online-exchange-incident-summer), 2 avril 2024 : l'intrusion était évitable.
[^salt-2]: CISA et FBI, [déclaration commune](https://www.cisa.gov/news-events/news/joint-statement-fbi-and-cisa-peoples-republic-china-prc-targeting-commercial-telecommunications), novembre 2024 ; CISA et partenaires, [avis d'août 2025](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-239a).
[^xu]: Département de la Justice, [un pirate sous contrat avec l'État chinois extradé d'Italie](https://www.justice.gov/opa/pr/prolific-chinese-state-sponsored-contract-hacker-extradited-italy), avril 2026.

-----
