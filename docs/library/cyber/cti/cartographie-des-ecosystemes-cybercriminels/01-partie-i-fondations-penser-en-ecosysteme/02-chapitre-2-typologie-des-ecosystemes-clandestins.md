---
title: Chapitre 2 — Typologie des écosystèmes clandestins
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - 'Partie I — Fondations : penser en écosystème'
  - index.md
---

## 2.1 Écosystèmes purement cybercriminels

La première catégorie, la plus courante, est celle des écosystèmes motivés exclusivement par le profit financier. Les acteurs opèrent selon une logique de marché : ils cherchent le meilleur ratio profit/risque, changent de cibles et de méthodes en fonction des opportunités, et coopèrent avec quiconque peut apporter de la valeur sans considération idéologique ou politique.

La structure de ces écosystèmes est typiquement modulaire : les acteurs sont remplaçables, les relations sont transactionnelles, et la loyauté dépend de la rentabilité. Quand un affilié RaaS trouve une plateforme plus avantageuse (meilleur partage des revenus, meilleur outil, meilleur support), il migre. Quand un IAB est arrêté, un autre prend sa place sur le forum. Cette modularité est à la fois la force (résilience) et la faiblesse (fragilité de la confiance) de ces écosystèmes.

Quelques marques jalonnent l'histoire récente du ransomware, et chacune illustre une façon différente de finir.

**LockBit** a résisté le plus longtemps. Son infrastructure est saisie en février 2024 (opération Cronos), et son opérateur Dmitri Khorochev (*Khoroshev*) nommé publiquement en mai 2024. Un an plus tard, son panel d'affiliés est piraté et publié.[^lockbit-panel] Une version 5.0 relance les attaques en septembre 2025,[^lockbit5] mais le groupe est sorti des dix premiers au troisième trimestre 2026.[^cp-t3] **Conti** s'est désagrégé en 2022 après la fuite de ses messages internes, et ses membres se sont redéployés dans plusieurs groupes : Black Basta, Royal devenu BlackSuit, Karakurt. **ALPHV/BlackCat**, perturbé par le FBI en décembre 2023, a disparu en mars 2024 en gardant la rançon de Change Healthcare sans payer l'affilié : un *exit scam*. En 2026, les marques dominantes s'appellent **Qilin**, **The Gentlemen** et **Akira**, dans un marché de plus en plus éclaté (voir Ch.16).

Le ransomware n'est pas le seul écosystème de ce type. Le **carding** fait vivre des marchés de cartes bancaires volées, avec leurs adresses de livraison relais (*drops*) et leurs mules. La **fraude au président et au faux fournisseur** (BEC, *Business Email Compromise*) repose davantage sur l'ingénierie sociale que sur la technique pure. Elle implique néanmoins un véritable écosystème de spécialistes : créateurs de comptes, spécialistes de l'e-mail, mules financières, blanchisseurs.

## 2.2 Écosystèmes hybrides crime/finance

La deuxième catégorie se situe à l'intersection de la cybercriminalité et de la criminalité financière traditionnelle. Ces écosystèmes combinent des compétences techniques (compromission de systèmes, manipulation de plateformes numériques) avec des mécanismes de blanchiment et de fraude financière qui impliquent le monde physique (sociétés écrans, immobilier, mules bancaires, comptes offshore).

Les cryptoscams en sont l'illustration la plus visible : faux projets DeFi, *rug pulls* de tokens frauduleux, arnaques à l'investissement avec mise en confiance. Ces dernières, le *romance baiting*, ont longtemps été appelées *pig butchering*, un terme que les services de police abandonnent parce qu'il humilie les victimes.

Toutes mobilisent une chaîne qui va du développeur web (qui crée le site crédible) au community manager (qui recrute les victimes via Telegram et réseaux sociaux), puis au gestionnaire de wallets (qui centralise les fonds), et enfin au réseau de mules et sociétés écrans (qui convertit la crypto en fiat). L'écosystème est cybercriminel par ses vecteurs d'attaque mais financier par ses objectifs et ses mécanismes de monétisation.

**Le cas d'école : les complexes d'arnaques d'Asie du Sud-Est.** C'est aujourd'hui l'écosystème hybride le plus lourd, et il ne ressemble pas au cliché du hacker russophone. Ce sont d'abord des **lieux physiques** : des bâtiments fermés, surtout au Cambodge, en Birmanie et au Laos, où des personnes victimes de traite escroquent sous la contrainte.

La façade, elle, peut être un **conglomérat**. En octobre 2025, la justice américaine a inculpé le président du Prince Group, actif dans l'immobilier et la finance, et visé la confiscation d'environ 127 271 bitcoins, soit 15 milliards de dollars.[^prince-doj] Arrêté au Cambodge, il a été remis à la Chine en janvier 2026.[^prince-chine]

Autour de ces centres s'est formée une économie de services à part entière. Les plateformes dites « de garantie » (Huione, Xinbi, Tudou) mettent en relation, sur Telegram, escrocs, blanchisseurs, vendeurs de données et de matériel (voir Ch.20). L'hébergement a aussi ses spécialistes : Funnull achetait en gros des adresses IP chez de grands fournisseurs cloud pour les revendre à des centaines de milliers de sites d'arnaque.[^funnull]

La frontière avec l'escroquerie financière classique est parfois ténue. Le critère distinctif est la centralité du vecteur numérique : si le cyber est le moyen principal de l'opération (pas un simple canal de communication), l'écosystème relève de cette catégorie.

## 2.3 Écosystèmes para-étatiques

La troisième catégorie est celle des acteurs qui opèrent dans une zone grise entre criminalité et intérêts étatiques. Ces écosystèmes se caractérisent par une tolérance étatique explicite ou implicite, un alignement partiel des cibles avec les intérêts géopolitiques du pays d'origine, et une porosité entre activités criminelles (lucratives) et activités alignées sur les priorités de l'État (collecte de renseignement, sabotage, influence).

Les exemples les mieux documentés sont des groupes russophones. Le mécanisme de base est bien connu : les autorités russes ne poursuivent pas les cybercriminels qui respectent une règle informelle, ne pas cibler la Russie ni les pays de la CEI. Cette tolérance crée un espace dans lequel des individus peuvent mener des opérations lucratives tout en rendant occasionnellement service à l'État.

Recorded Future décrit désormais une « impunité contrôlée » : l'État ne se contente plus de fermer les yeux, il gère. Les facilitateurs sans valeur pour lui (services de paiement, blanchisseurs) sont arrêtés, ceux qui rendent service aux services de renseignement restent protégés.[^darkcov3]

La vérification technique de cette règle est visible dans le code de nombreux ransomwares russophones, qui vérifient la langue du système d'exploitation et la disposition du clavier : si le système est configuré en russe, le ransomware ne chiffre pas et se désinstalle.

L'autre exemple majeur est la Corée du Nord. Le Reconnaissance General Bureau (RGB) y dirige directement des unités (regroupées par la communauté CTI sous le nom de Lazarus) chargées de rapporter des devises au régime. Ici, l'État n'est pas un protecteur : il est l'opérateur.

Les montants donnent la mesure de l'entreprise. TRM Labs cumule 12,8 milliards de dollars de cryptomonnaies volées, dont 7,4 milliards sur la seule année 2026.[^trm-rpdc] Deux coups pèsent dans ce total : Bybit en février 2025, attribué par le FBI,[^bybit-fbi] puis Binance en octobre 2026, environ 6,3 milliards, à partir d'un faux entretien d'embauche.[^binance-vol]

Reste à savoir qui compte. Le panel d'experts des Nations unies qui publiait ces estimations a perdu son mandat en 2024, après un veto russe. Une équipe multilatérale de suivi (MSMT), créée par onze États, a pris le relais.[^msmt]

La dimension para-étatique est approfondie au Ch.21.

## 2.4 Écosystèmes d'influence et de manipulation informationnelle

La quatrième catégorie concerne les écosystèmes de désinformation coordonnée qui mobilisent des infrastructures techniques et des logiques économiques comparables à celles de la cybercriminalité « classique ».

Un écosystème de désinformation typique comprend des commanditaires (un État, un parti politique, une entreprise), des prestataires (des sociétés de « PR » de façade, des fermes de trolls, des développeurs de bots), des infrastructures techniques (fermes de comptes, réseaux de faux médias, serveurs d'automatisation), des marchés de services (achat de followers, achat de likes, achat de faux avis), et des flux financiers souvent opaques (paiements via crypto, sociétés écrans, intermédiaires multiples).

Le point de convergence avec les autres catégories est que ces écosystèmes utilisent les mêmes forums, les mêmes prestataires techniques (hébergeurs bulletproof, registrars complaisants), les mêmes mécanismes financiers (sociétés écrans, paiements crypto), et parfois les mêmes acteurs humains (un spécialiste qui fait du SEO black hat le matin et de l'amplification de désinformation l'après-midi). Le Ch.32 traite en détail un cas d'étude d'opération d'influence coordonnée.

## 2.5 Structures internes

centralisé, fédéré, modulaire, opportuniste, en réseau ouvert

Au-delà de la motivation, les écosystèmes se distinguent par leur structure organisationnelle interne, et cette structure détermine leur résilience et leur vulnérabilité.

Un écosystème **centralisé** est hiérarchique : un chef ou un noyau dirigeant prend les décisions, les subordonnés exécutent. C'est le modèle des groupes APT étatiques classiques (type APT28/Fancy Bear du GRU russe). L'avantage est la coordination ; la faiblesse est le point de défaillance unique — si le noyau est compromis, l'ensemble est paralysé.

Un écosystème **fédéré** fonctionne comme une franchise : un opérateur central fournit la marque, l'outil et l'infrastructure, des affiliés autonomes mènent les opérations. Le modèle RaaS est l'archétype. L'avantage est la scalabilité ; la faiblesse est que la compromission de l'opérateur central (comme lors de l'opération Cronos contre LockBit en février 2024) affecte tous les affiliés, mais les affiliés peuvent migrer vers un autre opérateur. Variante récente, le « cartel » de marques blanches : DragonForce propose depuis mars 2025 à des affiliés d'exploiter leur propre marque sur son infrastructure. Le mot est un argument commercial, pas la preuve d'une entente entre groupes.[^dragonforce]

Un écosystème **modulaire** se compose de prestataires indépendants qui se combinent au besoin. Il n'y a pas de chef ni de marque commune — les acteurs se trouvent sur les forums, échangent des services, et se séparent après l'opération. L'avantage est la résilience extrême (aucun point de défaillance unique) ; la faiblesse est la difficulté de coordination et le risque d'arnaque entre acteurs (voir Ch.19 sur la confiance).

Un écosystème **opportuniste** est un rassemblement temporaire autour d'une opportunité spécifique (une vulnérabilité 0-day qui vient d'être publiée, un événement géopolitique qui crée des cibles). Les acteurs coopèrent le temps d'exploiter l'opportunité, puis se dispersent. Ce modèle est fréquent dans les premières heures suivant la publication d'une vulnérabilité critique.

Un écosystème **en réseau ouvert** est une communauté dont émergent, puis se dissolvent, des équipes et des marques. L'archétype est « The Com », nébuleuse surtout anglophone de jeunes gens recrutés sur Discord, Telegram et les plateformes de jeu, d'où viennent Scattered Spider, Lapsus$ et une partie de ShinyHunters. Il n'y a ni opérateur, ni règlement, ni frontière d'appartenance : une marque peut changer de mains, et un même nom couvrir des équipes sans lien entre elles (voir Ch.8).

![Six formes de réseau : centralisé, dense, fragmenté, fermeture, attributs différents, deux types de liens](../../../../assets/cartographie-des-ecosystemes-cybercriminels-structures-reseau.webp)

*Reconnaître une structure sur un graphe : centralisée (a), dense sans chef (b), fragmentée (c). Retirer le centre détruit la première, pas la deuxième. Image : Ö. Bodin, M. Mancilla García et G. Robins, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Social_network_characteristics_diagram.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

> **Bonne pratique :** Lors de la cartographie d'un écosystème, l'une des premières questions analytiques à se poser est : « Quelle est la structure interne ? » La réponse conditionne l'évaluation de la résilience et oriente la stratégie de disruption (voir Ch.22).

## 2.6 Fil rouge — NEXUS : premier indice de classification

> **🔍 NEXUS — Épisode 2**
>
> L'analyse préliminaire du sample donne des premiers éléments de classification. Le malware est un variant de PhantomCrypt, une plateforme RaaS active depuis 18 mois. C'est donc un écosystème fédéré — un opérateur fournit l'outil, un affilié l'a déployé.
>
> Mais deux éléments troublent Samira.
>
> 1. La cible : le réseau OT d'un opérateur d'importance vitale du secteur énergie. Les affiliés RaaS opportunistes préfèrent généralement des cibles plus faciles — cabinets d'avocats, PME industrielles, collectivités locales — car le rapport effort/risque est meilleur. Cibler un OIV attire l'attention des autorités et de l'ANSSI, ce que les cybercriminels purement financiers cherchent à éviter.
> 2. Le timing : l'attaque survient en pleine période de tension diplomatique sur les contrats gaziers européens, un contexte dans lequel la déstabilisation d'un opérateur énergétique français pourrait servir des intérêts géopolitiques.
>
> Samira note dans son journal d'analyse : « Hypothèse de travail initiale : écosystème RaaS (structure fédérée, motivation financière probable), mais la cible et le timing suggèrent une possible dimension para-étatique. Maintenir les deux hypothèses. Confiance : faible à ce stade. »

[^lockbit-panel]: BleepingComputer, [LockBit piraté, ses négociations exposées](https://www.bleepingcomputer.com/news/security/lockbit-ransomware-gang-hacked-victim-negotiations-exposed/), mai 2025.
[^lockbit5]: Check Point, [LockBit est de retour](https://blog.checkpoint.com/research/lockbit-returns-and-it-already-has-victims/), octobre 2025.
[^cp-t3]: Check Point Research, [état des rançongiciels au troisième trimestre 2026](https://research.checkpoint.com/2026/the-state-of-ransomware-q3-2026/), 18 novembre 2026.
[^prince-doj]: Département de la Justice, [inculpation du président du Prince Group](https://www.justice.gov/opa/pr/chairman-prince-group-indicted-operating-cambodian-forced-labor-scam-compounds-engaged), 14 octobre 2025.
[^prince-chine]: The Block, [remise à la Chine après une arrestation au Cambodge](https://www.theblock.co/post/384674/alleged-crypto-scam-boss-linked-15-billion-bitcoin-deported-china-cambodia-arrest), 7 janvier 2026.
[^funnull]: Trésor américain, [sanctions contre Funnull](https://home.treasury.gov/news/press-releases/sb0149), 29 mai 2025.
[^darkcov3]: Recorded Future, [Dark Covenant 3.0](https://www.recordedfuture.com/research/dark-covenant-3-controlled-impunity-and-russias-cybercriminals), octobre 2025.
[^trm-rpdc]: TRM Labs, [la Corée du Nord a volé 12,8 milliards de dollars en crypto](https://www.trmlabs.com/resources/blog/north-korea-has-stolen-usd-128-billion-in-crypto-usd-74-billion-of-it-in-2026), novembre 2026.
[^bybit-fbi]: FBI, [attribution du vol de Bybit à la Corée du Nord](https://www.ic3.gov/PSA/2025/PSA250226), 26 février 2025.
[^binance-vol]: BleepingComputer, [un faux entretien d'embauche à l'origine du vol de 6,3 milliards](https://www.bleepingcomputer.com/news/security/binance-says-fake-job-interview-led-to-63-billion-crypto-heist/), novembre 2026.
[^msmt]: Gouvernement britannique, [déclaration sur le rapport du MSMT](https://www.gov.uk/government/news/joint-statement-of-the-multilateral-sanctions-monitoring-team-msmt-on-the-report-covering-dprk-cyber-and-it-worker-activities), octobre 2025.
[^dragonforce]: Sophos, [DragonForce s'attaque à ses rivaux](https://www.sophos.com/en-us/blog/dragonforce-targets-rivals-in-a-play-for-dominance), 2025.

---
