---
title: Chapitre 68 — Automatisation conforme
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE IX — IA, agents et automatisation
  - index.md
---

## 68.1 L'automatisation comme nécessité

L'OSINT 2026 traite des **volumes** que l'humain seul ne peut gérer. Automatiser certaines tâches devient une nécessité opérationnelle.

Mais l'automatisation soulève des **questions** :

- Conformité aux CGU plateformes.
- Respect des limites légales (scraping, anti-bot).
- Charge serveur (DoS involontaire).
- Reproductibilité et auditabilité.

## 68.2 Python comme langage OSINT

**Python** est le langage standard de l'automatisation OSINT pour :

- Lisibilité.
- Écosystème de librairies massives.
- Communauté.
- Multi-OS.

**Stack OSINT type.**

- `requests`, `httpx` : requêtes HTTP.
- `BeautifulSoup`, `lxml` : parsing HTML.
- `pandas` : data manipulation.
- `networkx` : graphes.
- `rapidfuzz` : matching de strings.
- `Playwright`, `Selenium` : scraping navigateur.
- `Scrapy` : framework scraping.
- `Telethon` : API Telegram. `Pyrogram` n'est plus maintenu.
- `praw` : API Reddit, tant qu'elle existe (fermeture en mars 2027).
- API X : bibliothèque officielle `xdk` ou simple `httpx`. `tweepy` reste utilisable.
- `atproto` : Bluesky.

## 68.3 API officielles

**Toujours privilégier API officielles** quand disponibles.

**APIs OSINT principales.**

- **Shodan** : infrastructure.
- **HIBP** : breaches.
- **VirusTotal** : malware, IOCs.
- **GitHub** : code search.
- **Twitter (X) v2** : payante à la requête.
- **Reddit** : fermeture de l'API publique en mars 2027.
- **Telegram (Telethon)** : conditions strictes.
- **OpenSanctions** : gratuit hors usage commercial.

**Authentification** : tokens API personnels, jamais hardcoded dans code.

## 68.4 Scraping résilient

Quand pas d'API, **scraping** mais avec rigueur.

**Outils.**

- **Playwright** (Microsoft) : moderne, multi-navigateurs.
- **Selenium** : classique.
- **Scrapy** : framework structuré.
- **httpx + BeautifulSoup** : simple.

**Bonnes pratiques.**

- **Respect robots.txt**.
- **Rate limiting** auto-imposé (1 requête / 3-10 sec).
- **User-Agent** identifiable et honnête.
- **Pas de charge sur serveur** (modération du parallélisme).
- **Conservation traçabilité** (logs des requêtes).

## 68.5 Face aux protections anti-robots

Les plateformes déploient des protections : quota par adresse, défi JavaScript, CAPTCHA, analyse du comportement. Vous devez les **reconnaître**, pour comprendre pourquoi une collecte est incomplète.

**Ce qui reste acceptable.** Ralentir, reprendre plus tard, garder un agent utilisateur honnête, utiliser un vrai navigateur parce que la page a besoin de JavaScript.

**Ce qui fait basculer.** Changer d'identité à chaque requête, passer par des connexions de particuliers, faire résoudre des CAPTCHA, imiter un humain pour tromper un filtre. Vous ne lisez plus une page publique, vous contournez une mesure de protection.

**Conséquences.** Contrat violé, preuve attaquable, et selon les cas articles 323-1 et 323-3 du code pénal, ou collecte déloyale (226-18).

**Que faire à la place.** Collecte manuelle documentée, API officielle, accès chercheur au titre du DSA, jeu de données déjà constitué, demande à l'éditeur, constat de commissaire de justice.

**Écrire la lacune.** « La plateforme limite la collecte automatique ; 214 messages relevés manuellement sur la période » vaut mieux qu'un jeu complet obtenu par ruse.

## 68.6 Conformité légale

**Robots.txt** : respecter par défaut.

**CGU** : lire, respecter dans la mesure du raisonnable.

**Charge** : ne pas DoS un site.

**Données personnelles** : RGPD compliance, finalité, minimisation.

**Juridiction** : législations variables. Aux États-Unis, la justice est plutôt permissive pour les données publiques (hiQ v. LinkedIn, cour d'appel du 9e circuit, 2022). En Europe, le RGPD s'applique même à une donnée publique.

## 68.7 Reproductibilité

**Scripts versionnés.** Git local.

**Documentation.** Comment lancer, paramètres, attendus.

**Logs.** Chaque exécution traçable.

**Test.** Unit tests pour fonctions critiques.

## 68.8 Workflows reproductibles

**Notebook Jupyter.** Pour investigation interactive avec traçabilité.

**Scripts orchestrés** (`make`, `snakemake`, `Airflow`). Pour pipelines complexes.

**Dockerized.** Image Docker reproductible avec dépendances figées.

## 68.9 Stockage des données automatisées

**Formats structurés.** JSON, CSV, Parquet.

**Bases locales.** SQLite (simple), PostgreSQL (volume).

**Pas de cloud non chiffré.** Toujours chiffrement côté client.

## 68.10 Synthèse — règles d'or automation

1. **API officielle** > scraping.
2. **Respect des CGU et robots.txt** par défaut.
3. **Rate limiting** auto-imposé.
4. **Logs** traçables.
5. **Versioning** Git.
6. **Reproductibilité** documentée.
7. **OPSEC** maintenue (pas de fuite d'intent).
8. **Conformité RGPD** par design.

-----
