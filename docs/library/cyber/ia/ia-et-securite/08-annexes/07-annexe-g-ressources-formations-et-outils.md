---
title: Annexe G — Ressources, formations et outils
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Annexes
  - index.md
---

## Référentiels et guides

|Organisme|Publication                                                             |Lien / Référence                                                  |
|---------|------------------------------------------------------------------------|------------------------------------------------------------------|
|C4 (ANSSI, COMCYBER, DGA, DGSE, DGSI)|Environnements agentiques offensifs (CERTFR-2026-CTI-011, décembre 2026)|[cert.cyber.gouv.fr](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf)|
|CERT-FR|Violations de données applicatives, retour d’expérience (CERTFR-2026-CTI-008, octobre 2026)|[cert.cyber.gouv.fr](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf)|
|CERT-FR|IA générative et attaques informatiques (CERTFR-2026-CTI-001, février 2026)|[cert.cyber.gouv.fr](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-001/)|
|CISA|Usage malveillant des *agentic offensive frameworks* (novembre 2026)|[cisa.gov](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)|
|NCSC (Royaume-Uni)|Se défendre contre les attaques agentiques (novembre 2026)|[ncsc.gov.uk](https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks)|
|Google et Mandiant|*ARTEX and Friends* (octobre 2026)|[cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)|
|Unit 42|*Breaking the Agentic Attack Lifecycle* (décembre 2026)|[unit42.paloaltonetworks.com](https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/)|
|OWASP|Top 10 for LLM Applications 2026|[github.com](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final)|
|OWASP|Top 10 for Agentic Applications|[genai.owasp.org](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)|
|MITRE|ATLAS (version 2026.12)|[atlas.mitre.org](https://atlas.mitre.org/)|
|NIST, NSA, CISA|Incidents d’agents en entraînement et évaluation (octobre 2026)|[nist.gov](https://www.nist.gov/news-events/news/2026/10/key-practices-incident-readiness-and-response-super-intelligence-training)|
|NIST|AI RMF et AI 100-2 E2025 (attaques contre l’IA)|[csrc.nist.gov](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)|
|ANSSI|Sécurité d’un système d’IA générative (avril 2024)|[messervices.cyber.gouv.fr](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative)|
|ANSSI et BSI|Assistants de programmation (octobre 2024)|[cyber.gouv.fr](https://cyber.gouv.fr/actualites/lanssi-et-le-bsi-publient-leurs-recommandations-de-securite-concernant-les-assistants-de-programmation-bases-sur-lia/)|
|ANSSI|Développer la confiance dans l’IA par les risques cyber (février 2025)|[messervices.cyber.gouv.fr](https://messervices.cyber.gouv.fr/guides/developper-la-confiance-dans-lia-par-une-approche-par-les-risques-cyber)|
|CNIL|Recommandations IA et RGPD (juillet 2025)|[cnil.fr](https://www.cnil.fr/fr/developpement-des-systemes-dia-les-recommandations-de-la-cnil-pour-respecter-le-rgpd)|
|NCSC (Royaume-Uni) et partenaires|Guidelines for secure AI system development (2023)|[ncsc.gov.uk](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development)|
|AISI (Royaume-Uni)|Bonnes pratiques pour les modèles avancés (décembre 2026)|[aisi.gov.uk](https://aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices)|
|ISO/IEC|27090:2026, menaces de sécurité sur les systèmes d’IA|[dossier du site](https://disruptive-intelligence.github.io/dossiers/iso-iec-27090-securiser-l-ia-ce-que-la-norme-apporte-et-ce-qu-elle-laisse-de-cote/)|
|ETSI|EN 304 223, exigences de base pour les modèles et systèmes d’IA (2026)|[etsi.org](https://www.etsi.org/deliver/etsi_en/304200_304299/304223/)|
|NIST|Cyber AI Profile, IR 8596 (version préliminaire, décembre 2025)|[csrc.nist.gov](https://csrc.nist.gov/pubs/ir/8596/iprd)|
|Commission européenne|Code de bonnes pratiques sur les contenus générés (juin 2026)|[digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content)|
|OWASP|AI Exchange, guide des menaces et contrôles|[owaspai.org](https://owaspai.org/)|

## Outils de sécurité IA

|Outil                   |Type                         |Usage                                   |Licence    |
|------------------------|-----------------------------|----------------------------------------|-----------|
|Garak (NVIDIA)          |Scanner de vulnérabilités LLM|Dépistage automatisé                  |Open source|
|PyRIT (Microsoft)       |Red teaming                  |Attaques en plusieurs tours, notation   |Open source|
|Promptfoo               |Framework d’évaluation       |Tests systématiques des prompts/réponses|Open source (rachat par OpenAI annoncé)|
|LLM Guard               |Guardrails                   |Filtrage entrées/sorties                |Open source|
|NeMo Guardrails (NVIDIA)|Guardrails                   |Framework de rails conversationnels     |Open source|
|Guardrails AI           |Validation de sorties        |Validation structurée des outputs LLM   |Open source|
|Prisma AIRS (Palo Alto Networks, ex-Protect AI)|Plateforme|Sécurité des modèles et des agents|Commercial |
|Nightfall               |DLP IA                       |Détection PII/secrets dans les flux IA  |Commercial |
|Rebuff                  |Détection injection          |Projet archivé, à ne plus déployer      |Open source|
|Blacklight (SpecterOps)|Investigation|Inventaire des traces d’agents sur un poste|Open source|
|Model Signing (OpenSSF)|Intégrité|Signature et vérification des fichiers d’un modèle|Open source|
|CycloneDX ML-BOM|Inventaire|Format de description des composants d’IA|Standard ouvert|

## Formations et certifications

|Formation                                                |Organisme|Contenu                                                             |
|---------------------------------------------------------|---------|--------------------------------------------------------------------|
|SEC595 — Applied Data Science and AI/ML for Cybersecurity|SANS     |ML/IA appliqués à la cybersécurité — détection, analyse, red teaming|
|SecAI+                                                   |CompTIA  |Sécuriser et utiliser l’IA, niveau généraliste                      |
|AAISM                                                    |ISACA    |Management de la sécurité de l’IA                                   |
|AIGP                                                     |IAPP     |Gouvernance de l’IA                                                 |
|ISO/IEC 42001 Lead Implementer / Auditor                 |Organismes agréés|Système de management de l’IA                              |
|Gandalf CTF                                              |Lakera (Check Point)|CTF spécialisé prompt injection (entraînement pratique)             |
|HackAPrompt                                              |HackAPrompt|Compétition de red teaming IA                                       |

## Communautés et veille

|Ressource                          |Type                                      |
|-----------------------------------|------------------------------------------|
|OWASP AI Security and Privacy Guide|Guide communautaire maintenu              |
|MITRE ATLAS Community              |Communauté de praticiens                  |
|AI Village (DEF CON)               |Communauté de recherche en sécurité IA    |
|Publications ANSSI                 |Veille réglementaire et technique (France)|
|Publications CNIL — section IA     |Veille réglementaire données personnelles |
|ArXiv — cs.CR + cs.AI              |Publications de recherche                 |
|AI Incident Database               |Base de cas d’incidents IA documentés     |
|SANS Internet Storm Center|Veille quotidienne, dont l’enquête sur les agents|

**Sur ce site** : les analyses [Google : ARTEX et les cadres offensifs agentiques](https://disruptive-intelligence.github.io/analyses/google-artex-et-les-cadres-offensifs-agentiques-quand-l-intrusion-passe-a-la-vitesse-machine/) et [FBI : ARTEX, l’outil de pentest autonome devenu arme d’intrusion](https://disruptive-intelligence.github.io/analyses/fbi-artex-l-outil-de-pentest-autonome-devenu-arme-d-intrusion-a-la-vitesse-machine/) complètent le ch. 16. L’analyse des [recommandations de l’ANSSI pour un système d’IA générative](https://disruptive-intelligence.github.io/analyses/recommandations-de-securite-pour-un-systeme-dia-generative/) accompagne les ch. 11 à 14.

-----

*Les exemples reflètent les usages de l’IA en entreprise en décembre 2026. Vérifiez les évolutions des outils, des textes réglementaires et des techniques avant de réutiliser les recommandations.*

*Les sources principales incluent les publications ANSSI (recommandations IA générative 2024, synthèse CTI 2026, étude IA pour le SOC 2026, guide ANSSI-BSI assistants de code 2024), les recommandations CNIL (fiches pratiques IA et RGPD 2025), le NIST AI 100-2 (Adversarial Machine Learning, édition 2025), l’OWASP Top 10 for LLM (édition 2026), MITRE ATLAS (version 2026.12), la note du C4 du 21 décembre 2026, et les alertes et rapports de la CISA, du NCSC, du Centre canadien pour la cybersécurité, de Google, d’Unit 42 et de Kaspersky sur les environnements agentiques offensifs.*
