---
title: Chapitre 27 — Hacks DeFi et compromission de wallets
source: Cyber/02 OSINT/Finance & cryptoactifs/OSINT & cryptoactifs.md
note: OSINT & cryptoactifs
up:
- - OSINT & cryptoactifs
  - ../index.md
- - Partie V — Typologies d’abus crypto
  - index.md
---

Les hacks DeFi et compromissions de wallets représentent des **milliards USD/an** depuis 2021 selon Chainalysis. Différent du ransomware (où victime paie volontairement) — ici, fonds sont **volés** sans consentement.

## 27.1 Hacks de protocoles DeFi

**Vecteurs typiques** :

**Vulnérabilités de smart contracts**. Bug dans le code (re-entrancy, overflow, logique faillible). Permet à attaquant de drainer le protocole.

**Compromission de clés admin**. Si un protocole DeFi a des fonctions admin (upgrade, pause, mint), compromission de la clé admin = takeover total.

**Oracles attaques**. Manipulation des oracles de prix utilisés par le protocole. Permet de profiter des conditions favorables artificielles.

**Flash loan attacks**. Combinaison de flash loans (prêts non-collatéralisés sur 1 transaction) avec exploitation de vulnérabilités. Permet à attaquant sans capital initial de drainer un protocole.

**Bridge exploits**. Bridges cross-chain sont particulièrement vulnérables (combinaison de smart contracts complexes et de validateurs externes). Cf Ronin (Ch.43), Wormhole (2022, 326 M USD), Nomad (2022, 190 M USD), Multichain (2023, 130 M USD).

**Cas marquants** :

- **Ronin Network** (mars 2022, 625 M USD) — Lazarus / DPRK.
- **Wormhole** (février 2022, 326 M USD) — restitution partielle suite à exploit reverse.
- **Nomad** (août 2022, 190 M USD) — exploitation chaotique multi-acteurs.
- **Mango Markets** (octobre 2022, 117 M USD) — Avraham Eisenberg, reconnu coupable en 2024. Un juge fédéral a annulé cette décision en mai 2025.[^mango]
- **Curve Finance** (juillet 2023, 70 M USD).
- **Mixin Network** (septembre 2023, 200 M USD).
- **Multiple en 2024-2026** : pertes cumulées en milliards.

**Bilan annuel** : l’année 2026 a battu tous les records. Entre janvier et début décembre, Chainalysis compte plus de 10 milliards de dollars volés, contre 4,34 milliards pour l’année 2025. Les plateformes et services concentrent 88 % des pertes ; les portefeuilles personnels représentent 1,3 milliard et près de 105 000 victimes.[^vols26-2]

## 27.2 Compromission de wallets utilisateurs

**Vecteurs** :

**Stealer logs**. Malware (Lumma, RedLine, Vidar, etc.) qui vole credentials, cookies, seed phrases stockées localement. Cf cours Dark Web.

**Phishing de seed phrase**. Sites imitant wallet officiel demandant seed phrase « pour vérification ».

**Compromission email + reset MFA**. Reset password exchange / SMS swap / SIM swap.

**Approval phishing / drainers** (Ch.9). Site faux qui fait signer approval, drainer vide le wallet.

**Compromission physique**. Vol d’un portefeuille matériel, menaces, séquestration. Ces agressions restent minoritaires, mais la France est devenue le pays où l’on en connaît le plus : 30 cas publics pendant le premier semestre 2026, contre 19 pour toute l’année 2025.[^wrench]

**Bilan** : Chainalysis 2024-2025 souligne **augmentation forte** des fonds volés via compromission de wallets personnels. Particulièrement pour adresses high-value (whale wallets).

## 27.3 Reconnaître un hack vs vol vs scam

**Hack DeFi** :

- Exploit technique d’un protocole.
- Smart contract vidé.
- Souvent montant élevé (millions à centaines de millions USD).
- Communauté DeFi alertée immédiatement (twitter, dashboards).

**Compromission wallet individuel** :

- Wallet personnel vidé.
- Drainer ou transfert direct.
- Montants variables (quelques USD à millions USD).
- Souvent identifié par victime via alerte mouvement inattendu.

**Scam** (rug pull, fake token, etc.) :

- Investisseurs ont **volontairement** investi.
- Token déprécié à zéro après dump du créateur (rug pull).
- Différent du hack — pas de vulnérabilité exploitée techniquement, mais escroquerie sur l’intention.

L’enquête diffère selon catégorie.

## 27.4 Méthode d’enquête : hack DeFi

**Étape 1 — Détection / annonce**. Souvent annoncé immédiatement par victime ou observers (Twitter/X, Rekt News, Defi Watch).

**Étape 2 — Identification de la transaction d’exploit**. Le hash de la transaction où l’exploit s’est produit est public (sinon on cherche dans les transactions du protocole).

**Étape 3 — Lecture de la transaction**. Sur Etherscan / Phalcon / Tenderly :

- Comprendre la **logique exploit**.
- Identifier les **smart contracts** appelés.
- Identifier les **adresses attaquant**.

**Étape 4 — Suivi des fonds volés**. Méthode standard. Souvent les attaquants utilisent immédiatement Tornado Cash, bridges, ou d’autres techniques d’obfuscation.

**Étape 5 — Identification de l’attaquant**. Si trace publique (white hat hack annoncé), identification facile. Si exploit anonyme, attribution probable via patterns.

**Étape 6 — Coopération avec protocole victime et exchanges**. Souvent demande de gel à exchanges si fonds y atterrissent. Bounty du protocole pour incitation à restitution.

**Étape 7 — Rapport et action**.

## 27.5 Méthode d’enquête : compromission wallet

**Étape 1 — Indices initiaux**. La victime fournit son adresse, le timestamp du drainage, et idéalement des informations sur le vecteur (« j’ai cliqué sur ce lien… », « je crois que mon ordinateur a un virus… »).

**Étape 2 — Lecture des transactions de drainage**. Sur Etherscan, les **dernières transactions** du wallet de la victime montrent où sont allés les fonds.

**Étape 3 — Identification du drainer**. Si pattern approval phishing : voir les transactions d’`approve` précédentes. Identifier le smart contract du drainer.

**Étape 4 — Suivi des fonds drainés**. Le drainer consolide vers son propre wallet, qui ensuite blanchit.

**Étape 5 — Identification du drainer service**. Beaucoup de drainers sont **services-as-a-service** (Inferno Drainer, Pink Drainer historiquement, autres en 2024-2026). Identification du service permet attribution macro.

**Étape 6 — Coopération**. Si fonds vers exchange régulé : demande de gel.

## 27.6 Limites

**Récupération**. Variable. Hacks DeFi : parfois récupération via négociation (white hat reward) ou pression. Compromissions individuelles : récupération rare.

**Attribution**. Hacks sophistiqués (Lazarus) : attribution publique parfois. Drainers individuels : souvent anonymes.

**Vitesse**. Les hackers sont rapides. Les premières heures sont critiques. Si l’enquête ne démarre pas dans la journée, fonds souvent déjà out.

## 27.7 Tendances 2024-2026

**Hacks DeFi** : continuent à grand échelle. Bridges restent ciblés.

**Drainer-as-a-service** : démocratisation des drainers, baisse de la barrière technique.

**Lazarus** : continue à dominer les hacks majeurs. ~Mrd USD/an attribués.

**Compromission de wallets via stealer logs** : croissance massive.

**Retraits forcés via violence physique** : émergent (« 5 dollar wrench attacks », attaques contre des holders identifiés).

## Le code n’est qu’une partie du vol

On imagine un génie qui découvre une faille mathématique. Beaucoup de grands vols commencent autrement : une offre d’emploi, un fichier piégé, un ordinateur de développeur ou une interface modifiée. En 2026, la préparation du vol de Binance a commencé des mois à l’avance par un faux recrutement, selon Chainalysis.[^vols26-2] Les signataires peuvent approuver sincèrement une transaction dont l’écran ne montre pas le véritable effet.

L’enquête doit donc réunir trois calendriers : les actions du programme, les connexions des employés et les mouvements des fonds. Le premier explique comment l’argent est sorti. Le second montre comment l’attaquant est entré. Le troisième aide à le bloquer et à le relier à d’autres affaires. Une équipe qui regarde seulement la blockchain risque de rater l’ordinateur encore compromis.

La communication publique demande du soin. Les utilisateurs ont besoin d’être prévenus, mais publier trop tôt une faille toujours ouverte aide de nouveaux voleurs. L’équipe corrige ou suspend d’abord le service lorsqu’elle le peut, donne les adresses utiles aux plateformes et indique clairement ce que les utilisateurs doivent faire.

## Les violences contre les détenteurs

Un portefeuille très bien protégé ne sert à rien si une personne est menacée chez elle. La France a connu une forte hausse de ces agressions, liée notamment à des fuites de données qui révélaient des détenteurs importants.[^wrench] La première protection consiste à ne pas publier son patrimoine, ses adresses ou ses habitudes. En cas de menace, la vie passe avant les fonds. L’enquête financière commence seulement lorsque les personnes sont en sécurité.

-----

[^mango]: Decrypt, [Mango Markets Attacker Has Conviction Overturned](https://decrypt.co/322183/mango-markets-attacker-conviction-overturned-why), mai 2025.
[^vols26-2]: PPC Land, [Suspected North Korean hackers took $8bn of 2026's record $10bn crypto haul](https://ppc.land/suspected-north-korean-hackers-took-8bn-of-2026s-record-10bn-crypto-haul/), d'après Chainalysis, 20 décembre 2026.
[^wrench]: The Block, [France emerges as 'wrench attack' hotspot](https://www.theblock.co/news/regulation/2026-08-06-more-than-30-million-stolen-in-violent-crypto-attacks-in-2026-as-france-emerges-as-wrench-attack-hotspot-chainalysis-410984), d'après Chainalysis, août 2026.
