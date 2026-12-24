---
title: Chapitre 8 — Cryptomonnaies et anonymat financier
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie II — Infrastructures techniques et anonymat
  - index.md
---

Les cryptomonnaies sont la couche **financière** du dark web. Sans elles, l'économie clandestine à l'échelle observée serait impossible. Mais les propriétés d'anonymat des cryptomonnaies sont largement mal comprises, y compris par leurs utilisateurs criminels — ce qui explique une part importante des identifications réussies.

## 8.1 Bitcoin : pseudonymat, pas anonymat

Bitcoin (2009, Satoshi Nakamoto) est la cryptomonnaie historique. Propriété fondamentale souvent mécomprise : Bitcoin est **pseudonyme**, pas **anonyme**.

**Principe** : chaque transaction Bitcoin est enregistrée publiquement dans la blockchain. Tout le monde peut voir : quelle adresse a envoyé combien à quelle adresse, à quel moment. Les adresses sont des chaînes de caractères (par exemple `bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh`) sans lien apparent avec une identité réelle.

**Mais** : à un moment, une adresse Bitcoin doit être liée à une identité pour être utile — que ce soit via un exchange (qui fait du KYC), une merchant (qui a votre livraison), ou toute interaction qui relie l'adresse à un nom. Une fois ce lien établi, l'historique entier de l'adresse devient attribuable.

Cette propriété a structuré toutes les investigations crypto du dark web : les grandes saisies (Silk Road, AlphaBay, Hydra, multiples ransomware) ont reposé sur le traçage blockchain des flux financiers. **Les cryptocurrency tracing firms** (Chainalysis, TRM Labs, Elliptic, Crystal) ont construit un écosystème de renseignement blockchain qui est devenu un outil central de lutte contre la cybercriminalité (Ch.31).

## 8.2 Le traçage Bitcoin en pratique

Plusieurs techniques de traçage sont systématiquement appliquées.

**Clusterisation** : regrouper les adresses qui appartiennent probablement à la même entité, en observant les patterns (des adresses dépensées ensemble sont probablement tenues par la même entité, sauf CoinJoin ou portefeuille collectif : l'heuristique se trompe, Ch.31).

**Heuristiques de change** : identifier les adresses de change (monnaie rendue) lors d'une transaction pour suivre le portefeuille source.

**Labellisation** : des milliers d'adresses connues sont labellisées (adresses Silk Road historiques, adresses ransomware connues, adresses de grands exchanges type Binance, Coinbase). Les transactions qui touchent ces adresses labellisées donnent des points d'attribution.

**Suivi cross-chain** : les flux passent souvent par plusieurs blockchains (Bitcoin → Ethereum → stablecoin). Les outils modernes suivent ces chaînes.

**Corrélation on-chain / off-chain** : croisement avec données exchanges (requêtes légales pour identifier un compte), surveillance de forums (vendeurs postent parfois leur adresse de paiement), et autres sources.

L'efficacité a été démontrée par une série de cas emblématiques : saisie des fonds Colonial Pipeline (FBI récupère ~2,3 M USD en juin 2021), saisie des fonds volés à Bitfinex (~3,6 Mrd USD en février 2022), plusieurs saisies visant Lazarus, démantèlement de ChipMixer (mars 2023), etc. Dans l'affaire Archetyp, 176 millions d'euros ont été confisqués alors que le marché ne prenait que Monero[^archetyp-2] : on saisit des clés et des avoirs, pas la chaîne.

## 8.3 Monero : anonymat par construction

**Monero (XMR)** (2014, projet open source) est conçu dès l'origine pour l'anonymat. Trois mécanismes cryptographiques :

**Ring signatures** : chaque transaction inclut plusieurs inputs possibles, dont un seul est le vrai. Un observateur ne peut pas distinguer le véritable input. Par défaut, 15 leurres et 1 vraie entrée (anneau de 16 depuis août 2022).

**Stealth addresses** : chaque transaction génère une adresse unique pour le destinataire, dérivée de sa clé publique. Impossible de lier plusieurs transactions reçues par un même destinataire.

**RingCT** (Ring Confidential Transactions) : les montants des transactions sont chiffrés. Un observateur ne voit pas combien a été transféré — seulement qu'une transaction valide a eu lieu.

**Propriétés** : anonymat par défaut, fungibilité (chaque Monero est interchangeable avec tout autre Monero — impossible de « marquer » une pièce comme suspecte). Monero est devenu la cryptomonnaie de choix pour beaucoup d'acteurs cybercriminels depuis 2019-2020.

**Mais pas infaillible**. La recherche académique et les praticiens ont documenté des **faiblesses** :

- Les **decoys** ne sont pas parfaitement aléatoires — des patterns de sélection peuvent être exploités statistiquement.
- Les anciennes transactions (avant 2017 notamment) étaient bien moins protégées et ont pu être analysées rétrospectivement.
- Des **vulnérabilités d'implémentation** ont été corrigées au fil des ans (problèmes de génération d'aléatoire, fuites dans les logs).
- Les flux **on-ramp / off-ramp** (conversion fiat → Monero, Monero → fiat) passent souvent par des plateformes soumises au KYC (plusieurs grandes ont retiré Monero), donnant des points d'attribution.
- Les **atomic swaps BTC↔XMR** permettent de convertir sans exchange, mais posent des défis logistiques.
- Le fisc américain a financé en 2020 des recherches sur le traçage de Monero (Chainalysis, Integra FEC). L'efficacité réelle n'est pas publique ; les affaires connues reposent surtout sur des erreurs autour de la transaction.
- Un **nœud distant** malveillant voit l'adresse IP qui diffuse une transaction : la chaîne protège les montants, pas la connexion.

**Ce qui change.** La mise à niveau **FCMP++** remplacera les 16 candidats par une preuve portant sur **toutes** les sorties de la chaîne, ce qui videra de leur sens les analyses statistiques de leurres. Elle n'était **pas activée** fin décembre 2026[^monero]. Autre fragilité, sans lien avec l'anonymat : en 2025, le projet Qubic a concentré assez de puissance de minage pour provoquer des réorganisations de blocs.

L'état consensuel : Monero offre un anonymat **très fort mais pas absolu**. Traçable avec des moyens importants et des conditions particulières ; intraçable dans la pratique courante face à un adversaire standard.

## 8.4 Stablecoins : le nouveau facilitateur

Depuis 2020-2021, les **stablecoins** (USDT Tether principalement, USDC dans une moindre mesure) sont devenus **un vecteur massif de transactions dark web**. Raisons :

- **Stabilité** : pas de volatilité (contrairement à Bitcoin qui peut varier de 20% en une semaine).
- **Liquidité** : facilement convertibles partout.
- **Blockchain TRON** : USDT sur TRON est dominant — liquidité partout dans le monde et confirmations rapides. Ses frais ne sont pas négligeables : souvent de un à plusieurs dollars pour un transfert d'USDT, sauf à louer de « l'énergie » du réseau. TRON est devenu la blockchain dominante des flux illicites crypto en volume transactionnel.

**Mais** : les stablecoins ne sont **pas anonymes**. Chaque transaction est on-chain et visible. Les émetteurs (Tether pour USDT, Circle pour USDC) peuvent **geler** les adresses sur requête des autorités — l'unité **T3**, formée par Tether, TRON et TRM Labs, annonce plus de 450 millions de dollars gelés depuis 2024[^t3-fcu]. USDC est encore plus coopérant avec les autorités américaines.

L'attrait des stablecoins pour le dark web est donc structurellement ambigu : plus facile que Bitcoin pour les transactions, plus surveillé que Monero. Beaucoup d'acteurs utilisent USDT comme monnaie d'échange opérationnelle (prix affichés, paiements rapides) mais convertissent en Monero pour le stockage à long terme.

## 8.5 Les mixers et tumblers

Les **mixers** (ou tumblers) sont des services qui mélangent les fonds de plusieurs utilisateurs pour casser la traçabilité. Vous envoyez 1 BTC, le mixer reçoit aussi les BTC d'autres utilisateurs, et vous renvoie 1 BTC (moins une commission de 1-3%) depuis un pool partagé — théoriquement impossible à relier à votre adresse source.

**Services historiques et statut** :

- **Helix** (saisi en 2020, Larry Harmon condamné à 3 ans de prison).
- **Bitcoin Fog** (saisi en 2021, Roman Sterlingov condamné en 2024).
- **Chipmixer** (saisi en mars 2023). Deux chiffres à ne pas confondre : environ **152 000 BTC traités** depuis 2017 (2,73 Md€), et environ **1 909 BTC saisis** (44 M€)[^chipmixer].
- **Cryptomixer** (fermé fin novembre 2025) : plus de 25 millions d'euros en bitcoins saisis, 1,3 Md€ traités depuis 2016[^cryptomixer].
- **Tornado Cash** : mixer Ethereum, **sanctionné par l'OFAC en août 2022** — première sanction d'un smart contract dans l'histoire. Des développeurs ont été inculpés, y compris Alexey Pertsev (condamné aux Pays-Bas en mai 2024, appel en cours) et Roman Storm (reconnu coupable aux US d'un chef sur trois en août 2025, [nouveau procès fixé à avril 2027](https://decrypt.co/376577/roman-storms-tornado-cash-retrial-pushed-to-april-2027) pour les deux autres). La sanction a été [levée en mars 2025](https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions).
- **Wasabi Wallet, Samourai Wallet** : wallets Bitcoin avec CoinJoin intégré. **Samourai saisi en avril 2024, fondateurs condamnés en novembre 2025** à 5 et 4 ans de prison[^samourai]. Wasabi existe toujours, mais son éditeur a [fermé son coordinateur CoinJoin](https://blog.wasabiwallet.io/zksnacks-is-discontinuing-its-coinjoin-coordination-service-1st-of-june/) en juin 2024 : il faut passer par des coordinateurs tiers.

**Limites actuelles** : les mixers sont une cible prioritaire des forces de l'ordre et des régulateurs. Leur utilisation est devenue un **signal** — les exchanges KYC refusent souvent de créditer des fonds qui ont transité par un mixer connu. D'où un déplacement vers les ponts entre blockchains, les échanges instantanés sans compte, Monero et les réseaux de blanchiment professionnels. Attention à la conclusion inverse : passer par un mixeur est un **indice**, pas la preuve d'un délit.

## 8.6 L'off-ramp comme talon d'Achille

Le problème fondamental pour le criminel : **à un moment, il faut convertir la crypto en monnaie utilisable** (fiat pour des achats du quotidien, biens physiques, immobilier). Cette étape **off-ramp** est le talon d'Achille.

Plusieurs canaux, tous partiellement compromis :

- **Exchanges KYC** (Binance, Coinbase, Kraken, OKX) : conversion facile mais laisse des traces sous un nom réel. Soumis à la « travel rule » (règlement TFR dans l'UE). À partir du **10 juillet 2027**, les prestataires européens ne pourront plus tenir de comptes anonymes ni traiter les cryptomonnaies à anonymat renforcé[^amlr].
- **Exchanges non-KYC** (historiquement BTC-e, plus récemment quelques plateformes peu réglementées) : de plus en plus rares sous pression internationale.
- **P2P platforms** (Binance P2P, Bisq ; LocalBitcoins a fermé en 2023, LocalMonero en 2024, Paxful en 2025) : permettent des échanges directs avec moins de KYC, mais volumes limités, risque de scam.
- **OTC desks clandestins** : traders informels, souvent basés dans des juridictions peu régulées (Russie, quelques zones d'Asie), commissions élevées (5-20%).
- **Plateformes de garantie et réseaux de blanchiment sinophones** sur Telegram : mules, cartes, espèces, avec un séquestre commun. Devenus un canal majeur (§4.4).
- **Cartes de débit crypto** : convertissent en fiat au point de vente, mais émetteurs majoritaires KYC.
- **Achats directs en crypto** : immobilier, luxe, voitures — dans les juridictions qui l'acceptent.
- **Nested exchanges** : exchanges qui ont un compte sur un exchange majeur et servent leurs propres clients derrière lui. **Suex** (2021) et **Garantex** (avril 2022) ont été sanctionnés par l'OFAC ; **Bitzlato** a été visé par FinCEN et la justice en janvier 2023. Garantex, saisi en mars 2025, a été relayé par **Grinex**, sanctionné à son tour en août 2025.

Les investigations crypto identifient souvent le criminel à l'off-ramp — même après plusieurs mixers, une fois que le fund atteint un exchange KYC, l'identité est obtenue par requête légale. Ch.31 détaille le traçage crypto en profondeur.

## 8.7 Fil rouge — DARKSTREAM : préparation financière

> **🌐 DARKSTREAM — Épisode 4 : le wallet d'investigation**
>
> Lucas avait envisagé un wallet de **3 000 USDT** : droit d'entrée, échantillons, « pourboires » à des membres. Le juriste d'Athéna refuse, et l'explique :
>
> - **payer un vendeur**, même pour un échantillon, finance l'infraction et peut relever du recel ;
> - **rémunérer un membre** pour des informations crée une relation que seul un service d'enquête peut encadrer ;
> - l'accord verbal d'un interlocuteur de la DGSI **ne couvre pas pénalement** un prestataire privé.
>
> Budget crypto : **zéro**. Si un achat devait se justifier, il appartiendrait à des enquêteurs habilités, sous contrôle d'un magistrat.
>
> Le prix demandé, **65 000 USDT**, reste une donnée utile : il situe l'offre dans le haut du marché, ce qui convient à de vraies données comme à un escroc ambitieux.
>
> Lucas utilisera l'outil de traçage d'Athéna pour **surveiller l'adresse de réception TRON** affichée par aero_source : un paiement entrant signalerait un acheteur, et une sortie vers une plateforme avec KYC donnerait aux enquêteurs une demande précise à formuler.

[^archetyp-2]: OCCRP, [neuf ans de prison pour l'opérateur d'Archetyp](https://www.occrp.org/en/news/germany-sentences-darknet-drug-market-operator-to-9-years), décembre 2026. Décision non définitive.
[^monero]: Projet Monero, [blog officiel](https://www.getmonero.org/blog/), versions et état de FCMP++, décembre 2026.
[^t3-fcu]: The Block, [T3 dépasse 450 millions de dollars gelés](https://www.theblock.co/post/401252/tether-tron-trm-labs-freeze-over-450-million-in-illicit-crypto-assets), 14 mai 2026.
[^chipmixer]: Europol, [ChipMixer démantelé](https://www.europol.europa.eu/media-press/newsroom/news/one-of-darkwebs-largest-cryptocurrency-laundromats-washed-out), 15 mars 2023.
[^cryptomixer]: Europol, [Cryptomixer fermé](https://www.europol.europa.eu/media-press/newsroom/news/europol-and-partners-shut-down-cryptomixer), 1er décembre 2025.
[^samourai]: Département de la Justice, [condamnation des fondateurs de Samourai Wallet](https://www.justice.gov/usao-sdny/pr/founders-samourai-wallet-cryptocurrency-mixing-service-sentenced-five-and-four-years), novembre 2025.
[^amlr]: [Règlement (UE) 2024/1624, article 79](https://www.springlex.eu/fr/packages/aml/amlr-regulation/article-79/).

---
