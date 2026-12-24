---
title: HUMINT & social engineering
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
format: cours
revue: '2026-12-24'
---

**Cours de référence — Niveau expert opérationnel**
**Version de décembre 2026**

---

> **Positionnement dans la bibliothèque**
> Le cours *Cybersécurité du quotidien* traite le social engineering du point de vue de la victime (reconnaître, se protéger). Le cours *Intelligence économique* traite l'HUMINT d'entreprise légal (salons, debriefing). Le présent cours adopte le prisme méthodologique complet du praticien — red teamer, testeur d'intrusion physique, analyste en contre-ingénierie sociale, enquêteur — avec la dimension offensive (techniques) ET défensive (détection, formation, résilience).

---

## Sommaire

- [Partie I — Fondations](01-partie-i-fondations/index.md)
    - [Chapitre 1 — Le facteur humain : pourquoi les humains sont le maillon](01-partie-i-fondations/01-chapitre-1-le-facteur-humain-pourquoi-les-humains.md)
    - [Chapitre 2 — Psychologie de la manipulation : les mécanismes profonds](01-partie-i-fondations/02-chapitre-2-psychologie-de-la-manipulation-les-meca.md)
    - [Chapitre 3 — Le HUMINT dans le monde du renseignement](01-partie-i-fondations/03-chapitre-3-le-humint-dans-le-monde-du-renseignemen.md)
    - [Chapitre 4 — Les profils vulnérables et les facteurs de risque](01-partie-i-fondations/04-chapitre-4-les-profils-vulnerables-et-les-facteurs.md)
    - [Chapitre 5 — Reconnaissance et OSINT préparatoire](01-partie-i-fondations/05-chapitre-5-reconnaissance-et-osint-preparatoire.md)
- [Partie II — Social engineering numérique](02-partie-ii-social-engineering-numerique/index.md)
    - [Chapitre 6 — Phishing : méthodologie et sophistication](02-partie-ii-social-engineering-numerique/01-chapitre-6-phishing-methodologie-et-sophistication.md)
    - [Chapitre 7 — Vishing : l'arme de la voix](02-partie-ii-social-engineering-numerique/02-chapitre-7-vishing-l-arme-de-la-voix.md)
    - [Chapitre 8 — Smishing, messageries, collaboration et vecteurs alternatifs](02-partie-ii-social-engineering-numerique/03-chapitre-8-smishing-messageries-collaboration-et-v.md)
    - [Chapitre 9 — BEC (Business Email Compromise) et fraude au président](02-partie-ii-social-engineering-numerique/04-chapitre-9-bec-business-email-compromise-et-fraude.md)
    - [Chapitre 10 — Intrusion numérique par social engineering](02-partie-ii-social-engineering-numerique/05-chapitre-10-intrusion-numerique-par-social-enginee.md)
    - [Chapitre 11 — Capstone Partie II](02-partie-ii-social-engineering-numerique/06-chapitre-11-capstone-partie-ii.md)
- [Partie III — Social engineering physique](03-partie-iii-social-engineering-physique/index.md)
    - [Chapitre 12 — Reconnaissance physique et planification](03-partie-iii-social-engineering-physique/01-chapitre-12-reconnaissance-physique-et-planificati.md)
    - [Chapitre 13 — Techniques d'intrusion physique](03-partie-iii-social-engineering-physique/02-chapitre-13-techniques-d-intrusion-physique.md)
    - [Chapitre 14 — Élicitation en face-à-face](03-partie-iii-social-engineering-physique/03-chapitre-14-elicitation-en-face-a-face.md)
    - [Chapitre 15 — Manipulation psychologique avancée](03-partie-iii-social-engineering-physique/04-chapitre-15-manipulation-psychologique-avancee.md)
    - [Chapitre 16 — Capstone Partie III](03-partie-iii-social-engineering-physique/05-chapitre-16-capstone-partie-iii.md)
- [Partie IV — L'attaquant : perspectives offensives](04-partie-iv-l-attaquant-perspectives-offensives/index.md)
    - [Chapitre 17 — Le social engineering dans les APT](04-partie-iv-l-attaquant-perspectives-offensives/01-chapitre-17-le-social-engineering-dans-les-apt.md)
    - [Chapitre 18 — L'ingénierie sociale dans la fraude et la criminalité organisée](04-partie-iv-l-attaquant-perspectives-offensives/02-chapitre-18-l-ingenierie-sociale-dans-la-fraude-et.md)
    - [Chapitre 19 — Red team social engineering](04-partie-iv-l-attaquant-perspectives-offensives/03-chapitre-19-red-team-social-engineering.md)
    - [Chapitre 20 — Capstone Partie IV](04-partie-iv-l-attaquant-perspectives-offensives/04-chapitre-20-capstone-partie-iv.md)
- [Partie V — Défense et contre-ingénierie sociale](05-partie-v-defense-et-contre-ingenierie-sociale/index.md)
    - [Chapitre 21 — Sensibilisation : au-delà du e-learning annuel](05-partie-v-defense-et-contre-ingenierie-sociale/01-chapitre-21-sensibilisation-au-dela-du-e-learning.md)
    - [Chapitre 22 — Contre-élicitation et protection des informations](05-partie-v-defense-et-contre-ingenierie-sociale/02-chapitre-22-contre-elicitation-et-protection-des-i.md)
    - [Chapitre 23 — Défense technique contre le social engineering](05-partie-v-defense-et-contre-ingenierie-sociale/03-chapitre-23-defense-technique-contre-le-social-eng.md)
    - [Chapitre 24 — Réponse à un incident de social engineering](05-partie-v-defense-et-contre-ingenierie-sociale/04-chapitre-24-reponse-a-un-incident-de-social-engine.md)
    - [Chapitre 25 — Capstone Partie V](05-partie-v-defense-et-contre-ingenierie-sociale/05-chapitre-25-capstone-partie-v.md)
- [Partie VI — Dimensions avancées](06-partie-vi-dimensions-avancees/index.md)
    - [Chapitre 26 — Social engineering et IA : la révolution en cours](06-partie-vi-dimensions-avancees/01-chapitre-26-social-engineering-et-ia-la-revolution.md)
    - [Chapitre 27 — Sécurité physique avancée : au-delà du badge](06-partie-vi-dimensions-avancees/02-chapitre-27-securite-physique-avancee-au-dela-du-b.md)
    - [Chapitre 28 — Élicitation, investigation et contre-ingérence](06-partie-vi-dimensions-avancees/03-chapitre-28-elicitation-investigation-et-contre-in.md)
- [Partie VII — Synthèse et cas pratiques](07-partie-vii-synthese-et-cas-pratiques/index.md)
    - [Chapitre 29 — Cas de synthèse : opération de social engineering multi-vecteurs](07-partie-vii-synthese-et-cas-pratiques/01-chapitre-29-cas-de-synthese-operation-de-social-en.md)
    - [Chapitre 30 — Le métier d'expert en social engineering](07-partie-vii-synthese-et-cas-pratiques/02-chapitre-30-le-metier-d-expert-en-social-engineeri.md)
- [Annexes](08-annexes/index.md)
    - [Annexe A — Glossaire (80+ termes)](08-annexes/01-annexe-a-glossaire-80-termes.md)
    - [Annexe B — Cheat sheets](08-annexes/02-annexe-b-cheat-sheets.md)
    - [Annexe C — Tableau d'outils de référence](08-annexes/03-annexe-c-tableau-d-outils-de-reference.md)
    - [Annexe D — Templates opérationnels](08-annexes/04-annexe-d-templates-operationnels.md)
    - [Annexe E — Ressources et formation](08-annexes/05-annexe-e-ressources-et-formation.md)
    - [Annexe F — Cadre juridique](08-annexes/06-annexe-f-cadre-juridique.md)
    - [Annexe G — Mapping de la bibliothèque](08-annexes/07-annexe-g-mapping-de-la-bibliotheque.md)
