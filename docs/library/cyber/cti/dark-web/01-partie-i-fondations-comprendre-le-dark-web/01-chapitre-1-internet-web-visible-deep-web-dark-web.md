---
title: Chapitre 1 — Internet, web visible, deep web, dark web
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie I — Fondations : COMPRENDRE le DARK WEB'
  - index.md
---

remettre les mots à l'endroit

## 1.1 Internet n'est pas le web

La confusion commence ici. **Internet** est le réseau physique mondial — un ensemble de câbles sous-marins, de fibres optiques, de routeurs, de satellites, et de protocoles (principalement TCP/IP) qui relient des milliards de machines à travers la planète. Internet transporte beaucoup plus que le web : email (SMTP, IMAP), streaming vidéo (RTP, HLS), trafic VPN (IPsec, WireGuard), requêtes DNS, pair-à-pair (BitTorrent), voix sur IP, jeux en ligne, protocoles industriels, trafic de mise à jour automatique.

Le **web** (World Wide Web) est un **service** qui fonctionne sur Internet, basé sur le protocole HTTP/HTTPS et des standards de présentation (HTML, CSS, JavaScript). C'est ce qu'on consulte avec un navigateur. Le web est une couche applicative parmi d'autres — une partie importante d'Internet, certes, mais pas la totalité.

Confondre Internet et web, c'est confondre le réseau routier et les magasins qu'on peut atteindre en voiture. Cette précision est importante parce que **les darknets sont des réseaux overlay** — ils fonctionnent sur Internet, en utilisant son infrastructure physique, mais construisent au-dessus une couche logique séparée avec des propriétés différentes (anonymat, routage alternatif). Comprendre cette distinction empêche de confondre le transport (TCP/IP classique) et la couche logique d'anonymisation.

## 1.2 Les trois couches du web

Dans le langage courant, on distingue trois couches — simplification utile même si les frontières sont poreuses.

**Surface web (clearnet)**. L'ensemble des pages indexées par les moteurs de recherche généralistes (Google, Bing, Yandex, DuckDuckGo, Baidu). Sa part dans le contenu web total n'est mesurée par personne : les « 5 à 10 % » partout cités n'ont pas de source récente. Tout site accessible par une URL classique (`https://example.com`) et dont les pages apparaissent dans les résultats Google fait partie du surface web.

**Deep web**. L'ensemble des contenus web **non indexés** par les moteurs de recherche généralistes. C'est la couche **la plus vaste et la plus banale** : intranets d'entreprise, bases de données académiques, contenu derrière authentification (compte bancaire, messagerie, réseaux sociaux privés, factures de services publics), archives techniques non indexées, pages dynamiques générées à la demande. Le « 90 % du web » et l'image de l'iceberg viennent d'une étude de **2001**, qui comparait des bases de données aux moteurs de l'époque[^bergman]. À citer comme une image, jamais comme une mesure.

**La quasi-totalité du deep web est parfaitement légale et banale**. Quand on parle du deep web, on ne parle **pas** de cybercriminalité — on parle de tout ce que Google ne voit pas, pour des raisons techniques (robots.txt, authentification requise) ou de design (bases de données consultables uniquement via un formulaire). Votre boîte mail Gmail est du deep web. L'intranet de votre employeur est du deep web. La base de données d'un laboratoire universitaire est du deep web. Cette banalité est structurante — elle rappelle que l'absence d'indexation n'a rien de sinistre.

**Dark web**. Sous-ensemble du deep web accessible **uniquement via des réseaux d'anonymisation spécifiques** — principalement Tor (sites `.onion`), accessoirement I2P (eepsites), Hyphanet (ex-Freenet), Lokinet et quelques autres darknets plus confidentiels. Le dark web n'est pas simplement « non indexé » — il est **volontairement caché**, hébergé sur des infrastructures d'anonymisation qui masquent à la fois l'identité du serveur (son IP) et du visiteur (son IP). En volume, le dark web est une fraction **minuscule** d'Internet : quelques centaines de milliers d'adresses .onion observées par le Tor Project, dont beaucoup sont inactives, dupliquées, générées en masse ou sans site web derrière (§1.5).

![Iceberg : le web de surface émerge, le deep web est immergé, les darknets sont un petit point](../../../../assets/dark-web-iceberg-web.webp)

*Un iceberg aux bonnes proportions : la partie immergée, ce sont surtout nos boîtes mail et nos comptes bancaires. Les darknets n’en sont qu’un point. Image : Pierreangy, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Internet,_web,_deepweb_et_darknets_illustr%C3%A9s.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 1.3 Darknets vs dark web : une distinction technique utile

Un **darknet** est un réseau **overlay** (superposé à Internet) conçu pour l'anonymat. Tor est un darknet. I2P est un darknet. Freenet est un darknet. Chacun implémente un modèle d'anonymisation différent (onion routing, garlic routing, freenet caching) avec ses propres propriétés.

Le **dark web** est l'ensemble des **contenus accessibles via ces darknets**. La distinction est importante : on peut utiliser le darknet Tor **sans visiter de site .onion** — par exemple, en utilisant Tor uniquement comme proxy pour naviguer de manière anonyme sur le web classique. Et on ne peut visiter un site .onion **qu'en passant par le réseau Tor**.

![Ensembles emboîtés : Internet, web, web de surface, deep web, et darknet contenant le dark web](../../../../assets/dark-web-deep-dark-darknet.webp)

*Le darknet est le réseau, le dark web les sites qu’il héberge. Certains sites existent des deux côtés. Image : inspection générale du ministère américain de la Justice, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Deep_web,_dark_web,_and_darknet_as_segments_of_the_Internet.png), domaine public.*

En pratique, l'analyste manipule les deux termes. « Investiguer sur le dark web » signifie explorer les contenus hébergés sur les darknets. « Utiliser le darknet Tor » signifie exploiter l'infrastructure d'anonymisation, qu'on aille sur un .onion ou sur le clearnet via Tor.

## 1.4 Pourquoi le terme « dark web » est souvent mal utilisé

Les médias utilisent « dark web » comme synonyme de « cybercriminalité » — raccourci compréhensible, mais analytiquement dommageable pour trois raisons.

**Il surestime le dark web comme espace criminel**. Beaucoup d'activité cybercriminelle se déroule sur le **clear web** (forums à accès restreint, marketplaces à ciel ouvert dans certaines juridictions, plateformes de communication grand public). Telegram, Discord, Signal, pastebins publics, forums publics, GitHub — tous hébergent des activités illicites sans être du dark web. Genesis Market, RaidForums et **LeakBase** (142 000 membres, saisi en mars 2026[^leakbase]) opéraient sur le web de surface. Inversement, beaucoup de sites .onion sont parfaitement légaux.

**Il sous-estime les usages légitimes du dark web**. Contournement de censure dans les régimes autoritaires, protection des sources journalistiques, communication sécurisée pour lanceurs d'alerte, recherche en cybersécurité, protection de la vie privée — ce sont des usages essentiels et pleinement légaux. Des institutions parfaitement légitimes (BBC, New York Times, Deutsche Welle, Facebook, ProPublica) maintiennent des miroirs .onion officiels.

**Il crée une fascination sensationnaliste** qui obscurcit la réalité opérationnelle. Le dark web, en vrai, est souvent **lent** (latence de plusieurs secondes par clic), **fréquemment en panne** (les .onion disparaissent, les marchés tombent, les forums exit-scament), **rempli d'arnaques** (l'opération Alice en a fermé 373 000 d'un coup, §1.5), et **plus petit qu'on ne le croit**. Ce n'est pas un bazar secret infini — c'est un espace opérationnel limité, où les vrais acteurs compétents se connaissent, où la confiance est rare et chère, et où le folklore médiatique sur les « services de tueurs à gages » est quasi entièrement fictif (les rares sites qui proposent cela sont des scams).

## 1.5 Ordres de grandeur

**Combien d'adresses .onion ?** Le Tor Project mesure les adresses v3 uniques vues par ses relais annuaires[^tor-onions] :

| Date (2026) | Adresses v3 vues par jour, ordre de grandeur |
|---|---|
| Janvier | 992 000 |
| Mars | 1 150 000 |
| Mai | 719 000 |
| Décembre | 502 000 |

**Ce chiffre ne mesure pas l'activité.** En mars 2026, l'opération **Alice** a fermé plus de **373 000 sites .onion tenus par une seule personne** : de fausses boutiques, qui encaissaient (environ 345 000 € auprès de quelque 10 000 clients) et ne livraient rien[^alice]. La baisse observée ensuite sur la courbe coïncide avec l'opération ; la coïncidence ne prouve pas à elle seule la cause.

Trois règles de lecture :

- une **adresse** n'est pas un site : messageries, accès SSH ou partages de fichiers (OnionShare) créent aussi des adresses ;
- un **site** n'est pas un opérateur : une personne peut en publier des centaines de milliers ;
- une **répartition** « x % légal, y % criminel » dépend du robot, de la date et du classement. Les 57 % de contenus illicites souvent repris viennent d'une étude ancienne[^eprs].

**Combien d'utilisateurs ?** Environ **2,9 millions par jour** en décembre 2026, après 9,1 millions en octobre et 13,3 millions en septembre 2025[^tor-users]. De tels sauts évoquent des automates plutôt qu'un afflux de personnes : en 2013, un botnet avait déjà fait bondir la courbe[^tor-botnet]. La médiane sur plusieurs mois est plus parlante qu'un pic.

**Que font-ils ?** Une étude de 2020 estime qu'environ **6,7 %** des utilisateurs quotidiens vont vers des onion services, davantage dans les pays libres que dans les pays autoritaires[^pnas]. Les autres naviguent sur le web classique. À ne pas confondre avec les « 3,4 % » du Tor Project (2015), qui mesuraient une part du **trafic**.

Ces chiffres importent : le dark web est un espace **modeste** comparé au web classique. Une investigation n'est pas l'exploration d'un océan infini : c'est un travail ciblé sur quelques dizaines d'espaces qui comptent, à recouper avec Telegram et le web ouvert.

## 1.6 Fil rouge — DARKSTREAM : le point de départ

> **🌐 DARKSTREAM — Épisode 1 : le mandat**
>
> Lucas reçoit le brief de Vectris Aerospace le lundi matin. Réunion de cadrage en visio avec le RSSI de Vectris, la DGSI (deux interlocuteurs), et le directeur d'Athéna Group. Le RSSI présente les faits : exfiltration détectée il y a 11 jours, investigation IR en cours avec un prestataire de réponse à incident qualifié PRIS, signal faible sur le dark web via Recorded Future.
>
> La DGSI précise le cadre : coopération ouverte avec Athéna, remontée bi-hebdomadaire des observations, **ne pas engager de contact direct avec le vendeur** (les échanges sous pseudonyme relèvent d'enquêteurs habilités, Ch.22), respect strict du périmètre légal de la collecte.
>
> Le mandat d'Athéna est clair : **confirmer ou infirmer** la circulation des données sur le dark web, **évaluer l'authenticité** des données si elles circulent, **cartographier** l'écosystème du vendeur et des acheteurs potentiels, **produire** un rapport actionnable pour la cellule de crise Vectris et la DGSI.
>
> Lucas commence par la première question : les alertes de monitoring dark web sont souvent des **faux positifs**. Avant de déclencher une investigation approfondie, il doit vérifier que la mention « Vectris » sur IndustrialLeaks est réelle, pertinente, et pas un artefact d'homonymie ou un scam opportuniste. Le Ch.2 contextualise le forum cible dans l'histoire des darknet markets ; le Ch.24 détaillera la méthode d'accès.

[^bergman]: Michael K. Bergman, [The Deep Web: Surfacing Hidden Value](https://quod.lib.umich.edu/j/jep/3336451.0007.104?view=text;rgn=main), Journal of Electronic Publishing, août 2001.
[^leakbase]: Département de la Justice, [démantèlement de LeakBase](https://www.justice.gov/opa/pr/united-states-leads-dismantlement-one-worlds-largest-hacker-forums), mars 2026.
[^tor-onions]: Tor Metrics, [adresses .onion v3 uniques](https://metrics.torproject.org/hidserv-dir-v3-onions-seen.html), consulté le 24 décembre 2026. Une adresse vue n'est ni un site, ni un site actif.
[^alice]: Europol, [plus de 373 000 sites du dark web fermés](https://www.europol.europa.eu/media-press/newsroom/news/global-cybercrime-crackdown-over-373-000-dark-web-sites-shut-down), mars 2026.
[^eprs]: Service de recherche du Parlement européen, [Understanding the dark web](https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/785704/EPRS_BRI%282026%29785704_EN.pdf), avril 2026.
[^tor-users]: Tor Metrics, [utilisateurs estimés](https://metrics.torproject.org/userstats-relay-country.html), consulté le 24 décembre 2026. L'estimation repose sur les requêtes d'annuaire, pas sur un comptage de personnes.
[^tor-botnet]: Tor Project, [How to handle millions of new Tor clients](https://research.torproject.org/techreports/botnet-tr-2013-11-20.pdf), novembre 2013.
[^pnas]: Jardine, Lindner et Owenson, [The potential harms of the Tor anonymity network cluster disproportionately in free countries](https://pmc.ncbi.nlm.nih.gov/articles/PMC7749358), PNAS, 2020.

---
