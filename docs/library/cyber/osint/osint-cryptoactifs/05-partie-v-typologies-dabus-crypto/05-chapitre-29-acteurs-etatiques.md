---
title: Chapitre 29 — Acteurs étatiques
source: Cyber/02 OSINT/Finance & cryptoactifs/OSINT & cryptoactifs.md
note: OSINT & cryptoactifs
up:
- - OSINT & cryptoactifs
  - ../index.md
- - Partie V — Typologies d’abus crypto
  - index.md
---

Lazarus et contournement de sanctions

Les acteurs étatiques sophistiqués utilisent le crypto à grande échelle. **Lazarus** (DPRK / Corée du Nord) est l’archétype documenté. Les opérations de contournement de sanctions (Russie post-2022, Iran) sont également structurantes.

## 29.1 Le profil Lazarus

**Lazarus Group** (alias APT38, alias Hidden Cobra). Cluster d’acteurs DPRK opérant sous direction du Bureau 121 / Reconnaissance General Bureau (RGB).

**Évolution** :

- 2014-2016 : ciblage banques traditionnelles (SWIFT). Heist Bangladesh Bank 2016 : 81 M USD.
- 2017+ : pivot massif vers crypto. Cible exchanges, particuliers, DeFi.
- 2022+ : domination des plus gros vols crypto annuels.

**Cas marquants attribués** :

- **Ronin Network** (mars 2022, 625 M USD).
- **Harmony Bridge** (juin 2022, 100 M USD).
- **Atomic Wallet** (juin 2023, 100 M USD).
- **CoinEx** (septembre 2023, 54 M USD).
- **Stake.com** (septembre 2023, 41 M USD).
- **DMM Bitcoin** (mai 2024, 308 M USD).
- **Bybit** (février 2025, environ 1,5 Mrd USD).
- **Drift** (avril 2026, 280 M USD) et **Bitget** (septembre 2026, 387,5 M USD).
- **Binance** (29 octobre 2026, environ 6,3 Mrd USD), le plus gros vol de cryptoactifs jamais enregistré, attribué par le FBI au groupe TraderTraitor.[^binance]

Estimations cumulées : **près de 15 milliards USD**, en ajoutant les quelque 8 milliards de 2026 aux 6,75 milliards comptés jusqu’à fin 2025. Selon TRM Labs et Chainalysis, Lazarus est l’acteur étatique le plus prolifique en crypto.

**Usage des fonds** : finance les programmes étatiques DPRK, contourne les sanctions internationales.

## 29.2 TTP Lazarus crypto

**Vecteurs d’accès** :

- Phishing sophistiqué (fake recruiters, fake job offers — « Operation Dream Job »).
- Compromission d’employés clés d’exchanges et protocoles.
- Vulnérabilités de smart contracts.
- Compromission d’infrastructure (nodes, relayers).

**Patterns de blanchiment** :

- **Tornado Cash** historiquement (avant les sanctions d’août 2022, pendant et après).
- **Bridges cross-chain** intensifs.
- **CoinJoin** Bitcoin.
- **Conversion en privacy coins** (Monero) parfois.
- **Off-ramp via OTC asiatiques** (Russie, Asie centrale).
- **Réseau de mules** pour cashout.

**Sophistication opérationnelle** : OPSEC souvent élevée. Wallets fraîs, infrastructure rotative, blanchiment méticuleusement structuré.

## 29.3 Reconnaître un cluster Lazarus

**Indicators** (selon TRM, Chainalysis, FBI) :

- Adresses précédemment attribuées à Lazarus dans les bases vendor.
- Patterns de blanchiment cohérents avec doctrine Lazarus.
- TTP de compromise compatibles.
- Liens infrastructure (mêmes serveurs, même malware family).

**Important** : Lazarus n’est **pas** la seule explanation pour des patterns sophistiqués. Sur-attribution est piège. Validation requise.

## 29.4 Sanctions et coopération

**OFAC** :

- A sanctionné de multiples wallets Lazarus.
- Sanction Tornado Cash (août 2022) cite Lazarus comme une des raisons.
- Mises à jour régulières.

**FBI** : très actif sur ransomware DPRK et Lazarus. Multiple advisory et identifications publiques.

**Coopération internationale** : tendue (DPRK n’est pas coopératif), mais pression des US/UE/Japon/Corée du Sud sur exchanges et points de cashout.

## 29.5 Russie et contournement de sanctions

Depuis 2022, contournement de sanctions Russie via crypto est documenté.

**Acteurs** :

- Particuliers russes contournant restrictions financières.
- Exchanges russes / liés (Garantex, sanctionné OFAC).
- Acteurs étatiques utilisant crypto pour transactions internationales.

**Outils** :

- Stablecoins (USDT-TRON dominant).
- P2P trading, sur des plateformes ou par messagerie (LocalBitcoins, le plus connu, a fermé en 2023).
- OTC desks dans juridictions permissives.

**Pour l’enquêteur** : flux Russie-related identifiables par patterns. Coopération avec exchanges pour gel possible (USDT-Tether a gelé multiples adresses Russie sur réquisition).

## 29.6 Iran et autres

**Iran** : usage crypto pour contourner sanctions, financer programmes étatiques. Cluster acteurs étatiques iraniens (« Pioneer Kitten », « APT34 », autres) avec activité crypto.

**Autres acteurs étatiques** : Chine (moins dans crypto direct, plus dans surveillance et minage), pays émergents avec capacité cyber moindre.

## 29.7 Méthode d’enquête : acteurs étatiques

**Étape 1 — Hypothèse étatique**. Patterns sophistiqués + indicateurs ne signifient **pas automatiquement** acteur étatique. Validation requise.

**Étape 2 — Recoupement avec bases vendor**. Chainalysis, TRM, Elliptic ont des labels « Lazarus », « Iran-related », etc. avec des niveaux de confiance.

**Étape 3 — Recoupement avec sources publiques**. OFAC SDN, FBI advisory, Mandiant / CrowdStrike threat reports.

**Étape 4 — Analyse TTP**. Patterns techniques (vecteurs, infrastructure, malware) si applicables.

**Étape 5 — Coopération**. Impossible directement (les acteurs sont étatiques). Coopération via FBI / Europol / autorités équivalentes pour suivre les flux et identifier points d’action (exchanges traversés, cashout).

**Étape 6 — Rapport et calibration**. Attribution étatique nécessite calibration prudente (cf Ch.18). Rarement « certain » sans accès renseignement classifié.

## 29.8 Limites

**Attribution civile impossible**. L’identification des opérateurs individuels au sein de Lazarus est réservée aux services de renseignement. OSINT identifie les **clusters** et **patterns**, pas les **individus**.

**Coopération minimale avec juridictions sanctuaires**. DPRK, Russie, Iran ne coopèrent pas. Action via points externes (exchanges, services, transit).

**Récupération limitée**. Quelques cas (Bitfinex saisie 3,6 Mrd, autres opérations FBI), mais dans l’ensemble, fonds Lazarus difficiles à récupérer.

## 29.9 Tendances 2024-2026

**Lazarus en croissance**. Vols cumulés en milliards USD/an.

**Sophistication croissante**. Usage de tous les outils d’obfuscation (mixers post-Tornado, bridges, privacy coins, réseaux de mules complexes).

**Coopération internationale renforcée**. Mais lente et fragmentée.

**Sanctions ciblées** : OFAC continue d’ajouter wallets et entités. UE suit progressivement.

**Pour l’analyste** : les acteurs étatiques sont **angle stratégique** pour les services de renseignement et CTI privé senior. Pour l’analyste défensif d’organisation, les détecter dans son périmètre = **alerte rouge** justifiant escalade immédiate (ANSSI, DGSI selon contexte).

## Une course à l’intérieur du blanchiment

Le vol peut prendre vingt minutes. Transformer des milliards en argent utilisable demande des mois. Le voleur doit traverser des plateformes, trouver des acheteurs et éviter les gels. Le groupe agit donc très vite au début, pour quitter les jetons blocables, puis ralentit lorsqu’il cherche des intermédiaires. Le calendrier contient ces deux rythmes.

En 2026, les défenseurs ont bloqué une part inhabituelle des sommes volées à Binance. Cette réussite vient de la préparation : contacts déjà connus, adresses partagées rapidement et procédures ouvertes la nuit. Une entreprise qui cherche le numéro du bon service après le vol commence la course avec du retard.

## Attribuer sans faire de politique

L’attribution à un État combine le suivi des fonds, les logiciels malveillants, les serveurs, les comptes utilisés et parfois du renseignement non publié. Une adresse seule ne suffit pas. Lorsque le FBI attribue un vol, votre rapport doit écrire « le FBI attribue », surtout si les preuves détaillées ne sont pas publiques. Vous rapportez une position officielle, avec sa date et ses limites, au lieu d’affirmer que vous l’avez démontrée vous-même.

-----

[^binance]: BleepingComputer, [FBI links $6.3 billion Binance crypto heist to North Korean hackers](https://www.bleepingcomputer.com/news/security/fbi-links-63-billion-binance-crypto-heist-to-north-korean-hackers/), 1er novembre 2026.
