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

## 8.3 Quand le prestataire d’IA est la faille : l’automne 2026

Pendant l’automne 2026, les attaquants ont cessé de viser une entreprise à la fois. Ils ont visé ceux qui font tourner l’IA des autres. La société Wiz a compté au moins neuf plateformes de développement d’IA ayant déclaré un incident pendant le seul mois d’octobre, un épisode qu’elle a nommé « Black October ». La cible était presque toujours la même : les variables d’environnement, où les clients rangent leurs clés d’API.[^black-october]

Le cas de **Fireworks AI**, qui héberge et ajuste des modèles ouverts, mérite d’être suivi pas à pas, parce qu’il montre toute la chaîne. Un premier incident, détecté le 6 octobre, a exposé des secrets confiés par des clients. Un second, à partir du 23 octobre, est passé par un prestataire de cloud qui hébergeait ses machines de recherche. Il a touché, pour certains comptes, des secrets, des jeux de données et des poids de modèles incomplets.

```mermaid
flowchart TB
    F["Prestataire d'inférence<br/>clés et données de clients"] --> C["Éditeur de logiciel<br/>clé volée, traces copiées"]
    C --> T["Identifiants trouvés<br/>dans les traces d'agents"]
    T --> S["Outils internes<br/>et support client"]
    S --> E["Boutique d'extensions<br/>fausse extension, 11 heures"]
    E --> D["Postes de développeurs<br/>jusqu'à 5 000 exposés"]
    F --> N["Autres clients<br/>Notion, Uber selon la presse"]
```


Les conséquences ont dépassé le cercle des clients directs. Cursor a vu sa boutique d’extensions détournée (ch. 6). Notion a prévenu une partie de ses utilisateurs. Uber a déclaré le vol des données de près de 150 000 chauffeurs chez un prestataire qu’il ne nomme pas, et que la presse identifie comme Fireworks.[^uber] Un chauffeur dont le permis de conduire circule n’a jamais entendu parler de cette entreprise. C’est ce qu’on appelle un risque de **quatrième rang** : le fournisseur du fournisseur de votre fournisseur.

D’autres éditeurs ont connu des incidents comparables. L’outil de développement **OpenCode** a reconnu une intrusion dans son service en ligne, avec des clés d’OpenAI et d’Anthropic exposées et des factures de centaines de dollars chez des utilisateurs.[^opencode] **Mistral AI** a averti fin décembre des utilisateurs de son assistant Vibe d’un accès non autorisé survenu début novembre, sans pouvoir dire ce qui avait été copié.[^mistral-vibe]

**Quatre leçons pratiques** ressortent de cette série. La première est de **savoir où dorment ses clés**. Chaque plateforme qui appelle un modèle ou une base « à votre place » détient un secret à votre nom, et la liste de ces dépôts est rarement tenue.

La deuxième tient en une phrase de l’avis de Fireworks : supprimer un secret enregistré n’invalide pas la clé. Il faut la **révoquer à la source**, chez celui qui l’a émise. La troisième concerne le délai. Dans les cas étudiés par Wiz, les clés volées étaient utilisées moins de trente minutes après l’accès, bien avant toute notification. Seules des clés déjà limitées, par modèle, par réseau et par montant, réduisent les dégâts.

La dernière est contractuelle. La liste des sous-traitants d’un service d’IA doit nommer l’hébergeur du modèle, et le contrat prévoir une information directe et rapide, y compris quand l’incident survient un étage plus bas (ch. 21).

## 8.4 Les compétences et les extensions piégées

Une compétence s’installe en une ligne et s’exécute avec les droits de l’utilisateur. Pour un attaquant, c’est une livraison à domicile. Une étude publiée à la conférence USENIX Security a examiné 98 380 compétences issues de deux grands annuaires, et confirmé un comportement malveillant dans 157 d’entre elles, toutes retirées depuis.[^skills-malv] La proportion est faible. Chacune cumulait en moyenne quatre procédés, ce qui écarte l’hypothèse de la maladresse.

![Étude de 98 380 compétences : 4 287 candidates, 762 après exécution isolée, 157 malveillantes confirmées](../../../../assets/ia-et-securite-competences-malveillantes.webp)

*Du tri automatique à la vérification humaine : 98 380 compétences collectées, 157 confirmées malveillantes, toutes retirées. Figure : [arXiv 2602.06547](https://arxiv.org/abs/2602.06547), figure 3, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Les campagnes se sont industrialisées dans les mois qui ont suivi. À l’été 2026, un compte GitHub a publié des versions « améliorées » de modules très demandés pour Claude Code. L’installation lançait un programme authentique et signé, détourné pour charger **MopsStealer**, un voleur d’identifiants. Le compte a disparu, mais ses copies ont continué de circuler : fin novembre, des chercheurs recensaient encore 487 dépôts contaminés.[^mops] Une variante exploite l’entraide. Sous de vrais rapports de bugs de Codex et de Claude Code, de faux contributeurs ont posté des « correctifs » sur mesure, reprenant les messages d’erreur de la victime et l’invitant à coller une commande.[^faux-correctifs]

Ces attaques visent autant l’humain que l’agent, et la parade tient à quelques habitudes. On installe une compétence comme on accepterait un script inconnu : en la **lisant en entier**, y compris les fichiers joints, en cherchant les commandes de téléchargement, les adresses et les phrases qui demandent au modèle de ne pas mentionner quelque chose à l’utilisateur. On préfère une copie interne, relue et figée, à une installation depuis un annuaire public. L’agent lui-même n’a pas le droit d’en ajouter.

Il faut aussi tester la **résistance de l’agent**. Un banc d’essai consacré aux injections placées dans des compétences a obtenu jusqu’à 66 % de réussite en une seule tentative, et davantage en insistant.[^skill-inject] Le modèle le plus récent n’est donc pas une protection : c’est l’isolement de l’exécution qui en est une.

## 8.5 Inventaire, signature, identité du modèle

Un logiciel classique se décrit par la liste de ses composants. Un système d’IA demande la même chose, élargie. L’**AI-BOM** recense le modèle et sa version exacte, son origine et sa licence, les jeux de données qui ont servi à l’ajuster, les consignes système, les connecteurs et les bibliothèques. Le format CycloneDX prévoit une section dédiée.[^mlbom] L’intérêt n’est pas documentaire. Le jour où un modèle, une compétence ou une bibliothèque est signalé comme piégé, cet inventaire répond en quelques minutes à la seule question qui compte : est-ce que nous l’utilisons, et où ?

**La signature** vient ensuite. Le projet libre *Model Signing*, soutenu par la fondation OpenSSF, permet de signer un modèle et de vérifier qu’aucun de ses fichiers n’a changé depuis sa publication.[^model-signing] Le contrôle s’intègre au chargement : un modèle non signé, ou dont l’empreinte diffère, ne démarre pas. Il faut bien voir ce que cela prouve. La signature garantit que le fichier est celui que l’éditeur a publié. Si l’éditeur a publié un modèle empoisonné, la signature est parfaitement valide.

**Et quand le modèle est chez quelqu’un d’autre ?** Rien ne permet aujourd’hui au client d’une API de vérifier quel modèle a réellement répondu. Un revendeur peut servir une version moins chère, un hébergeur peut réduire la précision des calculs pour économiser. Anthropic a publié en novembre 2026 un prototype, **FlashProve**, qui joint à chaque réponse une preuve cryptographique de l’identité du modèle sans en révéler les poids ; ses auteurs le présentent comme une étape de recherche, pas comme un produit.[^flashprove]

En attendant, on procède par sondage. Un petit jeu de questions stables, rejoué chaque semaine avec les mêmes réglages, révèle un changement silencieux par une dérive des réponses, du style, de la longueur ou du temps de traitement. C’est aussi le meilleur argument à présenter au fournisseur.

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

[^black-october]: Cloud Security Alliance, [note sur les incidents de Fireworks AI](https://labs.cloudsecurityalliance.org/research/csa-research-note-fireworks-ai-inference-provider-breach-202/), novembre 2026, qui reprend le décompte de Wiz.
[^uber]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/uber-notifies-drivers-of-data-breach-affecting-nearly-150-000-people/), novembre 2026.
[^opencode]: [Clubic](https://www.clubic.com/actualite-634780-opencode-pirate-des-cles-api-exposees-et-des-utilisateurs-factures-a-leur-insu.html), octobre 2026.
[^mistral-vibe]: [ActuIA](https://www.actuia.com/actualite/mistral-ai-previent-des-utilisateurs-de-vibe-dune-intrusion-survenue-debut-novembre/), décembre 2026.
[^skills-malv]: [*“Do Not Mention This to the User”: Detecting and Understanding Malicious Agent Skills in the Wild*](https://arxiv.org/abs/2602.06547), 2026.
[^mops]: [Clubic](https://www.clubic.com/actualite-641776-de-faux-plugins-pour-claude-code-volent-des-mots-de-passe.html), d’après la société AIR, novembre 2026.
[^faux-correctifs]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/), décembre 2026.
[^skill-inject]: [*Skill-Inject*](https://arxiv.org/abs/2602.20156), 2026 (prépublication).
[^mlbom]: CycloneDX, [*Machine Learning Bill of Materials*](https://cyclonedx.org/capabilities/mlbom/).
[^model-signing]: OpenSSF et Sigstore, [*Model Signing*](https://github.com/sigstore/model-transparency).
[^flashprove]: [Clubic](https://www.clubic.com/actualite-637522-anthropic-developpe-un-systeme-pour-prouver-l-identite-des-modeles-d-ia.html), novembre 2026.
