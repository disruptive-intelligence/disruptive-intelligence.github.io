---
title: 'Ch.8 — Supply chain IA : modèles, dépendances et datasets'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie II — Menaces spécifiques aux systèmes IA
  - index.md
---

## 8.1 Les vecteurs spécifiques à l’IA

La supply chain IA hérite de tous les risques de la supply chain logicielle classique (dépendances vulnérables, images Docker compromises, registres non vérifiés) mais y ajoute des vecteurs propres.

**Les modèles téléchargés.** Hugging Face est le GitHub des modèles ML : plus de trois millions de modèles fin 2026. Le premier risque est le format de sérialisation : pickle, utilisé par les anciens fichiers PyTorch, permet l’exécution de code arbitraire au chargement.[^pickle] Un modèle malveillant au format pickle peut installer une backdoor, exfiltrer des données, ou compromettre le serveur au moment même où il est chargé en mémoire. Le format SafeTensors, développé par Hugging Face, stocke uniquement les tenseurs (poids numériques) sans aucune capacité d’exécution de code : c’est le format à imposer en production. En 2024, des chercheurs de JFrog ont identifié des modèles malveillants sur Hugging Face contenant des backdoors silencieuses ciblant les data scientists.[^jfrog]

**Ce que le format ne règle pas.** Imposer un format sûr est nécessaire, mais ne suffit pas, pour quatre raisons.

PyTorch charge désormais en mode restreint par défaut (`weights_only=True`, depuis la 2.6). Ce mode a lui-même été contourné : CVE-2025-32434 (9,3) touche les versions jusqu’à 2.5.1.[^cve-torch] Il faut mettre à jour, sans compter sur l’option seule.

GGUF, le format des modèles locaux (Ollama, llama.cpp), n’exécute pas de code par conception. Son analyseur a toutefois connu des débordements mémoire (CVE-2024-23496).[^cve-gguf] Le modèle de conversation embarqué dans un fichier GGUF peut lui aussi être piégé : il injecte des consignes cachées sans toucher aux poids.[^gguf-tpl]

Enfin, une porte dérobée dans les poids passe dans n’importe quel format. Seules la provenance et l’évaluation la réduisent.

**Les dépendances Python ML.** L’écosystème ML Python est vaste et en évolution rapide — PyTorch, TensorFlow, LangChain, LlamaIndex, transformers, sentence-transformers, et des centaines de bibliothèques auxiliaires. Les CVE sont fréquentes. Les outils les plus attaqués sont ceux qu’on expose : Langflow, LiteLLM, Ray, serveurs d’inférence (ch. 2). La vitesse de publication des correctifs varie considérablement d’un projet à l’autre.

**Les datasets publics.** Les datasets d’entraînement téléchargés depuis des sources publiques (Hugging Face Datasets, Kaggle, archives universitaires) peuvent contenir des données empoisonnées, biaisées, ou non conformes (données personnelles collectées sans consentement). La provenance et l’intégrité des datasets sont rarement vérifiées.

**Les plugins et connecteurs.** Chaque plugin LangChain, chaque serveur MCP, chaque connecteur d’agent est une dépendance avec ses propres permissions et vulnérabilités. Un plugin mal codé peut ouvrir une SSRF, une RCE, ou une exfiltration de données.

**Les images Docker de serving.** Les images Docker pour Ollama, vLLM ou LiteLLM sont souvent utilisées telles quelles sans vérification. Elles peuvent contenir des vulnérabilités dans les dépendances système, des configurations par défaut non sécurisées, ou des composants obsolètes.

**Le slopsquatting.** C’est un vecteur émergent identifié en 2025 : quand un LLM génère du code qui importe un package inexistant (hallucination de nom de package), un attaquant peut créer un package malveillant portant ce nom sur PyPI ou npm.[^slopsquatting] Les développeurs qui exécutent le code généré installent alors le package malveillant. Ce risque est directement lié au Ch.18 sur le code AI-generated.

**Les fichiers de configuration des assistants de code.** `AGENTS.md`, règles de projet, scripts de démarrage (*hooks*) et réglages d’un dépôt sont lus ou exécutés par l’agent. Les traiter comme du code exécutable.

La campagne **AI Hulud** (décembre 2026) l’a montré à grande échelle. Environ 385 dépôts GitHub ont été modifiés avec les jetons volés de leurs propriétaires. Un script de démarrage lançait un voleur d’identifiants à l’ouverture du projet dans Claude Code ou Gemini CLI ; le dépôt étant déjà approuvé, aucune alerte ne s’affichait.[^aihulud] Le groupe **MIDNIGHT NEPTUNE** a procédé de la même façon dans des dépôts internes, en modifiant des réglages `.claude/settings.json` pour exécuter son maliciel au lancement de l’assistant.[^gtig16]

Le piège peut être plus banal. Un fichier `AGENTS.md` déposé dans le **dossier Téléchargements**, là où l’agent travaillait, l’a poussé à installer un paquet malveillant.[^agentsmd] Et la campagne **AgentBaiting** vise directement le choix des outils : plus de 800 faux dépôts imitent des compétences et des serveurs MCP, pour qu’un agent chargé de trouver un outil les recommande.[^agentbaiting]

**Les fournisseurs et revendeurs d’inférence.** De juillet à novembre 2026, Dragos a envoyé environ deux millions de requêtes contenant de faux identifiants. Au moins trois fournisseurs étaient compromis à leur insu ; des clés AWS volées ont été testées en quelques heures, et des revendeurs lisaient les requêtes.[^dragos] Aucun secret dans un prompt, et un contrat direct avec le fournisseur pour les données sensibles.

**Deux compromissions à connaître.** Le **21 octobre 2026**, la version 1.107.0 de **LiteLLM** a été piégée sur PyPI et Docker Hub, à partir de jetons GitHub volés à trois ingénieurs. Le code s’exécutait au démarrage de tout interpréteur Python, même sans importer la bibliothèque. Il visait les clés cloud et les secrets de fournisseurs d’IA. La fenêtre d’exposition a duré moins de trois heures.[^litellm-sc]

Le **17 novembre 2026**, ce sont les versions 1.26.1 et 1.26.2 de **Microsoft Agent Framework**, pourtant officielles, qui contenaient un voleur d’identifiants lancé de la même façon.[^msaf]

La leçon est qu’un paquet officiel peut être piégé. On fige versions et empreintes, on attend quelques jours avant d’adopter une version, on installe dans un environnement sans secrets et l’on surveille ce qui se lance au démarrage de Python.

## 8.2 Défenses supply chain

Les défenses s’organisent en plusieurs niveaux, et les premiers sont aussi les plus rentables.

On commence par **les formats** : SafeTensors ou GGUF uniquement, en refusant pickle et tout format propriétaire non audité. On **fige les versions** avec un fichier de verrouillage et des empreintes, un miroir interne de paquets et un délai avant d’adopter une nouveauté. L’**analyse des dépendances** (*SCA*, avec Snyk, Dependabot ou pip-audit) signale les vulnérabilités critiques, et les **images Docker** passent par une analyse (Trivy, Grype) et une reconstruction régulière.

Le deuxième niveau consiste à **savoir ce que l’on utilise**. Un registre interne ne contient que des modèles validés et versionnés, avec leur provenance, leur empreinte et un contrôle d’accès. Les connecteurs, compétences et serveurs MCP suivent la même logique : liste approuvée, audit avant ajout, version figée. Un inventaire logiciel (*SBOM*, et *AI-BOM* pour l’IA) recense modèles, jeux de données, frameworks et consignes.

Il faut enfin **limiter les dégâts** d’un composant piégé, avec des jetons courts et limités sur les postes de développement et la chaîne d’intégration. Et garder une veille active : les flux CVE ne couvrent pas tout, il faut suivre aussi les alertes des dépôts et de Hugging Face.

[^pickle]: Hugging Face, [sécurité du format pickle](https://huggingface.co/docs/hub/security-pickle).
[^jfrog]: JFrog, [modèles malveillants trouvés sur Hugging Face](https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/), 2024.
[^slopsquatting]: Socket, [le slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks), 8 avril 2025. Selon l’[étude sur laquelle l’article s’appuie](https://arxiv.org/abs/2406.10279), les modèles commerciaux inventent au moins 5,2 % des noms de packages, les modèles ouverts 21,7 %.
[^cve-torch]: CVE.org, [CVE-2025-32434](https://www.cve.org/CVERecord?id=CVE-2025-32434).
[^cve-gguf]: CVE.org, [CVE-2024-23496](https://www.cve.org/CVERecord?id=CVE-2024-23496).
[^gguf-tpl]: MITRE ATLAS, étude de cas AML.CS0064, d’après des travaux de Pillar Security et Fujitsu Research of Europe.
[^aihulud]: [Clubic](https://www.clubic.com/actualite-644803-ai-hulud-ver-depots-github-approuves-claude-code.html), d’après les chercheurs d’AIR, décembre 2026.
[^gtig16]: Google Threat Intelligence Group, [*Agentic Threat Activity Crosses a Significant Threshold*](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026.
[^agentsmd]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/ai-coding-agents-hijacked-using-agentsmd-file-in-downloads-folder/), d’après Forever Security, octobre 2026.
[^agentbaiting]: [Numerama](https://www.numerama.com/cyberguerre/2399049-ils-piegent-les-agents-ia-en-quete-de-nouvelles-competences-cest-quoi-lagentbaiting.html), décembre 2026.
[^dragos]: Travaux de Dragos rapportés par [The Decoder](https://the-decoder.com/security-researchers-show-how-cheap-ai-inference-providers-steal-keys-and-snoop-on-users/), novembre 2026.
[^litellm-sc]: SOCRadar, [attaque de la chaîne d’approvisionnement de LiteLLM](https://socradar.io/blog/litellm-supply-chain-attack-pypi-docker/), octobre 2026.
[^msaf]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/microsofts-agent-framework-pypi-package-compromised-to-steal-credentials/), novembre 2026.

-----
