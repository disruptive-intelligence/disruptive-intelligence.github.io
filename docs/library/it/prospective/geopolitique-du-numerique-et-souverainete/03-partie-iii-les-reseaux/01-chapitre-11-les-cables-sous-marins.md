---
title: Chapitre 11 — Les câbles sous-marins
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie III — Les réseaux
  - index.md
---

## 11.1 Internet passe sous l'eau

On imagine les communications mondiales dans le ciel. Plus de 95 % du trafic entre continents emprunte en réalité des **câbles sous-marins** : des fibres de verre de l'épaisseur d'un cheveu, où l'information circule sous forme de lumière, protégées par une gaine guère plus grosse qu'un tuyau d'arrosage en eau profonde. Un seul câble récent transporte davantage que toutes les constellations de satellites réunies.

On compte 607 systèmes en service dans le monde, et plus de 22 milliards de dollars de projets pour la période 2026-2029[^c11-comsoc]. Chaque câble touche terre dans une **station d'atterrissement**, un bâtiment discret près d'une plage, d'où il rejoint les réseaux terrestres. Comme les côtes favorables sont rares, plusieurs câbles arrivent souvent au même endroit. C'est une concentration, donc un point faible.

## 11.2 Qui les possède

Jusqu'aux années 2010, un câble appartenait à un **consortium** d'opérateurs téléphoniques qui se partageaient le coût et la capacité. Puis Google, Meta, Microsoft et Amazon ont eu besoin de transporter plus de données entre leurs centres que tous les opérateurs réunis. Ils se sont mis à acheter, à cofinancer, puis à poser leurs propres câbles. Ils **utilisent aujourd'hui environ 75 % de la capacité internationale**, presque rien en 2010, et participent à plus des deux tiers des projets[^c11-comsoc].

Le changement est profond. Une entreprise privée choisit désormais les routes, les points d'arrivée et les pays desservis, selon les besoins de ses centres de données. Une région qui ne l'intéresse pas attendra.

## 11.3 Qui les fabrique et qui les répare

Quatre entreprises savent fabriquer et poser un câble transocéanique de bout en bout : **SubCom** (États-Unis), **Alcatel Submarine Networks** (France), **NEC** (Japon) et **HMN Tech** (Chine, anciennement Huawei Marine). L'État français a racheté 80 % d'Alcatel Submarine Networks à Nokia en novembre 2024, pour environ 100 millions d'euros[^c11-ape-asn]. Rapporté à l'importance de l'entreprise, le montant donne une idée de ce que peut coûter une mesure de souveraineté bien choisie.

![Navire câblier bleu et jaune à quai dans un port](../../../../assets/geopolitique-du-numerique-et-souverainete-11-navire-asn.webp){ width="620" }

*Un navire câblier d'Alcatel Submarine Networks à quai à Keelung, à Taïwan. Crédit : 玄史生, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lodbrog_Shipped_in_Keelung_Port_20131227.jpg), CC BY-SA 3.0, recadrée.*

Les États-Unis ont fait de ce marché un terrain de rivalité. Washington a pesé pour écarter HMN Tech de plusieurs grands projets, dont le câble qui relie Singapour à la France[^c11-reuters-cables]. Depuis novembre 2025, le régulateur américain des télécommunications (FCC) présume le refus pour tout nouveau câble atterrissant dans un pays « adversaire », et les équipements des fabricants inscrits sur sa liste noire sont exclus[^c11-fcc-cables]. Deux réseaux mondiaux commencent à se dessiner, avec des routes qui s'évitent.

## 11.4 Accident ou sabotage ?

Un câble casse souvent : environ **200 pannes par an** dans le monde, un chiffre stable depuis 2013. Environ 86 % viennent de la pêche ou des ancres, 7 % de phénomènes géologiques[^c11-subtel-stats]. Presque personne ne s'en aperçoit, parce que le trafic passe par un autre câble pendant qu'un navire répare. La réparation prend de deux à huit semaines en général.

![Image satellite du détroit d'Ormuz](../../../../assets/geopolitique-du-numerique-et-souverainete-11-ormuz.webp){ width="620" }

*Le détroit d'Ormuz, entre l'Iran et la péninsule de Musandam : un passage obligé pour les navires comme pour les câbles. Crédit : MODIS Land Rapid Response Team, NASA GSFC, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Strait_of_Hormuz_and_Musandam_Peninsula_%28MODIS_2018-12-10%29.jpg), domaine public.*

Ce bruit de fond complique la lecture des événements. Depuis 2023, des câbles ont été abîmés à plusieurs reprises en mer Baltique, souvent par l'ancre traînée d'un navire de commerce lié à des intérêts russes ou chinois. Le 31 décembre 2025, la Finlande a saisi le navire *Fitburg* ; elle l'a laissé repartir le 12 janvier. Les enquêtes butent toutes sur le même point : prouver qu'une ancre a été lâchée exprès. **Un sabotage qui ressemble à un accident vaut mieux, pour son auteur, qu'un sabotage réussi.** On appelle cela le *déni plausible*.

La menace peut aussi être dite à voix haute. En octobre 2026, Mohsen Rezaei, secrétaire du Conseil suprême de sécurité nationale iranien, a prévenu à la télévision d'État iranienne que des câbles « seraient détruits » si les combats reprenaient avec les États-Unis[^c11-numerama-iran]. Des navires liés à l'Iran ont été suivis tournant au-dessus de câbles, près du détroit d'Ormuz[^c11-ars-cables].

![Zones de passage des câbles où le risque se concentre](../../../../assets/geopolitique-du-numerique-et-souverainete-cables.svg){ width="820" }

## 11.5 Ce que fait l'Europe

Le plan d'action européen de février 2025 repose sur quatre verbes : prévenir, détecter, réparer, dissuader. Il finance des centres de surveillance régionaux, les deux premiers en Baltique et en Méditerranée, et 40 millions d'euros pour la capacité de réparation[^c11-ec-cables]. Ce dernier point est le plus concret. Il existe une soixantaine de navires câbliers dans le monde, beaucoup sont vieux, et le premier risque d'une crise serait de **ne pas pouvoir réparer assez vite**.

## 11.6 Ce qu'une organisation peut vérifier

Une entreprise ne choisit pas ses câbles. Elle peut poser une question à son opérateur : *nos deux liaisons « redondantes » passent-elles par deux chemins physiques différents ?* La réponse surprend souvent. Deux contrats, deux opérateurs, deux factures, et une seule tranchée au bord de la même route. Le cours [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md) explique comment vérifier une redondance.

> **À retenir.** Les câbles portent l'essentiel du trafic mondial, et les géants du web en utilisent les trois quarts. Quatre industriels savent les construire, dont un que l'État français a racheté. Les pannes sont banales, ce qui rend le sabotage difficile à prouver. La capacité de réparation compte autant que la surveillance.

[^c11-comsoc]: [IEEE ComSoc Technology Blog, sur la part des géants du web dans les câbles sous-marins, 1er juin 2026](https://techblog.comsoc.org/2026/06/01/hyperscalers-dominance-of-subsea-cable-capacity-to-increase-in-the-ai-era/).
[^c11-ape-asn]: [Le Monde informatique, « L'État a finalisé le rachat d'Alcatel Submarine Networks », 12 novembre 2024](https://www.lemondeinformatique.fr/it-direction/2024-11-12-l-etat-a-finalise-le-rachat-d-alcatel-submarine-networks).
[^c11-reuters-cables]: [Light Reading, d'après une enquête de Reuters, sur le câble SeaMeWe-6, 2023](https://www.lightreading.com/cable-technology/us-hardball-drove-chinese-vendor-from-huge-cable-project-reports).
[^c11-fcc-cables]: [Federal Register, règles de la FCC sur les câbles sous-marins, 27 octobre 2025](https://www.federalregister.gov/documents/2025/10/27/2025-19658/review-of-submarine-cable-landing-license-rules-and-procedures-to-assess-evolving-national-security).
[^c11-subtel-stats]: [Submarine Networks, statistiques sur les pannes et réparations de câbles](https://www.submarinenetworks.com/en/nv/insights/statistics-on-subsea-cable-fault-and-repair).
[^c11-numerama-iran]: [Numerama, sur les menaces iraniennes contre les câbles sous-marins, octobre 2026](https://www.numerama.com/tech/2351147-lescalade-suivante-au-detroit-dormuz-la-destruction-des-cables-internet-sous-marins-par-liran.html).
[^c11-ars-cables]: [Ars Technica, sur les navires stationnant près des câbles, novembre 2026](https://arstechnica.com/gadgets/2026/11/ships-loiter-near-subsea-cables-amid-irans-warnings-to-trump/).
[^c11-ec-cables]: [Commission européenne, premiers centres régionaux et appel sur la réparation des câbles, 23 juin 2026](https://digital-strategy.ec.europa.eu/fr/news/commission-funds-first-regional-cable-hubs-and-launches-eu40-million-call-cable-repair-capacity).

---
