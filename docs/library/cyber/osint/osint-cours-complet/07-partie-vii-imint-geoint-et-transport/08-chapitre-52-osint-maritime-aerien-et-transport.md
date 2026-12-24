---
title: Chapitre 52 — OSINT maritime, aérien et transport
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VII — IMINT, GEOINT et transport
  - index.md
---

## 52.1 Le transport comme terrain OSINT

Le **transport** (maritime, aérien, terrestre) est un terrain OSINT spécifique avec ses propres sources, outils et méthodes. Il intéresse :

- **Sanctions** : suivre les navires contournant les embargos.
- **Criminalité organisée** : trafics maritimes.
- **Journalisme** : enquêtes sur trafics, asset tracking.
- **Investigation corporate** : flotte d'une société.
- **Conflits** : mouvements d'armement.

## 52.2 Maritime — AIS et MarineTraffic

**AIS** (Automatic Identification System). Obligatoire pour les navires de 300 de jauge brute et plus en voyage international, et pour les navires à passagers. Émet position, vitesse, cap, identité.

![Carte du pas de Calais couverte de navires identifiés par AIS](../../../../assets/osint-cours-complet-ais-pas-de-calais.webp)

*Le pas de Calais vu par l’AIS. Un navire absent de la carte n’est pas forcément absent de la mer : beaucoup de petits bateaux n’émettent pas. Image : Pline, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AIS_Manche_Est.png), domaine public.*

**Sources publiques AIS.**

**Global Fishing Watch** (globalfishingwatch.org). Gratuit, conçu pour l'enquête : trajets, rencontres en mer, coupures d'AIS et détections radar de navires qui n'émettent pas.

**MarineTraffic** (marinetraffic.com). Le plus populaire. Couverture mondiale. Recherche par navire, port, route.

**VesselFinder** (vesselfinder.com). Alternative. Données historiques mieux gérées dans certaines versions.

**FleetMon**, **MyShipTracking**. Alternatives.

**Capacités.**

- Position actuelle d'un navire.
- Historique de positions (selon abonnement).
- Détails navire : propriétaire (souvent caché derrière sociétés écrans), pavillon, IMO, MMSI.
- Photos.
- Routes historiques.

## 52.3 Investigation navire

**Pivots maritime.**

**IMO Number.** Identifiant unique permanent (lié à la coque, pas au pavillon). Suivi cross-pavillons.

**MMSI.** Identifiant lié à la station radio.

**Pavillon.** Pays d'enregistrement. Pavillons de complaisance (Libéria, Panama, Marshall Islands, Saint-Vincent) signaux faibles.

**Propriétaire et opérateur.** Souvent différents. Souvent sociétés écrans.

**Cargaisons.** Bills of lading parfois publics, manifestes douaniers.

**Outils complémentaires.**

- **Equasis** (equasis.org) : portail multi-sources pour navires (registres, accidents, inspections).
- **Lloyd's List Intelligence** (payant).
- **S&P Global Maritime** (ex-IHS Markit, payant), qui attribue les numéros IMO.
- **Le numéro IMO** (7 chiffres) suit la **coque** toute sa vie. Le nom, le pavillon et le numéro MMSI changent : cherchez toujours par IMO.
- **Shipfinder**, **VesselTracker**.

## 52.4 Pavillons et registres

**Registres principaux.**

- **Pavillon traditionnels** : Royaume-Uni, France, Allemagne, Norvège.
- **Pavillons de complaisance** : Panama, Libéria, Marshall Islands.
- **Pavillons à risque** : pavillons utilisés pour contourner sanctions (Iran, Russie, Corée du Nord récemment via diverses juridictions).

## 52.5 Sanctions maritimes et dark fleet

Depuis 2022, une **dark fleet** russe et iranienne s'est développée pour contourner les sanctions : navires vieillissants, pavillons opaques, transferts de cargaison en mer, AIS éteint.

**Investigations OSINT majeures 2022-2026.**

- Suivi des pétroliers russes contournant le price cap.
- Documentation des ship-to-ship transferts.
- Identification des opérateurs réels via sociétés écrans.

**L'AIS ment, et il faut le vérifier.** Une étude de SkyTruth a repéré 245 pétroliers qui ont falsifié leur position entre janvier 2025 et mars 2026.[^aisfaux] Signaux à chercher :

- trajectoire géométrique ou immobile au mètre près pendant des jours ;
- vitesse impossible entre deux points ;
- tirant d'eau qui change alors que le navire n'a touché aucun port ;
- absence du navire sur une image Sentinel prise à l'heure et au lieu déclarés.

**Ne pas conclure trop vite** : une zone de brouillage GPS (mer Noire, golfe Persique, Baltique) déplace aussi des navires honnêtes.

**Outils spécialisés.**

- **Tankertrackers.com** : focus pétrolier, images satellites à l'appui.
- **Lloyd's List Intelligence**.
- **Windward AI** (CTI maritime).
- **Pole Star** (sanctions screening maritime).

## 52.6 Aérien — ADS-B

**ADS-B** (Automatic Dependent Surveillance-Broadcast). Système d'identification aérienne. Émet position, vitesse, altitude, identité.

![Fenêtre listant des avions reçus : indicatif, altitude, vitesse, cap, position](../../../../assets/osint-cours-complet-adsb-reception.webp)

*Des signaux ADS-B reçus avec une simple clé USB radio : code de l’avion, vol, altitude, vitesse, position. Rien n’est chiffré. Certaines lignes n’ont pas de position. Image : Wtshymanski, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Adscapture.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Sources publiques ADS-B.**

**Flightradar24** (flightradar24.com). Populaire, freemium. Masque les avions dont le propriétaire l'a demandé (programme américain LADD) et beaucoup d'appareils militaires.

**ADS-B Exchange** (adsbexchange.com). **Référence OSINT** : ne filtre pas les aéronefs, y compris militaires quand ils émettent. Racheté par la société JETNET en 2023 ; **airplanes.live** et **adsb.lol** en sont des équivalents communautaires.[^adsb] **OpenSky Network** ouvre ses archives à la recherche.

**FlightAware**, **Plane Finder**, **AirNav Radar** (ex-RadarBox). Alternatives.

**GPSJam** : carte quotidienne du brouillage GPS, déduite des avions. À consulter avant d'interpréter une trajectoire étrange.

## 52.7 Investigation avion

**Pivots aérien.**

**Immatriculation.** Format pays-spécifique (F- France, N- US, D- Allemagne, G- UK). Identifiable visuellement.

**Code ICAO 24 bits.** Identifiant technique de l'appareil, stable tant qu'il ne change pas d'immatriculation. Aux États-Unis, le programme PIA permet à un propriétaire d'utiliser un code temporaire.

**Tail number / registration.** Plaque sur l'aéronef.

**Outils complémentaires.**

- **planespotters.net** : photos d'aéronefs identifiés.
- **JetPhotos** : community photos.
- **Aviation Safety Network**.
- Registres nationaux : FAA (US), CAA (UK), DGAC (FR).

## 52.8 Cas d'usage aérien

**Jets privés et oligarques.** Investigation des déplacements de personnalités via leurs jets privés. Le compte @ElonJet, suspendu sur X en 2022, a montré que la donnée est publique mais que la publier en direct peut exposer une personne : préférez un délai.

**Vols de renseignement / militaires.** Suivi des avions de reconnaissance OTAN, US, Russie via ADS-B Exchange.

**Itinéraires diplomatiques.** Déplacements d'avions gouvernementaux.

**Compagnies de fret.** Suivi de livraisons d'armement par avion-cargo.

## 52.9 Terrestre — trains, camions, véhicules

Le terrestre est plus opaque que maritime et aérien (pas d'équivalent AIS / ADS-B mondial).

**Trains.**

- **Live Trains** sites par pays (Signal Eco ou Carto Tchoo en France, Realtime Trains et OpenTrainTimes au Royaume-Uni).
- Information opérateurs.
- Twitter / X des enthousiastes ferroviaires (rail community publie observations).

**Camions et fret.**

- Bases de lettres de transport (**ImportYeti**, gratuit pour les importations maritimes américaines ; Panjiva, ImportGenius, payants).
- Avis de marchés publics et appels d'offres de transport.
- Caméras autoroute publiques (Sytadin pour Paris).

**Véhicules.**

- Webcams publiques, touristiques ou routières. Une caméra mal protégée n'est pas une caméra publique : y accéder est une intrusion.
- Photos de capture (parking, accidents, événements publics).
- Plaques d'immatriculation : recherche limitée légalement (variable par pays — en France, recherche directe interdite hors LEA).

## 52.10 Cas d'usage transport

**Sanctions.** Suivi du contournement (tankers, fret).

**Criminalité organisée.** Trafics de stupéfiants (maritime, aérien notamment Caraïbes / Méditerranée).

**Conflits armés.** Mouvements d'armement.

**Enquête sur déplacements personnels (avec déontologie).** Limité par RGPD.

**Investigation corporate.** Flotte de transport d'une société (logistique, supply chain).

## 52.11 Synthèse — boîte à outils transport

| Domaine | Outil principal | Niveau accès |
|---|---|---|
| Maritime | MarineTraffic + Global Fishing Watch + Sentinel-1 | Freemium, puis gratuit |
| Maritime forensic | Equasis + Lloyd's List | Mixte |
| Aérien standard | Flightradar24 | Freemium |
| Aérien militaire / non-filtré | ADS-B Exchange, airplanes.live | Gratuit |
| Photos aéronefs | planespotters.net | Gratuit |
| Terrestre | Live Trains, Twitter/X observers | Gratuit |
| Plaques | Limité, juridiction-dépendant | Souvent restreint |

Pour les enquêtes avancées (sanctions maritimes complexes, traffic flow analysis), partenariat avec acteurs spécialisés (Windward, Tankertrackers) ou agence (Lloyd's, IHS Markit).

[^aisfaux]: The Maritime Executive, [Study: One-Third of AIS Transmissions From Tankers Are False](https://maritime-executive.com/article/study-one-third-of-ais-transmissions-from-tankers-are-false), 2026 ; OCCRP, [How a shadow fleet of tankers faked their location](https://www.occrp.org/en/investigation/how-a-shadow-fleet-of-tankers-faked-their-location-and-moved-sanctioned-oil-for-iran-russia-and-venezuela).
[^adsb]: GIJN, [Tip sheet: how to track airplanes](https://gijn.org/tip-sheet-how-to-track-airplanes/).

-----
