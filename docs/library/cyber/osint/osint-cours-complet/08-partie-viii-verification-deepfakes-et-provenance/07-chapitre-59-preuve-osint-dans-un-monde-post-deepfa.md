---
title: Chapitre 59 — Preuve OSINT dans un monde post-deepfake
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VIII — Vérification, deepfakes et provenance
  - index.md
---

## 59.1 La question juridique centrale

Avec la maturation des contenus synthétiques, la **valeur probante** des preuves numériques est remise en question. Une photo, une vidéo, un audio peuvent désormais être falsifiés au point de tromper un examen visuel.

**Conséquence judiciaire.** Les magistrats deviennent prudents face aux pièces numériques. Le standard de preuve évolue. Les experts judiciaires sont plus sollicités.

Pour l'analyste OSINT, cette évolution impose une adaptation :

- Documentation provenance renforcée.
- Cotation prudente.
- Recommandation d'expertise complémentaire pour pièces centrales.
- Vocabulaire calibré (« compatible avec », « éléments techniques convergents suggèrent », pas « prouve »).

## 59.2 Chain of custody renforcée

La chaîne de conservation (Ch.16) prend une importance accrue.

**Pour preuves susceptibles d'usage judiciaire en 2026.**

- Capture immédiate à la source.
- Hash cryptographique systématique.
- Horodatage qualifié (eIDAS, OpenTimestamps blockchain).
- Préservation des manifests C2PA quand présents.
- Documentation rigoureuse de la chaîne.
- Pas d'altération entre collecte et présentation.

## 59.3 Provenance comme standard émergent

**Tendance 2026.** Les magistrats demandent de plus en plus :

- Présence de manifest C2PA (preuve d'origine).
- Chaîne d'éditions documentée.
- Outils de création identifiés.

**Pour analyste OSINT.** Privilégier les sources qui produisent du C2PA. Documenter systématiquement la provenance dans le rapport.

## 59.4 Outils non déterministes

Les outils de détection IA (Hive, Sensity, AI or Not, etc.) sont **probabilistes**, pas déterministes. Leur sortie est un score, pas une certitude.

**Implication.**

- Ne jamais écrire « cette image EST une IA » dans un rapport.
- Écrire « cette image présente des signaux techniques (scores Hive 78 %, Sensity 67 %) suggérant qu'elle pourrait être générée par IA, niveau de confiance modéré ».

## 59.5 Rapport de vérification : structure

Pour une pièce centrale d'enquête, **rapport de vérification dédié** :

1. **Pièce examinée** : description, hash, source.
2. **Provenance** : C2PA, métadonnées, première occurrence.
3. **Authenticité technique** : EXIF, ELA, détection IA, signaux visuels.
4. **Contextualisation** : géolocalisation, chronolocation, cohérence.
5. **Sources de corroboration** : autres versions, témoignages.
6. **Conclusion cotée** : niveau de confiance, vocabulaire calibré.
7. **Limites** : ce qui n'a pas pu être vérifié.
8. **Recommandations** : expertise complémentaire si pièce centrale.

## 59.6 Prudence judiciaire 2026

**Pour les magistrats.**

- Les preuves numériques sont **utiles** mais **insuffisantes seules**.
- **Expertise judiciaire** recommandée pour pièces centrales.
- **Cross-référencement** avec preuves traditionnelles (témoignages, documents physiques).

**Pour les analystes OSINT.**

- Ne pas présenter votre travail comme « preuve définitive ».
- Présenter comme « éléments d'orientation justifiant approfondissement ».
- Préparer le terrain pour expertise judiciaire ultérieure.

## 59.7 Admissibilité variable selon juridictions

**France.** Preuve libre au pénal, appréciée par le juge. Pas de régime de preuve propre aux hypertrucages, mais des **infractions** : diffuser le montage ou l'hypertrucage d'une personne sans son accord et sans mention est puni par l'article 226-8 du code pénal, jusqu'à 2 ans et 45 000 € en ligne. L'article 226-8-1 vise les hypertrucages sexuels.[^sren]

**UE.** L'article 50 de l'AI Act impose la transparence sur les contenus générés depuis le 2 août 2026. Il ne règle pas la question de la preuve.

**États-Unis.** Loi fédérale *Take It Down* (mai 2025) contre la diffusion d'images intimes, hypertrucages compris. Une règle fédérale de preuve sur les contenus produits par IA est en discussion ; les États varient.

**Royaume-Uni.** Pas d'infraction propre au clonage de voix : l'escroquerie relève du *Fraud Act*. La création et le partage d'hypertrucages intimes sont réprimés.

## 59.8 Formulations recommandées

| À éviter | Préférer |
|---|---|
| « C'est un deepfake » | « Présente des signaux techniques compatibles avec un contenu synthétique » |
| « La photo est authentique » | « Les vérifications techniques et contextuelles n'ont pas identifié d'éléments suggérant manipulation » |
| « Prouvé par IA detection » | « Un classifieur donne un score élevé ; il est cité pour information et ne fonde pas la conclusion » |
| « Source fiable » | « Source [X], fiabilité B (média établi) ; information 2 (recoupée par Y) » |

## 59.9 Cas particulier : enregistrements audio

L'audio est particulièrement sensible :

- Une voix clonée peut être indiscernable à l'oreille, surtout au téléphone.
- C2PA sait signer un fichier audio, mais presque aucun enregistreur ne le fait.
- Expertise audio judiciaire pas toujours équipée pour deepfakes.

**Pour rapport.** Toute pièce audio centrale → recommandation expertise.

## 59.10 Synthèse — preuve OSINT 2026

| Type de preuve | Solidité 2026 |
|---|---|
| Document officiel signé électroniquement (signature vérifiée) | Forte |
| Photo avec C2PA valide et auteur identifié | Forte sur la provenance, pas sur la scène |
| Photo sans C2PA, source identifiée | Moyenne |
| Photo orpheline | Faible |
| Vidéo avec C2PA + provenance | Moyenne-forte |
| Vidéo sans provenance | Faible |
| Audio sans provenance | Très faible |
| Texte | Difficilement preuve à elle seule |

> **Principe 2026.** L'OSINT produit du renseignement orienteur de haute qualité. Pour la preuve judiciaire au sens fort, l'expertise complémentaire reste nécessaire. La rigueur méthodologique OSINT facilite cette expertise — elle ne s'y substitue pas.

> **MIRAGE — Épisode 16 : Deepfake et contenu synthétique**
>
> L'analyste examine la vidéo deepfake d'Antoine Berthier (mentionnée dans le mandat MIRAGE).
>
> **Description.** Vidéo MP4 de 47 secondes, qualité moyenne (720p), publiée sur YouTube le 3 mars 2026 par un compte créé le 1er mars 2026 (supprimée par YouTube 4 heures plus tard, après signalement). Préservée par yt-dlp avant suppression. Hash SHA-256 enregistré.
>
> **Contenu.** Visage identifié comme Berthier, propos prononcés : « j'ai trafiqué les comptes pour servir mes intérêts personnels, je voulais nuire à mon employeur... ». Background : décor de bureau générique.
>
> **Authenticité technique.**
>
> **Provenance.** Aucun manifeste C2PA. SynthID : non détecté. Aucune métadonnée utile, YouTube réencodant les vidéos. Ces trois résultats ne prouvent rien, dans un sens ou dans l'autre.
>
> **Recherche de l'original.** Les images clés, passées en recherche inversée, mènent à une vidéo de présentation publiée en 2024 sur la chaîne YouTube de TechnoVert : même cadrage, même chemise, mêmes gestes, mais un autre discours. **C'est l'élément décisif.**
>
> **Détecteurs, en appoint.**
>
> - Sensity : score élevé.
> - Hive : score élevé sur la zone du visage.
> - Deepware Scanner : positif.
> - Trois avis concordants, cités sans être additionnés.
>
> **Signaux visuels (lecture frame par frame).**
>
> - Boundary artifacts visibles autour du visage de Berthier (légère oscillation des contours).
> - Synchronisation labiale imparfaite (lèvres en retard de 1-2 frames).
> - Texture peau anormalement lisse sur certaines zones.
>
> **Source audio.** Voix très ressemblante à celle de Berthier (comparée avec la vidéo publique de 2024). Signaux de clonage :
>
> - Resemble Detect : résultat positif, peu concluant sur un son compressé.
> - Légères pauses inhabituelles.
> - Absence de respiration naturelle.
>
> **Cohérence contextuelle.**
>
> - Berthier a publiquement (interview presse régionale, novembre 2025) démenti tout détournement, attribuant les soupçons à une vengeance après son signalement interne.
> - La vidéo prétend Berthier admettant ce qu'il a publiquement nié.
> - Timing : publication près de 6 mois après le licenciement, en pleine phase de procédure prud'homale Berthier vs TechnoVert.
>
> **Conclusion (formulation calibrée).** « Les analyses techniques (multi-outils de détection deepfake, analyse physiologique, signaux visuels frame par frame, détection voice cloning) et la cohérence contextuelle (incompatibilité avec déclarations publiques antérieures de Berthier, timing suspect) **convergent fortement vers l'hypothèse que cette vidéo est un deepfake audio-vidéo composite**, fabriqué pour discréditer Antoine Berthier. **Niveau de confiance : élevé.** **Recommandation : expertise judiciaire complémentaire** pour validation indépendante avant usage en procédure pénale. »
>
> **Cotation.** L'existence de la vidéo d'origine est vérifiable par tous (A1). Le caractère fabriqué de la vidéo de mars 2026 est **presque certain**, par comparaison des deux. L'auteur de la fabrication, lui, reste inconnu.
>
> Cette pièce devient l'un des éléments majeurs du rapport MIRAGE : démonstration formelle de l'usage de l'IA générative dans la campagne de diffamation. Combinée aux trois fausses photographies (MIRAGE 11) et au cluster de désinformation (MIRAGE 9, 17), elle dessine une campagne sophistiquée et délibérée.

[^sren]: Ministère de la Justice, [circulaire sur la loi du 21 mai 2024 (SREN)](https://justice.gouv.fr/sites/default/files/2024-12/JUSD2434603C.pdf), décembre 2024.

-----
