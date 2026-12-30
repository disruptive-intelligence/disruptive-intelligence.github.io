---
title: 'Ch.1 — Intelligence artificielle : concepts fondamentaux'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie I — Fondations IA pour le professionnel cyber
  - index.md
---

## 1.1 Qu’est-ce que l’intelligence artificielle ?

L’intelligence artificielle désigne un ensemble de techniques permettant à des systèmes informatiques de reproduire — ou de simuler — des comportements associés à l’intelligence humaine : raisonnement, planification, apprentissage, perception, génération de contenu. Le terme est vaste et recouvre des réalités très différentes, du simple classifieur de spam au grand modèle de langage capable de rédiger un rapport ou de générer du code.

Pour le professionnel de la cybersécurité, la première chose à comprendre est que le mot « intelligence » est trompeur. Un LLM (*Large Language Model*) manipule des distributions statistiques. Il produit une suite de tokens, un par un, à partir de probabilités calculées par des milliards de paramètres ajustés à l’entraînement.

On ne peut donc lui supposer ni intention, ni compréhension au sens humain, ni respect fiable d’une règle écrite dans une consigne. La question de savoir si les grands modèles construisent une représentation interne du monde reste débattue par les chercheurs. Elle ne change rien à la conduite à tenir en sécurité.

Cela a des conséquences directes. Un modèle ne « sait » pas qu’il divulgue un secret : il produit une suite probable, qui peut très bien inclure un mot de passe vu à l’entraînement ou présent dans son contexte. On en tire une règle de conception qui reviendra tout au long du cours : une limite qui compte (droit d’accès, plafond, validation) se place dans le code et l’infrastructure, jamais dans la seule consigne donnée au modèle.

Le règlement européen sur l’intelligence artificielle (AI Act, entré en vigueur le 1er août 2024) définit un système d’IA comme un système basé sur une machine, conçu pour fonctionner avec des niveaux d’autonomie variables et qui peut, pour des objectifs explicites ou implicites, générer des sorties telles que des prédictions, des recommandations ou des décisions qui influencent des environnements physiques ou virtuels. Cette définition large englobe aussi bien le ML classique que l’IA générative.[^ai-act]

![Cercles emboîtés : l’intelligence artificielle contient le machine learning, qui contient le deep learning](../../../../assets/ia-et-securite-ia-ml-deep-learning.webp)

*Le deep learning est une branche du machine learning, lui-même une branche de l’IA. Image : Avimanyu786 et Tukijaaliwa, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AI-ML-DL.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 1.2 Apprentissage automatique (Machine Learning)

Le Machine Learning est la branche de l’IA où le système apprend à partir de données plutôt que d’être programmé par des règles explicites. On distingue trois paradigmes fondamentaux.

**L’apprentissage supervisé** reçoit des données étiquetées (exemples avec réponse attendue) et apprend à reproduire l’association entrée → sortie. C’est le paradigme dominant en production pour la classification (spam/non-spam, fraude/légitime, malware/bénin) et la régression (scoring de risque, estimation de coût). Le modèle est entraîné sur un jeu de données historiques puis évalué sur un jeu de test séparé. Sa performance dépend directement de la qualité, de la représentativité et de l’intégrité des données d’entraînement — ce qui en fait une cible directe pour les attaques de data poisoning (voir Ch.7).

**L’apprentissage non supervisé** travaille sur des données non étiquetées et cherche des structures cachées : clustering (regrouper des comportements similaires), détection d’anomalies (identifier les comportements déviants par rapport à un modèle de normalité), réduction de dimensionnalité. En cybersécurité, c’est le paradigme du UEBA (User and Entity Behavior Analytics) : on modélise le comportement « normal » d’un utilisateur ou d’une entité, puis on alerte quand un comportement sort significativement de cette normalité. La limite fondamentale est la définition de « normal » : un modèle entraîné sur des données déjà compromises intégrera le comportement de l’attaquant comme normal.

**L’apprentissage par renforcement** place un agent dans un environnement où il prend des actions et reçoit des récompenses ou des pénalités. Il apprend par essai-erreur à maximiser la récompense cumulée. Ce paradigme est moins courant en cybersécurité opérationnelle mais sous-tend l’alignement des LLMs via RLHF (Reinforcement Learning from Human Feedback) : des évaluateurs humains notent les réponses du modèle, et ces notes servent de signal de récompense pour ajuster le comportement du modèle. C’est l’un des principaux mécanismes par lesquels les fournisseurs de LLMs tentent de rendre leurs modèles plus sûrs — mais il est contournable par les techniques de jailbreak (voir Ch.5).

## 1.3 Deep Learning et réseaux de neurones

Le Deep Learning est un sous-ensemble du ML qui utilise des réseaux de neurones à multiples couches (d’où le « deep »). Chaque couche transforme les données d’entrée en représentations de plus en plus abstraites. Les architectures clés pour la sécurité sont les suivantes.

![Réseau de neurones à trois couches : entrée, couche cachée, sortie](../../../../assets/ia-et-securite-reseau-de-neurones.webp)

*Un petit réseau : chaque flèche porte un poids, ajusté pendant l’entraînement. Un LLM en compte des milliards. Image : Glosser.ca, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Colored_neural_network.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

Les **réseaux de neurones convolutifs (CNN)** excellent dans le traitement d’images et sont utilisés en cybersécurité pour l’analyse de malware (visualisation des binaires comme images, détection de patterns visuels dans le trafic réseau).

Les **réseaux récurrents (RNN/LSTM)** traitent des séquences temporelles et ont été utilisés pour la détection d’anomalies dans les logs et le trafic réseau avant d’être largement supplantés par les Transformers.

Les **Transformers** constituent l’architecture dominante depuis 2017.[^transformers] Leur mécanisme d’attention permet de traiter des séquences en parallèle et de capturer des dépendances à longue distance. Tous les LLMs modernes (GPT, Claude, Gemini, Mistral, Llama) sont des variantes de l’architecture Transformer. Le mécanisme d’attention est aussi ce qui rend les LLMs vulnérables à certaines attaques : comme le modèle pondère l’importance de chaque token dans le contexte, un attaquant peut placer des instructions malveillantes à des positions stratégiques pour maximiser leur influence sur la sortie.

## 1.4 Les grands modèles de langage (LLM)

Un LLM est un modèle de type Transformer pré-entraîné sur des quantités massives de texte (plus de 15 000 milliards de tokens pour Llama 3, par exemple[^llama3]). Il encode les patterns statistiques du langage dans ses paramètres (les « poids » du réseau). Plusieurs concepts sont essentiels pour le professionnel cybersécurité.

![Quatre étapes : pré-entraînement, réglage supervisé, modèle de récompense, apprentissage par renforcement](../../../../assets/ia-et-securite-nist-etapes-entrainement-llm.webp)

*De la prédiction de texte à l’assistant : pré-entraînement, réglage sur des exemples, modèle de récompense, puis renforcement. Chaque étape peut être visée par un empoisonnement (ch. 7). Figure : [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), figure 3 (recadrée).*

**Le token** est l’unité de base du traitement. Un token n’est pas un mot : c’est un fragment de texte (typiquement 3 à 4 caractères en anglais, parfois moins en français). « Cybersécurité » peut être décomposé en 3 ou 4 tokens. Les coûts d’utilisation, les limites de contexte et les métriques de performance se mesurent en tokens. Un prompt injection bien conçu exploite la tokenisation pour contourner les filtres (par exemple en encodant des instructions en base64 ou en utilisant des caractères Unicode spéciaux qui se tokenisent différemment).

**La fenêtre de contexte** est la quantité maximale de tokens que le modèle peut traiter en une seule fois (entrée et sortie). Fin 2026, elle va de quelques milliers de tokens pour les petits modèles locaux à un million et plus pour les modèles de pointe.

Tout ce qui s’y trouve influence la réponse : les instructions système, les documents RAG injectés, les résultats d’outils et les messages précédents. C’est précisément ce qui rend l’injection indirecte possible, puisqu’un document malveillant placé dans le contexte peut détourner le comportement du modèle.

Chez un agent, le contexte finit par se remplir et doit être résumé ou déchargé dans une mémoire externe. Ce moment est délicat : une consigne de sécurité peut disparaître au résumé, et une instruction piégée peut y survivre.

**La température** est un paramètre qui règle la part de hasard dans le choix du token suivant. Proche de 0, le modèle choisit presque toujours le token le plus probable. Les réponses se répètent mieux, sans garantie d’être identiques, car le calcul parallèle, le regroupement des requêtes ou une mise à jour du modèle suffisent à les faire varier. À température élevée (0,8 à 1), les réponses sont plus diverses.

Une idée fausse circule à ce sujet : une température basse ne supprime pas les hallucinations. Si l’erreur est la suite la plus probable, elle sera simplement répétée avec constance. En production, on préfère tout de même une valeur basse, pour la reproductibilité. Plusieurs modèles de raisonnement ne permettent d’ailleurs pas de régler ce paramètre.

**Le modèle de raisonnement** est entraîné, en grande partie par renforcement, à produire des étapes intermédiaires avant de répondre : décomposer, essayer, vérifier, revenir en arrière.[^r1]

Ce travail intermédiaire lui permet de tenir des tâches longues à plusieurs étapes. C’est ce qui rend possibles les agents de code, et aussi les agents offensifs : le C4 le cite comme premier composant des environnements agentiques offensifs (ch. 16). Il a un coût, puisque les tokens de raisonnement sont facturés. Une entrée qui provoque une boucle de réflexion coûte cher et peut saturer le service (ch. 10).

Il a aussi une limite, qui intéresse directement l’auditeur : le raisonnement affiché n’est pas un compte rendu fidèle de ce qui a déterminé la réponse. Des chercheurs d’Anthropic ont montré que les modèles taisent souvent l’indice qu’ils ont réellement utilisé.[^cot-fidele] La trace aide à enquêter ; elle ne prouve pas l’intention.

**L’hallucination** est la production par le modèle de contenu factuellement faux mais formulé avec assurance. Le modèle ne « ment » pas — il produit la suite la plus probable selon ses paramètres, même quand ses paramètres ne contiennent pas l’information correcte. En contexte de sécurité, une hallucination peut être dangereuse : un agent qui affirme avoir corrigé une faille sans l’avoir fait, un assistant RAG juridique qui invente une jurisprudence, un outil de tri d’alertes qui corrèle avec un IOC inexistant. C’est l’une des raisons pour lesquelles la vérification humaine reste indispensable.

**La mémorisation (memorization)** est un phénomène où le modèle a retenu et peut régurgiter des fragments exacts de ses données d’entraînement. Ce n’est pas du « stockage » au sens classique — les données ne sont pas dans une base interrogeable — mais les poids du réseau encodent suffisamment d’information pour reconstruire certains passages textuels. Des chercheurs ont démontré que des modèles comme GPT-2, puis ChatGPT, pouvaient restituer des adresses email, des numéros de téléphone et des fragments de code source issus de leurs données d’entraînement. C’est un risque majeur pour la confidentialité, en particulier dans le cas de modèles fine-tunés sur des données d’entreprise (voir Ch.6).

**Les guardrails** sont des mécanismes de sécurité intégrés au modèle ou ajoutés en surcouche pour filtrer les entrées et les sorties. Ils comprennent l’alignement via RLHF, les instructions système (system prompts), les filtres de contenu, et les classificateurs de sécurité. Ils constituent une défense nécessaire mais insuffisante — l’ensemble de la communauté de red teaming IA démontre régulièrement que les guardrails peuvent être contournés par des techniques de jailbreak sophistiquées (voir Ch.14).

**Le model collapse** désigne la dégradation de performance d’un modèle entraîné (ou fine-tuné) sur des données elles-mêmes générées par des modèles IA. À mesure que le web se remplit de contenu synthétique, les futurs modèles entraînés sur ces données risquent de perdre en diversité et en qualité. Ce phénomène est encore émergent mais constitue un facteur de risque à moyen terme pour la fiabilité des systèmes IA.

## 1.5 ML classique vs IA générative

deux mondes, deux profils de risque

En entreprise, les deux types de systèmes coexistent et continueront de coexister. Le ML classique (forêts aléatoires, gradient boosting, SVM, réseaux de neurones classiques) reste dominant pour les tâches de classification, de scoring et de détection d’anomalies. L’IA générative (LLMs, modèles de diffusion pour l’image) est utilisée pour la génération de contenu, l’analyse de texte, l’assistance, et de plus en plus comme couche d’orchestration via les agents.

Les profils de risque sont sensiblement différents. Le ML classique est vulnérable aux adversarial examples (perturbations calculées pour tromper le classifieur), au data poisoning (corruption des données d’entraînement), au model stealing (extraction des paramètres par interrogation répétée), et au concept drift (évolution naturelle des données qui dégrade la performance sans qu’on le détecte). L’IA générative hérite de ces risques mais y ajoute le prompt injection (direct et indirect), l’exfiltration de données via les réponses, les hallucinations, et l’excessive agency dans le cas des agents. Le Ch.7 détaille les attaques spécifiques au ML classique, souvent négligées dans les formations orientées LLM.

> **🔵 Fil rouge — Épisode 1**
> Karim reçoit la commande du COMEX de NovaSanté : « On veut de l’IA partout, les concurrents ont un chatbot pour leurs gestionnaires, un système anti-fraude, et un help desk automatisé — on veut la même chose en 12 mois. » Karim note immédiatement que les trois cas d’usage couvrent les deux mondes : le module anti-fraude repose sur du ML classique (gradient boosting pour le scoring de sinistres + enrichissement LLM pour l’analyse textuelle des déclarations), tandis que l’assistant RAG et l’agent help desk sont de l’IA générative pure. Deux profils de risque radicalement différents. Sa première action : refuser de traiter « l’IA » comme un bloc monolithique et exiger un threat model par cas d’usage.

[^ai-act]: [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R1689) sur l’intelligence artificielle, EUR-Lex.
[^transformers]: A. Vaswani et al., [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762), 2017.
[^llama3]: Meta, [*The Llama 3 Herd of Models*](https://arxiv.org/abs/2407.21783), 2024.
[^r1]: DeepSeek-AI, [*DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*](https://arxiv.org/abs/2501.12948), janvier 2025.
[^cot-fidele]: Y. Chen et al. (Anthropic), [*Reasoning Models Don’t Always Say What They Think*](https://arxiv.org/abs/2505.05410), 2025.

-----
