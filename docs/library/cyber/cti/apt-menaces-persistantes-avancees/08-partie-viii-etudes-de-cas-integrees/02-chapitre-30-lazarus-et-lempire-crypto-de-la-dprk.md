---
title: Chapitre 30 — Lazarus et l’empire crypto de la DPRK
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

Le paradigme **unique au monde** du financement d’un État par le cybervol de crypto-actifs. Lazarus Group / RGB nord-coréen est le seul cas dans l’histoire où un État finance sa survie et son programme d’armement par des méthodes cybercriminelles.

## 30.1 Contexte : RGB et modèle économique unique

**Acteur principal** : **Lazarus Group** et sous-structures (APT38/BlueNoroff pour la finance, Kimsuky pour l’espionnage, autres). Tous rattachés au **RGB** (Reconnaissance General Bureau — renseignement militaire nord-coréen).

**Contexte stratégique** : la DPRK est sous **sanctions ONU et internationales** depuis 2006 (renforcées 2009, 2013, 2016, 2017). Coupée des circuits financiers légaux, elle doit financer son régime, son appareil militaire, et surtout son **programme nucléaire et balistique** par des canaux alternatifs — commerce illégal, contrefaçon, et depuis les années 2010, **cybervol**. Depuis 2024, l’alliance avec la Russie (munitions, troupes) lui apporte aussi des revenus.

**Attribution publique** : FBI, DOJ, Treasury/OFAC ont consolidé l’attribution à la DPRK via de multiples indictments, sanctions, advisories depuis 2018. Les reconstructions techniques par Mandiant, CrowdStrike, Chainalysis, TRM Labs, Elliptic, et d’autres ont alimenté cette attribution avec haute confiance.

**Impact macroéconomique** : Chainalysis estime le cumul à **au moins 6,75 milliards de dollars** à fin 2025.[^chainalysis-3] Avec une méthode différente, TRM Labs arrive à **12,8 milliards depuis 2017, dont 7,4 en 2026**.[^trm-2] Pour un PIB estimé autour de 30 milliards, les vols de 2026 en représentent près d’un quart. Mais la valeur **volée** n’est pas la valeur **encaissée** : une partie est gelée, perdue ou vendue à perte.

## 30.2 Chronologie des vols majeurs

Rappel et synthèse consolidée (détaillée au Ch.12) :

**2014-2017 — phase d’expérimentation** :

- **Sony Pictures** (2014) : opération politique et destructrice, pas financière.
- **Bangladesh Bank** (février 2016) : 81 M$ transférés via SWIFT. Premier braquage bancaire étatique majeur.
- **WannaCry** (mai 2017) : ransomware mondial, peu lucratif (~140 k$) mais démonstration de capacité.

**2018-2021 — pivot crypto et montée en échelle** :

- Vols attribués avec des degrés de confiance variables : Coincheck (2018, discuté), DragonEx, Upbit (2019), KuCoin (2020, environ 280 M$).
- Cumul estimé à plusieurs centaines de millions.

**2022-2024 — industrialisation** :

- **Ronin Network / Axie Infinity** (mars 2022) : **environ 620 M$**. Fausse offre d’emploi, clés de cinq validateurs sur neuf.
- **Harmony Bridge** (juin 2022) : 100 M$.
- **Atomic Wallet** (juin 2023) : 100 M$.
- **DMM Bitcoin** (mai 2024) : 305 M$, par un employé du prestataire de portefeuilles Ginco piégé avec un faux test Python.
- **WazirX** (juillet 2024) : 235 M$.
- **Radiant Capital** (octobre 2024) : 50 M$.

**2025-2026 — changement d’échelle** :

- **Bybit** (février 2025) : **~1,5 milliard de dollars**, record à l’époque. Attribution à Lazarus par le FBI le 26 février 2025.[^bybit-2]
- **Drift** (1er avril 2026) : 285 M$, après six mois de relation avec un faux fonds d’investissement.
- **Bitget** (septembre 2026) : 387,5 M$, par des failles inconnues dans deux équipements de sécurité.
- **Binance** (29 octobre 2026) : **environ 6,3 milliards de dollars**, le plus gros vol de crypto-actifs connu. Le FBI l’attribue à la Corée du Nord le 31 octobre.[^binance-vol-2]

## 30.3 Le vecteur social engineering : Opération Dream Job

Le vecteur d’accès initial le plus documenté chez Lazarus est la **fausse offre d’emploi**. **Operation Dream Job** désigne surtout les campagnes contre la défense et l’aéronautique ; contre les développeurs, on parle plutôt de **Contagious Interview** ou de **TraderTraitor**.

**Modus operandi détaillé** :

**Phase 1 — Approche** : un faux profil de recruteur (souvent usurpant un recruteur réel d’une entreprise légitime, ou créé de toutes pièces avec un profil crédible) approche sur LinkedIn un développeur ou ingénieur senior dans une cible stratégique — crypto exchange, entreprise DeFi, éditeur de logiciel, aérospatial. Message personnalisé : « Nous recrutons pour un poste senior chez [entreprise légitime], votre profil correspond parfaitement, êtes-vous intéressé ? »

**Phase 2 — Transition** : la conversation passe à un canal privé (WhatsApp, Telegram, Skype, parfois email personnel). Échanges sur le poste, l’entreprise, la rémunération. Construction de confiance sur plusieurs jours ou semaines.

**Phase 3 — Test technique** : à un moment, le recruteur envoie un « test technique » sous forme de projet à télécharger et exécuter. Peut prendre plusieurs formes :

- Projet en archive ZIP avec un exécutable à tester.
- Projet en Node.js / Python avec des dépendances à installer (qui portent le malware).
- Image Docker à exécuter localement.
- Document PDF piégé, ou faux lecteur PDF fourni avec l’offre.
- Projet à ouvrir dans l’éditeur de code : une **tâche automatique** du dossier s’exécute dès qu’on accepte de lui faire confiance.
- **ClickFix** : pendant un faux entretien vidéo, « votre caméra ne marche pas, collez cette commande ».

**Phase 4 — Exécution** : la cible exécute le projet sur **sa machine professionnelle** (car elle a ses outils de développement). Le malware s’exécute dans le contexte de la machine de développement — qui a souvent accès à des secrets (tokens API, clés privées, accès aux systèmes de production, accès au cloud).

**Phase 5 — Pivot** : depuis la machine de développement, l’attaquant pivote vers les systèmes de l’employeur de la victime. Si la victime est un développeur d’exchange crypto, l’attaquant peut accéder aux systèmes de signature de transactions, aux wallets chauds, ou à la chaîne de build du logiciel.

**Cas Ronin Network** : un ingénieur de **Sky Mavis** est approché par un faux recruteur. Après plusieurs entretiens, il ouvre une **offre d’emploi au format PDF** qui installe un logiciel espion. L’attaquant obtient quatre clés de validateurs, puis une cinquième grâce à une autorisation accordée des mois plus tôt et **jamais retirée**. Le vol n’est découvert que six jours après.

**Pourquoi ça marche** :

- L’approche est personnalisée et plausible.
- Les offres d’emploi dans la tech / crypto sont fréquentes et attractives.
- Les développeurs, habitués à exécuter du code inconnu dans leur travail (review de code, contributions open source), ont une garde moins haute.
- Les vérifications d’identité sur LinkedIn sont faibles.

**Se protéger d’un faux recruteur** :

- Ne jamais ouvrir un test technique sur la machine de travail. Une machine virtuelle jetable, sans compte connecté.
- Ouvrir un dépôt inconnu en **mode restreint** dans l’éditeur de code.
- Rappeler l’entreprise par son standard, pas par le contact donné.
- Côté employeur : dire clairement qu’un salarié peut **signaler sans honte** un entretien suspect, même s’il cherchait un autre poste.

## 30.4 Les compromissions supply chain : 3CX, JumpCloud

En parallèle du social engineering direct, Lazarus exploite des **supply chains** pour atteindre des cibles crypto en volume.

**axios (mars 2026)** : paquet npm très utilisé, piégé pendant quelques heures après la compromission du poste de son mainteneur (Ch.27).

**3CX (mars 2023)** : supply chain imbriquée déjà traitée (Ch.12). Cascade X_Trader → 3CX → clients 3CX. Ciblage sélectif en phase 2 sur des entreprises crypto parmi les 600 000 clients 3CX.

**JumpCloud (juin 2023)** : compromission d’un fournisseur de gestion d’identité SaaS (directory service, SSO, MDM). Lazarus a pivoté vers **moins de cinq clients** et moins de dix appareils. Le fournisseur n’était qu’un passage.

## 30.5 L’exploitation DeFi

Les plateformes **DeFi** (Finance Décentralisée) sont une cible privilégiée de Lazarus depuis 2022. Pourquoi : quantités massives de fonds (TVL — Total Value Locked — en milliards), smart contracts parfois mal audités, complexité qui crée des vulnérabilités, équipes souvent petites et moins mûres en sécurité qu’un exchange centralisé.

**Vecteurs d’attaque DeFi** :

- **Compromission des clés privées de validateurs** (cas Ronin — bridge multichain avec 9 validateurs, Lazarus en a compromis 5 sur 9, seuil nécessaire pour autoriser un transfert).
- **Exploitation de vulnérabilités dans les smart contracts** (réentrance, manipulation d’oracle). Plus rare chez Lazarus, qui préfère les personnes et les clés.
- **Compromission des interfaces web** (pour rediriger les utilisateurs vers des contrats malveillants).
- **Compromission des équipes de développement** (social engineering comme dans Ronin).

**Le cas Bybit (février 2025)** :

- **Mécanisme** : le point d’entrée n’est **pas** Bybit mais **Safe{Wallet}**, son outil de signature. Le 4 février, le poste d’un développeur est piégé par un projet Docker. Les **jetons de session AWS** volés contournent la MFA. Le 19, le code JavaScript du site est modifié pour ne viser que Bybit. Le 21, les signataires voient une opération normale à l’écran et signent autre chose.[^bybit-safe]
- **Montant** : environ 401 000 ETH, soit près de 1,5 milliard de dollars.
- **Timing** : vol annoncé le jour même ; en dix jours, l’essentiel était converti en bitcoins, surtout par THORChain.
- **Attribution** : le FBI nomme **TraderTraitor** cinq jours après.
- **Réponse** : Bybit a maintenu la liquidité via des prêts d’urgence et a racheté/remplacé les fonds perdus — transparence remarquable.
- **Leçon** : la **signature à l’aveugle**. Un portefeuille matériel ne protège pas si son écran n’affiche qu’une empreinte illisible. Vérifier la transaction sur un second appareil, avec un outil indépendant.

**Le cas Binance (octobre 2026)** : faux entretien en septembre, puis dépôt piégé qui remplace `pyenv` sur le poste. L’attaquant se sert ensuite d’un **outil d’IA interne** pour atteindre deux autres employés, obtient un jeton de déploiement, puis le service de signature. Environ 2,85 milliards ont été gelés. Même schéma que Bybit : on n’attaque pas la cryptographie, on attaque **la chaîne qui décide quoi signer**.[^binance-vol-2]

## 30.6 Le pipeline de blanchiment

Une fois les crypto-actifs volés, Lazarus doit les **convertir en devises utilisables**. Ce processus est un sujet d’investigation à part entière — il oppose les défenseurs (Chainalysis, TRM Labs, Elliptic, FBI, OFAC, exchanges majeurs) aux attaquants dans une course constante d’adaptation.

**Étape 1 — Obfuscation on-chain** :

- **Mixers / tumblers** : services qui mélangent les fonds de multiples utilisateurs pour casser la traçabilité. **Tornado Cash** (Ethereum) était le principal mixer utilisé par Lazarus. **Sanctionné par l’OFAC en août 2022** — première sanction d’un smart contract —, il a été retiré de la liste en mars 2025 après une décision de justice. Un mélangeur a un défaut : il est trop petit pour absorber un milliard d’un coup.
- **Samourai Wallet** (Bitcoin) — fermé par les autorités en avril 2024.
- **Wasabi Wallet** (Bitcoin).
- **Privacy coins** : Monero (XMR), difficile à tracer mais peu liquide.

**Étape 2 — Bridges cross-chain** : transferts entre blockchains. Le schéma dominant depuis Bybit : jetons **échangés vite en ETH** (non gelables), puis **ETH vers BTC** par THORChain, puis bitcoins dispersés dans des milliers d’adresses. Les **bridges sont également des cibles de Lazarus** (Ronin, Harmony) — ironie où les outils de blanchiment sont aussi des sources de revenus.

**Étape 3 — Conversion en stablecoins** : conversion en **USDT** (Tether) principalement sur la blockchain **TRON** (frais faibles, confirmations rapides, liquidité élevée). L’USDT sur TRON est devenu le canal dominant des flux illicites crypto en général, DPRK incluse.

**Étape 4 — Cashout en fiat** : conversion finale en dollars, euros, yuan.

- **Exchanges à KYC faible** : certains exchanges en Asie, Russie, Golfe ont historiquement eu des pratiques KYC laxistes. Pression réglementaire croissante.
- **OTC desks** (Over-the-Counter) : traders hors-marché qui convertissent crypto en fiat pour commissions élevées. Des courtiers chinois, dont certains sanctionnés, et des places de marché d’Asie du Sud-Est comme **Huione** (Cambodge), coupée du système financier américain en 2025, ont servi de sortie.
- **Places pair-à-pair** et cartes prépayées.
- **Mules** : réseaux de particuliers recrutés (souvent sans conscience complète) pour recevoir et transférer les fonds.

**Étape 5 — Rapatriement vers la DPRK** : une fois en fiat, circuits opaques — sociétés écrans chinoises, banques complaisantes, parfois transports physiques de cash. Mécanismes largement classifiés.

**Course défensive** :

- **Sanctions OFAC ciblées** : Tornado Cash (2022, levée en 2025), adresses crypto spécifiques, OTC desks, ressortissants.
- **Coopération exchanges majeurs** : Binance, Coinbase, Kraken gèlent les fonds identifiés, collaborent avec le FBI. Binance a accepté en novembre 2023 de payer plus de 4,3 milliards de dollars aux autorités américaines pour ses manquements, notamment en matière de lutte contre le blanchiment.[^binance-2]
- **Intelligence blockchain** : Chainalysis, TRM Labs, Elliptic fournissent aux autorités des capacités de suivi on-chain.
- **Saisies** : le DOJ a saisi pour plusieurs centaines de millions de dollars de crypto liés à des vols Lazarus entre 2022 et 2025.

L’asymétrie : **les attaquants n’ont qu’à trouver une route qui fonctionne, les défenseurs doivent fermer toutes les routes**. La guerre du blanchiment est permanente.

**La fenêtre utile est courte** : quelques heures pour geler des stablecoins, avant leur conversion. Avoir **avant** l’incident les contacts des émetteurs (Tether, Circle), des plateformes et d’un traceur fait plus de différence que l’analyse après coup.

## 30.7 Impact géopolitique : cyber comme arme de prolifération

La conséquence la plus grave des cyberopérations DPRK est le **financement direct du programme nucléaire et balistique nord-coréen**.

**Évidences** :

- **Rapports ONU Panel of Experts** : ses rapports ont documenté ces vols jusqu’à sa dissolution en avril 2024, après un veto russe. Onze pays ont créé l’équipe de suivi **MSMT**, qui a publié un rapport cyber en octobre 2025.
- **Déclarations US Treasury** : les sanctions explicitent le lien entre Lazarus et le financement de la prolifération.
- **Timing** : l’accélération du programme nucléaire/balistique nord-coréen (tests de missiles intercontinentaux 2017, tests nucléaires, missiles hypersoniques annoncés) coïncide avec l’intensification du cybervol crypto. C’est une corrélation : la part exacte qui finance l’armement est une estimation.

**Implication stratégique.** Le lien entre les vols attribués à Lazarus et le financement potentiel des programmes nucléaires et balistiques nord-coréens est abordé au § 12.9.

**Conséquence pour la réponse** : les mesures anti-Lazarus ne sont pas seulement de la cybersécurité — elles sont partie intégrante de la politique de non-prolifération. Cette perspective justifie l’intensité de la réponse internationale (sanctions OFAC multiples, coordination Treasury/FBI/exchanges, pression sur les juridictions facilitators).

## 30.8 Les opérateurs IT DPRK : phénomène parallèle

En complément du cybervol, le **phénomène des opérateurs IT DPRK** (détaillé Ch.11.8) représente un autre volet du modèle économique cyber nord-coréen.

**Rappel synthétique** : milliers de ressortissants nord-coréens travaillent à l’étranger sous fausses identités comme développeurs freelance/salariés, générant 250 à 600 M$ par an pour le régime, selon le panel d’experts de l’ONU.[^it-revenus-2]

**Risques additionnels au-delà du financement** :

- **Introduction de malware** : un opérateur IT DPRK infiltré peut introduire du code malveillant dans les produits de son employeur.
- **Extorsion** : depuis 2024, certains menacent de publier le code volé après leur licenciement.
- **Exfiltration de PI** : accès aux secrets techniques de l’employeur.
- **Préparation d’accès pour Lazarus** : un opérateur IT peut préparer des accès privilégiés qui sont ensuite exploités par les équipes Lazarus (opération à deux temps, difficile à détecter).

**Défense** : vérifications d’identité approfondies, background checks, vigilance sur les anomalies comportementales (réticence à la caméra, horaires décalés, adresse de livraison du portable différente du domicile, logiciel de prise en main ou boîtier **KVM** branché sur le poste, compte bancaire qui change avant la première paie).

## 30.9 Réponses internationales

La réponse internationale à Lazarus a évolué vers une stratégie intégrée.

**Sanctions** : sanctions OFAC multiples (personnes, entités, adresses crypto), sanctions UE, sanctions coordonnées. Tornado Cash (2022, levée en 2025) et ensembles d’adresses sanctionnées individuellement.

**Indictments** : DOJ a inculpé plusieurs ressortissants nord-coréens pour des opérations spécifiques, des intermédiaires chinois et des hébergeurs américains de « fermes d’ordinateurs portables ».

**Coopération public-privé** : alliance entre FBI, Treasury, exchanges majeurs, firms d’intelligence blockchain. Partage d’IoC crypto, gels de fonds en temps réel, saisies coordonnées.

**Engagement diplomatique** : pression sur la Chine, la Russie et des pays d’Asie du Sud-Est, où passent les circuits de blanchiment.

**Démantèlements** : Samourai Wallet (2024), OTC desks identifiés — pression continue sur les infrastructures de blanchiment.

**Bilan** : malgré ces efforts massifs, **le cybervol DPRK continue et s’amplifie** (Bybit en 2025, Binance en 2026). La DPRK adapte ses TTP plus vite que les défenseurs ne ferment les routes. La réponse reste **partielle** — elle limite, sans éliminer.

## 30.10 Leçons

SolarWinds établit un paradigme technique ; Lazarus établit un paradigme stratégique **unique**.

**Le cybercrime peut être un instrument étatique à échelle macroéconomique** : aucun autre cas documenté dans l’histoire ne combine cette ampleur financière et cette intégration au financement d’un programme d’armement stratégique.

**Les démocraties font face à un acteur non-dissuadable par les moyens classiques** : déjà isolée, la DPRK perd peu à être sanctionnée davantage. La réponse doit être **opérationnelle** (fermer les routes de blanchiment) plus que **dissuasive** (imposer un coût qui change les incitations).

**La frontière cybercrime / action étatique est définitivement brouillée** : Lazarus a rendu cette frontière inapplicable comme grille analytique. L’analyse doit considérer la **méthode** et la **finalité** séparément.

**Le secteur privé crypto est en première ligne** : les exchanges, les plateformes DeFi, les développeurs blockchain sont des cibles directes. Les leçons Lazarus (social engineering LinkedIn, supply chain) sont des impératifs de sécurité pour tout l’écosystème crypto.

**Le monitoring blockchain est indispensable** : Chainalysis, TRM Labs, Elliptic sont devenus indispensables pour tout acteur significatif du secteur. Le suivi en temps réel des adresses sanctionnées, des flux suspects, et des patterns de blanchiment est désormais une fonction de sécurité standard.

[^chainalysis-3]: Chainalysis, bilans [2024](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2025/) et [2025](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/) des vols de crypto-actifs.
[^bybit-2]: FBI, [attribution du vol de Bybit à la Corée du Nord](https://www.ic3.gov/PSA/2025/PSA250226), 26 février 2025.
[^binance-2]: Trésor américain, [règlement avec Binance](https://home.treasury.gov/news/press-releases/jy1925), 21 novembre 2023 : 3,4 milliards de dollars pour FinCEN, 968 millions pour l'OFAC.
[^it-revenus-2]: Radio Free Asia, [les travailleurs nord-coréens selon le panel de l'ONU](https://www.rfa.org/english/news/korea/workers-03212024162926.html), 21 mars 2024.
[^trm-2]: TRM Labs, [bilan des vols nord-coréens](https://www.trmlabs.com/resources/blog/north-korea-has-stolen-usd-128-billion-in-crypto-usd-74-billion-of-it-in-2026), novembre 2026.
[^binance-vol-2]: BleepingComputer, [un faux entretien d'embauche à l'origine du vol](https://www.bleepingcomputer.com/news/security/binance-says-fake-job-interview-led-to-63-billion-crypto-heist/), novembre 2026.
[^bybit-safe]: BleepingComputer, [Lazarus a compromis Bybit par le poste d'un développeur de Safe{Wallet}](https://www.bleepingcomputer.com/news/security/lazarus-hacked-bybit-via-a-breached-safe-wallet-developer-machine/), mars 2025 ; NCC Group, [analyse technique](https://www.nccgroup.com/research/in-depth-technical-analysis-of-the-bybit-hack/).

-----
