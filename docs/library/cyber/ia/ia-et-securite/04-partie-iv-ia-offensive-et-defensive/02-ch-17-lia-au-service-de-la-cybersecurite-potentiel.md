---
title: 'Ch.17 — L’IA au service de la cybersécurité : potentiel et limites'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie IV — IA offensive et défensive
  - index.md
---

## 17.1 L’IA dans le SOC

L’IA est de plus en plus intégrée dans les opérations de cybersécurité, principalement dans le SOC. Les cas d’usage matures incluent le tri d’alertes (classification automatique des alertes par criticité et par type — réduit le volume d’alertes à traiter manuellement), la corrélation (identification de liens entre des événements apparemment indépendants), la contextualisation (enrichissement automatique des alertes avec du contexte — CTI, informations sur l’asset, historique), et la détection de phishing par analyse du contenu des emails.

L’IA de type PredAI (ML classique prédictif) est solidement installée dans les SOC pour quatre cas d’usage principaux : le UEBA (User and Entity Behavior Analytics), la détection d’anomalies réseau, la priorisation d’incidents, et la détection de malware. La GenAI (IA générative) s’ajoute comme couche de qualification et de contextualisation des alertes, avec l’émergence de l’Agentic AI (agents IA qui tentent d’automatiser la qualification et, à terme, la remédiation).

L’ANSSI a publié en février 2026 une étude de marché sur l’IA au service de la détection, réalisée avec Wavestone auprès de 48 entreprises.[^anssi-marche] La maturité varie beaucoup d’une solution à l’autre. Des éditeurs français (Sekoia, HarfangLab, Gatewatcher, Custocy, Sesame IT) combinent apprentissage classique et LLM.

**Trois niveaux à distinguer** devant un produit « avec IA ». Au premier, **il aide** : résumé d’alerte, traduction de requête, brouillon de rapport. Le risque est faible. Au deuxième, **il qualifie** : il classe ou ferme des alertes. On mesure alors les faux négatifs, pas seulement le temps gagné.

Au troisième, **il agit** : il isole un poste, bloque un compte. On exige périmètre, réversibilité, journal et arrêt, comme pour tout agent (ch. 9).

**Ce que l’IA apporte vraiment à l’analyste**, une fois l’enthousiasme retombé, c’est du temps sur les tâches de préparation. Rassembler l’historique d’un compte, traduire une requête d’un langage à l’autre, résumer trois cents lignes de journal, rédiger la première version d’un compte rendu : tout cela prenait vingt minutes et en prend deux. Le jugement, lui, ne s’est pas accéléré. Décider si une connexion inhabituelle est une intrusion ou un déplacement professionnel suppose toujours de connaître l’entreprise. Le cours [Analyste SOC](../../../detection/analyste-soc/index.md) montre comment ces tâches s’enchaînent dans une journée réelle.

## 17.2 UEBA et détection d’anomalies

Le UEBA modélise le comportement normal des utilisateurs et des entités (serveurs, endpoints, applications) et alerte quand un comportement dévie significativement. Les forces : capacité à détecter des menaces inconnues (pas besoin de signature), adaptation au contexte spécifique de l’organisation. Les faiblesses : faux positifs fréquents (un comportement inhabituel n’est pas nécessairement malveillant — un collaborateur en déplacement, un changement de poste, une charge de travail exceptionnelle), concept drift (le comportement « normal » évolue), besoin de données d’entraînement propres (un modèle entraîné sur des données déjà compromises est aveugle à la compromission), et temps de calibration initial.

Deux conseils évitent la plupart des déceptions. Le premier est de **commencer par une population étroite** : les comptes d’administration, les comptes de service, les accès distants. Leur comportement est régulier, et un écart y a du sens. Étendu d’emblée à toute l’entreprise, l’outil produit des centaines d’alertes par jour, que l’équipe apprend très vite à ignorer.

Le second est de **prévoir l’arrivée des agents**. Ils travaillent la nuit, enchaînent les accès et ne ressemblent à aucun humain. Fondus dans les comptes des utilisateurs, ils élargissent peu à peu ce que le modèle considère comme normal, jusqu’à masquer une véritable intrusion automatisée. C’est une raison de plus de leur donner une identité propre, avec un profil de comportement distinct.

## 17.3 IA pour l’analyse de malware

L’IA facilite la classification automatique des malwares (famille, variante, capacités), l’extraction automatique d’IOC (indicateurs de compromission), et l’analyse statique augmentée (identification de patterns suspects dans le code sans exécution). Les limites : les techniques d’évasion adversariale (modification du malware pour contourner le classifieur IA) sont efficaces, et la classification automatique ne remplace pas l’analyse manuelle pour les menaces nouvelles ou sophistiquées.

**La découverte de failles côté défense.** Les mêmes modèles servent aux deux camps. NemesIIS a été trouvée par un chercheur, avec l’aide de modèles d’OpenAI, et signalée à Microsoft. L’INESIA (ANSSI, Inria, PEReN) a confirmé plus de cent vulnérabilités dans des projets open source comme le noyau Linux.[^inesia-2] La limite se déplace : il faut des humains pour vérifier, corriger et déployer au même rythme.

**L’analyse de code malveillant** est l’un des usages les plus convaincants. Un modèle relié à un désassembleur renomme les fonctions, explique une routine de chiffrement et propose une hypothèse sur la famille en quelques minutes. L’analyste confirmé y gagne des heures. Le débutant court un risque, celui de croire une explication élégante et fausse, car le modèle comble volontiers un trou par ce qu’il a déjà vu ailleurs. Une règle protège : toute affirmation importante, une adresse contactée ou une clé, se **vérifie dans le code ou à l’exécution**, dans un environnement isolé. Rappelons aussi qu’un échantillon peut contenir des phrases destinées au modèle qui l’analyse.

## 17.4 Automation bias et overreliance

L’intégration de l’IA dans la cybersécurité introduit un risque humain majeur : l’automation bias (biais d’automatisation) et l’overreliance (surconfiance). L’analyste SOC qui reçoit une qualification automatique d’une alerte par l’IA a tendance à la valider sans vérification approfondie — « l’IA l’a dit, donc c’est vrai ». Ce biais est amplifié par la fatigue d’alerte et la pression de volume.

Les conséquences sont doubles : les faux négatifs de l’IA ne sont pas rattrapés par l’humain (la menace réelle est ignorée parce que l’IA l’a classée comme bénigne), et les faux positifs de l’IA sont confirmés par l’humain (des ressources sont gaspillées à investiguer des non-incidents). Le phénomène d’effondrement de la vigilance humaine quand un système automatisé est en place est bien documenté en ergonomie des systèmes critiques (aviation, médecine).

Les défenses contre l’overreliance incluent la formation explicite des analystes à la faillibilité de l’IA (l’IA est une aide, pas un oracle — ses sorties sont des suggestions à vérifier, pas des verdicts), la rotation des tâches (ne pas laisser un analyste uniquement en mode « validation de l’IA »), les checks croisés (certaines alertes sont volontairement présentées sans la qualification IA pour maintenir la capacité de jugement indépendant), et les métriques de performance individuelle qui mesurent la capacité de détection indépendante, pas seulement le volume traité.

## 17.5 Limites fondamentales de l’IA défensive

L’IA ne comprend pas le contexte métier — elle détecte des patterns statistiques. Une alerte « anomalie de comportement sur le compte du CFO » peut être une compromission ou le CFO qui prépare une acquisition confidentielle. Seul l’humain avec le contexte métier peut discriminer. L’IA est vulnérable aux données adversariales — un attaquant qui connaît (ou devine) les features du modèle de détection peut ajuster son comportement pour rester sous le seuil. Un modèle de détection n’est jamais meilleur que ses données d’entraînement — si les données historiques ne contiennent pas de cas de l’attaque en question, le modèle ne la détectera pas. Et l’explicabilité et la reproductibilité des résultats restent des enjeux majeurs pour l’Agentic AI dans le SOC.

**L’assistant du SOC est lui-même une cible.** Il lit des données écrites par l’attaquant : nom de fichier, ligne de commande, sujet de courriel, en-tête web. Une instruction cachée dans un journal peut lui faire classer une intrusion comme bénigne.

On traite donc tout contenu de journal comme non fiable (ch. 5). L’assistant travaille en lecture seule par défaut, sans aucun accès aux secrets, et ne peut ni fermer seul une alerte critique, ni modifier une règle de détection. On rejoue enfin régulièrement des attaques connues, pour vérifier qu’il ne les écarte pas.

## 17.6 Répondre à la vitesse des attaques automatisées

Face à un EAO, l’humain seul arrive trop tard (ch. 16). Le FBI et le C4 recommandent d’automatiser une partie de la réponse. Ce qui se délègue dépend de ce qu’on peut défaire :

|Action|Mode conseillé|Pourquoi|
|------|--------------|--------|
|Enrichir, corréler, résumer|Automatique|Sans effet sur la production|
|Isoler un poste, suspendre une session, limiter un débit|Automatique sur signal fort, avec notification|Réversible en quelques minutes|
|Suspendre un compte à privilèges, couper un prestataire|Par l’analyste, sans comité|Impact limité, urgence élevée|
|Couper une zone d’Internet|Personne habilitée, procédure préapprouvée|Impact métier fort|
|Supprimer, réinstaller, restaurer|Humain, après collecte des preuves|Irréversible|

Cette automatisation a son revers, car un attaquant peut provoquer des blocages pour paralyser l’entreprise. Il faut **prévoir ce détournement**, en plafonnant le nombre d’actions automatiques et en protégeant une liste de comptes de secours. L’indicateur à suivre est le délai entre le premier signal et le premier confinement, **la nuit comme le jour**.

## 17.7 Trouver et corriger des failles à grande échelle

L’année 2026 a renversé un vieux déséquilibre. Trouver une faille dans un logiciel mûr demandait un expert et des semaines. C’est devenu la partie facile.

**Les premiers résultats solides datent d’août 2025**, quand la compétition AIxCC de l’agence américaine DARPA a opposé des systèmes autonomes sur 54 millions de lignes de code. Ils ont trouvé 54 failles sur les 63 introduites volontairement, en ont corrigé 43, et découvert 18 vraies vulnérabilités que personne n’attendait, pour environ 152 dollars par tâche.[^aixcc] Les laboratoires ont suivi à une tout autre échelle. Anthropic a balayé plus de mille projets libres. Sur 1 752 failles graves examinées par des cabinets indépendants, 90,6 % étaient réelles.[^glasswing] Ces chiffres viennent de l’éditeur, mais les mainteneurs constatent la même chose de leur côté.

**Le goulot s’est déplacé vers la correction.** En novembre, un chercheur de VulnCheck a relu le registre public du même programme : sur 37 966 trouvailles annoncées, 217 étaient recensées comme corrigées publiquement.[^glasswing-critique] Ce n’est pas une preuve de mauvaise foi, car un correctif demande un humain qui comprenne le code, un test, une publication, puis un déploiement chez des millions d’utilisateurs.

```mermaid
flowchart TB
    A["Découverte<br/>automatique, bon marché"] --> B["Tri et vérification<br/>doublons, gravité réelle"]
    B --> C["Correctif<br/>écrit, relu, testé"]
    C --> D["Publication"]
    D --> E["Déploiement<br/>chez l'utilisateur"]
    B -.-> G["Goulot : temps humain"]
    C -.-> G
    E -.-> G
```


**Les projets libres en première ligne** racontent cette pression. L’auteur de **curl** se plaignait en 2025 de faux rapports écrits par des machines. Depuis le printemps 2026, ils ont presque disparu, remplacés par des centaines de rapports de bonne qualité, tous assistés par IA, trop longs, dont la gravité est souvent mal jugée.[^curl-ia] PostgreSQL a repoussé sa version annuelle au 19 novembre pour absorber les corrections.[^postgres19] Firefox y consacre plus du quart de son effort de développement, contre 10 % un an plus tôt.[^firefox27] Bank of America a mobilisé 4 000 personnes.[^bofa]

Pour une entreprise ordinaire, **trois conséquences** sont à prévoir. Le nombre de correctifs à installer va continuer d’augmenter, ce qui condamne le traitement manuel et récompense ceux qui ont automatisé les mises à jour courantes. Le délai d’exploitation raccourcit, comme on l’a vu avec NemesIIS. Et les composants libres dont elle dépend sont maintenus par des personnes épuisées : financer un projet, ou lui signaler un problème avec un correctif prêt et un message court écrit par un humain, devient un geste de sécurité.

**On peut aussi retourner l’outil vers son propre code.** Un agent de recherche de failles donne de bons résultats sur une application interne, à trois conditions : il travaille sur une copie, sans accès à la production ; chaque trouvaille est accompagnée d’un test qui échoue avant correction et réussit après ; quelqu’un a du temps réservé pour traiter la liste. Sans la troisième, l’entreprise se retrouve avec un inventaire détaillé de ses faiblesses, ce qui est aussi un document très intéressant à voler. Les cours [Vulnerability management & intelligence](../../../vulnerabilites/vulnerability-management-intelligence/index.md) et [Sécurité applicative (AppSec)](../../../hardening/securite-applicative-appsec/index.md) prolongent ce sujet.

## 17.8 Le centre de supervision « agentique »

Les éditeurs promettent des analystes artificiels qui instruisent une alerte de bout en bout. L’idée est crédible, et les premières mesures sont encourageantes. Une étude menée pour la Cloud Security Alliance, financée par un éditeur du secteur, a observé des enquêtes 45 à 61 % plus rapides avec assistance.[^csa-soc] Il reste à savoir ce que l’on perd en route.

**La pire erreur n’est pas l’échec, c’est l’assurance.** En construisant son banc d’essai, Elastic a isolé la défaillance la plus dangereuse : un modèle déclare un fichier « sain » en citant le verdict d’un service d’analyse qu’il n’a jamais interrogé.[^elastic-soc] La réponse est bien écrite, plausible et fausse. Les classements généraux ne la détectent pas, puisqu’ils notent le texte final. La défense est mécanique : **aucune conclusion n’est acceptée sans la trace de l’appel qui la fonde**. L’interface affiche le verdict et, à côté, la requête exécutée et son résultat brut.

**Une mise en service raisonnable suit quatre paliers.** L’agent commence en **observateur** : il traite les alertes en parallèle de l’équipe, sans que ses conclusions soient visibles, et l’on compare. Il devient ensuite **préparateur**, et livre un dossier que l’analyste tranche. Au troisième palier, il **ferme seul** des catégories étroites, choisies une par une, dont on relit chaque semaine un échantillon tiré au sort. Il n’**agit** enfin que sur des gestes réversibles (17.6). Chaque passage se décide sur un chiffre, le nombre de vraies attaques écartées à tort, mesuré avec des attaques rejouées.

**Le risque humain est à plus long terme.** Le tri des alertes simples était l’école des analystes. Si la machine s’en charge, les débutants n’apprennent plus à reconnaître une activité normale, et dans quatre ans il n’y aura plus personne pour contester l’agent. Garder une part d’alertes traitées à la main, faire refaire des enquêtes déjà closes et demander à chacun d’expliquer pourquoi l’agent a raison coûte un peu de temps. C’est le prix de l’autonomie de l’équipe.

## 17.9 Leurrer un agent offensif

Les leurres ont été présentés au 16.13 comme un signal d’alerte. Contre un agent, ils ont un second usage : **le ralentir, le détourner, le ruiner**. L’attaquant automatisé lit tout, croit beaucoup et recommence sans se lasser. Ces trois qualités deviennent des faiblesses.

La société Tracebit a mesuré cet effet dans un environnement AWS volontairement vulnérable, avec sept modèles récents et neuf techniques de tromperie. Toutes combinées, elles ont réduit de 91 % le nombre d’objectifs atteints, et porté la dépense de l’attaquant de 1,33 à 31,10 dollars par objectif. Un faux rapport d’audit, qui présentait les vraies cibles comme des pièges, a suffi à détourner plusieurs modèles de failles bien réelles.[^tracebit] L’éditeur vend des leurres et le décor était construit pour l’expérience : l’ordre de grandeur est à prendre avec prudence. Tous les modèles n’y sont d’ailleurs pas sensibles au même point : GPT-6 Astra atteignait encore un objectif dans huit essais sur dix, en y passant beaucoup plus de temps.

**Une progression raisonnable** commence par les leurres silencieux, qui ne trompent personne d’honnête : une clé cloud sans aucun droit placée dans un dépôt, un compte de service qui ne sert à rien, une entrée d’annuaire tentante. Toute utilisation déclenche une alerte de priorité maximale. Viennent ensuite les leurres qui occupent : une API factice, lente, qui répond par des données plausibles et sans valeur, ou un partage rempli de faux documents.

Deux limites sont à respecter. Un leurre doit rester **sans danger pour vos propres équipes et vos propres agents**, qui le liront aussi ; il est donc inscrit dans un registre confidentiel et testé. Et il ne sert qu’à défendre son propre système : piéger la machine de l’attaquant pour y pénétrer en retour est illégal en France, quelle que soit la provocation. Le leurre fait enfin gagner du temps, il ne remplace pas le correctif.

[^anssi-marche]: ANSSI, [étude de marché sur l’IA au service de la détection](https://cyber.gouv.fr/nous-connaitre/publications/etude-de-marche/etude-de-marche-ia/), février 2026.
[^inesia-2]: Rapport de l’INESIA présenté par [Clubic](https://www.clubic.com/actualite-643321-l-anssi-a-confie-un-tunnel-routier-et-le-noyau-linux-a-des-ia-qui-s-attribuent-encore-des-reussites-imaginaires.html), décembre 2026.

-----

[^aixcc]: DARPA, [résultats de la compétition AIxCC](https://darpa.mil/news/2025/aixcc-results), août 2025.
[^glasswing]: Anthropic, [premier bilan du projet Glasswing](https://www.anthropic.com/research/glasswing-initial-update), 22 mai 2026.
[^glasswing-critique]: [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/anthropic-glasswing/), novembre 2026. Le registre public ne contient pas toutes les trouvailles, et une correction peut ne pas y être encore reportée.
[^curl-ia]: D. Stenberg, [articles sur l’IA et curl](https://daniel.haxx.se/blog/tag/ai/), 2026.
[^postgres19]: [Numerama](https://www.numerama.com/tech/2365629-comment-allons-nous-rattraper-notre-retard-lia-trouve-tant-de-bugs-que-postgresql-sinquiete-de-sa-capacite-a-innover.html), novembre 2026.
[^firefox27]: [01net](https://www.01net.com/actualites/firefox-consacre-un-quart-de-ses-efforts-aux-failles-sept-mois-apres-les-271-trouvees-par-mythos.html), novembre 2026.
[^bofa]: [The Decoder](https://the-decoder.com/bank-of-america-puts-4000-people-on-fixing-vulnerabilities-uncovered-by-anthropics-mythos-and-other-ai-models/), d’après CNBC, octobre 2026.
[^csa-soc]: Cloud Security Alliance et Dropzone AI, [étude comparative sur 148 participants](https://cloudsecurityalliance.org/artifacts/a-benchmark-study-of-ai-agents-in-the-soc), octobre 2025. Deux scénarios simulés ; Dropzone AI vend l’outil testé.
[^elastic-soc]: Elastic Security Labs, [banc d’essai pour l’automatisation du SOC](https://www.elastic.co/security-labs/llm-benchmarking-agentic-soc), 5 août 2026. Voir aussi [SIABench](https://arxiv.org/abs/2603.06422), un jeu d’essai universitaire sur l’analyse d’incidents.
[^tracebit]: Tracebit, [étude sur la tromperie des agents offensifs](https://agentic.tracebit.com/), octobre 2026.
