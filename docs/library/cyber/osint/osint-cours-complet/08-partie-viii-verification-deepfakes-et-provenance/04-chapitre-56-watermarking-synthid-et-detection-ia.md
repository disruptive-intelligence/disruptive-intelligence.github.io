---
title: Chapitre 56 — Watermarking, SynthID et détection IA
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VIII — Vérification, deepfakes et provenance
  - index.md
---

## 56.1 Le watermarking comme contre-mesure complémentaire

Le **watermarking** insère des signatures **invisibles** dans les contenus générés par IA. Ces signatures permettent de détecter ultérieurement qu'un contenu a été généré par un modèle spécifique.

C'est complémentaire de C2PA, avec une différence pratique décisive : C2PA est une **étiquette** qui se perd au premier partage, le filigrane est **dans** les pixels et survit souvent au recadrage et à la compression.

## 56.2 SynthID (Google DeepMind)

**SynthID** (Google DeepMind, lancé 2023-2024). Watermark invisible pour images, audio, vidéo, texte généré par Google AI (Imagen, Veo, etc.).

**Principe.**

- **Image** : modification subtile des pixels invisible à l'œil mais détectable par modèle.
- **Texte** : biais dans le choix de tokens, signature détectable statistiquement.
- **Audio** : signature spectrale subtile.

**Détection.** L'outil **SynthID Detector** est ouvert à tous depuis octobre 2026. Il reconnaît les contenus de Google et ceux de partenaires qui ont adopté le même filigrane, dont OpenAI et Nvidia.[^synthid-2]

- **Détecté** : conclusion solide, le contenu ou une partie vient d'un de ces générateurs.
- **Non détecté** : aucune conclusion. Il existe des dizaines de générateurs sans filigrane.

## 56.3 Autres watermarks

**Stable Signature** (Meta). Filigrane intégré au modèle lui-même, issu de la recherche.

**OpenAI.** Manifeste C2PA et filigrane SynthID dans ses images.

**Obligation européenne.** Depuis le 2 août 2026, l'article 50 de l'AI Act impose aux fournisseurs de rendre leurs contenus générés détectables par machine (Ch.7).

## 56.4 Limites du watermarking

**Robustesse face à modifications.** Crop, compression, re-encoding peuvent endommager le watermark.

**Effacement délibéré.** Repasser l'image dans un autre générateur à faible intensité suffit parfois à l'affaiblir.

**Couverture partielle.** Seulement modèles avec watermark intégré. Modèles ouverts (Stable Diffusion non-officiel, Llama avec fine-tunes) peuvent être utilisés pour éviter watermarks.

**Faux positifs / négatifs.** Pas 100 % fiable.

## 56.5 Outils de détection IA 2026

**Pour images.**

**Hive Moderation.** Multi-modèles. Standard professionnel. Score par modèle source supposé.

**AI or Not.** Interface simple, offre gratuite limitée.

**Sensity AI.** Standard institutionnel pour deepfakes.

**Sightengine.** Interface de programmation, scores par générateur supposé.

**Reality Defender.** Plateforme entreprise.

**Pour audio.**

**Resemble Detect.** Détection voix clonées.

**AI Voice Detector** (multi-outils).

**Pour texte.**

**GPTZero** : populaire mais faux positifs élevés.

**Originality.AI** : commercial.

**Copyleaks AI Detector.**

**Mais.** Tous très imparfaits pour le texte. À utiliser comme indice, pas conclusion.

**Pour vidéo.**

**Sensity AI** (deepfakes).

**InVID-WeVerify** (accès complet pour les journalistes et chercheurs).

**Deepware Scanner**.

**FakeCatcher, d'Intel, n'est pas un outil public.** Il est souvent cité, mais aucun service en libre accès ne le propose : ne l'inscrivez pas dans votre procédure.

## 56.6 Méthodologie de test multi-outils

**Principe.** Aucun outil n'est fiable seul, et trois classifieurs entraînés sur les mêmes images ne valent pas trois sources indépendantes. Combinez des **méthodes de nature différente**.

**Ce que disent les évaluations.**

- En conditions réelles, moins de la moitié des détecteurs testés dépassent nettement le hasard.[^detecteurs]
- Les outils d'analyse d'image classiques signalent bien les faux, mais accusent aussi beaucoup de vraies images. Les classifieurs d'IA font l'inverse : quand ils disent « IA », c'est assez sûr, mais ils en laissent passer beaucoup.
- Des évaluateurs humains formés, qui croisent les indices, font mieux que chaque outil pris seul.[^evaloutils]

**Exemple image.**

- Hive Moderation : 78 % AI-generated.
- Recherche inversée : aucune publication antérieure.
- C2PA et SynthID : rien.
- Lecture de la scène : enseigne inexistante à l'adresse indiquée.
- → L'élément décisif est l'enseigne, pas le score. Formulation : « probablement synthétique ».

**Si discordance.**

- Classifieur 1 : 45 % IA.
- Classifieur 2 : « réel ».
- Classifieur 3 : 38 %.
- → Ces chiffres ne se moyennent pas. Conclusion : non déterminé. Recherche de la source.

## 56.7 Calibration et faux positifs

**Faux positifs** (réel classé comme IA).

- Images très lissées, retouchées.
- Photos en condition lumière artificielle uniforme.
- Photos pro studio retouchées Photoshop classique.

**Faux négatifs** (IA classée comme réel).

- Modèles récents qui passent les détecteurs.
- IA générées puis dégradées intentionnellement.

**Pratique.** Ne jamais sur-interpréter un score. Un score de 78 % n'est **pas** une probabilité de 78 % que l'image soit fausse : c'est la sortie d'un modèle, dont vous ignorez le taux d'erreur sur ce type d'image.

## 56.8 Détection contenus audio

L'audio est devenu particulièrement difficile.

**Voice cloning en 2026.**

- ElevenLabs : qualité indiscernable pour locuteur non-expert avec 30 secondes d'échantillon.
- HeyGen : avatars vidéo synchronisés audio.
- Tortoise TTS et open source : accessibles à tous.

**Outils détection.**

- Peu nombreux, et très sensibles à la compression (téléphone, WhatsApp).
- Analyse spectrale et écoute comparée avec un enregistrement authentique.
- Resemble Detect, Hiya, en appoint.

## 56.9 Détection contenus texte

**État de l'art 2026 : très imparfait.**

**Pourquoi difficile.**

- LLMs s'améliorent (style indiscernable).
- Edition humaine d'IA-generated rend détection impossible.
- Différences inter-individuelles humaines élevées.

**Outils.**

- GPTZero, Originality, Copyleaks, etc.
- **Tous unreliable pour décision binaire**.

**Pratique.** Pour identifier texte IA, **contexte** (cohérence, sources citées, tournures typiques) est plus fiable que détecteurs automatiques.

## 56.10 Synthèse — détection 2026

| Type | Outils | Fiabilité |
|---|---|---|
| Image StyleGAN | Géométrie du visage, Hive | Bonne |
| Image diffusion | SynthID, C2PA, puis Hive | Moyenne |
| Vidéo deepfake | Source, InVID, Sensity | Variable |
| Vidéo synth full | Limité | Faible |
| Audio voix clonée | Resemble Detect | Difficile |
| Texte IA | GPTZero, Originality | Très faible |
| Combinaison de méthodes différentes | Toujours préférer | Meilleure |

> **Principe.** En 2026, la détection IA est nécessaire mais insuffisante. Toujours combiner avec : provenance C2PA, recherche source originelle, contextualisation, signal faible visuel, cotation prudente.

[^synthid-2]: The Decoder, [Google says 180 billion images and videos now carry SynthID watermarks as detector goes public](https://the-decoder.com/google-says-180-billion-images-and-videos-now-carry-synthid-watermarks-as-detector-goes-public/), 2026.
[^detecteurs]: [Évaluation de détecteurs de deepfakes en conditions réelles](https://arxiv.org/abs/2507.21905), prépublication, 2025.
[^evaloutils]: [Évaluation de six outils publics de vérification d'images](https://arxiv.org/abs/2603.04456), prépublication, mars 2026.

-----
