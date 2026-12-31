---
title: Red teaming analytique
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
format: cours
revue: '2026-12-31'
---

*Penser comme l'adversaire pour décider sous incertitude*

**Cours complet — 34 chapitres • 7 parties • 7 annexes**

*Pensée adversaire structurée • Techniques analytiques structurées • Exercices adversariaux • Stress-test décisionnel*

---

## Note d'architecture

Ce cours est construit autour d'une **logique en trois temps**, qui doit rester lisible de bout en bout :

1. **Penser comme l'adversaire** (Parties I-III) — développer la discipline intellectuelle : modéliser la menace, maîtriser les techniques analytiques structurées.
2. **Transformer cette pensée en exercices** (Partie IV) — wargame et tabletop comme deux modalités complémentaires d'un même champ : l'exercice adversarial structuré.
3. **Utiliser cette pensée et ces exercices pour tester l'organisation** (Partie V) — stress-test des plans et des stratégies existantes.

Les deux dernières parties (VI-VII) installent cette capacité dans la durée (programme, anti-patterns, culture) et la consolident par des cas complets.

**Ce cours n'est pas** un cours sur les cyber exercises au sens NIS 2/DORA, ni un cours de gestion de crise, ni un cours de CTI, ni un cours de GRC. Il emprunte à ces disciplines et s'articule avec elles (voir mapping en Annexe F), mais son centre de gravité est unique : **la pensée adversaire appliquée à la décision**.

---

## Fil rouge : Opération MIRRORGATE

> **Contexte narratif — ce fil rouge traverse les 31 premiers chapitres du cours et se conclut au Ch.32.**
>
> **Commandant Diane Lefèvre**, 38 ans, ancienne officier de renseignement (DGSE — Direction du Renseignement Technique), puis consultante senior en CTI chez un MSSP français, est recrutée comme **Directrice du Red Teaming Analytique** chez **Hélio Group** — conglomérat industriel européen (énergie, transport, spatial), 22 000 collaborateurs, 18 pays, classé OIV en France et entité essentielle sous NIS 2, fournisseur critique de l'ESA et d'Euratom.
>
> Le contexte de sa prise de poste est tendu. Six mois plus tôt, Hélio Group a subi une intrusion APT sophistiquée (traitée par le CERT dans le cadre du cours IR de la bibliothèque). L'attaquant — un cluster attribué avec confiance modérée à un acteur étatique — a résidé 14 semaines dans le réseau IT, a pivoté vers l'environnement OT d'une centrale thermique, et n'a été détecté que par un signal faible remonté par un ISAC partenaire. L'éradication a coûté 8 mois-hommes, et le RETEX post-incident a été accablant : le plan de réponse à incident n'avait jamais été testé, la cellule de crise s'est improvisée, la communication réglementaire a été tardive et désordonnée, et le SOC n'avait pas détecté les signaux pourtant présents dans ses propres logs.
>
> Le COMEX mandate Diane avec un objectif clair : **« Plus jamais ça. On veut quelqu'un qui pense comme l'adversaire, qui teste nos plans avant que le réel ne les teste, et qui nous force à regarder ce qu'on ne veut pas voir. »**
>
> La mission se décompose en trois axes — qui structurent le cours : (1) construire la capacité de pensée adversaire structurée d'Hélio Group, (2) mettre cette pensée en exercices, (3) stress-tester l'ensemble du dispositif existant.
>
> L'opération **MIRRORGATE** est le nom de code du programme. Le « miroir » est la métaphore : Diane force l'organisation à se regarder dans le miroir — pas le miroir flatteur des audits de conformité, mais le miroir honnête de la simulation adversaire.

---

## Sommaire

- [Partie I — Fondations (ch.1-4)](01-partie-i-fondations-ch-1-4/index.md)
    - [Chapitre 1 — Définition et frontières](01-partie-i-fondations-ch-1-4/01-chapitre-1-definition-et-frontieres.md)
    - [Chapitre 2 — Origines et positionnement](01-partie-i-fondations-ch-1-4/02-chapitre-2-origines-et-positionnement.md)
    - [Chapitre 3 — Biais cognitifs et défaillances organisationnelles](01-partie-i-fondations-ch-1-4/03-chapitre-3-biais-cognitifs-et-defaillances-organis.md)
    - [Chapitre 4 — Le red teamer analytique](01-partie-i-fondations-ch-1-4/04-chapitre-4-le-red-teamer-analytique.md)
- [Partie II — Penser comme l'adversaire](02-partie-ii-penser-comme-l-adversaire/index.md)
    - [Chapitre 5 — Profilage adversaire](02-partie-ii-penser-comme-l-adversaire/01-chapitre-5-profilage-adversaire.md)
    - [Chapitre 6 — Motivations, contraintes et rationalité de l'adversaire](02-partie-ii-penser-comme-l-adversaire/02-chapitre-6-motivations-contraintes-et-rationalite.md)
    - [Chapitre 7 — Cartographie de la surface d'attaque du point de vue adversaire](02-partie-ii-penser-comme-l-adversaire/03-chapitre-7-cartographie-de-la-surface-d-attaque-du.md)
    - [Chapitre 8 — Modélisation de scénarios d'attaque plausibles](02-partie-ii-penser-comme-l-adversaire/04-chapitre-8-modelisation-de-scenarios-d-attaque-pla.md)
    - [Chapitre 9 — L'adversaire adaptatif](02-partie-ii-penser-comme-l-adversaire/05-chapitre-9-l-adversaire-adaptatif.md)
- [Partie III — Techniques analytiques structurées (ch.10-15)](03-partie-iii-techniques-analytiques-structurees-ch-1/index.md)
    - [Chapitre 10 — Devil's Advocacy](03-partie-iii-techniques-analytiques-structurees-ch-1/01-chapitre-10-devil-s-advocacy.md)
    - [Chapitre 11 — Team A / Team B](03-partie-iii-techniques-analytiques-structurees-ch-1/02-chapitre-11-team-a-team-b.md)
    - [Chapitre 12 — Pre-mortem](03-partie-iii-techniques-analytiques-structurees-ch-1/03-chapitre-12-pre-mortem.md)
    - [Chapitre 13 — Analysis of Competing Hypotheses (ACH)](03-partie-iii-techniques-analytiques-structurees-ch-1/04-chapitre-13-analysis-of-competing-hypotheses-ach.md)
    - [Chapitre 14 — What-If Analysis, indicateurs et signaux d'alerte précoce](03-partie-iii-techniques-analytiques-structurees-ch-1/05-chapitre-14-what-if-analysis-indicateurs-et-signau.md)
    - [Chapitre 15 — Autres TAS](03-partie-iii-techniques-analytiques-structurees-ch-1/06-chapitre-15-autres-tas.md)
- [Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)](04-partie-iv-concevoir-et-conduire-les-exercices-adve/index.md)
    - [Chapitre 16 — Panorama des formats d'exercice adversarial](04-partie-iv-concevoir-et-conduire-les-exercices-adve/01-chapitre-16-panorama-des-formats-d-exercice-advers.md)
    - [Chapitre 17 — Wargame](04-partie-iv-concevoir-et-conduire-les-exercices-adve/02-chapitre-17-wargame.md)
    - [Chapitre 18 — Wargame : conception, scénarisation et conduite](04-partie-iv-concevoir-et-conduire-les-exercices-adve/03-chapitre-18-wargame-conception-scenarisation-et-co.md)
    - [Chapitre 19 — Tabletop](04-partie-iv-concevoir-et-conduire-les-exercices-adve/04-chapitre-19-tabletop.md)
    - [Chapitre 20 — Tabletop : conception des injects et conduite](04-partie-iv-concevoir-et-conduire-les-exercices-adve/05-chapitre-20-tabletop-conception-des-injects-et-con.md)
    - [Chapitre 21 — L'exercice hybride](04-partie-iv-concevoir-et-conduire-les-exercices-adve/06-chapitre-21-l-exercice-hybride.md)
    - [Chapitre 22 — Facilitation, observation et RETEX](04-partie-iv-concevoir-et-conduire-les-exercices-adve/07-chapitre-22-facilitation-observation-et-retex.md)
- [Partie V — Stress-tester l'organisation (ch.23-27)](05-partie-v-stress-tester-l-organisation-ch-23-27/index.md)
    - [Chapitre 23 — La logique du stress-test](05-partie-v-stress-tester-l-organisation-ch-23-27/01-chapitre-23-la-logique-du-stress-test.md)
    - [Chapitre 24 — Stress-test de la stratégie de cybersécurité](05-partie-v-stress-tester-l-organisation-ch-23-27/02-chapitre-24-stress-test-de-la-strategie-de-cyberse.md)
    - [Chapitre 25 — Stress-test du plan de réponse à incident](05-partie-v-stress-tester-l-organisation-ch-23-27/03-chapitre-25-stress-test-du-plan-de-reponse-a-incid.md)
    - [Chapitre 26 — Stress-test des plans de continuité et de reprise (PCA/PRA)](05-partie-v-stress-tester-l-organisation-ch-23-27/04-chapitre-26-stress-test-des-plans-de-continuite-et.md)
    - [Chapitre 27 — Stress-test de la communication de crise et du dispositif réglementaire](05-partie-v-stress-tester-l-organisation-ch-23-27/05-chapitre-27-stress-test-de-la-communication-de-cri.md)
- [Partie VI — Programme, anti-patterns et culture (ch.28-31)](06-partie-vi-programme-anti-patterns-et-culture-ch-28/index.md)
    - [Chapitre 28 — Construire un programme de red teaming analytique en entreprise](06-partie-vi-programme-anti-patterns-et-culture-ch-28/01-chapitre-28-construire-un-programme-de-red-teaming.md)
    - [Chapitre 29 — Anti-patterns](06-partie-vi-programme-anti-patterns-et-culture-ch-28/02-chapitre-29-anti-patterns.md)
    - [Chapitre 30 — Métriques, évaluation et retour sur investissement](06-partie-vi-programme-anti-patterns-et-culture-ch-28/03-chapitre-30-metriques-evaluation-et-retour-sur-inv.md)
    - [Chapitre 31 — Cultiver la pensée adversaire au quotidien](06-partie-vi-programme-anti-patterns-et-culture-ch-28/04-chapitre-31-cultiver-la-pensee-adversaire-au-quoti.md)
- [Partie VII — Études de cas et synthèse (ch.32-34)](07-partie-vii-etudes-de-cas-et-synthese-ch-32-34/index.md)
    - [Chapitre 32 — Cas complet : red teaming d'une stratégie de défense face à une campagne APT](07-partie-vii-etudes-de-cas-et-synthese-ch-32-34/01-chapitre-32-cas-complet-red-teaming-d-une-strategi.md)
    - [Chapitre 33 — Cas complet : wargame de crise ransomware avec cellule de crise exécutive](07-partie-vii-etudes-de-cas-et-synthese-ch-32-34/02-chapitre-33-cas-complet-wargame-de-crise-ransomwar.md)
    - [Chapitre 34 — Cas complet : tabletop hybride multi-acteurs — attaque hybride sur infrastructure critique](07-partie-vii-etudes-de-cas-et-synthese-ch-32-34/03-chapitre-34-cas-complet-tabletop-hybride-multi-act.md)
- [Annexes](08-annexes.md)
