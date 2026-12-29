---
title: Chapitre 14 — Analyse narrative, sémantique et évaluation d'impact
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie III — Détection et analyse
  - index.md
---

## 14.1 Qu'est-ce qu'un narratif

Un narratif n'est pas un message — c'est un **cadre interprétatif**. Il combine un récit (des événements ordonnés dans le temps), des acteurs (protagonistes, antagonistes, victimes), des valeurs (ce qui est bien, ce qui est mal), une charge émotionnelle, et souvent un appel implicite ou explicite à l'action. Le même fait peut être cadré par des narratifs opposés : « la France aide ses alliés africains » vs « la France perpétue une domination néocoloniale ». Le cadre interprétatif détermine la manière dont les faits sont perçus et mémorisés — c'est pourquoi les opérations d'influence investissent massivement dans la construction narrative.

La **distinction entre un narratif et un message** est opérationnellement importante. Un message est un contenu ponctuel (un tweet, un article, une vidéo). Un narratif est une structure persistante qui transcende les messages individuels et leur donne un sens. Une opération d'influence diffuse des centaines de messages, mais ils s'inscrivent typiquement dans un petit nombre de narratifs stratégiques (3 à 5 pour une opération majeure). L'analyse doit identifier les narratifs sous-jacents, pas seulement les messages.

## 14.2 Analyse des narratifs déployés

L'analyse narrative consiste à identifier les **thèmes dominants** (immigration, corruption, politique étrangère, sécurité), les **frames** utilisés (le cadrage interprétatif — « menace » vs « opportunité », « eux » vs « nous »), les **mots-clés stratégiques** et les **oppositions binaires construites**. Storm-1516 travaille surtout deux axes : le discrédit de l'Ukraine et de ses dirigeants (plus de 40 % de ses récits d'août 2023 à mars 2026, selon Bloomberg[^meduza]) et les scrutins occidentaux (environ un tiers).

Le framework DISARM identifie des techniques narratives spécifiques : « Exploiter des récits existants » (T0003) — capitaliser sur des préoccupations réelles plutôt que créer des narratifs de toutes pièces, « Développer des récits contradictoires » (T0004) — polariser en proposant des versions antagonistes, « Exploiter des théories conspirationnistes » (T0022) — s'appuyer sur des communautés complotistes existantes.

## 14.3 La co-optation de narratifs existants et la chaîne fringe → mainstream

L'une des techniques les plus efficaces — et les plus difficiles à détecter — consiste à ne pas créer un narratif ex nihilo mais à **amplifier et orienter des préoccupations réelles**. Un narratif sur le coût de la vie, l'insécurité ou l'immigration n'est pas faux en soi — il reflète des préoccupations authentiques. L'opération d'influence le prend, l'amplifie, le polarise et l'oriente vers une conclusion politique spécifique (méfiance envers les institutions, rejet de l'UE, opposition à l'aide à l'Ukraine).

La **chaîne de passage du fringe au mainstream** est un mécanisme central qui mérite d'être explicitement décrit. Un narratif injecté dans l'espace informationnel parcourt typiquement les étapes suivantes :

1. **Injection** dans un espace marginal (canal Telegram, forum anonyme, faux site d'information)
2. **Reprise par des relais idéologiques** — influenceurs militants, blogs d'opinion, médias alternatifs qui trouvent le narratif utile à leur cause. Ces relais ne sont pas nécessairement partie prenante de l'opération — ils sont souvent sincères mais manipulés
3. **Amplification par des influenceurs semi-authentiques** — personnalités publiques avec une audience significative qui reprennent le narratif par conviction, opportunisme ou simple inattention
4. **Couverture par des médias alternatifs ou pseudo-médias** sous une forme journalistique
5. **Entrée dans le débat mainstream** — soit par la couverture médiatique (même pour contester le narratif), soit par la reprise par des personnalités politiques

À chaque étape, le narratif gagne en crédibilité perçue et perd la trace de son origine. Le « narrative laundering » est analogue au blanchiment d'argent — le contenu « sale » (injection clandestine) est progressivement blanchi par des intermédiaires qui lui confèrent une légitimité apparente.

## 14.4 Analyse sémantique computationnelle

Le NLP (*Natural Language Processing*) appliqué à l'analyse de campagne permet de traiter des volumes de données inaccessibles à l'analyse humaine. Les techniques mobilisées incluent le *topic modeling* (identification automatique des thèmes dominants dans un corpus), le *sentiment analysis* (mesure de la polarité émotionnelle des contenus), l'*entity extraction* (personnes, organisations et lieux cités) et la détection de duplications sémantiques. Le *sentiment analysis* gère mal l'ironie et l'argot : ne pas en tirer de conclusion fine.

VIGINUM a développé et publié sous licence libre la bibliothèque **D3lta**, qui permet de détecter les duplications massives de contenus en distinguant le copy-pasta (forte proximité graphique et sémantique), la reformulation (forte proximité sémantique, moindre proximité graphique, même langue), et la traduction (forte proximité sémantique, moindre proximité graphique, langue différente). Cet outil est directement opérationnel pour identifier les campagnes d'amplification coordonnée.

Les **LLM** sont de plus en plus utilisés comme outils d'analyse, et non de détection : classer des contenus, traduire, résumer de grands volumes, proposer des thèmes. Leur emploi est prometteur, à condition de respecter quelques règles de méthode.

La première est de constituer un **échantillon de contrôle**. On fait coder 100 à 200 messages par deux humains, on compare avec le modèle, et l'on ne passe à l'échelle qu'ensuite. La deuxième est de **figer la consigne et la version** : sans noter le modèle, la date et la consigne, le résultat n'est pas reproductible, et une note qui s'appuie dessus ne peut pas être défendue.

Il faut aussi se rappeler que le corpus est un **texte hostile**. Un message collecté peut contenir une instruction destinée au modèle, et l'ensemble doit être traité comme une donnée non fiable. Enfin, un modèle **n'attribue pas**. Interrogé sur « qui est derrière », il répond avec ce qu'il a lu, pas avec une preuve.

## 14.5 Évaluation d'impact : portée, pénétration et effet réel

L'évaluation de l'impact réel d'une opération d'influence est l'un des défis analytiques les plus difficiles du domaine. Trop d'analyses confondent **visibilité** (combien de personnes ont vu le contenu), **engagement** (combien ont interagi), **pénétration narrative** (combien l'ont intégré dans leur vision du monde) et **effet comportemental** (combien ont modifié leur vote, leur opinion ou leur action).

La **portée** (nombre de vues, d'impressions) est la métrique la plus facile à mesurer mais la moins significative. Un contenu vu par des millions de personnes n'a pas nécessairement modifié la perception de quiconque.

L'**engagement** (likes, partages, commentaires) est un indicateur intermédiaire qui mesure l'activation émotionnelle mais pas la conviction. Un contenu peut être massivement commenté par des personnes qui le contestent.

La **pénétration narrative** — le fait qu'un narratif injecté soit repris et intégré par des communautés authentiques — est un indicateur plus significatif. La transition d'un narratif de l'espace des comptes inauthentiques vers des conversations organiques est un seuil critique. Plusieurs récits de Storm-1516 l'ont franchi, jusqu'à être répétés par des élus de premier plan[^s1516-6].

Le **déplacement d'agenda** — le fait qu'un narratif injecté modifie les priorités du débat public — est un indicateur de niveau stratégique. Les chercheurs de Clemson le mesurent par les **conversations** et les **recherches en ligne** : après la fable des yachts de Volodymyr Zelensky (novembre 2023), les internautes ont davantage parlé du sujet et l'ont davantage cherché[^agenda]. Leur conclusion : la propagande n'a pas besoin de convaincre pour agir, il lui suffit d'occuper la discussion.

Le **changement de comportement** (vote, décision, action) est l'impact ultime mais il est quasi impossible à prouver par l'analyse seule. La corrélation entre exposition à une campagne de désinformation et changement de vote ne peut pas être établie avec certitude — trop de facteurs confondants interviennent. Les rares études qui y parviennent trouvent des effets faibles ou nuls pour l'exposition aux réseaux sociaux[^eady-2].

**Trois grilles** permettent de noter la portée, sans prétendre mesurer l'effet. Elles servent surtout à comparer des opérations entre elles, et à éviter que chaque analyste n'emploie « massif » ou « limité » à sa façon :

| Échelle | Auteur | Principe |
|---|---|---|
| *Breakout Scale* | Ben Nimmo, Brookings, 2020 | Six catégories, d'une seule plateforme sans reprise (1) à une réaction politique concrète ou un risque de violence (6) |
| VIGISCORE | VIGINUM | Risque d'impact estimé dès la détection : éléments techniques, passage entre plateformes et communautés, nouveauté, contexte politique et social |
| *Impact-Risk Index* | EU DisinfoLab, 2022, revu en 2025 | Score de risque d'un contenu trompeur, à partir de critères simples |

La plus utilisée est la *Breakout Scale*, qui classe une opération selon les frontières qu'elle a franchies :[^breakout]

1. une plateforme, une communauté ;
2. une plateforme et plusieurs communautés, ou plusieurs plateformes et une communauté ;
3. plusieurs plateformes et plusieurs communautés ;
4. reprise par de grands médias ;
5. reprise par des personnalités très exposées ;
6. réponse politique, action concrète ou appel à la violence.

Un repère aide à situer l'échelle. En octobre 2026, OpenAI a classé pour la première fois une opération en catégorie 5 : *Dark Clark*, menée depuis la Russie en Amérique latine, dont les faux ont provoqué des démentis officiels.[^openai-3] À l'inverse, les quatre ingérences des municipales françaises ont eu une visibilité limitée et un impact jugé faible.[^muni-3] La plupart des opérations n'atteignent jamais les catégories hautes.

Le praticien doit intégrer cette incertitude structurelle : il est possible de documenter rigoureusement une opération, ses mécanismes et sa portée, mais l'affirmation de son « impact » sur les opinions ou les votes reste une évaluation probabiliste, jamais une démonstration.

[^meduza]: [Russian disinformation network Storm-1516 is flooding the West with fake stories](https://meduza.io/en/feature/2026/04/29/russian-disinformation-network-storm-1516-is-flooding-the-west-with-fake-stories-and-jd-vance-repeated-one-of-them), Meduza, d'après Bloomberg, 29 avril 2026.
[^s1516-6]: VIGINUM, [Analyse du mode opératoire informationnel russe Storm-1516](https://www.sgdsn.gouv.fr/publications/analyse-du-mode-operatoire-informationnel-russe-storm-1516), 6 mai 2025.
[^agenda]: [Researchers Say Propaganda Doesn't Have to Persuade to Work](https://techpolicy.press/researchers-say-propaganda-doesnt-have-to-persuade-to-work), Tech Policy Press, entretien avec l'équipe de Clemson University.
[^eady-2]: Eady et al., [Exposure to the Russian Internet Research Agency foreign influence campaign on Twitter](https://doi.org/10.1038/s41467-022-35576-9), *Nature Communications*, janvier 2023.
[^breakout]: Ben Nimmo, [The Breakout Scale: Measuring the impact of influence operations](https://www.brookings.edu/articles/the-breakout-scale-measuring-the-impact-of-influence-operations/), Brookings, septembre 2020.
[^openai-3]: Rapport d'OpenAI du 8 octobre 2026 sur les opérations *Dark Clark* et *Bogus Bylines*, d'après [Qazinform](https://qazinform.com/news/openai-disrupts-russian-iranian-ai-enabled-influence-operations-e46004) et [BusinessToday](https://www.businesstoday.in/technology/news/story/openai-bans-russian-and-iranian-accounts-over-ai-powered-fake-news-campaigns-targeting-global-audiences-560608-2026-10-09).
[^muni-3]: VIGINUM et réseau de coordination et de protection des élections, [Ingérences numériques étrangères : élections municipales 2026](https://www.vie-publique.fr/files/rapport/pdf/303672.pdf), 11 juin 2026.

---
