---
title: Chapitre 30 — NIT, honeypots et infiltration policière
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VI — ANALYSE, renseignement et production
  - index.md
---

Ce chapitre couvre les techniques **policières** de dé-anonymisation et d'infiltration. Même si elles ne sont pas accessibles aux analystes privés, les comprendre est essentiel pour deux raisons : elles expliquent comment les grandes saisies ont été possibles, et elles informent la vigilance OPSEC des analystes (qui peuvent eux-mêmes être ciblés par erreur ou par un adversaire).

## 30.1 NIT — Network Investigative Techniques

Les **NIT** sont des techniques utilisées par les forces de l'ordre (principalement FBI historiquement) pour identifier les IPs réelles d'utilisateurs Tor, par exploitation de vulnérabilités.

**Principe général** : le FBI (ou équivalent) prend le contrôle d'un service .onion (via saisie précédente du serveur, ou infiltration de l'opérateur), puis injecte dans les pages servies un **exploit** qui cible le navigateur de la victime. L'exploit fait exécuter du code sur la machine de la victime et provoque une communication hors-Tor vers un serveur FBI, révélant l'IP réelle.

**Opération Playpen (2015)** — référence historique. Le FBI saisit Playpen (site CSAM .onion), continue son opération pendant **deux semaines** depuis ses propres serveurs, et déploie une NIT contre les visiteurs. Résultat : plus de 8 000 adresses IP dans 120 pays, dont plus de 1 000 aux États-Unis. **Des centaines d'arrestations** découlent de cette opération.

Controverses Playpen :

- Légalité contestée — le FBI a opéré un site criminel actif pendant deux semaines pour tendre le piège.
- Jurisprudence complexe — un seul mandat, signé en Virginie, couvrait des ordinateurs du monde entier[^playpen]. Plusieurs juges l'ont dit invalide, mais les cours d'appel ont le plus souvent admis les preuves, au nom de la bonne foi des agents. La règle de procédure a été modifiée en décembre 2016 pour permettre ce type de mandat.
- Révélation des techniques — sommé de communiquer l'exploit à la défense dans l'affaire *Michaud*, le gouvernement a préféré **abandonner les poursuites** en 2017. Une technique secrète a donc un coût judiciaire.

**Opération Pacifier**. C'est le nom de l'enquête Playpen elle-même, dont Europol a relayé les suites hors des États-Unis.

**Freedom Hosting saisie (2013)**. Le FBI avait saisi Freedom Hosting (hébergeur de nombreux .onion CSAM) et injecté une NIT dans les pages servies. Exploit ciblait Tor Browser / Firefox ESR de l'époque. La faille (CVE-2013-1690) était **déjà corrigée** : seuls les navigateurs non mis à jour, sous Windows et avec JavaScript actif, étaient touchés.

**Leçon OPSEC**. Tor Browser en **mode Safest** (JavaScript désactivé) neutralise l'essentiel des cas documentés, qui passaient par JavaScript. Il ne protège ni d'un fichier ouvert hors du navigateur, ni d'une analyse temporelle du réseau. C'est pourquoi tout analyste investigant le dark web opère en Safest par défaut.

## 30.2 Les honeypots

Un **honeypot** est un service déployé intentionnellement pour attirer et observer les attaquants / visiteurs suspects.

**Honeypot CSAM** (plusieurs cas documentés). Des autorités, selon ce que permet leur droit, ont gardé ouverts des services saisis qui attirent les criminels de cette catégorie. Collecte d'IPs, identification, arrestations.

**Honeypot marketplace / forum**. Un marché « trop beau pour être vrai » (prix cassés, vendeurs toujours disponibles, fonctionnalités inhabituelles) peut être un honeypot. Le soupçon suffit à faire des dégâts : le XSS relancé en 2025 n'a jamais retrouvé la confiance.

**Honeypot accès corporate**. Défenseurs déploient des systèmes qui ressemblent à des cibles attractives (RDP, VPN, Citrix) pour capturer les tentatives et étudier les TTPs. Côté défensif, moins investigatif offensif.

**Marqueurs et filigranes**. Versions des outils ou données avec markers individuels. Un acheteur d'un dump peut recevoir une copie avec un identifiant spécifique — si ce dump apparaît ailleurs, l'identifiant révèle qui l'a revendu.

## 30.3 Les infiltrations coordonnées

Les grandes opérations policières combinent plusieurs techniques sur la durée.

**Operation Bayonet (AlphaBay + Hansa, 2017)** — cas d'école. Ch.2 a décrit la séquence : saisie AlphaBay + prise de contrôle de Hansa + près d'un mois d'exploitation silencieuse pour capter les migrants, puis annonce simultanée. L'infiltration a nécessité :

- Identification préalable de Cazes (opérateur AlphaBay) via ses erreurs OPSEC.
- Identification de l'infrastructure Hansa via investigation technique.
- Coordination internationale (FBI US, DEA, police nationale néerlandaise, Europol, agences de 7 pays).
- Secrecy opérationnelle pendant des mois.

**Operation Cronos (LockBit, 2024)**. Coordination NCA UK, FBI, Europol, forces de 10+ pays. Saisie d'infrastructure LockBit, identification de Dmitry Khoroshev comme LockBitSupp, publication de clés de déchiffrement. Amorcé par années d'investigation technique et humaine.

**Operation Endgame (depuis 2024)**. Série d'actions coordonnées par Europol contre les **loaders**, les botnets et les infostealers, donc contre l'étape qui précède le rançongiciel[^endgame]. Mai 2024 (IcedID, Pikabot, SmokeLoader…), mai 2025 (DanaBot…), novembre 2025 (Rhadamanthys, VenomRAT, Elysium), et encore novembre 2026 (StealC et d'autres)[^endgame-nov-2]. La police y joint des vidéos et des messages aux clients : semer le doute fait partie de l'opération.

**Operation Cookie Monster (Genesis Market, 2023)**. Coordination FBI, Europol, forces de 17 pays. Saisie du marché de logs, arrestations de 120+ utilisateurs, identification de dizaines de milliers d'acheteurs.

**Kidflix (mars 2025)**. Plateforme pédocriminelle comptant environ 1,8 million de connectés en trois ans. Opération menée par la Bavière avec Europol et plus de 35 pays, 79 arrestations annoncées[^kidflix]. Le suivi des **paiements** en cryptomonnaies a permis d'identifier des clients.

**Archetyp (juin 2025)**. Marché de drogue saisi, opérateur condamné à neuf ans de prison (décision non définitive). Point de départ : une seule connexion sans masquer son IP, trois ans plus tôt[^archetyp-5].

**BreachForums (multiple saisies)**. Plusieurs saisies successives (mars 2023 avec Pompompurin arrêté, mai 2024 avec l'arrestation de Baphomet annoncée par ShinyHunters, qui relance le forum en quelques jours). En juin 2025, la police française [arrête quatre administrateurs présumés](https://www.infosecurity-magazine.com/news/french-authorities-arrest-four/) ; en octobre 2025, les États-Unis et la France [saisissent les domaines](https://www.bitdefender.com/en-us/blog/hotforsecurity/breachforums-seized-hackers-will-leak-salesforce-data).

**XSS (juillet 2025)**. [Arrestation à Kiev de l'administrateur présumé](https://www.helpnetsecurity.com/2025/07/23/europol-cybercrime-operation-xss-is-admin-arrest/), dans une enquête menée par le parquet de Paris avec l'Ukraine et Europol ; domaine public saisi. Le forum a [reparu sur Tor](https://krebsonsecurity.com/2025/08/who-got-arrested-in-the-raid-on-the-xss-crime-forum/).

**RAMP (janvier 2026)**. [Sites remplacés par une page de saisie du FBI](https://therecord.media/notorious-russia-based-ramp-forum-seized) ; l'administrateur confirme avoir perdu le contrôle et dit ne pas vouloir reconstruire.

**LeakBase (mars 2026)**. Forum de 142 000 membres, sur le web ouvert[^leakbase-2]. **Alice (mars 2026)** : 373 000 faux sites, un seul opérateur, 440 clients identifiés[^alice-2]. **Akira (décembre 2026)** : environ 300 serveurs visés[^dystopia-2].

Ces opérations illustrent la **capacité croissante** des autorités à coordonner des actions à échelle mondiale. Elles perturbent, dispersent et sèment la méfiance ; elles font rarement disparaître un marché. L'effet se mesure sur six à douze mois, pas le jour de l'annonce.

## 30.4 L'infiltration humaine

Au-delà des moyens techniques, l'infiltration humaine reste un pilier.

**Agents infiltrés**. Un officier se crée une persona dans l'écosystème et monte progressivement. Rare en pratique (coût et risques élevés), mais pratiqué. Limité aux forces de l'ordre.

**Coopération de sources arrêtées**. Un acteur arrêté peut coopérer en échange de réduction de peine. Fournit informations sur ses contacts, ses méthodes, ses partenaires. Multiplie les arrestations en cascade.

**Informateurs**. Acteurs qui coopèrent préventivement, parfois pour éliminer des concurrents, parfois par repentir, parfois par pression discrète.

**Guerre des nerfs**. Semer le doute dans une communauté — faire croire à une infiltration, créer conflits internes, déstabiliser la confiance. Peut provoquer exit scams ou fractures communautaires.

## 30.5 Les hacks et deep leaks

Certaines enquêtes bénéficient de **leaks externes** non-autorisés.

**ContiLeaks (2022)**. Un dissident interne de Conti (possiblement ukrainien, en réaction à l'alignement de Conti avec la position russe sur la guerre en Ukraine) a publié massivement les communications internes du groupe. Des dizaines de milliers de messages, les outils, les discussions opérationnelles. **Révélations** : structure hiérarchique, montants traités, contacts présumés de certains membres avec le FSB. Impact investigatif immense — Conti a dû se restructurer (via reformulation en multiple groupes affiliés).

**LockBit, deux fois**. En 2024, les autorités ont publié une partie de ses données internes. En mai 2025, un inconnu a piraté le panneau des affiliés et diffusé négociations, adresses bitcoin et identifiants[^lockbit-panel].

**Black Basta (février 2025)**. Environ un an d'échanges internes publiés : choix des cibles, achats d'accès, disputes[^blackbasta-2].

**Autres leaks**. Le code de Babuk (2021), des bases de forums, et d'autres — chaque leak apporte une richesse investigative considérable.

**Ironie du dark web** : les groupes qui vivent de la fuite des données d'autrui sont eux-mêmes victimes de leaks qui les exposent. L'écosystème est fondamentalement hostile — alliances précaires, dissidents fréquents.

**Prudence avec ces fuites** : le diffuseur choisit ce qu'il montre, et peut avoir modifié le reste. Vérifier par un élément externe (transaction, date d'attaque connue) avant de s'appuyer dessus.

## 30.6 Implications pour l'analyste privé

L'analyste ne mène pas d'opérations offensives ni d'infiltration active. Mais il doit :

**Comprendre ces capacités**. Pour ne pas sur-attribuer à l'analyse privée ce qui relève des services publics. Une investigation privée ne démantèle pas un groupe ransomware — elle documente.

**Collaborer avec les autorités**. Les capacités privées et publiques sont complémentaires. Le privé observe en grand, remonte les signaux, contextualise. Le public peut agir coercitivement.

**Maintenir OPSEC défensive**. Les mêmes techniques (NIT, honeypots, infiltration) peuvent être utilisées par adversaires (APT étatiques, criminels sophistiqués) contre les analystes. Mode Safest, machines isolées, identités cloisonnées — les règles s'appliquent.

**Suivre l'actualité des grandes opérations**. Chaque grande opération change la configuration de l'écosystème. Un analyste qui les suit anticipe les migrations d'acteurs.

[^playpen]: Electronic Frontier Foundation, [l'affaire Playpen](https://www.eff.org/pages/playpen-cases-frequently-asked-questions).
[^endgame]: Europol, [opération Endgame](https://www.europol.europa.eu/operations-services-and-innovation/operations/operation-endgame).
[^endgame-nov-2]: Help Net Security, [Endgame, novembre 2026](https://www.helpnetsecurity.com/2026/11/12/europol-operation-endgame-malware-takedown/), 12 novembre 2026.
[^kidflix]: Europol, [Kidflix fermé](https://www.europol.europa.eu/media-press/newsroom/news/global-crackdown-kidflix-major-child-sexual-exploitation-platform-almost-two-million-users), 2 avril 2025.
[^archetyp-5]: OCCRP, [neuf ans de prison pour l'opérateur d'Archetyp](https://www.occrp.org/en/news/germany-sentences-darknet-drug-market-operator-to-9-years), décembre 2026. Décision non définitive.
[^leakbase-2]: Département de la Justice, [démantèlement de LeakBase](https://www.justice.gov/opa/pr/united-states-leads-dismantlement-one-worlds-largest-hacker-forums), mars 2026.
[^alice-2]: Europol, [plus de 373 000 sites du dark web fermés](https://www.europol.europa.eu/media-press/newsroom/news/global-cybercrime-crackdown-over-373-000-dark-web-sites-shut-down), mars 2026.
[^dystopia-2]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.
[^lockbit-panel]: BleepingComputer, [LockBit piraté, ses négociations exposées](https://www.bleepingcomputer.com/news/security/lockbit-ransomware-gang-hacked-victim-negotiations-exposed/), mai 2025.
[^blackbasta-2]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.

---
