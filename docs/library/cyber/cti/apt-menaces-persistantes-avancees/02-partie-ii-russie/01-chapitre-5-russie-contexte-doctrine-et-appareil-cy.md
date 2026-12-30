---
title: 'Chapitre 5 — Russie : contexte, doctrine et appareil cyber'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie II — Russie
  - index.md
---

## 5.1 Priorités géopolitiques et principes doctrinaux

Les cyberopérations russes sont compréhensibles à condition de les situer dans les priorités géopolitiques nationales. Quatre priorités structurent l’ensemble : maintien du statut de grande puissance face aux États-Unis et à la Chine, contrôle de l’étranger proche (ex-URSS — Ukraine, Biélorussie, Caucase, Asie centrale), confrontation avec l’OTAN, et préservation du régime interne face aux pressions extérieures perçues et à la dissidence.

Chaque priorité génère des cyberopérations cohérentes. Le maintien de puissance alimente l’espionnage stratégique (SVR contre les gouvernements occidentaux), l’influence électorale (ingérence 2016 aux US, campagnes européennes), et la démonstration de capacité (NotPetya). Le contrôle de l’étranger proche motive le ciblage massif de l’Ukraine (Gamaredon au quotidien, Sandworm en escalade), les opérations contre la Biélorussie et la Géorgie. La confrontation OTAN génère les attaques contre les ministères de la défense, les think tanks stratégiques, les ambassades. La préservation du régime alimente la surveillance des opposants, des journalistes, et la contre-ingérence.

Le cadre intégrateur est la **confrontation informationnelle** (*informatsionnoïe protivoborstvo*) : pour la doctrine russe, l’information, les réseaux et la psychologie de l’adversaire forment un seul terrain. Le mot « cyberguerre » y est d’ailleurs rare.

L’expression **« doctrine Gerasimov »**, très répandue, est à manier avec prudence. Elle a été forgée en 2013-2014 par le chercheur Mark Galeotti, à partir d’un article du chef d’état-major russe. Son auteur a regretté publiquement la formule : Gerasimov décrivait ce que, selon lui, l’Occident faisait. **« Guerre hybride »** est de même un terme surtout occidental. Commode pour décrire le mélange de sabotage, de cyber et d’influence, il ne désigne pas une doctrine russe officielle.

Ce qui reste solide est le fond : les textes russes placent les moyens non militaires au même rang que les moyens militaires, avant et pendant un conflit.

La conséquence opérationnelle majeure : **pas de séparation nette entre espionnage et action**. Un même service (le GRU notamment) mène simultanément de la collecte de renseignement, de la destruction, et de l’influence. Le renseignement collecté est utilisé pour des opérations d’influence (hack-and-leak — DNC 2016), pour du sabotage ciblé, ou pour préparer des opérations conventionnelles. Cette intégration est le trait le plus distinctif de la doctrine russe, comparée à la doctrine américaine où renseignement (NSA), militaire offensif (USCYBERCOM) et law enforcement (FBI) sont plus nettement séparés.

## 5.2 Le SVR : espionnage stratégique furtif

Le **SVR** (Служба внешней разведки — Service de Renseignement Extérieur) est le successeur post-soviétique du premier directorat du KGB. C’est le service russe chargé de l’espionnage stratégique — gouvernements étrangers, diplomatie, think tanks, grandes entreprises technologiques. Son style opérationnel est la **furtivité maximale** et le **long terme**.

Le groupe APT associé au SVR est **APT29** (Mandiant) / **Cozy Bear** (CrowdStrike) / **Midnight Blizzard** (Microsoft, anciennement NOBELIUM). APT29 est considéré comme l’un des trois ou quatre groupes APT les plus sophistiqués au monde. Ses caractéristiques opérationnelles se retrouvent dans chaque campagne : investissement massif en reconnaissance, infrastructure compartimentée (chaque cible a sa propre infrastructure C2), abus maîtrisé des services cloud légitimes, malware custom de haute qualité, et OPSEC quasi sans faute.

Les opérations emblématiques d’APT29 incluent **SolarWinds / SUNBURST** (2020, traité en détail au Ch.29), le **Microsoft corporate breach** de 2023-2024 (password spray sur un tenant test, pivot vers les emails de dirigeants Microsoft)[^midnight], les **campagnes de phishing OAuth** contre les diplomaties européennes (2022-2025), et les **ciblages continus des ministères des affaires étrangères** en Europe et en Amérique du Nord.

La tactique OAuth d’APT29 mérite une mention spécifique car elle illustre la modernité du tradecraft. Plutôt que de voler des mots de passe (détectable, temporaire), APT29 fait autoriser par la cible une application ou un appareil qui semble légitime. Si la cible accepte, l’application malveillante obtient un jeton de refresh qui permet un accès persistant sans mot de passe, contournant la MFA. La technique est silencieuse, résiste aux rotations de mot de passe, et peut persister des mois.

Une fois dans le tenant, il fait l’inverse : il détourne une application OAuth **existante** et trop permissive, comme chez Microsoft fin 2023. Changer le mot de passe de l’utilisateur ne suffit alors pas. Il faut révoquer les consentements, les secrets d’application et les jetons.

## 5.3 Le GRU : opérations militaires et destructives

Le **GRU** (Главное разведывательное управление — Direction du Renseignement Militaire, rebaptisé officiellement GU — Главное управление — en 2010 mais l’acronyme GRU reste largement utilisé) est le renseignement militaire. C’est, des trois services, celui qui assume le plus le sabotage et le bruit. Sa mission couvre le renseignement militaire classique, mais aussi le sabotage, les opérations d’influence, et les actions déstabilisatrices.

Trois unités GRU sont publiquement identifiées comme conduisant des cyberopérations.

**Unit 26165** conduit l’espionnage militaire et politique, avec un fort volet opérations d’influence. Le groupe APT associé est **APT28** (Mandiant) / **Fancy Bear** (CrowdStrike) / **Forest Blizzard** (Microsoft) / **Sofacy** (Kaspersky). APT28 est actif depuis au moins 2007 et a été au cœur de l’ingérence électorale américaine de 2016 (hack du DNC, publication via DCLeaks et WikiLeaks). Ses campagnes incluent également le hack du Bundestag allemand (2015), les attaques contre l’Agence Mondiale Antidopage (WADA, 2016), et l’exploitation massive de la vulnérabilité Outlook CVE-2023-23397 (2023) contre les organisations européennes.

**Unit 74455** conduit les opérations destructives. Le groupe APT associé est **Sandworm** (assignation initiale par iSight Partners devenu Mandiant) / **Seashell Blizzard** (Microsoft) / **BlackEnergy group** (historique) / **Voodoo Bear** (CrowdStrike). Sandworm est le seul groupe dont des cyberattaques ont, de façon publiquement documentée, coupé le courant : Ukraine en 2015, 2016 et octobre 2022 (Ch.21). Il est également responsable de **NotPetya** (2017, wiper mondial ~10 Mrd $), d’**Olympic Destroyer** (2018, Jeux Olympiques de Pyeongchang avec false flags Lazarus), et d’une série continue de wipers contre l’Ukraine depuis 2022 (HermeticWiper, CaddyWiper, AcidRain contre les modems satellite de Viasat KA-SAT).[^sandworm-doj][^apt44]

**Unit 29155** a été identifiée publiquement en 2024 par un avis conjoint d’une dizaine de pays. C’est une unité du GRU qui conduit des **opérations déstabilisatrices cyber-physiques** au soutien d’opérations clandestines plus larges (sabotages, assassinats, harcèlement). Le malware **WhisperGate** (wiper déployé contre l’Ukraine en janvier 2022, quelques semaines avant l’invasion) est attribué à cette unité — ce qui a nécessité une révision des attributions initiales qui pointaient parfois Sandworm. L’avis de septembre 2024 recense aussi plus de 14 000 balayages de domaines dans au moins 26 pays de l’OTAN et plusieurs pays de l’UE. Noms éditeurs : Cadet Blizzard (Microsoft), Ember Bear (CrowdStrike).

La distinction entre ces unités importe pour l’analyste : une opération destructive contre l’Ukraine peut être attribuée à Sandworm (74455), à Unit 29155, ou à une coopération entre les deux. L’attribution à la bonne unité précise le cadre doctrinal et les attentes futures.

## 5.4 Le FSB : sécurité intérieure et étranger proche

Le **FSB** (Федеральная служба безопасности — Service Fédéral de Sécurité) est le successeur principal du KGB pour les missions de sécurité intérieure, de contre-espionnage, et de surveillance des voisins proches. Ses cyberopérations débordent largement ce cadre : interception de communications étrangères, espionnage diplomatique et, depuis fin 2025, sabotage de l’énergie européenne.

Deux centres du FSB conduisent des cyberopérations publiquement attribuées. Chacun opère **plusieurs** modes opératoires.

![Organigramme : FSB, SVR et GRU, avec les unités et les groupes APT associés](../../../../assets/apt-menaces-persistantes-avancees-services-russes-structure.webp)

*Qui est rattaché à qui, selon le gouvernement britannique : FSB, SVR (APT29) et GRU (APT28, Sandworm). Le schéma ne montre que le Centre 16 du FSB. Image : ministère britannique des Affaires étrangères, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Russian_Intelligence_Services_Cyber_Structure.jpg), [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/).*

**Centre 16** (unité militaire 71330) est le centre de renseignement technique du FSB, qui combine interception radio et opérations cyber. Il opère au moins deux modes opératoires très différents.

Le premier est **Turla** / **Secret Blizzard** / **Venomous Bear**, tourné vers l’espionnage diplomatique et gouvernemental. C’est l’un des plus anciens groupes encore opérationnels : actif depuis au moins 2004 selon l’ANSSI, il a des parentés techniques qui remontent à la fin des années 1990 (Moonlight Maze). Son outil emblématique, **Snake** (ou **Uroburos**), est un implant noyau présent sur Windows, Linux et macOS.[^snake]

Le second est **Berserk Bear** / **Static Tundra** / **Ghost Blizzard** (l’ancien Dragonfly / Energetic Bear), qui vise l’énergie et les équipements réseau. Quatre agents russes ont été inculpés en mars 2022, dont trois officiers de ce centre pour ces campagnes.[^doj-fsb16]

**Ce que la France a révélé en juillet 2026.** Le C4 (ANSSI, COMCYBER, DGA, DGSE, DGSI) a publié un rapport sur Turla, le jour d’une attribution officielle par la France et l’UE.[^c4-turla][^fr-fsb16]

Ce rapport décrit une organisation très matérielle. Le Centre 16 s’appuie sur **onze centres d’interception** répartis en Russie, et l’orientation de leurs antennes suggère un partage géographique des cibles. L’**unité 61240**, près de Saint-Pétersbourg, est chargée de la France, à la fois en interception et en cyber. Elle entretient des liens avec des entreprises russes, dont AO AST et NPP Gamma.

Turla est également connu pour deux signatures opérationnelles remarquables. Premièrement, l’utilisation de **communications C2 par satellite** — détournement de liaisons satellite de FAI commerciaux pour masquer l’origine réelle du C2 (documenté par Kaspersky en 2015). Deuxièmement, le **détournement d’infrastructure d’autres groupes** — Turla a été observé en train d’utiliser l’infrastructure de groupes iraniens (OilRig) pour mener ses propres opérations, technique appelée « piggybacking » qui complique beaucoup l’attribution.

**Snake a été démantelé par le FBI en mai 2023** dans le cadre de l’**opération Medusa**. Le FBI a développé un outil qui, exploitant des fonctionnalités du malware lui-même, a pu envoyer des commandes aux implants Snake sur les machines infectées pour les rendre inopérants — sans interagir avec les systèmes eux-mêmes au-delà de la neutralisation du malware. Opération remarquable par sa technicité et par sa portée (machines infectées dans plus de 50 pays). Turla a continué ses opérations avec d’autres outils post-Snake.

**Centre 18** (Centre de sécurité de l’information, unité 64829) opère lui aussi deux ensembles, sans rapport technique entre eux.

**Gamaredon** / **Primitive Bear** / **Aqua Blizzard** cible massivement l’Ukraine depuis 2013-2014. Le SBU l’attribue à des officiers du FSB installés en Crimée. Son tradecraft est peu soigné, mais son volume énorme : phishing de masse, réinfection rapide après éradication, Telegram et tunnels Cloudflare pour le C2. C’est un bruit de fond continu plus qu’un opérateur furtif. Gamaredon est le marteau là où Turla est le scalpel.

**Star Blizzard** / **COLDRIVER** / **Callisto** vole les comptes de personnalités (parlementaires, chercheurs, journalistes, anciens du renseignement), avec parfois des fuites orchestrées ensuite. Deux membres ont été inculpés en décembre 2023, dont un officier du Centre 18.[^star-doj]

**Les cloisons bougent.** En 2025, ESET a vu des outils de Gamaredon relancer puis installer Kazuar, l’implant de Turla, sur des machines ukrainiennes : premier indice technique d’une coopération entre les deux centres.[^gamaredon-turla]

## 5.5 L’écosystème cybercriminel russophone : zone grise

Les groupes cybercriminels russophones (opérateurs ransomware, marchés dark web, services de blanchiment) opèrent sous une **tolérance tacite** de l’État russe tant qu’ils respectent deux règles implicites : ne pas cibler la CEI (Communauté des États Indépendants — Russie, Biélorussie, Kazakhstan, etc.), et coopérer ponctuellement avec les services si sollicités.

Cette tolérance produit une zone grise qui complique l’attribution. Un ransomware qui frappe un opérateur stratégique européen peut être :

- Purement criminel, opportuniste, sans implication étatique directe ;
- Criminel, mais avec un choix de cible orienté par un signal étatique (« frappez ces secteurs, pas ces autres ») ;
- Criminel façade, avec un opérateur étatique qui utilise le ransomware comme couverture pour une opération destructive (NotPetya prétendait être un ransomware — il était en réalité un wiper destructif, avec un écran de rançon pour masquer l’intention).

Les affaires emblématiques qui documentent cette zone grise :

**Conti** (groupe ransomware russophone actif 2019-2022) a été l’un des plus prolifiques de son époque. Le groupe a été fracassé par des fuites internes en 2022 après qu’il se soit publiquement rangé du côté russe dans la guerre ukrainienne — une personne se présentant comme ukrainienne a publié des dizaines de milliers de messages internes et du code source (« ContiLeaks »). Les communications révélaient des échanges évoquant le FSB, des consignes de ciblage alignées sur des priorités étatiques russes, et une structure organisationnelle plus hiérarchique que le profil cybercriminel standard. Après la dissolution publique de Conti, ses opérateurs se sont dispersés vers d’autres marques (BlackBasta, Black Suit, Karakurt).

**Evil Corp** est le cas le mieux documenté. En octobre 2024, la NCA britannique a décrit un groupe chargé par les services russes, avant 2019, de mener des attaques et de l’espionnage contre des pays de l’OTAN. Le beau-père de son chef, ancien officier du FSB, assurait la liaison et la protection.[^evilcorp]

**REvil / Sodinokibi** (groupe ransomware russophone actif 2019-2021) a conduit des opérations de grande ampleur (Kaseya MSP 2021, JBS 2021). Le groupe a été démantelé par les autorités russes en janvier 2022 (arrestation de 14 personnes) — dans un contexte de relation diplomatique Russie-US alors tendue mais pas rompue. Après l’invasion de l’Ukraine, la coopération avec Washington a cessé. Plusieurs condamnés ont été libérés en 2025, leur détention provisoire couvrant la peine.

**LockBit** a été le plus prolifique des RaaS jusqu’à l’opération Cronos (février 2024, NCA, FBI, Europol). Affaibli mais pas éteint : une version 5.0 est apparue en septembre 2025. LockBit a montré une discipline anti-CIS claire (geoblocking, désactivation sur systèmes russophones) — marqueur typique de l’écosystème.

**Écosystème actuel** : les marques passent, les personnes restent. ALPHV/BlackCat s’est sabordé en mars 2024, BlackBasta a implosé début 2025, Royal est devenu BlackSuit puis a été démantelé en juillet 2025. Le paysage à jour est dans le cours *Cartographie des écosystèmes cybercriminels*.

Pour l’analyste : l’origine russophone d’un rançongiciel ne prouve pas une implication de l’État. Évaluer un **spectre** : tolérance, tâches ponctuelles, direction. Et chercher des éléments précis (cible sans intérêt financier, données volées sans demande de rançon, clé de déchiffrement inexistante) avant de parler d’opération étatique.

## 5.6 Hacktivisme instrumentalisé

À côté du cybercrime toléré, la Russie soutient ou instrumentalise plusieurs collectifs présentés comme « hacktivistes ».

**KillNet** (depuis 2022) : DDoS pro-russe à fort effet médiatique, faible impact technique. Son fondateur se faisait appeler KillMilk ; son départ fin 2023 a fait éclater le groupe, qui a ensuite glissé vers des services payants. Aucun lien organique avec l’État n’a été établi publiquement.

**NoName057(16)** (actif depuis 2022) est plus technique que KillNet. Le groupe déploie un outil DDoS distribué (**DDosia Project**) qui recrute des volontaires via Telegram et les paie en cryptomonnaies pour participer à des attaques. L’outil télécharge régulièrement des listes de cibles depuis des serveurs centralisés. Démantèlement partiel en juillet 2025 (opération Eastwood, Europol et Eurojust)[^eastwood], puis reprise. En décembre 2025, la justice américaine a décrit le groupe comme un projet du **CISM**, un organisme créé sur ordre présidentiel.[^doj-hacktivistes-2] L’UE l’a sanctionné en décembre 2026.

![Bilan chiffré de l’opération Eastwood contre NoName057(16)](../../../../assets/apt-menaces-persistantes-avancees-operation-eastwood.webp)

*Bilan de l’opération Eastwood : plus de 100 serveurs perturbés, 9 mandats d’arrêt dont 2 exécutés, plus de 1 000 participants avertis de leur responsabilité pénale. Infographie : Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf), page 29 (recadrée).*

**Cyber Army of Russia Reborn (CARR) et Z-Pentest** : la même action judiciaire les présente comme fondés, financés et dirigés par le **GRU**. Ils ne se limitent pas au DDoS : ils manipulent des interfaces industrielles exposées sur Internet (eau aux États-Unis, en France et en Pologne). Le renseignement danois attribue à Z-Pentest le sabotage d’un réseau d’eau fin 2024 : pression modifiée, trois conduites rompues.[^dk-eau]

**IT Army of Ukraine** est symétrique côté ukrainien : mouvement de volontaires cyber internationaux, lancé publiquement par le vice-premier ministre Mykhailo Fedorov via Telegram en février 2022, conduisant des opérations DDoS et de hacktivisme contre des cibles russes. Zone grise similaire : coordination étatique explicite d’un mouvement de volontaires.

Ces mouvements brouillent la distinction « hacktivisme vs État ». L’alignement des cibles sur l’actualité diplomatique est un indice, pas une preuve : un militant sincère choisirait souvent les mêmes. Les éléments qui comptent sont le financement, le partage d’outils ou de données volées, et les ordres.

## 5.7 Réorganisations post-2022

L’invasion de l’Ukraine en février 2022 a eu des effets sur l’appareil cyber russe qu’il est utile de documenter.

**Augmentation massive du volume opérationnel** : intensification des attaques contre l’Ukraine (wipers multiples, Gamaredon en continu, Sandworm en escalade), augmentation du ciblage des alliés de l’Ukraine (Pologne, États baltes, OTAN en général), puis passage au sabotage hors d’Ukraine : énergie polonaise fin décembre 2025, attaque limitée contre l’énergie britannique en juin 2026. Londres et l’UE attribuent ces opérations au Centre 16 du FSB, et non au GRU.[^uk-energie]

**Professionnalisation de Unit 29155** : la publication de l’advisory de septembre 2024 a documenté l’existence et les capacités d’une unité jusque-là peu connue. Ses membres cyber sont décrits comme de jeunes officiers, encadrés par des chefs expérimentés et aidés par des cybercriminels connus.

**Le cybercrime russophone sous pression** : sanctions, saisies de cryptoactifs et opérations de police répétées (Cronos, Endgame) ont fragmenté l’écosystème. Les groupes se renouvellent plus vite, sans que le volume d’attaques baisse durablement.

**Durcissement de l’OPSEC** : post-invasion, plusieurs groupes russes ont adapté leur tradecraft. APT29 a intensifié ses campagnes OAuth et l’abus de services cloud légitimes. Sandworm a diversifié son malware (variants HermeticWiper, AcidRain contre Viasat).

La réponse occidentale a aussi changé d’échelle : en juillet 2026, l’UE et le Royaume-Uni ont adopté pour la première fois des sanctions cyber **en parallèle**, visant ensemble officiers, criminels, hacktivistes et entreprises de l’écosystème russe.[^ue-ecosysteme]

## 5.8 Fil rouge — BLACKOUT Épisode 3

> **⚡ BLACKOUT — Épisode 3 : le profil observé est-il compatible avec un service russe ?**
>
> Le CERT, après la phase de triage initial, confronte les TTP observées aux deux profils russes qui visent l’énergie : Sandworm (GRU) et Berserk Bear / Static Tundra (Centre 16 du FSB).
>
> **TTP observées sur BLACKOUT** :
>
> 1. Accès initial via exploitation d’appliance Ivanti (CVE-2023-46805 puis CVE-2024-21887).
> 1. Persistence via DLL sideloading dans une application de supervision.
> 1. Mouvement latéral via PsExec et Kerberoasting (credentials de compte de service avec SPN faible).
> 1. Pivot vers OT via un poste d’ingénierie double-connecté.
> 1. C2 par beaconing HTTPS avec jitter (27 min ± 3 min).
> 1. Pas de malware custom identifié à ce stade.
> 1. Aucune action destructive ou exfiltration visible.
>
> **Profil Sandworm typique** (campagnes documentées 2015-2026) :
>
> - Accès initial : mix supply chain, exploitation edge, phishing ciblé — l’exploitation Ivanti est plausible.
> - Persistence : services Windows, tâches planifiées, parfois DLL sideloading — compatible.
> - Mouvement latéral : PsExec, WMI, Mimikatz, Kerberoasting — compatible.
> - Ciblage OT : signature historique de Sandworm — très compatible.
> - C2 : HTTPS avec beaconing — compatible, mais les patterns spécifiques de Sandworm (jitter, intervalles) varient selon les campagnes.
> - Malware custom : **Sandworm utilise typiquement du malware custom** (Industroyer, CaddyWiper, HermeticWiper, wipers, backdoors). L’absence de malware custom est un **léger décalage** avec le profil Sandworm classique.
> - Action destructive : signature Sandworm, mais absent ici (ce qui serait compatible avec une phase de pré-positionnement préalable à l’activation).
>
> **Profil Berserk Bear / Static Tundra** (Centre 16 du FSB) :
>
> - Accès par équipements réseau et pare-feu (Cisco Smart Install, FortiGate), vol de configurations — **cohérent avec une porte d’entrée edge**.
> - Accès conservés des années dans l’énergie sans action — **très cohérent avec le silence observé**.
> - Peu de code propre, outils publics, comptes valides — **cohérent**.
> - Passage au sabotage en Pologne fin 2025 : l’absence d’effet aujourd’hui ne garantit rien pour demain.
>
> **Cohérences fortes** : ciblage énergie, pivot OT, patience opérationnelle, contexte géopolitique (conflit ukrainien en cours, tensions énergétiques).
>
> **Décalages notables** : pas de malware custom Sandworm identifié, exploitation Ivanti surtout documentée chez des acteurs chinois, C2 relativement standard.
>
> **Diagnostic intermédiaire CERT** : l’hypothèse russe est **plausible**, et elle recouvre **deux services** aux intentions différentes. L’erreur serait d’écrire « Sandworm » par réflexe dès qu’un incident touche l’énergie. Il faut tester les autres hypothèses, notamment chinoises (Volt Typhoon).
>
> Le CERT passe à l’examen du profil chinois (Partie III).

[^midnight]: Microsoft, [attaque de Midnight Blizzard contre Microsoft](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard), 19 janvier 2024.
[^sandworm-doj]: Département de la Justice, [six officiers du GRU inculpés](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and), octobre 2020.
[^apt44]: Mandiant, [APT44, alias Sandworm](https://cloud.google.com/blog/topics/threat-intelligence/apt44-unearthing-sandworm), 2024.
[^snake]: CISA et partenaires, [le malware Snake du FSB](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-129a), 9 mai 2023.
[^eastwood]: Eurojust, [opération contre NoName057(16)](https://www.eurojust.europa.eu/news/hacktivist-group-responsible-cyberattacks-critical-infrastructure-europe-taken-down), 16 juillet 2025.
[^doj-fsb16]: Département de la Justice, [quatre agents russes inculpés pour des attaques contre l'énergie](https://www.justice.gov/archives/opa/pr/four-russian-government-employees-charged-two-historical-hacking-campaigns-targeting-critical), 24 mars 2022.
[^c4-turla]: C4 / CERT-FR, [ciblage d'entités françaises au moyen de Turla](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-004/), CERTFR-2026-CTI-004, 13 juillet 2026.
[^fr-fsb16]: Ministère de l'Europe et des Affaires étrangères, [attribution à la Russie d'activités d'espionnage](https://www.diplomatie.gouv.fr/en/presse-et-ressources/decouvrir-et-informer/actualites/attribution-a-la-russie-d-activites-cyber-malveillantes-a-des-fins-d-espionnage-en-france), 13 juillet 2026.
[^star-doj]: Département de la Justice, [deux Russes inculpés, dont un officier du FSB](https://www.justice.gov/archives/opa/pr/two-russian-nationals-working-russias-federal-security-service-charged-global-computer), 7 décembre 2023.
[^gamaredon-turla]: ESET, [Gamaredon et Turla collaborent](https://www.welivesecurity.com/en/eset-research/gamaredon-x-turla-collab/), 19 septembre 2025.
[^evilcorp]: Gouvernement britannique, [sanctions contre Evil Corp](https://www.gov.uk/government/news/uk-sanctions-members-of-notorious-evil-corp-cyber-crime-gang-after-lammy-calls-out-putins-mafia-state), 1er octobre 2024.
[^doj-hacktivistes-2]: Département de la Justice, [actions contre CARR et NoName057(16)](https://www.justice.gov/opa/pr/justice-department-announces-actions-combat-two-russian-state-sponsored-cyber-criminal), 9 décembre 2025.
[^dk-eau]: Renseignement militaire danois (FE), [la Russie responsable de cyberattaques contre le Danemark](https://www.fe-ddis.dk/globalassets/fe/dokumenter/2025/-russia-responsible-for-cyber-attacks-.pdf), 18 décembre 2025.
[^uk-energie]: Infosecurity Magazine, [Londres attribue au Centre 16 du FSB une attaque contre l'énergie](https://www.infosecurity-magazine.com/news/uk-fsb-centre-16-energy-cyber/), décembre 2026 ; [déclaration française de solidarité](https://uk.diplomatie.gouv.fr/en/paris-expresses-its-solidarity-uk-after-it-attributes-cyber-attack-fsb-centre-16).
[^ue-ecosysteme]: SEAE, [l'UE adopte son plus important paquet de sanctions cyber](https://www.eeas.europa.eu/eeas/exposing-russias-malicious-cyber-ecosystem-eu-adopts-its-biggest-cyber-sanctions-package_en), juillet 2026.

-----
