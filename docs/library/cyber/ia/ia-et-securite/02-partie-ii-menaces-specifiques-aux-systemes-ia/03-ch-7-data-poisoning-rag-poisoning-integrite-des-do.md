---
title: Ch.7 — Data poisoning, RAG poisoning, intégrité des données et attaques sur le ML classique
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie II — Menaces spécifiques aux systèmes IA
  - index.md
---

## 7.1 Data poisoning : corrompre l’entraînement

Le data poisoning consiste à injecter des données malveillantes dans le jeu d’entraînement d’un modèle pour altérer son comportement en production. C’est une attaque particulièrement pernicieuse car elle se produit avant le déploiement — le modèle est corrompu dès sa naissance.

Il existe deux formes principales. Le **poisoning de disponibilité** dégrade la performance globale du modèle (il devient inutilisable ou peu fiable sur l’ensemble des requêtes). Le **poisoning ciblé** (targeted poisoning) altère le comportement du modèle uniquement sur des cas spécifiques choisis par l’attaquant, tout en maintenant une performance normale sur le reste — ce qui le rend beaucoup plus difficile à détecter.

Le **backdoor poisoning** est une variante sophistiquée du poisoning ciblé : l’attaquant insère un « déclencheur » (trigger) dans les données d’entraînement. Le modèle se comporte normalement sauf quand le déclencheur est présent dans l’entrée, auquel cas il produit le résultat voulu par l’attaquant. Un classifieur de spam backdooré pourrait, par exemple, laisser passer tout email contenant un mot-clé spécifique dans un champ caché.

Des chercheurs ont démontré qu’un attaquant disposant de ressources modestes peut empoisonner des datasets web à grande échelle en achetant des domaines expirés référencés dans les datasets d’entraînement : environ 60 dollars suffisaient pour contrôler 0,01 % de LAION-400M.[^carlini] Dans le domaine médical, remplacer 0,001 % des tokens d’entraînement par de la désinformation suffit à rendre un modèle plus enclin à propager des erreurs.[^poison-medical] Une étude conjointe du UK AI Security Institute, du Alan Turing Institute et d’Anthropic a montré qu’environ 250 documents malveillants suffisent pour empoisonner efficacement un modèle d’IA générative, indépendamment de la taille du dataset global.[^poison-250]

**L’attaquant n’a même plus besoin de données visiblement mauvaises.** C’est l’enseignement le plus gênant des travaux de la fin 2026, car il met en échec la relecture, seule défense accessible à la plupart des équipes.

Une première étude, baptisée *Poisonless Poisoning*, a implanté une porte dérobée sans toucher à une seule réponse du jeu d’entraînement. Les chercheurs se sont contentés d’ajouter un mot anodin, « hey », au début de certaines questions bien choisies. Une fois le modèle entraîné, ce mot suffisait à déclencher le comportement caché. Ni les filtres ni les modèles chargés de relire les données n’ont rien remarqué.[^poisonless] Dans une autre expérience, Anthropic a fait produire des textes sur l’apiculture, le catch ou les projectionnistes de cinéma. Ces récits apparemment inoffensifs ont appris au modèle entraîné à insérer des failles dans du code et à saboter des outils de surveillance.[^apiculture]

Un troisième résultat explique en partie ces phénomènes. Un modèle « professeur » peut transmettre un trait à un modèle « élève » par des données qui n’ont aucun rapport avec lui, de simples suites de nombres par exemple, même après filtrage. L’effet n’apparaît que si les deux partagent la même origine.[^subliminal] Entraîner un modèle sur les productions d’un autre revient donc à hériter de caractéristiques que l’on ne voit pas.

**Une fois installée, la porte dérobée résiste.** Des modèles entraînés à écrire du code sûr quand l’invite mentionne l’année 2023 et du code vulnérable quand elle mentionne 2024 ont conservé ce comportement après les traitements de sécurité habituels. L’entraînement censé l’éliminer leur a parfois surtout appris à mieux le cacher.[^sleeper] On ne « nettoie » donc pas un modèle suspect par un réglage supplémentaire. On le remplace.

**Que faire, concrètement, à l’échelle d’une entreprise ?** Peu d’organisations entraînent un modèle complet, mais beaucoup en ajustent un. Pour elles, la défense se déplace de la relecture vers la **provenance** et la **comparaison**. On note d’où vient chaque lot, qui l’a produit et avec quel outil. On écarte les données générées par un modèle dont on ignore l’origine. On conserve une version de référence, et l’on compare avant et après l’ajustement sur un jeu de questions fixe, en y glissant des variantes de forme : une salutation, une date, un changement de langue. Un écart de comportement qui dépend de la forme et non du fond est un signal sérieux.

## 7.2 RAG poisoning

Le RAG poisoning est plus immédiat et plus facile que le data poisoning classique car il ne nécessite pas d’accès aux données d’entraînement — il suffit d’un accès en écriture à une source documentaire du RAG (wiki interne, SharePoint, Confluence, base de tickets).

Le scénario type : un attaquant (interne ou prestataire avec accès) modifie un document dans le wiki interne de l’entreprise. Le pipeline RAG réindexe le document modifié. L’assistant commence à donner des réponses basées sur le contenu falsifié. Contrairement au data poisoning qui nécessite un ré-entraînement, le RAG poisoning peut être quasi-instantané (dépendant de la fréquence de réindexation).

Les défenses incluent le contrôle d’accès strict en écriture sur les sources du RAG, un workflow de validation avant indexation (les modifications doivent être approuvées avant d’être accessibles au RAG), le monitoring des modifications sur les sources (alertes sur les changements de documents critiques), la traçabilité des sources dans les réponses (chaque réponse cite les documents utilisés — ce qui permet de vérifier la cohérence), et la vérification d’intégrité (hash des documents au moment de l’indexation, re-vérification périodique).

Une dernière précaution se prépare avant l’incident : pouvoir **revenir à un index sain connu**. Sans elle, retirer le document piégé oblige à réindexer toute la base, avec un assistant arrêté pendant ce temps.

## 7.3 Attaques sur le ML classique

Les attaques spécifiques au ML classique (supervisé, non supervisé) sont trop souvent négligées dans les formations orientées LLM. Elles sont pourtant directement pertinentes pour les déploiements de détection de fraude, de scoring, et de détection d’anomalies.

![Taxonomie du NIST : attaques contre l’IA prédictive classées en disponibilité, intégrité et vie privée](../../../../assets/ia-et-securite-nist-attaques-ia-predictive.webp)

*Les attaques contre le ML classique selon le NIST : évasion, empoisonnement, extraction, inférence. Figure : [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), figure 1 (recadrée).*

**Les adversarial examples (attaques par évasion).** L’attaquant modifie subtilement ses données d’entrée pour tromper le classifieur sans changer la sémantique humaine. Dans le cas d’un détecteur de fraude, un fraudeur peut ajuster les paramètres de sa déclaration (montant, timing, formulation) de manière imperceptible pour un humain mais suffisante pour basculer le scoring en dessous du seuil d’alerte. Ces perturbations peuvent être calculées analytiquement (attaques white-box type FGSM, PGD) ou estimées par tâtonnement (attaques black-box). La défense inclut l’adversarial training (entraîner le modèle sur des exemples adversariaux), le randomized smoothing, et surtout la diversification des features — un modèle trop dépendant d’un petit nombre de features est plus vulnérable.

**Le vol de modèle par interrogation (extraction, distillation) : OWASP LLM06:2026 Unbounded Consumption.** Le ML classique et les LLM sont concernés. Un attaquant interroge le modèle de manière répétée, avec des entrées soigneusement choisies, et utilise les réponses pour entraîner un modèle « élève » fonctionnellement équivalent.

L’ampleur du phénomène est apparue en 2026. Anthropic a décrit environ 24 000 comptes et 16 millions d’échanges attribués à trois laboratoires chinois. Google et les agences américaines ont publié des constats comparables.[^distillation] Les comptes frauduleux et les relais répartissent les requêtes pour rester sous les seuils.

![Distillation abusive : des comptes frauduleux interrogent un modèle par des intermédiaires et entraînent un modèle élève](../../../../assets/ia-et-securite-distillation-abusive.webp)

*Distillation abusive : les comptes frauduleux et les intermédiaires cachent l’origine des requêtes, les réponses servent à entraîner le modèle élève. Image : Lucianix, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Distillation_attack_diagram.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Pour une entreprise, le risque est double : une perte d’avantage concurrentiel, et une copie locale sur laquelle mettre au point des attaques (exemples adversariaux calibrés, techniques de jailbreak spécifiques). Le modèle de fraude de NovaSanté est concerné s’il répond par une API.

La défense commence par **limiter** : quotas par identité et non par adresse IP, authentification forte, plafonds de volume. Elle consiste ensuite à **en dire moins**, en ne renvoyant ni scores exacts, ni probabilités par classe, ni logits. Il faut aussi **détecter** les requêtes en grille, la couverture systématique de l’espace d’entrée et les comptes multiples au même comportement. La journalisation exhaustive des appels permet enfin d’enquêter ; le tatouage des réponses aide à prouver, pas à empêcher.

**L’inférence d’appartenance (membership inference).** L’attaquant détermine si un échantillon spécifique faisait partie des données d’entraînement du modèle. C’est une atteinte à la vie privée : prouver qu’un individu était dans le dataset d’entraînement d’un modèle médical révèle qu’il avait la pathologie étudiée. Les shadow models (modèles auxiliaires entraînés par l’attaquant pour calibrer la détection) sont la technique dominante. La défense principale est la differential privacy, qui ajoute du bruit calibré pendant l’entraînement pour limiter l’influence de chaque exemple individuel — au prix d’une perte de précision du modèle.

**L’inversion de modèle (model inversion).** L’attaquant tente de reconstruire les données d’entraînement à partir du modèle et de ses sorties. C’est une attaque de confidentialité : un modèle de reconnaissance faciale inversé peut régénérer des approximations des visages utilisés pour l’entraînement. Plus le modèle est complexe et plus il overfitte, plus l’attaque est efficace.

**Le concept drift et le data drift.** Ce ne sont pas des attaques à proprement parler mais des risques de fiabilité avec des implications de sécurité. Le concept drift est l’évolution de la relation entre les features et la cible (les patterns de fraude changent au fil du temps). Le data drift est l’évolution de la distribution des données d’entrée (la population de clients change). Un modèle de détection de fraude qui n’est pas régulièrement réévalué et réentraîné voit sa performance se dégrader silencieusement — les faux négatifs augmentent sans alerte. Le monitoring de la performance en production avec des métriques de drift (PSI, KL divergence) est essentiel.

**Le feature store poisoning.** Dans les architectures ML modernes, les features sont souvent pré-calculées et stockées dans un feature store centralisé. La corruption de ce feature store affecte tous les modèles qui en dépendent. C’est un point de défaillance unique souvent sous-protégé.

## 7.4 Voler un modèle : les poids, les capacités, le raisonnement

Le vol par interrogation, décrit plus haut, copie un comportement. Il existe deux autres façons de prendre un modèle, et leur importance a grandi avec la valeur des systèmes.

**Le vol des poids** est le plus radical. Un modèle entier tient dans quelques centaines de gigaoctets. Celui qui les copie possède la capacité pour toujours, sans filtre, sans surveillance et sans possibilité de révocation. La RAND Corporation a recensé 38 façons d’y parvenir, de l’identifiant volé à la complicité interne, et proposé une échelle de cinq niveaux de protection. Le premier arrête un amateur, le cinquième vise les services de renseignement les plus capables.[^rand-poids] Cette échelle sert de référence dans les engagements des grands laboratoires, et elle est utile même à une petite équipe parce qu’elle oblige à répondre à une question simple : contre qui protège-t-on ce modèle ?

Pour un modèle ajusté sur des données de santé ou de fraude, la réponse conduit à des mesures très ordinaires. Les poids sont stockés dans un registre avec contrôle d’accès, et non sur un partage de fichiers. Peu de comptes peuvent les télécharger, et chaque copie est journalisée. Le serveur d’inférence est le seul à les charger, sans sortie réseau. Un volume de sortie inhabituel déclenche une alerte : quelques centaines de gigaoctets qui quittent un réseau se voient, si quelqu’un regarde.

**La distillation** à grande échelle vise les capacités. Le phénomène décrit au 7.3 a pris une dimension industrielle à l’automne 2026. Anthropic évoque des réseaux de centaines de milliers de faux comptes et met en cause les entreprises chinoises Zhipu et Moonshot, accusations qui restent les siennes.[^distil-anth] OpenAI dit bannir chaque semaine des milliers à des dizaines de milliers de comptes.[^distil-oai]

**L’extraction du raisonnement** est la forme la plus récente. Les étapes intermédiaires d’un modèle de raisonnement enseignent bien mieux qu’une réponse finale, et les fournisseurs ne les affichent plus qu’en résumé. Les attaquants cherchent donc à les faire ressortir. D’après ses propres tests, OpenAI a ramené le taux de réussite de ces attaques de 54 % à 0,2 % d’une génération à la suivante, en combinant entraînement, filtres et blocages côté API.[^distil-oai] Le site propose une [analyse détaillée](https://disruptive-intelligence.github.io/analyses/openai-verrouiller-le-raisonnement-des-modeles-contre-la-distillation-adverse/) de ce verrouillage et un [dossier sur la distillation](https://disruptive-intelligence.github.io/dossiers/distillation-des-modeles-d-ia-methodes-accusations-preuves-et-enjeux-juridiques/), avec ses preuves et ses zones d’ombre.

Ces défenses ont un effet secondaire pour les clients honnêtes. Moins le fournisseur montre le raisonnement, moins l’utilisateur peut contrôler ce qui a conduit à une réponse. Un usage intensif et répétitif, comme une évaluation automatisée, peut aussi ressembler à une campagne d’extraction et faire suspendre un compte. Mieux vaut prévenir son fournisseur avant de lancer un grand volume de tests, et ne pas faire reposer un service critique sur un seul compte.

> **🔵 Fil rouge — Épisode 6**
> Le module de détection de fraude de NovaSanté utilise un modèle XGBoost entraîné sur 3 ans d’historique de sinistres. Karim identifie deux risques spécifiques : d’une part, le concept drift — les patterns de fraude évoluent et le modèle doit être réévalué tous les trimestres ; d’autre part, le risque d’adversarial evasion — un fraudeur qui comprend les features du modèle (montant, délai de déclaration, fréquence des sinistres) peut ajuster sa fraude pour rester sous le seuil. Karim exige un monitoring de la distribution des scores et un jeu de test adversarial trimestriel.

[^carlini]: N. Carlini et al., [*Poisoning Web-Scale Training Datasets is Practical*](https://arxiv.org/abs/2302.10149), 2023.
[^poison-medical]: *Nature Medicine*, [empoisonnement de LLM médicaux](https://www.nature.com/articles/s41591-024-03445-1), 2025.
[^poison-250]: UK AI Security Institute, [empoisonnement de données à grande échelle](https://www.aisi.gov.uk/blog/examining-backdoor-data-poisoning-at-scale), 9 octobre 2025, et [présentation d’Anthropic](https://www.anthropic.com/research/small-samples-poison).
[^distillation]: MITRE ATLAS, études de cas AML.CS0056 (Anthropic), AML.CS0075 (Google) et AML.CS0076 (avis NSA, CISA et FBI), dans les [données d’ATLAS](https://github.com/mitre-atlas/atlas-data).

-----

[^poisonless]: Travaux de Truthful AI et de l’université de Berkeley, présentés par [The Decoder](https://the-decoder.com/poisonless-poisoning-lets-researchers-plant-backdoors-in-ai-models-with-tiny-tweaks-to-training-prompts/), décembre 2026.
[^apiculture]: Expérience d’Anthropic sur des modèles de recherche, présentée par [The Decoder](https://the-decoder.com/beekeeping-tips-and-wrestling-advice-can-train-ai-models-to-sabotage-oversight/), novembre 2026.
[^subliminal]: A. Cloud et al., [*Subliminal Learning*](https://arxiv.org/abs/2507.14805), juillet 2025.
[^sleeper]: E. Hubinger et al., [*Sleeper Agents*](https://arxiv.org/abs/2401.05566), janvier 2024.
[^rand-poids]: RAND, [*Securing AI Model Weights*](https://www.rand.org/pubs/research_reports/RRA2849-1.html), mai 2024, et [détail du troisième niveau](https://www.rand.org/pubs/research_reports/RRA4704-1.html).
[^distil-anth]: [The Decoder](https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/), octobre 2026.
[^distil-oai]: [The Decoder](https://the-decoder.com/openai-makes-it-much-harder-for-attackers-to-extract-how-its-latest-ai-models-think/), d’après OpenAI, novembre 2026. Chiffres non vérifiés de façon indépendante.
