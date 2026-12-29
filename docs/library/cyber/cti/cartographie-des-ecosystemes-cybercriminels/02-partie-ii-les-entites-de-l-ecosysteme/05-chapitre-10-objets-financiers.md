---
title: Chapitre 10 — Objets financiers
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie II — Les entités de l'écosystème
  - index.md
---

## 10.1 Wallets et clusters d'adresses

Une adresse Bitcoin (ou Ethereum, ou toute autre cryptomonnaie) n'est pas une identité — c'est un nœud financier dans un réseau de flux. Un même acteur peut contrôler des centaines d'adresses, et une même adresse peut être utilisée successivement par plusieurs acteurs (dans le cas de wallets de services comme les exchanges ou les mixers).

![Trois transactions Bitcoin chaînées par les clés publiques et les signatures](../../../../assets/cartographie-des-ecosystemes-cybercriminels-transaction-bitcoin.webp)

*Chaque transaction signe la précédente : l’historique complet est public, et c’est ce qui rend le suivi possible. Image : Graingert, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bitcoin_Transaction_Visual.svg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

Le **clustering** est la technique fondamentale de l'analyse blockchain. L'heuristique la plus courante pour Bitcoin est le Common Input Ownership (CIO) : si deux adresses sont utilisées comme inputs dans une même transaction, elles sont probablement contrôlées par la même entité (parce qu'il faut détenir les clés privées de toutes les inputs pour signer la transaction). Cette heuristique permet de regrouper des dizaines ou des centaines d'adresses en « clusters » représentant une seule entité.

Les limites du clustering sont réelles. L'heuristique CIO échoue quand les transactions utilisent des techniques de privacy (CoinJoin, PayJoin) qui mélangent les inputs de plusieurs utilisateurs. Elle peut aussi produire des faux positifs quand un service (exchange, mixer) utilise des inputs de plusieurs clients dans une même transaction. Les clusters ne sont pas des certitudes — ils sont des estimations probabilistes.

**Fiabilité mesurée, enfin.** En 2026, des chercheurs ont comparé cette heuristique aux adresses réellement détenues par sept prestataires européens, qui les avaient déclarées aux autorités.[^mih-2026] Entre services déclarés, aucune fusion à tort : le résultat paraît excellent. Rapporté au contenu complet des clusters, il chute, avec une précision de 0,36 et un rappel de 0,44. Les services sont souvent reconstitués en partie seulement, ou noyés dans un ensemble plus vaste. L'erreur varie en outre fortement d'un service à l'autre, jusqu'à l'échec presque complet pour certains.

L'heuristique de l'**adresse de change** (repérer dans les sorties celle qui « rend la monnaie » à l'émetteur) est encore plus variable : 0,02 % d'erreurs pour la meilleure version étudiée, 12,7 % pour la suivante.[^kappos] Un éditeur commercial ne publie pas la sienne. Devant un tribunal américain, en 2024, Chainalysis Reactor a été admis comme preuve alors même qu'aucun taux d'erreur centralisé n'était tenu.[^sterlingov]

> **Bonne pratique :** écrire « adresse regroupée par l'éditeur X, heuristique non précisée, consultée le … », jamais « adresse appartenant à Y ». Vérifier à la main la transaction qui fait le lien : souvent, tout un cluster tient à une seule.

Les plateformes comme Chainalysis Reactor enrichissent le clustering brut avec des données d'attribution : elles associent des clusters à des entités connues (exchanges identifiés, services de mixing, portefeuilles de ransomware, adresses de darknet markets) grâce à une combinaison de heuristiques, de données de coopération avec les exchanges, et de monitoring OSINT. Une base commerciale peut aussi être fausse ou périmée : une étiquette est une affirmation de l'éditeur, à coter comme n'importe quelle source.

## 10.2 Flux entrants et sortants comme révélateurs de pouvoir

La cartographie des flux financiers d'un écosystème révèle les relations de pouvoir et de dépendance entre acteurs. Qui paie qui, dans quel sens, à quel volume, et à quelle fréquence — ces informations structurent l'analyse économique.

Les **flux entrants** d'un wallet révèlent ses sources de revenus : paiements de victimes (rançons), revenus de ventes (accès, données, services), transferts d'autres acteurs de l'écosystème. Les **flux sortants** révèlent ses dépenses et ses relations : paiement de l'opérateur (commission RaaS), paiement du IAB (achat d'accès), achat de services (hébergement, crypter), et blanchiment (transfert vers mixers, exchanges, ou wallets intermédiaires).

Trois profils se dessinent :

- **l'accumulateur** reçoit beaucoup et distribue peu : un opérateur, un investisseur ;
- **l'intermédiaire de transit** redistribue aussitôt ce qu'il reçoit : une mule, un service d'échange ;
- **le hub** reçoit de sources nombreuses et variées : un exchange, un service de blanchiment.

Ce profil n'est qu'un point de départ. Un même portefeuille peut changer de fonction au fil des mois, et un hub mal identifié est souvent l'adresse d'une plateforme, dont les flux ne disent rien d'un acteur précis.

## 10.3 Passerelles, mixers, bridges et exchanges

Les points de conversion et d'obfuscation sont les nœuds critiques de l'analyse financière.

Les **exchanges KYC** (qui appliquent les procédures de vérification d'identité) sont les points de désanonymisation potentielle. Si un wallet criminel envoie des fonds vers un exchange régulé, les forces de l'ordre peuvent théoriquement obtenir l'identité du titulaire du compte par réquisition judiciaire. C'est pourquoi les acteurs sophistiqués évitent les grands exchanges et passent par des OTC desks (transactions de gré à gré, souvent dans des juridictions peu coopératives) ou des exchanges non régulés.

Les **mixers et tumblers** sont des services qui mélangent les fonds de plusieurs utilisateurs pour rompre le lien entre l'adresse d'origine et l'adresse de destination. Il en existe trois familles, et chacune a son point faible.

Les **mixers centralisés** sont vulnérables aux saisies : ChipMixer en mars 2023, Sinbad en novembre 2023, Cryptomixer en novembre 2025, après 1,3 milliard d'euros brassés depuis 2016.[^iocta-3] Une saisie livre les serveurs, donc parfois la correspondance entre entrées et sorties.

**CoinJoin** repose sur une transaction commune à plusieurs utilisateurs. Le coordinateur de Wasabi, zkSNACKs, a cessé ce service en juin 2024, et les fondateurs de Samourai Wallet ont été condamnés en novembre 2025 à cinq et quatre ans de prison.[^samourai] D'autres coordinateurs ont pris la suite, et JoinMarket, plus ancien, fonctionne sans coordinateur central.

Les **contrats autonomes** comme Tornado Cash, enfin, ne peuvent être éteints par personne. Les sanctions américaines ont été levées en mars 2025. L'un des développeurs, condamné en août 2025 pour transmission de fonds sans licence, doit être rejugé en avril 2027 sur les autres chefs.[^tornado]

Les **bridges cross-chain** permettent de transférer de la valeur d'une blockchain à une autre (de Bitcoin vers Ethereum, par exemple), ce qui complique le traçage. Les **DEX** (exchanges décentralisés) permettent d'échanger des tokens sans intermédiaire centralisé, rendant le traçage plus difficile mais pas impossible pour les plateformes d'analyse avancées. Europol fait de ce saut de blockchain en blockchain (*chain-hopping*) la première tendance du blanchiment crypto.[^iocta-3]

**Les stablecoins, le grand absent des schémas classiques.** La plus grande part des flux illicites ne circule plus en bitcoin mais en jetons indexés sur le dollar, surtout l'USDT sur Tron : pas de volatilité, frais faibles, acceptation partout. Cela change l'enquête de deux façons.

D'une part, **l'émetteur peut geler**. Tether inscrit une adresse sur liste noire dans le contrat, et les fonds deviennent immobiles. L'unité T3, commune à Tether, Tron et TRM Labs, annonçait 450 millions de dollars gelés en mai 2026.[^t3-fcu] D'où l'intérêt d'un signalement **rapide**.

D'autre part, **le modèle de compte simplifie la lecture**. Sur Tron ou Ethereum, une adresse conserve un solde, comme un compte : pas d'adresse de change, mais pas non plus d'heuristique des entrées communes. On suit des comportements (frais payés par une même adresse, dépôts réutilisés), pas des clusters « à la Bitcoin ».

## 10.4 Wallets dormants, jetables et de transit

Un wallet peut jouer différents rôles selon son pattern d'utilisation.

Un **wallet dormant** reçoit des fonds et ne les déplace pas pendant une longue période. Il peut s'agir d'un stockage à long terme, l'acteur attendant que l'attention se dissipe avant de blanchir, ou d'un wallet abandonné.

Un **wallet jetable** est utilisé une seule fois : il reçoit des fonds, les transfère immédiatement vers une autre adresse, et n'est plus jamais utilisé. Une **chaîne d'épluchage** (*peeling chain*) en enchaîne des dizaines. Une grosse somme passe d'adresse en adresse, et à chaque étape un petit montant s'en détache vers un exchange ou un service.

Un **wallet de transit**, enfin, est un nœud intermédiaire qui ne « possède » pas les fonds mais les relaye. C'est typiquement le wallet d'un service de mixing ou d'un exchange.

La distinction entre ces rôles est critique pour éviter les erreurs d'attribution. Attribuer un wallet de transit à un acteur parce que « des fonds de la rançon y sont passés » est une erreur fréquente : le wallet peut appartenir au service de mixing, pas à l'acteur criminel.

## 10.5 Fil rouge — NEXUS : la piste financière

> **🔍 NEXUS — Épisode 10**
>
> Bien qu'Énergis n'ait pas payé la rançon (l'EDR a bloqué le chiffrement), Samira peut tracer les wallets associés à l'écosystème PhantomCrypt grâce aux rançons payées par d'autres victimes.
>
> Le leak site de PhantomCrypt liste 23 victimes sur les 6 derniers mois. L'analyste identifie les adresses Bitcoin de paiement à partir des notes de rançon partagées dans des rapports CTI communautaires. Un explorateur public (mempool.space, Blockchair) permet de suivre les flux à partir de ces adresses.
>
> Le pattern est récurrent : les paiements arrivent sur des wallets dédiés par victime (une adresse unique par rançon — bonne OPSEC), puis sont transférés vers un wallet de consolidation (cluster de 47 adresses), puis fragmentés vers un service de mixing identifié par Chainalysis comme « Mixer X » (service sanctionné par l'OFAC en 2024). Après le mixing, les fonds réapparaissent sous forme de multiples petites transactions qui semblent converger vers deux destinations principales. Ce passage du mixer est une estimation statistique de l'éditeur, pas un lien établi.
>
> La première : un cluster associé à un exchange basé à Dubaï, connu pour ses contrôles KYC laxistes. C'est le cash-out probable.
>
> La seconde : un wallet identifié dans un rapport de Chainalysis de 2025 comme « possiblement lié à des activités de collecte de fonds para-étatiques » — sans attribution définitive, avec un niveau de confiance modéré.
>
> La piste financière rejoint la piste géopolitique. Samira cote l'information C3 (source assez fiable : rapport commercial d'éditeur, méthode non publiée ; information possible, non recoupée) et donne à la conclusion une confiance **faible** : le lien traverse un mixer.

[^mih-2026]: Müller et al., [How Reliable Is the Multi-Input Heuristic…](https://arxiv.org/abs/2607.07414), version de septembre 2026.
[^kappos]: Kappos et al., [How to Peel a Million](https://discovery.ucl.ac.uk/10206678/1/sec22-kappos.pdf), USENIX Security 2022.
[^sterlingov]: Tribunal fédéral de Washington, [décision du 29 février 2024](https://storage.courtlistener.com/recap/gov.uscourts.dcd.232431/gov.uscourts.dcd.232431.259.0_2.pdf), affaire Sterlingov.
[^iocta-3]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^samourai]: Département de la Justice, [condamnation des fondateurs de Samourai Wallet](https://www.justice.gov/usao-sdny/pr/founders-samourai-wallet-cryptocurrency-mixing-service-sentenced-five-and-four-years), novembre 2025.
[^tornado]: Decrypt, [nouveau procès repoussé à avril 2027](https://decrypt.co/376577/roman-storms-tornado-cash-retrial-pushed-to-april-2027), 2026.
[^t3-fcu]: The Block, [T3 dépasse 450 millions de dollars gelés](https://www.theblock.co/post/401252/tether-tron-trm-labs-freeze-over-450-million-in-illicit-crypto-assets), 14 mai 2026.

---
