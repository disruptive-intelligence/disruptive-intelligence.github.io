---
title: Chapitre 15 — Détection de contenu synthétique et manipulé
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie III — Détection et analyse
  - index.md
---

## 15.1 Images et vidéos

Ordre conseillé, du plus rentable au plus incertain :

1. **Recherche inversée** (Google Lens, Yandex, TinEye) sur l'image et sur plusieurs images clés de la vidéo. Elle règle la majorité des cas, car le contenu détourné est le plus fréquent.
2. **Source première** : aller sur le site et les comptes officiels du média cité. S'il n'a rien publié, l'affaire est presque réglée.
3. **Lieu et date** : relief, enseignes, ombres, météo (cours OSINT).
4. **Provenance** : Content Credentials, SynthID quand le fichier vient d'un outil compatible.
5. **Métadonnées EXIF** : souvent effacées par les plateformes. Demander le fichier d'origine.
6. **Détecteurs d'IA et ELA** : en dernier, comme indice.

Les défauts visibles (mains, textes, reflets, textures) aident encore parfois, mais leur absence ne prouve plus rien.

## 15.2 Audio

L'analyse forensique audio est un domaine spécialisé. L'**analyse spectrale** permet d'identifier des artefacts de synthèse vocale (discontinuités spectrales, patterns de fréquence anormaux, transitions non naturelles). La **comparaison avec des échantillons authentiques** permet d'évaluer si une voix synthétique correspond à une voix réelle connue. Les détecteurs automatiques de synthèse vocale ont des performances variables et ne constituent pas un verdict — dans un cas de Storm-1516, l'outil hésitait quand l'expert voyait des anomalies nettes.

- **Réponse la plus rapide** : demander à la personne visée où elle était, et chercher un enregistrement réel du même jour.
- **Piège** : une messagerie recompresse le son. Les anomalies relevées peuvent venir de là.

## 15.3 Texte

Les détecteurs de texte généré par IA (GPTZero, Originality.ai, Copyleaks, et al.) méritent une attention particulière en raison de leur utilisation croissante — et des risques d'interprétation abusive de leurs résultats. Les performances de ces outils sont médiocres sur les textes courts (moins de 200 mots), fortement sensibles aux paraphrases et au post-editing humain, et présentent des taux de faux positifs significatifs (des textes humains classés comme « IA »). Leur score ne vaut jamais preuve.

Les bons indices sont ailleurs : consigne d'IA oubliée dans la page, même article décliné en dix langues à la même minute, auteurs sans existence, rythme de publication impossible à tenir.

## 15.4 La course aux armements détection/génération

Chaque progrès de la détection est contourné par la génération suivante. Deux conséquences :

- un outil de détection a une **durée de vie** : le retester tous les trimestres sur des contenus récents dont on connaît l'origine ;
- investir plutôt dans ce qui vieillit bien : comportement, infrastructure, provenance, contacts avec les victimes. Meta fait le même constat : tous ses démantèlements de 2026 viennent de signaux de comportement, pas de la qualité du faux[^metah2-7].

## 15.5 Principe fondamental

la détection comme signal, jamais comme preuve

Ce principe est si important qu'il mérite d'être explicitement posé : **la détection automatique de contenu synthétique est un signal exploratoire, jamais une preuve**. La corroboration multi-méthode est obligatoire. Un contenu ne peut être qualifié de « synthétique » ou de « manipulé » que sur la base d'une convergence de signaux : résultat de détecteurs automatiques + analyse humaine experte + vérification contextuelle + analyse de la chaîne de diffusion + cohérence avec les TTPs connus. Tout rapport présentant un résultat de détecteur comme un verdict est méthodologiquement défaillant.

[^metah2-7]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.

---
