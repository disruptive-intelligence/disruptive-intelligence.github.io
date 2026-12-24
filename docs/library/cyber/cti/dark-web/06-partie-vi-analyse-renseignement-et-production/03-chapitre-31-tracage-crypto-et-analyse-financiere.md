---
title: Chapitre 31 — Traçage crypto et analyse financière
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VI — ANALYSE, renseignement et production
  - index.md
---

Le **traçage crypto** est l'un des outils les plus puissants d'investigation dark web. Couvert en profondeur dans le cours **OSINT Crypto** de la bibliothèque ; ce chapitre donne l'essentiel applicable au dark web.

## 31.1 Le paradoxe de Bitcoin

Bitcoin est **pseudonyme**, pas anonyme (Ch.8). Les transactions sont publiques et permanentes. Cette transparence est un **cadeau** pour les investigateurs — tout ce qui circule sur Bitcoin est archivé à jamais.

**Conséquences** :

- Une adresse BTC affichée publiquement sur un forum dark web est un **identifiant à vie**. Son historique est entièrement traçable.
- Une transaction d'il y a 5 ans est analysable aujourd'hui.
- Les techniques de clustering proposent d'**autres adresses** probablement contrôlées par le même acteur.
- Les flux vers des exchanges KYC donnent des points d'**attribution personnelle**.

C'est pourquoi les marchés occidentaux sont passés à Monero, et une bonne partie du blanchiment aux stablecoins. Mais beaucoup continuent d'utiliser BTC par commodité, créant des opportunités pour les investigateurs.

## 31.2 Outils de traçage crypto

**Plateformes commerciales** (leaders du marché) :

- **Chainalysis** (Reactor, KYT) : standard de l'industrie. Labellisation massive d'adresses, UI puissante. Utilisé par FBI, DOJ, multiple exchanges majeurs.
- **TRM Labs** (Forensics, Know Your VASP) : concurrent solide, focus compliance et investigation.
- **Elliptic** (Navigator, Discovery) : autre leader, labellisation et graphing.
- **CipherTrace** (racheté par Mastercard en 2021, l'essentiel des produits arrêté depuis).
- **Crystal Intelligence**.
- **Merkle Science**.

**Outils open source et gratuits** :

- **Blockchain explorers** : Blockstream.info, Mempool.space (Bitcoin), Etherscan (Ethereum), Tronscan (TRON), BlockChair (multi-chain). Gratuits, informations brutes.
- **Breadcrumbs.app** : interface graphique pour exploration, version gratuite limitée.
- **OXT (OpenX Tools)** : **hors ligne**[^oxt-2], lié à l'équipe de Samourai. Mempool.space couvre une partie du besoin.
- **WalletExplorer** : regroupement simple sur Bitcoin, données vieillissantes.

**Consulter, c'est se montrer** : une recherche sur un explorateur public laisse votre IP et l'adresse étudiée dans ses journaux. Passer par Tor ou un nœud local si l'intérêt pour cette adresse doit rester discret.

Les plateformes commerciales se vendent sur devis, à des prix d'entreprise. Leur apport principal est l'**étiquetage** ; les outils gratuits suffisent pour suivre un flux ponctuel.

## 31.3 Heuristiques de clustering

Les outils ne se contentent pas de montrer les transactions — ils **regroupent** les adresses contrôlées probablement par le même acteur.

**Heuristique de co-dépense (multi-input)**. Si une transaction inclut plusieurs inputs d'adresses différentes, elles sont probablement contrôlées par la même entité (le détenteur des clés privées). Heuristique utile mais **pas infaillible** : CoinJoin, plateformes et portefeuilles collectifs la trompent, et sa fiabilité réelle dépend du type d'entité étudié[^mih-2026].

**Heuristique de change**. Une transaction typique a un output vers le destinataire + un output de change (retour) vers le payeur. Identifier l'adresse de change permet de poursuivre la chaîne.

**Heuristique temporelle**. Adresses actives dans les mêmes fenêtres temporelles, avec patterns cohérents.

**Heuristique de montants ronds**. Si une transaction envoie un montant rond, l'autre output est probablement le change.

**Heuristique de réutilisation**. Certains wallets réutilisent les adresses (mauvaise pratique), créant des clusters évidents.

**Limites** : ces heuristiques produisent des clusters **probabilistes**, pas certains. Un CoinJoin peut casser l'heuristique multi-input. Les wallets modernes (Electrum, Wasabi) emploient des techniques qui compliquent le regroupement. Sur **TRON et Ethereum**, il n'y a pas d'entrées multiples : on y raisonne par financement des frais, adresses de dépôt et rythme des transferts.

**Devant un tribunal**, la méthode se discute. Dans l'affaire Bitcoin Fog, la défense a contesté l'outil Reactor de Chainalysis ; le juge l'a admis, en rappelant le rôle des autres preuves[^sterlingov]. Un rapport d'analyste doit donc dire **quelle heuristique** relie deux adresses.

## 31.4 Labellisation

Les plateformes maintiennent des bases de données d'adresses **labellisées** — associées à un acteur ou service connu.

**Labels typiques** :

- **Exchanges** : Binance, Coinbase, Kraken, OKX, etc. — avec adresses hot wallet et cold wallet identifiées.
- **Mixeurs et CoinJoin** : Tornado Cash (Ethereum), transactions Wasabi ou Samourai (Bitcoin).
- **Darknet markets** : adresses actuelles et historiques de Hydra, AlphaBay, Silk Road, etc.
- **Ransomware groups** : adresses de collecte de LockBit, Conti, ALPHV, Black Basta, etc.
- **Scammers** : adresses documentées comme impliquées dans fraudes.
- **Sanctionnés OFAC** : Garantex, Grinex, Suex, adresses individuelles (Tornado Cash de 2022 à mars 2025).
- **Criminels identifiés** : adresses liées à individus inculpés publiquement.

Ces labels alimentent l'analyse. Si une adresse suspecte envoie des fonds à une adresse labellisée « Binance hot wallet », on sait que les fonds sont entrés chez Binance, à qui les enquêteurs peuvent adresser une réquisition. Attention à ne pas suivre les fonds **au-delà** : à l'intérieur d'une plateforme, les avoirs sont mélangés.

## 31.5 Le blanchiment et ses patterns

Comprendre comment les criminels tentent d'échapper au traçage aide à le contrer.

**Mixers et tumblers**. Envoi à un mixer, réception depuis le pool. Casse le lien direct. Mais : les mixers sont surveillés, sanctionnés, parfois saisis. Les entrées/sorties d'un mixer sont visibles — un cluster qui utilise massivement Tornado Cash est étiqueté comme tel. Un petit mixeur se démêle parfois par montants et horaires.

**Chain hopping**. Conversion BTC → ETH → autre chain → retour BTC, via des ponts, des échanges instantanés ou des DEX. Europol en fait une tendance majeure[^iocta-3]. Les outils suivent les ponts connus ; un service d'échange opaque interrompt la piste.

**Monero swaps**. Conversion BTC → XMR via exchange ou atomic swap. La piste publique s'arrête. Restent les montants et les horaires d'entrée et de sortie, et les journaux du service d'échange.

**Layering** : multiples transferts entre wallets contrôlés avant de sortir. Augmente la complexité d'analyse mais pas insurmontable.

**Off-ramp via exchange KYC**. La sortie en monnaie classique reste le point faible, souvent au nom d'une **mule** : le nom obtenu ouvre une piste, il ne désigne pas le commanditaire. Passage par un exchange avec KYC — l'identité est accessible via requête légale.

**Off-ramp via P2P / OTC non-KYC**. Dans des juridictions peu régulées. Plus discret mais volumes limités, ou commissions élevées.

**Achats directs**. Immobilier en crypto, voitures, luxe. Dans juridictions qui l'acceptent, peut éviter la conversion fiat.

## 31.6 Les saisies réussies

Quelques cas emblématiques montrent l'efficacité du traçage.

**Bitcoin Colonial Pipeline (juin 2021)**. Le FBI récupère ~2,3 M USD des 4,4 M USD de rançon payés à DarkSide, après avoir obtenu la clé privée d'une adresse de réception, par un moyen qu'il n'a pas détaillé.

**Bitfinex (février 2022)**. DOJ saisit **3,6 milliards USD** en crypto (prix du moment), liés au hack Bitfinex de 2016. Le traçage a mené à un compte cloud d'Ilya Lichtenstein, où un fichier contenait les **clés privées**. Condamné à cinq ans de prison en 2024.

**ChipMixer (mars 2023)**. Service fermé, environ 1 909 BTC saisis (44 M€). Les 152 000 BTC souvent cités correspondent au volume **traité** depuis 2017[^chipmixer-2].

**Samourai Wallet (avril 2024)**. Fondateurs (Keonne Rodriguez et William Hill) inculpés, infrastructure saisie. Condamnés en novembre 2025 à 5 et 4 ans de prison pour transmission d'argent sans licence.

**Tornado Cash**. Sanctionné par OFAC (août 2022), retiré de la liste en mars 2025. Multiple inculpations des développeurs : Alexey Pertsev (Pays-Bas, condamné mai 2024, appel en cours), Roman Storm (US, coupable d'un chef sur trois en août 2025, nouveau procès fixé à avril 2027[^tornado-storm]).

**Suex, Garantex, Grinex** : plateformes sanctionnées par l'OFAC pour avoir facilité le blanchiment. Garantex, sanctionnée dès avril 2022, a continué jusqu'à la saisie de ses domaines en mars 2025, puis Grinex a repris ses clients[^grinex]. **Bitzlato** a été démantelée en janvier 2023.

Ces cas montrent que le **traçage fonctionne** — avec ressources, patience, et coopération internationale. Le criminel sophistiqué n'est pas invulnérable, juste plus difficile à attraper.

## 31.7 L'intégration dans l'investigation dark web

Pour l'analyste CTI investigant sur le dark web, le traçage crypto est un **pivot** puissant.

**Workflow type** :

1. **Observer une adresse** sur post forum, profil vendeur, paiement ransomware.
2. **Rechercher dans plateforme** (Chainalysis/TRM/Elliptic) — labels existants, cluster.
3. **Analyser historique** — transactions reçues, envoyées, comportement typique.
4. **Suivre les flux** — vers où vont les fonds ? Exchange ? Mixer ? Autre wallet ?
5. **Identifier points d'attribution** — passages par exchange KYC comme angles pour futures requêtes légales (via autorités).
6. **Cartographier cluster** — autres adresses probablement contrôlées, mises en relation avec autres acteurs.

**Intégration dans rapport** : adresses observées listées comme IoC, graphes de flux, identification des exchanges traversés, évaluation du profil financier (volumes, fréquence, patterns).

Le cours **OSINT Crypto** couvre cette discipline en profondeur.

[^oxt-2]: Spark, [quel explorateur Bitcoin utiliser](https://www.spark.money/tools/which-bitcoin-explorer-should-i-use), 2026.
[^mih-2026]: Möller et al., [How Reliable Is the Multi-Input Heuristic?](https://arxiv.org/abs/2607.07414), version de septembre 2026.
[^sterlingov]: Tribunal fédéral de Washington, [décision du 29 février 2024](https://storage.courtlistener.com/recap/gov.uscourts.dcd.232431/gov.uscourts.dcd.232431.259.0_2.pdf), affaire Sterlingov.
[^iocta-3]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^chipmixer-2]: Europol, [ChipMixer démantelé](https://www.europol.europa.eu/media-press/newsroom/news/one-of-darkwebs-largest-cryptocurrency-laundromats-washed-out), 15 mars 2023.
[^tornado-storm]: Decrypt, [nouveau procès repoussé à avril 2027](https://decrypt.co/376577/roman-storms-tornado-cash-retrial-pushed-to-april-2027), 2026.
[^grinex]: Trésor américain, [sanctions contre Garantex, Grinex et leur réseau](https://home.treasury.gov/news/press-releases/sb0225), 14 août 2025.

---
