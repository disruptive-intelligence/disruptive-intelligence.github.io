---
title: Annexe D — Outils d'investigation dark web
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Annexes
  - index.md
---

## D.1 Environnements et navigateurs

| Outil | Usage | Coût |
|---|---|---|
| **Tor Browser** | Navigation .onion (référence) | Gratuit, open source |
| **Tails** | Distribution Linux live (USB) | Gratuit, open source |
| **Whonix** | Architecture VM Gateway+Workstation | Gratuit, open source |
| **Qubes OS** | OS isolation par VM | Gratuit, open source |
| **VirtualBox / VMware** | Hyperviseur pour VM jetables | Gratuit / payant |

## D.2 Capture et documentation

| Outil | Usage | Coût |
|---|---|---|
| **Hunchly** | Capture structurée, horodatage, condensats ; pas dans Tor Browser | Commercial (99 €/an) |
| **ArchiveWeb.page, Browsertrix** | Archives rejouables (WACZ) | Gratuit, open source |
| **SingleFile** | Page complète en un fichier | Gratuit, open source |
| **oniux, torsocks** | Outils en ligne de commande à travers Tor | Gratuit, open source |
| **EyeWitness, gowitness** | Captures en masse | Gratuit, open source |
| **AIL Framework** | Collecte et analyse de pastes et de .onion (CIRCL) | Gratuit, open source |

## D.3 Plateformes commerciales CTI

| Plateforme | Force principale |
|---|---|
| **Recorded Future** (Mastercard) | Couverture large, intégrations |
| **Flashpoint** | Forums, Telegram, vulnérabilités |
| **Intel 471** | Acteurs, cybercrime en profondeur |
| **SOCRadar** | Accessible aux structures moyennes |
| **Flare** | Fuites, stealer logs |
| **DarkOwl** | Exploration étendue des .onion |
| **Bitsight** (ex-Cybersixgill) | Collecte automatisée, profilage |
| **Hudson Rock** | Stealer logs |
| **KELA** | Cybercrime russophone |
| **Group-IB** | Europe, Asie |

Tarifs sur devis, de quelques milliers à plusieurs centaines de milliers d'euros par an. Demander un **essai sur ses propres domaines** : c'est la seule comparaison utile.

## D.4 OSINT et pivoting

| Outil | Usage |
|---|---|
| **Maltego** | Graphing relations entités |
| **SpiderFoot** | Reconnaissance automatisée |
| **Have I Been Pwned** | Vérification breaches publics |
| **DeHashed** | Contenu de fuites, revendu : avis juridique préalable (Ch.48) |
| **LeakCheck, Snusbase** | Même réserve |
| **IntelX** | Archives leaks et .onion |
| **GitHub dorking** | Secrets dans repos publics |
| **Reverse image search** | Google Images, TinEye, Yandex |
| **DomainTools, SecurityTrails, ViewDNS** | WHOIS, DNS history |
| **Shodan, Censys** | Recherche infrastructure exposée |

## D.5 Analyse blockchain

| Outil | Force |
|---|---|
| **Chainalysis** (Reactor, KYT) | Standard industrie, labellisation massive |
| **TRM Labs** (Forensics) | Compliance et investigation |
| **Elliptic** (Navigator) | Graphing et labellisation |
| **Crystal Intelligence, Merkle Science** | Autres plateformes commerciales |
| **Arkham** | Étiquettes ouvertes, contributives : à vérifier |
| **Breadcrumbs.app** | Graphes, accès gratuit limité |
| **WalletExplorer** | Clustering basique |
| **Blockstream.info, Mempool.space** | Explorateurs Bitcoin |
| **Etherscan, Tronscan** | Explorateurs Ethereum et TRON |

## D.6 Threat intelligence platforms

| Plateforme | Usage |
|---|---|
| **MISP** | Plateforme open source de partage d'IoC |
| **OpenCTI** | Plateforme open source TI |
| **Anomali ThreatStream, ThreatConnect, EclecticIQ** | Commerciales |
| **Recorded Future, Flashpoint, etc.** | Plateformes commerciales (incluent TIP) |

## D.7 Surveillance leak sites

| Outil | Usage |
|---|---|
| **RansomLook, ransomware.live** | Suivi public des revendications (Ransomwatch est archivé) |
| **Ransomfeed.it** | Agrégateur public |
| **SOCRadar Threat Hunting** | Commercial |
| **DarkOwl Vision** | Commercial |
| **Plateformes générales CTI** | Recorded Future, Flare, etc. |

## D.8 Outils analyse fichiers

| Outil | Usage |
|---|---|
| **exiftool** | Extraction métadonnées |
| **VirusTotal** | Recherche par **condensat**. Ne jamais y déposer un document client ou volé : il devient accessible à d'autres |
| **Hybrid Analysis, Joe Sandbox, ANY.RUN** | Exécution observée ; versions gratuites **publiques**, même réserve |
| **oletools, pdfid** | Macros et contenu actif, en local |
| **CyberChef** | Conversions, decoding |
| **Wireshark** | Analyse réseau |
| **Volatility** | Analyse mémoire |

## D.9 Communication chiffrée

| Outil | Usage |
|---|---|
| **GPG / GnuPG** | Signature et chiffrement PGP |
| **Gajim, Dino (OMEMO)** | XMPP chiffré ; Pidgin et OTR sont anciens |
| **Signal, Wire** | Messagerie chiffrée pour équipe |
| **Element / Matrix** | Messagerie fédérée ; chiffrement à vérifier salon par salon |
| **OnionShare** | Partage de fichiers via Tor |

---
