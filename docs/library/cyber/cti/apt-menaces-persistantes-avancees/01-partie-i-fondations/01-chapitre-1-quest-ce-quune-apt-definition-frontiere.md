---
title: 'Chapitre 1 — Qu’est-ce qu’une APT : définition, frontières, typologies'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 1.1 Définition opérationnelle : Advanced, Persistent, Threat

Le terme **APT** (Advanced Persistent Threat) désigne un adversaire qui mène des intrusions ciblées, durables et adaptatives, le plus souvent pour le compte d’un État ou avec son appui. Le terme vient de l’US Air Force, vers 2006, pour parler d’intrusions chinoises sans nommer la Chine dans un cadre non classifié. Chaque mot compte, et chacun corrige une erreur d’interprétation fréquente.

**Advanced** ne signifie pas forcément « zero-day » ou « malware jamais vu ». Beaucoup d’APT réussissent avec des credentials volés, des vulnérabilités connues non patchées, ou du Living off the Land quasi exclusif (Volt Typhoon est l’exemple canonique). Ce qui est « advanced », c’est la combinaison de quatre éléments : **capacité d’adaptation** (l’attaquant change de TTP quand il est détecté), **tradecraft mature** (OPSEC, évasion, persistence multi-couches), **ressources conséquentes** (temps, budget, opérateurs formés, infrastructure renouvelable), et **renseignement préalable** sur la cible (reconnaissance, HUMINT, collection passive en amont).

**Persistent** signifie que l’objectif n’est pas un coup unique. L’adversaire investit dans la persistence — backdoors multiples, accès redondants, mécanismes de réinfection si éjecté. Le **dwell time** est le temps écoulé entre la compromission initiale et la détection.

La **médiane générale** du dwell time est passée de 205 jours en 2014 à 10 jours en 2023, puis 11 en 2024 et 14 en 2025.[^mtrends] Elle trompe pourtant, parce que les rançongiciels se signalent d’eux-mêmes et la tirent vers le bas. Une intrusion d’espionnage reste bien plus longtemps invisible.

Les cas documentés donnent un meilleur ordre de grandeur. Les intrusions liées à la porte dérobée BRICKSTORM ont duré 393 jours en moyenne. Volt Typhoon a occupé plus de 300 jours la compagnie d’électricité de Littleton (Massachusetts), et au moins cinq ans certains autres réseaux américains.

La conséquence est très pratique : beaucoup d’organisations conservent 90 jours de journaux. L’accès initial est alors hors de portée de l’enquête.

**Threat** rappelle qu’on parle d’une menace intentionnelle, dirigée par des humains. Des opérateurs prennent des décisions en temps réel, adaptent leur approche aux contre-mesures de la victime, et ont des objectifs stratégiques définis par un commanditaire — un service de renseignement, un état-major militaire, ou un appareil gouvernemental. Cette dimension humaine distingue l’APT d’un malware automatisé ou d’un ransomware opportuniste.

La définition opérationnelle qui en résulte : une APT est un **intrusion set** suivi dans le temps, caractérisé par une victimologie cohérente, des TTP stables ou évoluant lentement, une infrastructure réutilisée, et dont les objectifs s’inscrivent dans l’agenda stratégique d’un État — directement (opérateur interne à un service) ou indirectement (contractor, proxy, hacktiviste instrumentalisé).

## 1.2 APT vs cybercriminalité vs hacktivisme vs insider

Les différences structurantes entre les classes de menaces sont résumées dans le tableau suivant. Elles ne sont pas absolues — les frontières s’estompent, on y reviendra — mais elles fixent les repères de base.

|Critère                |APT (étatique)                                       |Cybercriminel              |Hacktiviste                  |Insider                      |
|-----------------------|:---------------------------------------------------:|:-------------------------:|:---------------------------:|:---------------------------:|
|Motivation             |Espionnage, sabotage, influence, pré-positionnement  |Profit financier           |Idéologie, réputation        |Vengeance, profit, négligence|
|Sponsor                |État, proxy, contractor                              |Autonome ou groupe organisé|Groupe idéologique           |Employé/contractant          |
|Temporalité            |Mois à années                                        |Jours à semaines           |Ponctuel                     |Variable                     |
|Sélection cibles       |Très ciblé (secteur, organisation)                   |Opportuniste ou semi-ciblé |Symboles politiques          |Leur propre organisation     |
|OPSEC                  |Très élevé (furtivité maximale)                      |Variable                   |Faible à moyen               |Variable                     |
|Tolérance au bruit     |Très faible                                          |Moyenne (smash & grab)     |Haute (cherche la visibilité)|Variable                     |
|Critère de succès      |Accès maintenu, données exfiltrées, effet stratégique|Monétisation rapide        |Impact médiatique            |Dommage ou gain personnel    |
|Adaptation aux défenses|Systématique                                         |Parfois                    |Rare                         |Aucune                       |

Les frontières sont floues, et c’est ce qui rend l’analyse intéressante.

**APT41** (Chine) mène à la fois des opérations d’espionnage au profit du MSS et des opérations criminelles pour le compte personnel de ses membres, ce que documentent les inculpations américaines de 2020. **Lazarus** (DPRK) brouille la frontière autrement : il vole des cryptomonnaies pour l’État. La méthode est criminelle, la finalité et l’opérateur sont étatiques.

Les **groupes de rançongiciel russophones** bénéficient d’une tolérance tant qu’ils épargnent la CEI. Certains liens avec les services sont documentés : des messages internes de Conti évoquent le FSB (2022), et la NCA britannique a décrit les relations d’Evil Corp avec le FSB, le SVR et le GRU (2024). Conti (2022) puis BlackBasta (2025) ont disparu, mais leurs membres se sont redéployés ailleurs.

Pour les **hacktivistes pro-russes**, le lien n’est plus une simple hypothèse dans deux cas. En décembre 2025, la justice américaine a décrit **Cyber Army of Russia Reborn / Z-Pentest** comme fondé, financé et dirigé par le GRU, et **NoName057(16)** comme le projet d’un organisme créé par le Kremlin (CISM).[^doj-hacktivistes] Côté iranien, Handala, Homeland Justice ou CyberAv3ngers sont des **personas**, c’est-à-dire des façades tenues par le MOIS ou les Gardiens de la révolution (Ch.13).

Les **outils circulent** aussi d’un monde à l’autre. Des outils d’espionnage chinois ont été vus dans des attaques par rançongiciel (NailaoLocker, RA World), tandis qu’Andariel et Moonstone Sleet (DPRK) ont coopéré avec Play et Qilin.

Ces zones grises sont traitées au Ch.15 et analysées au Ch.25. Pour l’analyste opérationnel, la règle est simple : **ne pas confondre méthode et finalité**. Un ransomware qui chiffre un hôpital peut être motivé par le profit, l’influence, ou la déstabilisation — la méthode ne détermine pas l’intention.

## 1.3 Typologie d’objectifs APT

Les APT poursuivent cinq grands types d’objectifs, souvent combinés dans une même opération ou une même campagne.

Le **cyberespionnage** est l’objectif le plus courant en volume. Il vise la collecte de données stratégiques : propriété intellectuelle industrielle (semiconducteurs, aéronautique, pharmaceutique), plans militaires, communications diplomatiques, positions de négociation, secrets commerciaux, données personnelles de cibles d’intérêt (dissidents, journalistes, diplomates). L’espionnage cyber remplace ou complète les méthodes traditionnelles (HUMINT, SIGINT). APT29 (Russie/SVR) en est l’archétype sophistiqué ; APT10 (Chine/MSS) en est l’archétype massif.

Le **pré-positionnement** est l’objectif stratégique le plus inquiétant. Il consiste à maintenir un accès dormant dans des infrastructures critiques — énergie, eau, télécoms, transport — pour une activation future en cas de conflit. L’opération ne vise pas l’exfiltration ni le sabotage immédiat ; elle vise à disposer d’un levier. **Volt Typhoon** (Chine, traité au Ch.22 et Ch.31) en est le cas d’école moderne. Côté russe, c’est surtout le Centre 16 du FSB (Berserk Bear, Static Tundra) qui a constitué des accès durables dans l’énergie occidentale ; il est passé au sabotage en Pologne en décembre 2025 (Ch.21).

Le **sabotage** vise à endommager ou détruire des systèmes.

- **NotPetya** (Sandworm, 2017) : environ 10 milliards de dollars de dégâts mondiaux.[^notpetya-wired]
- **Industroyer** (Sandworm, 2016) : coupure de courant à Kiev par manipulation des protocoles industriels.
- **Shamoon** (Iran, 2012) : environ 30 000 postes de Saudi Aramco effacés.
- **Énergie polonaise** (décembre 2025) : plus de 30 parcs éoliens et solaires et une centrale de cogénération, avec des équipements industriels rendus inutilisables.
- **Froid commercial en France** (octobre 2026) : environ 700 magasins touchés, au moins 15 départs de feu. Premier sabotage de cette ampleur attribué à l’Iran en France.

Le sabotage cyber produit donc des effets physiques directs, ou une paralysie de plusieurs semaines quand il se limite au système d’information.

L’**influence** et la **désinformation** manipulent l’opinion et déstabilisent politiquement. L’**ingérence électorale** de 2016 aux US (APT28 — DNC hack, puis publication coordonnée via WikiLeaks et DCLeaks) est le cas fondateur. Les campagnes russes contre les élections européennes, la campagne chinoise sur les réseaux sociaux occidentaux, les opérations iraniennes contre les diasporas sont la suite contemporaine. Le hack-and-leak (vol de données + publication orchestrée) est devenu un instrument standard de la guerre cognitive.

Le **financement** est l’objectif le plus caractéristique de la DPRK, mais d’autres acteurs l’emploient ponctuellement. **Lazarus** vole des crypto-actifs pour financer le programme nucléaire et balistique nord-coréen (Ch.30). Des opérateurs iraniens (Pioneer Kitten) revendent aussi leurs accès à des groupes de rançongiciel. Ce mélange cybercrime/action étatique brouille les catégorisations classiques.

Ces objectifs ne sont pas exclusifs. Une opération APT29 classique combine espionnage (exfiltration de documents) et pré-positionnement (maintien d’accès). Une campagne Sandworm peut combiner espionnage (reconnaissance OT) et sabotage (wiper). L’analyste lit les TTP pour inférer les objectifs — et inversement, connaître les objectifs oriente l’investigation.

**Un sixième cas à garder en tête : l’accès au service d’autrui.** Des équipes (« courtiers d’accès ») compromettent en masse puis transmettent l’accès à un service ou à un autre groupe. L’ANSSI décrit ainsi Houken, vu en France fin 2024. Le premier intrus n’est alors pas celui qui exploite le renseignement.

## 1.4 Le vocabulaire terrain

Le vocabulaire APT a des nuances que les débutants confondent régulièrement. Les préciser évite des contresens d’analyse.

Un **intrusion set** est un ensemble d’activités malveillantes regroupées par TTP, infrastructure et victimologie communes. L’ANSSI parle de **mode opératoire d’attaque (MOA)**. C’est ce que les vendors appellent un « groupe APT » (APT29, Sandworm, etc.), mais c’est un **regroupement analytique**, pas forcément une seule équipe.

La différence entre le mode opératoire et l’organisation mérite un exemple. Turla est un MOA ; le Centre 16 du FSB est l’organisation qui l’opère. Or **une organisation peut avoir plusieurs MOA** : le même Centre 16 est aussi derrière Berserk Bear / Static Tundra. L’inverse existe : **un MOA peut recouvrir plusieurs organisations**, comme Salt Typhoon, qui regroupe l’activité de plusieurs entreprises chinoises au service du MSS et de l’armée.

Les **outils partagés** ajoutent une difficulté. PlugX ou ShadowPad circulent entre de nombreux groupes chinois : retrouver l’outil ne désigne pas le groupe.

Un **cluster** est un regroupement préliminaire, pas encore attribué ou pas encore formellement promu au rang de groupe nommé. Mandiant utilise le préfixe **UNC** (Uncategorized) : UNC2452 était le cluster initial avant son identification comme APT29 dans l’affaire SolarWinds. Microsoft utilise **Storm-xxxx** (autrefois **DEV**) pour la même idée. Promouvoir un cluster en groupe nommé exige une convergence suffisante de TTP, d’infrastructure et d’objectifs dans le temps.

Une **campaign** (campagne) est une série d’intrusions liées par un objectif commun sur une période donnée. Une campagne peut être conduite par un seul groupe APT (campagne APT29 contre les ministères européens des affaires étrangères en 2023-2024) ou par plusieurs (campagne de ciblage des MSP — Managed Service Providers — impliquant APT10 et APT41 autour de 2016-2018).

Les **TTP** (Tactics, Techniques, Procedures) décrivent le « comment » de l’attaquant. Les **tactiques** sont les objectifs à haut niveau (gagner un foothold, établir la persistence). Les **techniques** sont les méthodes générales (phishing, DLL sideloading). Les **procédures** sont les implémentations spécifiques (utilisation d’un document Word avec une macro VBA spécifique, obfuscation par une méthode particulière). Les TTP sont plus durables que les IoC : un attaquant change facilement un hash de malware, rarement son tradecraft profond.

Le **tradecraft** est le savoir-faire opérationnel global : OPSEC, TTP, habitudes, réflexes, style. Un tradecraft mature est un marqueur d’acteur étatique professionnel. Reconnaître un tradecraft (la façon dont Turla compartimente son infrastructure, la manière dont APT29 abuse des services cloud légitimes) est l’un des exercices les plus sophistiqués de l’analyse CTI.

Les **IoC** (Indicators of Compromise) sont les artefacts techniques ponctuels : hash de fichier, adresse IP, domaine, clé de registre, chaîne de caractères. Les IoC vieillissent très vite (hash changé à chaque nouvelle compilation, IP brûlée dès qu’elle est signalée). Leur valeur tactique est immédiate, leur valeur stratégique est faible — d’où la **Pyramide de la Douleur** (David Bianco) qui hiérarchise les indicateurs par coût pour l’attaquant : les TTP sont tout en haut (coût élevé pour changer), les hashs sont tout en bas (coût nul). Cette pyramide structure toute la défense moderne (voir Ch.3).

## 1.5 Le naming chaos : conventions par vendor

L’un des premiers obstacles de l’apprenant est le **naming chaos** : un même acteur peut avoir 5 à 10 noms différents selon le vendor CTI qui le désigne. Il n’existe pas d’autorité centrale de nommage — chaque éditeur utilise sa propre convention.

**Mandiant** (Google Cloud) utilise historiquement **APTxx** (pour les groupes étatiques attribués : APT28, APT29, APT41), **UNCxxx** (pour les clusters en attente), **FINxx** (pour les groupes financièrement motivés : FIN7, FIN8), et **TEMP.xxx** (préfixe temporaire).

**CrowdStrike** utilise des **animaux par pays** : Bear (Russie — Fancy Bear = APT28, Cozy Bear = APT29), Panda (Chine — Wicked Panda = APT41, Stone Panda = APT10), Chollima (DPRK — Stardust Chollima = APT38, Velvet Chollima = Kimsuky / APT43), Kitten (Iran — Charming Kitten = APT35, Fox Kitten), Jackal (hacktivisme), Buffalo (Vietnam — Ocean Buffalo = APT32), Crane (Corée du Sud), Tiger (Inde), Leopard (Pakistan), Wolf (Turquie), Spider (cybercrime — Scattered Spider, Wizard Spider).

**Microsoft** a refondu sa convention en 2023[^noms-ms] autour de **thèmes météo**. Le second mot dit l’origine ou le type d’acteur :

- **États** : Blizzard (Russie), Typhoon (Chine), Sleet (DPRK), Sandstorm (Iran), Cyclone (Vietnam), Dust (Turquie), Hail (Corée du Sud), Rain (Liban).
- **Tempest** : criminalité à but financier (Octo Tempest = Scattered Spider).
- **Tsunami** : entreprises privées offensives (Night Tsunami = NSO, Carmine Tsunami = QuaDream).
- **Flood** : opérations d’influence (Neva Flood = Storm-1516).
- **Storm-xxxx** : groupe **en cours de caractérisation**, quelle que soit sa nature. Storm-0558 est ainsi devenu Antique Typhoon.

Exemples : Midnight Blizzard = APT29, Forest Blizzard = APT28, Seashell Blizzard = Sandworm, Secret Blizzard = Turla, Ghost Blizzard = Berserk Bear, Brass Typhoon = APT41, Silk Typhoon = Hafnium, Diamond Sleet = Lazarus, Sapphire Sleet = BlueNoroff, Emerald Sleet = Kimsuky, Mint Sandstorm = APT35, Hazel Sandstorm = APT34.

**Kaspersky** utilise des noms variables et créatifs (Turla, Equation Group, BlueNoroff, ProjectSauron) sans convention systématique.

**Secureworks** (racheté par Sophos en 2025) utilise des **métaux par origine** : Bronze (Chine — Bronze Butler = Tick, Bronze President = Mustang Panda), Iron (Russie — Iron Ritual = APT29, Iron Twilight = APT28), Cobalt (Iran — Cobalt Gypsy = APT34), Nickel (DPRK — Nickel Academy = Lazarus), Tin (Vietnam), Gold (cybercriminalité).

**Palo Alto Networks / Unit 42** utilise des **constellations par origine** : Taurus (Chine — Stately Taurus = Mustang Panda, Insidious Taurus = Volt Typhoon), Ursa (Russie — Fighting Ursa = APT28, Pensive Ursa = Turla), Pisces (DPRK — Alluring Pisces = BlueNoroff, Jumpy Pisces = Andariel), Serpens (Iran — Agonizing Serpens = Agrius), Libra (cybercriminalité).

L’**Annexe C** consolide les correspondances. Pour l’opérationnel : quand vous lisez un rapport, notez systématiquement le mapping vers APTxx (Mandiant) ou vers le nom Microsoft — ce sont les conventions les plus largement partagées.

**Trois précautions de lecture** :

- Une équivalence entre éditeurs est presque toujours **approximative** : chacun ne voit que ses clients et trace ses propres frontières. Google, par exemple, distingue UNC5221 de Silk Typhoon, que d’autres rapprochent.
- Noter l’équivalence **avec sa source et sa date** : un même nom peut être scindé ou fusionné plus tard.
- Depuis juin 2025, Microsoft et CrowdStrike publient une table de correspondance commune, rejoints par Google et Palo Alto Networks. Elle aide à traduire ; elle ne crée pas de norme.

## 1.6 État des lieux quantitatif

Plusieurs centaines de groupes APT sont suivis publiquement par l’écosystème CTI mondial. L’ordre de grandeur :

- **MITRE ATT&CK Groups** répertorie 182 groupes documentés publiquement (décembre 2026).[^attack-groupes]
- **Malpedia** (Fraunhofer FKIE) référence plusieurs centaines de familles de malware attribuées à des acteurs étatiques.
- **CrowdStrike** déclare suivre plus de 280 adversaires nommés (Global Threat Report 2026).
- **Mandiant / Google** suit plusieurs milliers de clusters, dont la grande majorité reste au stade UNC.
- **Microsoft** publie une [table d’équivalences](https://learn.microsoft.com/en-us/unified-secops/microsoft-threat-actor-naming) de ses acteurs nommés, mise à jour en continu.

Deux implications pour l’analyste. La première : même un expert ne peut pas connaître en profondeur tous les groupes. La discipline consiste à **maîtriser les 30-40 groupes les plus actifs** (couverts par ce cours), puis à savoir **rechercher efficacement** les autres sur Mandiant, Microsoft TI, MITRE ATT&CK, Malpedia. La seconde : le nombre croît chaque année. La prolifération des capacités offensives (Ch.25) produit une fragmentation des acteurs — plus de contractors, plus de clusters éphémères, plus de difficultés d’attribution.

## 1.7 Fil rouge — BLACKOUT Épisode 1

> **⚡ BLACKOUT — Épisode 1 : la détection**
>
> **J+42** depuis la compromission initiale (inconnue à ce stade).
>
> Le SOC de l’opérateur énergie européen reçoit une alerte de l’EDR sur un **poste d’ingénierie OT** situé sur un site de supervision en France. L’alerte indique un comportement anormal : `rundll32.exe` exécute une DLL non signée située dans `C:\ProgramData\Supervision\plugins\`, et un beaconing HTTPS régulier (toutes les 27 minutes, avec un jitter de ±3 minutes) vers un domaine hébergé derrière Cloudflare.
>
> Le poste en question est un **double-connecté** : interface 1 sur le réseau IT bureautique (pour les mises à jour, les sessions administrateur), interface 2 sur le réseau de supervision SCADA. C’est un jump host typique — le point le plus sensible de l’architecture, par construction.
>
> L’ingénieur SOC monte l’incident au CERT mandaté (un CERT privé français, qualifié PRIS par l’ANSSI, la qualification des prestataires de réponse aux incidents). Les premières observations du CERT en triage rapide :
>
> - Persistence via DLL sideloading d’une application de supervision légitime (`SupervisionCenter.exe` charge `plugin_common.dll` à chaque démarrage — la DLL est normalement signée, celle-ci ne l’est pas).
> - Pas de malware custom identifié après un scan initial — le C2 passe par HTTPS vers un domaine d’apparence légitime.
> - Pas de ransomware, pas d’exfiltration massive visible dans les logs réseau encore disponibles, pas de modification détectée sur les automates eux-mêmes.
>
> **Premier diagnostic du CERT** : « Rien n’oriente à ce stade vers un cybercriminel, un hacktiviste ou un incident opportuniste. Le ciblage d’un poste OT, la persistence discrète, l’absence d’action visible, la patience — tous les signaux évoquent une APT en phase de reconnaissance ou de pré-positionnement. La question est : lequel, et pour quoi faire ? »
>
> Le dossier BLACKOUT commence. Il faudra traverser les six parties suivantes pour le comprendre.

[^mtrends]: Mandiant, [M-Trends 2024](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2024) et [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).
[^notpetya-wired]: Wired, [*The Untold Story of NotPetya*](https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/), 2018.
[^noms-ms]: Microsoft, [convention de nommage des acteurs](https://learn.microsoft.com/en-us/defender-xdr/microsoft-threat-actor-naming).
[^attack-groupes]: MITRE ATT&CK, [liste des groupes](https://attack.mitre.org/groups/).
[^doj-hacktivistes]: Département de la Justice, [actions contre CARR et NoName057(16)](https://www.justice.gov/opa/pr/justice-department-announces-actions-combat-two-russian-state-sponsored-cyber-criminal), 9 décembre 2025.

-----
