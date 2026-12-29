---
title: Chapitre 5 — Outils et méthodologie de cartographie
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - 'Partie I — Fondations : penser en écosystème'
  - index.md
---

## 5.1 Maltego — le graphe relationnel automatisé

Maltego est la plateforme de référence pour la cartographie relationnelle en CTI et OSINT. Développé par Maltego Technologies GmbH (Munich), il est utilisé aussi bien par les équipes CTI d'entreprise que par les forces de l'ordre et les services de renseignement.

**Fonctionnement.** Maltego repose sur un concept central : les transforms. Une transform est un module de requête qui prend une entité en entrée (un domaine, une IP, un email, un pseudo, un hash de malware) et produit des entités liées en sortie (les sous-domaines d'un domaine, les IP associées, les autres domaines enregistrés avec le même email, etc.). L'analyste construit son graphe en enchaînant les transforms : il entre un point de départ, lance les transforms pertinentes, et le graphe s'enrichit automatiquement.

Les transforms disponibles dépendent des data partners intégrés : Maltego propose en standard des transforms pour DNS, WHOIS, Shodan, VirusTotal, Have I Been Pwned, et de nombreuses autres sources. Des transforms spécialisées sont disponibles pour des sources premium (DomainTools, Recorded Future, Censys, BuiltWith, etc.). En 2025-2026, Maltego a élargi sa plateforme vers un modèle intégré : Maltego Graph (le graphe desktop classique et sa version navigateur), Maltego Search (OSINT rapide), Maltego Monitor (surveillance de réseaux sociaux), et Maltego Evidence (collecte et préservation de preuves numériques).

**Tarification** (décembre 2026, à revérifier).[^maltego-prix] Le plan *Basic* est gratuit et donne accès à Maltego Graph en édition communautaire, avec 200 crédits par mois. Une variante *Basic+*, gratuite elle aussi, monte à 1 000 crédits, sur demande, pour certains profils éligibles. Les plans payants commencent à 3 000 euros par an pour *Entry* et à 7 500 euros pour *Professional*, qui ouvre un accès plus large aux données commerciales. *Enterprise*, destiné aux équipes, est sur devis.

Les anciennes licences Classic, XL et Pro qu'on trouve encore dans les tutoriels n'existent plus. Avant un usage professionnel de l'édition gratuite, relire ses conditions d'utilisation.

**Forces :** automatisation de l'enrichissement, visualisation immédiate du graphe, écosystème de transforms extensible, collaboration entre analystes, intégration avec de nombreuses sources de données.

**Limites :** les résultats des transforms sont bruts et nécessitent une validation humaine systématique (un transform peut retourner des faux positifs ou des données obsolètes), les transforms premium sont coûteuses (chaque data partner a sa propre tarification), la qualité du résultat dépend directement de la qualité des sources interrogées, et le graphe peut devenir rapidement illisible avec trop d'entités sans nettoyage régulier.

> **Bonne pratique :** Ne jamais lancer toutes les transforms d'un coup sur une entité (le « Run All Transforms » est le piège du débutant). Choisir les transforms pertinentes en fonction de la question analytique. Valider chaque résultat avant de pivoter dessus. Un graphe Maltego est un outil exploratoire, pas un verdict.

## 5.2 Gephi — l'analyse de réseau avancée

Gephi est un logiciel open source d'analyse et de visualisation de réseaux, particulièrement adapté aux grands jeux de données que Maltego gère difficilement.

**Quand utiliser Gephi plutôt que Maltego :** lorsque le graphe dépasse plusieurs centaines de nœuds et que l'analyse visuelle dans Maltego devient confuse, lorsque l'objectif est de calculer des métriques de réseau formelles (centralité, betweenness, détection de communautés, densité), ou lorsque l'analyste veut produire des visualisations publication-ready avec un contrôle fin sur le layout et le style.

**Fonctionnement.** Gephi importe des données structurées (fichiers CSV de nœuds et d'arêtes, fichiers GEXF, GraphML, ou export depuis Maltego) et permet d'appliquer des algorithmes de layout (ForceAtlas2 est le plus courant pour les réseaux sociaux et criminels, Yifan Hu pour les très grands graphes), de calculer des métriques (degree centrality pour les hubs, betweenness centrality pour les brokers, modularity pour la détection de communautés), et de filtrer visuellement (par attribut, par métrique, par composante connectée).

![Grand graphe social : un noyau dense, des grappes périphériques et de nombreux nœuds isolés](../../../../assets/cartographie-des-ecosystemes-cybercriminels-reseau-gephi.webp)

*Un grand graphe bien mis en page : les métadonnées des archives de la Société des Nations. Les communautés et les nœuds de liaison se voient d’un coup d’œil. Image : Martin Grandjean, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Social_Network_Analysis_Visualization.png), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Forces :** gratuit et open source, puissant sur les grands graphes (des dizaines de milliers de nœuds), calcul de métriques statistiques, visualisation sophistiquée.

**Limites :** pas d'enrichissement automatique (contrairement à Maltego, Gephi ne va pas chercher de données — il analyse des données déjà collectées), courbe d'apprentissage non négligeable, interface moins intuitive que Maltego pour l'investigation interactive, développement ralenti ces dernières années (la communauté reste active mais les mises à jour majeures sont rares).

## 5.3 Obsidian et i2 Analyst's Notebook — la structuration de la connaissance

**Obsidian** est un outil de notes liées (knowledge graph) de plus en plus utilisé par les analystes CTI pour structurer leur investigation en cours de route. Chaque note est un fichier Markdown, les notes se lient entre elles par des liens wiki, et le graphe de connaissances qui en résulte permet de naviguer visuellement entre les entités, les observations, et les hypothèses.

L'avantage d'Obsidian pour l'investigation CTI est la flexibilité : l'analyste peut créer une note par entité (une note pour kr0n0s_ops, une pour l'hébergeur moldave, une pour le wallet Bitcoin), ajouter des métadonnées (tags, dates, niveaux de confiance), et relier les notes au fil de l'investigation. Le graphe Obsidian sert de « mémoire structurée » de l'investigation — complémentaire au graphe Maltego qui est l'outil d'exploration. Obsidian est gratuit, y compris en usage professionnel depuis février 2025 ; seules la synchronisation et la publication sont payantes.[^obsidian-licence] Les notes restent des fichiers locaux, un atout pour une enquête sensible, à condition de chiffrer le disque et de se méfier des extensions communautaires, qui lisent tout le coffre.

**i2 Analyst's Notebook** (longtemps IBM, vendu à Harris Computer en 2022) est la référence historique dans les forces de l'ordre et les services de renseignement pour la production analytique formelle. Il permet de construire des graphes relationnels, des chronologies, et des analyses de flux financiers avec un formalisme rigoureux et une production de rapports « court-ready » (acceptables comme pièces dans une procédure judiciaire). L'outil est commercial et son coût est significatif (plusieurs milliers d'euros par licence), ce qui le réserve principalement aux organisations institutionnelles.

**Alternatives et compléments :** yEd (gratuit, pour des graphes simples et des organigrammes), draw.io/diagrams.net (gratuit, en ligne, pour des schémas rapides), Miro ou Excalidraw (pour le brainstorming visuel collaboratif), et les notebooks Jupyter avec NetworkX (pour l'analyse programmatique en Python).

**OpenCTI et MISP** méritent une place à part : ils stockent entités et relations au format STIX 2.1, donc réutilisables et partageables, là où un graphe Maltego meurt souvent avec l'enquête. Le bon enchaînement : explorer dans Maltego, raisonner dans Obsidian, capitaliser dans OpenCTI.

## 5.4 Outils blockchain

L'analyse des flux financiers en cryptomonnaie est une composante essentielle de la cartographie d'écosystèmes criminels. Les outils se répartissent en deux catégories : les outils gratuits ou à faible coût accessibles aux analystes, et les plateformes professionnelles utilisées par les forces de l'ordre et les institutions financières.

**Outils accessibles.** Pour Bitcoin, **mempool.space** est un explorateur libre qui signale en plus les défauts de confidentialité d'une transaction. Les autres blockchains ont chacune le leur : Etherscan pour Ethereum, BscScan, Polygonscan ou Solscan pour les suivantes, Blockchair pour en interroger plusieurs. **Tronscan** est devenu indispensable, l'USDT sur Tron étant le support de prédilection du blanchiment (voir Ch.20).

Deux familles d'outils aident ensuite à interpréter. **Arkham** rattache des adresses à des entités connues, en accès gratuit avec options payantes ; ses étiquettes sont utiles comme pistes, pas comme preuves. **Breadcrumbs** et **MetaSleuth** dessinent un graphe de transactions à partir d'une adresse.

**OXT.me** a longtemps été la référence gratuite pour Bitcoin. Il est hors ligne depuis avril 2024, disparu avec la saisie de l'infrastructure de Samourai Wallet, dont il dépendait.[^oxt-fin] Les tutoriels qui s'appuient sur lui sont périmés.

**Plateformes professionnelles.** Chainalysis (Reactor), TRM Labs, Elliptic et Crystal Intelligence dominent le marché. Leur valeur n'est pas dans le graphe mais dans la base d'attribution : des adresses rattachées à des services, à des sanctions, à des groupes. Elles suivent les fonds à travers les ponts et les échanges décentralisés, coûtent plusieurs dizaines de milliers d'euros par an et s'adressent surtout aux institutions, aux banques et aux plateformes. Deux éditeurs peuvent attribuer différemment la même adresse : leurs chiffres ne se comparent pas, et ne s'additionnent pas.

**Limites communes.** Tous ces outils reposent sur des heuristiques de clustering dont la fiabilité a été mesurée, et elle est moins bonne qu'on ne le croit (voir Ch.10). Le traçage à travers les ponts progresse vite, mais reste imparfait. Monero résiste largement. Les résultats doivent toujours être considérés comme des indicateurs, pas comme des preuves — l'attribution finale nécessite des données off-chain (données KYC des exchanges obtenues par réquisition judiciaire).

## 5.5 Outils OSINT applicables

Sans reproduire le contenu d'un cours OSINT dédié, il est utile de rappeler les techniques OSINT spécifiquement pertinentes pour la cartographie d'écosystèmes cybercriminels.

Tout commence en général par le domaine. Le **WHOIS historique** (DomainTools, SecurityTrails, WhoisXMLAPI) reste précieux : les données courantes, servies par RDAP, sont presque toujours masquées, mais les données anciennes peuvent révéler des erreurs OPSEC passées, comme un email réel, un nom ou une organisation. **Certificate Transparency** (crt.sh, Censys) le complète, puisque les certificats SSL/TLS émis pour un domaine sont publics et historisés. Ils peuvent révéler des sous-domaines cachés, des certificats multi-domaines qui listent plusieurs noms d'un même exploitant, et des patterns d'infrastructure.

Vient ensuite l'acteur. La **recherche de pseudos** (Sherlock, Namechk, WhatsMyName) vérifie si un pseudo apparaît sur d'autres plateformes : réseaux sociaux, GitHub, forums. Les **bases de données de breaches** (DeHashed, IntelX, Snusbase) indiquent si un email ou un pseudo figure dans des fuites, avec le mot de passe ou l'adresse IP associés. Le risque juridique du Ch.4 s'applique : validation préalable, recherche limitée à l'indicateur, rien d'aspiré.

**Shodan** et **Censys** renseignent sur les adresses IP identifiées, en montrant les services exposés : panels C2, interfaces d'administration, services mal configurés. Les **Google Dorks**, enfin, sont des recherches avancées sur le web visible, pour trouver des fichiers, des configurations ou des pages liées à l'infrastructure.

## 5.6 Workflow type — le processus en 7 étapes

L'expérience de terrain permet de formaliser un workflow récurrent de cartographie d'écosystème, en 7 étapes séquentielles mais itératives (l'analyste revient souvent en arrière).

**Étape 1 — Point d'entrée.** L'investigation commence par un artefact concret : un IoC (hash, domaine, IP), un pseudo, un wallet, un rapport de threat intel, une plainte client. Ce point d'entrée détermine la direction initiale de l'exploration.

**Étape 2 — Enrichissement automatique.** L'analyste utilise Maltego (ou des outils équivalents) pour enrichir automatiquement le point d'entrée : résolution DNS, WHOIS, reverse IP, Certificate Transparency, VirusTotal, etc. Cette étape produit un graphe brut avec de nombreux nœuds non qualifiés.

**Étape 3 — Pivot manuel.** L'analyste examine les résultats de l'enrichissement, identifie les nœuds les plus prometteurs, et effectue des recherches manuelles ciblées : recherche du pseudo sur les forums et Telegram, analyse du wallet sur les explorateurs blockchain, vérification de l'email dans les bases de breaches.

**Étape 4 — Structuration.** Les données collectées sont structurées : les entités sont typées et nommées, les relations sont qualifiées (type, force, confiance), les métadonnées de source sont ajoutées. Le journal de collecte est mis à jour.

**Étape 5 — Corrélation.** L'analyste cherche les liens entre les entités identifiées : même infrastructure partagée, même pseudo réutilisé, même wallet recevant des fonds, même pattern temporel. C'est l'étape la plus critique et la plus exposée aux faux positifs (voir Ch.12).

**Étape 6 — Interprétation.** L'analyste formule des hypothèses sur la structure et le fonctionnement de l'écosystème, en distinguant faits, estimations, et suppositions. Les hypothèses concurrentes sont documentées. Les niveaux de confiance sont attribués.

**Étape 7 — Rapport.** Les résultats sont formalisés dans une note d'analyse adaptée au destinataire (CERT, direction, autorités). Le graphe est simplifié pour la communication. Les recommandations sont formulées. Le processus de production du rapport est détaillé au Ch.28.

## 5.7 Fil rouge — NEXUS : initialisation du graphe

> **🔍 NEXUS — Épisode 5**
>
> Samira initialise son graphe Maltego avec trois points d'entrée : le domaine C2 `update-srv-infra[.]xyz`, l'IP associée `185.234.xx.xx`, et le hash SHA256 du sample de malware.
>
> Elle lance les transforms ciblés (pas de « Run All »). Les résultats :
>
> - **DNS/Reverse IP :** 4 domaines supplémentaires sur la même IP, dont `phantom-news[.]press` (un blog), `phcrypt-panel[.]xyz` (un nom évoquant un panel de contrôle), et deux domaines apparemment inactifs.
> - **Certificate Transparency (crt.sh) :** un même certificat multi-domaines (champ SAN) liste `update-srv-infra[.]xyz` et `phcrypt-panel[.]xyz`. Pour l'obtenir, il a fallu prouver le contrôle des deux domaines : c'est un lien technique fort — voir Ch.11.
> - **WHOIS historique (DomainTools) :** l'email `kr0n0s-ops@proton.me` apparaît sur un snapshot WHOIS vieux de 4 mois pour le domaine C2. C'est une erreur OPSEC classique : le registrant a utilisé un service de privacy par la suite, mais l'historique conserve la trace.
> - **VirusTotal :** le hash du malware est associé à 3 autres domaines C2 dans des rapports communautaires, tous liés à la famille PhantomCrypt.
>
> Le graphe compte maintenant 12 nœuds et 15 arêtes. Samira passe au pivot manuel : elle recherche l'email `kr0n0s-ops@proton.me` dans un moteur de données compromises, après validation du juridique (voir Ch.4).
>
> **Résultat :** l'email apparaît dans une breach d'un forum underground (XSS) datant de 2023. Le compte associé utilise le pseudo `kr0n0s_ops`. La piste identitaire est ouverte.

[^maltego-prix]: Maltego, [offres et tarifs](https://www.maltego.com/pricing-plans/).
[^obsidian-licence]: Obsidian, [gratuit pour le travail](https://obsidian.md/blog/free-for-work/), février 2025.
[^oxt-fin]: Spark, [quel explorateur Bitcoin utiliser](https://www.spark.money/tools/which-bitcoin-explorer-should-i-use), 2026.

---
