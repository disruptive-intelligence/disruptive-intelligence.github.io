---
title: 'Chapitre 12 — DPRK : campagnes de référence et financement du régime'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie IV — DPRK, Iran et autres acteurs
  - index.md
---

Ce chapitre documente les campagnes nord-coréennes les plus emblématiques, en progressant chronologiquement et thématiquement. Le cas complet Lazarus/crypto est traité au Ch.30.

## 12.1 Sony Pictures (2014) — cyber-intimidation

**Acteur** : Lazarus. **Paradigme** : cyber-intimidation politique via vol + publication + destruction.

**Contexte** : Sony Pictures produisait *The Interview*, une comédie satirique représentant un complot fictif pour assassiner Kim Jong-un. La DPRK a publiquement protesté contre le film.

**Attaque** : en novembre 2014, Lazarus compromet Sony Pictures, exfiltre un volume massif de données (e-mails internes, scénarios, données personnelles d’environ 47 000 personnes, films non sortis), puis déploie un wiper (destruction massive de données). Les données exfiltrées sont progressivement publiées en ligne, créant un scandale pour Sony (emails embarrassants, données de célébrités).

**Message politique** : la diffusion de *The Interview* est annulée dans plusieurs cinémas sous la pression des menaces. Sony envisage initialement d’annuler la sortie complète avant de revenir en arrière.

**Attribution** : FBI, NSA, DHS attribuent publiquement à la DPRK en décembre 2014. Le FBI l’annonce le 19 décembre, moins d’un mois après l’attaque : une rapidité inédite alors, et critiquée faute de preuves publiées. L’inculpation de 2018 les a fournies.[^park]

**Leçons** : la DPRK est prête à conduire des opérations cyber coûteuses pour des motifs politiques/de réputation, pas seulement financiers. 

## 12.2 Bangladesh Bank (février 2016) — premier braquage SWIFT étatique

**Acteur** : APT38/BlueNoroff. **Paradigme** : cyber-braquage bancaire à grande échelle via le système interbancaire.

**Attaque** : APT38 compromet les systèmes de la banque centrale du Bangladesh et accède au terminal SWIFT. Le 4 février 2016, 35 ordres de virement frauduleux sont émis via SWIFT, totalisant **951 millions de dollars** destinés à des comptes aux Philippines et au Sri Lanka.

**Ce qui a été volé** : 81 millions de dollars ont transité vers les Philippines et y ont été blanchis (casinos).

**Ce qui a été bloqué** : 30 des 35 ordres, soit environ 850 millions de dollars, n’ont pas été exécutés par la Réserve fédérale de New York. Sur les cinq exécutés, celui de 20 millions vers le Sri Lanka a été annulé grâce à une **faute de frappe** (« fandation » au lieu de « foundation ») : Deutsche Bank, banque correspondante, a demandé des explications à la banque centrale du Bangladesh.[^bangladesh-2] Le nombre inhabituel d’ordres et de bénéficiaires privés a aussi alerté New York.

**Impact** : premier braquage bancaire majeur par un acteur étatique via le cyber. A mis en évidence les vulnérabilités des systèmes SWIFT et a déclenché un durcissement des contrôles SWIFT (SWIFT Customer Security Programme).

**Leçons** : les systèmes financiers interbancaires sont des cibles APT majeures. La détection peut dépendre de signaux humains (lecture manuelle) en plus des contrôles automatiques. Une faute de frappe a sauvé 20 millions de dollars ; le reste a été arrêté par le blocage des ordres à New York.

## 12.3 WannaCry (mai 2017)

**Acteur** : Lazarus. **Paradigme** : ransomware worm avec propagation mondiale.

**Mécanisme** : WannaCry combinait un ransomware et l’exploit **EternalBlue** (vulnérabilité SMB de la NSA leakée par Shadow Brokers en avril 2017). L’exploit permettait la propagation vermineuse de machine à machine sur les réseaux, infectant toutes les machines Windows non patchées.

**Impact mondial** (mai 2017) :

- **200 000+ systèmes infectés dans 150 pays** en 24-48 heures.
- **NHS britannique** partiellement paralysé, avec des hôpitaux qui ont dû reporter des opérations non urgentes et rediriger des patients.
- **Telefónica** (Espagne), **Renault-Nissan**, **FedEx**, **Deutsche Bahn** (panneaux d’affichage) touchés à des degrés divers.
- Dommages mondiaux estimés en milliards de dollars (sur des périmètres variables d’estimation).

![Carte du monde : en rouge, les pays touchés par WannaCry](../../../../assets/apt-menaces-persistantes-avancees-wannacry-pays.webp)

*En rouge, les pays touchés dès les premiers temps de l’attaque. Image : TheAwesomeHwyh, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Countries_initially_affected_in_WannaCry_ransomware_attack.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Particularité** : un chercheur britannique (**Marcus Hutchins**, pseudonyme MalwareTech) a découvert un **kill switch** dans le code — une requête vers un domaine spécifique non enregistré. En enregistrant le domaine, Hutchins a activé le kill switch, arrêtant la propagation pour la première vague. Conséquence pratique : un réseau qui **bloquait** ce domaine restait vulnérable, car le code devait pouvoir le joindre pour s’arrêter.

**Paradoxe** : WannaCry a généré peu de revenus directs (~140 000 dollars en Bitcoin avant saisie). Le mécanisme de paiement/déchiffrement était mal conçu — les victimes qui payaient ne recevaient souvent pas la clé. Les hypothèses d’une fuite prématurée ou d’un sabotage déguisé restent ouvertes ; aucune n’est démontrée.

**Attribution** : décembre 2017 — attribution publique par les US, UK, Australie, Canada, Nouvelle-Zélande, Japon à la DPRK/Lazarus.[^wannacry-attr][^park]

**Leçons** : la DPRK assume des dommages collatéraux mondiaux massifs. Les vulnérabilités leakées par les services d’État (EternalBlue) produisent des effets de second ordre catastrophiques une fois dans les mains d’acteurs prêts à les utiliser sans discrimination.

## 12.4 Opération Dream Job — social engineering LinkedIn continu

**Acteur** : Lazarus. **Paradigme** : social engineering extrêmement ciblé via faux recruteurs.

**Modus operandi** : Lazarus opère en continu depuis au moins 2019 une opération de social engineering sur LinkedIn. Des faux profils de recruteurs (parfois usurpant des recruteurs réels d’entreprises légitimes) approchent des employés de cibles stratégiques — développeurs dans des entreprises tech, ingénieurs dans l’aérospatial et la défense, employés d’exchanges crypto — avec des propositions d’emploi attractives.

**Chaîne de compromission typique** (elle décrit aussi *Contagious Interview*, la campagne parallèle contre les développeurs) :

1. Approche initiale sur LinkedIn avec une offre attractive.
1. Transition vers un canal de communication privé (WhatsApp, Telegram, Skype).
1. Envoi d’un « test technique » sous forme de projet à exécuter.
1. Le projet contient du malware qui s’exécute à la compilation, à l’installation des dépendances ou à la simple ouverture du dossier (tâche automatique de VS Code).
1. Foothold établi sur la machine professionnelle du développeur (souvent avec accès à des réseaux internes et des secrets développement de son employeur).

**Campagnes documentées** : opérations contre des employés d’aerospatial (dont une qui a touché plusieurs entreprises européennes documentées par ESET en 2023)[^dreamjob], contre des développeurs crypto (ciblage qui a permis plusieurs des grands vols crypto), contre des chercheurs en sécurité.

**Ce qui change en 2025-2026** :

- **ClickFix** : un faux test en ligne signale une panne de caméra et fait coller une commande.
- **Adresses dans la blockchain** (*EtherHiding*) : le serveur de commande est lu dans une transaction publique, impossible à saisir ou à effacer.
- **Fausses sociétés complètes** : site, offres d’emploi, profils. Le FBI en a nommé une, CITA Lab, le 18 décembre 2026.[^cita]
- **Chiffrement post-quantique** : Kaspersky a vu Lazarus protéger la livraison d’un implant avec ML-KEM (octobre 2026). L’effet immédiat est de gêner l’analyse, pas de résister à un ordinateur quantique.

**Pourquoi ça marche** : l’approche est personnalisée, l’offre est attractive, le « test technique » est contextuel au rôle prétendu. Les développeurs, habitués à exécuter du code inconnu dans le cadre de leur travail, baissent leur garde.

**Défense** : aucun secret de production sur un poste qui exécute du code reçu ; jetons cloud à durée courte et liés à l’appareil ; séparation stricte entre machine professionnelle et exécution de code non vérifié (sandboxes, machines dédiées), vérification par canaux alternatifs de l’identité des recruteurs.

## 12.5 3CX supply chain (mars 2023)

**Acteur** : Lazarus (UNC4736 pour Mandiant, Labyrinth Chollima pour CrowdStrike). **Paradigme** : supply chain imbriquée — la compromission initiale de 3CX passait par une autre supply chain compromise.

**Synthèse** : **3CX** est un logiciel de communication VoIP utilisé par plus de 600 000 organisations dans le monde. En mars 2023, il est découvert que l’application desktop 3CX distribuée via les canaux officiels a été **trojanisée** — les binaires signés contiennent une backdoor.[^tcx]

**Mécanisme de la compromission initiale** : l’enquête post-incident a révélé que 3CX lui-même a été compromis via **X_Trader**, un logiciel de trading financier de Trading Technologies, lui-même compromis précédemment par Lazarus. Un employé de 3CX avait installé X_Trader sur sa machine professionnelle ; l’infection de cette machine a donné à Lazarus un accès au réseau 3CX, puis au pipeline de build de leur produit desktop.

**Cascade** : X_Trader compromis → employé 3CX infecté → environnement build 3CX compromis → logiciel 3CX trojanisé → clients 3CX compromis (600 000+ potentiels, avec ciblage sélectif en phase 2). Premier cas documenté d’une compromission de chaîne d’approvisionnement qui en provoque une autre.

**Impact** : ciblage en phase 2 de clients 3CX spécifiques (entreprises crypto, organisations d’intérêt). Les victimes confirmées publiquement ont été limitées par rapport au pool de 600 000 clients potentiels, confirmant un ciblage sélectif.

**Leçons** : les supply chains peuvent être compromises en cascade — le vecteur peut être éloigné de plusieurs « couches » de la cible finale. La confiance dans un logiciel signé par un éditeur ne suffit plus ; le monitoring comportemental des processus, même légitimes, devient essentiel.

## 12.6 JumpCloud breach (juin 2023) — ciblage crypto via MSP

**Acteur** : Lazarus/Labyrinth Chollima. **Paradigme** : compromission d’un fournisseur de gestion d’identité pour atteindre ses clients crypto.

**Synthèse** : **JumpCloud** est un fournisseur de gestion d’identité SaaS (directory service, SSO, MDM). Lazarus compromet JumpCloud en juin 2023[^jumpcloud] et abuse des accès pour cibler spécifiquement des **clients JumpCloud dans l’écosystème crypto** — exchanges et sociétés de services crypto. Moins de 5 clients et moins de 10 appareils ont été touchés — ciblage extrêmement sélectif.

**Portée** : illustration des pivots supply chain ciblés dans l’écosystème crypto. Lazarus a identifié que JumpCloud servait des clients crypto intéressants, et a exploité cette position.

## 12.7 Vols crypto massifs — chronologie

La liste des grands vols crypto attribués à Lazarus/BlueNoroff constitue une chronologie à elle seule. Ordre chronologique, non exhaustif.

- **DragonEx** (mars 2019) : ~7 M$.
- **Upbit** (novembre 2019) : 342 000 ETH (~49 M$ à l’époque, ~1 Mrd$ aujourd’hui).
- **KuCoin** (septembre 2020) : 281 M$.
- **Cream Finance** (septembre 2021) : 29 M$.
- **Badger DAO** (décembre 2021) : 120 M$.
- **Axie Infinity Ronin Network** (mars 2022) : **624 M$** — fausse offre d’emploi en PDF ouverte par un ingénieur de Sky Mavis, le studio derrière Axie.
- **Harmony Bridge** (juin 2022) : 100 M$.
- **DeBridge Finance** (août 2022) : tentative échouée.
- **Atomic Wallet** (juin 2023) : 100 M$ (certains contestent l’attribution).
- **Alphapo** (juillet 2023) : 60 M$.
- **CoinsPaid** (juillet 2023) : 37 M$.
- **Stake.com** (septembre 2023) : 41 M$.
- **CoinEx** (septembre 2023) : 54 M$.
- **HTX/Heco Bridge** (novembre 2023) : ~100 M$.
- **DMM Bitcoin** (mai 2024) : 305 M$, par un employé de Ginco, prestataire du portefeuille, piégé par un faux test Python (FBI).
- **WazirX** (juillet 2024) : 235 M$.
- **Radiant Capital** (octobre 2024) : 50 M$.
- **Bybit** (février 2025) : **~1,5 milliard de dollars**, attribué à TraderTraitor par le FBI le 26 février 2025.[^bybit] Détail au Ch.30.
- **Upbit** (novembre 2025) : ~30 M$, soupçons sud-coréens.
- **Drift** (avril 2026) : 285 M$, après six mois d’approche par un faux fonds d’investissement.
- **Binance** (29 octobre 2026) : **~6,3 milliards de dollars**, record absolu, attribué à TraderTraitor par le FBI deux jours plus tard.[^binance-vol] Détail au Ch.30.

**Lecture** : de 2017 à 2026, la cible glisse de l’**échange** vers son **fournisseur**, puis vers le **développeur**. Les contrats et la cryptographie sont rarement cassés ; ce sont les personnes et les processus de signature. Pour les montants annuels, voir 11.1.[^chainalysis-2]

## 12.8 Le pipeline de blanchiment

Une fois les crypto-actifs volés, la DPRK doit les **convertir en devises utilisables** — un processus complexe qui est devenu un sujet d’investigation à part entière.

**Étape 1 — Obfuscation on-chain** :

- **Mixers / tumblers** : **Tornado Cash** (Ethereum, sanctionné par l’OFAC en août 2022 — première sanction d’un smart contract dans l’histoire —, puis retiré de la liste en mars 2025), Blender et Sinbad (Bitcoin, sanctionnés en 2022 et 2023), **Wasabi** et **Samourai Wallet** (ce dernier fermé par la justice en avril 2024).
- **Bridges cross-chain** : transfert entre blockchains et échanges natifs sans intermédiaire, dont **THORChain**, voie principale d’Ethereum vers Bitcoin après Bybit.
- **Monero** : utilisé, mais son marché est trop étroit pour absorber des milliards.
- **DeFi non-KYC** : swaps via des protocoles décentralisés qui n’exigent pas d’identification.

**Étape 2 — Conversion en stablecoins** : conversion en **USDT** (Tether), principalement sur la blockchain **TRON** (frais faibles, confirmations rapides, volume élevé qui facilite le camouflage). L’USDT sur TRON est devenu le canal dominant pour les flux illicites crypto en général.

**Étape 3 — Cashout** : conversion finale en devises fiat (dollars, euros, yuan). Plusieurs canaux :

- **Exchanges à KYC faible** : certains petits exchanges en Asie, en Russie, dans le Golfe ont historiquement eu des pratiques KYC laxistes. Ces exchanges subissent une pression réglementaire croissante mais certains restent utilisés.
- **OTC desks** (Over-the-Counter) : desks de trading hors-marché, souvent en Chine ou en Russie, qui convertissent les crypto en fiat avec un KYC minimal. S’y ajoutent les réseaux de blanchiment en langue chinoise sur Telegram et le groupe cambodgien **Huione**, coupé du système financier américain en 2025.
- **Mules** : réseaux de particuliers recrutés (souvent sans connaissance complète de la source des fonds) pour recevoir et transférer les fonds.

**Étape 4 — Rapatriement vers la DPRK** : une fois en fiat, les fonds transitent par des circuits opaques (sociétés écrans chinoises, banques complaisantes) vers le régime. Les mécanismes exacts restent largement classifiés, mais plusieurs investigations ont documenté des réseaux de facilitators dans plusieurs pays.

**Le facteur temps** : la stratégie actuelle consiste à **saturer** les enquêteurs dans les premières heures par des milliers de transferts, plutôt qu’à se cacher. Le gel dépend donc de la vitesse d’alerte. Après Binance, 2,85 milliards de dollars ont été gelés.

**Contre-mesures** :

- **Sanctions OFAC ciblées** : sanction de Tornado Cash (2022, levée en mars 2025), sanction d’adresses crypto spécifiques, sanction d’OTC desks impliqués, sanction de ressortissants (incluant des facilitators chinois et russes).
- **Coopération exchanges** : les exchanges majeurs (Binance, Coinbase, Kraken) ont renforcé leur KYC, gelent les fonds sur signalement, collaborent avec le FBI. Binance a accepté en novembre 2023 de payer plus de 4,3 milliards de dollars aux autorités américaines pour ses manquements, notamment en matière de lutte contre le blanchiment.[^binance]
- **Intelligence blockchain** : Chainalysis, TRM Labs, Elliptic fournissent aux autorités des capacités de suivi on-chain. Les attaquants DPRK adaptent leurs techniques en continu.

L’asymétrie reste forte (les attaquants n’ont qu’à trouver une route de blanchiment qui fonctionne, les défenseurs doivent fermer toutes les routes).

## 12.9 Impact géopolitique : cyber comme arme de prolifération nucléaire

La conséquence la plus grave des cyberopérations DPRK est leur **financement direct du programme nucléaire et balistique nord-coréen**. Les estimations ONU et US convergent : une part significative du financement du programme d’armement depuis 2016-2017 vient du cybervol.

**Implication stratégique** : les cyberopérations nord-coréennes ne sont pas un « problème cyber » — elles sont un **problème de sécurité internationale** lié directement à la non-prolifération nucléaire. 

**Conséquence pour la réponse internationale** : le cadre de sanctions et de contre-mesures s’est durci significativement depuis 2022. Les indictments DOJ contre des opérateurs DPRK et des facilitators, les sanctions OFAC sur des adresses et des entités, les opérations de saisies d’actifs (dont plus de 1,2 milliard de dollars issus du vol de Binance, en novembre 2026) construisent une pression croissante.

**Leçon analytique** : quand on regarde une opération DPRK, on regarde un maillon dans une chaîne de financement d’armes nucléaires. Cette perspective change la nature de la menace et la proportionnalité des réponses.

[^park]: Département de la Justice, [inculpation de Park Jin Hyok](https://www.justice.gov/archives/opa/pr/north-korean-regime-backed-programmer-charged-conspiracy-conduct-multiple-cyber-attacks-and), septembre 2018 (Sony, Bangladesh Bank, WannaCry).
[^bangladesh-2]: CNBC, [la faute de frappe](https://www.cnbc.com/2016/03/10/how-a-hackers-typo-helped-stop-a-billion-dollar-bank-heist.html), 10 mars 2016 ; Fortune, [les 35 ordres de virement](https://fortune.com/2016/05/03/bangladesh-ny-fed-bank-heist/), 3 mai 2016 ; The Star, [le parcours de l'argent](https://www.thestar.com.my/tech/tech-news/2016/07/23/how-millions-from-the-bangladesh-bank-heist-disappeared), juillet 2016.
[^wannacry-attr]: Maison-Blanche, [attribution de WannaCry à la Corée du Nord](https://trumpwhitehouse.archives.gov/briefings-statements/press-briefing-on-the-attribution-of-the-wannacry-malware-attack-to-north-korea-121917/), 19 décembre 2017.
[^dreamjob]: ESET, [Lazarus vise une entreprise aérospatiale espagnole](https://www.eset.com/blog/en/research/lazarus-luring-employees-trojanized-coding-challenges-case-spanish-aerospace-company/), 2023.
[^tcx]: Mandiant, [compromission de 3CX](https://cloud.google.com/blog/topics/threat-intelligence/3cx-software-supply-chain-compromise), avril 2023.
[^jumpcloud]: Mandiant, [compromission de JumpCloud](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-supply-chain), juillet 2023.
[^bybit]: FBI, [attribution du vol de Bybit à la Corée du Nord](https://www.ic3.gov/PSA/2025/PSA250226), 26 février 2025.
[^chainalysis-2]: Chainalysis, bilans [2024](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2025/) et [2025](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/) des vols de crypto-actifs.
[^binance]: Trésor américain, [règlement avec Binance](https://home.treasury.gov/news/press-releases/jy1925), 21 novembre 2023 : 3,4 milliards de dollars pour FinCEN, 968 millions pour l'OFAC.
[^cita]: The Record, [CITA Lab, façade nord-coréenne](https://therecord.media/fbi-warns-of-fake-cita-lab-company-operating-as-north-korean-front), décembre 2026.
[^binance-vol]: BleepingComputer, [un faux entretien d'embauche à l'origine du vol de 6,3 milliards](https://www.bleepingcomputer.com/news/security/binance-says-fake-job-interview-led-to-63-billion-crypto-heist/), novembre 2026.

-----
