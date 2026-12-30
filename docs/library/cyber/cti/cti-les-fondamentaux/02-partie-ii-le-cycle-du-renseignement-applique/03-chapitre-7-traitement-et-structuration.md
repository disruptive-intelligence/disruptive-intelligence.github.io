---
title: Chapitre 7 — Traitement et structuration
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie II — Le cycle du renseignement appliqué
  - index.md
---

## 7.1 De la donnée brute au matériau analysable

Le traitement est la phase souvent négligée entre la collecte et l'analyse. Elle est pourtant déterminante : si les données sont mal normalisées, mal dédoublonnées, ou mal enrichies, l'analyse en souffrira.

La **normalisation** résout le problème des formats hétérogènes : un même IoC (domaine C2) peut apparaître sous 5 formes différentes dans 5 sources (avec ou sans protocole, avec ou sans port, avec ou sans defanging `hxxps://`). La normalisation le ramène à une forme canonique unique. Les noms d'acteurs sont normalisés vers un identifiant de référence (l'ID MITRE ou Malpedia) avec les alias comme métadonnées.

Le **dédoublonnage** identifie les doublons (le même rapport repris par 10 sources, le même IoC dans 5 feeds). L'analyste identifie la source primaire (le rapport original de l'éditeur) et les sources secondaires (les reprises). La source primaire est fiable ; les reprises ne la « corroborent » pas — elles la propagent. C'est le piège de la circularité (Ch.14).

L'**enrichissement automatisé** ajoute du contexte aux données brutes : un hash → soumission VirusTotal → famille de malware, detection rate, sandbox reports. Un domaine → Whois + passive DNS → dates d'enregistrement, registrar, IP hébergement, certificats. Une IP → géolocalisation + ASN + réputation (AbuseIPDB, GreyNoise). Un CVE → CVSS score + EPSS score + statut CISA KEV + exploitation ITW confirmée.

**Suivons un domaine à travers le traitement.** Une source donne `hxxps://Update-SRV-infra[.]example:443/login`. Une autre écrit `update-srv-infra.example`. La normalisation retire le protocole, le port, le chemin, les crochets et les majuscules : c'est le même domaine. Le dédoublonnage n'en garde qu'une fiche, avec ses deux origines. L'enrichissement ajoute la date de création (il y a quatre jours), l'hébergeur et les autres domaines du même serveur. À ce stade, personne n'a encore rien analysé. Mais l'analyste qui ouvrira la fiche dispose en dix secondes de ce qui lui aurait demandé vingt minutes.

**Ce que l'on ne doit jamais envoyer à un service public.** Un fichier déposé sur une plateforme d'analyse partagée devient consultable par d'autres clients. S'il s'agit d'un contrat piégé, vous venez de publier le contrat. S'il s'agit d'un logiciel malveillant fabriqué pour vous, l'attaquant qui surveille la plateforme apprend qu'il est découvert. Cherchez d'abord l'empreinte du fichier. Ne déposez le fichier lui-même que si vous acceptez qu'il devienne public.

## 7.2 Les TIP (Threat Intelligence Platforms)

Les TIP sont l'outil central de structuration et de gestion du renseignement CTI. Ils stockent les IoC, les profils d'acteurs, les campagnes, et les relations entre eux, dans un format structuré (STIX) interrogeable et partageable.

**MISP** (Malware Information Sharing Platform, open source) : la référence communautaire, utilisée par de nombreux CERT et ISACs. Forces : gratuit, communauté massive, intégration riche (STIX/TAXII, SIEM, EDR). Limites : courbe d'apprentissage, nécessité d'une vraie administration. L'interface, longtemps critiquée, a été profondément revue avec la version 3.[^misp3]

**OpenCTI** (open source, développé par Filigran) : l'autre référence libre, conçue spécifiquement pour la CTI analytique (pas seulement le partage d'IoC). Forces : modèle de données riche (STIX 2.1 natif), visualisation de graphes de relations, intégration ATT&CK, connecteurs multiples. Limites : nécessite une infrastructure (Elasticsearch, Redis, RabbitMQ), courbe d'apprentissage.

**ThreatConnect** et **Anomali** (commerciaux) : plateformes intégrées avec enrichissement, scoring, et orchestration. Forces : interface mature, support commercial, intégration SOAR. Limites : coût élevé, et un marché qui se concentre. Dataminr a ainsi annoncé en octobre 2025 le rachat de ThreatConnect pour 290 millions de dollars.[^tc] Avant de signer, demandez sous quel format vous récupérerez vos données si le produit change de mains.

**Faut-il une TIP pour commencer ?** Pas toujours. Une équipe d'une personne qui suit trois acteurs et reçoit dix rapports par mois s'en sort avec un tableau partagé bien tenu et des notes reliées entre elles. La plateforme devient nécessaire lorsque vous ne savez plus répondre à la question « avons-nous déjà vu ce domaine ? » en moins d'une minute, ou lorsque plusieurs outils doivent recevoir les mêmes indicateurs. L'installer plus tôt revient à acheter une bibliothèque de vingt mètres pour ranger douze livres.

## 7.3 Le problème de la qualité des données

Garbage in, garbage out : un IoC mal formaté propagé dans le SIEM génère des faux positifs. Un hash tronqué ne matche avec rien. Une attribution erronée (« ce malware est attribué à APT28 ») propagée dans un feed et intégrée automatiquement dans les profils d'acteurs de dizaines d'organisations crée une fausse certitude collective. La qualité des données est un enjeu permanent de la CTI — chaque IoC doit être vérifié, chaque attribution doit être sourcée, et chaque information automatisée doit être revue.

**L'incident évitable.** Un flux gratuit contient par erreur l'adresse d'un grand service de distribution de contenu. L'injection est automatique, le blocage aussi. À 9 h 05, la moitié des sites utilisés par l'entreprise ne s'affichent plus. L'équipe perd deux heures et, plus grave, les métiers ne croiront plus la prochaine alerte. La parade tient en trois gestes : une liste d'exceptions pour les grands services, un passage de vingt-quatre heures en simple surveillance avant tout blocage, et la possibilité de retirer d'un coup tout ce qui vient d'un flux donné.

[^misp3]: Projet MISP, [site officiel](https://www.misp-project.org/), version 3.0.1 à la fin de décembre 2026.
[^tc]: SecurityWeek, [Dataminr annonce le rachat de ThreatConnect](https://www.securityweek.com/dataminr-to-acquire-threatconnect-for-290-million/), octobre 2025.

---
