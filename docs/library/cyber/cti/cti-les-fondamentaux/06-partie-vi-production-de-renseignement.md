---
title: Partie VI — Production de renseignement
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - index.md
---

*La partie la plus opérationnelle : comment écrire les livrables CTI — du flash alert au rapport stratégique annuel.*

---


## Chapitre 26 — Les produits CTI : formats, audiences, temporalités

Cartographie complète des livrables CTI. Le **flash alert** (urgence — 0-day exploitée, campagne active ciblant l'organisation, fuite de données confirmée) : 1 page maximum, faits + impact + actions immédiates, diffusion sous 1-2 heures, audience : toute l'équipe sécurité. Le **daily/weekly brief** (résumé des menaces pertinentes de la période) : 1-2 pages, tendances + incidents notables + CVE exploitées + IoC pertinents, audience : SOC manager, RSSI. La **note tactique** (analyse de TTP avec détections) : 3-5 pages, mapping ATT&CK + procédures spécifiques + règles Sigma + recommandations de hunting, audience : analystes SOC, hunters, ingénieurs de détection. Le **rapport de campagne** (analyse approfondie d'une campagne) : 10-20 pages, acteur + TTP + IoC + victimologie + timeline + attribution + recommandations, audience : équipe sécurité, pairs communautaires. Le **profil d'acteur** (dossier complet) : document vivant, 15-30 pages, toutes les composantes du Ch.15, audience : référence long terme, communauté. Le **rapport stratégique** (évaluation de menace sectorielle) : 5-10 pages, tendances + acteurs + risques + recommandations business, audience : RSSI, direction, board. L'**évaluation de risque basée sur la menace** : 5-10 pages, menaces concrètes × exposition × recommandations priorisées, audience : RSSI, risk managers.

**Choisir le format en partant de la fin.** Imaginez le lecteur juste après sa lecture. S'il doit se lever et couper un serveur, écrivez une alerte d'une page. S'il doit écrire une règle, une note tactique. S'il doit décider d'un budget dans trois semaines, un rapport stratégique court. S'il doit retrouver l'information dans un an, un profil d'acteur. Le contenu peut provenir de la même enquête ; c'est le geste attendu qui commande la forme.

---


## Chapitre 27 — Rédiger une note analytique CTI

### 27.1 La structure

**Résumé exécutif** (5 lignes maximum) : conclusion principale + niveau de confiance + implication + action recommandée. C'est souvent le seul élément lu par le décideur — il doit être autonome. Exemple : « Nous évaluons avec un niveau de confiance modéré que UNC-VOLT est lié au GRU (Sandworm). L'acteur cible systématiquement les opérateurs d'énergie européens avec un objectif de pré-positionnement dans les réseaux SCADA. Nous recommandons le déploiement des détections jointes en annexe et un audit de segmentation IT/OT dans les 30 jours. »

**Contexte :** pourquoi cette note, quel événement déclencheur, quel PIR adressé, quelles sources consultées, et quelles limitations (qu'est-ce que l'analyste n'a PAS pu vérifier).

**Faits observés :** chaque fait avec sa source et son évaluation de fiabilité (cotation Admiralty). La distinction fait/déduction est explicite.

**Analyse :** hypothèses testées (ACH ou équivalent), corrélations multi-sources, raisonnement explicite (pas juste les conclusions — le chemin qui y mène). Le lecteur doit pouvoir évaluer la qualité du raisonnement, pas seulement la conclusion.

**Conclusions :** avec niveaux de confiance explicites pour chaque affirmation clé. Les inconnues sont documentées.

**Implications et recommandations :** actions priorisées — techniques (IoC, détections Sigma, hunts), organisationnelles (posture, audit, formation), et stratégiques (communication, notification, budget).

**Annexes :** IoC complets (format STIX si possible), mapping ATT&CK, captures d'écran horodatées, références des sources.

### 27.2 La discipline rédactionnelle

Phrases courtes (une idée par phrase). Pas de jargon non défini (chaque acronyme est développé à sa première occurrence). Chaque affirmation est sourcée (entre parenthèses ou en note). Chaque conclusion est qualifiée par un niveau de confiance. Le test de la note : si le résumé exécutif est lu seul, donne-t-il au décideur ce dont il a besoin pour agir ? Si la réponse est non, le résumé doit être réécrit.

**Une réécriture, étape par étape.** Voici une phrase de premier jet : *« Il est indubitable que des hackers chinois sophistiqués ont potentiellement compromis de nombreuses entreprises du secteur via des techniques avancées. »*

Elle se contredit, puisque « indubitable » et « potentiellement » s'annulent. Elle ne compte rien : combien, sur quelle période ? « Sophistiqués » et « avancées » remplacent une description. « Hackers chinois » mélange une nationalité et un commanditaire. Reprenons : *« Quatre entreprises du secteur ont signalé depuis juin une intrusion par le même modèle de passerelle VPN. Deux présentent le même fichier déposé. Nous jugeons probable qu'un même acteur soit à l'origine de ces deux cas. Nous ne disposons d'aucun élément suffisant sur son origine. »* Le texte est plus sobre et beaucoup plus inquiétant, parce qu'on y croit.

---


## Chapitre 28 — Rédiger un profil d'acteur et cartographier une campagne

### 28.1 Le profil d'acteur comme document vivant

Un profil d'acteur n'est pas un rapport ponctuel — c'est un document vivant mis à jour à chaque nouvelle information. La structure est celle du Ch.15 (identité, sponsor, objectifs, victimologie, TTP, outils, infrastructure, campagnes, évolution). Chaque section est datée et sourcée. Les mises à jour sont versionnées (v1.0 lors de la création, v1.1 après enrichissement communautaire, v2.0 après attribution révisée). Le profil est stocké dans le TIP (OpenCTI) avec les relations vers les IoC, les campagnes, et les malwares associés.

### 28.2 Le rapport de campagne

Le rapport de campagne reconstitue et documente une série d'incidents liés. La timeline (de la première activité observée à la dernière — avec les lacunes explicites), le mapping des victimes (qui a été touché, dans quel ordre, avec quel vecteur — la victimologie est le cœur du rapport), l'infrastructure (domaines, IP, certificats — et leur évolution dans le temps), les TTP (cohérence ou variations entre incidents), et l'attribution (avec son niveau de confiance et ses limitations). Le rapport de campagne est le livrable de référence pour la communauté — il est partagé via l'ISAC ou en TLP:GREEN/AMBER pour que d'autres organisations puissent se protéger.

**La chronologie montre aussi ce que l'on n'a pas vu.** Alignez les victimes par date et laissez les trous apparents. Une activité en mars, rien en avril ni en mai, une reprise en juin. L'attaquant s'est-il arrêté, ou les victimes du printemps n'ont-elles rien remarqué ? Écrivez les deux possibilités. Une ligne continue tracée à travers le vide ferait croire à une connaissance que personne ne possède.

---


## Chapitre 29 — Étude critique de livrables CTI

*Ce chapitre examine des exemples de livrables CTI — bons et mauvais — pour développer le sens critique rédactionnel de l'analyste.*

### 29.1 Ce qui fait un bon rapport CTI

Un bon rapport CTI : pose une question de renseignement claire (pas « voici ce qu'on a trouvé » mais « voici la réponse à votre question »), distingue explicitement les faits, les déductions, et les hypothèses, qualifie chaque conclusion par un niveau de confiance, source chaque affirmation, présente les hypothèses alternatives testées (pas juste la conclusion retenue — le lecteur doit voir que les alternatives ont été considérées), documente les limitations et les inconnues, et formule des recommandations actionnables (pas « soyez vigilants » mais « déployez la règle Sigma suivante sur les postes d'ingénieurs OT »).

### 29.2 Les erreurs rédactionnelles les plus fréquentes

**L'affirmation sans niveau de confiance :** « UNC-VOLT est un groupe du GRU. » → pas de qualification. Devrait être : « Nous évaluons avec un niveau de confiance modéré que UNC-VOLT est lié au GRU, basé sur... ». **La confusion IoC = renseignement :** un rapport qui liste 200 hash sans contexte n'est pas du renseignement — c'est un dump de données. **Le résumé qui ne résume pas :** un résumé exécutif de 2 pages avec du jargon technique n'est pas un résumé. **L'attribution sur un seul indice :** « un domaine C2 est hébergé sur le même ASN qu'une campagne Sandworm précédente → donc c'est Sandworm » — un ASN est partagé par des milliers de clients, ce n'est pas un indice d'attribution. **Le rapport alarmiste sans évidences :** « MENACE CRITIQUE — votre organisation est ciblée par un APT étatique » basé sur un post de forum non vérifié.

### 29.3 Exercice d'analyse critique

Voici trois extraits inventés, écrits dans le style de ce que l'on rencontre. Lisez chacun d'eux et cherchez ce qui manque avant de regarder le commentaire.

**Extrait 1.** *« Notre équipe a identifié une campagne massive attribuée à un acteur étatique. 214 adresses IP malveillantes sont jointes. Les organisations doivent rester vigilantes. »*

« Massive » n'est pas mesuré. L'attribution n'est ni motivée ni accompagnée d'un niveau de confiance. Les 214 adresses n'ont pas de date, donc on ignore si elles sont encore actives. « Rester vigilantes » n'indique aucun geste. Pour l'améliorer, il faudrait le nombre de victimes confirmées, la période, trois raisons à l'appui de l'attribution et une recherche précise à lancer dans les journaux.

**Extrait 2.** *« Entre le 3 et le 19 octobre, nous avons traité cinq intrusions chez des cabinets d'architectes. Dans les cinq cas, l'accès provenait d'un compte de prestataire sans second facteur. Dans quatre cas, un outil de prise en main à distance a été installé sous le nom d'un pilote d'imprimante. Nous estimons probable un acteur unique. Notre confiance est modérée, car le cinquième cas diffère. »*

Voici un bon texte. Les faits sont comptés et datés, l'exception est annoncée au lieu d'être cachée, la probabilité et la confiance sont séparées. Il lui manque surtout la recommandation, que l'on devine : chercher ce faux pilote et imposer le second facteur aux prestataires.

**Extrait 3.** *« Le groupe utilise PowerShell et des tâches planifiées, comme le groupe Z. Il opère de 8 h à 17 h, heure de Pékin. Il s'agit donc du groupe Z. »*

Le mot « donc » fait tout le travail. PowerShell et les tâches planifiées appartiennent à presque tout le monde. Les horaires correspondent aussi à ceux d'autres pays du même fuseau, et un attaquant peut choisir les siens. La conclusion n'est peut-être pas fausse, mais elle n'est pas démontrée. Une version honnête dirait : « Ces éléments sont compatibles avec le groupe Z, sans le distinguer d'autres groupes. »

L'exercice le plus instructif consiste à appliquer ces critiques à votre propre rapport du mois dernier. C'est là que l'analyste cesse d'être un consommateur de rapports pour devenir un producteur.

---
