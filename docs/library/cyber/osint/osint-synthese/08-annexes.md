---
title: Annexes
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

---


## Annexe A — Glossaire OSINT

| Terme | Définition |
|-------|-----------|
| **ACH** | Analysis of Competing Hypotheses — évaluation structurée des hypothèses |
| **Avatar / Sock puppet** | Fausse identité créée pour l'investigation |
| **Clustering** | Regroupement d'adresses crypto probablement contrôlées par une même personne |
| **Corroboration** | Confirmation d'un fait par 2+ sources indépendantes |
| **DARKINT** | Renseignement issu du dark web |
| **Dorking** | Utilisation d'opérateurs avancés dans les moteurs de recherche |
| **ELA** | Error Level Analysis — différences de compression d'une image, indice faible |
| **EXIF** | Métadonnées intégrées dans les images (GPS, appareil, date) |
| **FININT** | Renseignement financier |
| **GEOINT** | Renseignement géospatial |
| **IMINT** | Renseignement par l'imagerie |
| **KYC** | Know Your Customer — vérification d'identité |
| **LEA** | Law Enforcement Agency — forces de l'ordre |
| **OPSEC** | Operational Security — sécurité opérationnelle |
| **OSINT** | Open Source Intelligence — renseignement en sources ouvertes |
| **PEP** | Personne politiquement exposée |
| **Pivot** | Passage d'un sélecteur à un autre |
| **Sélecteur** | Identifiant de recherche (nom, email, username, téléphone, photo) |
| **SOCMINT** | Renseignement issu des réseaux sociaux |
| **UBO** | Ultimate Beneficial Owner — bénéficiaire effectif réel |

---


## Annexe B — Cheat sheets par plateforme

| Plateforme | Techniques clés |
|-----------|----------------|
| **Google** | site: filetype: intitle: inurl: AROUND(n) before:/after: "exact" -exclusion, `&udm=14` |
| **Facebook** | `site:facebook.com`, pages et groupes publics, identifiant numérique |
| **Instagram** | Compte presque toujours nécessaire ; hashtags, lieux, identifications, stories (capturer aussitôt) |
| **LinkedIn** | site:linkedin.com (évite la notification), recommandations, réseau de connexions |
| **Twitter/X** | from: to: since: until: filter: min_faves:, « À propos de ce compte », archivage anticipé |
| **Telegram** | site:t.me, recherche intégrée, Telemetrio, identifiant numérique, transferts |
| **Reddit** | Historique utilisateur (Arctic Shift), subreddits fréquentés |
| **Yandex** | Images (visages, Europe de l'Est), contenus russophones, `mime:` et `lang:` ; serveurs russes |

---


## Annexe C — Outils OSINT : référence à date (2025-2026)

*Principaux outils revérifiés en décembre 2026. La méthode dure, l'outil se remplace. L'annexe E du cours complet donne la date de vérification de chaque outil.*

| Catégorie | Outils (exemples) | Type |
|-----------|-------------------|------|
| **Recherche personnes** | Holehe, Epieos, Sherlock, Maigret, Truecaller | Gratuit/Freemium |
| **Reconnaissance faciale** | PimEyes, FaceCheck.ID, Search4Faces : à écarter pour un privé en France | Payant |
| **SOCMINT** | TGStat, Telemetrio, Telepathy, Arctic Shift (Reddit) | Gratuit/Freemium |
| **Corporate** | Annuaire des entreprises, INPI, Pappers, OpenCorporates, Companies House, ICIJ Offshore Leaks, Orbis | Gratuit/Payant |
| **Domaines/DNS** | RDAP, crt.sh, subfinder, Amass, SecurityTrails, DomainTools | Gratuit/Payant |
| **IP/Infrastructure** | Shodan, Censys, ZoomEye, MaxMind | Freemium |
| **Images** | Google Lens, Yandex Images, TinEye, ExifTool, SynthID Detector, InVID-WeVerify | Gratuit |
| **GEOINT** | Google Earth, Copernicus Browser, Mapillary, SunCalc, MarineTraffic, ADS-B Exchange | Gratuit/Freemium |
| **Crypto** | mempool.space, Etherscan, Tronscan, Arkham, MetaSleuth, Chainalysis (pro) | Gratuit/Payant |
| **Fuites** | HIBP, Hudson Rock (données masquées). DeHashed, Snusbase et Intelligence X affichent des données volées | Freemium/Payant |
| **Dark web** | Ahmia, ransomware.live, RansomLook, Flare, Recorded Future, DarkOwl | Gratuit/Payant |
| **Gestion** | Maltego (avec Hunchly), SingleFile, Auto Archiver, Obsidian, Timeline Explorer | Gratuit/Payant |
| **Automatisation** | Python (requests, BeautifulSoup, Playwright, Scrapy, pandas) | Gratuit |

---


## Annexe D — Templates d'investigation

**Rapport OSINT :** Sommaire exécutif → Mandat/périmètre → Méthodologie/sources → Constatations (fait + source + date + cotation + capture) → Analyse (ACH, timeline) → Conclusions (probabilité, puis confiance) → Recommandations → Annexes

**Fiche de cadrage :** Client → Objet → Questions d'investigation → Sélecteurs initiaux → Périmètre (géo, temporel, thématique) → Contraintes (délai, budget, OPSEC) → Livrables attendus

**Journal d'investigation :** Date/Heure → Source → Requête/Action → Résultat → Sélecteur découvert → Cotation → Capture (réf.)

---


## Annexe E — Workflow d'enquête en 10 étapes

1. **Cadrage** — Questions, sélecteurs, périmètre
2. **OPSEC** — Infrastructure, avatars, threat model
3. **Plan de collecte** — Sources, ordre, outils
4. **Collecte** — Exécuter, documenter chaque étape
5. **Préservation** — Capturer, horodater, hasher
6. **Traitement** — Nettoyer, organiser, dédupliquer
7. **Corrélation** — Graphe, pivots, liens
8. **Analyse** — ACH, cotation, timeline, biais, faux positifs
9. **Production** — Rapport, graphe, timeline, annexes
10. **Transmission et veille** — Remise au client, monitoring continu

---


## Annexe F — Mapping de la bibliothèque

| Thématique | Cours principal | Ce cours (OSINT Mastery) |
|-----------|----------------|--------------------------|
| Crypto/blockchain | [OSINT & cryptoactifs](../osint-cryptoactifs/index.md) | Ch.16 : vue opérationnelle |
| Renseignement financier | [FININT — investigation financière](../finint-investigation-financiere/index.md) | Ch.17 : OSINT financier |
| Dark web | [Dark Web](../../cti/dark-web/index.md) | Ch.12 : vue opérationnelle |
| CTI | [CTI — les fondamentaux](../../cti/cti-les-fondamentaux/index.md) | Ch.18 : OSINT pour la CTI |
| Intelligence économique | [Intelligence économique](../../cti/intelligence-economique/index.md) | Ch.9 corporate, Ch.17 due diligence |
| Écosystèmes cybercriminels | [Cartographie des écosystèmes cybercriminels](../../cti/cartographie-des-ecosystemes-cybercriminels/index.md) | Ch.12 : DARKINT |
| Sécurité de l'enquêteur | [OPSEC & privacy](../../cti/opsec-privacy/index.md) | Ch.3 : OPSEC |
| Désinformation | [Guerre informationnelle et opérations d'influence (L2I)](../../cti/guerre-informationnelle-et-operations-d-influence-l2i/index.md) | Ch.24 |
| Digital Forensic | **Forensic** | Ch.4 méthodologie, Ch.21 rapport |

---


## Annexe G — Ressources, formations et lab

### Formations

| Formation | Organisme | Focus |
|-----------|----------|-------|
| SEC497, certification GOSI | SANS / GIAC | OSINT complet, très coûteux |
| PORP | TCM Security | Practical OSINT Research Professional |
| OSIP | IntelTechniques | Méthodologie complète (Michael Bazzell) |

### Communautés

| Ressource | Type |
|-----------|------|
| OSINT Curious | Projet arrêté, archives encore utiles |
| Indicator | Enquêtes et outils, répertoire OSINT Navigator |
| Sector035 | Newsletter « Week in OSINT » |
| Trace Labs | CTF OSINT humanitaires |
| Bellingcat | Investigations de référence |

### Lab

VM dédiée (Tails/Whonix ou VM Linux + VPN), Tor Browser, Maltego (version gratuite), Hunchly, Obsidian, Python 3 + bibliothèques OSINT (Sherlock, Maigret, Holehe), téléphone d'investigation dédié + carte SIM dédiée. Optionnel : Trace Labs VM, licences Maltego Pro, clés API (Shodan, SecurityTrails, VirusTotal).

---

> **Note de clôture**
>
> Une enquête en sources ouvertes relie la question initiale, les pièces recueillies et les conclusions du rapport.
>
> L'opération MIRAGE illustre la réalité d'une investigation OSINT professionnelle : les pivots s'enchaînent (une adresse → un pseudonyme → des mandats → des sociétés), certains ne mènent nulle part, chaque fait est coté (A-F/1-6 — pas un exercice académique mais ce qui distingue le renseignement du bruit), et les limites sont explicites (une corrélation n'est pas une preuve, un outil de détection n'est pas un verdict, l'absence de preuve de manipulation n'est pas une preuve d'authenticité).
>
> Le cours assume trois convictions. Première : l'OSINT est une discipline de renseignement, pas une collection d'outils — les outils changent tout le temps, la méthodologie reste. Deuxième : chaque sous-domaine (SOCMINT, GEOINT, FININT, DARKINT, crypto, CTI) est enseigné de manière suffisamment complète pour être opérationnel seul — les cours spécialisés approfondissent, mais ce cours est autonome. Troisième : la vérification est la compétence OSINT la plus critique aujourd'hui — face à la prolifération des contenus AI-generated et aux restrictions croissantes des plateformes, un analyste qui ne vérifie pas systématiquement et qui ne documente pas ses limites produit du bruit, pas du renseignement.
>
> *Investiguer avec méthode • Collecter avec rigueur • Analyser avec discipline • Documenter avec précision — et toujours distinguer ce qu'on sait de ce qu'on suppose.*
