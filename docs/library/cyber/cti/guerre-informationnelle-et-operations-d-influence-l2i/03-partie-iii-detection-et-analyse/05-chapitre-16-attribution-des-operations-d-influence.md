---
title: Chapitre 16 — Attribution des opérations d'influence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie III — Détection et analyse
  - index.md
---

## 16.1 Niveaux d'attribution

L'attribution est un processus en couches. L'**attribution technique** identifie l'infrastructure et les moyens utilisés, à partir d'éléments objectivables et vérifiables. L'**attribution opérationnelle** identifie les personnes ou entités qui ont conduit l'opération, en ajoutant des éléments d'enquête : fuites, erreurs de sécurité, paiements. L'**attribution stratégique** identifie le commanditaire. C'est le niveau le plus difficile à atteindre, car celui qui commande est généralement séparé de l'exécutant par une chaîne d'intermédiaires.

| Niveau | Question | Ce qui l'établit |
|---|---|---|
| **Technique** | Avec quels moyens ? | Domaines, serveurs, comptes, outils, procédures |
| **Opérationnel** | Qui exécute ? | Personnes et sociétés : fuites, erreurs, paiements |
| **Stratégique** | Qui commande ? | Contrats, consignes, financement. Souvent hors sources ouvertes |

En France, les mots ont un sens précis. VIGINUM **caractérise** une ingérence à partir d'indices ouverts. L'**imputation** technique relève des services de renseignement. L'**attribution** publique est une décision politique.[^aud-3]

**Storm-1516 montre comment une attribution se durcit avec le temps.** En décembre 2023, l'université de Clemson décrit une chaîne de blanchiment pro-russe, sans l'attribuer à un service. Un an plus tard, en décembre 2024, le Trésor américain sanctionne le Centre d'expertise géopolitique et désigne le GRU.[^ofac-2]

En mai 2025, VIGINUM documente 77 opérations. La technique est solide, les exécutants sont identifiés, mais le commanditaire est encore présenté avec prudence.[^s1516-7] Le 12 décembre 2025, Berlin convoque l'ambassadeur russe, attribue l'ingérence dans les législatives de février à Storm-1516 et cite des organisations soutenues par le GRU.[^berlin] En juin 2026, enfin, le rapport français écrit sans détour que Storm-1516 est attribué à l'unité 29155 du GRU, avec l'appui du CEG.[^muni-4]

Il a donc fallu deux ans et demi, et les efforts de quatre acteurs différents, pour passer de la description à l'affirmation. La leçon est qu'une attribution **évolue** : il faut dater chaque niveau de confiance, et ne pas citer un rapport de 2025 comme l'état actuel.

## 16.2 Méthodes d'attribution

L'OSINT sur l'infrastructure (domaines, hébergement, certificats, historique d'enregistrement) est la base de l'attribution technique. L'**analyse linguistique** peut fournir des indices : erreurs de traduction spécifiques, idiomatismes caractéristiques, horaires d'activité. L'**analyse des TTPs** permet de comparer le mode opératoire avec des opérations précédemment attribuées — un acteur a tendance à réutiliser les mêmes outils, les mêmes techniques et les mêmes patterns, ce qui constitue une « signature opérationnelle ». Le renseignement complémentaire (HUMINT, SIGINT) peut fournir des éléments décisifs mais reste hors du périmètre de l'analyste civil.

VIGINUM a développé une doctrine d'utilisation d'OpenCTI (plateforme open source de threat intelligence) pour structurer le suivi des modes opératoires informationnels, en modélisant les acteurs, les campagnes, les infrastructures, les narratifs, les observables et leurs relations dans un format STIX interopérable. Cette approche systématique permet de capitaliser sur les investigations successives et de renforcer progressivement l'attribution.

**Les fuites internes** ont changé l'attribution. Les documents de la Social Design Agency (2024) et ceux de « la Compagnie » (1 431 pages, février 2026) donnent des budgets, des consignes et des noms. Deux précautions : un document fuité s'authentifie (Ch.9), et il **exagère** souvent les résultats, car il sert à justifier un contrat.

## 16.3 Limites et biais d'attribution

Le **false flag** — un acteur A se faisant passer pour un acteur B — est un risque structurel. Planter des indices techniques pointant vers un acteur connu est possible : en 2018, le logiciel Olympic Destroyer imitait un code nord-coréen alors qu'il venait du GRU. La prudence dans l'attribution est une nécessité méthodologique, pas une faiblesse.

Le **biais d'attribution** est un risque cognitif : on attribue plus facilement une opération à un adversaire connu. Si un analyste surveille principalement les opérations russes, il risque d'interpréter tout signal comme d'origine russe. La diversification des hypothèses et la recherche active d'explications alternatives sont des pratiques de rigueur essentielles.

Trois raisonnements fautifs reviennent sans cesse. Le premier déduit l'auteur du **bénéfice** : que Moscou profite d'un récit ne prouve pas que Moscou l'ait lancé. Le deuxième conclut du **même outil** au même acteur, alors que les réseaux de comptes se louent ; un même parc a servi des campagnes russes et chinoises.[^eeas4-4] Le troisième compte les **citations en boucle** comme des confirmations. Cinq articles qui citent le même rapport font une seule source.

La dimension **diplomatique** influence le timing et le contenu de l'attribution publique. Une attribution techniquement solide peut être retardée ou modulée pour des raisons politiques — ce qui crée une tension entre l'exigence technique de l'analyste et les considérations stratégiques du décideur.

## 16.4 La chaîne attribution → décision → action

L'attribution n'est pas une fin en soi — elle alimente une chaîne de décision. Une fois l'attribution posée et le niveau de confiance évalué, les options incluent : le signalement au politique (briefing interministériel), la notification aux plateformes (pour obtenir des takedowns), la publication (attribution publique — naming and shaming), l'action diplomatique (protestations, sanctions), la coopération avec les partenaires (partage de renseignement), et dans certains cas, des actions judiciaires.

Le choix de la réponse dépend du niveau de confiance dans l'attribution, du contexte diplomatique, de l'impact estimé de l'opération, et de l'évaluation des conséquences de chaque option de réponse. L'analyste documente et recommande — le décideur arbitre.

[^aud-3]: Assemblée nationale, [audition du SGDSN et de VIGINUM](https://www.assemblee-nationale.fr/dyn/17/comptes-rendus/cion_afetr/l17cion_afetr2526058_compte-rendu.pdf), 28 avril 2026.
[^ofac-2]: Trésor américain, [Treasury Sanctions Entities in Iran and Russia That Attempted to Interfere in the U.S. 2024 Election](https://home.treasury.gov/news/press-releases/jy2766), 31 décembre 2024.
[^s1516-7]: VIGINUM, [Analyse du mode opératoire informationnel russe Storm-1516](https://www.sgdsn.gouv.fr/publications/analyse-du-mode-operatoire-informationnel-russe-storm-1516), 6 mai 2025.
[^berlin]: [Germany summons Russian ambassador over cyberattack, disinformation](https://therecord.media/germany-summons-russian-ambassador-cyberattack-disinformation), The Record, 12 décembre 2025.
[^muni-4]: VIGINUM et réseau de coordination et de protection des élections, [Ingérences numériques étrangères : élections municipales 2026](https://www.vie-publique.fr/files/rapport/pdf/303672.pdf), 11 juin 2026.
[^eeas4-4]: SEAE, [4th EEAS Annual Report on Foreign Information Manipulation and Interference Threats](https://www.eeas.europa.eu/eeas/4th-eeas-annual-report-foreign-information-manipulation-and-interference-threats_en), mars 2026.

---
