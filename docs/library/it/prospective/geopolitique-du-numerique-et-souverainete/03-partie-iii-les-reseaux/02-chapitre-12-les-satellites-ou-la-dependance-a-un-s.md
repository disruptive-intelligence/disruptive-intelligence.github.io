---
title: Chapitre 12 — Les satellites, ou la dépendance à un seul homme
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie III — Les réseaux
  - index.md
---

## 12.1 Ce qui a changé en dix ans

Un satellite de télécommunications classique se tient à 36 000 kilomètres, où il tourne à la même vitesse que la Terre et paraît immobile. Il couvre un tiers du globe, avec un défaut : le signal met une demi-seconde à faire l'aller-retour. Une **constellation en orbite basse** emploie des milliers de petits satellites à quelques centaines de kilomètres. La liaison devient aussi vive que celle d'une fibre ordinaire, à condition d'en avoir assez pour qu'il y en ait toujours un au-dessus de vous.

**Starlink**, de la société américaine SpaceX, compte fin 2026 plus de satellites que tous les autres opérateurs réunis. Son avantage vient du lanceur : SpaceX possède les fusées, les réutilise et se vend les vols à prix coûtant. Amazon prépare un concurrent, Leo. L'Europe, la Chine et la Russie veulent le leur.

## 12.2 L'Ukraine, laboratoire d'une dépendance

Le 24 février 2022, une heure avant l'invasion, une cyberattaque russe met hors service des dizaines de milliers de modems du réseau satellitaire Viasat, dont ceux de l'armée ukrainienne. Starlink prend le relais en quelques jours. Pendant quatre ans, le réseau relie les états-majors, les hôpitaux, l'artillerie, les drones. Sans lui, l'Ukraine se serait battue autrement, et beaucoup moins bien.

![Vitali et Wladimir Klitschko posent avec une antenne Starlink](../../../../assets/geopolitique-du-numerique-et-souverainete-12-starlink-kyiv.webp){ width="620" }

*Vitali Klitschko, maire de Kyiv, et son frère Wladimir avec un terminal Starlink, au début de la guerre. Crédit : auteur non précisé, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Wladimir_and_Vitali_Klitschko_with_a_Starlink_user_terminal.jpg), CC BY 4.0.*

L'année 2026 montre les deux faces de cette dépendance.

**Février : la dépendance profite à Kyiv.** Des troupes russes utilisaient aussi des terminaux achetés au marché noir. Kyiv et SpaceX instaurent une **liste blanche** : seuls les terminaux enregistrés fonctionnent en Ukraine. Les unités russes perdent leurs liaisons du jour au lendemain[^c12-novaya-starlink].

**Octobre : elle se retourne.** Dans la nuit du 13 au 14, les terminaux ukrainiens se dégradent dès qu'ils se déplacent vite, au-delà de 160 km/h selon Kyiv ; des missions de drones sont perturbées[^c12-next-starlink]. Le *Wall Street Journal* rapporte qu'Elon Musk a donné l'ordre lui-même. Le secrétaire d'État Marco Rubio répond que l'affaire concerne SpaceX et non la Maison-Blanche[^c12-numerama-wsj]. Le service revient au bout d'une dizaine de jours. Kyiv signe entre-temps une lettre d'intention avec le finlandais ICEYE et Nokia pour étudier ses propres satellites. « Nous devons tous nous appuyer sur des capacités que nous pouvons contrôler », déclare le président Zelensky[^c12-bd-iceye].

**Décembre : l'explication arrive.** Le 23, SpaceX reconnaît le ralentissement. Selon l'entreprise, le contrat passé par l'armée de l'air américaine pour environ 3 500 lignes *Starshield*, la version gouvernementale du service, n'incluait pas l'usage sur des drones ; elle a donc limité toutes les liaisons en Ukraine à 80 miles par heure (environ 130 km/h), puis levé la limite hors des zones occupées. L'Ukraine répond qu'elle n'avait reçu aucun avertissement et croyait cet usage permis[^c12-bd-starshield].

## 12.3 Trois leçons au-delà de la guerre

**Le fournisseur peut régler finement.** La coupure de 2026 n'était pas totale : elle visait une vitesse, un usage, une zone. Un service piloté par logiciel permet de retirer une capacité précise à un client précis. C'est plus discret qu'un arrêt, et plus difficile à contester.

**Le contrat compte, même en guerre.** SpaceX s'est appuyé sur les termes d'un contrat que l'Ukraine n'avait pas signé elle-même : c'est l'armée américaine qui l'avait passé. Quand un usage vital repose sur un texte que l'on n'a pas lu, ou qui l'exclut, la coupure est écrite d'avance.

**L'autorité est floue.** Pendant plus de deux mois, Kyiv n'a pas su avec certitude qui avait décidé : l'entreprise, son dirigeant ou Washington. Dans un plan de crise, savoir *qui appeler* fait partie de la préparation.

## 12.4 La réponse européenne : IRIS²

L'Union prépare **IRIS²**, une constellation de 348 satellites, dont 330 en orbite basse, destinée d'abord aux gouvernements et aux infrastructures critiques. L'accord d'exécution a été signé le 7 août 2026 ; les premiers services sont attendus **à partir de 2029**, avec 22 vols d'Ariane 6[^c12-esa-iris]. En attendant, l'Union met en commun des satellites nationaux existants dans un service nommé GOVSATCOM, ouvert depuis janvier 2026.

IRIS² sera bien plus petite que Starlink, et ce n'est pas un échec : elle n'a pas le même but. Un service de souveraineté doit garantir un minimum à des usagers prioritaires, y compris un jour où le leader refuse. Le juger au nombre d'abonnés serait se tromper de mesure.

## 12.5 La prochaine bataille : le téléphone relié au satellite

Le **direct-to-device** relie un téléphone ordinaire à un satellite, sans antenne spéciale. Il a besoin de **fréquences**, une ressource limitée que les États attribuent. En Europe, les droits sur la bande de 2 GHz expirent en mai 2027. La Commission propose d'en réserver une partie à un usage gouvernemental confié à un opérateur européen[^c12-ec-mss]. Deutsche Telekom, Orange, Telefónica et Vodafone étudient une candidature commune[^c12-numerama-d2d]. Celui qui obtient les fréquences occupera la place pour une quinzaine d'années.

## 12.6 La position et l'heure

On oublie que les satellites donnent aussi l'**heure**. Les réseaux électriques, les antennes mobiles et les places boursières s'y synchronisent. Le système américain GPS a des équivalents, le russe GLONASS, le chinois BeiDou et l'européen **Galileo**, qui appartient à des autorités civiles et offre un signal authentifié : le récepteur peut vérifier que le message vient bien du satellite. C'est l'une des réussites de souveraineté les plus nettes de l'Europe. Elle a demandé vingt ans, et les téléphones l'utilisent sans que personne le sache. Le brouillage du signal, lui, reste quotidien autour de la Baltique et de la mer Noire, quel que soit le système.

> **À retenir.** Starlink a sauvé les communications ukrainiennes, puis les a bridées pendant une dizaine de jours au nom d'un contrat. Un service piloté par logiciel se coupe finement, par usage, par zone, par client. IRIS² vise une garantie minimale à partir de 2029. Galileo prouve qu'une souveraineté européenne est possible quand on y met vingt ans.

[^c12-novaya-starlink]: [Novaya Gazeta Europe, sur la perte des terminaux Starlink russes, 5 février 2026](https://novayagazeta.eu/en/articles/2026/02/05/starlink-outage-leaves-russian-military-without-satellite-internet-access-within-ukraines-borders-en-news).
[^c12-next-starlink]: [Next, « L'Ukraine accuse Starlink d'avoir restreint l'accès à Internet de ses forces militaires », octobre 2026](https://next.ink/261713/lukraine-accuse-starlink-davoir-restreint-lacces-a-internet-de-ses-forces-militaires/).
[^c12-numerama-wsj]: [Numerama, « Starlink bridé en Ukraine : le gouvernement américain jette Elon Musk sous le bus », octobre 2026](https://www.numerama.com/politique/2357911-starlink-bride-en-ukraine-le-gouvernement-americain-jette-elon-musk-sous-le-bus.html).
[^c12-bd-iceye]: [Breaking Defense, sur la lettre d'intention entre Kyiv, ICEYE et Nokia, octobre 2026](https://breakingdefense.com/2026/10/kyiv-eyes-purchase-of-planned-iceye-nokia-sovereign-communication-sats/).
[^c12-bd-starshield]: [Breaking Defense, sur le ralentissement des terminaux Starshield ukrainiens, décembre 2026](https://breakingdefense.com/2026/12/spacex-admits-to-slowing-ukrainian-starshield-speeds-citing-contract-violations/).
[^c12-esa-iris]: [Agence spatiale européenne, sur l'accord de mise en œuvre d'IRIS², 2026](https://www.esa.int/articles/iris2-reinforced-and-accelerated-as-implementation-advances).
[^c12-ec-mss]: [Commission européenne, proposition sur les services mobiles par satellite, 27 mai 2026](https://digital-strategy.ec.europa.eu/fr/news/commission-proposes-new-authorisation-mobile-satellite-services-eus-resilience-and-competitiveness).
[^c12-numerama-d2d]: [Numerama, sur l'alliance des opérateurs européens face à Starlink, octobre 2026](https://www.numerama.com/tech/2356627-face-a-starlink-orange-et-les-geants-europeens-sallient-pour-connecter-nos-smartphones-par-satellite.html).

---
