---
title: Chapitre 20 — Crypto, blanchiment et circulation de la valeur
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 20.1 La crypto comme moyen, pas comme finalité

Les cryptomonnaies ne sont pas le but de l'opération criminelle — elles sont le tuyau par lequel la valeur circule. Un affilié RaaS n'a pas vocation à accumuler du bitcoin indéfiniment ; il veut convertir sa rançon en monnaie fiat utilisable dans l'économie réelle, pour acheter un appartement, une voiture, ou réinvestir dans des opérations futures. La crypto est un moyen de transfert pseudo-anonyme, pas une finalité.

## 20.2 Circuits de blanchiment

Le blanchiment de crypto d'origine criminelle suit des circuits relativement standardisés. Les fonds arrivent sur un wallet de rançon (une adresse unique par victime dans les opérations bien gérées). Ils sont transférés vers un wallet de consolidation contrôlé par l'affilié ou l'opérateur. Puis ils sont fragmentés et envoyés vers des services d'obfuscation.

**Les techniques d'obfuscation.** Le **mélange** (*mixing*, CoinJoin) fond les fonds de plusieurs utilisateurs. C'est la technique la plus connue, et ses services centralisés tombent l'un après l'autre. Celle qui monte est le **saut de chaîne** (*chain-hopping*) : passer d'une blockchain à l'autre par des ponts ou des échanges instantanés, souvent plusieurs fois en quelques minutes.

La **chaîne d'épluchage** (*peeling chain*) fait voyager une grosse somme d'adresse en adresse, en détachant à chaque fois un petit montant. Les **échanges décentralisés** permettent de changer de jeton sans compte ni vérification d'identité, mais le parcours reste public, donc lisible.

La **conversion en Monero** est la plus efficace, parce que les montants, les émetteurs et les destinataires y sont masqués par défaut. Il n'existe pas de pont simple de Bitcoin vers Monero : la conversion passe par un service d'échange, qui est lui-même un point d'enquête.

**Les points de sortie.** Après obfuscation, les fonds convergent vers quelques portes. Les **exchanges peu regardants** appliquent des contrôles d'identité minimaux, dans des juridictions lentes. Le Trésor américain a exclu MEXC en novembre 2026, après 16 milliards de dollars de transactions illicites présumées en cinq ans.[^mexc-2] Les **courtiers de gré à gré** (OTC) échangent de la crypto contre des espèces ou un virement, avec une commission.

Les **mules** prêtent leur compte bancaire, souvent sans mesurer l'origine des fonds. Les **sociétés écrans** facturent des prestations imaginaires, des « services de conseil » le plus souvent, pour justifier les flux. Pour les petits montants, cartes prépayées, cartes cadeaux et biens de luxe suffisent.

**Les réseaux de blanchiment sinophones, premier prestataire mondial.** Chainalysis leur attribue 16,1 milliards de dollars traités en 2025, environ 20 % du blanchiment crypto connu, à travers au moins 1 799 portefeuilles actifs.[^cmln] Ils servent autant les arnaques d'Asie du Sud-Est que les vols et trafics d'ailleurs.

Au centre de ce réseau se trouvent les **plateformes « de garantie »** (Huione, Xinbi, Tudou), sur Telegram ou ailleurs. Elles tiennent le séquestre et la réputation, mais ne blanchissent pas elles-mêmes. Six métiers y vendent leurs services : courtiers en comptes prêtés (*running points*), convois de mules, courtiers de gré à gré, vendeurs de « Black U » (USDT d'origine criminelle, 10 à 20 % sous le cours), jeux d'argent, services de mélange et d'échange.

La **vitesse** est industrielle : les grosses transactions des services « Black U » étaient traitées en 1,6 minute en moyenne fin 2025. Un gel décidé le lendemain arrive trop tard. La **résilience** l'est aussi. Telegram a supprimé des canaux en 2025, le Royaume-Uni a sanctionné Xinbi en mars 2026 ; la plateforme avait déjà doublé son activité sur une autre messagerie et lancé sa propre application de paiement.[^xinbi]

**L'arme des sanctions, et sa réponse russe.** Garantex, plateforme russe utilisée par plusieurs groupes de rançongiciel, est saisie en mars 2025. Sa clientèle passe chez Grinex, avec un jeton adossé au rouble, l'A7A5. En 2026, les autorités visent tout le réseau A7 et ses quelque 900 intermédiaires ; les flux en A7A5 chutent d'environ 64 % sur l'année.[^trm-sanctions-2] Fermer un exchange déplace les flux, frapper son réseau les réduit.

## 20.3 Erreurs récurrentes des opérateurs

Malgré la sophistication croissante des techniques de blanchiment, les erreurs des opérateurs restent fréquentes et constituent des points d'entrée pour l'investigation financière.

La plus classique est la **réutilisation de wallets** : employer la même adresse pour plusieurs opérations crée un cluster identifiable. Le **transfert direct vers un exchange KYC** est plus grave encore, car un wallet de rançon qui envoie des fonds vers Binance ou Coinbase est traçable par réquisition judiciaire.

L'**épargne de frais** est une erreur propre aux réseaux récents. Alimenter plusieurs portefeuilles Tron ou Ethereum depuis une même adresse, pour payer les frais de transaction, les relie tous.

Les **volumes incohérents** trahissent même après un passage par un mixer. Un wallet personnel qui reçoit soudainement 500 000 dollars est suspect. Si 9,87 bitcoins entrent dans un mixer et que 9,8 en sortent deux heures plus tard, le mélange n'a rien mélangé. Les **patterns temporels**, enfin, révèlent des habitudes : des transferts qui suivent un rythme régulier, chaque lundi à 14 h par exemple.

> **Réflexe opérationnel :** une adresse de paiement signalée **dans les heures** (dépôt de plainte, émetteur du stablecoin, plateforme destinataire) a une chance de conduire à un gel. Une semaine plus tard, elle sert surtout à la cartographie.

## 20.4 Fil rouge — NEXUS : le circuit financier complet

> **🔍 NEXUS — Épisode 19**
>
> Le circuit financier de l'écosystème PhantomCrypt est cartographié à partir des rançons payées par d'autres victimes (Énergis n'a pas payé).
>
> Étape 1 : Paiement de rançon → wallet dédié par victime (adresse unique, bonne OPSEC).
>
> Étape 2 : Transfert vers wallet de consolidation (cluster de 47 adresses — heuristique CIO).
>
> Étape 3 : Fragmentation vers un service de mixing sanctionné.
>
> Étape 4 : Post-mixing, convergence vers deux destinations : (a) cluster associé à un exchange Dubaï (cash-out probable, 65 % du volume), (b) wallet identifié dans un rapport d'éditeur comme « possiblement lié à des activités para-étatiques » (15 % du volume). Ces parts sont des estimations statistiques : aucune n'est lisible directement sur la blockchain.
>
> Les 20 % restants se dispersent vers des wallets non attribués (destinations inconnues).
>
> Samira note : la proportion de 15 % vers le wallet para-étatique pourrait être une « taxe » (un paiement de protection à un acteur étatique) ou un partage de revenus avec un sponsor. Mais elle pourrait aussi être un artefact du mixing (les fonds mélangés dans le mixer ne sont pas traçables de manière déterministe — voir Ch.12).

[^mexc-2]: BleepingComputer, [les États-Unis excluent MEXC](https://www.bleepingcomputer.com/news/security/us-bans-mexc-crypto-exchange-over-sanctions-evasion-cybercrime-links/), novembre 2026.
[^cmln]: Chainalysis, [les réseaux de blanchiment sinophones](https://www.chainalysis.com/blog/2026-crypto-money-laundering/), 27 janvier 2026.
[^xinbi]: Chainalysis, [désignation de Xinbi par le Royaume-Uni](https://www.chainalysis.com/blog/xinbi-designation-chinese-language-crypto-scam-infrastructure/), mars 2026.
[^trm-sanctions-2]: TRM Labs, [sanctions crypto 2026](https://www.trmlabs.com/resources/blog/us-uk-and-eu-crypto-sanctions-designations-rose-70-in-2026-as-enforcement-moved-to-networks), décembre 2026.

---
