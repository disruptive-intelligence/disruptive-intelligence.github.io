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

La détection de manipulation d'images repose sur un arsenal de techniques complémentaires. L'erreur habituelle est de commencer par la plus spectaculaire, le détecteur d'IA, alors que c'est la moins sûre. L'ordre suivant va du plus rentable au plus incertain :

1. **Recherche inversée** (Google Lens, Yandex, TinEye) sur l'image et sur plusieurs images clés de la vidéo. Elle règle la majorité des cas, car le contenu détourné est le plus fréquent.
2. **Source première** : aller sur le site et les comptes officiels du média cité. S'il n'a rien publié, l'affaire est presque réglée.
3. **Lieu et date** : relief, enseignes, ombres, météo (cours OSINT).
4. **Provenance** : Content Credentials, SynthID quand le fichier vient d'un outil compatible.
5. **Métadonnées EXIF** : souvent effacées par les plateformes. Demander le fichier d'origine.
6. **Détecteurs d'IA et ELA** : en dernier, comme indice.

Cet ordre se justifie par la nature des cas. La plupart des contenus trompeurs ne sont pas fabriqués mais détournés : une vraie image, prise ailleurs ou à un autre moment. Aucun détecteur d'IA ne signalera quoi que ce soit, puisque l'image est authentique, alors qu'une recherche inversée donne la réponse en quelques secondes.

Les défauts visibles (mains mal formées, textes incohérents, reflets asymétriques, textures répétitives) aident encore parfois, mais ils se raréfient à mesure que les modèles s'améliorent. Leur absence ne prouve plus rien.

## 15.2 Audio

L'analyse forensique audio est un domaine spécialisé. L'**analyse spectrale** permet d'identifier des artefacts de synthèse vocale (discontinuités spectrales, patterns de fréquence anormaux, transitions non naturelles). La **comparaison avec des échantillons authentiques** permet d'évaluer si une voix synthétique correspond à une voix réelle connue. Les détecteurs automatiques de synthèse vocale ont des performances variables et ne constituent pas un verdict — dans un cas de Storm-1516, l'outil hésitait quand l'expert voyait des anomalies nettes.

Deux réflexes complètent l'analyse technique. La réponse la plus rapide consiste souvent à demander à la personne visée où elle était à ce moment-là, et à chercher un enregistrement réel du même jour. Il faut aussi se souvenir qu'une messagerie recompresse le son : les anomalies relevées sur un fichier reçu par WhatsApp peuvent venir de là, et non d'une synthèse.

## 15.3 Texte

Les détecteurs de texte généré par IA (GPTZero, Originality.ai, Copyleaks, et al.) méritent une attention particulière en raison de leur utilisation croissante — et des risques d'interprétation abusive de leurs résultats. Les performances de ces outils sont médiocres sur les textes courts (moins de 200 mots), fortement sensibles aux paraphrases et au post-editing humain, et présentent des taux de faux positifs significatifs (des textes humains classés comme « IA »). Leur score ne vaut jamais preuve.

Les bons indices sont ailleurs : consigne d'IA oubliée dans la page, même article décliné en dix langues à la même minute, auteurs sans existence, rythme de publication impossible à tenir.

## 15.4 La course aux armements détection/génération

La dynamique fondamentale est celle d'une course aux armements : chaque amélioration de la détection est contournée par la génération suivante. Les marquages sont supprimés, les artefacts corrigés, les régularités statistiques effacées.

Cette dynamique a deux conséquences pratiques. La première est qu'un outil de détection a une **durée de vie**. Il faut le retester régulièrement, tous les trimestres par exemple, sur des contenus récents dont on connaît l'origine. L'investissement dans la détection est donc un coût récurrent, pas une dépense ponctuelle.

La seconde est qu'il vaut mieux investir dans ce qui vieillit bien : le comportement, l'infrastructure, la provenance, les contacts avec les victimes. Meta fait le même constat, puisque tous ses démantèlements de 2026 viennent de signaux de comportement, et non de la qualité du faux.[^metah2-7]

## 15.5 Principe fondamental

la détection comme signal, jamais comme preuve

Ce principe est si important qu'il mérite d'être explicitement posé : **la détection automatique de contenu synthétique est un signal exploratoire, jamais une preuve**. La corroboration multi-méthode est obligatoire. Un contenu ne peut être qualifié de « synthétique » ou de « manipulé » que sur la base d'une convergence de signaux : résultat de détecteurs automatiques + analyse humaine experte + vérification contextuelle + analyse de la chaîne de diffusion + cohérence avec les TTPs connus. Tout rapport présentant un résultat de détecteur comme un verdict est méthodologiquement défaillant.

[^metah2-7]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.

---
