---
title: Partie VII — Cas de synthèse et référence
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

---


## Chapitre 26 — Cas complet : synthèse Opération MIRAGE

Synthèse du fil rouge, du mandat du cabinet Legrand & Associés au rapport remis à ce seul cabinet.

**Ce qui est établi ou presque.**

- Delaunay contrôle Delta Consulting (Malte) et, par elle, Verde Holdings (Chypre) : **très probable**.
- Un flux de Delta vers Verde est documenté par une fuite (B2).
- Une SCI familiale possède un mas à Goult, estimé 1,8 M€. Patrimoine visible de 3 à 4 M€, pour une épargne estimée entre 400 et 700 k€.
- La campagne contre Berthier est coordonnée : **très probable**. Photos et vidéo sont fabriquées : **presque certain**.

**Ce qui ne l'est pas.**

- L'origine des fonds de Delta : TechnoVert est une hypothèse à peine plus probable que non.
- L'explication du patrimoine : emprunt, héritage et revenus du conjoint restent possibles.
- Le blanchiment en crypto : aucun élément.
- Le commanditaire de la campagne : non déterminable en source ouverte.

**Confiance dans l'analyse : modérée.** Les registres sont solides, mais les comptes, les factures et les données des plateformes manquent.

**Livrables.** Rapport de 47 pages, constatations cotées, ACH, graphe, chronologie, annexes hachées, TLP:AMBER+STRICT. S'y ajoute la liste des demandes à faire par la justice : factures de Delta, titulaire du compte Binance, connexions des comptes X et Telegram. Le client décide d'une plainte. L'analyste ne contacte ni Berthier, ni la presse, ni les autorités.

---


## Chapitre 27 — Cas complet : investigation GEOINT

Une vidéo virale prétend montrer un événement dans un pays.

1. **Indices** : enseignes en arabe, plaques au format jordanien, signalétique incohérente avec le pays annoncé, végétation méditerranéenne.
2. **Hypothèses** : trois villes possibles.
3. **Vérification** : Street View et Mapillary, carrefour identique sur plusieurs détails fixes.
4. **Date** : ombres avec SunCalc, vers 14 h 30 à la mi-mars **ou** fin septembre. La végétation et les archives météo retiennent mars.
5. **Authenticité** : aucune version antérieure trouvée, un lieu réel retrouvé dans ses détails.

**Conclusion.** Vidéo très probablement authentique, lieu différent de celui annoncé. La légende ment, pas l'image.

---


## Chapitre 28 — Cas complet : dé-anonymisation d'un compte pseudonyme

**Le cas.** Un pseudonyme, `labo_verites`, harcèle une chercheuse et publie son adresse. L'avocat de la victime mandate l'analyste.

1. **Préserver** avant de signaler : messages, identifiant numérique du compte, constat pour les plus graves.
2. **Relier les comptes** : même pseudonyme sur un forum, mêmes griefs, une phrase identique. Lien probable.
3. **S'arrêter là.** Ni reconnaissance faciale, ni liste de collègues « qui pourraient coller » : dans une liste que l'on a soi-même choisie, il y a toujours un meilleur candidat, même si l'auteur n'y est pas.
4. **Passer la main** : la justice demande IP et numéro à la plateforme, avant que ces données soient effacées.

**Le mandat à refuser.** Identifier l'auteur de révélations pour l'entreprise qu'il accuse. S'il est lanceur d'alerte, divulguer son identité peut valoir 2 ans de prison et 30 000 €.[^lanceur] Proposez plutôt de vérifier les allégations.

[^lanceur]: Le Club des juristes, [Lanceurs d'alerte : qui protège ceux qui nous alertent ?](https://www.leclubdesjuristes.com/droit/lanceurs-dalerte-qui-protege-ceux-qui-nous-alertent-17842/).

---


## Chapitre 29 — Cas complet : vérification d'une campagne de désinformation

Un réseau de comptes sur X et Telegram diffuse de fausses informations sur une entreprise cotée.

1. **Détection** : 12 comptes créés le même jour, avatars générés.
2. **Réseau** : partages mutuels, écarts de quelques minutes, répétés sur plusieurs jours.
3. **Infrastructure** : 3 domaines du même jour, avec un traceur commun.
4. **Attribution** : une adresse de l'ancien WHOIS mène à un prestataire de communication. Son client reste inconnu.
5. **Suites** : signalement aux plateformes, et à l'AMF, car une fausse information sur un titre coté peut être une manipulation de marché.

---


## Chapitre 30 — Exercice : investigation OSINT complète (non guidé)

**Exercice proposé · 8 heures.** Reprendre le dossier fictif MIRAGE et les éléments de départ présentés dans le mandat en début de cours. Le scénario associe une personne, des sociétés, une dimension internationale, Telegram et des cryptoactifs. Cadrer les questions, définir le plan de collecte, mener l’investigation et rédiger un rapport complet.

**Livrable attendu.** Sommaire exécutif, constatations cotées A–F/1–6, graphe relationnel, chronologie, analyse des hypothèses concurrentes (ACH), annexes hashées et recommandations de réquisitions.

**Auto-évaluation.** Vérifier le cadrage, l’OPSEC, la diversité des sources, la qualité des pivots, la cotation de fiabilité, l’identification des faux positifs, la clarté du rapport et la documentation des limites.

---
