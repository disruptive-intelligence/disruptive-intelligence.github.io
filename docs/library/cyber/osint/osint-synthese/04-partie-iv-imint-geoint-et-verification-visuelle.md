---
title: Partie IV — IMINT, GEOINT et vérification visuelle
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

---


## Chapitre 13 — IMINT : analyse d'images et recherche inversée

**Recherche inversée.** Google Lens, Yandex (visages, Europe de l'Est), TinEye (tri par date), Bing. Cherchez la **plus ancienne** occurrence. L'image part chez le moteur : jamais une photo confidentielle.

**Métadonnées EXIF.** GPS, appareil, date, avec ExifTool. Les réseaux sociaux les retirent, un envoi par e-mail ou « en tant que document » les garde souvent. Elles se modifient en une commande.

L'**analyse sans EXIF** (le cas le plus fréquent) : indices visuels systématiques — enseignes (langue, marque), plaques d'immatriculation (format), végétation (espèces → climat), architecture (style → culture), signalétique routière (panneaux → pays), uniformes, conditions météo. Chaque indice est un pivot de géolocalisation.

**Vérifier l'authenticité.**

- **Première occurrence** : une image antérieure à l'événement est un recyclage. C'est le test le plus utile.
- **Provenance** : manifeste C2PA, filigrane SynthID. Leur absence ne prouve rien.
- **Ombres et reflets** : directions cohérentes entre elles ?
- **ELA** : montre des différences de compression. Beaucoup de fausses alertes, donc une piste, jamais une preuve.

**Limites :** la recherche inversée ne fonctionne que si l'image (ou une version proche) est indexée — une photo originale non publiée ne donnera aucun résultat. L'ELA a des limites (les compressions multiples JPEG créent des artefacts qui ressemblent à des modifications). L'analyse des ombres nécessite des ombres visibles et un sol plat. **La convergence de plusieurs indices est toujours plus fiable qu'un seul test technique.**

---


## Chapitre 14 — Contenus AI-generated et deepfakes

méthodologie de vérification

*Ce chapitre est méthodologique. Les outils de détection vieillissent vite et ne sont jamais fiables seuls. La discipline de vérification, elle, reste.*

### 14.1 Le principe fondamental

**Absence de preuve de manipulation ≠ authenticité.** Un outil de détection qui dit « probablement authentique » ne PROUVE PAS l'authenticité. Un outil qui dit « probablement AI-generated » donne un indice, pas une certitude. **Un seul indice technique ne suffit jamais** — la vérification repose sur la convergence de multiples indicateurs indépendants.

### 14.2 Images synthétiques

**Signaux visuels**, de moins en moins fiables : mains, texte illisible, objets impossibles, symétrie des visages. L'absence d'EXIF ne dit rien, les réseaux les suppriment.

**L'ordre qui marche.**

1. Retrouver l'original ou une occurrence antérieure.
2. Chercher un marquage : **SynthID Detector**, public depuis octobre 2026, couvre aussi des images d'OpenAI ;[^synthid] C2PA.
3. Lire les métadonnées.
4. Vérifier le lieu et la date.
5. Chercher d'autres prises de vue du même moment.
6. En dernier, un détecteur (Hive, AI or Not). Hors laboratoire, beaucoup font à peine mieux que le hasard.[^detecteurs]

### 14.3 Deepfakes vidéo, audio et texte

- **Vidéo** : retrouver la séquence d'origine, même cadrage et autre discours. Ensuite contour du visage, éclairage, dents. Le clignement des yeux n'est plus un critère.
- **Audio** : souffle, accents, bruit de fond trop constant. Comparer avec un enregistrement authentique, et rappeler la personne par un canal connu.
- **Texte** : aucun détecteur n'est fiable. Vérifiez les faits, cherchez la première publication, repérez un reste de consigne.

### 14.4 Impact sur l'investigation

Un suspect peut publier de fausses preuves, une campagne peut en fabriquer. **Vérifiez l'authenticité avant d'analyser**, et écrivez comment.

**L'inverse existe aussi** : crier au deepfake devant une vidéo vraie (le « dividende du menteur »). « Non concluant » est une réponse acceptable.

**En France**, publier un hypertrucage d'une personne sans son accord, sans que ce soit évident ou signalé, est un délit (art. 226-8 ; 2 ans et 45 000 € en ligne).[^sren]

> **🎯 MIRAGE — Épisode 7 :** trois photos de Berthier en « soirée privée » : les originaux sont retrouvés sur Unsplash et Pexels, le visage a été ajouté. La vidéo d'« aveux » du 3 mars 2026 reprend une présentation de 2024 de la chaîne YouTube de TechnoVert, avec un autre discours. Fabrication presque certaine. Auteur inconnu.

[^synthid]: The Decoder, [Google says 180 billion images and videos now carry SynthID watermarks as detector goes public](https://the-decoder.com/google-says-180-billion-images-and-videos-now-carry-synthid-watermarks-as-detector-goes-public/), 2026.
[^detecteurs]: [Évaluation de détecteurs de deepfakes en conditions réelles](https://arxiv.org/abs/2507.21905), prépublication, 2025.
[^sren]: Ministère de la Justice, [circulaire sur la loi du 21 mai 2024 (SREN)](https://justice.gouv.fr/sites/default/files/2024-12/JUSD2434603C.pdf), décembre 2024.

---


## Chapitre 15 — GEOINT

géolocalisation, chronolocation et OSINT spatial

**Lire le lieu** (méthode Bellingcat).

- Enseignes et langue, plaques, panneaux et marquage au sol.
- Végétation, architecture, relief, poteaux électriques.
- Position du soleil.

**Vérifier.** Google Maps et Earth, Street View, Mapillary, KartaView, Copernicus Browser. Le lieu n'est établi que si plusieurs détails **fixes** concordent.

**IA.** Les grands modèles proposent de bonnes pistes, souvent à moins de 25 km pour les meilleurs, rarement le point exact.[^bcllm] GeoSpy, devenu Raven, est réservé aux forces de l'ordre.

**Lire l'heure.** L'ombre donne la hauteur et la direction du soleil : SunCalc ou ShadowMap pour un lieu donné. Il reste en général **deux dates possibles** dans l'année, à départager par la végétation ou la météo (Open-Meteo, Ogimet).

**Images satellite.** Sentinel-2 (gratuit, 10 m), Google Earth (historique), Planet et Vantor, ex-Maxar (payants). Depuis 2026, des fournisseurs retiennent leurs images d'une partie du Moyen-Orient.[^planet]

**Mer et air.**

- **Navires** : MarineTraffic, VesselFinder, Global Fishing Watch. La position AIS est déclarée par le navire, et souvent falsifiée par les pétroliers sous sanctions.[^aisfaux]
- **Avions** : ADS-B Exchange ne masque pas, Flightradar24 oui.[^adsb] Des allers-retours réguliers sont un indice, pas une preuve de qui est à bord.
- **Véhicules** : en France, le fichier des plaques n'est pas public. Les registres d'aéronefs, eux, se consultent.

**Limites :** la géolocalisation par indices visuels nécessite des indices visibles — une photo en intérieur sans fenêtre est quasi impossible à localiser. Google Street View ne couvre pas toutes les régions (Afrique subsaharienne, Asie centrale — couverture partielle). La chronolocation par ombres nécessite un sol plat et des ombres nettes. **Risque de sur-interprétation :** un panneau en arabe ne signifie pas « Syrie » — il peut être au Maroc, en Tunisie, en Jordanie, en Irak. La combinaison de multiples indices est la seule approche fiable.

[^bcllm]: Bellingcat, [Can LLMs Supercharge Geolocations?](https://www.bellingcat.com/resources/how-tos/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/), 22 octobre 2026.
[^planet]: The Defense Post, [US Restricts Mideast Satellite Imagery](https://thedefensepost.com/2026/11/30/us-restricts-mideast-satellite-imagery/), 30 novembre 2026 ; Columbia Journalism Review, [Blind Spots](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), 2026.
[^aisfaux]: The Maritime Executive, [Study: One-Third of AIS Transmissions From Tankers Are False](https://maritime-executive.com/article/study-one-third-of-ais-transmissions-from-tankers-are-false), 2026 ; OCCRP, [How a shadow fleet of tankers faked their location](https://www.occrp.org/en/investigation/how-a-shadow-fleet-of-tankers-faked-their-location-and-moved-sanctioned-oil-for-iran-russia-and-venezuela).
[^adsb]: GIJN, [Tip sheet: how to track airplanes](https://gijn.org/tip-sheet-how-to-track-airplanes/).

---
