---
title: Partie VII — Études de cas
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - index.md
---

*Les mêmes outils analytiques (cartographie + analyse économique + niveaux de confiance) permettent d'étudier des écosystèmes de natures très différentes — ransomware industriel, fraude financière, opérations para-étatiques, manipulation informationnelle, et marchés clandestins. C'est la polyvalence de la méthode qui en fait la force. Chaque étude de cas suit le même processus : point d'entrée → cartographie → analyse économique → conclusions.*

> **Comment lire cette partie.** NovaCrypt, YieldMax Pro, SteelViper et BlackMarket sont des **cas fictifs**, construits pour l'exercice. Chacun est suivi d'un **cas réel** qui permet de vérifier si le raisonnement tient face à des faits.

---


## Chapitre 29 — Écosystème ransomware

**Point d'entrée :** Un rapport CTI mentionne une nouvelle plateforme RaaS, « NovaCrypt », qui revendique 40 victimes en 3 mois avec un focus sur le secteur santé européen.

**Cartographie.** L'analyse du leak site révèle les victimes (pays, secteur, taille). Le reverse engineering du sample disponible sur VirusTotal identifie le builder et les configurations C2. L'infrastructure C2 est tracée via DNS/WHOIS/Certificate Transparency. Les annonces de recrutement sur les forums russophones (RAMP avant sa saisie, XSS) révèlent les conditions de l'affiliation (80/20 en faveur de l'affilié, dépôt de 300 $). Les wallets de paiement, connus par deux victimes qui ont partagé leur note de rançon, sont suivis dans un explorateur public puis dans un outil d'analyse.

**Analyse économique.** NovaCrypt suit le modèle RaaS classique. Le focus santé est stratégique : l'urgence vitale presse la décision, et les montants demandés sont modérés (100 000-500 000 €).

**Le revenu, calculé et non deviné.** 40 victimes *publiées* sont surtout des victimes qui n'ont pas payé. Si un quart des victimes paie, il y a eu environ 53 attaques, dont 13 payées. À 200 000 € en moyenne, cela fait 2,6 M€ de rançons, dont **environ 520 000 € pour l'opérateur** (20 %) et 2,1 M€ pour ses affiliés. Changer une seule hypothèse divise ou double le total : le rapport doit donc donner la formule, pas seulement le résultat.

**Conclusions.** NovaCrypt est un écosystème fédéré de taille moyenne, avec un opérateur compétent et une dizaine d'affiliés actifs. Les points de fragilité sont l'hébergeur (un seul prestataire pour toute l'infrastructure) et le canal de recrutement (un seul forum ; s'il est saisi, comme RAMP en janvier 2026, le recrutement s'interrompt puis reprend ailleurs).

**Cas réel : Black Basta, lu de l'intérieur.** En février 2025, environ 200 000 messages internes, de septembre 2023 à septembre 2024, sont publiés.[^blackbasta-3] Ils permettent de comparer ce que l'on supposait de l'extérieur et ce qui se passait.

Beaucoup d'hypothèses en sortent **confirmées** : la spécialisation des tâches, l'achat d'accès et de loaders, l'existence probable de bureaux à Moscou, le tri des victimes par chiffre d'affaires. D'autres éléments étaient invisibles du dehors et sont **révélés** : les rivalités, les liens personnels avec d'autres groupes, les protections dont le chef se vantait.

Il faut pourtant garder du **recul**, car une fuite est elle-même une source intéressée. Celui qui publie choisit la période, les extraits et le récit. L'accusation avancée pour la justifier (des attaques contre des banques russes) n'a pas été retrouvée dans les messages.

**Second cas : Akira.** En décembre 2026, l'enquête a visé la marque **et** son hébergeur présumé, comme le recommanderait une analyse des dépendances.[^dystopia-2] À vérifier dans six mois : où sont passés les affiliés ?

[^blackbasta-3]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.
[^dystopia-2]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.

---


## Chapitre 30 — Fraude et scam crypto

**Point d'entrée :** Une plainte de plusieurs investisseurs français concernant une plateforme d'investissement crypto « YieldMax Pro » qui a disparu avec les fonds.

**Cartographie.** Le site web est analysé (WHOIS, hébergement, date de création, contenu). Les canaux Telegram et groupes Facebook utilisés pour le recrutement des victimes sont identifiés. Les wallets de dépôt sont tracés. Les influenceurs ayant promu la plateforme sont identifiés (certains payés, d'autres victimes eux-mêmes). Les sociétés écrans enregistrées (une société au Panama, une licence fictive mentionnant un régulateur inexistant) sont vérifiées dans les registres.

**Analyse économique.** YieldMax Pro est un schéma de Ponzi crypto classique : les premiers investisseurs sont payés avec les dépôts des suivants, créant l'illusion de rendements. Le funnel de captation utilise des publicités sur les réseaux sociaux, des témoignages fabriqués, des vidéos deepfake de « CEO » fictif, et une interface web professionnelle mimant les plateformes légitimes. Le cash-out utilise des bridges cross-chain (Ethereum → Polygon → Binance Smart Chain) pour compliquer le traçage, puis des courtiers de gré à gré en Asie du Sud-Est.

**Conclusions.** L'écosystème est centralisé (un noyau de 3-5 personnes contrôle l'ensemble), sa résilience est faible (la disparition du site met fin à l'opération), mais les acteurs se reconstitueront probablement sous une autre marque. Les points de fragilité sont les wallets de consolidation (traçables) et les sociétés écrans (identifiables dans les registres).

**Cas réel : Prince Group.** En octobre 2025, la justice américaine inculpe le président de ce conglomérat cambodgien, accusé d'avoir dirigé des centres d'arnaque où des personnes étaient retenues de force. Elle demande la confiscation d'environ 127 271 bitcoins, alors évalués à 15 milliards de dollars.[^prince-doj-2] L'affaire corrige trois idées reçues.

**La victime est aussi dans les murs.** Une partie des « arnaqueurs » sont des personnes victimes de traite. Un graphe qui les classe comme acteurs se trompe de rôle.

**La façade est réelle.** Immobilier, banque, jeux : la société écran n'est pas toujours une boîte aux lettres. Elle peut employer des milliers de personnes et avoir pignon sur rue.

**La sortie est commune.** Ces centres utilisent les mêmes réseaux de blanchiment et places « de garantie » que d'autres crimes (voir Ch.20). C'est là que des écosystèmes sans rapport se touchent.

[^prince-doj-2]: Département de la Justice, [inculpation du président du Prince Group](https://www.justice.gov/opa/pr/chairman-prince-group-indicted-operating-cambodian-forced-labor-scam-compounds-engaged), 14 octobre 2025.

---


## Chapitre 31 — Acteur hybride ou para-étatique

**Point d'entrée :** Un rapport de threat intelligence d'un éditeur CTI décrit un groupe, « SteelViper », qui mène simultanément des opérations de cyber-espionnage contre des ministères européens et des attaques ransomware contre des entreprises de défense.

**Cartographie.** L'analyse des TTP révèle deux profils distincts : les opérations d'espionnage utilisent des implants sophistiqués custom avec des C2 bien dissimulés ; les opérations ransomware utilisent un builder RaaS connu avec des C2 plus classiques. Mais les deux types d'opérations partagent certains éléments d'infrastructure (un serveur de staging commun, un domaine d'exfiltration réutilisé) et des patterns comportementaux similaires (mêmes horaires d'activité, mêmes techniques de mouvement latéral).

**Analyse.** Le partage d'infrastructure entre espionnage et ransomware est l'indice le plus discriminant. Trois hypothèses : (H1) deux groupes distincts qui partagent un prestataire d'hébergement (faux lien par mutualisation), (H2) un seul groupe qui mène les deux types d'opérations (acteur hybride), (H3) un groupe étatique qui utilise le ransomware comme couverture ou comme source de financement. L'analyse des cibles (les victimes d'espionnage sont toutes des entités liées à la politique de défense européenne) et du timing (les opérations d'espionnage s'intensifient avant des sommets diplomatiques) soutient H3, mais l'absence de preuve de commandement étatique direct maintient la prudence.

**Conclusions.** L'attribution para-étatique est probable (confiance modérée) mais non confirmée. Le rapport recommande de traiter le groupe comme une menace de niveau étatique pour la posture défensive, tout en documentant l'incertitude analytique.

**Cas réel : Jumpy Pisces et Play.** En septembre 2024, Unit 42 intervient sur une attaque du rançongiciel Play et remonte à un compte compromis en mai par Jumpy Pisces, un groupe étatique nord-coréen (aussi appelé Andariel).[^unit42-play]

Deux éléments **relient** les deux acteurs : le même compte compromis, et un outil de commande resté actif jusqu'à l'arrivée du rançongiciel. L'éditeur **affirme** l'accès initial avec une confiance élevée, mais ne donne à la collaboration qu'une confiance *modérée*. Et il **laisse ouverte** la question du rôle exact : affilié de Play, ou simple vendeur d'accès ? Elle n'est pas tranchée, et le rapport le dit.

C'est le modèle à imiter : deux conclusions, deux niveaux de confiance, une question restée sans réponse.

[^unit42-play]: Unit 42, [Jumpy Pisces et le rançongiciel Play](https://unit42.paloaltonetworks.com/north-korean-threat-group-play-ransomware/), octobre 2024.

---


## Chapitre 32 — Opération d'influence coordonnée

**Point d'entrée :** Un réseau de comptes sur X/Twitter et Facebook amplifie simultanément des narratifs anti-européens en ciblant spécifiquement les débats sur l'énergie et le climat, avec des contenus en français, allemand et polonais.

**Cartographie.** L'analyse des comptes révèle des patterns d'inauthenticité : création en masse (dates de création regroupées), noms générés (prénom + nom + chiffres aléatoires), photos de profil générées par IA (de moins en moins détectables à l'œil : ne jamais en faire l'unique critère), et patterns de publication synchronisés (les mêmes contenus partagés à quelques minutes d'intervalle par des dizaines de comptes). L'infrastructure technique est tracée : les liens partagés redirigent vers un réseau de sites web hébergés sur un même serveur, enregistrés par la même société écran. Les flux financiers remontent à un prestataire de « services de communication » basé en Russie, identifié dans des rapports précédents comme un acteur de l'écosystème de désinformation.

**Analyse économique.** L'opération fonctionne comme une prestation de service : le commanditaire (présumé étatique) passe commande, le prestataire crée les contenus, déploie les comptes, et gère l'amplification. Le coût est relativement faible (quelques dizaines de milliers d'euros par mois pour une opération de cette envergure). Les plateformes de réseaux sociaux détectent et suppriment régulièrement ces réseaux, mais la reconstitution est rapide et peu coûteuse.

**Conclusions.** L'opération d'influence est un écosystème clandestin à part entière, avec ses prestataires, ses infrastructures, ses flux financiers, et ses mécanismes de résilience. Les mêmes outils de cartographie (Maltego, analyse de réseau, analyse financière) sont applicables.

**Cas réel : Storm-1516.** VIGINUM a analysé 77 opérations de ce mode opératoire russe jusqu'en mars 2025 : faux témoignages, sites imitant des médias, comptes rémunérés pour la première diffusion, puis reprise par un réseau d'amplification.[^viginum-1516] On y retrouve la division du travail du cybercrime, avec deux différences de méthode.

**Le succès ne se mesure pas en argent**, mais en reprises par des comptes authentiques. Et **le relais n'est pas un complice** : un élu ou un média qui reprend un faux est souvent une victime. Le graphe doit donc distinguer « a créé », « a été payé pour diffuser » et « a repris ».

[^viginum-1516]: VIGINUM, [analyse du mode opératoire Storm-1516](https://www.sgdsn.gouv.fr/publications/analyse-du-mode-operatoire-informationnel-russe-storm-1516), 2025.

---


## Chapitre 33 — Marché clandestin / forum

**Point d'entrée :** Analyse du forum russophone « BlackMarket », actif depuis 2021, spécialisé dans la vente d'accès, de données, et de services de hacking.

**Cartographie.** Le forum est analysé comme une institution économique. La hiérarchie est cartographiée (2 admins, 5 modérateurs, 30+ vendeurs vérifiés, 2 000+ membres). Le système de réputation est analysé (rating par transaction, ancienneté, statut « trusted vendor »). Les catégories de services sont inventoriées (accès RDP, accès VPN, credentials bancaires, services de carding, crypter FUD, DDoS-for-hire). Le mécanisme d'escrow est documenté (le forum retient 5 % de chaque transaction comme commission et fournit un service d'arbitrage).

**Analyse économique.** Le forum génère des revenus via les commissions d'escrow (5 % sur chaque transaction), les fees d'adhésion (certaines sections premium nécessitent un paiement), les fees de vouching (un nouveau vendeur paie pour être vérifié), et les publicités internes (bannières pour des services premium). Le volume de transactions estimé (basé sur les ratings publics) suggère un chiffre d'affaires annuel de plusieurs centaines de milliers de dollars pour les admins. À prendre comme un ordre de grandeur : les avis peuvent être faux, et beaucoup de ventes se concluent en privé.

**Conclusions.** Le forum fonctionne comme un marché structuré avec des mécanismes de gouvernance sophistiqués. Sa vulnérabilité principale est la concentration de pouvoir dans les admins : une compromission ou un exit scam détruirait instantanément la confiance accumulée. Sa résilience repose sur le capital réputationnel et les relations de confiance qui ne migreraient que partiellement vers un successeur.

**Cas réel : la fin de RAMP.** Le forum, qui acceptait ouvertement le rançongiciel, est saisi par le FBI en janvier 2026.[^ramp-apres-4] Sa chute vérifie ce que la cartographie laissait prévoir : **le pouvoir était bien concentré**. L'administrateur annonce qu'il ne reconstruira pas, et le lieu disparaît.

**La réputation ne se transporte pas**, mais elle se rachète. L'un des successeurs demande une preuve de réputation ailleurs, ou un droit d'entrée de quelques centaines de dollars.

**La communauté se scinde**, enfin, au lieu de déménager en bloc : un espace fermé pour les uns, un espace ouvert pour les autres. Un analyste qui ne suit que le second voit la moitié du marché et croit voir tout.

[^ramp-apres-4]: Rapid7, [l'après-RAMP](https://www.rapid7.com/blog/post/tr-post-ramp-allegations-fragmentation-ransomware-underground-rebuild/), 25 février 2026.

---
