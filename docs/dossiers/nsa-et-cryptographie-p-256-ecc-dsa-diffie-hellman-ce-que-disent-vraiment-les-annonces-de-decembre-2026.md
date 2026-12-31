---
title: "NSA et cryptographie : P-256, ECC, DSA, Diffie-Hellman, ce que disent vraiment les annonces de décembre 2026"
date: 2026-12-31
kind: dossier
slug: "nsa-et-cryptographie-p-256-ecc-dsa-diffie-hellman-ce-que-disent-vraiment-les-annonces-de-decembre-2026"
themes:
  - cyber
  - tech
  - geo-ie
rubriques:
  - tech-quantique
  - cyber-menaces-cti
  - geo-souverainete
tags:
  - NSA
  - NIST
  - cryptographie sur courbes elliptiques
  - P-256
  - DSA
  - Diffie-Hellman
  - cryptographie post-quantique
  - cryptanalyse
  - PKI
  - crypto-agilité
events:
  - evt-542e0cb0-2192-4ac5-8eaf-44ae46a11fab
  - evt-735d08a5-1777-4859-af55-c7cb76e25378
  - evt-61921f2e-ece4-4c4e-aadf-b36b93578f54
  - evt-2977f835-6309-4a37-96ff-108bc6431140
  - evt-0eb7f3e1-5352-481d-b8e0-e198caf8df8f
  - evt-7c2a8be3-7fda-4c64-b74a-bafd03cf0009
---

# NSA et cryptographie : P-256, ECC, DSA, Diffie-Hellman, ce que disent vraiment les annonces de décembre 2026

Date de rédaction : 2026-12-31

## Sources de synthèse

Textes officiels :

- **[S1]** NIST, NSA, CISA, ODNI et ONCD, [déclaration conjointe de suivi sur la cryptographie post-quantique](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography), 30 décembre 2026.
- **[S2]** NIST, [accélération du calendrier de transition des algorithmes](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition), 30 décembre 2026.
- **[S3]** NIST, [tableaux de transition, algorithme par algorithme](https://csrc.nist.gov/projects/crypto-transitions/timelines), version du 30 décembre 2026.
- **[S4]** CISA, NSA et ONCD, [déclaration conjointe sur les avancées récentes](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2 décembre 2026.
- **[S5]** NIST, [déclaration sur les implications des recherches récentes](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), 3 décembre 2026.
- **[S6]** BSI (Allemagne), [effets des modèles d'IA avancés sur la cryptographie](https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html), 15 décembre 2026, mis à jour le 18.
- **[S7]** ANSSI, [avis sur les courbes elliptiques et la transition post-quantique](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/), 18 décembre 2026 (lu par extraits, voir « Limites »).
- **[S8]** NCSC (Royaume-Uni), [déclaration sur les algorithmes à migrer](https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration), 30 décembre 2026.

Recherche et analyses techniques :

- **[S9]** Akshima, Bacho, Huang, Kiltz et al., [*A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm*](https://eprint.iacr.org/2026/3187), IACR ePrint 2026/3187.
- **[S10]** Kaarel Kaarelson, [*A Fast Algorithm for Elliptic-Curve Discrete Logarithms*](https://github.com/kaarelkaarelson/fast-ecdlp), dépôt et preuves Lean, octobre-novembre 2026.
- **[S11]** Filippo Valsorda, [« What to Make of the NSA Advisory »](https://words.filippo.io/nsa-advisory/), 2 décembre 2026.
- **[S12]** Symbolic Software, [« How to Interpret the NSA's Followup Guidance »](https://symbolic.software/blog/2026-12-31-usg-post-quantum-follow-up/), 31 décembre 2026.
- **[S13]** Marin Ivezic, PostQuantum.com, [analyse de la décision du NIST](https://postquantum.com/security-pqc/nist-deprecates-p256-ed25519/), 30-31 décembre 2026.
- **[S14]** Marin Ivezic, [état des attaques publiées contre les courbes elliptiques](https://postquantum.com/security-pqc/ai-ecdlp-paper-pipeline/), 15-22 décembre 2026, et [article antérieur sur les algorithmes sous-exponentiels](https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/).
- **[S15]** Marin Ivezic, [où se cachent encore DSA, les groupes 22 à 24 et les couplages](https://postquantum.com/post-quantum/dsa-dh-groups-pairing-cryptography/), 31 décembre 2026.
- **[S16]** Marin Ivezic, [plan de remplacement de P-256 et Ed25519](https://postquantum.com/post-quantum/p256-ed25519-exit-playbook/), 31 décembre 2026.
- **[S17]** Marin Ivezic, [réponses internationales à l'alerte de la NSA](https://postquantum.com/pqc-migration-timelines/pqc-response-nsa-warning/), 13 décembre 2026, mis à jour le 31.
- **[S18]** Marin Ivezic, [BN254 et l'attaque non publiée de la Fondation Ethereum](https://postquantum.com/security-pqc/ethereum-foundation-ecc-attack-bn254/), 16-22 décembre 2026.
- **[S19]** Neal Koblitz et Alfred Menezes, [*A Riddle Wrapped in an Enigma*](https://eprint.iacr.org/2015/1018), IACR ePrint 2015/1018.

Presse et blogs :

- **[S20]** BleepingComputer, [« NSA confirms weaknesses in ECC, DSA, and Diffie-Hellman cryptography »](https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/), 30 décembre 2026.
- **[S21]** SecurityWeek, [« US Government Names Crypto Algorithms at Risk From AI Discoveries »](https://www.securityweek.com/us-government-names-crypto-algorithms-at-risk-from-ai-discoveries/), 31 décembre 2026.
- **[S22]** The Hacker News, [« NSA, CISA Urge Immediate Action on 3 Cryptographic Systems »](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html), 31 décembre 2026.
- **[S23]** Nextgov/FCW, [compte rendu du point presse du 30 décembre](https://www.nextgov.com/cybersecurity/2026/12/us-officials-detail-cryptography-most-risk-recent-ai-labs-discoveries/418028/) (lu par extraits).
- **[S24]** BleepingComputer, [« Anthropic blocks AI-assisted cryptanalysis »](https://www.bleepingcomputer.com/news/security/anthropic-blocks-ai-assisted-cryptanalysis-amid-fears-of-ecc-weakness/), 8 décembre 2026, et [« Google Chrome to block ECDSA P-256 CA certs »](https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/), 4 décembre 2026.
- **[S25]** SecurityWeek, [Meta et Microsoft accélèrent](https://www.securityweek.com/ai-pushes-meta-and-microsoft-to-accelerate-post-quantum-migration/), et [les navigateurs s'éloignent de P-256](https://www.securityweek.com/openai-anthropic-confirm-cryptographic-flaws-as-browsers-move-away-from-p-256/), décembre 2026.
- **[S26]** Éric Freyssinet, [« Post-quantique ou post-IA ? »](https://eric.freyssi.net/blog/post-quantique-ou-post-ia-une-semaine-agitee-pour-la-cryptographie/), 5 décembre 2026.

Analyses et dossier du site :

- **[D1]** [Cryptanalyse par l'IA : la NSA, les laboratoires et le retour des « crypto wars »](cryptanalyse-par-l-ia-la-nsa-les-laboratoires-et-le-retour-des-crypto-wars.md), 6 décembre 2026.
- **[A1]** [Europol et UC3M : données chiffrées captées aujourd'hui, risque de déchiffrement demain](../analyses/europol-et-uc3m-donnees-chiffrees-captees-aujourd-hui-risque-de-dechiffrement-demain.md).
- **[A2]** [Europol : cryptomonnaies face au quantique, signatures exposées et migration à organiser](../analyses/europol-cryptomonnaies-face-au-quantique-signatures-exposees-et-migration-a-organiser.md).

## Sujet et périmètre

Le 30 décembre 2026, la NSA et quatre autres agences américaines ont nommé pour la première fois, dans un texte commun destiné au secteur privé, les familles de cryptographie à remplacer en priorité. Le même jour, le NIST a avancé de huit ans la fin de P-256 et d'Ed25519, deux des algorithmes les plus utilisés d'Internet. Ce dossier est la suite de celui du 6 décembre [D1], qui traitait du conflit politique entre la NSA et les laboratoires d'IA. À cette date, aucun algorithme n'était nommé.

Il répond à cinq questions : **sur quoi reposent ces algorithmes, qu'a dit exactement la NSA, que sait-on des attaques, que change le nouveau calendrier, et que faut-il décider ?**

**Comment le lire.** Les décideurs peuvent s'en tenir au résumé exécutif, puis aux parties 6 et 7. La partie 1 reprend les fondamentaux. Les parties 2 à 5 sont techniques. Quand une conclusion est une déduction du dossier et non l'affirmation d'une source, elle est signalée par *Synthèse du dossier*.

## Résumé exécutif

1. **Quatre familles sont visées, avec deux niveaux d'urgence.** À traiter immédiatement : **DSA**, les **groupes Diffie-Hellman obsolètes** (dont les groupes IKE 22, 23 et 24) et la **cryptographie à couplages**. À remplacer rapidement : les **courbes elliptiques sur corps premier autres que P-384 et P-521**, donc P-256 et Ed25519 [S1].
2. **Personne n'a montré publiquement une attaque praticable contre P-256.** Les agences ne décrivent ni la méthode, ni son coût, ni le nombre de bits de sécurité perdus. Elles disent que leur évaluation n'a pas changé depuis le 2 décembre, date à laquelle elles excluaient une menace « immédiate et généralisée » [S1][S4].
3. **Mais les décisions sont plus parlantes que les mots.** Le NIST laisse RSA-2048 en vie jusqu'à fin 2032 et arrête P-256 fin 2027, alors que P-256 était jugé plus solide. Selon des responsables américains, une attaque contre les trois premières familles demanderait relativement peu de moyens, et nettement plus contre les courbes [S3][S13][S21].
4. **La recherche publique a bougé aussi.** Depuis fin octobre, plusieurs articles revendiquent les premiers algorithmes « sous-exponentiels » contre les courbes elliptiques générales. Aucun n'est utile aux tailles réelles selon leurs propres auteurs, et aucun n'a été validé de façon complète et indépendante. Ils font toutefois tomber l'argument qui justifiait des clés si courtes [S9][S14].
5. **Il n'existe pas de correctif au sens habituel.** La faiblesse est dans les mathématiques. On ne répare pas l'algorithme, on le remplace. Les mises à jour logicielles servent à changer les réglages par défaut.
6. **La cible est le post-quantique, pas P-384.** P-384 et RSA-3072 ne sont que des ponts, eux-mêmes dépréciés après 2028 et interdits après 2032 [S2]. Pour l'échange de clés, l'hybride X25519MLKEM768 reste autorisé et protège dès maintenant.
7. **Les premières échéances réelles tombent dans deux semaines.** Apple le 15 janvier, Microsoft le 23 février, puis Chrome, Edge, Firefox et Apple le 15 mars 2027 écartent les autorités de certification en P-256 [S13][S17].

**En une phrase, pour un comité de direction :** rien n'indique qu'il faille paniquer aujourd'hui, mais P-256 a désormais une date de fin, et une organisation qui ne sait pas où elle l'utilise est en retard.

### Niveau de certitude

| Affirmation | Statut | Fondement |
| --- | --- | --- |
| Des découvertes issues de laboratoires d'IA américains fragilisent une partie de la cryptographie à clé publique | **Établi** par cinq agences et confirmé par OpenAI et Anthropic | [S1][S20] |
| DSA, vieux groupes DH et couplages sont les plus vulnérables | **Affirmé** officiellement, sans explication technique | [S1] |
| P-256 et Ed25519 sont plus faibles que prévu | **Très probable** : c'est le sens des décisions prises, mais aucune agence ne donne de mesure | [S1][S2][S13] |
| P-256 est « cassé » en pratique | **Non établi** publiquement | [S12][S22] |
| L'attaque est classique (sans ordinateur quantique) | **Rapporté** par le *New York Times* ; cohérent avec les textes | [S24] |
| Le coût d'une attaque sur les courbes se chiffre en centaines de millions ou milliards de dollars | **Rapporté de seconde main**, à manier avec prudence | [S13] |
| RSA est touché | **Non affirmé** : RSA est absent de la déclaration | [S1][S20] |
| Les standards post-quantiques du NIST tiennent | **Affirmé** par le NIST après examen des recherches récentes | [S2] |
| Une attaque a déjà été menée contre un système réel | **Aucun cas documenté** | [S20][S22] |

## Chronologie

- **Août 2015** — La NSA annonce qu'elle abandonnera à terme les courbes elliptiques pour le post-quantique et écarte P-256 pour ses propres systèmes. Deux cryptographes y consacrent un article resté célèbre [S19].
- **Juin 2026** — Le décret américain 14412 accélère la migration post-quantique fédérale [S1].
- **27 octobre 2026** — Le NIST publie IR 8547 : P-256 et RSA y sont dépréciés après 2030 et interdits après 2035 [S13].
- **26-28 octobre 2026** — OpenAI et Anthropic publient des réfutations de l'hypothèse du temps exponentiel, une conjecture centrale de l'informatique théorique. Le 28 octobre, une équipe de Bochum en tire un premier algorithme sous-exponentiel contre les courbes elliptiques [S14].
- **2 décembre 2026** — Avis technique de la NSA et déclaration conjointe ONCD-NSA-CISA. Le même jour, Filippo Valsorda conclut que les courbes de 256 bits sont « probablement cassées ou nettement plus faibles » qu'on ne le pensait [S4][S11].
- **3 décembre** — Google annonce que Chrome rejettera les autorités de certification en P-256. Le NIST promet un calendrier « plus agressif » [S5][S24].
- **5 décembre** — OpenAI et Anthropic confirment avoir trouvé, séparément, des faiblesses mathématiques [S25].
- **6 décembre** — La Fondation Ethereum demande de considérer la courbe à couplages BN254 comme non sûre [S18].
- **15-16 décembre** — Kaiyi Zhang (Tsinghua), puis Eike Kiltz (Bochum), publient des algorithmes asymptotiquement bien meilleurs, rédigés en grande partie par IA [S14].
- **18 décembre** — Le BSI et l'ANSSI recommandent d'abandonner les courbes de 256 bits au profit d'au moins 384 bits, à titre transitoire [S6][S7].
- **28 décembre** — OpenSSH 10.7 remplace Ed25519 par ECDSA P-384 comme type de clé par défaut ([notes de version](https://www.openssh.org/releasenotes.html)).
- **30 décembre** — Déclaration conjointe des cinq agences et nouveau calendrier du NIST [S1][S2]. Le NCSC britannique estime que cela « ne change pas le calcul » et garde son échéance du 1er janvier 2031 [S8].

## 1. Les fondamentaux

### 1.1 Deux cryptographies, deux rôles

La **cryptographie symétrique** (AES, ChaCha20) chiffre les données avec une clé que les deux parties partagent déjà. Elle est rapide et n'est pas visée : AES reste « acceptable » sans date de fin dans les tableaux du NIST [S3].

La **cryptographie à clé publique** résout le problème d'avant : comment deux inconnus se mettent-ils d'accord sur une clé, et comment prouver son identité ? Elle utilise une paire de clés, l'une publique, l'autre privée, liées par une opération facile dans un sens et infaisable dans l'autre. C'est cette « infaisabilité » qui est en cause. Elle remplit deux fonctions qu'il ne faut jamais confondre :

| Fonction | Algorithmes concernés | Si l'algorithme tombe |
| --- | --- | --- |
| **Établir une clé** (confidentialité) | DH, ECDH (P-256, X25519), ML-KEM | L'attaquant **lit** les échanges, y compris ceux **enregistrés par le passé** |
| **Signer** (authenticité) | DSA, ECDSA, EdDSA (Ed25519), RSA, ML-DSA | L'attaquant **se fait passer** pour un site, un éditeur, un administrateur, mais seulement **à partir du jour** où il sait attaquer |

Cette différence commande toute la stratégie. Le chiffrement est urgent parce que le passé est déjà exposé. La signature est urgente parce qu'elle est plus longue à remplacer.

### 1.2 Trois problèmes mathématiques

**La factorisation (RSA).** Multiplier deux grands nombres premiers est facile, retrouver ces deux nombres à partir du produit est difficile.

**Le logarithme discret classique (DSA, Diffie-Hellman).** On travaille avec les entiers modulo un grand nombre premier *p*. Calculer *g* puissance *x* est facile. Retrouver *x* à partir du résultat est difficile. C'est l'idée de Diffie et Hellman en 1976.

**Le logarithme discret sur courbe elliptique (ECC).** On remplace les entiers par les points d'une courbe, avec une règle pour additionner deux points. Ajouter un point *P* à lui-même *k* fois donne un point *Q*. Calculer *Q* est immédiat. Retrouver *k*, la clé privée, à partir de *P* et *Q* est le **problème ECDLP**, et c'est lui que visent les travaux récents.

### 1.3 Pourquoi les clés elliptiques sont si courtes

Tout tient à la meilleure attaque connue contre chaque problème.

- Contre RSA et le DH classique, il existe depuis longtemps des attaques **sous-exponentielles** comme le crible algébrique. Il faut donc de très grandes clés pour compenser.
- Contre une courbe elliptique bien choisie, on ne connaissait que des attaques **génériques**, dont la méthode *rho* de Pollard (1978). Elle demande environ la racine carrée du nombre de points, soit 2¹²⁸ opérations pour une courbe de 256 bits [S14].

D'où l'équivalence enseignée partout : une courbe de 256 bits « vaut » un RSA de 3 072 bits, soit 128 bits de sécurité. **Cette équivalence n'a jamais été un théorème.** C'était le constat que personne n'avait trouvé mieux.

### 1.4 Ce que veut dire « bits de sécurité »

Un niveau de *n* bits signifie que la meilleure attaque connue demande environ 2ⁿ opérations. Chaque bit perdu divise le travail par deux. Pour fixer les idées, voici le temps nécessaire à une machine imaginaire réalisant un milliard de milliards d'opérations par seconde :

| Niveau | Temps de calcul | Exemple historique |
| --- | --- | --- |
| 78 bits | environ 3,5 jours | BN254 selon certaines estimations récentes |
| 80 bits | environ 14 jours | DSA 1 024 bits, groupe IKE 22 |
| 112 bits | environ 165 millions d'années | RSA-2048 |
| 120 bits | environ 42 milliards d'années | niveau visé par le BSI |
| 128 bits | environ 10 800 milliards d'années | P-256, RSA-3072 |

*Calcul du dossier, à but pédagogique.* Il compte une opération de courbe comme une opération élémentaire, ce qui avantage l'attaquant, et ignore la mémoire nécessaire. Il montre surtout pourquoi la question clé, laissée sans réponse, est le **nombre de bits perdus** : passer de 128 à 112 bits laisse le temps de migrer, tomber vers 80 bits impose d'agir tout de suite. Symbolic Software fait le même raisonnement et juge « inacceptable » qu'après un mois d'alertes ce chiffre ne soit toujours pas connu [S12].

### 1.5 Qui est qui

| Nom | Nature | Où le trouve-t-on | Statut au 30 décembre 2026 |
| --- | --- | --- | --- |
| **P-256** (secp256r1, prime256v1) | Courbe du NIST, 256 bits | Certificats web, passkeys, cartes, signature de code, jetons ES256 | Déprécié, interdit après 2027 |
| **Ed25519** | Signature sur Curve25519 | Clés SSH, signature de logiciels, blockchains | Déprécié, interdit après 2027 |
| **X25519** | Échange de clés sur Curve25519 | TLS, WireGuard, messageries | Non nommé dans la déclaration, mais couvert par sa formulation ; jamais approuvé seul par le NIST |
| **secp256k1** | Courbe de 256 bits | Bitcoin, Ethereum | Non nommé, mais couvert par la formulation |
| **P-384, P-521** | Courbes du NIST, 384 et 521 bits | Systèmes gouvernementaux, PKI | Acceptables jusqu'à fin 2028, interdites après 2032 |
| **DSA** | Signature sur corps fini, 1994 | Vieux équipements, vieilles clés SSH et GPG | Interdit pour signer |
| **Groupes IKE 22, 23, 24** | DH à petit sous-groupe | VPN IPsec anciens | Interdits |
| **BN254, BLS12-381** | Courbes à couplages | Preuves à divulgation nulle, Ethereum | Priorité immédiate ; absentes des tableaux du NIST |
| **ML-KEM, ML-DSA, SLH-DSA** | Standards post-quantiques | TLS récent, OpenSSH, en déploiement | Acceptables, sans date de fin |

Sources : [S1][S2][S3][S12][S13][S15].

### 1.6 Trois sortes de failles à ne pas mélanger

- **Faille d'implémentation.** Les mathématiques sont bonnes, le code est mauvais. Un correctif suffit. Exemple parfait, et signalé par la NSA elle-même : **CVE-2020-0601** (« CurveBall »), en janvier 2020. Windows vérifiait mal les certificats à courbes elliptiques, ce qui permettait d'usurper un éditeur de confiance. Microsoft a publié une mise à jour et l'affaire était close ([NVD](https://nvd.nist.gov/vuln/detail/cve-2020-0601) ; [Tenable](https://tenable.com/blog/cve-2020-0601-nsa-reported-spoofing-vulnerability-in-windows-cryptoapi)).
- **Mauvais paramètres.** L'algorithme est sain mais mal réglé : clé trop courte, groupe mal construit. On change la configuration. C'est en partie le cas des groupes 22 à 24.
- **Faiblesse mathématique.** Le problème supposé difficile l'est moins. **Aucun correctif n'est possible**, il faut changer d'algorithme partout. C'est la catégorie des annonces de décembre 2026 : OpenAI et Anthropic précisent que les faiblesses sont dans les mathématiques, pas dans les logiciels [S20].

## 2. Ce que dit exactement la NSA

### 2.1 Deux textes, deux moments

**Le 2 décembre**, la NSA publie un avis technique destiné aux systèmes de sécurité nationale. Les textes publiés ce jour-là indiquent que des entreprises d'IA ont signalé des découvertes touchant « certains systèmes cryptographiques en usage », sans dire lesquels [S4][S11]. L'avis demande un inventaire, le passage à TLS 1.3, des autorités de certification post-quantiques, le remplacement des certificats et de la signature de code, la mise à jour des logiciels et l'isolement de ce qui ne peut pas migrer. L'inventaire doit repérer les algorithmes hors de ses listes, avec pour exemples DSA, EdDSA, les courbes autres que P-384 et P-521, les groupes DH dépréciés et les couplages [S11][S26].

**Le 30 décembre**, les cinq agences reprennent la même liste, mais pour le **secteur privé**, en reliant explicitement ces algorithmes aux découvertes des laboratoires et en les **classant par urgence** [S1].

*Synthèse du dossier :* la liste elle-même n'est donc pas nouvelle. Trois choses le sont : le lien explicite entre ces algorithmes précis et les découvertes, le classement en deux niveaux, et les dates du NIST. Titrer que « la NSA confirme que P-256 est cassé » va au-delà du texte. Dire qu'il ne s'agit que d'un rappel de bonnes pratiques reste en deçà.

### 2.2 Le texte, ligne par ligne

| Ce que dit la déclaration [S1] | Ce que cela signifie | Ce que cela ne dit pas |
| --- | --- | --- |
| Des découvertes « posent un risque pour une partie de la cryptographie à clé publique traditionnelle » | Reconnaissance officielle d'un problème mathématique | Lequel, et de quelle ampleur |
| « Notre évaluation n'a pas changé » | Pas d'aggravation depuis le 2 décembre | Que la situation serait sans danger |
| DSA, DH dépréciés et couplages sont « les plus vulnérables » et à atténuer « immédiatement » | Agir maintenant, par remplacement, mesure compensatoire ou couche de protection | Pourquoi ces trois-là |
| Les courbes elliptiques doivent être « rapidement » remplacées | Projet prioritaire, pas une coupure d'urgence | Une date : c'est le NIST qui la fixe |
| À défaut de post-quantique, utiliser des algorithmes encore approuvés par le NIST | P-384, P-521 et RSA admis comme étape | Qu'ils soient sûrs à long terme |
| Rien sur RSA | RSA n'est pas dans la liste prioritaire | Que RSA soit hors de cause |

### 2.3 Ce que les responsables ont ajouté à l'oral

Un point presse a complété le texte. Selon les comptes rendus :

- les laboratoires disposent de techniques mathématiques permettant de calculer une clé privée à partir de données publiques **beaucoup plus vite qu'auparavant** [S13][S23] ;
- une attaque contre les trois premières familles serait « relativement peu coûteuse en ressources », alors que les courbes de la quatrième demanderaient **nettement plus** de moyens [S13][S21] ;
- le gouvernement garde confiance dans P-384 et P-521 [S13][S23] ;
- la principale inquiétude porte sur des infrastructures critiques qui utiliseraient encore DSA [S15][S23] ;
- les responsables n'ont pas dit si la Chine ou un autre adversaire avait reproduit ces résultats [S13].

Matthew Green (université Johns Hopkins) a déclaré à Axios que les cryptographes ne connaissent aucune attaque publique contre DSA aux tailles de clés standard, et que l'on est là « aussi près d'un cri » que la NSA puisse l'être ([Axios, repris par Yahoo](https://tech.yahoo.com/cybersecurity/articles/nsas-latest-warning-suggests-encryption-015715363.html), 31 décembre 2026, lu par extraits).

### 2.4 Pourquoi ces quatre familles ? L'indice du sous-groupe

*Synthèse du dossier.* Les agences n'expliquent pas leur classement, mais les tableaux du NIST contiennent un indice fort. Comparons deux groupes Diffie-Hellman dont le nombre premier a **la même taille**, 2 048 bits [S3][S13] :

| Groupe | Taille du nombre premier | Taille du sous-groupe où vit la clé | Décision du NIST |
| --- | --- | --- | --- |
| IKE 14 | 2 048 bits | 2 047 bits | Acceptable jusqu'à fin 2028 |
| IKE 24 | 2 048 bits | **256 bits** | **Interdit immédiatement** |

Si le progrès portait sur le nombre premier, les deux groupes seraient traités de la même façon. La différence vient de la **taille du sous-groupe**. Or DSA travaille lui aussi dans un sous-groupe de 160 à 256 bits, P-256, Ed25519 et secp256k1 dans un groupe d'environ 256 bits, et les courbes à couplages BN254 et BLS12-381 dans un groupe de 254 et 255 bits [S15]. Le point commun des quatre familles est donc un logarithme discret dans un **groupe d'environ 256 bits au plus**. RSA, qui n'a pas de sous-groupe, est épargné. P-384 passe au-dessus de la barre.

Filippo Valsorda arrive à une lecture proche : il y aurait à la fois un résultat sur les courbes de 256 bits et un résultat sur les DSA et DH à petit sous-groupe ([Bluesky](https://bsky.app/profile/filippo.abyssdomain.expert), lu par extraits).

**Réserves.** Le NIST ne donne aucune raison pour son seuil de 384 bits [S13]. Les groupes 22 à 24 étaient déjà déconseillés depuis 2017 pour d'autres motifs, et les couplages ont une faiblesse supplémentaire propre [S12]. L'indice est cohérent, il n'est pas une preuve.

## 3. Algorithme par algorithme

### 3.1 DSA

DSA est une signature conçue au sein de la NSA, proposée par le NIST en 1991 et normalisée en 1994 ([NIST, FIPS 186](https://csrc.nist.gov/pubs/fips/186/final)). Le NIST ne l'approuve plus pour signer depuis février 2023 [S15]. OpenSSH l'a entièrement retiré dans sa version 10.0, en avril 2025. En principe, personne ne devrait plus l'utiliser.

En pratique, on le trouve encore dans des clés SSH `ssh-dss` d'équipements anciens, dans des clés GPG qui signent de vieux paquets Linux, dans des magasins de clés Java créés avant Java 14 et dans certaines applications Mac et Windows qui se mettent à jour par Sparkle ou WinSparkle. La bibliothèque Bouncy Castle a signé ses versions avec DSA jusqu'en novembre 2025 [S15].

**Risque :** falsification de signature, donc usurpation d'équipement ou faux logiciel. **Action :** supprimer, y compris des listes de clés de confiance.

### 3.2 Diffie-Hellman et les groupes IKE 22, 23 et 24

Diffie-Hellman n'est **pas** condamné en bloc. Les groupes à « nombre premier sûr » d'au moins 2 048 bits (IKE 14 à 18, ffdhe de TLS) gardent le même calendrier que RSA. Sont visés les groupes de la RFC 5114, publiés en 2008 : petit sous-groupe, paramètres sans justification vérifiable, et attaques connues quand le logiciel oublie de contrôler les valeurs reçues. L'IETF les a écartés en 2017 [S12][S15].

Le piège est qu'ils survivent dans les réglages de VPN. D'après leur documentation de fin décembre, AWS les autorise par défaut, Google Cloud propose encore les groupes 23 et 24, et des tutoriels Azure utilisent le groupe 24 [S15]. Deux points de vigilance :

- **Le numéro dépend du protocole.** Dans IKE, 24 désigne le groupe interdit. Dans TLS, 24 désigne P-384, qui est accepté [S13].
- **Des paramètres du même type existent sans numéro**, par exemple ceux générés avec l'option `-dsaparam` d'OpenSSL [S15].

**Risque :** lecture du trafic VPN, y compris enregistré. **Action :** ajouter un échange ML-KEM si les deux extrémités le permettent, sinon passer au groupe 20 (P-384) ou aux groupes 15 et 16.

### 3.3 Les couplages

Un couplage combine deux points d'une courbe spéciale en une troisième valeur. Cela permet des constructions impossibles autrement : agréger des milliers de signatures, vérifier une preuve sans révéler son contenu. Le prix à payer est une seconde voie d'attaque, par un corps fini, là où des méthodes sous-exponentielles existent déjà.

BN254 visait 128 bits de sécurité. Les progrès de 2016 l'ont ramené vers 100 bits, et des estimations récentes, non relues, parlent de 78 bits [S12][S18]. La Fondation Ethereum la juge désormais non sûre et a conseillé aux utilisateurs de Tornado Cash de retirer leurs fonds. Environ 109 millions de dollars en sont sortis entre le 6 et le 18 décembre, sans vol signalé [S18]. BLS12-381, utilisée pour les signatures des validateurs d'Ethereum, a une marge plus grande mais appartient à la même famille.

Le web et l'informatique d'entreprise utilisent peu les couplages. Une exception à noter : la norme 3GPP de communications critiques (*push-to-talk* des services d'urgence) prescrit encore un schéma à couplages pour distribuer les clés [S15]. **Il n'existe pas de remplaçant post-quantique direct normalisé par le NIST** : il faut revoir la conception.

### 3.4 P-256, Ed25519 et les courbes de 256 bits

C'est la famille la moins urgente des quatre et de loin la plus répandue. P-256 porte des certificats web, des passkeys et des applications bancaires. Ed25519 était le type de clé SSH par défaut d'octobre 2023 à décembre 2026 [S16].

Deux idées reçues sont à corriger :

- **« Curve25519 est plus sûre que les courbes du NIST. »** Ses qualités concernent surtout l'implémentation : code plus simple, moins d'erreurs. Face à une attaque générale contre le logarithme discret, elle est dans la même catégorie de taille que P-256.
- **« Il suffit de doubler la clé. »** Le BSI avertit que, si les résultats récents sont confirmés et optimisés, **même les courbes de 384 bits pourraient passer sous 120 bits de sécurité** [S6].

### 3.5 RSA

RSA est le grand absent. L'avis du 2 décembre recommande RSA-3072 pour les racines de confiance et tolère RSA-2048 dans certains cas [S11]. Le NIST le garde acceptable jusqu'à fin 2028.

*Synthèse du dossier :* c'est un renversement. À la mesure officielle, P-256 (128 bits) était plus solide que RSA-2048 (112 bits). Le NIST accorde pourtant à RSA-2048 cinq ans de plus. Un tel choix ne s'explique bien que si l'estimation de la solidité des courbes a changé, même si le NIST ne le dit pas. RSA reste cassable par un futur ordinateur quantique et n'est donc pas une destination.

## 4. Où en est réellement la science

### 4.1 Ce qui est secret

Selon le *New York Times*, cité par BleepingComputer, Anthropic aurait découvert en octobre une attaque mathématique contre les courbes elliptiques, qu'OpenAI aurait largement reproduite en novembre. Elle ne nécessiterait pas d'ordinateur quantique. Une source précise que seule une variante plus faible serait touchée [S24]. Toujours selon le quotidien, cité par Marin Ivezic, des chercheurs d'Anthropic auraient chiffré le 2 décembre le coût d'une attaque à des **centaines de millions, voire des milliards de dollars** [S13].

Si cet ordre de grandeur est exact, une question devient décisive : paie-t-on **pour chaque clé**, ou **une fois pour toute la courbe** ? Dans le premier cas, seules les clés les plus précieuses sont menacées, comme celles des autorités de certification. Dans le second, toutes les clés de la courbe le sont. Les laboratoires ne l'ont pas dit publiquement [S13].

### 4.2 Ce qui est public

La recherche ouverte a connu en deux mois plus de mouvement qu'en vingt ans.

| Travaux | Résultat revendiqué | Portée pratique selon les auteurs |
| --- | --- | --- |
| **Bochum et Max Planck** (Akshima, Kiltz et al.), octobre-décembre [S9] | Premier algorithme sous-exponentiel sur corps premier | Croisement « très au-delà » de P-256, P-521 et Ed25519 |
| **Kaarelson**, octobre-novembre [S10] | Algorithme plus rapide que *rho* à l'infini, décomposition prouvée en Lean | N'affecte « aucune courbe en usage » |
| **Zhejiang** (Liu, Zhang, Ren), novembre [S14] | Version déterministe, sous réserve d'un résultat d'OpenAI | Aucune estimation donnée |
| **Kaiyi Zhang** (Tsinghua), 15-16 décembre [S14] | Temps en L[1/2, √12] | Pas de croisement pratique prédit |
| **Eike Kiltz**, 16 décembre [S14] | Temps en L[1/2, 2] | Impraticable pour P-256 à cause de « grandes constantes cachées » |
| **Danny Wu**, 18 décembre [S14] | Même construction avec des constantes réduites | Environ 2⁴²⁹ pour P-256, 2³²⁹ pour secp256k1 |
| **Groupe réuni par la Fondation Ethereum**, 17 décembre [S18] | Même formule, article non publié | Environ 2³⁹¹ pour 256 bits |

Pour mémoire, la méthode *rho* de 1978 demande environ 2¹²⁸ opérations. **Tous les coûts complets publiés sont donc pires que l'attaque classique aux tailles réelles.** Le plus petit croisement estimé est à 800 bits, au-dessus de P-521 [S14].

### 4.3 Comment lire la notation L[1/2, c]

Elle décrit la vitesse à laquelle la difficulté augmente avec la taille de la clé. Avec un premier paramètre égal à 1, la difficulté explose : c'est la situation supposée des courbes jusqu'ici. À 1/2, elle croît bien plus lentement, comme pour les algorithmes de factorisation du début des années 1980. À 1/3, on trouve le crible algébrique, la meilleure attaque actuelle contre RSA.

La formule ignore les coûts fixes, qui peuvent être gigantesques. Le terme principal seul donne pourtant une idée de ce qui inquiète les agences :

| Taille de courbe | Méthode *rho* | Terme principal, Zhang | Terme principal, Kiltz |
| --- | --- | --- | --- |
| 256 bits | 2¹²⁸ | 2¹⁵¹ | 2⁸⁷ |
| 384 bits | 2¹⁹² | 2¹⁹³ | 2¹¹¹ |
| 521 bits | 2²⁶⁰ | 2²³¹ | 2¹³³ |

*Calcul du dossier* (les valeurs à 256 bits figurent aussi dans [S14]). **Ces chiffres ne sont pas des coûts d'attaque.** Kiltz écrit lui-même que sa borne « n'implique pas d'attaque pratique ». Le tableau montre une limite théorique : si les constantes cachées pouvaient être presque supprimées, les courbes de 256 bits tomberaient, et celles de 384 bits passeraient sous les 120 bits. C'est cohérent avec l'avertissement du BSI [S6]. Personne n'a montré que cette réduction est possible. Kiltz en fait « le principal problème ouvert » [S14].

### 4.4 Des preuves que presque personne n'a relues

Zhang indique que son article est « principalement généré par IA » et qu'« aucune partie n'a été à la fois vérifiée et comprise par un humain ». Une partie des résultats est vérifiée par l'assistant de preuve Lean, mais pas la constante la plus importante. Les dix-huit manuscrits de suivi déclarent tous un usage de l'IA [S14]. Le BSI rappelle que ces travaux **ne sont pas validés scientifiquement** [S6].

*Synthèse du dossier :* c'est un problème nouveau. La production de résultats dépasse la capacité humaine de relecture, au moment précis où des décisions d'infrastructure en dépendent. Il faut résister à deux réflexes : écarter ces textes parce qu'ils viennent d'une IA, ou les croire parce qu'un vérificateur formel a donné son accord sur une partie.

### 4.5 Le contre-argument sceptique

Des spécialistes restent prudents. Jonas Nick (Blockstream) juge mince la preuve d'une courbe de 256 bits cassée, puisque la NSA conserve P-384 comme repli (propos connus par des extraits de presse). Éric Freyssinet relève que la liste de la NSA reprend pour l'essentiel des règles de **2016** [S26]. Rob Joyce, ancien responsable cyber de l'agence, parlait début décembre d'un appel stratégique et non d'une urgence tactique [S26]. Ces réserves étaient plus fortes avant le 30 décembre : depuis, l'autorité qui publie les standards a elle-même avancé ses dates de huit ans.

## 5. Le nouveau calendrier et les « correctifs »

### 5.1 Les dates du NIST

| Algorithmes | Ancien plan (27 octobre) | Nouveau plan (30 décembre) |
| --- | --- | --- |
| P-256, P-224, Ed25519 et courbes de moins de 384 bits | Dépréciés après 2030, interdits après 2035 | **Dépréciés maintenant, interdits après le 31 décembre 2027** |
| DH à paramètres de type FIPS 186 (dont IKE 23 et 24) | Dépréciés après 2030, interdits après 2035 | **Interdits maintenant** |
| DSA | Déjà retiré pour signer | **Interdit** pour signer |
| RSA ≥ 2 048 bits, P-384, P-521, Ed448, DH à nombre premier sûr | Dépréciés après 2030, interdits après 2035 | Dépréciés après **2028**, interdits après **2032** |
| ML-KEM, ML-DSA, SLH-DSA, AES, SHA-256 | Recommandés | **Acceptables, sans date de fin** |

Sources : [S2][S3][S13]. Quatre précisions évitent les contresens :

- **« Déprécié » n'est pas « interdit ».** L'usage reste permis, mais celui qui s'y fie « doit évaluer soigneusement ce risque » [S3].
- **« Interdit » vise les nouveaux usages.** Vérifier une ancienne signature ou recalculer une clé pour lire d'anciennes données reste admis.
- **Un hybride reste autorisé** si l'autre composant est approuvé. X25519MLKEM768 et SecP256r1MLKEM768 peuvent donc rester en place après 2027 [S12].
- **Ces dates obligent les systèmes fédéraux américains**, hors sécurité nationale, qui relève de la NSA. Ailleurs, elles servent de référence aux auditeurs, aux contrats et aux clients.

Un détail compte pour les services juridiques : les documents SP 800-131A révision 3 et IR 8547 révision 1, que le NIST cite à l'appui, n'étaient **pas encore publiés** au 31 décembre. Seules les pages web font foi, et elles peuvent changer [S13].

### 5.2 Les échéances du web, plus proches

| Date | Acteur | Décision |
| --- | --- | --- |
| 1er janvier 2027 | Inde | Fin des nouveaux certificats de signature en P-256 et RSA-2048 |
| 15 janvier 2027 | Apple | Les autorités ne signent plus de certificats avec une clé P-256 |
| 23 février 2027 | Microsoft | Windows retire sa confiance aux racines P-256 |
| 15 mars 2027 | Google, Microsoft, Mozilla, Apple | Rejet des chaînes publiques comportant une autorité en P-256 |
| Fin 2027 | Microsoft, Meta, Cloudflare | Objectif de bascule des produits critiques (contre 2029 auparavant pour Microsoft et Cloudflare) |

Sources : [S13][S17][S25]. Environ un quart des certificats TLS reconnus par Chrome passaient par une autorité en P-256 au 2 décembre, mais plus de 99 % expiraient avant la mi-mars [S20]. **La mesure vise la clé des autorités, pas encore celle des sites.**

### 5.3 Ce que corrigent vraiment les mises à jour

Aucune mise à jour ne « répare » P-256. Elles changent les choix par défaut :

- **OpenSSH 10.7** (28 décembre) crée des clés ECDSA P-384 au lieu d'Ed25519, et prend en charge la signature composite ML-DSA-87 avec P-384. Les anciennes clés Ed25519 continuent de fonctionner : **elles ne sont pas remplacées toutes seules** ([notes de version](https://www.openssh.org/releasenotes.html)). La nouvelle clé par défaut n'est pas post-quantique.
- **Certbot 5.11** (8 décembre) demande des clés P-384 pour les nouveaux certificats [S16].
- **OpenSSL depuis 3.5 et OpenSSH depuis 10.0** activent l'échange de clés hybride par défaut. Sur Windows 11 et Windows Server 2025, un administrateur doit l'activer [S16].

### 5.4 Où va l'Europe

| Pays | Position | Échéance |
| --- | --- | --- |
| **France (ANSSI)** | Courbes d'au moins 384 bits et RSA d'au moins 3 072 bits, les plus grandes tailles possibles, là où le post-quantique tarde ; hybridation ; planification immédiate des autorités de certification [S7] | Systèmes sensibles d'ici fin 2030 ; critère de qualification dès 2027 pour les produits les plus critiques [S17][S26] |
| **Allemagne (BSI)** | Remplacer rapidement les courbes de 256 bits par au moins 384 bits, sans retarder le post-quantique ; pas de danger aigu [S6] | Pas de date d'arrêt dans l'avis ; nouvelle version de la directive TR-02102 attendue début 2027 |
| **Royaume-Uni (NCSC)** | L'annonce « ne change pas le calcul » ; guides techniques attendus en février [S8] | Priorités au 1er janvier 2031 |
| **Union européenne** | Feuille de route coordonnée ; ML-KEM à combiner avec un mécanisme classique dans les certifications [S17] | Fin 2030 (risque élevé), fin 2035 (risque moyen) |

*Synthèse du dossier :* les agences européennes convergent avec Washington sur la direction, pas sur le rythme. Aucune ne fixe de date d'arrêt pour P-256. Une entreprise européenne qui vend aux États-Unis ou dépend de navigateurs américains suivra en pratique le calendrier américain, plus court de trois ans.

## 6. Les implications stratégiques

### 6.1 Peut-on croire la NSA ?

La question est légitime. L'agence protège les communications américaines et attaque celles des autres. Son histoire contient les deux :

| Épisode | Ce que la NSA savait ou voulait | Leçon |
| --- | --- | --- |
| **DES, années 1970** | Des critères de conception tenus secrets renforçaient l'algorithme contre une attaque inconnue du public, révélée bien plus tard ([D. Coppersmith, 1994](https://people.clarkson.edu/class/cs456/CoppersmithDES.pdf)) | Une consigne inexpliquée peut être protectrice |
| **2015, abandon annoncé de l'ECC** | Annonce surprenante, jamais vraiment expliquée [S19] | Onze ans plus tard, le conseil paraît prudent, sans prouver que l'agence savait |
| **Dual_EC_DRBG, 2013** | Porte dérobée présumée dans un standard du NIST [D1] | Une recommandation peut aussi être un piège |
| **CurveBall, 2020** | Faille grave signalée à Microsoft plutôt que gardée | L'agence sait jouer le jeu défensif |

*Synthèse du dossier :* dans le cas présent, le soupçon d'un piège résiste mal à l'examen. L'agence demande d'abandonner des algorithmes au profit de standards issus d'un concours ouvert, largement conçus par des équipes européennes. Google, Mozilla, le BSI et l'ANSSI vont dans le même sens. Et l'hybride permet de **ne pas avoir à choisir** : la connexion tient tant que l'un des deux composants tient. Le vrai reproche est ailleurs : un manque de transparence qui empêche chacun de proportionner son effort.

### 6.2 Une asymétrie d'information inédite

Deux entreprises privées et un État connaissent l'ampleur de la faiblesse. Certains alliés proches en savent davantage que le public : le directeur technique du NCSC britannique a dit dès le 3 décembre que la découverte était nouvelle et valide [S17]. Le reste du monde raisonne à partir d'indices. Cela a trois effets :

- **Un avantage de renseignement**, au moins temporaire, pour qui connaît la méthode et a les moyens de l'appliquer. Le coût rapporté le réserverait à des États.
- **Une dépendance européenne** à la bonne volonté américaine pour savoir quoi remplacer et à quelle vitesse.
- **Un secret fragile.** Les publications de Bochum, Zhejiang et Tsinghua montrent que des équipes indépendantes, aidées par des modèles commerciaux, avancent sur le même terrain. Anthropic a certes bloqué cet usage dans ses modèles le 8 décembre [S24], mais cela ne lie pas les autres. Le dossier du 6 décembre détaille ce débat [D1].

### 6.3 Le passé est déjà exposé

Un adversaire peut enregistrer du trafic aujourd'hui et le déchiffrer plus tard. Europol jugeait ce scénario crédible, sans preuve d'exploitation systématique [A1]. L'hypothèse reposait sur un ordinateur quantique lointain. **Une attaque classique raccourcit le délai**, et tout ce qui a transité par un échange P-256 ou X25519 non hybride peut être concerné. Migrer aujourd'hui protège l'avenir, pas les archives déjà captées. Pour des négociations, des dossiers de santé, des sources ou des secrets industriels à dix ans, il faut raisonner comme si une partie pouvait être lue.

### 6.4 Les clés racines, cibles rationnelles

Si une attaque coûte très cher par clé, l'attaquant vise celles qui ouvrent toutes les autres : autorités de certification, signature de code et de micrologiciels, fournisseurs d'identité, jetons d'accès. Une seule clé d'autorité falsifiée permet de fabriquer des certificats valides en série. C'est pourquoi les navigateurs ont commencé par les autorités, et pourquoi une **infrastructure de gestion de clés interne** en P-256 doit figurer en tête de liste.

### 6.5 Secteur par secteur

| Secteur | Point sensible | Difficulté |
| --- | --- | --- |
| **Banque et paiement** | Applications, passkeys en P-256, cartes, terminaux | Matériel à cycle long ; dépendance aux réseaux de paiement |
| **Industrie et énergie** | DSA et vieux VPN, micrologiciels vérifiés en P-256 | Équipements difficiles à arrêter ou à mettre à jour |
| **Santé** | En Allemagne, le réseau national bascule encore **vers** des courbes de 256 bits ([PostQuantum.com](https://postquantum.com/security-pqc/bsi-384-bit-elliptic-curves/)) | Projets lancés sur l'ancienne recommandation |
| **Identité numérique** | Le portefeuille européen s'appuie sur ES256 ; un projet de lettre estonien à la Commission européenne remet ce choix en question ([Captain Compliance](https://captaincompliance.com/education/eu-digital-identity-wallet-post-quantum-cryptography-estonia/), lu par extraits) | Norme et calendrier politiques |
| **Cryptomonnaies** | Signatures secp256k1, couplages, contrats non modifiables | Gouvernance dispersée ; les fonds doivent être déplacés par leurs détenteurs [A2] |
| **Éditeurs de logiciels** | Signature de mises à jour | Un appareil qui ne connaît que P-256 ne pourra plus recevoir de mise à jour conforme après 2027 [S16] |
| **PME et particuliers** | Peu d'exposition directe | Garder ses appareils et logiciels à jour ; le BSI indique que les consommateurs n'ont rien à faire à ce stade [S6] |

### 6.6 Le vrai sujet : l'agilité

Remplacer P-256 par P-384 en 2027, c'est devoir recommencer avant fin 2032. Et les standards post-quantiques eux-mêmes ne sont pas éternels : Anthropic a publié fin novembre un résultat théorique, sans effet pratique, sur les réseaux euclidiens qui les fondent [D1]. *Synthèse du dossier :* la leçon de décembre 2026 n'est pas « changez d'algorithme » mais « **soyez capables d'en changer** ». C'est un critère d'achat, d'architecture et de contrat avant d'être un sujet de mathématiques.

## 7. Que décider, et dans quel ordre

### 7.1 Les cinq questions d'un dirigeant

1. **Savons-nous où nous utilisons P-256, Ed25519, DSA et les groupes 22 à 24 ?** Sans inventaire, aucune des réponses suivantes n'est fiable.
2. **Quelles données doivent rester secrètes plus de cinq ans ?** Elles passent en premier.
3. **Qui contrôle nos clés racines, et avec quel algorithme ?**
4. **Quels fournisseurs doivent bouger avant nous, et l'avons-nous demandé par écrit ?**
5. **Qui a l'autorité pour imposer un changement d'algorithme ?**

### 7.2 Feuille de route

Les étapes marquées d'un astérisque sont des dates imposées par un tiers. Les autres sont des repères proposés par le dossier, inspirés notamment de [S16].

**D'ici fin janvier 2027**

- Couper DSA, les groupes IKE 22 à 24 et tout DH de moins de 2 048 bits. Isoler ce qui ne peut pas l'être, avec une date de fin.
- Activer l'échange hybride **X25519MLKEM768** en TLS 1.3 partout où c'est un réglage, et vérifier dans les journaux qu'il est réellement négocié.
- Vérifier toute la chaîne des certificats publics, pas seulement le dernier maillon.
- Changer les réglages par défaut des outils qui créent des clés, pour ne plus en produire de nouvelles en P-256.
- Écrire aux fournisseurs.

**D'ici mi-mars 2027**

- Plus aucune autorité en P-256 dans les chaînes publiques, avant le 23 février\* pour les racines Windows et le 15 mars\* pour les navigateurs.
- Nouvelle autorité interne en RSA-3072 ou P-384, avec une hiérarchie ML-DSA en parallèle là où les clients la prennent en charge.

**D'ici mi-2027**

- Clés de signature et systèmes critiques hors des courbes de 256 bits : code, micrologiciels, jetons, SSH d'administration.
- Retrait des anciennes autorités internes. Attention : une autorité en P-256 signe aussi ses **listes de révocation** tant que ses certificats sont valides.

**D'ici le 31 décembre 2027\***

- Plus aucune nouvelle signature ni nouvel échange de clés reposant uniquement sur une courbe de moins de 384 bits, pour qui suit le NIST.

**Au-delà**

- Fin 2028\* : nouvelle décision pour RSA, P-384 et P-521. Fin 2032\* : interdiction prévue.

### 7.3 Par quoi remplacer

| Usage | À viser | Pont temporaire |
| --- | --- | --- |
| Échange de clés TLS 1.3 | X25519MLKEM768 | P-384 |
| SSH, échange de clés | `mlkem768x25519-sha256` | P-384 |
| SSH, clés d'authentification | Signature composite ML-DSA avec P-384, si les deux côtés sont à jour | RSA-3072 ou P-384 |
| VPN IPsec | ML-KEM en échange additionnel | IKE 20, 15 ou 16 |
| WireGuard | Migration vers une solution hybride | Clé pré-partagée sur chaque tunnel |
| Autorités internes, code, micrologiciels | ML-DSA, ou signatures à base de hachage | RSA-3072 ou P-384 |
| Certificats web publics | Certificats post-quantiques, attendus à partir de début 2027 | RSA-3072 ou P-384 |

Sources : [S3][S12][S16]. Entre les deux ponts, RSA-3072 a un avantage de diversification : il repose sur un autre problème mathématique que les courbes [S13].

### 7.4 Les erreurs à éviter

- **Confondre vitesse et précipitation.** Une migration bâclée introduit des failles exploitables tout de suite, alors que l'attaque mathématique reste hypothétique pour la plupart des organisations.
- **Migrer l'échange de clés vers P-384 alors que l'hybride est disponible.** C'est faire le travail deux fois.
- **Remplacer DSA par Ed25519.** C'est le successeur habituel, mais il est désormais déprécié lui aussi.
- **Noter « 128 bits » ou « DH 2 048 bits » dans l'inventaire.** Il faut le nom exact de la courbe ou du groupe : le statut en dépend.
- **Se croire protégé parce que l'échange de clés est hybride.** Le certificat du serveur peut encore signer en P-256.
- **Négliger les priorités ordinaires.** Pour la majorité des organisations, l'hameçonnage, les accès exposés et les correctifs en retard restent des risques plus immédiats.

## Repères pour comprendre le dossier

- **ECDLP** — problème du logarithme discret sur courbe elliptique : retrouver la clé privée à partir de la clé publique.
- **Sous-groupe** — partie du groupe mathématique dans laquelle les clés sont réellement choisies ; sa taille borne la sécurité.
- **Méthode rho de Pollard** — attaque générique de 1978 contre le logarithme discret, dont le coût est la racine carrée de la taille du groupe.
- **Algorithme sous-exponentiel** — algorithme dont le coût croît plus lentement qu'une exponentielle de la taille de la clé ; son existence oblige à allonger fortement les clés.
- **Résultat asymptotique** — résultat valable pour des tailles assez grandes, qui peuvent dépasser de très loin tout usage réel.
- **Couplage** — opération combinant deux points d'une courbe elliptique spéciale ; base de nombreuses preuves à divulgation nulle.
- **IKE** — protocole de négociation des clés des VPN IPsec ; ses groupes Diffie-Hellman sont numérotés.
- **CNSA 1.0 et 2.0** — suites d'algorithmes imposées par la NSA aux systèmes de sécurité nationale ; la version 2.0 est post-quantique.
- **ML-KEM, ML-DSA, SLH-DSA** — standards post-quantiques du NIST (FIPS 203, 204 et 205) pour l'échange de clés et la signature.
- **Lean** — assistant de preuve qui vérifie par ordinateur chaque étape d'une démonstration, mais pas que l'énoncé formel correspond à ce que l'on croit.
- **Crypto-agilité** — capacité à changer d'algorithme sans refondre le système.

## Signaux à suivre

- **Une estimation chiffrée** des bits perdus, par une agence ou un laboratoire. C'est l'information qui changerait le plus les priorités.
- **De nouvelles consignes du NIST et de la CISA**, annoncées pour les jours suivants [S13], et la parution de SP 800-131A révision 3.
- **La baisse des constantes** dans les articles publics. Un coût complet publié sous 2¹²⁸ pour une courbe de 256 bits serait un vrai signal d'alarme.
- **Une validation indépendante** des preuves de Zhang et de Kiltz.
- **La publication promise par la Fondation Ethereum** [S18].
- **Un nouveau rapprochement des dates** : le NIST a changé d'avis en neuf semaines et se réserve de recommencer.
- **La position de l'ANSSI et de la Commission européenne** sur une date d'arrêt et sur le portefeuille d'identité.
- **Un mouvement anormal de fonds anciens** sur les blockchains, qui serait l'un des premiers indices visibles d'une attaque.

## Limites et questions ouvertes

1. **Le cœur du sujet est secret.** Ni la méthode, ni le coût, ni la perte de sécurité ne sont publics. Toute affirmation précise à ce sujet est une déduction ou une fuite.
2. **Certains textes n'ont pas pu être lus directement.** Le site de la NSA et le PDF de son avis du 2 décembre refusent les accès automatisés : la déclaration du 30 décembre a été lue dans sa publication par le NIST, l'avis à travers les citations de [S11] et [S26]. L'avis de l'ANSSI, les notes d'OpenSSH, Nextgov, Axios, Bluesky et l'article sur l'Estonie sont connus par des extraits ou par des sources qui les citent.
3. **Le point presse du 30 décembre et le *New York Times* sont cités de seconde main**, via [S13], [S21] et [S24]. Le chiffre de coût en dollars, en particulier, n'a qu'une seule origine.
4. **Une source pèse lourd.** Six références viennent de PostQuantum.com, site d'un consultant qui conseille sur ces migrations. Ses faits ont été recoupés avec le NIST quand c'était possible ; ses échéances personnelles n'ont pas été reprises comme des obligations.
5. **Les articles de recherche n'ont pas été vérifiés.** Leurs résultats sont rapportés comme des revendications d'auteurs, sans relecture par les pairs.
6. **L'indice du sous-groupe (2.4) et le tableau des termes principaux (4.3) sont des analyses du dossier**, pas des positions officielles.
7. **L'outil de rédaction n'est pas neutre.** Ce dossier a été préparé avec l'aide d'un assistant d'Anthropic, l'une des deux entreprises à l'origine des découvertes. Il n'a eu accès à aucune information non publique.
8. **Le sujet évolue chaque jour.** Ce dossier reflète l'état des sources au 31 décembre 2026.
