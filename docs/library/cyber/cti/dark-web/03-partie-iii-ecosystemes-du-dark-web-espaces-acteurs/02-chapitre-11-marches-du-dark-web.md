---
title: Chapitre 11 — Marchés du dark web
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie III — Écosystèmes du DARK WEB : espaces, acteurs et culture'
  - index.md
---

histoire, fonctionnement, évolution

Les **marchés** (marketplaces) sont les plateformes d'e-commerce clandestin — la couche la plus visible et la plus médiatisée du dark web. Après Silk Road, plusieurs dizaines ont existé et disparu.

## 11.1 Anatomie d'un marché

Un marché dark web typique présente une interface familière. Comparable à Amazon ou eBay dans son ergonomie, avec des différences structurantes.

**Catégories de produits** :

- Drogues (cannabis, cocaïne, MDMA, amphétamines, opioïdes, psychédéliques) — catégorie historique dominante.
- Digital goods : comptes, credentials, accès, exploits, malware, guides.
- Documents : faux permis, faux passeports, modèles de factures, templates.
- Services : hacking sur commande, DDoS, escrow, physical services (rares).
- Armes : présent sur certains marchés mais marginalement, majoritairement scam.
- Fraude : carding tools, dumps, fullz.

**Fonctionnalités** : listings avec photos, descriptions, stock, prix (multiple devises crypto) ; panier et checkout ; **escrow** ; dispute resolution ; ratings et reviews ; messagerie interne ; 2FA et PGP obligatoires sur les marchés sérieux.

**Accès** : adresse .onion communiquée via listes communautaires, forums affiliés. Inscription : email jetable, pseudonyme, création de compte. Authentification : login + password + 2FA PIN + parfois PGP challenge.

## 11.2 Les grands marchés historiques et actuels

**Silk Road (2011-2013)** — pionnier, traité Ch.2.

**Silk Road 2.0 (2013-2014)** — successeur immédiat, saisi lors d'operation Onymous.

**Evolution Market (2014-2015)** — grand marché de son époque, exit scam retentissant en mars 2015 (~12 M USD).

**Agora (2013-2015)** — longévité notable, fermeture volontaire par ses opérateurs.

**AlphaBay (2014-2017)** — plus grand marché de l'histoire au moment de sa saisie (Ch.2).

![Page de saisie d’AlphaBay, avec les logos des polices participantes](../../../../assets/dark-web-alphabay-saisie.webp)

*La page de saisie d’AlphaBay, juillet 2017. Image : ministère américain de la Justice, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AlphaBay_shutdown_notice.png), domaine public.*

**Hansa (2013-2017)** — « capté » par la police néerlandaise pendant près d'un mois en 2017, à cheval sur la saisie d'AlphaBay.

**Dream Market (2013-2019)** — longue durée de vie, fermeture volontaire des opérateurs avril 2019.

**Wall Street Market (2016-2019)** — tentative d'exit scam, puis arrestations allemandes.

**Empire Market (2018-2020)** — exit scam août 2020, ~30 M USD.

**Hydra (2015-2022)** — dominant russophone, traité Ch.2.

**Tombés récemment** :

- **Incognito** (2020-2024) : exit scam doublé d'un **chantage** aux utilisateurs (payer ou voir ses achats publiés). Son propriétaire a été condamné à trente ans de prison en février 2026, pour plus de 105 millions de dollars de drogue vendue[^incognito-2].
- **Archetyp** (2020-2025) : premier marché occidental, uniquement en Monero, saisi en juin 2025. 612 000 comptes, 3 200 vendeurs ; neuf ans de prison pour son opérateur, décision non définitive[^archetyp-4].
- **Abacus** (2021-2025) : disparu en juillet 2025, très probable exit scam, peu après l'afflux d'utilisateurs venus d'Archetyp.

**Marchés actifs en 2025-2026** (à revérifier avant chaque usage) :

- **Russophones** : Kraken domine nettement (environ 900 millions de dollars de janvier à septembre 2026), devant BlackSprut (140), Mega (90) et OMG!OMG! (50)[^trm-ru-2]. Ils pèsent environ 95 % du total mesuré, **hors Monero** : les marchés occidentaux qui n'acceptent que Monero échappent donc à ce compte.
- **Occidentaux** : volumes plus petits et rotation rapide (BlackOps, TorZon, MGM Grand selon les périodes). Europol a vu BlackOps passer d'environ 42 000 à 64 000 annonces après la chute d'Archetyp[^iocta-2].
- **Francophones** : *Dark French Anti System*, saisi en septembre 2025, était présenté comme la dernière grande plateforme française, après La Main Noire (2018), French Deep Web et Le Monde Parallèle (2021)[^dfas].

**Les vendeurs restent la cible après la chute du marché** : les bases saisies alimentent des vagues d'arrestations, comme l'opération TorNado (354 personnes)[^tor-nado].

## 11.3 Le modèle économique d'un marché

**Revenue** : commissions 2-5% sur transactions (parfois jusqu'à 10%) prélevées via l'escrow ; fees vendor (inscription 100-1 000 USD, fees mensuels, promotion payante) ; fees acheteur (dépôt minimum) ; advertising.

**Coûts** : hosting bulletproof (5 000-30 000 USD/mois selon scale), développement, modération, sécurité (audits, DDoS), marketing.

Un grand marché génère plusieurs millions à plusieurs dizaines de millions USD par an. Hydra à son apogée : environ 80 % des transactions en cryptomonnaies liées aux marchés du darknet en 2021 (Ch.2).

## 11.4 La dynamique de l'exit scam

**Phase 1 — Build-up**. Les opérateurs construisent la confiance et font croître le volume d'escrow. Plus le volume est haut, plus la « prime de départ » est attrayante.

**Phase 2 — Signals**. Dégradation qualité — support moins réactif, disputes mal résolues, retards de déblocage. Certains vendeurs s'alarment sur les forums.

**Phase 3 — Retention**. Ralentissement des withdrawals — délais accrus, vérifications supplémentaires. Les fonds s'accumulent.

**Phase 4 — Disappearance**. Le marché devient inaccessible. Les opérateurs ont transféré les fonds et disparu.

**Phase 5 — Succession**. Parfois, des « rescue » se proposent de racheter la base. Rarement efficace — la confiance est cassée.

Exit scams majeurs : Evolution (~12 M USD, 2015), Empire (~30 M USD, 2020). La probabilité d'exit scam augmente quand le marché grandit, que la pression policière monte, ou qu'un concurrent tombe et gonfle d'un coup les dépôts (Abacus après Archetyp). Le **multisig** réduit le gain possible d'une fuite, d'où son intérêt comme indice (Ch.19).

## 11.5 Les marchés spécialisés 2024-2026

L'époque des grands marchés généralistes AlphaBay décline au profit de marchés **spécialisés**.

- **Marchés de logs** : Russian Market leader. Spécialisation totale sur les stealer logs (Ch.15). Actif depuis 2019 environ, renforcé par la chute de Genesis en 2023.
- **Marchés de fraude** : cartes bancaires, comptes bancaires, accès PayPal/Venmo, fullz. BriansClub ; Joker's Stash, fermé par son opérateur en février 2021 après des saisies partielles.
- **Marchés de SaaS criminel** : RaaS, PhaaS, DDoS-aaS. Interface orientée services avec abonnements.
- **Marchés d'accès** : IAB sur leurs propres plateformes ou via forums. Annonces et négociations plutôt que catalogue.
- **Marchés de malware** : vente de malware spécifique, crypters, loaders. Souvent intégrés aux forums.

Cette spécialisation reflète la **professionnalisation** de la cybercriminalité : chaque segment a ses acteurs, ses codes, ses mécanismes de confiance.

## 11.6 Investigation sur un marché : ce qu'on peut observer

Pour un analyste CTI, un marché offre plusieurs types d'observations utiles.

**Pricing intelligence** : prix observés donnent une grille pour évaluer les signals (Ch.14 sur les données, Ch.15 pour les stealer logs).

**Vendor profiling** : histoire d'un vendeur (ancienneté, transactions, ratings, spécialisations). Profils anciens avec beaucoup de transactions = acteurs établis, annonces plus susceptibles d'être authentiques, sauf compte racheté ou sortie prévue.

**Victim signaling** : annonces mentionnant des cibles nommées (entreprises, secteurs, géographies) donnent des signaux pour le monitoring défensif.

**Trends** : évolution du volume de certains types de produits (hausse des ventes credentials cloud AWS depuis 2022 = signal industry-wide).

**Indicators** : adresses crypto observées comme paiements, pseudonymes vendeurs/acheteurs, infrastructures mentionnées.

**Limites** : tout ce qui est sur un marché n'est pas authentique. Scams, recyclages, agit-prop — l'analyste doit rester critique (Ch.32).

[^incognito-2]: Département de la Justice, [trente ans de prison pour le propriétaire d'Incognito Market](https://www.justice.gov/usao-sdny/pr/incognito-market-owner-sentenced-30-years-operating-one-worlds-largest-online), février 2026.
[^archetyp-4]: OCCRP, [neuf ans de prison pour l'opérateur d'Archetyp](https://www.occrp.org/en/news/germany-sentences-darknet-drug-market-operator-to-9-years), décembre 2026. Décision non définitive.
[^trm-ru-2]: TRM Labs, [les marchés russophones vers 1,7 milliard de dollars](https://www.trmlabs.com/resources/blog/russia-escalates-prosecutions-of-darknet-market-figures-as-volume-heads-toward-usd-17-billion), 2026. Monero n'est pas compté.
[^iocta-2]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^dfas]: Franceinfo, [une plateforme française du darknet démantelée](https://www.franceinfo.fr/faits-divers/lutte-contre-la-cybercriminalite-une-plateforme-du-darknet-demantelee-600-000-euros-saisis_7488166.html), septembre 2025.
[^tor-nado]: BleepingComputer, [354 vendeurs et acheteurs arrêtés](https://www.bleepingcomputer.com/news/security/police-arrest-354-vendors-buyers-in-global-cybercrime-crackdown/), 2026.

---
