---
title: Chapitre 50 — OSINT spatial et imagerie satellite
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VII — IMINT, GEOINT et transport
  - index.md
---

## 50.1 L'imagerie satellite en sources ouvertes

L'**imagerie satellite** était historiquement réservée aux services d'État. Depuis Google Earth (2005) et la démocratisation des satellites commerciaux, elle est devenue accessible aux investigateurs OSINT.

En 2026, l'imagerie satellite OSINT est mature pour : suivi de chantiers, surveillance de sites industriels, documentation de conflits, agriculture, environnement.

## 50.2 Google Earth Pro

**Google Earth Pro** (gratuit depuis 2015). Mine standard.

**Forces.**

- Imagerie haute résolution mondiale (variable par zone).
- Historique d'images (slider temporel).
- Mesure de distances, surfaces.
- Annotations, KML.
- Visualisation 3D (Google Earth).

**Limites.**

- Fréquence de mise à jour variable.
- Source Google (couverture inégale).
- Pas d'images très récentes en général (latence semaines / mois).

## 50.3 Sentinel Hub (Copernicus)

Le programme européen **Copernicus** diffuse gratuitement les images **Sentinel** par le **Copernicus Browser** (dataspace.copernicus.eu), avec un compte gratuit. EO Browser, longtemps recommandé, a fermé le 20 mars 2026.

**Sentinel-2.** Résolution 10 m. Outre les couleurs naturelles, les bandes infrarouges révèlent incendies, terres retournées et végétation coupée. **Mises à jour très fréquentes (5 jours)** sur l'ensemble de la planète. Idéal pour surveillance continue.

**Sentinel-1.** Imagerie radar (SAR). Voit la nuit et à travers les nuages. Un navire en acier y brille : c'est le moyen gratuit de retrouver un bateau qui a coupé son AIS. Sentinel-1D, dont les données sont ouvertes depuis avril 2026, a rétabli la fréquence de passage à deux satellites.[^s1d]

**Avantages.** Gratuit, mises à jour rapides, scriptable.

**Limites.** 10m de résolution : on voit les bâtiments, pas les personnes ou véhicules individuels.

## 50.4 Planet Labs

**Planet Labs** opère une constellation de **petits satellites** offrant imagerie quotidienne mondiale à résolution ~3-5m.

**Tarification.** Très chère pour usage commercial. Programmes éducationnels et research accessibles à conditions.

**Cas d'usage.** Suivi quasi-quotidien d'un site.

**Limite apparue en 2026.** À la demande du gouvernement américain, Planet retient depuis avril ses images de l'Iran et d'une partie du Moyen-Orient, avec effet rétroactif au 9 mars. La restriction était toujours en vigueur fin novembre.[^planet-2] **Conséquence** : un fournisseur commercial peut fermer une zone du jour au lendemain. Prévoyez une seconde source (Sentinel, fournisseurs non américains) et téléchargez tôt.

## 50.5 Maxar Technologies

**Vantor** (nom de la branche imagerie de Maxar depuis octobre 2025). Imagerie **très haute résolution** (30 cm). L'un des principaux fournisseurs de Google Earth.

**Limites.** Accès commercial très cher, et soumis aux mêmes demandes du gouvernement américain. Certaines images disponibles via partenaires (services presse, ONG).

## 50.6 SkySat (Planet)

**SkySat** (Planet) : satellites haute résolution sur tasking.

## 50.7 Sources gratuites supplémentaires

**USGS Earth Explorer** : archive historique Landsat (libre).

**NASA Worldview** : imagerie quotidienne MODIS/VIIRS (basse résolution mais quotidien).

**NASA FIRMS** : points de chaleur presque en temps réel (incendies, frappes, torchères).

**Esri World Imagery Wayback** : anciennes versions du fond de carte satellite, pour comparer un site à des années d'écart.

**Umbra, Capella, ICEYE** : jeux de données radar ouverts, limités mais à très haute résolution.

**IGN, Remonter le temps** : photographies aériennes de la France depuis les années 1920. **Bhuvan** pour l'Inde.

## 50.8 Méthodes d'analyse satellite

**Comparaison temporelle.** Avant/après pour identifier changements.

**Pattern recognition.** Identifier types de bâtiments (industriel, militaire, agricole).

**Mesures.** Distances, surfaces, hauteurs (via ombres).

**Détection d'activité.** Véhicules présents, modifications de terrain.

## 50.9 Cas d'usage OSINT

**Vérification conflits.** Bellingcat utilise massivement Sentinel, Planet et l'imagerie commerciale pour confirmer mouvements de troupes en Ukraine.

**Surveillance industrielle.** Évolution d'un site (cas Iran nuclear : suivi sites enrichissement).

![Trois images satellite du même désert en 2016, 2018 et 2020 : des centrales solaires apparaissent](../../../../assets/osint-cours-complet-bhadla-sentinel2.webp)

*Suivre un chantier avec Sentinel-2 : les centrales solaires de Bhadla, en Inde, en 2016, 2018 et 2020. Trois images gratuites suffisent. Image : Solargis, données Copernicus Sentinel-2, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PV_power_plants_cluster_Bhadla_%28India%29_develpment_2016_2018_2020.png), réutilisation libre avec mention de l’auteur.*

**Documentation crimes de guerre.** Identification de bombardements, mouvements de population.

**Environnement.** Déforestation, pollutions, exploitations illégales.

**Investigation corporate.** Vérifier l'activité réelle d'un site industriel déclaré.

## 50.10 Limites OSINT satellite

**Résolution.** 10m Sentinel : pas de détails fins.

**Couverture nuageuse.** Limite l'optique (sauf SAR).

**Latence.** Mises à jour pas toujours en temps réel.

**Coût haute résolution.** Vantor / Planet hors de portée du budget OSINT individuel.

**Analyse expertise.** Lire une image satellite demande expertise.

[^s1d]: Copernicus Data Space Ecosystem, [ouverture des données Sentinel-1D](https://dataspace.copernicus.eu/node/3210), 17 avril 2026.
[^planet-2]: The Defense Post, [US Restricts Mideast Satellite Imagery](https://thedefensepost.com/2026/11/30/us-restricts-mideast-satellite-imagery/), 30 novembre 2026 ; Columbia Journalism Review, [Blind Spots](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), 2026.

-----
