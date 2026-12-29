---
title: Chapitre 10 — Ciblage, micro-targeting et arme des données personnelles
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

## 10.1 Le ciblage d'audience dans les opérations d'influence

Les opérations d'influence ne visent pas une population dans son ensemble — elles segmentent et ciblent des audiences spécifiques en fonction de leur vulnérabilité à un narratif donné. Le ciblage peut être démographique (tranche d'âge, genre, catégorie socioprofessionnelle), géographique (région, ville, quartier), politique (sympathisants d'un parti, abstentionnistes), émotionnel (personnes anxieuses, en colère, méfiantes) ou communautaire (diaspora, minorité linguistique, communauté religieuse).

L'IRA a démontré en 2016 un ciblage extrêmement granulaire des fractures sociales américaines — des comptes spécifiquement conçus pour cibler les communautés afro-américaines, les communautés hispaniques, les chrétiens évangéliques, les vétérans militaires, chacun avec des narratifs adaptés. Ce n'est pas un ciblage algorithmique sophistiqué mais une segmentation manuelle par des opérateurs ayant une bonne compréhension des dynamiques sociales du pays cible.

## 10.2 L'exploitation des données personnelles

Le modèle Cambridge Analytica — collecte de données personnelles via une application tierce, profilage psychographique, ciblage publicitaire individualisé — a sensibilisé l'opinion au risque d'exploitation des données pour l'influence. Depuis 2018, les plateformes ont restreint l'accès aux données (fermeture de l'API Graph de Facebook, restriction des APIs Twitter/X), mais les data brokers continuent de commercialiser des profils comportementaux à grande échelle. Les fuites de données massives (des milliards de records exposés chaque année) constituent une autre source de données exploitables.

En pratique, les opérations documentées ciblent moins des **individus** que des **communautés** et des thèmes : il est plus simple d'exploiter une fracture existante que de profiler chaque personne. La publicité reste un vecteur, et elle a pour l'analyste un grand avantage : elle laisse des traces publiques. La recherche se conduit en quatre temps :

1. Ouvrir la bibliothèque publicitaire de Meta, de Google ou de TikTok.
2. Chercher par page, par mot-clé et par domaine, **toutes catégories confondues**.
3. Relever le payeur déclaré, les dates, le public et les pays visés.
4. Comparer avec d'autres pages : mêmes visuels, mêmes heures de lancement, même moyen de paiement affiché.

Les **sondages en ligne** sont un autre filon récent, qui sert à la fois à influencer et à collecter. En 2026, un réseau d'ANO Dialog a diffusé de faux sondages en Moldavie, puis présenté les résultats comme des statistiques.[^metah2-6]

## 10.3 Le ciblage des diasporas

Le ciblage des diasporas est un mode opératoire spécifique qui exploite les communautés linguistiques et culturelles vivant hors de leur pays d'origine. Elles sont visées parce qu'elles votent, financent ou contestent, et parce que peu de modérateurs parlent leur langue.

Les exemples documentés sont variés. Les **russophones** des pays baltes et d'Allemagne reçoivent un récit de la discrimination, porté par des médias pro-Kremlin. Les **Chinois** de l'étranger sont la cible de Spamouflage, qui cherche à la fois à maintenir l'adhésion au récit officiel de Pékin et à intimider les dissidents. Les **Turcs** d'Europe sont exposés à des campagnes favorables au pouvoir d'Ankara. Quant aux **Arméniens** d'Allemagne, de France et des États-Unis, ils ont vu apparaître avant les législatives de juin 2026 de fausses jeunes femmes générées par IA, qui donnaient un avis « personnel » sur le pays.[^metah2-6]

Ce dernier cas illustre une capacité nouvelle : l'IA permet d'adapter le présentateur lui-même, avec son accent, son apparence et son vocabulaire local.[^vigia-2]

> **Répression transnationale.** Quand la même infrastructure menace des opposants nommés, on sort de l'influence : il y a des victimes. Prévenir les autorités et protéger les personnes passe avant la cartographie.

## 10.4 Telegram et les espaces non modérés

Le déplacement progressif des opérations d'influence vers des espaces moins modérés — Telegram en premier lieu, mais aussi Discord, WhatsApp, groupes Facebook privés — représente un défi majeur pour la détection. Telegram fonctionne comme un espace de transit et d'amplification central : les canaux de diffusion permettent de toucher des dizaines de milliers d'abonnés, les groupes permettent la coordination, et les bots facilitent l'automatisation. Le rapport VIGINUM sur Storm-1516 identifie Telegram comme le vecteur de diffusion final vers les audiences russophones, avec quelques chaînes qui publient presque toujours les premières. Repérer ces **chaînes d'amorçage** permet d'anticiper la suite.

[^metah2-6]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.
[^vigia-2]: VIGINUM, *Défis et opportunités de l'intelligence artificielle dans la lutte contre les manipulations de l'information*, 7 février 2025 ([liste des publications](https://www.sgdsn.gouv.fr/viginum/publications)).

---
