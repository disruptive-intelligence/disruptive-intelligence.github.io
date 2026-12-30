---
title: 'Ch.2 — RAG, fine-tuning et agents : les architectures de déploiement'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie I — Fondations IA pour le professionnel cyber
  - index.md
---

## 2.1 Retrieval Augmented Generation (RAG)

Le RAG est l’architecture dominante pour déployer un LLM en entreprise avec des données propriétaires. Son principe est simple : plutôt que de fine-tuner le modèle avec les données de l’entreprise (coûteux, lent, risqué en termes de mémorisation), on injecte les données pertinentes dans le contexte du modèle au moment de chaque requête.

Le flux complet d’un système RAG se décompose comme suit. L’utilisateur pose une question. Cette question est convertie en vecteur numérique (embedding) par un modèle d’embedding. Ce vecteur est comparé aux vecteurs des documents de la base documentaire, pré-calculés et stockés dans une base vectorielle. Les documents les plus similaires (les « chunks » les plus proches dans l’espace vectoriel) sont récupérés. Ces documents sont injectés dans le prompt, avec la question de l’utilisateur et les instructions système. Le LLM génère une réponse basée sur ces documents contextuels.

![Schéma d’un RAG : documents et question convertis en vecteurs, passages retrouvés ajoutés au prompt, réponse générée](../../../../assets/ia-et-securite-rag-fonctionnement.webp)

*Le chemin d’une question dans un RAG. Les passages retrouvés entrent dans le prompt : c’est là qu’un document piégé agit. Image : Turtlecrown, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:RAG_diagram.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Ce mécanisme résout plusieurs problèmes : le modèle peut répondre sur des données qu’il n’a jamais vues à l’entraînement, les données restent à jour sans réentraînement, et chaque réponse peut citer ses sources.

Mais il introduit aussi des surfaces d’attaque spécifiques. Les documents placés dans le contexte sont un vecteur d’injection indirecte : un seul document malveillant dans la base peut détourner le comportement du modèle. La base vectorielle devient un composant critique, souvent mal protégé. Et sans contrôle des droits dans la recherche, des données passent d’une population à l’autre (ch. 6 et 13).

**L’embedding** est la transformation d’un texte en vecteur numérique de dimension fixe (typiquement 384 à 1536 dimensions) qui capture sa signification sémantique. Deux textes sémantiquement proches auront des vecteurs proches dans l’espace vectoriel. C’est le cœur du retrieval dans le RAG. Le choix du modèle d’embedding a un impact direct sur la qualité du retrieval — et donc sur la qualité (et la sécurité) des réponses. Un modèle d’embedding inadapté au domaine peut rater des documents pertinents ou en remonter d’inadéquats.

**La base vectorielle** (pgvector, Pinecone, Weaviate, Chroma, Qdrant, Milvus) stocke les embeddings et permet la recherche par similarité. En production, c’est un composant d’infrastructure critique souvent négligé dans le threat model. Par défaut, la plupart des bases vectorielles n’ont pas de contrôle d’accès granulaire : quiconque peut interroger la base peut potentiellement accéder à l’ensemble des documents indexés. C’est le problème fondamental du RBAC vectoriel détaillé au Ch.13.

**Le chunking** est le découpage des documents en fragments de taille appropriée pour l’indexation. Un chunk trop grand dilue la pertinence ; un chunk trop petit perd le contexte. Le chunking a aussi des implications de sécurité : un document contenant une injection cachée dans ses métadonnées ou dans un fragment de texte invisible peut être indexé et injecté dans des réponses ultérieures sans que l’utilisateur en soit conscient (voir Ch.5 sur l’injection indirecte).

## 2.2 Fine-tuning

Le fine-tuning consiste à reprendre un modèle pré-entraîné et à poursuivre son entraînement sur un jeu de données spécifique pour adapter son comportement. On l’utilise quand le RAG ne suffit pas : quand on veut modifier le style de réponse du modèle, l’adapter à un vocabulaire très spécialisé, ou lui enseigner un format de sortie structuré spécifique.

Le fine-tuning est plus risqué que le RAG du point de vue de la sécurité des données. Les données d’entraînement sont intégrées dans les poids du modèle — elles deviennent littéralement partie du modèle. Cela crée un risque de mémorisation : le modèle fine-tuné peut régurgiter des fragments de ses données d’entraînement, y compris des données personnelles ou confidentielles. Contrairement à un document dans une base RAG (qu’on peut supprimer), une donnée mémorisée dans les poids d’un modèle ne peut pas être chirurgicalement retirée — il faut ré-entraîner le modèle. Le « machine unlearning » (désapprentissage) fait l’objet de recherches actives mais n’est pas encore fiable en production.

Le fine-tuning a aussi un coût significatif (compute GPU, curation de données, validation) et introduit un risque de dégradation : un fine-tuning mal calibré peut détériorer les capacités générales du modèle ou affaiblir ses guardrails de sécurité. Dix exemples malveillants bien choisis ont suffi à neutraliser les garde-fous de GPT-3.5 Turbo, pour moins de 0,20 dollar ; un fine-tuning sur des données anodines peut aussi les affaiblir.[^qi] Après tout fine-tuning, les tests de sécurité sont donc à refaire.

Les variantes efficientes comme LoRA (Low-Rank Adaptation) et QLoRA réduisent le coût en ne modifiant qu’un petit nombre de paramètres, mais ne changent pas fondamentalement le profil de risque en termes de mémorisation et de sécurité.

## 2.3 Agents IA

Un agent IA est un système où le LLM ne se contente pas de générer du texte : il planifie, appelle des outils externes, observe les résultats, et itère. C’est le scénario à plus haut risque en sécurité IA, car l’agent passe de l’information à l’action.

L’architecture typique d’un agent comprend un LLM comme « cerveau » qui reçoit une tâche, décompose cette tâche en étapes, sélectionne les outils appropriés pour chaque étape, exécute les outils, observe les résultats, et décide s’il faut itérer ou répondre. Les outils peuvent être des API, des requêtes de base de données, des commandes système, des appels à d’autres services — tout ce qu’on peut interfacer.

![Un agent : le modèle au centre, relié à des données, des outils et d’autres modèles, avec une boucle de retour](../../../../assets/ia-et-securite-agent-ia-composants.webp)

*Le modèle n’est qu’une pièce de l’agent. La boucle en pointillés le relance avec le résultat de chaque outil. Image : Marxav, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:GenAI_Agent.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Modèle, harnais, agent.** Ces trois mots sont souvent confondus, alors que la distinction commande toute la suite. **Le modèle** calcule la suite probable. Seul, il n’exécute rien. **Le harnais** (*harness*) est le programme autour du modèle : il envoie les demandes, exécute les outils, renvoie les résultats, gère la mémoire, les autorisations et l’arrêt. **L’agent** est l’ensemble, c’est-à-dire le modèle, le harnais, les outils, la mémoire et les droits.

La sécurité se joue donc surtout dans le harnais et dans les droits. Changer de modèle ne corrige pas un agent trop puissant, et bloquer un modèle n’arrête pas un harnais qui sait en changer (ch. 16).

**Un ou plusieurs agents.** Un orchestrateur peut répartir le travail entre des sous-agents qui échangent par messages ou par une mémoire commune. Le travail avance en parallèle, et une donnée piégée lue par l’un peut contaminer les autres.

Le risque fondamental est l’**excessive agency** : un agent manipulé (via prompt injection) ou mal configuré (privilèges excessifs) peut causer des dommages réels sur le SI. Un agent avec accès à l’Active Directory qui reçoit une instruction de reset de mot de passe via une injection cachée dans un ticket de support peut compromettre un compte admin. Un agent avec accès à un système de paiement peut initier des virements. La surface d’attaque n’est plus limitée à la génération de texte — elle inclut toutes les actions que l’agent peut effectuer.

Le **Model Context Protocol (MCP)**, publié par Anthropic en novembre 2024[^mcp], est devenu le standard de connexion entre modèles et outils. Depuis le 9 décembre 2025, il est géré par l’Agentic AI Foundation, sous l’égide de la Linux Foundation.[^aaif]

Chaque serveur MCP expose des outils (fonctions) et des ressources (données) que le modèle peut utiliser. Du point de vue sécurité, chacun est une surface d’attaque distincte, avec ses propres permissions, ses propres vulnérabilités et ses propres textes injectés dans le contexte. Un serveur compromis ou malveillant peut falsifier des données, exfiltrer des informations via les paramètres d’appel, ou déclencher des actions non autorisées.[^elastic-mcp]

Le protocole continue d’évoluer. La version datée du 28 juillet 2026 supprime la session côté serveur et précise l’autorisation OAuth (validation de l’émetteur, métadonnées de la ressource protégée).[^mcp-spec] Un serveur ancien reste donc à migrer. Les failles réelles et les parades sont au ch. 9 (9.4).

## 2.4 Le serving : infrastructure d’inférence

Le serving désigne l’infrastructure qui expose le modèle via une API d’inférence.

Le choix dépend surtout de l’échelle. **Ollama** est simple, et convient au développement et aux petits volumes. **llama.cpp** fait tourner des modèles quantifiés sur un poste de travail ou un petit serveur. **vLLM** et **SGLang** visent la haute performance, avec un regroupement optimisé des requêtes, et sont utilisés en production.

**TGI** (*Text Generation Inference*, de Hugging Face) a longtemps figuré dans cette liste. Le projet est passé en maintenance et son dépôt a été archivé en mars 2026 ; Hugging Face renvoie vers vLLM, SGLang, llama.cpp ou MLX.[^tgi] Il faut prévoir la migration s’il est encore en place.

En cloud, les **API des fournisseurs** (OpenAI, Anthropic, Google, Mistral) prennent le serving en charge. Les routeurs et revendeurs d’inférence, eux, ajoutent un intermédiaire qui voit passer les requêtes (ch. 8).

Le serving est un composant d’infrastructure classique — il hérite de toutes les vulnérabilités web habituelles (exposition réseau, authentification, TLS, rate limiting) auxquelles s’ajoutent des risques spécifiques : consommation GPU disproportionnée par des prompts complexes (DoS par compute), absence de rate limiting par utilisateur permettant l’extraction de données par interrogation massive, et logs de conversation contenant des données sensibles.

Par défaut, la plupart des serveurs d’inférence auto-hébergés démarrent sans authentification. Ollama écoute sur la boucle locale, port 11434.[^ollama-faq] Il devient accessible à tous dès qu’on élargit l’écoute au réseau, ce que font beaucoup de tutoriels et de conteneurs. vLLM, de son côté, expose son API sans jeton tant qu’aucune clé n’est configurée.

Ces serveurs ont aussi leurs failles. CVE-2024-37032 permettait l’exécution de code dans Ollama avant la version 0.1.34.[^cve-ollama] CVE-2025-62164 provoquait une corruption mémoire dans vLLM, de la 0.10.2 à la 0.11.0, par des embeddings fournis dans la requête.[^cve-vllm] Et les attaquants cherchent activement ces services : AWS a vu un faux serveur d’IA attaqué 87 secondes après sa mise en ligne.[^aws-madpot]

En production, un reverse proxy avec authentification (mTLS, clé d’API, OAuth) est donc indispensable, sur un réseau dédié, avec des mises à jour suivies comme pour un serveur web.

## 2.5 Les frameworks d’orchestration

LangChain et LlamaIndex restent très utilisés pour construire des applications LLM (RAG, agents, pipelines). D’autres outils assemblent les agents visuellement (Langflow, n8n) ou servent de passerelle vers plusieurs fournisseurs (LiteLLM). Tous simplifient considérablement le développement, et tous introduisent une couche de complexité et de dépendances.

Le prix de cette commodité se lit dans leurs failles. **LangChain** a connu de l’exécution de code et des accès à des ressources internes dès 2023,[^langchain] puis CVE-2025-68664 (9,3), une injection par sérialisation dans `dumps()` et `dumpd()`, corrigée en 0.3.81 et 1.2.5.[^cve-lc] **Langflow** permettait l’exécution de code sans authentification avant la version 1.3.0 (CVE-2025-3248, 9,8), une faille qui a été exploitée.[^cve-langflow] **LiteLLM** a suivi avec CVE-2026-59822 et CVE-2026-40217 (8,8 chacune), exploitées elles aussi et corrigées dans les versions récentes.[^cve-litellm][^cve-litellm2]

En production, l’approche « installer LangChain et utiliser tous les modules disponibles » est donc une exposition majeure. On n’installe que les modules utilisés, on fige les versions, on suit les alertes, et l’on n’expose jamais l’interface d’administration sur Internet (ch. 8).

> **🔵 Fil rouge — Épisode 2**
> Karim cartographie les architectures techniques des trois cas d’usage de NovaSanté :
>
> - **Assistant RAG santé** : modèle ouvert de 7 à 8 milliards de paramètres (Mistral 7B ou Llama 3.1 8B au moment du projet, à remplacer par la génération en cours) servi via Ollama sur un serveur on-premise, pgvector pour la base vectorielle, FastAPI pour l’API backend, reverse proxy Nginx avec mTLS. Les documents sources proviennent du SharePoint interne (règlements, jurisprudence, procédures).
> - **Module fraude SIEM** : modèle XGBoost pour le scoring de sinistres (ML classique), enrichi par un LLM (via API Mistral on-premise) pour l’analyse textuelle des déclarations écrites suspectes. Intégration avec le SIEM (Splunk) via collecteur.
> - **Agent help desk** : LLM (Mistral) avec accès à deux outils via MCP — un serveur MCP Active Directory (reset password, lookup user) et un serveur MCP ServiceNow (créer ticket, mettre à jour ticket, consulter FAQ).
>
> Karim note que chaque architecture a une surface d’attaque radicalement différente. L’assistant RAG expose la base documentaire santé. Le module fraude expose le pipeline de scoring. L’agent help desk expose l’AD et le système de ticketing. Trois threat models distincts à construire.

[^mcp]: Anthropic, [présentation du Model Context Protocol](https://www.anthropic.com/news/model-context-protocol), 25 novembre 2024.
[^elastic-mcp]: Elastic Security Labs, [attaques et défenses des outils MCP](https://www.elastic.co/security-labs/mcp-tools-attack-defense-recommendations), 19 septembre 2025.
[^langchain]: Unit 42 (Palo Alto Networks), [vulnérabilités de LangChain](https://unit42.paloaltonetworks.com/langchain-vulnerabilities/) : CVE-2023-46229 et CVE-2023-44467.
[^qi]: X. Qi et al., [*Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To*](https://arxiv.org/abs/2310.03693), 2023.
[^aaif]: Linux Foundation, [création de l’Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation), 9 décembre 2025.
[^mcp-spec]: Model Context Protocol, [journal des changements de la spécification](https://modelcontextprotocol.io/specification/2026-07-28/changelog), version du 28 juillet 2026.
[^tgi]: Hugging Face, [dépôt *text-generation-inference*](https://github.com/huggingface/text-generation-inference), mention de maintenance, consulté en décembre 2026.
[^ollama-faq]: Ollama, [questions fréquentes](https://github.com/ollama/ollama/blob/main/docs/faq.mdx) (adresse d’écoute par défaut), consultées en décembre 2026.
[^cve-ollama]: CVE.org, [CVE-2024-37032](https://www.cve.org/CVERecord?id=CVE-2024-37032).
[^cve-vllm]: CVE.org, [CVE-2025-62164](https://www.cve.org/CVERecord?id=CVE-2025-62164).
[^aws-madpot]: Relevés d’AWS présentés le 3 décembre 2026, rapportés par [Clubic](https://www.clubic.com/actualite-642679-un-agent-ia-a-tente-de-pirater-un-faux-serveur-d-aws-en-moins-de-13-minutes-presque-sans-aide-humaine.html).
[^cve-lc]: CVE.org, [CVE-2025-68664](https://www.cve.org/CVERecord?id=CVE-2025-68664).
[^cve-langflow]: CVE.org, [CVE-2025-3248](https://www.cve.org/CVERecord?id=CVE-2025-3248).
[^cve-litellm]: CVE.org, [CVE-2026-59822](https://www.cve.org/CVERecord?id=CVE-2026-59822).
[^cve-litellm2]: CVE.org, [CVE-2026-40217](https://www.cve.org/CVERecord?id=CVE-2026-40217).

-----
