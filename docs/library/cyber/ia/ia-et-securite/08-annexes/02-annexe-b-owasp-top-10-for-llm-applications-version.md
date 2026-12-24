---
title: 'Annexe B — OWASP Top 10 for LLM Applications (Version 2025) et MITRE ATLAS : référence rapide'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Annexes
  - index.md
---

L’OWASP a publié l’édition **2026**, qui remplace celle de 2025. Les documents écrits avant 2026 utilisent l’ancienne numérotation : toujours préciser l’année.

## OWASP Top 10 for LLM Applications 2026, correspondance et chapitres

|2026|Risque|2025|Description résumée|Chapitres|
|----|------|----|-------------------|---------|
|LLM01|Prompt Injection|LLM01|Instructions injectées, directes ou par un contenu lu ; inclut image, son et mémoire persistante|5, 9, 13, 14|
|LLM02|Sensitive Information Disclosure|LLM02|Fuite de données à l’entraînement, à l’usage, dans la chaîne de traitement ou par observation du trafic|6, 13, 15|
|LLM03|Excessive Agency|LLM06|Fonctions, droits ou autonomie excessifs|9, 14, 23|
|LLM04|Supply Chain|LLM03|Modèles, dépendances, jeux de données, adaptateurs ou outils compromis|8, 12, 18|
|LLM05|Data and Model Poisoning|LLM04|Données d’entraînement, de réglage ou d’indexation corrompues ; portes dérobées|7, 8, 13|
|LLM06|Unbounded Consumption|LLM10|Saturation, boucles de raisonnement, facture explosive, extraction de modèle|7, 10, 15|
|LLM07|Misinformation|LLM09|Contenu faux mais crédible, aggravé par la surconfiance|17, 26|
|LLM08|Hidden Context Exposure|LLM07|Consignes, schémas d’outils et règles cachées révélés ; élargit *System Prompt Leakage*|5, 6, 14|
|LLM09|Vector and Embedding Weaknesses|LLM08|Fuites entre populations, reconstruction de texte, index empoisonné|6, 7, 13|
|LLM10|Improper Output Handling|LLM05|Sortie du modèle exécutée ou affichée sans contrôle|14 (14.1b), 12|

Source : textes de l’édition 2026.[^owasp-llm-2] La liste dédiée aux agents (ASI01 à ASI10) est au ch. 9, section 9.6.

## MITRE ATLAS 2026.12 : les 17 tactiques

|Tactique ATLAS|En clair|Chapitres|
|--------------|--------|---------|
|Reconnaissance|S’informer sur la cible et ses systèmes d’IA|16|
|Resource Development|Préparer outils, comptes, modèles et leurres|8, 16|
|Initial Access|Entrer : service exposé, injection, chaîne d’approvisionnement|5, 8, 12|
|AI Model Access|Obtenir un accès au modèle, par API, produit ou fichier|7, 10|
|AI Attack Adaptation|Préparer et ajuster une attaque contre un modèle, ou grâce à lui|5, 7, 16|
|Execution|Faire exécuter une action, notamment par un agent|9, 14|
|Persistence|Rester : mémoire, configuration ou modèle piégés|7, 8, 9|
|Privilege Escalation|Gagner des droits par un agent ou un outil|9, 23|
|Stealth (ex-*Defense Evasion*)|Passer inaperçu|5, 7, 16|
|Defense Impairment|Dégrader la surveillance ou les protections|9, 15|
|Credential Access|Voler clés et jetons, y compris dans la configuration d’un agent|8, 9, 10|
|Discovery|Explorer le système et les outils accessibles|9, 16|
|Lateral Movement|Passer d’un système à l’autre|9, 16|
|Collection|Rassembler les données visées|6|
|Command and Control|Piloter à distance, parfois par un service d’IA|16|
|Exfiltration|Faire sortir les données|5, 6|
|Impact|Dégrader, détruire, faire payer|7, 10|

**Techniques utiles pour décrire un EAO** : déploiement d’un agent (AML.T0103), génération de commandes (T0102), reconnaissance autonome (T0116), adaptation autonome du chemin d’attaque (T0117), communication entre agents (T0118), orchestration autonome (T0124). Études de cas : AML.CS0083 et AML.CS0084 (Artex).[^atlas-data-2] Pour les actions menées sur le SI lui-même, ATT&CK reste la référence.

[^owasp-llm-2]: OWASP GenAI Security Project, [*Top 10 for LLM Applications 2026*](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final).
[^atlas-data-2]: MITRE, [données d’ATLAS](https://github.com/mitre-atlas/atlas-data), version 2026.12 (décompte fait sur le fichier publié).

-----
