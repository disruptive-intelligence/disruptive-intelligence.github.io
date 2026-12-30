---
title: Chapitre 28 — Élicitation, investigation et contre-ingérence
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie VI — Dimensions avancées
  - index.md
---

usages encadrés et expertise

## 28.1 L'élicitation comme outil d'investigation

Les techniques d'élicitation ne sont pas réservées aux attaquants et aux services de renseignement. Elles sont utilisées légalement dans de nombreux contextes professionnels.

**Les enquêteurs privés** sont encadrés par le Code de la sécurité intérieure (art. L.621-1 et suivants) : agrément, carte professionnelle, autorisation du CNAPS. La loi les autorise à recueillir des informations **sans révéler leur qualité ni l'objet de leur mission**.[^detective] Les techniques d'élicitation conversationnelle (questions ouvertes, partage réciproque, silence stratégique) leur sont donc ouvertes.

Cette liberté a des bornes nettes. L'enquêteur ne peut ni se prévaloir de l'autorité publique, ni prendre l'identité d'une personne réelle, ni enregistrer des paroles privées à l'insu de celui qui parle. Il ne peut pas davantage obtenir par ruse des données protégées auprès d'une banque, d'un organisme de santé ou d'un opérateur.

**La valeur de la preuve.** Depuis un arrêt d'assemblée plénière du 22 décembre 2023, une preuve déloyale n'est plus écartée d'office devant le juge civil : il met en balance le droit à la preuve et les droits atteints. Admettre la preuve n'efface pas l'infraction éventuellement commise pour l'obtenir.

**Les journalistes d'investigation** utilisent des techniques proches de l'élicitation pour obtenir des informations de sources. Le droit français protège le secret des sources journalistiques, ce qui crée un cadre juridique spécifique.

**Les responsables conformité** mènent des entretiens d'enquête interne, consentis et identifiés, à distinguer de l'élicitation. Bonnes pratiques : informer la personne de l'objet et du cadre, entretien à deux, compte rendu relu et signé, possibilité de se faire assister, protection du lanceur d'alerte.

## 28.2 Le pretexting dans les enquêtes : cadre légal

Le pretexting — l'utilisation d'un faux prétexte pour obtenir des informations — est juridiquement encadré de manière stricte.

En France, il n'existe pas d'autorisation générale du prétexte ni d'interdiction générale. Ce sont les moyens employés qui font l'infraction. La fabrication et l'usage de faux documents sont réprimés par les articles 441-1 et suivants du Code pénal, l'usurpation de l'identité d'une personne réelle par l'article 226-4-1, l'enregistrement de paroles privées sans le consentement de leur auteur par l'article 226-1. L'obtention d'un bien, d'un service ou d'un acte par tromperie relève de l'escroquerie (art. 313-1), et la collecte déloyale de données personnelles de l'article 226-18.

Ces règles limitent les techniques disponibles pour les enquêteurs privés et les responsables conformité par rapport aux pratiques anglo-saxonnes.

Aux États-Unis, le prétexte est plus largement toléré, sauf pour obtenir des données financières ou téléphoniques, où des lois fédérales l'interdisent.

Le test autorisé reste dans ce cadre. La lettre de mission fait disparaître le caractère non autorisé d'une intrusion dans les systèmes et les locaux **de l'organisation qui signe**. Elle ne vaut pas consentement des salariés à être enregistrés, ni des tiers à voir leur nom utilisé, et ne couvre ni les visiteurs, ni les voisins, ni les prestataires (19.6).

## 28.3 Investigation sur les arnaques de social engineering

L'investigation post-incident sur une arnaque de social engineering combine analyse technique et analyse relationnelle.

**Analyse technique.** Forensique email (headers, infrastructure de phishing — domaines, hébergement, certificats), analyse de la landing page (code source, exfiltration des données), traçage des flux financiers (pour le BEC — les fonds transitent typiquement par plusieurs comptes avant d'être convertis en crypto-monnaie ou retirés en liquide).

**Analyse OSINT.** Investigation sur les éléments identifiants de l'attaquant : numéros de téléphone (opérateur d'origine, réputation ; la géolocalisation d'une ligne est réservée à la justice), domaines (RDAP, historique DNS, certificats, hébergement), profils en ligne (analyse de la fabrication des faux profils, recherche d'image inversée), et croisement avec les bases de données d'incidents connus.

**Coopération.** Avec les plateformes (signalement des faux profils, demande de désactivation), avec les banques (gel de fonds, traçage des virements), avec les forces de l'ordre (dépôt de plainte, transmission des éléments techniques), et avec les agences de renseignement si l'incident relève de l'ingérence étrangère (DGSI en France). Ne pas contacter soi-même le fraudeur ni « piéger » son compte : cela prévient l'adversaire et peut constituer une infraction.

## 28.4 L'entretien et l'interrogatoire

Les techniques d'entretien professionnel (modèle PEACE — Preparation and Planning, Engage and Explain, Account, Closure, Evaluate) et l'entretien cognitif sont des outils d'investigation légaux distincts de l'élicitation.

La différence fondamentale : l'entretien est consenti et identifié (la personne sait qu'elle est interrogée et accepte de répondre), l'élicitation est clandestine (la personne ne sait pas qu'elle est interrogée). Cette distinction a des implications juridiques et éthiques majeures.

Le modèle PEACE a été introduit en Angleterre et au pays de Galles en 1992, après plusieurs erreurs judiciaires fondées sur de faux aveux. Il privilégie le récit libre, les questions ouvertes et non suggestives, puis la confrontation calme avec les éléments déjà réunis. Il a inspiré les **principes de Méndez** (2021), référence internationale actuelle, qui retiennent que les méthodes non coercitives obtiennent de meilleures informations, et que la contrainte produit de faux aveux.[^mendez]

Le modèle s'applique très bien à un **incident d'ingénierie sociale**, avec la personne piégée. Le déroulement suit ses cinq étapes :

1. **Préparer** : ce que l'on sait déjà, ce que l'on cherche. Voir la personne vite, la mémoire s'altère en quelques heures.
2. **Expliquer** : le but est de comprendre l'attaque, pas de chercher un coupable.
3. **Laisser raconter** sans interrompre, du début à la fin, puis revenir sur les moments importants.
4. **Préciser** par des questions ouvertes : « Que s'est-il passé juste après ? », et non « Vous lui avez donné votre code, n'est-ce pas ? ».
5. **Clore** : relire, demander ce qui a été oublié, dire ce qui va suivre. Une personne qui a honte rappellera si on lui laisse la porte ouverte.

**Les questions qui suggèrent** modifient le souvenir lui-même. Ne pas donner les détails connus de l'enquête avant le récit libre.

## 28.5 Le témoignage de l'expert

L'expert en social engineering peut être amené à intervenir dans un cadre judiciaire : rapport d'expertise (analyse technique d'une arnaque, évaluation de la sophistication de l'attaque, évaluation de la responsabilité de la victime), expertise judiciaire (désigné par un tribunal pour éclairer une décision de justice), et contre-expertise (analyse critique d'un rapport d'expertise adverse).

L'expert doit être capable d'expliquer des concepts techniques complexes (phishing, deepfake, élicitation) à un public non technique (magistrats, jurés, assureurs) de manière claire, rigoureuse et neutre. La crédibilité de l'expert repose sur ses qualifications, son expérience, la rigueur de sa méthodologie et sa capacité à distinguer fait établi, hypothèse probable et piste exploratoire.

[^detective]: Bpifrance Création, [Agent de recherches privées, réglementation](https://bpifrance-creation.fr/activites-reglementees/agent-recherches-privees) ; Cabinet Kohen, [rapport de détective et preuve](https://kohenavocats.fr/2026/12/18/detective-prive-concurrence-deloyale-rapport-preuve-recevable/), décembre 2026.
[^mendez]: Association pour la prévention de la torture, [Principes relatifs aux entretiens efficaces dans le cadre d'enquêtes](https://www.apt.ch/sites/default/files/publications/apt_PoEI_FR_03.pdf) (principes de Méndez), 2021 ; Conseil de l'Europe, [Guide de l'entretien d'enquête](https://rm.coe.int/guide-to-investigative-interviewing-fr/1680925ba1).

---
