---
title: 'Chapitre 60 — IA et OSINT : rupture ou accélérateur ?'
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE IX — IA, agents et automatisation
  - index.md
---

## 60.1 Qu'est-ce que l'IA change vraiment ?

L'irruption des LLMs (ChatGPT novembre 2022, GPT-4 mars 2023, Claude, Gemini, Mistral, Llama, et innombrables succession) a transformé profondément l'OSINT entre 2023 et 2026. Plus qu'une simple amélioration, c'est une **rupture méthodologique**.

Mais il faut distinguer ce qui a changé de ce qui n'a pas changé.

**Ce qui a changé.**

- **Vitesse** : extraction d'entités, résumé, traduction divisés par 10 ou plus.
- **Volume** : capacité à traiter des corpus impossibles humainement.
- **Multilinguisme** : barrières linguistiques effondrées.
- **Multimodalité** : LLMs lisent texte, image, audio (en partie).
- **Automatisation** : agents qui pivotent, monitorent, alertent.

**Ce qui n'a pas changé.**

- La **question** initiale reste posée par un humain.
- La **vérification** reste fondamentale.
- La **cotation** reste un acte humain.
- La **décision éthique** reste humaine.
- La **responsabilité** reste humaine.
- La **rigueur méthodologique** reste centrale.

L'analyste 2026 est un **orchestrateur** : il définit les questions, choisit les outils, supervise les agents, vérifie les sorties, prend les décisions de cotation, formule les conclusions. L'IA exécute.

## 60.2 Augmentation, pas remplacement

L'expression « augmented analyst » désigne la posture 2026 : analyste **augmenté par l'IA**, pas remplacé. Cette nuance est cruciale.

**L'analyste augmenté.**

- Délègue à l'IA les tâches mécaniques (extraction, résumé, traduction).
- Garde la maîtrise des tâches de jugement (cotation, formulation, décision).
- Vérifie systématiquement les sorties IA.
- Maintient une posture critique.
- Reste **responsable** de ses conclusions.

**L'analyste remplacé** (anti-pattern).

- Délègue le jugement à l'IA.
- Accepte les sorties sans vérification.
- Cite l'IA comme source.
- Perd la posture critique.
- Diffuse des hallucinations comme faits.

## 60.3 Cas d'usage à fort impact en 2026

**Traduction et transcription.** Multilingue effondré. Une vidéo russe est transcrite et traduite en français en quelques minutes.

**Extraction d'entités** depuis corpus volumineux. 500 pages PDF analysées pour extraire toutes les sociétés mentionnées.

**Résumé de corpus.** Synthèse d'un ensemble de documents.

**Classification.** Tri massif (pertinent / non pertinent, sentiment, langue).

**Génération de dorks** et requêtes structurées.

**Reformulation de questions** et hypothèses.

**Analyse de patterns linguistiques.**

**Code et automatisation** (scripts Python, regex, parsers).

**Géolocalisation assistée** (Ch.51).

**Pré-analyse d'images.**

## 60.4 Cas d'usage à risque élevé

**Recherche factuelle ouverte sans vérification.** Hallucination quasi-garantie.

**Identification de personnes par IA.** Faux positifs catastrophiques.

**Attribution sans corroboration.** L'IA invente des liens.

**Détection 100 % IA-pilotée.** Pas de jugement humain = pas de cotation fiable.

**Publication directe de sortie IA.** Risque juridique et éditorial. Une étude menée par l'UER et la BBC a trouvé un problème significatif dans 45 % des réponses d'assistants sur l'actualité, et un défaut de source dans 31 %.[^ebu]

## 60.5 Les bonnes questions à poser à l'IA en OSINT

**Tâche bien adaptée à l'IA.**

- Mécanique, répétitive, à grand volume.
- Avec critère de vérification clair.
- Sans enjeu de jugement éthique direct.

**Tâche mal adaptée à l'IA.**

- Décision éthique.
- Cotation finale.
- Formulation à enjeu juridique.
- Identification sans vérification possible.

## 60.6 Le pacte 2026 entre analyste et IA

**L'IA peut s'occuper de.**

- Volume de traitement.
- Vitesse de pré-analyse.
- Suggestions et hypothèses.
- Reformulation et synthèse.

**L'analyste garde.**

- Définition de la question.
- Choix méthodologiques.
- Vérification des sorties.
- Cotation finale.
- Décision éthique.
- Formulation calibrée.
- Responsabilité.

## 60.7 Limites structurelles des LLMs en OSINT

**Hallucinations.** Cf. Ch.64.

**Connaissances datées.** Cutoff training. Compensé par tools (RAG, search) mais imparfait.

**Biais d'entraînement.** Données surreprésentent certaines régions, langues, perspectives.

**Pas d'accès direct au monde.** Le modèle infère à partir de ce qu'on lui donne, y compris quand il « cherche sur le web ».

**Obéissance au texte lu.** Une page web, un PDF ou un message peuvent contenir des consignes cachées adressées au modèle (Ch.67).

**Coût.** Tokens consommés, abonnements.

**OPSEC.** Fuite d'intent via prompts (Ch.10, Ch.65).

## 60.8 LLMs comparés en 2026

**Claude (Anthropic).** Analyse de longs documents, agents, géolocalisation d'images.

**ChatGPT (OpenAI).** Multimodal, recherche approfondie, large écosystème.

**Gemini (Google).** Contexte très long, vidéo, lien avec la recherche Google.

**Mistral.** Éditeur européen, plusieurs modèles ouverts, hébergement dans l'UE.

**gpt-oss (OpenAI), Gemma (Google), Llama (Meta).** Modèles à poids ouverts, utilisables hors ligne.

**Qwen (Alibaba).** Famille ouverte la plus utilisée en local fin 2026, forte en chinois et en langues asiatiques.

**Choix selon l'usage.** Aucun modèle n'est le meilleur partout, et le classement change tous les trois mois. Constituez-vous un petit **jeu d'essai** (10 tâches réelles dont vous connaissez la réponse) et rejouez-le à chaque nouveau modèle. Pour la confidentialité, modèle local (Ch.65).

## 60.9 Évolution rapide

L'écosystème LLM évolue mensuellement. Toute affirmation sur les capacités est datée. **Discipline d'analyste 2026** : revue trimestrielle des outils, ré-évaluation, mise à jour des méthodes.

## 60.10 Synthèse

| Aspect | Avant 2023 | 2026 |
|---|---|---|
| Traduction corpus | Heures-jours | Minutes |
| Extraction entités | Manuel | Semi-auto LLM |
| Volume traité | Limité analyste | Quasi illimité |
| Multilinguisme | Compétences spécifiques | Universel via LLM |
| Vérification | Humain | Humain (inchangé) |
| Cotation | Humain | Humain (inchangé) |
| Responsabilité | Humain | Humain (inchangé) |

L'IA augmente la vitesse et le volume. Elle ne change pas la responsabilité méthodologique.

[^ebu]: UER, [News Integrity in AI Assistants](https://www.ebu.ch/research/open/report/news-integrity-in-ai-assistants), octobre 2025.

-----
