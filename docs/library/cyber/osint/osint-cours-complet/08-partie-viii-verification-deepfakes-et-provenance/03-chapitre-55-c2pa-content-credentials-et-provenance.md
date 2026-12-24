---
title: Chapitre 55 — C2PA, Content Credentials et provenance
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VIII — Vérification, deepfakes et provenance
  - index.md
---

## 55.1 Le tournant provenance

Face à l'impasse de la détection a posteriori, l'industrie a basculé vers la **provenance** : prouver l'**origine** et l'**historique** d'un contenu plutôt que tenter de détecter sa falsification.

**Coalition for Content Provenance and Authenticity (C2PA).** Coalition créée 2021 par Adobe, Microsoft, BBC, Intel, Truepic, autres. Standard ouvert.

**Implication.** C2PA est devenu le standard de référence pour tracer la **provenance**. Provenance ne veut pas dire vérité : une photo signée d'une mise en scène reste une mise en scène.

## 55.2 Principe C2PA

À chaque création / modification d'un contenu, des **métadonnées signées cryptographiquement** sont attachées :

- **Créateur** (identité, certificat).
- **Outil de création** (appareil photo, logiciel).
- **Date et heure**.
- **Modifications successives** (chaîne d'éditions).
- **Signature** prouvant l'intégrité.

L'ensemble est appelé **manifest C2PA**. Embarqué dans le fichier ou stocké séparément (lien dans le fichier).

## 55.3 Comment ça fonctionne

**Création.** Un appareil photo C2PA (Leica M11-P, certains Sony et Nikon, téléphones Pixel 10 et Galaxy S25) ou un logiciel C2PA (Photoshop avec Content Credentials, etc.) crée un manifest signé.

**Édition.** Toute édition signée ajoute un nouveau manifest à la chaîne, prouvant ce qui a été modifié.

**Consultation.** Un viewer C2PA (extension navigateur, Verify Tool) affiche la chaîne de provenance.

## 55.4 Content Credentials (Adobe)

**Content Credentials** est l'implémentation grand public d'Adobe basée sur C2PA. Intégrée dans Photoshop, Lightroom, Firefly.

**Indicateur visuel.** Petite icône « CR » sur les contenus avec Content Credentials.

**Outil de vérification.** contentauthenticity.adobe.com/inspect et contentcredentials.org/verify permettent d'examiner un fichier.

## 55.5 Déploiement 2024-2026

**Plateformes adoptant C2PA.**

- **TikTok** : étiquetage automatique des contenus IA (2024).
- **Meta** (Facebook, Instagram) : étiquetage IA progressif.
- **YouTube** : labels « altered / synthetic content ».
- **OpenAI, Google** : manifeste C2PA et filigrane dans leurs images générées.
- **Adobe Firefly** : C2PA natif.
- **Leica, Sony, Nikon** : appareils photo C2PA-compatibles.
- **Pixel 10** : toutes les photos sont signées par défaut, avec une clé protégée dans le téléphone.[^pixelc2pa]
- **Nikon** a dû **révoquer** ses certificats en septembre 2025 : un défaut permettait de faire signer une image qui ne venait pas de l'appareil.[^nikonc2pa]

**Mais.** Adoption fragmentaire en 2026. Beaucoup de contenus ne portent pas encore C2PA. **Absence** de C2PA ne prouve pas faux.

## 55.6 Outils de vérification C2PA

**contentcredentials.org/verify** : interface web officielle.

**C2PA viewer** : extension navigateur.

**Verify CLI** : outil terminal.

**Adobe Verify** : interface intégrée Adobe.

## 55.7 Limites C2PA

**Adoption partielle.** Pas tous les créateurs / appareils / logiciels intègrent C2PA en 2026.

**Manipulation possible.** Photographier un écran avec un appareil signé donne une photo « authentique » d'un contenu faux. Une clé peut aussi être compromise, comme l'a montré le cas Nikon.

**Stripping.** Les métadonnées peuvent être supprimées (capture d'écran, re-upload sans préservation).

**Identité du créateur.** Le manifest prouve l'identité de l'**outil** (signature). Pour prouver l'identité du **créateur humain**, lien à infrastructure de certificats plus complexe.

**Vie privée.** Manifest peut exposer information de l'auteur, contraire à anonymat parfois souhaité.

## 55.8 Pratique OSINT 2026

**Toujours vérifier C2PA** sur contenu critique :

1. Inspecter présence de manifest.
2. Verify Tool si présent.
3. Examiner la chaîne (créateur, outil, édition).
4. Documenter résultat.

**Un manifeste valide dit trois choses** : quel outil a signé, quand, et que le fichier n'a pas changé depuis. Il ne dit pas que la scène est vraie. Vérifiez **qui** a signé : un certificat non reconnu par la liste de confiance n'a pas de valeur.

**Absence C2PA ≠ preuve de faux.** Beaucoup de contenus légitimes (anciens, ou créateurs non équipés) n'ont pas C2PA.

## 55.9 Méthodologie de vérification provenance

Pour un contenu critique :

1. **Inspecter C2PA** (presence + chain).
2. **Examiner métadonnées** (EXIF, IPTC, XMP).
3. **Rechercher source originelle** (Ch.46).
4. **Comparer avec C2PA de référence** si l'auteur est identifié.
5. **Synthèse cotée**.

## 55.10 Au-delà C2PA : SynthID, watermarking (Ch.56)

Voir chapitre suivant pour l'autre branche : watermarks invisibles dans contenu IA pour faciliter détection.

## 55.11 Implication judiciaire émergente

En France, aucune obligation légale n'impose de rapport de provenance. Le juge apprécie librement. Mais une pièce numérique dont l'origine n'est pas documentée se conteste de plus en plus facilement.

**Pour l'analyste OSINT.**

- Documenter systématiquement la provenance dans le rapport.
- Préserver les manifests C2PA quand ils existent.
- Recommander expertise complémentaire pour pièces centrales.

[^pixelc2pa]: Google, [Pixel and Android: trusted images with C2PA Content Credentials](https://security.googleblog.com/2025/09/pixel-android-trusted-images-c2pa-content-credentials.html), septembre 2025.
[^nikonc2pa]: [Nikon revokes C2PA image authenticity certificates](https://tech.yahoo.com/cameras/articles/nikon-revokes-c2pa-image-authenticity-121453153.html), septembre 2025.

-----
