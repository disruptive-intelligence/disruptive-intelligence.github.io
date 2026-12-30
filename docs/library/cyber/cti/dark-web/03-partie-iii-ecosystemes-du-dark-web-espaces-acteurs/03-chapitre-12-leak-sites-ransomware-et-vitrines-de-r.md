---
title: Chapitre 12 — Leak sites ransomware et vitrines de revendication
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie III — Écosystèmes du DARK WEB : espaces, acteurs et culture'
  - index.md
---

Les **leak sites** sont les vitrines publiques des groupes ransomware. C'est là que les groupes revendiquent les victimes, publient des échantillons de données volées, et menacent de publier l'intégralité si la rançon n'est pas payée. Depuis l'avènement du modèle « double extorsion » (chiffrement + menace de publication), les leak sites sont devenus un des objets d'investigation CTI les plus riches.

## 12.1 Le modèle de la double extorsion

Historiquement, un ransomware chiffrait les données et demandait une rançon pour la clé de déchiffrement. La victime avait deux options : payer, ou restaurer depuis des backups. Si les backups existaient et étaient intacts, la victime pouvait refuser de payer.

Le modèle **double extorsion** (popularisé par Maze en 2019-2020) ajoute une couche. L'attaquant **exfiltre les données avant de les chiffrer**, puis menace de les publier publiquement si la rançon n'est pas payée — même si la victime a des backups et peut restaurer. L'intérêt criminel : augmente la pression (risque réputationnel, légal, contractuel de la publication), élargit le levier (même les victimes avec backups sont touchées).

![Page de rançon de REvil : prix en Monero, compte à rebours, prix doublé à l’échéance](../../../../assets/dark-web-revil-demande-rancon.webp)

*La pression par le temps : 5 millions de dollars en Monero, le double si le délai expire (REvil, juillet 2021). Image : groupe REvil, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Revil-ransom-demand.png), domaine public.*

Le **leak site** est l'outil de cette menace. Plateforme publique où le groupe **revendique** la victime (nom, secteur, pays), **publie des échantillons** de données volées (documents sensibles, financiers, RH), **affiche un countdown** jusqu'à publication intégrale, et **publie intégralement** si non-paiement.

L'effet psychologique est considérable. Une victime qui voit son nom publié sur un leak site majeur est dans une position extrêmement inconfortable — ses clients, partenaires, journalistes, autorités voient le post. La pression au paiement est forte.

## 12.2 Anatomie d'un post de leak site

Un post typique contient :

- **Nom de la victime** : raison sociale, parfois logo. Souvent approximative : filiale confondue avec le groupe, homonyme, domaine mal lu.
- **Secteur d'activité** : aerospace, healthcare, manufacturing, etc.
- **Pays / région** : juridiction.
- **Taille** : chiffre d'affaires approximatif, nombre d'employés.
- **Description** : quelques paragraphes sur ce que le groupe a exfiltré, type de données, volumétrie.
- **Countdown** : temps restant avant publication intégrale (quelques jours à quelques semaines).
- **Échantillons** : 10-100 fichiers publiés comme preuve de compromission. Choisis pour maximiser l'impact réputationnel (docs financiers, contrats, emails de dirigeants, données RH).
- **Contact** : méthode pour initier la négociation (souvent un onion avec un chat ou un formulaire).

Certains leak sites permettent des **interactions** : vote de la communauté pour pousser à la publication, mise en vente des données à la pièce, achats « first-come first-served » pour les autres criminels intéressés.

## 12.3 Les principaux groupes et leurs leak sites en 2024-2026

**La carte change chaque trimestre.** Au troisième trimestre 2026, Check Point compte 2 830 victimes publiées par **117 marques**, dont 42 nouvelles ; les dix premières ne font plus que 49 % du total, contre 71 % au premier trimestre[^cp-t3]. Suivre « les cinq grands » ne suffit plus.

**Actifs ou à surveiller fin 2026.** **Qilin** est russophone malgré son nom chinois. Apparu en 2022 sous le nom d'Agenda, il publie un très gros volume de victimes, en recul fin 2026. **The Gentlemen** a connu une montée très rapide en 2026. **INC Ransom** et **Play**, actifs depuis 2023 et 2022, gardent un ciblage varié.

**Akira** est actif depuis mars 2023. L'opération « Dystopia » du 9 décembre 2026 a touché environ 300 de ses serveurs[^dystopia] : il faut désormais surveiller les affiliés autant que la marque, car ils se redéploieront ailleurs.

**LockBit**, historiquement le plus prolifique, illustre l'usure d'une marque. Son infrastructure a été saisie en février 2024 (opération Cronos), son opérateur nommé en mai, son panneau piraté en mai 2025. Une version 5.0 est sortie en septembre 2025[^lockbit5], sans empêcher le recul.

**Cl0p** suit un autre modèle : des campagnes de masse contre des **logiciels de transfert de fichiers et de gestion** (GoAnywhere, MOVEit, Cleo, Oracle EBS), le plus souvent sans chiffrer. **N0n**, enfin, était en tête de plusieurs classements de novembre 2026, avec des chiffres du simple au double selon les sources et des revendications jugées douteuses[^bitdef].

**Disparus ou dissous.** **ALPHV / BlackCat**, connu pour son malware écrit en Rust, est parti avec la caisse en mars 2024, après les 22 millions de dollars de Change Healthcare. **RansomHub**, apparu en février 2024, a semblé absorber une partie de ses affiliés ; premier du classement cette année-là, il a disparu en avril 2025.

**Black Basta** s'est éteint début 2025 après la **fuite de ses échanges internes**[^blackbasta]. Ses anciens membres travaillent ailleurs. **8Base** a été démantelé en février 2025, et **Hunters International** a annoncé sa fermeture en juillet 2025, avec une équipe liée à World Leaks. **BianLian**, passé à l'extorsion sans chiffrement en 2023, est silencieux depuis 2025.

Pour l'état des lieux détaillé, voir le cours *Cartographie des écosystèmes cybercriminels*.

**Les outils de suivi changent aussi** : **RansomLook** et **ransomware.live** sont actifs ; **Ransomwatch** est archivé depuis mars 2026[^ransomwatch].

## 12.4 La lecture analytique d'un leak site

Pour un analyste CTI, chaque revendication de leak site est une source de renseignement.

**Vérification de la compromission réelle**. Tous les posts ne correspondent pas à de vraies victimes.

- **Revendication confirmée** : par la victime, une autorité ou l'analyse des fichiers publiés.
- **False claims** : groupe re-publie des données d'un breach antérieur sous son nom (pattern récurrent), ou revendique une compromission inexistante pour gonfler sa réputation.
- **Doubles claims** : la même victime revendiquée par deux groupes (conflit d'affiliés, rachat d'accès).

**Trois biais à garder en tête** :

- un leak site liste surtout **ceux qui n'ont pas payé** : il ne mesure ni le nombre d'attaques, ni le succès du groupe ;
- la **date de publication** n'est pas celle de l'attaque (décalage de quelques jours à plusieurs mois) ;
- deux compteurs ne se comparent pas : chacun choisit ses sites, ses doublons et ses exclusions.

**Signaux sur l'activité du groupe**. Volume de revendications par mois, secteurs ciblés, géographies, évolution du rythme. Un groupe qui passe de 5 à 50 revendications/mois signale une croissance significative ou un recrutement d'affiliés.

**Patterns de targeting**. Les secteurs / pays ciblés donnent des indications sur les priorités et les compétences du groupe. Un groupe avec beaucoup de santé US est différent d'un groupe avec beaucoup de manufacturing EU.

**TTP implicites**. Les leak sites ne publient pas les TTPs (pour protéger leurs accès), mais des patterns peuvent se déduire — affinité pour certaines tailles de victimes, certains vecteurs d'entrée inférables par crosscheck avec cas connus.

**Indicateurs de disruption**. Un leak site qui disparaît brutalement, dont le countdown se fige, dont les affiliés migrent vers un concurrent — signaux d'une operation law enforcement en cours ou d'un conflit interne.

## 12.5 Le monitoring automatisé

**Ransomfeed.it** (site public, gratuit) agrège les revendications de dizaines de leak sites en continu, comme **ransomware.live** et **RansomLook** (code ouvert, archives consultables).

**Vendors CTI** (Recorded Future, Mandiant, CrowdStrike, Flashpoint, SOCRadar, Flare) intègrent le monitoring dans leurs plateformes avec alerting sur marques, secteurs, géographies.

**Limites** : leak sites modernes implémentent protections anti-scraping (CAPTCHA, rate limiting, proof-of-work) ; leak sites « tiered » avec partie publique + partie accessible uniquement après interaction ; échantillons que l'on ne peut pas télécharger librement (Ch.22 : données personnelles, secret, article 323-3).

## 12.6 Le paiement de rançon : angle d'investigation

Les paiements de rançon, quand ils surviennent, laissent des traces **on-chain** exploitables.

**Mécanisme** : le groupe fournit une adresse Bitcoin / Monero / autre dans un portail de négociation. La victime paie. Les fonds transitent vers le groupe, puis sont blanchis (mixers, Monero swaps, OTC).

**Pour l'investigation** : un versement vers une adresse connue du groupe suggère un paiement, sans nommer la victime ; les mouvements on-chain peuvent révéler des connexions à d'autres opérations du même groupe ; les tentatives d'off-ramp peuvent révéler des identités si passage par exchange KYC.

**Saisies de paiements** : le FBI a récupéré des portions de rançons dans plusieurs cas emblématiques — Colonial Pipeline (~2,3 M USD récupérés en juin 2021), autres cas plus récents. Nécessite coopération internationale et vitesse d'exécution (avant blanchiment complet).

**Sanctions OFAC** : payer un groupe sanctionné (certains groupes sont sur listes OFAC) peut exposer l'organisation payeuse à des sanctions américaines. L'UE et le Royaume-Uni ont leurs propres listes. Les affiliés changent de marque : l'absence du nom du groupe sur une liste ne règle pas la question.

## 12.7 Le débat sur le paiement

Question récurrente : faut-il payer une rançon ?

**Arguments contre le paiement** : finance l'activité criminelle ; ne garantit pas la non-publication (Change Healthcare a payé, puis subi une seconde demande avec les mêmes données) ; ne garantit pas l'intégrité des données exfiltrées ; crée un précédent — organisation qui paie devient cible récurrente ; expose à sanctions (groupes OFAC).

**Arguments pour le paiement** : urgence opérationnelle (vie humaine en cause dans certains cas — hôpitaux) ; coût moindre que la perte business prolongée ; clé de déchiffrement peut accélérer la reprise.

**Positions officielles** : la plupart des agences nationales (FBI, ANSSI, NCSC) recommandent de **ne pas payer** comme principe, tout en acceptant pragmatiquement que la décision incombe à la victime.

**Les faits statistiques** : la part de victimes qui paient baisse depuis 2019. Les paiements suivis sur la blockchain ont culminé à **1,25 milliard de dollars en 2023** puis reculé, à environ 820 millions en 2025[^chainalysis-rancon]. Au troisième trimestre 2026, la médiane des dossiers de Coveware est de 400 000 dollars, pour une moyenne de 1 025 278[^coveware-t3] : quelques très gros paiements tirent la moyenne, donc citer **toujours** la médiane avec elle. Et payer ne règle pas tout : Coveware documente des suites défavorables plus fréquentes qu'on ne le dit[^coveware-t2].

**Le droit bouge.** En France, l'indemnisation par l'assurance suppose un **dépôt de plainte dans les 72 heures** après la connaissance de l'atteinte[^lopmi]. Le Royaume-Uni veut interdire le paiement au secteur public et aux opérateurs d'infrastructures[^uk-rancon].

[^cp-t3]: Check Point Research, [état des rançongiciels au troisième trimestre 2026](https://research.checkpoint.com/2026/the-state-of-ransomware-q3-2026/), 18 novembre 2026.
[^dystopia]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.
[^lockbit5]: Check Point, [LockBit est de retour](https://blog.checkpoint.com/research/lockbit-returns-and-it-already-has-victims/), octobre 2025.
[^bitdef]: Bitdefender, [Threat Debrief, décembre 2026](https://www.bitdefender.com/en-gb/blog/businessinsights/bitdefender-threat-debrief-december-2026).
[^blackbasta]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.
[^ransomwatch]: [Dépôt Ransomwatch](https://github.com/joshhighet/ransomwatch), archivé le 3 mars 2026.
[^chainalysis-rancon]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), 26 février 2026.
[^coveware-t3]: Coveware by Veeam, [tendances des paiements au troisième trimestre 2026](https://www.veeam.com/blog/cyber-extortion-payment-trends-q3-2026.html), 28 octobre 2026.
[^coveware-t2]: Coveware, [les issues défavorables sont plus fréquentes qu'on ne le dit](https://coveware.com/2026/07/adverse-cyber-extortions-are-more-common-than-commonly-advised/), deuxième trimestre 2026.
[^lopmi]: Article L. 12-10-1 du code des assurances, expliqué par [Osborne Clarke](https://www.osborneclarke.com/fr/insights/cyber-attaque-le-depot-dune-plainte-dans-les-72-heures-devient-obligatoire-pour-etre).
[^uk-rancon]: Help Net Security, [le Royaume-Uni veut interdire le paiement de rançons](https://www.helpnetsecurity.com/2026/12/03/uk-ransomware-payments-ban/), 3 décembre 2026.

---
