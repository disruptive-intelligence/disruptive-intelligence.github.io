---
title: Chapitre 13 — Niveaux de confiance et formulation analytique
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie III — L''analyse : le cœur du métier'
  - index.md
---

## 13.1 Les trois niveaux

**Confiance élevée :** la conclusion est basée sur des informations de haute qualité provenant de sources multiples et indépendantes. Les évidences sont convergentes et les hypothèses alternatives sont réfutées ou peu plausibles. L'analyste a un haut degré de certitude, mais la certitude absolue n'existe pas. Formulation : « Nous évaluons avec un niveau de confiance élevé que... »

**Confiance modérée :** la conclusion est basée sur des informations de qualité raisonnable, partiellement corroborées. Certaines hypothèses alternatives restent plausibles mais moins soutenues par les données. Formulation : « Nous évaluons avec un niveau de confiance modéré que... » — c'est le niveau le plus fréquent en CTI.

**Confiance faible :** la conclusion est basée sur des informations fragmentaires, non corroborées, ou provenant de sources à fiabilité limitée. Les hypothèses alternatives sont aussi plausibles que la conclusion principale. Formulation : « Il est possible que... » ou « Les données disponibles sont insuffisantes pour déterminer avec confiance... »

**Probabilité et confiance sont deux choses différentes.** La *probabilité* porte sur l'événement : « il est probable que l'attaquant revienne ». La *confiance* porte sur votre dossier : « notre confiance est faible, car nous ne disposons que d'une source ». Un joueur sait qu'une pièce a une chance sur deux de tomber sur pile, et sa confiance dans ce chiffre est très élevée. À l'inverse, on peut juger une attaque « très probable » en s'appuyant sur une seule conversation de forum, donc avec une confiance faible.

La norme analytique du renseignement américain demande de ne pas mêler les deux dans une même phrase.[^icd] Écrivez donc : « Il est probable que UNC-VOLT tente de revenir dans l'année. Notre confiance dans cette évaluation est modérée : elle repose sur quatre victimes comparables, mais sur aucune observation directe de ses intentions. » Le lecteur sait à la fois ce que vous pensez et ce que vaut votre dossier.

**Des mots que tout le monde comprend de la même façon.** « Probable » évoque 55 % pour l'un et 90 % pour l'autre. Choisissez une échelle, publiez-la dans vos rapports et tenez-vous-y : très peu probable (5 à 20 %), peu probable (20 à 45 %), à peu près une chance sur deux (45 à 55 %), probable (55 à 80 %), très probable (80 à 95 %). L'intérêt n'est pas la précision des nombres. C'est de pouvoir, un an plus tard, compter combien de vos « probables » se sont réalisés.

## 13.2 Les formulations à utiliser et à éviter

**À utiliser :** « Nous évaluons que... » (conclusion analytique), « Les évidences suggèrent que... » (déduction), « Il est plausible que... » (hypothèse), « L'investigation n'a pas pu déterminer... » (inconnue reconnue), « Sous réserve de confirmation par... » (conditionnel).

**À éviter :** « Il est certain que... » (la certitude n'existe pas en renseignement), « Nous savons que... » (trop assertif — on évalue, on ne sait pas), « Il est prouvé que... » (le renseignement n'est pas une preuve judiciaire), « Indubitablement... » (non).

## 13.3 Le « what if I'm wrong »

Pour chaque conclusion clé, l'analyste documente ce qui changerait si elle était fausse et quels indicateurs permettraient de le détecter. Exemple dans MERIDIAN : « Si UNC-VOLT n'est PAS lié au GRU (H1 fausse), les indicateurs de révision seraient : découverte d'un outil custom chinois dans les artefacts, identification d'une infrastructure C2 liée à un groupe chinois connu, ou victimologie incohérente avec les objectifs stratégiques russes (par exemple, ciblage d'un pays allié de la Russie). »

**Rendre la question facile à poser.** « Et si je me trompais ? » reste théorique si personne n'en tire de conséquence. Ajoutez donc une troisième colonne : que ferions-nous ? Si l'acteur se révèle criminel plutôt qu'étatique, la segmentation du réseau industriel reste utile, mais la surveillance des fuites de données passe devant. On découvre souvent que la moitié des recommandations ne dépendent pas de l'attribution. Ce sont celles qu'il faut lancer ce soir, sans attendre d'être sûr.

[^icd]: ODNI, [ICD 203, Analytic Standards](https://www.dni.gov/files/documents/ICD/ICD-203.pdf).

---
