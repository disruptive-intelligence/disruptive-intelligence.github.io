---
title: Chapitre 44 — Tornado Cash — sanctions OFAC et procès
source: Cyber/02 OSINT/Finance & cryptoactifs/OSINT & cryptoactifs.md
note: OSINT & cryptoactifs
up:
- - OSINT & cryptoactifs
  - ../index.md
- - Partie VIII — Cas historiques emblématiques
  - index.md
---

**Tornado Cash** est le cas emblématique de **conflit entre code open source et responsabilité légale**. Sanctions OFAC annulées puis levées, procès des développeurs — débat juridique en cours.

## 44.1 Le contexte

**Tornado Cash** : mixer décentralisé sur Ethereum, lancé août 2019 par Roman Semenov, Roman Storm, Alexey Pertsev. Cf Ch.31.

**Adoption** :

- 2019-2022 : usage massif. Multi-milliards USD passés à travers les pools.
- Légitime : utilisateurs privacy-conscious, payments anonymes, donations sensibles.
- Illicite : Lazarus, ransomware, hackers DeFi.

## 44.2 Les sanctions OFAC — août 2022

**8 août 2022** : OFAC sanctionne Tornado Cash.

**Justifications** :

- Plus de **7 Mrd USD** estimés blanchis via Tornado depuis 2019.
- Usage massif par Lazarus (incluant Ronin, Ch.43).
- Usage par autres acteurs ransomware et fraude.

**Sanctions (en vigueur jusqu’en mars 2025)** :

- Adresses smart contracts Tornado Cash placées sur SDN list.
- Toute interaction par US persons interdite.
- Étendu à GitHub : Microsoft désactive le repo Tornado et comptes développeurs (controverse, partiellement réversé après).

**Réactions** :

- Communauté privacy : réaction forte. Paradigme de **« les développeurs ne sont pas responsables des usages »**.
- Civil liberties orgs (EFF, Coin Center) attaquent en justice.
- Coinbase finance un second recours, porté par des utilisateurs de Tornado Cash (Van Loon v. Treasury).

**La contestation en justice** :

- Argument : OFAC outrepasse son mandat en sanctionnant un smart contract immutable (vs une personne / entité).
- **26 novembre 2024** : la cour d’appel fédérale du 5e circuit donne raison aux utilisateurs. Un smart contract immutable n’appartient à personne : ce n’est pas un « bien » que l’OFAC peut bloquer.
- **21 mars 2025** : le Trésor [lève la sanction](https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions) et retire les adresses de la SDN list.
- La décision vise les contrats immutables, pas les mixers en général : un service custodial reste sanctionnable.

## 44.3 Inculpation et procès Pertsev

**Alexey Pertsev** : développeur de Tornado Cash, Russe, résidant Pays-Bas.

**Arrestation — août 2022** : arrêté Pays-Bas suite à enquête FIOD (autorité financière néerlandaise).

**Charges** : blanchiment d’argent (faciliter le blanchiment via le service développé).

**Procès — 2023-2024** :

- Argumentation accusation : Pertsev a sciemment continué à développer un service utilisé massivement pour blanchiment, malgré conscience.
- Argumentation défense : Tornado est code open source, immutable, Pertsev ne contrôlait pas les usages.

**Verdict — 14 mai 2024** : Pertsev **condamné** par tribunal néerlandais à **5 ans et 4 mois de prison** pour blanchiment d’argent.

**Implications** :

- Premier verdict significatif sur responsabilité de développeur de mixer.
- Précédent juridique majeur EU.
- Appel en cours : aucun arrêt connu fin 2026.

## 44.4 Inculpation Storm aux US

**Roman Storm** : co-développeur Tornado, US-resident.

**Inculpation — août 2023** : DOJ inculpe Storm pour conspiracy to commit money laundering, conspiracy to operate unlicensed money transmitter, conspiracy to violate sanctions.

**Arrestation** : Storm arrêté août 2023.

**Procès US — été 2025** :

- Procès initialement programmé septembre 2024, reporté à plusieurs reprises.
- **Verdict, août 2025** : coupable de complot en vue d’exploiter une activité de transmission d’argent sans licence.
- Pas d’accord du jury sur les deux autres chefs : blanchiment et violation de sanctions.
- **Suite** : [nouveau procès fixé au 26 avril 2027](https://decrypt.co/376577/roman-storms-tornado-cash-retrial-pushed-to-april-2027) sur ces deux chefs. Sa demande d’acquittement n’était pas tranchée fin août 2026.

**Roman Semenov** : autre développeur, sanctionné OFAC août 2023, en fuite (juridiction non révélée publiquement).

## 44.5 Évolutions post-sanctions

**Tornado Cash continue de fonctionner** : code immutable. Smart contracts sur Ethereum, accessibles techniquement. Volume très réduit post-sanctions (~95% drop) mais non-nul.

**Acteurs contournant** :

- Lazarus a continué à utiliser Tornado malgré les sanctions.
- Autres acteurs criminels conscients du risque.

**Migrations** :

- Vers d’autres mixers (Sinbad sanctionné après).
- Vers privacy coins (Monero).
- Vers techniques mixtes (CoinJoin Bitcoin + bridges).

**Sanctions Sinbad — novembre 2023** : OFAC sanctionne Sinbad.io, mixer ayant pris une partie du volume post-Tornado. Cycle continue.

## 44.6 Leçons

**Pour l’industrie crypto** :

- **Développeurs peuvent être tenus responsables** dans certaines juridictions.
- **Code immutable n’est pas immunité légale** : le contrat n’est plus sanctionné, mais ses développeurs restent poursuivis.
- Distinction floue entre « outils neutres » et « facilitations volontaires ».

**Pour les utilisateurs** :

- **Risque de sanctions** d’utiliser un service dont l’opérateur sera sanctionné rétroactivement.
- **Compliance** devient préoccupation majeure.

**Pour les enquêteurs** :

- **Entre août 2022 et mars 2025** : moins de volume, et une interaction avec un service sanctionné était un signal fort.
- **Depuis mars 2025** : un passage par Tornado Cash reste un signal de risque à documenter, mais ne prouve plus à lui seul une violation de sanctions. Toujours dater l’interaction.
- **Multiplications de mixers** rend tracking plus complexe mais aussi chaque service plus exposé.

## 44.7 Pour l’analyste

Le cas Tornado Cash illustre l’**évolution réglementaire rapide** de l’écosystème crypto. L’analyste suit :

- Listes OFAC SDN (mises à jour régulières).
- Sanctions UE / autres juridictions.
- Procédures judiciaires marquantes.
- Évolutions du débat « code as speech » vs régulation.

Ces cadres déterminent **ce qui est légitimement enquêtable**, **ce qui peut faire l’objet d’action** (gel, saisie), et **ce qui expose l’utilisateur final** (interaction avec sanctioned).

## Un programme, un service et des personnes

Le dossier devient plus clair si l’on sépare trois objets. Le **programme** installé sur Ethereum continue de fonctionner. L’**interface** et les services qui aident à l’utiliser peuvent être modifiés ou arrêtés. Les **personnes** peuvent avoir pris des décisions, reçu de l’argent ou participé à l’activité. La réponse juridique n’est pas forcément identique pour les trois.

Un tribunal américain a jugé que les programmes impossibles à modifier ne pouvaient pas être bloqués comme la propriété d’une personne. Cette décision n’a pas mis fin aux poursuites contre Roman Storm. Aux Pays-Bas, un autre tribunal a condamné Alexey Pertsev selon un autre droit. Les deux affaires racontent un même outil, sans former une règle mondiale.

Pour l’enquêteur, la date devient essentielle. Une interaction intervenue pendant la période de sanction ne s’apprécie pas comme une interaction ultérieure. Le rapport indique la date, le pays et la personne concernée, puis laisse le juriste conclure. « A utilisé Tornado Cash » reste un fait. « A violé la loi » demande une démonstration supplémentaire.

-----
