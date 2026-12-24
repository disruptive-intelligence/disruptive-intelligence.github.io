---
title: Chapitre 54 — Signaux faibles de manipulation
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VIII — Vérification, deepfakes et provenance
  - index.md
---

## 54.1 Des défauts qui s'effacent

Au-delà des outils techniques, l'analyste expérimenté apprend à reconnaître les **signaux faibles de manipulation** : petites incohérences laissées par les générateurs. **Lisez ce chapitre comme un historique autant que comme une méthode** : la plupart des défauts classiques (mains, dents, texte) ont disparu des meilleurs générateurs de 2026. En trouver un est utile. Ne pas en trouver ne dit rien.

Ces signaux ne sont pas définitifs (un faux haut de gamme peut être propre, une vraie photo peut avoir des artefacts), mais ils orientent.

## 54.2 Mains et doigts

**Le piège classique de 2022-2024.** Mains à 4 ou 6 doigts, doigts fusionnés, articulations impossibles. Les générateurs récents l'ont presque corrigé ; il subsiste dans les foules et les gestes complexes.

**Réflexe.** Toujours examiner les mains attentivement.

## 54.3 Yeux et regards

**Pupilles asymétriques.** StyleGAN classique laissait souvent un défaut (les deux pupilles légèrement différentes). Diffusion récente meilleur mais pas parfait.

**Reflets cornéens.** Dans la vraie vie, les deux yeux reflètent la même source de lumière. Sur faux, parfois reflets incohérents.

**Regard non-naturel.** Direction du regard légèrement vacillante.

## 54.4 Dents

**Dents fusionnées, asymétriques, nombre anormal.** Diffusion models ont du mal avec dents.

## 54.5 Oreilles

**Oreilles asymétriques** (toujours difficile pour modèles). Boucles d'oreille incohérentes.

## 54.6 Cheveux

**Contours flous.** Les cheveux se « fondent » dans l'arrière-plan de manière non naturelle.

**Mèches qui partent dans le vide.**

**Coupes irréalistes** (longueurs incohérentes des deux côtés).

## 54.7 Arrière-plan et contexte

**Arrière-plan flou anormalement.** Pas la bonne profondeur de champ.

**Objets dans l'arrière-plan déformés.** Bâtiments avec géométrie impossible, textes illisibles dans le décor.

**Cohérence physique.** Gravité, ombres, perspectives doivent être cohérents.

## 54.8 Ombres et reflets

**Ombres incohérentes.** Plusieurs ombres dans directions opposées. Ombre absente alors qu'attendue.

**Reflets incohérents.** Reflets de fenêtres / surfaces réfléchissantes ne correspondent pas.

## 54.9 Texte dans l'image

**Texte illisible ou défectueux.** Longtemps un signe sûr. Les générateurs de 2025-2026 écrivent désormais des affiches, des factures et des captures d'écran impeccables.

**Réflexe.** Zoomez sur tout texte visible, et vérifiez son **contenu** plutôt que sa netteté : l'enseigne existe-t-elle à cet endroit, la plaque a-t-elle le bon format, la langue est-elle la bonne ? Un texte lisible n'est **pas** un signe d'authenticité.

## 54.10 Compression et artefacts

**Compression locale anormale.** ELA peut révéler (Ch.47).

**Artefacts spécifiques par modèle.**

- StyleGAN : artefacts type damier dans les fonds.
- Diffusion : « over-smoothness » de certaines régions.

## 54.11 Signaux dans vidéos deepfake

**Boundary artifacts.** Le contour du visage swappé peut « tremble » ou ne pas parfaitement coller à la tête originale.

**Cohérence temporelle.** Les détails (mèches, lumière sur la peau) peuvent fluctuer d'une frame à l'autre.

**Synchronisation labiale.** Pas parfaite (lèvres et son décalés).

**Signaux physiologiques.** Des travaux cherchaient le pouls dans la couleur de la peau. En 2025, une équipe allemande a montré que des deepfakes récents reproduisent le rythme cardiaque de la vidéo source : ce signal n'est plus discriminant.

## 54.12 Signaux dans voix synthétiques

**Respiration absente** ou artificielle.

**Bruit de fond constant** (signature de génération).

**Intonations plates** sur certains mots.

**Pauses inhabituelles** ou absentes.

**Sons de bouche manquants** (clics, claquements de langue).

## 54.13 Signaux dans texte IA

**Tournures favorites des LLMs.**

- « Il est important de noter que… ».
- « Cependant, il est essentiel de… ».
- Listes à puces excessives.
- Conclusions auto-générées (« En conclusion, … »).
- Structure tripartite systématique.

**Manque de spécificité.** Détails génériques, dates floues, sources non vérifiables.

**Cohérence stylométrique.** Variations naturelles humaines absentes.

## 54.14 Méthode du « zoom et détail »

Pour tout contenu suspect :

1. **Vue d'ensemble** : impression globale.
2. **Zoom sur les personnes** : visage, cheveux, mains, bijoux.
3. **Zoom sur arrière-plan** : géométrie, textes.
4. **Zoom sur ombres et reflets**.
5. **Examen frame par frame** (vidéo).
6. **Question de fond** : la scène est-elle possible ? Lieu, date, météo, vêtements, personnes présentes.
7. **Outils** en dernier (provenance, filigrane, classifieurs).

## 54.15 Limites

Ces signaux **deviennent obsolètes** à mesure que les modèles s'améliorent. Un déepfake de 2025 a moins de défauts qu'un de 2022. Un de 2027 en aura moins encore.

**Implication.** Ces signaux **orientent**, jamais ne prouvent. La cotation reste prudente.

-----
