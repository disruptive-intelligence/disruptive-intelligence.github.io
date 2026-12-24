---
title: Chapitre 49 — Chronolocation
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VII — IMINT, GEOINT et transport
  - index.md
---

## 49.1 Quand l'image a-t-elle été prise ?

La **chronolocation** (datation par analyse) consiste à déterminer **quand** une image a été prise, à partir des éléments visuels.

Cas d'usage :

- Vérifier qu'une « photo récente » n'est pas un recyclage d'image ancienne.
- Établir une timeline d'événements.
- Détecter des incohérences (image « prise à 14h » avec ombres impossibles à cette heure).

## 49.2 Indices temporels macro

**Saison.** Végétation (arbres feuillus en hiver), vêtements (manteaux, courts), météo apparente.

**Climat saisonnier régional.** Neige à Marseille en juillet = très suspect.

**Événements visibles.** Décorations Noël, drapeaux d'événement, affiches campagnes électorales.

**Année / décennie.** Technologies visibles (modèle de téléphone, de voiture), modes vestimentaires.

## 49.3 Indices temporels micro

**Heure du jour.** Lumière (matin doré, midi vertical, après-midi déclinant).

**Ombres.** Direction et longueur. Méthode shadow analysis.

## 49.4 Shadow analysis (analyse des ombres)

L'**analyse des ombres** est la technique la plus précise pour dater une photo en sources ouvertes.

**Principe.** À latitude/longitude/jour donnés, le soleil est à un endroit précis du ciel à chaque instant. Les ombres pointent dans une direction précise et ont une longueur précise.

**Inversion.** Si le lieu est connu, la **direction** de l'ombre donne l'heure, et le rapport entre hauteur et **longueur** donne la hauteur du soleil, donc la période de l'année.

**L'ambiguïté à toujours écrire.** Le soleil passe à la même hauteur deux fois par an, de part et d'autre du solstice de juin : le 21 avril et le 21 août se ressemblent. Une ombre seule donne donc **deux dates**. La végétation, la météo ou un chantier départagent.

![Trois angles du soleil au-dessus d’une maison : solstice d’hiver, équinoxe, solstice d’été](../../../../assets/osint-cours-complet-hauteur-soleil.webp)

*À midi, au même endroit, le soleil passe de bas en hiver à haut en été. La ligne de l’équinoxe sert deux fois, en mars et en septembre : c’est l’ambiguïté. Image : Hartz, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Solar_altitude.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Outils.**

**SunCalc.org**. Version la plus complète : position du soleil, direction et **longueur** des ombres pour un objet de hauteur donnée.

**SunCalc.net** : la version d'origine, plus simple (direction du soleil seulement).

**ShadowMap** (shadowmap.org) : visualisation 3D des ombres en temps réel.

**The Photographer's Ephemeris (TPE)** : prévue pour les photographes, utile en relief grâce à la prise en compte de l'horizon.

## 49.5 Méthodologie shadow analysis

1. **Localisation confirmée** (par GEOINT, Ch.48).
2. Mesurer **direction des ombres** sur la photo (angle par rapport à un repère cardinal connu).
3. Mesurer **longueur des ombres** par rapport à hauteur d'objets connus.
4. Sur SunCalc, **chercher** la date et l'heure correspondantes.
5. Vérifier **cohérence saisonnière** avec autres indices.
6. Trianguler.

## 49.6 Météo historique

**Cross-check météo.** Si la photo montre temps couvert / neigeux / pluvieux, vérifier la météo historique du lieu à la date supposée.

**Outils.**

- **Open-Meteo** et **Meteostat** : archives horaires gratuites, par coordonnées.
- **Infoclimat** et **Météo-France** (données publiques ouvertes) pour la France.
- **Time and Date**, **Weather Underground** : relevés de stations, commodes pour une vérification rapide.

**Cas d'usage.** Une photo « prise à Paris le 15 juillet 2024 » montrant neige est immédiatement suspecte.

## 49.7 Métadonnées temporelles

EXIF si présent (Ch.29). Date de création du fichier.

**Limite.** Falsifiable. Ne pas se fier seul à l'EXIF.

## 49.8 Datation par technologies visibles

**Téléphones.** iPhone 15 Pro = post-septembre 2023. Galaxy S24 = post-janvier 2024.

**Logos d'entreprises.** Logo Twitter (avant juillet 2023) vs X (après) = chronolocation possible.

**Modes vestimentaires.** Plus subtil mais possible.

**Voitures.** Modèle visible permet borne « pas avant ».

## 49.9 Saisonalité végétale

**Indices.**

- Feuilles présentes / absentes / colorées.
- Floraisons spécifiques (cerisiers japonais en avril).
- Couleurs automnales.

## 49.10 Workflow chronolocation

1. Localisation confirmée.
2. Hypothèse saison / année par indices macro.
3. Shadow analysis si ombres visibles.
4. Cross-check météo si conditions visibles.
5. Validation par technologies / modes.
6. Synthèse : « photo prise entre le X et le Y avec confiance Z ».

> **MIRAGE — Épisode 12 : GEOINT et chronolocation**
>
> L'analyste examine une photo publiée par Delaunay sur LinkedIn (publication publique) en mai 2025 : « vue depuis la terrasse de la maison de famille ». Pas de géolocalisation EXIF (LinkedIn strippe).
>
> **Lecture.** Photo paysage, terrasse avec table en pierre, vue ouverte sur paysage rural méditerranéen : collines, oliviers, vignes au loin, cyprès. Architecture du muret : pierre sèche typique du sud de la France.
>
> **Hypothèse géographique.** Sud de la France, probablement Provence (cyprès + oliviers + pierre sèche caractéristiques).
>
> **Triangulation.** Pas de monument distinctif visible. Mais sur l'arrière-plan, une église rurale isolée avec un clocher carré.
>
> **Recherche.** Google Maps / Street View dans le triangle Provence (Drôme, Vaucluse, Bouches-du-Rhône, Var, Alpes-de-Haute-Provence). Recherche d'églises rurales isolées avec clocher carré.
>
> **Croisement avec les registres.** Une recherche de mandats au nom de Delaunay (nom + mois et année de naissance) fait apparaître une SCI « La Provence Familiale », dont le siège est à Goult (Vaucluse). Le cadastre en ligne donne les parcelles, **pas** leur propriétaire. Mais la DGFiP publie en données ouvertes le fichier des parcelles détenues par des **personnes morales** : la SCI y figure, avec une parcelle bâtie à Goult.
>
> **Vérification croisée.** Google Earth sur la parcelle Goult : terrasse correspond au cadrage de la photo LinkedIn. Église rurale à 1.2 km au sud-est, clocher carré identique à l'arrière-plan. **Géolocalisation confirmée** : maison de Delaunay à Goult, Vaucluse.
>
> **Chronolocation.** Publication en mai 2025, prise de vue peut-être antérieure. Les ombres sont courtes et pointent vers le nord-ouest : le soleil est au sud-est, donc avant midi solaire (vers 13 h 40, heure légale, à Goult). SunCalc.org donne environ 12 h à 12 h 45. La hauteur du soleil laisse deux fenêtres, d'avril à début mai ou d'août à septembre. Le feuillage vert tendre des vignes retient la première. L'olivier, toujours vert, ne renseigne pas.
>
> **Synthèse.** Mas à Goult, propriété d'une SCI dont Delaunay est cogérant avec son épouse. La répartition des parts se lit dans les statuts déposés. Estimation : 1,8 M€, d'après les ventes comparables publiées dans DVF (fourchette 1,5 à 2,1 M€). Le crédit éventuel est inconnu.
>
> **Cotation.** Lieu : établi (fichier DGFiP et statuts A1, comparaison visuelle vérifiable). Date de prise de vue : hypothèse, crédibilité 3. L'adresse exacte reste dans l'annexe confidentielle, pas dans le corps du rapport.

-----
