---
title: Annexe G — Outils par usage (catalogue raisonné)
source: Cyber/02 OSINT/Finance & cryptoactifs/OSINT & cryptoactifs.md
note: OSINT & cryptoactifs
up:
- - OSINT & cryptoactifs
  - ../index.md
- - Annexes
  - index.md
---

## G.1 Explorateurs blockchain (gratuits)

**Bitcoin** :

- Mempool.space — référence moderne, API généreuse
- Blockstream.info (Esplora) — solide
- Blockchain.com — historique
- BTC.com — statistiques mining
- OXT.me — analyses Bitcoin avancées (hors service depuis 2024)
- Blockchair.com — multi-chain

**Ethereum et EVM** :

- Etherscan.io — référence absolue
- BscScan, PolygonScan, Arbiscan, Optimistic Etherscan, Basescan, Snowtrace, FtmScan — clones par chaîne
- Beaconcha.in — beacon chain Ethereum
- Tenderly.co — debugging avancé
- Phalcon (BlockSec) — forensique

**TRON** : Tronscan.org

**Solana** : Solscan.io, Solana Explorer

**XRP** : XRPSCAN, Bithomp

**Cosmos écosystème** : Mintscan.io

**MultiversX** : MultiversX Explorer

## G.2 Outils professionnels (payants)

**Investigation** :

- **Chainalysis Reactor** — référence industrie. Réservoir de labels propriétaires.
- **TRM Labs Investigations** — concurrent. Excellente couverture multi-chaînes.
- **Elliptic Investigator** — alternative. Strong DeFi.
- **CipherTrace** — Mastercard.
- **Crystal** — Bitfury.
- **Scorechain, Merkle Science** — challengers.

**AML / Compliance** :

- **Chainalysis KYT** — temps réel.
- **TRM Know Your VASP** — risk rating.
- **Elliptic Discovery** — screening.

**Spécialisés** :

- **Coinpath / Bitquery** — données blockchain via GraphQL.
- **Glassnode, Nansen** — analytics.
- **Spot On Chain** — alertes.

## G.3 Visualisation

- **Maltego** (Pro) — référence OSINT investigation.
- **Gephi** — open source, analyse réseau.
- **Graphistry** — GPU, grands graphes.
- **Cytoscape** — JS-based.
- **Mermaid** (Markdown) — graphes simples.
- **Excalidraw / drawio** — manuel propre.

## G.4 Capture et preuve

- **Hunchly** — captures HTML + screenshots.
- **Save Page WE** (extension navigateur) — captures simples.
- **wget / curl** — captures via CLI.
- **OpenTimestamps** — anchoring blockchain.
- **WORM storage** — solutions enterprise.

## G.5 OSINT crypto enrichissement

- **Arkham Intelligence** — attribution publique.
- **DeBank** — portfolio explorer.
- **Dune Analytics** — dashboards SQL.
- **Token Sniffer / GoPlus** — analyse tokens.
- **Revoke.cash** — approvals.
- **Chainabuse** — scams.
- **Whale Alert** — grosses transactions.

## G.6 Détection cross-chain

- **Wormhole Scan** — bridge Wormhole.
- **Stargate Finance** — bridge Stargate.
- **socket.tech, debridge.finance** — explorateurs cross-chain.
- **Reactor / TRM** — automatique pour bridges majeurs.

## G.7 Sanctions

- **OFAC SDN list** — treasury.gov, format text/JSON/XML.
- **EU Sanctions Map** — sanctionsmap.eu.
- **UK FCDO sanctions list**.
- **Chainalysis / TRM** — intègrent sanctions automatiquement.

## G.8 Scripts Python

Bibliothèques utiles :

- `web3.py` — Ethereum
- `tronpy` — TRON
- `python-bitcoinlib` — Bitcoin
- `requests` + APIs explorers
- `pandas` — manipulation données
- `networkx` — graphes
- `pycoingecko` — prix historiques

## G.9 Veille

- Twitter/X : @zachxbt, @scamsniffer, @samczsun, @pcaversaccio, @tayvano_, @0xfoobar, @MetaSleuth, @MistTrack_io, @Chainalysis, @TRMLabs, @ellipticinc
- Newsletters : Rekt News (DeFi hacks), Defiant, Crypto Crime Cartel Cypher
- Rapports annuels : Chainalysis Crypto Crime Report, TRM Labs Annual Reports, Elliptic Reports
- FATF : reports VASP, sanctions, virtual assets
- Communautés : SEAL ISAC, Crypto ISAC, OnChain Investigators

-----
