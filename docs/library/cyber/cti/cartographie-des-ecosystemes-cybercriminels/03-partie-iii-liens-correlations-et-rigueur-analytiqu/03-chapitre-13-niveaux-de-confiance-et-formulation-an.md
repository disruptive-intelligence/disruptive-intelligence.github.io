---
title: Chapitre 13 — Niveaux de confiance et formulation analytique
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie III — Liens, corrélations et rigueur analytique
  - index.md
---

## 13.1 Hypothèses concurrentes et ACH

L'Analysis of Competing Hypotheses (ACH) est une méthode structurée développée par Richards Heuer pour la CIA, conçue pour contrer le biais de confirmation. Le principe est de formuler plusieurs hypothèses mutuellement exclusives, puis de tester systématiquement chaque donnée disponible contre toutes les hypothèses — pas seulement contre l'hypothèse préférée. On cherche à **réfuter** : l'hypothèse retenue est celle qui a le moins d'éléments contre elle, pas celle qui en a le plus pour elle.

Dans le contexte de la cartographie d'écosystèmes, les hypothèses concurrentes portent typiquement sur l'attribution (qui est derrière l'attaque ?), la motivation (pourquoi cette cible ?), et la structure (quel est le lien entre les acteurs ?).

**Les huit étapes de Heuer :**[^heuer]

1. Lister toutes les hypothèses raisonnables, à plusieurs, sans se limiter aux évidentes.
2. Lister les éléments et arguments pour et contre, y compris les **absences** (ce qu'on devrait voir et qu'on ne voit pas).
3. Construire la matrice, et la remplir **élément par élément**, en travers : cet indice est-il compatible avec H1, H2, H3 ? Un indice compatible avec tout ne sert à rien.
4. Affiner la matrice : retirer les éléments sans valeur de diagnostic, reformuler les hypothèses.
5. Conclure provisoirement en essayant d'éliminer des hypothèses, non de confirmer la préférée.
6. Tester la sensibilité : si l'indice clé était faux ou trompeur, la conclusion tiendrait-elle ?
7. Rendre compte de **toutes** les hypothèses et de leur probabilité relative.
8. Fixer les signaux qui feraient changer d'avis.

**Une aide, pas une machine à vérité.** Les études sont décevantes : sur des analystes professionnels, l'ACH n'a pas réduit de façon nette le biais de confirmation et a parfois rendu les jugements moins cohérents.[^ach-dhami] Son intérêt est ailleurs : elle oblige à écrire les hypothèses rejetées et rend le raisonnement relisible. Deux erreurs la vident de son sens : compter les croix comme des votes, et oublier l'hypothèse de la tromperie. Voir [le cours CTI](../../cyber-threat-intelligence-analyser-et-reduire-l-incertitude/02-partie-ii-le-metier-d-analyste/03-chapitre-8-les-techniques-d-analyse-structuree.md#82-lanalyse-dhypotheses-concurrentes).

## 13.2 Grille de cotation

fiabilité de la source × crédibilité de l'information

Le système standard de cotation du renseignement (dit « de l'Amirauté », repris par l'OTAN et par la communauté CTI)[^admiralty] évalue chaque information sur deux axes indépendants.

La **fiabilité de la source** se note de A à F. Elle juge l'émetteur, d'après ce que l'on sait de lui :

- **A** — Source dont la fiabilité ne fait pas de doute (constat technique que l'on a fait soi-même, décision de justice)
- **B** — Source généralement fiable (éditeur CTI reconnu, base commerciale de référence)
- **C** — Source assez fiable (rapport d'un chercheur indépendant, information recoupée partiellement)
- **D** — Source pas toujours fiable (acteur anonyme dont certaines annonces passées se sont révélées fausses)
- **E** — Source peu fiable (source déjà prise à mentir ou à fabriquer)
- **F** — Fiabilité non évaluable (source inconnue ou première utilisation : c'est la note **par défaut** d'un pseudo ou d'un blog que l'on découvre)

La **crédibilité de l'information** se note de 1 à 6. Elle juge le contenu, d'après ce que l'on peut recouper :

- **1** — Confirmée par d'autres sources indépendantes
- **2** — Probablement vraie (cohérente avec d'autres informations, logique)
- **3** — Peut-être vraie (pas de contradiction mais pas de confirmation)
- **4** — Douteuse (possible, mais peu logique ou peu compatible avec le reste)
- **5** — Improbable (contredit par la majorité des autres sources)
- **6** — Véracité non évaluable

**Coter le fait, pas l'outil.** Une même source livre des informations de valeur inégale, et c'est là que se commettent la plupart des erreurs.

Prenons un **enregistrement RDAP ou WHOIS**. La date de création est fiable (A2). Le nom du titulaire est une simple *déclaration* : il peut être faux ou volé, et reste en F6 tant qu'on n'a rien recoupé.

La **blockchain** appelle la même distinction. Que la transaction ait eu lieu est certain (A1). Que cette adresse appartienne à tel groupe est l'opinion d'un éditeur (B3, rarement mieux).

Pour un **message de forum**, que le message existe et ait été posté par ce compte vaut A1 si on l'a vu soi-même. Que son contenu soit vrai vaut F6, puis D3 quand on connaît le vendeur. Un **rapport d'éditeur reconnu** mérite B2 pour ce qu'il a observé chez ses clients, B3 pour ce qu'il en déduit. Un **article de blog anonyme** reste en F6, quel que soit son ton.

**Les deux notes sont indépendantes.** Une source médiocre peut dire vrai (E2), une excellente source se tromper (A4). Si toutes les cotations d'un rapport sont sur la diagonale A1, B2, C3, l'analyste a coté une impression, deux fois.

## 13.3 Formulation prudente

Le vocabulaire de l'analyste reflète sa rigueur. Il doit surtout séparer trois choses que les rapports mélangent sans cesse :

- **la cotation** (B2) juge une *information* ;
- **la probabilité** (« probable », « très improbable ») juge un *événement* ou une hypothèse ;
- **la confiance** (faible, modérée, élevée) juge la *solidité du raisonnement* : nombre et qualité des sources, contradictions, angles morts.

On peut donc écrire : « il est probable (55 à 75 %) que l'affilié ait agi seul ; confiance faible, car nous n'avons qu'une source ». Écrire « confiance élevée (B2) » mélange les deux échelles et ne veut rien dire. Voir [le cours CTI](../../cyber-threat-intelligence-analyser-et-reduire-l-incertitude/02-partie-ii-le-metier-d-analyste/04-chapitre-9-calibrer.md#91-confiance-probabilite-gravite-trois-axes-independants).

Les **formulations utiles** annoncent leur degré de certitude. « Les données suggèrent que… » convient à une hypothèse encore fragile. « Il est probable que… » suppose que l'échelle de probabilité soit jointe au rapport. « Selon notre hypothèse principale… » oblige à citer les autres. « Nous n'avons pas pu établir si… » nomme un angle mort, ce que trop peu de rapports font.

Les formulations à proscrire incluent « kr0n0s_ops est le cybercriminel X » (affirmation d'identité sans nuance), « le groupe Y a attaqué Z » (attribution catégorique), « les preuves montrent que... » (l'analyste CTI ne produit pas des preuves au sens judiciaire), et « il est certain que... » (la certitude est réservée aux faits constatés, jamais à une attribution).

La bonne formulation est : « Plusieurs indices indépendants (même adresse e-mail dans le WHOIS historique et dans une base de forum, pseudo peu courant, profil linguistique et horaires cohérents) rendent probable que les comptes kr0n0s_ops sur XSS, GitHub et Telegram soient contrôlés par la même entité. Confiance modérée : aucun message signé ne le confirme. L'identité réelle de cette entité n'a pas pu être établie dans le cadre de cette investigation. »

## 13.4 Ce que l'on sait, ce que l'on estime, ce que l'on suppose, ce que l'on ne sait pas

Le rapport d'analyse doit distinguer explicitement quatre catégories de connaissances.

**Ce que l'on sait** (faits constatés, reposant sur des informations bien cotées) : les domaines, les IP, les hash de malware, les transactions blockchain, l'*existence* des messages observés sur les forums. Ce sont des données vérifiables.

**Ce que l'on estime** (conclusions tirées d'une convergence d'indices, avec leur probabilité et leur confiance) : l'attribution des comptes à un même acteur, l'identification des rôles dans l'écosystème, la reconstitution de la chaîne d'attaque. Ce sont des interprétations documentées.

**Ce que l'on suppose** (hypothèses non confirmées, confiance faible) : la motivation de l'attaque (purement financière vs para-étatique), la localisation géographique de l'acteur, les liens avec des entités étatiques. Ce sont des pistes exploratoires.

**Ce que l'on ne sait pas** (angles morts explicites) : l'identité réelle de l'acteur, le périmètre exact de l'exfiltration, l'existence d'autres affiliés ciblant la même entreprise, la structure interne de l'opérateur RaaS. Documenter les angles morts est aussi important que documenter les résultats.

## 13.5 Fil rouge — NEXUS : conclusions intermédiaires formalisées

> **🔍 NEXUS — Épisode 13**
>
> Samira formalise les conclusions intermédiaires de l'investigation selon le cadre ACH.
>
> **Hypothèses concurrentes :**
>
> - **H1** — kr0n0s_ops est un affilié RaaS purement criminel qui a ciblé Énergis par opportunisme (l'accès était disponible, le prix attractif, le secteur énergie paie souvent).
> - **H2** — kr0n0s_ops est un affilié instrumentalisé par un acteur para-étatique (il a été orienté vers cette cible spécifique, consciemment ou non, pour servir des intérêts géopolitiques).
> - **H3** — kr0n0s_ops est un proxy direct d'un service de renseignement utilisant le modèle RaaS comme couverture.
>
> **Évidences discriminantes :**
>
> - Le ciblage OT/énergie : compatible avec H1 (certains affiliés se spécialisent dans l'industrie), H2, et H3. Non discriminant.
> - Le timing géopolitique : compatible avec H2 et H3, compatible aussi avec H1 (coïncidence, et l'actualité est toujours tendue quelque part). Faiblement discriminant.
> - La coordination médiatique (blog de façade) : peu compatible avec H1 (inhabituel pour un affilié opportuniste), compatible avec H2 et H3. Modérément discriminant.
> - Le flux financier vers le wallet para-étatique : compatible avec H2 et H3, peu compatible avec H1. Mais le lien est indirect (via mixer) et repose sur l'étiquette d'un seul éditeur (confiance faible). Faiblement discriminant en l'état.
> - **L'élément absent :** aucun signe de prépositionnement discret dans le réseau OT, aucune collecte de renseignement avant le chiffrement. H3 aurait dû en laisser. Discriminant contre H3.
> - **L'hypothèse de la tromperie :** le blog a-t-il été monté pour faire croire à une main étatique ? À garder ouverte : la mise en scène coûte peu, et profite à l'extorsion.
>
> **Conclusion intermédiaire :** H1 reste l'hypothèse la moins contredite, et la plus simple. H2 est plausible mais manque de données discriminantes. H3 est peu soutenue en l'état (aucune preuve de commandement étatique direct). Recommandation : poursuivre l'investigation, notamment sur le flux financier et sur le profil de ghost_access (l'IAB qui a vendu l'accès — a-t-il ciblé spécifiquement Énergis, ou vendait-il tous les accès énergie à qui voulait bien les acheter ?).

[^heuer]: Richards J. Heuer Jr., [Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/), CIA, chapitre 8.
[^ach-dhami]: Dhami, Belton et Mandel, [The "analysis of competing hypotheses" in intelligence analysis](https://strathprints.strath.ac.uk/69049/), 2019.
[^admiralty]: SANS, [le système de cotation de l'Amirauté appliqué à la CTI](https://www.sans.org/blog/enhance-your-cyber-threat-intelligence-with-the-admiralty-system).

---
