---
title: Chapitre 17 — Royaume-Uni et Five Eyes
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie V — Puissances cyber occidentales et alliées
  - index.md
---

## 17.1 GCHQ : agence SIGINT et partenaire NSA

**Government Communications Headquarters** (GCHQ) est l’agence britannique d’origine électromagnétique et cyber. Héritière de Bletchley Park (déchiffrement Enigma pendant la Seconde Guerre mondiale), GCHQ est un partenaire étroit de la NSA — la relation US-UK en matière de SIGINT est la plus intégrée au monde, formalisée par l’**UKUSA Agreement** (1946) qui a évolué vers les Five Eyes.

![Vue aérienne du siège circulaire du GCHQ](../../../../assets/apt-menaces-persistantes-avancees-gchq-cheltenham.webp)

*Le siège du GCHQ à Cheltenham, surnommé « le Doughnut ». Image : ministère britannique de la Défense, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:GCHQ-aerial.jpg), [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/).*

**Mission** : collecte SIGINT mondiale, analyse cyber, soutien aux opérations militaires britanniques, protection de la sécurité nationale.

**Structure** : GCHQ dispose d’une branche cyber offensive intégrée au **National Cyber Force** (voir 17.3) et d’une branche défensive dans le **NCSC** (voir 17.2). 

**Publications** : GCHQ publie occasionnellement des analyses techniques, en coordination avec le NCSC. Les attributions GCHQ-NCSC sont parmi les premières dans les attributions coordonnées Five Eyes (NotPetya, SolarWinds, Volt Typhoon).

## 17.2 NCSC : le modèle de protection nationale

**National Cyber Security Centre** (NCSC), créé en 2016 comme partie publique du GCHQ, est l’organisme britannique de protection cyber nationale. Le modèle NCSC est largement considéré comme **une référence internationale** et a inspiré les agences canadienne et australienne. Il diffère du modèle français : l’ANSSI, créée dès 2009, est rattachée au Premier ministre et **séparée** des services de renseignement.

**Caractéristiques du modèle NCSC** :

- **Publications accessibles** : documentation technique de haute qualité, formulée dans un langage accessible aux non-experts.
- **Collaboration directe avec le secteur privé** : « Active Cyber Defence » programme qui offre gratuitement des services aux organisations britanniques (DMARC, protective DNS, takedown de sites de phishing).
- **Early Warning et threat intelligence partagée** : le NCSC partage des alertes avec les organisations inscrites.
- **Cyber Essentials** : certification cybersécurité accessible aux PME britanniques — modèle qui a inspiré d’autres programmes européens.
- **Transparence** : le NCSC communique plus ouvertement que la plupart de ses homologues sur les incidents nationaux et les menaces — tout en respectant les classifications nécessaires.

**Attributions** : le NCSC (avec GCHQ) attribue publiquement des opérations étatiques. Les attributions NotPetya (2018), Volt Typhoon (2023-2024), APT31 (2024), Salt Typhoon (2024) ont été coordonnées avec les partenaires Five Eyes et relayées par le NCSC.

**NCSC Annual Review** : rapport annuel public qui documente les tendances de la menace sur le Royaume-Uni, les opérations de défense, et les priorités. Incidents d’importance nationale : 89, puis 204 (édition 2025), puis 80 (édition 2026). Le NCSC déconseille d’y lire une baisse de la menace.[^ncsc-2026]

## 17.3 National Cyber Force : opérations offensives

**National Cyber Force** (NCF), créée publiquement en 2020,[^ncf] est l’organisation britannique dédiée aux opérations cyber offensives. Elle rassemble des personnels du GCHQ, du ministère de la Défense, du SIS (MI6) et du laboratoire de défense Dstl. Depuis 2025, un commandement cyber et électromagnétique coordonne en plus l’effort propre aux armées.

**Mission** : conduire des opérations cyber offensives pour soutenir les intérêts britanniques, avec des effets **ciblés** plutôt que destructeurs. Sa doctrine publique (avril 2023) s’appelle l’**effet cognitif** : agir sur l’information et les systèmes dont dépend l’adversaire, pour affaiblir sa **confiance** dans ses données, ses outils ou ses complices.[^ncf-doctrine]

**Cas d’usage publics** :

- Opérations contre les infrastructures Daesh (héritage de JTRIG).
- Opérations contre des réseaux pédocriminels.
- Opérations cyber en soutien des opérations militaires britanniques.
- Opérations contre des groupes cybercriminels (contributions aux démantèlements internationaux).

La NCF est moins visible publiquement qu’USCYBERCOM, mais sa création formelle marque un jalon — le Royaume-Uni a ouvertement assumé ses capacités cyber offensives.

## 17.4 JTRIG : opérations d’information et disruption

**Joint Threat Research Intelligence Group** (JTRIG) est une branche historique du GCHQ, révélée publiquement par les fuites Snowden (2014). Ses capacités incluent des opérations d’influence en ligne, des disruptions de forums criminels et extrémistes, et des opérations d’information contre des cibles stratégiques.

Les documents JTRIG révélés par Snowden ont documenté des opérations contre Anonymous, contre des forums djihadistes, et contre des cibles gouvernementales étrangères. L’exposition publique a suscité des débats sur la légitimité démocratique de certaines opérations (ciblage d’acteurs non étatiques, techniques de manipulation psychologique).

Post-Snowden, JTRIG a probablement été restructurée dans d’autres entités (NCF notamment) mais ses capacités et missions ne sont pas publiquement supprimées.

## 17.5 Five Eyes : l’alliance SIGINT intégrée

L’alliance **Five Eyes** (US, UK, Canada, Australie, Nouvelle-Zélande) est le partage de renseignement SIGINT et cyber le plus intégré au monde. Hérité de l’UKUSA Agreement de 1946, elle s’est étendue progressivement aux trois autres signataires du Commonwealth.

**Mécanismes** :

- **Partage de renseignement SIGINT** : les cinq agences (NSA, GCHQ, CSE Canada, ASD Australie, GCSB NZ) partagent leur collecte entre elles, avec des règles de retenue selon la sensibilité.
- **Partage cyber** : advisories conjoints, IoC et TTP partagés en quasi temps réel, coordination des attributions publiques.
- **Division du travail géographique et technique** : historiquement, chaque Eye couvrait des zones géographiques spécifiques ou des capacités techniques complémentaires.

**Autres agences Five Eyes** :

- **Canada — Communications Security Establishment** (CSE) et **Canadian Centre for Cyber Security** (CCCS, branche publique du CSE, créé 2018 sur le modèle NCSC).
- **Australie — Australian Signals Directorate** (ASD) et **Australian Cyber Security Centre** (ACSC).
- **Nouvelle-Zélande — Government Communications Security Bureau** (GCSB).

**Attributions coordonnées** : les grandes attributions cyber récentes ont presque toutes été Five Eyes avec relais dans chaque pays. NotPetya (2018), SolarWinds (2021), Hafnium/ProxyLogon (2021), Volt Typhoon (2023-2024), APT31 (2024), APT40 (2024), Salt Typhoon (2024-2025) ont toutes été attribuées dans des communiqués coordonnés des cinq pays (plus souvent étendus à des alliés européens et asiatiques : France, Allemagne, Japon, Corée du Sud, Pays-Bas, etc.).

**Étendues d’alliés** : au-delà des Five Eyes stricto sensu, les attributions et les partages s’étendent régulièrement à des « alliés +1 » ou « +X » — **AUKUS** (US, UK, Australie : sous-marins à propulsion nucléaire et technologies avancées), **Quad** (US, Japon, Inde, Australie), **SIGINT Seniors Europe**, dit « 14 Eyes » (dont la France, l’Allemagne et les Pays-Bas), connu par les documents Snowden. Ces cercles partagent bien moins que les Five Eyes. La géographie du partage cyber s’étend continuellement.

**La confiance n’est pas acquise** : en novembre 2025, la presse a rapporté que Londres avait suspendu une partie du renseignement transmis à Washington sur les bateaux visés dans les Caraïbes. L’intégration technique ne supprime pas les désaccords politiques ou juridiques.

## 17.6 Opérations documentées

**Disruption de botnets** : contribution britannique à de multiples démantèlements (Emotet, Qakbot, LockBit notamment, où la NCA britannique a été en lead).

**Opérations contre Daesh** : GCHQ et le Ministry of Defence ont publiquement reconnu des opérations cyber contre les infrastructures de communication et de propagande de Daesh (2015-2019).

**Attribution Volt Typhoon (2023)** : le NCSC a co-signé l’advisory Five Eyes de mai 2023 qui a publiquement attribué Volt Typhoon à la Chine. Le ciblage des infrastructures critiques britanniques par des acteurs chinois est un thème récurrent des déclarations publiques NCSC.

**Attribution APT31 (mars 2024)** : Londres a attribué à APT31 la reconnaissance visant des parlementaires, et à une « entité affiliée à l’État chinois », non nommée, l’intrusion dans la Commission électorale. Sanctions coordonnées avec les États-Unis.

**Operation Cronos (LockBit, février 2024)** : la NCA (National Crime Agency) a été en lead de l’opération internationale. Premier cas d’opération de démantèlement ransomware majeur avec le Royaume-Uni en tête.

## 17.7 La doctrine de l’effet cognitif

Le modèle britannique ne cherche pas la destruction spectaculaire. Une opération réussie peut faire **douter** : des messages qui n’arrivent pas, un outil qui échoue au mauvais moment, un complice dont on se méfie. L’opération Cronos contre LockBit, menée par la police, en est l’illustration publique : le site du groupe retourné contre lui a détruit sa réputation auprès de ses affiliés.

Cette doctrine est cohérente avec la tradition britannique d’intelligence operations — actions clandestines préférées à l’action militaire ouverte, usage stratégique du law enforcement et de la diplomatie, coordination étroite avec les partenaires.

[^ncf]: Gouvernement britannique, [National Cyber Force](https://www.gov.uk/government/organisations/national-cyber-force).
[^ncsc-2026]: NCSC, [Annual Review 2026, gestion des incidents](https://www.ncsc.gov.uk/collection/annual-review-2026/understanding-threat/incident-management), novembre 2026.
[^ncf-doctrine]: National Cyber Force, [*Responsible Cyber Power in Practice*](https://www.gov.uk/government/publications/responsible-cyber-power-in-practice/responsible-cyber-power-in-practice-html), 4 avril 2023.

-----
