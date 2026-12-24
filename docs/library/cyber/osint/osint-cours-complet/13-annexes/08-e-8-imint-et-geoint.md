---
title: E.8 — IMINT et GEOINT
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - Annexes
  - index.md
---

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| ExifTool | Gratuit | Métadonnées | 45 | 2026-05 | Faible |
| Yandex Images | Gratuit | Reverse image excellent | 46 | 2026-05 | Moyen (géopolitique) |
| Google Lens | Gratuit | Reconnaissance | 46 | 2026-05 | Faible |
| TinEye | Freemium | First seen | 46 | 2026-05 | Faible |
| Bing Visual | Gratuit | Alternative | 46 | 2026-05 | Faible |
| Forensically | Gratuit | ELA, clone detection | 47 | 2026-05 | Faible |
| FotoForensics | Gratuit | ELA simple | 47 | 2026-05 | Faible |
| Hive Moderation | Freemium | IA detection | 47, 56 | 2026-05 | **Élevé** (fiabilité) |
| AI or Not | Freemium | IA detection | 47, 56 | 2026-05 | **Élevé** (fiabilité) |
| Sensity AI | Payant | Deepfake detection | 53, 56 | 2026-05 | Moyen |
| Intel FakeCatcher | Pro | Visages seulement, non public | 53, 56 | 2026-05 | Moyen |
| Google Maps | Gratuit | Cartographie | 48 | 2026-05 | Faible |
| Google Earth Pro | Gratuit | Satellite historique | 50 | 2026-05 | Faible |
| OpenStreetMap | Gratuit | Cartographie OSM | 48 | 2026-05 | Faible |
| Overpass Turbo | Gratuit | OSM queries | 48 | 2026-05 | Faible |
| Mapillary | Gratuit | Street View communautaire | 48 | 2026-05 | Faible |
| KartaView | Gratuit | Alternative OSM | 48 | 2026-05 | Faible |
| Copernicus Browser | Gratuit | Sentinel-1 et 2 (remplace EO Browser) | 50 | 2026-12 | Faible |
| Planet Labs | Payant | Imagerie quotidienne | 50 | 2026-12 | Moyen (images retenues au Moyen-Orient) |
| Vantor (ex-Maxar) | Payant lourd | Très haute résolution | 50 | 2026-12 | Moyen (images retenues) |
| SunCalc | Gratuit | Position solaire | 49 | 2026-05 | Faible |
| ShadowMap | Gratuit | Visualisation 3D ombres | 49 | 2026-05 | Faible |
| Wolfram Alpha | Freemium | Météo, calculs | 49 | 2026-05 | Faible |
| Raven (ex-GeoSpy) | Forces de l'ordre | Géolocalisation IA | 51 | 2026-12 | Fermé au public |
| Modèles généralistes | Freemium | Premières pistes de lieu | 51 | 2026-12 | Moyen |


## E.9 — Transport

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| MarineTraffic | Freemium | AIS maritime | 52 | 2026-12 | Moyen (consultations gratuites limitées) |
| VesselFinder | Freemium | Alternative | 52 | 2026-05 | Faible |
| Global Fishing Watch | Gratuit | AIS et navires sans signal | 52 | 2026-12 | Faible |
| Equasis | Gratuit | Multi-sources navires | 52 | 2026-05 | Faible |
| Tankertrackers | Payant | Pétroliers sanctions | 52 | 2026-05 | Faible |
| Flightradar24 | Freemium | ADS-B (filtré) | 52 | 2026-05 | Faible |
| ADS-B Exchange | Gratuit | ADS-B non filtré | 52 | 2026-12 | Moyen (société commerciale depuis 2023) |
| planespotters.net | Gratuit | Photos | 52 | 2026-05 | Faible |
| Aviation Safety Network | Gratuit | Sécurité aérienne | 52 | 2026-05 | Faible |


## E.10 — Vérification et provenance

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| contentcredentials.org | Gratuit | Verify C2PA | 55 | 2026-05 | Faible |
| C2PA viewer | Gratuit (extension) | Inspecteur | 55 | 2026-05 | Faible |
| SynthID Detector | Gratuit | Filigrane Google, OpenAI et autres | 56 | 2026-12 | Faible |
| GPTZero | Freemium | Détection texte IA | 56 | 2026-05 | **Élevé** (faible fiabilité reconnue) |
| Originality.AI | Payant | Détection texte IA | 56 | 2026-05 | **Élevé** (idem) |
| Copyleaks | Payant | Détection texte IA | 56 | 2026-05 | **Élevé** (idem) |
| Resemble Detect | Payant | Voix clonée | 56 | 2026-05 | Moyen |
| Information Laundromat | Gratuit | Textes et traceurs communs | 58 | 2026-05 | Faible |
| Hamilton 2.0 | Gratuit | Monitoring RU/CN | 35 | 2026-05 | Faible |


## E.11 — IA et automatisation

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| Claude (Anthropic) | Freemium / Payant | LLM analyste | 60 | 2026-05 | Moyen (générations successives) |
| ChatGPT (OpenAI) | Freemium / Payant | LLM | 60 | 2026-05 | Moyen |
| Gemini (Google) | Freemium / Payant | LLM | 60 | 2026-05 | Moyen |
| Mistral | Freemium / Payant | LLM européen | 60, 65 | 2026-05 | Moyen |
| Llama (Meta) | Poids ouverts | LLM local | 65 | 2026-05 | Moyen (générations) |
| Qwen (Alibaba) | Open source | LLM multilingue | 65 | 2026-05 | Moyen |
| Ollama | Gratuit | Serveur LLMs locaux | 65 | 2026-05 | Faible |
| LM Studio | Gratuit | Interface LLMs locaux | 65 | 2026-05 | Faible |
| Perplexity | Freemium | RAG search avec citations | 63 | 2026-05 | Moyen |
| LangChain | Open source | Framework agents | 67 | 2026-05 | Moyen (évolutions API) |
| CrewAI | Open source | Multi-agents | 67 | 2026-05 | Moyen |
| AutoGen (Microsoft) | Open source | En maintenance : voir Agent Framework | 67 | 2026-12 | **Élevé** |
| Whisper (OpenAI) | Open source | Transcription audio | 61 | 2026-05 | Faible |


## E.12 — Knowledge graphs et données

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| Apache Jena | Open source | RDF/SPARQL stack | 66 | 2026-05 | Faible |
| Neo4j Community | Open source | Property graph | 66 | 2026-05 | Faible |
| Stardog | Freemium | RDF moderne | 66 | 2026-05 | Faible |
| RapidFuzz | Open source | Fuzzy matching | 68, 82 | 2026-05 | Faible |
| dedupe.io | Open source | Entity resolution | 82 | 2026-05 | Faible |
| Splink (UK gov) | Open source | Entity resolution volume | 82 | 2026-05 | Faible |
| Obsidian | Freemium | Vault markdown + graphe | 17 | 2026-05 | Faible |


## E.13 — Visualisation et timeline

| Outil | Accès | Description | Ch. | Vérif. | Risque |
|---|---|---|---|---|---|
| Gephi | Open source | Graphes | 31, 83 | 2026-05 | Faible |
| Cytoscape | Open source | Graphes biologiques | 31 | 2026-05 | Faible |
| Maltego | Freemium / Payant | OSINT graphes | 31, 83 | 2026-05 | Faible |
| Timeline Explorer (Zimmerman) | Gratuit | Lecture de CSV, forensique | 83 | 2026-05 | Faible |
| Aeon Timeline | Payant | Timeline pro | 83 | 2026-05 | Faible |
| TimelineJS (Knightlab) | Gratuit | Timeline web publish | 83 | 2026-05 | Faible |
