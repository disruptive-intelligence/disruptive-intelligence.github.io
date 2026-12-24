---
title: Chapitre 65 — LLMs locaux et OPSEC
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE IX — IA, agents et automatisation
  - index.md
---

## 65.1 Pourquoi LLMs locaux

Les LLMs commerciaux (ChatGPT, Claude, Gemini) sont puissants mais posent des **risques OPSEC** :

- Prompts conservés par fournisseur.
- Apprentissage possible (variable selon politiques).
- Profilage du compte.
- Réquisitions judiciaires dans pays du fournisseur.
- Fuite d'intent.

**Pour les enquêtes sensibles**, les **LLMs locaux** offrent une alternative : pas de fuite, pas de cloud, données sous contrôle souverain.

## 65.2 État de l'art LLMs locaux 2026

L'écart entre les meilleurs modèles commerciaux et les modèles ouverts s'est **réduit** entre 2023 et 2026. Quelques familles open source (les versions changent vite, vérifier la dernière sur la page de l'éditeur) :

- **Qwen 3.6 et suivants** (Alibaba) : la famille la plus recommandée pour une carte de 24 Go, certaines versions lisant les images.[^llmlocal]
- **Mistral Small** (Mistral) : européen, multilingue, taille raisonnable.
- **gpt-oss-20b** (OpenAI) : léger, licence Apache 2.0, tient à l'aise sur 16 à 24 Go.
- **DeepSeek** : très performant dans ses grandes versions, hors de portée d'un poste ordinaire.
- **Gemma** (Google) : compact, multilingue, multimodal.
- **Llama** (Meta) : grande base d'outils, mais plus en tête des classements.

**Performance.** Pour l'extraction, le résumé, la traduction et le classement, un modèle local récent suffit. Pour le raisonnement long, l'analyse d'images fine et les agents, les modèles commerciaux gardent une nette avance.

**Suffisant** pour la plupart des cas OSINT.

## 65.3 Outils de déploiement local

**Ollama** (ollama.com). Standard de fait. Installation simple, API locale, multi-modèles.

```bash
# Installation
curl -fsSL https://ollama.com/install.sh | sh

# Lancer gpt-oss (20 milliards de paramètres)
ollama run gpt-oss:20b

# Lancer Mistral
ollama run mistral
```


**LM Studio**. Interface graphique. Pour utilisateurs moins techniques.

**vLLM** (auto-hébergé). Pour deployment production.

**Llama.cpp**. Très efficace, low-level.

**Jan**, **GPT4All**. Multi-OS, simples.

## 65.4 Matériel requis

**Minimum.** GPU de 8 à 12 Go de mémoire vidéo : modèles de 7 à 14 milliards de paramètres, compressés.

**Confortable.** 24 Go : modèles d'environ 20 à 35 milliards de paramètres. Un modèle de 70 milliards compressé en 4 bits pèse déjà plus de 40 Go : il lui faut deux cartes, ou un Mac à mémoire unifiée de 64 Go et plus.

**Workstation OSINT type 2026.**

- CPU récent (Intel i7 / Ryzen 7).
- 32-64 Go RAM.
- GPU NVIDIA RTX 4090 ou 3090 (24 Go), RTX 5090 (32 Go), ou Mac à mémoire unifiée.
- SSD 1 To.
- Coût : très variable, le prix de la mémoire ayant fortement augmenté en 2026.

## 65.5 Modèles recommandés selon usage

**Extraction d'entités, classement, traduction.** Qwen, Mistral Small ou gpt-oss-20b.

**Langues asiatiques.** Qwen.

**Code.** Qwen Coder.

**Machine modeste.** Gemma ou Qwen en petite taille.

**Images.** Qwen (versions avec vision), Gemma.

## 65.6 Workflow local

**Mise en place.**

1. Installation Ollama.
2. Téléchargement des modèles utilisés.
3. Test des performances.
4. Intégration dans pipeline (Jupyter, scripts Python).

**Usage pour enquête sensible.**

1. Toutes les requêtes vont au LLM local.
2. Aucune donnée ne quitte la machine, à condition de ne pas choisir un modèle « cloud » : Ollama en propose aussi, dans la même liste. Coupez le réseau pour en être sûr.
3. Historique : Ollama garde les invites saisies au clavier dans un fichier du profil utilisateur. Purgez-le en fin d'enquête.
4. Modèles peuvent être supprimés en fin d'enquête (purge).
5. Vérifier que le port 11434 n'écoute que sur la machine locale : des milliers d'instances Ollama sont exposées sur Internet par erreur, sans mot de passe.

## 65.7 API locale

Ollama expose une API HTTP locale :

```python
import requests

response = requests.post('http://localhost:11434/api/generate',
    json={
        "model": "gpt-oss:20b",
        "prompt": "Extrais les entités de ce texte : ...",
        "stream": False
    })
print(response.json()['response'])
```


Intégration possible avec **LangChain**, **LlamaIndex** pour RAG local.

## 65.8 Quand basculer commercial vs local

| Cas | Commercial | Local |
|---|---|---|
| Enquête publique non sensible | ✓ | (option) |
| Enquête corporate confidentielle | (option) | **Préférable** |
| Cible avec ressources surveillance | (déconseillé) | **Recommandé** |
| Cible étatique | (à proscrire) | **Seule option raisonnable** |
| Cible avec compétences cyber | (déconseillé) | **Préférable** |
| Tâche multimodale complexe | (souvent supérieur) | (option si modèle dispo) |
| Tâche raisonnement complexe | (souvent supérieur) | (limite) |

## 65.9 Limites LLMs locaux

**Performance.** Sur tâches très complexes, écart avec commerciaux frontier.

**Maintenance.** Mise à jour des modèles, hardware.

**Pas de tools intégrés.** Pas de web search natif (à coupler avec autres outils).

**Coût hardware.** Investissement initial.

## 65.10 Synthèse

LLMs locaux 2026 sont **prêts pour usage professionnel** sur la plupart des tâches OSINT standard. Pour enquêtes sensibles, c'est le **standard**. Le coût hardware se rentabilise rapidement face aux risques OPSEC des solutions cloud.

> **MIRAGE — Note OPSEC IA.** L'enquête MIRAGE utilise principalement LLMs locaux (Ollama avec un modèle Qwen de 27 milliards de paramètres). Tâches sensibles (extraction d'entités sur documents, traduction de mémos chypriotes, analyse de patterns) : tout en local. Tâches non-sensibles (génération de dorks publics, reformulation) : commercial OK. Cette discipline OPSEC protège la confidentialité du dossier face à toute compromission cloud.

[^llmlocal]: MarkTechPost, [Best Local LLMs You Can Run on a Single 24GB GPU in 2026](https://www.marktechpost.com/2026/07/19/best-local-llms-you-can-run-on-a-single-24gb-gpu-in-2026-qwen-gemma-mistral-deepseek-compared/), juillet 2026.

-----
