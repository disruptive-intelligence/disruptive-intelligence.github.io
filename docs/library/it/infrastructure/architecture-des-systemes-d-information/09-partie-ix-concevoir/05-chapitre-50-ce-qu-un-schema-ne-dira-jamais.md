---
title: Chapitre 50 — Ce qu'un schéma ne dira jamais
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IX — Concevoir
  - index.md
---

Ce dernier chapitre évite de refermer le cours avec une confiance excessive.

#### 50.1 Le tableau visible / invisible

| Ce qu'un schéma montre | Ce qu'il ne montre pas |
|---|---|
| Les segments et les zones | Les procédures d'exploitation |
| Les pare-feu | Les règles réellement en place |
| Les serveurs | Ce qui s'y exécute vraiment |
| Les liens | Ce qui les traverse |
| Les flux dessinés | Les flux de dépendance |
| Les services | Les contraintes métier qui les ont produits |
| La redondance | Si elle a déjà été testée |
| Les composants | Les compétences pour les exploiter |
| L'agencement | Les décisions et les arbitrages |
| Le fonctionnement prévu | Les contournements en place depuis trois ans |
| Les versions, parfois | Les correctifs réellement appliqués |
| Un instant | L'histoire, et ce qui est en cours de migration |

Un schéma décrit un système. Il ne décrit ni l'organisation qui le tient, ni l'histoire qui l'a produit, ni l'écart entre l'intention et le réel.

#### 50.2 Les deux écarts symétriques

Certaines choses sont **dessinées et jamais construites**. On les repère parce qu'elles n'apparaissent dans aucun inventaire, aucun journal, aucune facture. D'autres sont **construites et jamais dessinées**. On les repère à un flux sans origine connue, ou à une machine qui répond et ne figure nulle part.

Le second écart est le plus fréquent, et le plus dangereux. Quelque chose existe, fonctionne, est exposé, et personne ne le connaît. C'est ce que l'on appelle un actif orphelin ou, quand un service l'a installé de son côté, de l'informatique parallèle.

#### 50.3 Comment on vérifie

Cinq méthodes se complètent. *Suivre un flux en vrai*, avec l'exploitation, révèle l'écart entre le chemin dessiné et le chemin réel ; comptez une demi-journée. *Comparer avec l'inventaire* révèle ce qui existe sans être dessiné. *Lire les règles de pare-feu* montre ce qui est réellement autorisé, et c'est souvent instructif. *Regarder les journaux* montre les flux qui existent vraiment. *Demander à quelqu'un d'ancien* donne l'histoire, les contournements et les raisons ; comptez une heure.

La dernière a sans doute le meilleur rendement, et reste la moins pratiquée. Une heure de conversation avec quelqu'un présent depuis dix ans apprend souvent plus que des jours de lecture.

#### 50.4 La phrase de clôture

> **Une architecture dessinée n'est pas une architecture réelle.**

Devant un schéma qui semble complet, demandez-vous de combien il ne l'est pas. Devant un schéma à jour, cherchez la date et ce qui a changé depuis. Devant un schéma vrai, rappelez-vous qu'il représente une intention, et vérifiez ce qui a été construit. Devant un schéma neutre, demandez pour qui il a été fait.

#### 50.5 🔬 Mini-lab 14 — Dessiner l'architecture de votre organisation

Comptez deux heures. L'objectif est de produire un schéma, puis de lister ce qu'il tait.

1. Dessinez à la main, sur une page, l'architecture de votre organisation ou d'un service que vous connaissez.
2. Appliquez les sept passes du chapitre 36 à *votre* schéma.
3. Listez les éléments de l'annexe H qui n'y figurent pas.
4. Écrivez les trois questions que vous ne savez pas trancher.
5. Allez les poser.

Vous ferez presque certainement plusieurs découvertes, dont au moins un flux ou un composant dont vous ignoriez l'existence. Conservez ce schéma avec précaution : comme on l'a vu au [chapitre 5](../01-partie-i-lire-un-systeme-d-information/05-chapitre-5-les-grandes-zones.md), il est utile aussi à un attaquant. Et si vous travaillez pour une organisation, assurez-vous d'avoir le droit de le produire et de l'emporter.

#### 50.6 🔴 FIL ROUGE — décembre 2025 : ce qu'Amélie a compris

Le 19 décembre, Amélie remet à Claire Nadeau un document de deux pages. Il ne contient aucun inventaire.

La première page est le schéma redessiné. C'est celui de mars 2023, avec des ajouts au crayon : la résolution de noms, l'annuaire relié à tout, la synchronisation d'horloge, le réseau d'administration, les 620 postes, les 180 nomades, la passerelle d'accès distant, le site de Nantes, les postes des prestataires, la collecte de journaux, et une zone marquée d'un point d'interrogation : *services en ligne, nombre inconnu*.

La seconde page dit ce que le schéma ne montre pas : vingt-trois lignes, et chacune est une question sans réponse.

« C'est la première fois en trois ans que je vois ce document », lui dit Claire en le lisant.

Amélie a écrit en conclusion :

> *Le schéma de mars 2023 n'était pas faux. Il montrait ce que quelqu'un avait choisi de montrer, à un moment, pour une raison. Mon travail ne consiste pas à le corriger. Il consiste à savoir de combien il s'écarte de ce qui existe, et à écrire cet écart.*

Le 5 janvier 2026, sa mission d'inventaire démarre. Elle sait ce qu'elle regarde.

#### Ce que vous savez faire à la fin du cours

**Lire.** Vous savez poser les quatre questions du lecteur, appliquer les sept passes et produire une lecture d'une page. Vous distinguez les trois familles de flux et savez lesquelles arrêtent un service. Vous suivez une requête en douze étapes, et vous reconnaissez une strate ancienne ou un point de rupture que rien ne signale.

**Comprendre.** Vous savez dire ce qu'un composant résout et ce qu'il coûte, à partir de quelle contrainte il devient nécessaire, et quel arbitrage a produit une architecture. Vous savez construire l'arbre de dépendance d'un service, et dire où l'on peut agir.

**Concevoir et critiquer.** Vous savez chiffrer des contraintes, proposer une architecture à la mesure de ce que l'organisation sait exploiter, écrire un registre des compromis, et critiquer en six points sans recommander plus d'une action.

**Savoir ce que l'on ne sait pas.** Vous savez lister ce qu'un schéma ne dit pas, et poser trois questions plutôt que rendre un jugement.

Ce cours ne vous a pas appris à dimensionner, à choisir un produit, à administrer un composant ni à concevoir un système à forte contrainte. Ces métiers existent et s'apprennent ailleurs. Et seule la pratique donne le reste : pressentir ce qui va casser, se souvenir des architectures que l'on a vues échouer, et avoir la patience de demander l'histoire avant de juger.

---


## Cas de synthèse

Trois cas réunissent tout le cours : lire un schéma périmé, diagnostiquer une panne, concevoir un service. Faites-les par écrit avant de lire les corrigés.

Chaque cas se termine par un barème, qui note des *comportements* et non des réponses. Il récompense le fait de poser la bonne question, de dater un schéma ou de relever une absence. Dans le cas de conception, plusieurs architectures sont défendables : une proposition différente du corrigé, qui énonce clairement la contrainte privilégiée et la contrainte dégradée, obtient tous les points. À l'inverse, une identification formulée avec certitude alors que rien ne la prouve en perd, même si elle est juste.
