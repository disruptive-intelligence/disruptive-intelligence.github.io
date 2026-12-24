---
title: Partie V — Crypto, finance, CTI et analyse
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

*Cinq chapitres avec chacun un angle précis : Ch.16 = blockchain OSINT (tracer les fonds), Ch.17 = finance et compliance (évaluer une structure), Ch.18 = CTI (l'OSINT au service de la cybersécurité), Ch.19 = techniques d'adaptation (contourner les restrictions, automatiser), Ch.20 = analyse et vérification finale (produire le renseignement).*

---


## Chapitre 16 — Crypto-actifs et blockchain OSINT

*Angle : tracer les fonds sur la blockchain et faire le lien avec l'identité. Le cours OSINT Expert & Crypto-Actifs approfondit le traçage avec les outils professionnels et les schémas de blanchiment crypto avancés.*

### 16.1 Concepts pour l'investigateur

- **Bitcoin** : adresses et transactions publiques, identité à trouver ailleurs. Explorateurs : mempool.space, Blockchair.
- **Ethereum** : comptes, jetons, contrats. Etherscan.
- **Stablecoins** : l'essentiel des flux illicites, surtout l'USDT sur TRON (Tronscan). L'émetteur peut **geler** des fonds.
- **Plateformes** (Binance, Coinbase, Kraken) : elles connaissent leurs clients. Seule une réquisition ouvre ce dossier.

### 16.2 Les pivots OSINT → crypto

- Adresse publiée par la personne : profil, site, QR code, page de dons. Le meilleur pivot.
- Nom ENS (`.eth`) rattaché à une adresse Ethereum.
- Compte sur une plateforme, repéré par l'e-mail : dit qu'un compte existe peut-être, ne donne **aucune adresse**.
- Fuite Ledger de 2020 : la détenir est un recel.

### 16.3 Investigation blockchain de base

**Lire une adresse.** Volume, dates, contreparties, étiquettes.

**Regrouper.** Plusieurs adresses en entrée d'une même transaction Bitcoin appartiennent **probablement** au même portefeuille. Exception : CoinJoin et PayJoin.

**Suivre.** D'adresse en adresse jusqu'à une plateforme identifiée, puis réquisition. Après l'entrée sur une plateforme, le suivi public s'arrête : les fonds y sont mélangés.

**Outils.** Explorateurs, Arkham et MetaSleuth (offres gratuites). Chainalysis, TRM Labs et Elliptic pour les professionnels. OXT a fermé.

### 16.4 Limites et schémas d'opacification

- **Mixers** : cassent le lien. Au-delà, tout est probabiliste.
- **Bridges** entre blockchains : suivi possible, mais lourd. Beaucoup d'enquêtes s'y perdent.
- **DeFi** : public, sans identification des utilisateurs.
- **Monero** : suivi public presque impossible.

Sachez où s'arrête votre compétence, et passez la main.

**Piste ou élément corroboré.** Une adresse Bitcoin sur un profil Telegram est une piste : n'importe qui peut y copier celle d'un autre. Elle devient solide si la personne l'a signée ou publiée ailleurs, puis si la plateforme confirme le titulaire à la justice.

> **🎯 MIRAGE — Épisode 8 :** le compte Binance signalé par Hudson Rock ne donne ni adresse, ni montant, ni date. Aucune analyse on-chain n'est donc possible. Le rapport le mentionne (C3) et recommande une expertise si une enquête est ouverte. Voir [OSINT & cryptoactifs](../osint-cryptoactifs/index.md).

---


## Chapitre 17 — OSINT financier, corporate avancé et compliance

*Angle : évaluer une structure et un individu par les sources financières ouvertes. Le cours FININT approfondit le renseignement financier institutionnel (CRF, analyse de flux, typologies de blanchiment).*

### 17.1 Analyse financière par sources ouvertes

Les comptes publiés (Infogreffe, Companies House, SEC EDGAR). Red flags comptables pour l'analyste OSINT : CA en forte croissance sans explication, hausse du poste « autres achats et charges externes », qui contient les prestations de conseil sans les détailler, résultat très faible malgré un CA élevé, absence de commissaire aux comptes au-delà des seuils. **Limite :** les comptes publiés sont une déclaration — ils montrent ce que la société veut montrer. L'analyste cherche les incohérences entre les comptes, les flux visibles et la réalité opérationnelle.

### 17.2 Due diligence et KYC/AML

- **KYC** : vérifier une identité au-delà des documents (parcours cohérent, présence plausible).
- **Sanctions** : OFAC, UE, ONU, et UK Sanctions List, liste unique britannique depuis janvier 2026.[^uksl] OpenSanctions les réunit.
- **Règle des 50 %** : une société détenue à moitié par une personne sanctionnée l'est aussi, même absente des listes.
- **PEP** : responsables publics, leur famille et leurs proches associés.
- **Assujettis** (banques, notaires…) : déclaration de soupçon à Tracfin, sans jamais prévenir le client. Un enquêteur privé n'a pas cette voie.

### 17.3 Investigation patrimoniale

- **Immobilier** : mandats de SCI, fichier DGFiP des personnes morales, prix de vente (DVF).
- **Véhicules** : pas de registre public en France.
- **Bateaux, avions** : registres selon les pays.
- **Train de vie** : publications en ligne. Un hôtel photographié peut être payé par un autre.

Un patrimoine supérieur aux revenus est un signal, qui demande une explication.

**Faux positifs :** un patrimoine élevé peut être hérité, pas nécessairement frauduleux. Un dirigeant qui possède une société au Luxembourg peut faire de l'optimisation fiscale légale. **Distinguer signal et corroboration :** patrimoine incohérent avec les revenus = signal à investiguer. Emprunt, héritage et revenus du conjoint sont à exclure d'abord. Plusieurs signaux ne s'additionnent que s'ils sont **indépendants**.

[^uksl]: GOV.UK, [Moving to a single list for UK sanctions designations, 28 January 2026](https://www.gov.uk/guidance/moving-to-a-single-list-for-uk-sanctions-designations-28-january-2026).

---


## Chapitre 18 — OSINT et cybersécurité : Threat Intelligence

*Angle : comment l'OSINT alimente la CTI. Le cours CTI approfondit le cycle de renseignement de menace, les frameworks (ATT&CK, Diamond Model), et la production CTI.*

### 18.1 L'OSINT comme source de CTI

Les APT et cybercriminels laissent des traces en sources ouvertes : infrastructure C2 dans DNS/certificats (domaines C2 enregistrés avec des patterns détectables — DGA, typosquatting, domaines récents), malware sur VirusTotal (relations entre fichiers, domaines, IPs), communications sur forums dark web et Telegram (acteurs qui recrutent, vendent, discutent), et code sur GitHub (malwares, exploits, outils offensifs publiés).

### 18.2 Reconnaissance offensive passive

Ce qu'un pentester collecte, **avec autorisation écrite**, avant de tester :

- DNS et sous-domaines (Amass, subfinder) ;
- services exposés (Shodan, Censys) ;
- technologies web (Wappalyzer) ;
- adresses d'employés (Hunter.io), pour un hameçonnage de test prévu au contrat ;
- comptes déjà compromis (HIBP par domaine, Hudson Rock), pour les faire changer.

### 18.3 Monitoring de surface d'attaque

Surveiller en continu : domaines, sous-domaines, services exposés (SecurityTrails, Censys), comptes compromis (HIBP par domaine, Hudson Rock), mentions sur forums dark web et Telegram.

**Limites :** le monitoring de surface d'attaque ne couvre que ce qui est exposé et indexé. Un C2 sur une infrastructure cloud éphémère (serverless) peut être invisible pour Shodan/Censys. Les IOCs trouvés en OSINT doivent être vérifiés — un domaine similaire peut être un typosquatting légitime (une entreprise qui enregistre des variantes défensives de son propre domaine).

---


## Chapitre 19 — Restrictions de plateformes, techniques avancées et automatisation

*Angle : comment continuer à collecter quand les plateformes ferment leurs portes, et comment automatiser la collecte à l'échelle.*

### 19.1 Les restrictions 2025

- **X** : compte obligatoire, API facturée à l'usage, miroirs fermés.
- **LinkedIn** : bloque les comptes d'enquête et le moissonnage.
- **Facebook, Instagram** : très peu sans compte. CrowdTangle a fermé en 2024.
- **Reddit** : contenus bientôt réservés aux connectés, API publique en fin de vie.
- **Google** : JavaScript obligatoire, dix résultats par page. **Bing** : API fermée en août 2025.[^bingapi]

### 19.2 Stratégies d'adaptation

- **Archiver tôt**, avant la fermeture ou la suppression.
- **Archives tierces** : Arctic Shift pour Reddit, Wayback Machine pour le reste.
- **Moteurs et langues** : Yandex, Baidu, translittération des noms.
- **Accès chercheurs** du DSA (art. 40) : données publiques des très grandes plateformes, pour des travaux sur les risques systémiques.[^dsa40]

Chaque contournement dure quelques mois. S'adapter est la compétence, pas l'outil.

### 19.3 Automatisation Python

- **Collecte** : `requests`, BeautifulSoup, Playwright (sites dynamiques), Scrapy. API d'abord, quand elle existe.
- **Traitement** : pandas, networkx (graphes), rapidfuzz (rapprochement de noms).
- **Cadre** : respecter `robots.txt`, les limites de débit et les refus. Contourner un blocage ou un CAPTCHA peut devenir un accès frauduleux.
- **LLM** : résumé, extraction d'entités, traduction. Vérifiez chaque fait à la source. Rien de confidentiel dans un service en ligne.
- **Agents** : une page web peut contenir des consignes cachées. Un agent qui lit le web ne doit pas avoir accès au dossier.[^ipi]

[^bingapi]: Microsoft, [Bing Search API retirement](https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement).
[^dsa40]: Commission européenne, [FAQ : accès des chercheurs aux données au titre du DSA](https://algorithmic-transparency.ec.europa.eu/news/faqs-dsa-data-access-researchers-2025-07-03_en).
[^ipi]: Unit 42, [AI agent prompt injection](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/), mars 2026 ; Zscaler, [Indirect prompt injection: web content targets AI agents](https://www.zscaler.com/blogs/security-research/indirect-prompt-injection-web-content-targets-ai-agents), juillet 2026.

---


## Chapitre 20 — Analyse, vérification et production de renseignement

*Angle : transformer les données collectées en renseignement fiable — c'est la compétence qui distingue l'analyste du chercheur amateur.*

**L'ACH** (*Analysis of Competing Hypotheses*) teste les explications rivales. Dans MIRAGE :

- **H1** : Delaunay détourne des fonds.
- **H2** : activité parallèle réelle, ou optimisation, sans détournement.
- **H3** : aucun lien réel avec ces sociétés.
- **H4** : Delaunay agit pour un tiers.

Seuls comptent les faits **discriminants**, ceux qui contredisent une hypothèse sans gêner les autres. On retient la moins contredite, pas la plus confirmée.

- **Cotation** : chaque fait porte sa lettre et son chiffre.
- **Corroboration** : deux sources **indépendantes**. Trois articles qui reprennent la même dépêche n'en font qu'une.
- **Biais** : confirmation, ancrage, disponibilité, effet de halo (un mensonge sur un point ne prouve pas les autres).
- **Timeline** : elle montre l'ordre des faits. « Après » ne veut pas dire « à cause de ».

**La distinction fondamentale** — ce qui constitue une piste vs un élément corroboré : une piste = un indice unique, issu d'une source, non vérifié par une source indépendante (ex : un username commun entre deux plateformes). Un élément corroboré = un indice confirmé par 2+ sources indépendantes (ex : le même username + même avatar + même fuseau horaire + même style d'écriture sur deux plateformes). Le rapport doit distinguer les deux explicitement.

---
