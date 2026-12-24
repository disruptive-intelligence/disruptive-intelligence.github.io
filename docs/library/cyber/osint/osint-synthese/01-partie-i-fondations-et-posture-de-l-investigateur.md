---
title: Partie I — Fondations et posture de l'investigateur
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

*Avant de chercher, comprendre le cadre, la méthode et la sécurité. Le socle opérationnel de toute investigation crédible.*

---


## Chapitre 1 — L'OSINT

doctrine, cycle du renseignement et positionnement

### 1.1 Définition opérationnelle

L'OSINT (Open Source Intelligence) est la discipline du renseignement qui collecte, traite, analyse et exploite de l'information accessible publiquement pour produire du renseignement actionnable. Le mot clé est « discipline » : pas une collection d'outils, pas une recherche Google. C'est un processus structuré, reproductible et documenté qui transforme de l'information brute en renseignement exploitable par un décideur. L'OSINT se distingue de la simple recherche par trois traits : il est **orienté par un objectif** (« Delaunay contrôle-t-il des sociétés offshore ? » est une question OSINT ; « que sais-je sur Delaunay ? » n'en est pas une), il suit une **méthodologie rigoureuse** (le cycle du renseignement), et il produit un **livrable qui dit la probabilité de chaque conclusion et la confiance dans l'analyse**.

### 1.2 Les disciplines du renseignement

L'OSINT s'inscrit dans un écosystème, que ce cours aborde de manière intégrée.

- **HUMINT** : renseignement humain (entretiens, informateurs). Pour un privé, se faire passer pour quelqu'un d'autre expose à des poursuites.
- **SIGINT** : interception de communications, réservée à l'État.
- **IMINT** et **GEOINT** : imagerie, imagerie satellite, cartographie.
- **SOCMINT** : réseaux sociaux.
- **FININT** : registres, flux, blockchain. Voir [FININT — investigation financière](../finint-investigation-financiere/index.md).
- **DARKINT** : dark web. Regarder est en général permis, interagir ne l'est presque jamais pour un privé.

### 1.3 Le cycle du renseignement adapté à l'OSINT

- **Orientation** : formuler les questions et le plan de collecte.
- **Collecte** : mobiliser les sources, documenter chaque donnée.
- **Traitement** : nettoyer, organiser, dédupliquer.
- **Analyse** : corréler, tester les hypothèses, coter la fiabilité.
- **Diffusion** : un rapport avec ses conclusions et leur degré de confiance.
- **Feedback** : le commanditaire réagit, ce qui ouvre de nouvelles pistes.

### 1.4 Les niveaux de confiance et la cotation de fiabilité

**La cotation porte sur chaque fait**, avec deux axes indépendants.

- **Source**, de A (fiable) à E (non fiable), F si l'on ne peut pas l'évaluer.
- **Information**, de 1 (confirmée par ailleurs) à 5 (improbable), 6 si l'on ne peut pas l'évaluer.
- Un dirigeant inscrit dans un registre officiel et confirmé ailleurs : A1. Un message anonyme sur un forum : F6.

**Attention au registre.** Il prouve ce qui a été **déclaré**, pas que la déclaration est vraie.

**Conclusions.** Elles ne se cotent pas en lettres : on donne une **probabilité** (« probable », 55-80 %), puis, dans une autre phrase, la **confiance** dans l'analyse et sa raison.[^icd203]

[^icd203]: ODNI, [ICD 203, Analytic Standards](https://www.dni.gov/files/documents/ICD/ICD-203.pdf).

---


## Chapitre 2 — Cadre juridique et éthique

**Principe.** Accessible ne veut pas dire libre d'usage.

- **RGPD** : dès qu'il y a une personne identifiable. Finalité, base légale, minimisation, durée, et information de la personne (art. 14), sauf exception à justifier.
- **Collecte déloyale** (art. 226-18 du code pénal) : elle peut porter sur des données en libre accès, si l'on dresse le profil d'une personne à son insu (Cour de cassation, 30 avril 2024, affaire IKEA).[^ikea]
- **Vie privée** (art. 226-1) : lieux privés, paroles confidentielles, géolocalisation sans accord.
- **Accès et maintien frauduleux** (art. 323-1), extraction de données (art. 323-3).
- **Bluetouff** (cour d'appel de Paris 2014, Cour de cassation 2015) : la page était indexée par erreur. L'accès n'a pas été puni, le **maintien** l'a été, parce que l'internaute avait compris que l'espace était protégé.
- **Recel** (art. 321-1) : détenir un fichier volé, même trouvé en ligne. Il peut porter sur une simple information.[^recel]
- **Enquêter pour un client** sur une personne est une activité réglementée (CNAPS, code de la sécurité intérieure, art. L.621-1).

**Ailleurs.** Les États-Unis sont plus permissifs, le Royaume-Uni garde un RGPD proche du nôtre, l'Allemagne est stricte. La loi du lieu de la **personne visée** compte autant que la vôtre.

**Privé et forces de l'ordre.** Elles seules disposent des réquisitions, interceptions et perquisitions.

**Au-delà du droit.** Ne pas harceler, ne pas publier l'adresse de quelqu'un, ne pas manipuler, signaler les contenus illicites, ne pas conserver plus que nécessaire. Refuser d'identifier un lanceur d'alerte pour ceux qu'il accuse.

[^ikea]: Cass. crim., 30 avril 2024, n° 23-80.962, [texte de l'arrêt](https://www.dalloz-actualite.fr/document/crim-30-avr-2024-fs-b-n-23-80962) ; Dalloz actualité, [Principe de loyauté dans la collecte de données personnelles](https://www.dalloz-actualite.fr/flash/principe-de-loyaute-dans-collecte-de-donnees-personnelles).
[^recel]: Option Finance, [La chambre criminelle confirme que le recel peut porter sur des informations stratégiques](https://www.optionfinance.fr/entreprise-expertise/la-chambre-criminelle-de-la-cour-de-cassation-confirme-que-le-recel-peut-porter-sur-des-informations-strategiques-non-retranscrites-sur-un-support.html), 2026.

---


## Chapitre 3 — OPSEC : sécurité opérationnelle de l'investigateur

- **Threat model** : la protection dépend de l'adversaire. Un directeur financier n'a pas les moyens d'un réseau criminel.
- **Poste** : une VM ou un profil vierge par enquête, disque chiffré. Tails ou Whonix si la menace le justifie.
- **Réseau** : un VPN de confiance déplace la confiance, il n'anonymise pas. Utilisez son DNS.
- **Navigateur** : peu d'extensions, chacune vous distingue.

**Avatars (*sock puppets*).**

- Légende sobre, compte ancien, publications cohérentes, registre interne.
- Avatar neutre : paysage ou objet. Un visage généré par IA se repère de plus en plus, et prendre la photo d'une vraie personne est une usurpation.
- Observer seulement : créer un faux compte enfreint souvent les conditions de la plateforme, et tromper une personne peut être un délit.
- Téléphone et SIM dédiés, clôture documentée à la fin.

**Erreurs courantes.** LinkedIn ouvert sur son vrai profil, même VPN pour la vie privée et l'enquête, copier-coller entre VM et poste personnel, nom ou onglets visibles dans les captures remises au client.

**Limites :** l'OPSEC parfaite n'existe pas — chaque interaction en ligne laisse une trace potentielle. L'objectif n'est pas l'invisibilité totale mais la réduction du risque à un niveau acceptable pour la mission. L'investigateur qui surévalue sa sécurité est aussi dangereux que celui qui la néglige — le premier prend des risques en croyant être invisible.

---


## Chapitre 4 — Méthodologie, outillage et gestion de l'investigation

**Déroulé.** Cadrage, plan de collecte, collecte, traitement, corrélation, analyse, production, retour du client.

**Outils de gestion.**

- **Obsidian** : notes, un coffre chiffré par enquête.
- **Maltego** : graphe de liens. L'éditeur a racheté **Hunchly**, qui enregistre et hache chaque page visitée.
- **SingleFile**, **Auto Archiver** (Bellingcat) : capture gratuite.
- **Timeline Explorer** : lecture de grandes chronologies en CSV.

**Le pivot.** Un sélecteur mène à un autre. Les six principaux : nom, e-mail, pseudonyme, téléphone, photo, adresse.

**La préservation.** Capturer **avant** la disparition : page complète, adresse, date et heure, empreinte SHA-256, journal des manipulations. Devant un juge, un constat de commissaire de justice pèse davantage qu'une capture d'écran.

*Note sur les outils :* les principaux ont été revérifiés en décembre 2026. Des services ferment chaque mois, et des listes d'outils disparus sont tenues à jour.[^cimetiere] La méthode dure, l'outil se remplace.

> **🎯 MIRAGE — Épisode 1 :** Cadrage, 16 mai 2026. Cinq questions : (1) Delaunay contrôle-t-il des sociétés offshore ? (2) Des fonds y vont-ils depuis TechnoVert ? (3) Son patrimoine visible est-il cohérent avec ses revenus ? (4) La campagne contre Berthier est-elle coordonnée ? (5) Les images et la vidéo sont-elles fabriquées, et par qui ? Hors périmètre : la famille.

[^cimetiere]: Max Intel, [OSINT Tool Graveyard 2026](https://maxintel.org/osint-tool-graveyard-2026.html), inventaire vérifié en octobre et novembre 2026.

---
