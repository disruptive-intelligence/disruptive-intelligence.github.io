---
title: Chapitre 30 — Reconnaissance faciale et image-to-person
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE V — Personnes, identités et SOCMINT
  - index.md
---

## 30.1 Une technologie puissante et controversée

La **reconnaissance faciale** est l'une des technologies OSINT les plus puissantes et **les plus encadrées** en 2026. Le RGPD classe la donnée biométrique parmi les données sensibles, dont le traitement est interdit par principe. L'AI Act interdit de constituer une base de visages par aspiration non ciblée d'images, ce qui est exactement le modèle des moteurs de visages.

L'analyste OSINT doit maîtriser la technique tout en respectant un cadre légal strict.

## 30.2 Comment ça fonctionne

La reconnaissance faciale convertit un visage en **vecteur biométrique** (embedding) — une représentation numérique des caractéristiques faciales. Comparer deux visages = comparer leurs vecteurs.

Les outils OSINT de reconnaissance faciale fonctionnent en :

1. Indexant des milliards de photos du web public.
2. Extrayant les vecteurs faciaux.
3. Permettant une recherche : photo query → photos similaires dans l'index.

## 30.3 PimEyes : le standard controversé

**PimEyes** (pimeyes.com) est l'outil de reconnaissance faciale le plus connu.

**Capacités.**

- Indexation massive du web public.
- Recherche par photo.
- Identification de visages dans des photos, articles, blogs.

**Restrictions.**

- Service payant sur abonnement ; la version gratuite floute les sources.
- Statut contesté dans l'UE. Le 30 avril 2026, l'association noyb a attaqué l'autorité de Hambourg, qui juge le service illégal mais dit ne pas pouvoir agir contre une société aux adresses successives (Pologne, Seychelles, Belize, Dubaï).[^pimeyes]
- PimEyes a introduit un système d'opt-out pour les personnes (à demande).

**Précautions OSINT.**

- Usage strictement professionnel et documenté.
- Base légale : l'**intérêt légitime ne suffit pas**. Il faut aussi une exception de l'article 9 du RGPD, par exemple la constatation ou la défense d'un droit en justice (art. 9-2-f), ou le régime du journalisme.
- Pas de recherche « pour curiosité ».
- Documentation des résultats dans le journal.

## 30.4 FaceCheck.ID et alternatives

**FaceCheck.ID** : outil concurrent, indexation différente. Parfois meilleur pour certaines populations géographiques.

**Search4Faces, FindClone** : moteurs russes, couverture forte pour la CEI. L'image part sur des serveurs russes : jamais pour une source, une victime ou un opposant.

**Clearview AI** : réservé à des services de police, hors UE. Sanctionné par plusieurs autorités européennes, dont la CNIL (20 M€ en 2022) et l'autorité néerlandaise (30,5 M€ en 2024).

**Yandex Images** : recherche par image qui retrouve bien les visages, sans se présenter comme un outil biométrique.

**Google Lens** : recherche par image, parfois identifie des personnalités publiques.

## 30.5 Limites de la reconnaissance faciale

**Faux positifs.**

- Photos à basse qualité ou angle défavorable génèrent des matches fragiles.
- Jumeaux ou ressemblances fortes peuvent confondre.
- Maquillage, vieillissement, lunettes peuvent perturber.
- Un score élevé n'est pas une identité. Des arrestations de personnes innocentes aux États-Unis ont pour origine une correspondance faciale prise pour une preuve.

**Faux négatifs.**

- Photos très anciennes peuvent ne pas matcher avec photos récentes.
- Pose extrême peut empêcher reconnaissance.

**Biais.**

- Les modèles sont historiquement moins performants sur certaines populations (visages noirs, asiatiques, féminins) — biais d'entraînement documentés.
- L'analyste doit en tenir compte dans la cotation de ses résultats.

## 30.6 Méthodologie : règles de prudence

**Règle 1 — Faux positifs.** Un match unique sur PimEyes n'est **jamais** une identification définitive. Cotation maximum « hypothèse à corroborer ».

**Règle 2 — Corroboration multi-sources.** Un match doit être confirmé par cross-recherche (nom retrouvé sur source citée, profil correspondant, etc.).

**Règle 3 — Pas de conclusion « C'est elle/lui ».** Formulation : « la recherche faciale a renvoyé une correspondance avec X, à confirmer par cross-vérification… ».

**Règle 4 — Pas pour identifier des inconnus.** L'usage est pour confirmer/contextualiser une identité **déjà supposée**, pas pour partir de zéro sur un inconnu.

**Règle 5 — Documentation rigoureuse.** Captures de recherche horodatées, hashes, sources.

## 30.7 Photos générées par IA : nouveau défi

En 2026, les photos générées par IA (StyleGAN, Stable Diffusion, Midjourney, Flux) sont **omniprésentes** sur les réseaux sociaux. Un avatar peut être un visage 100 % synthétique.

**Détection.**

- **SynthID Detector** (Google) : ouvert à tous depuis octobre 2026, il reconnaît le filigrane des images de Google et de plusieurs partenaires, dont OpenAI. Une réponse positive est solide ; une réponse négative **ne prouve rien**.[^synthid]
- **Métadonnées C2PA** (contentcredentials.org) : indiquent l'outil de création, quand elles n'ont pas été retirées par la plateforme.
- **Hive, AI or Not, Sensity** : classifieurs, à prendre comme un avis. Leur score chute sur les images compressées ou les générateurs récents.
- **Recherche inversée** : une personne « réelle » dont la photo n'existe nulle part ailleurs est un signal.

**Signaux visuels.**

- Asymétries faciales subtiles.
- Yeux exactement au même endroit d'une photo à l'autre (anciens générateurs GAN).
- Mains, oreilles, dents, bijoux ou texte défectueux. Ces défauts disparaissent chez les générateurs récents : leur **absence** ne rassure pas.
- Arrière-plan flou ou incohérent.
- Cheveux qui « fondent » au niveau du contour.

**Implication.** Avant toute recherche faciale, vérifier si la photo source n'est pas synthétique. Une recherche sur une photo IA produit du bruit.

## 30.8 Image-to-person : workflow complet

Pour identifier une personne à partir d'une photo :

1. **Vérification authenticité.** Hive Moderation, ELA, recherche inversée pour origine.
2. **Recherche inversée multi-moteurs.** Yandex (en priorité), Google Lens, TinEye, Bing Visual.
3. **Recherche faciale dédiée.** PimEyes, FaceCheck (si cadre légal OK).
4. **Cross-recherche des hits.** Vérifier les pages mentionnant la photo : nom, contexte, cohérence.
5. **Corroboration multi-sources.** Pas de conclusion sur un seul hit.
6. **Documentation.** Captures, sources, cotation prudente.

## 30.9 Limites légales en UE

L'**AI Act** classe la reconnaissance faciale comme **risque élevé** voire **inacceptable** selon usage.

**Interdit.** Identification biométrique à distance **en temps réel** dans l'espace public par la police (sauf exceptions strictes). **Création ou extension de bases de visages par moissonnage non ciblé**, par quiconque (art. 5-1-e, depuis le 2 février 2025).

**Risque élevé.** Identification biométrique différée. Obligations applicables à partir du 2 décembre 2027 après l'omnibus numérique.

**Pour l'OSINT privé.** Interroger un moteur de visages revient à traiter une donnée biométrique d'une personne identifiable, avec un fournisseur dont la base est elle-même contestée. Pour une due diligence ordinaire en Europe, **la réponse est non** : d'autres sélecteurs suffisent. L'usage se discute pour le journalisme, la recherche de victimes ou la défense d'un droit en justice, après avis juridique.

**Recommandation.** Documenter explicitement dans le SOR la finalité, la base légale, la proportionnalité. En cas de doute, consulter un avocat.

## 30.10 Synthèse — usage prudent en 2026

| Cas | Recommandation |
|---|---|
| Confirmer une identité déjà supposée | OK avec corroboration |
| Identifier un inconnu à partir d'une photo | À éviter sauf cadre LEA |
| Verification photo profil = vraie personne | OK |
| Recherche dans cadre de stalking suspect | Refus mandat |
| Photo source potentiellement IA | Vérifier authenticité d'abord |
| Documentation | Toujours : capture, source, cotation prudente |

[^pimeyes]: noyb, [recours contre l'autorité de Hambourg au sujet de PimEyes](https://noyb.eu/node/1627), 30 avril 2026 ; netzpolitik.org, [Gesichtersuchmaschine PimEyes](https://netzpolitik.org/2026/gesichtersuchmaschine-pimeyes-ein-verbot-das-niemand-durchsetzt/), 2026.
[^synthid]: The Decoder, [Google says 180 billion images and videos now carry SynthID watermarks as detector goes public](https://the-decoder.com/google-says-180-billion-images-and-videos-now-carry-synthid-watermarks-as-detector-goes-public/), 2026.

-----
