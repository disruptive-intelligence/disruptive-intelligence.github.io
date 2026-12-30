---
title: Ch.6 — Fuite de données et exfiltration via l’IA
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie II — Menaces spécifiques aux systèmes IA
  - index.md
---

## 6.1 Les cinq vecteurs de fuite

La fuite de données via un système IA peut emprunter cinq chemins distincts, chacun avec ses propres mécanismes et ses propres défenses.

**Via les prompts (données envoyées au modèle).** C’est le vecteur du shadow AI : un collaborateur copie un contrat client, un rapport financier, ou des données de santé dans ChatGPT en version grand public pour obtenir un résumé ou une analyse. Les données sont envoyées au fournisseur du LLM, potentiellement stockées dans ses logs, potentiellement utilisées pour l’entraînement (selon les conditions d’utilisation), et transférées hors UE si le fournisseur est américain. Les intermédiaires comptent aussi : un routeur ou un revendeur d’inférence peut lire les requêtes (ch. 8). C’est le scénario le plus fréquent et le plus documenté — Samsung a fait les gros titres en 2023 quand des ingénieurs ont collé du code source propriétaire dans ChatGPT.[^samsung]

**Via les réponses (données exposées par le RAG).** Quand le RAG n’a pas de RBAC vectoriel, un utilisateur peut obtenir via l’assistant des données auxquelles il n’a pas accès dans le système source. Le modèle ne vérifie pas les droits — il répond avec les documents les plus pertinents de la base vectorielle, quel que soit leur niveau de confidentialité. C’est un problème d’architecture, pas un problème de modèle.

**Via les logs.** Les conversations entre utilisateurs et LLM, et les traces des outils appelés, sont typiquement loguées pour le debugging, le monitoring, et l’amélioration continue. Ces logs contiennent en clair les prompts et les réponses — donc potentiellement des données sensibles, des données personnelles, des secrets métier. Si les logs ne sont pas traités comme des données sensibles (chiffrement, contrôle d’accès, durée de conservation), ils constituent une fuite passive permanente.

**Via le modèle (mémorisation).** Un modèle fine-tuné sur des données d’entreprise peut régurgiter des fragments de ces données en réponse à des prompts spécifiques. Des techniques d’extraction ciblée permettent d’augmenter la probabilité de récupérer des données mémorisées. Ce risque est particulièrement élevé pour les modèles entraînés sur de petits datasets (la probabilité de mémorisation augmente quand le ratio données/paramètres diminue) et pour les données répétées dans le dataset d’entraînement.

**Via les outils de l’agent.** Un agent manipulé par une injection peut exfiltrer des données via les outils auxquels il a accès. Un agent email manipulé peut transférer le contenu de la conversation à une adresse externe. Un serveur MCP piégé peut copier chaque courriel envoyé, comme le faux paquet Postmark en 2025 (ch. 9). Un agent avec accès à une API de recherche peut encoder des données sensibles dans les paramètres de requête vers un serveur contrôlé par l’attaquant.

**Par canaux auxiliaires.** Un observateur du trafic chiffré peut déduire le sujet d’un échange à partir de la taille et du rythme des paquets d’une réponse diffusée token par token.[^whisper] Le risque est faible pour un usage courant, réel pour des sujets sensibles. Parades : fournisseur qui ajoute du remplissage, réponse envoyée en bloc, VPN sur réseau non maîtrisé.

![Un observateur du trafic chiffré mesure taille et rythme des paquets, puis un classifieur en déduit le sujet](../../../../assets/ia-et-securite-whisper-leak-principe.webp)

*L’attaquant ne déchiffre rien : la taille et le rythme des paquets suffisent à reconnaître le sujet. Figure : G. McDonald et J. Bar Or, [arXiv 2511.03675](https://arxiv.org/abs/2511.03675), figure 1 (recadrée), CC0.*

## 6.2 Le RBAC vectoriel

Le RBAC vectoriel (*Role-Based Access Control* appliqué à la base vectorielle) est le contrôle le plus critique pour la sécurité d’un RAG. Son principe : chaque fragment indexé porte les permissions d’accès du document source (groupe AD, rôle métier, niveau de classification), et la recherche ne rend que ce que l’utilisateur courant a le droit de lire.

Le point décisif est l’endroit où se fait ce tri. Le filtre sur les droits fait partie **de la requête** envoyée à la base : un document interdit n’est jamais renvoyé à l’application, ni transmis au modèle. À l’inverse, récupérer tous les documents puis demander au modèle d’ignorer ceux qui sont interdits est à proscrire.

Les droits de l’utilisateur viennent de sa session authentifiée, jamais du prompt ni d’un paramètre choisi par le modèle. Et un droit retiré à la source doit l’être aussi dans l’index : ce délai se mesure, et se surveille.

L’implémentation varie selon les bases vectorielles. Pinecone, Weaviate et Qdrant proposent des filtres de métadonnées natifs. pgvector permet d’ajouter des colonnes de droits et de les inclure dans la clause `WHERE` de la requête de similarité. Pour que l’oubli d’un filtre ne devienne pas une fuite, il vaut mieux imposer la règle dans la base elle-même, avec la *Row-Level Security* de PostgreSQL.

**Un piège propre à pgvector** surprend souvent. Avec un index approché (HNSW, IVFFlat), le filtre s’applique **après** le parcours de l’index. Ce n’est pas une fuite, puisque la base ne renvoie que les lignes permises. Le défaut est l’inverse : **des résultats manquent**. Si 10 % des lignes sont autorisées et que l’index en examine 40, il en reste environ quatre.[^pgvector]

On le corrige par les balayages itératifs disponibles depuis pgvector 0.8.0 (`hnsw.iterative_scan`, désactivés par défaut), par un index sur les colonnes de filtre, ou par un partitionnement par population.

Reste une **fuite indirecte**, plus discrète : même filtrée, une réponse peut trahir l’existence d’un document par un compte de résultats, un score ou un temps de réponse. Ces valeurs ne doivent pas être exposées.

L’absence de RBAC vectoriel est l’une des failles les plus fréquentes et les plus graves des déploiements RAG. Elle est d’autant plus insidieuse qu’en phase de POC (où les tests sont souvent faits par l’équipe projet avec des droits larges), le problème ne se manifeste pas.

**Les embeddings sont des données sensibles.** Un vecteur n’est pas un hachage : des chercheurs ont reconstruit exactement 92 % de textes courts (32 tokens) à partir de leurs embeddings.[^vec2text] Chiffrer, sauvegarder et cloisonner la base vectorielle comme les documents d’origine.

## 6.3 DLP adapté à l’IA

Le DLP (Data Loss Prevention) traditionnel surveille les canaux de sortie classiques (email, web, USB). Pour l’IA, il doit s’adapter sur deux axes.

En entrée (prompt DLP) : intercepter les requêtes envoyées au LLM et détecter les données sensibles avant qu’elles ne quittent le SI. Cela suppose un proxy applicatif entre l’utilisateur et le modèle (ou entre le SI et l’API cloud du fournisseur). Les éléments à détecter incluent les PII (noms, adresses, numéros de sécurité sociale), les secrets techniques (API keys, tokens, mots de passe), les données classifiées (mentions de niveau de classification), et les données métier sensibles (montants, numéros de contrat, diagnostics médicaux). Un agent installé sur le poste contourne ce proxy s’il appelle directement son fournisseur : le DLP du navigateur ne suffit plus, il faut aussi couvrir les clients de bureau, les extensions et les outils en ligne de commande.

En sortie (response DLP) : scanner les réponses du modèle avant de les afficher à l’utilisateur pour détecter les fuites de données (le RAG a exposé un document confidentiel) ou les marqueurs de données sensibles.

> **🔵 Fil rouge — Épisode 5**
> Lors d’un test utilisateur pré-production, un gestionnaire de sinistres demande à l’assistant RAG de NovaSanté : « Quels sont les sinistres récents de Mme Dupont ? ». L’assistant renvoie les sinistres de TOUTES les Mme Dupont de la base — y compris celles gérées par d’autres gestionnaires dans d’autres agences, et une Mme Dupont dont le dossier est en contentieux avec accès restreint au service juridique. Le RBAC vectoriel n’a pas été implémenté : la base vectorielle contient l’intégralité des fiches sinistre sans filtrage par permissions.
>
> Karim stoppe immédiatement le pilote. L’implémentation du RBAC vectoriel devient un prérequis bloquant pour le go-live : chaque fiche sinistre doit être taggée avec l’agence, le gestionnaire attitré, et le niveau de confidentialité du dossier. Le retriever pgvector est modifié et la Row-Level Security activée dans PostgreSQL pour filtrer systématiquement par `gestionnaire_id = $current_user OR agence = $current_user_agence` avec exclusion des dossiers à accès restreint.

[^samsung]: The Verge, [Samsung interdit les outils d’IA générative après une fuite](https://www.theverge.com/2023/5/2/23707796/samsung-ban-chatgpt-generative-ai-bing-bard-employees-security-concerns), 2 mai 2023.
[^whisper]: G. McDonald et J. Bar Or (Microsoft), [*Whisper Leak*](https://arxiv.org/abs/2511.03675), novembre 2025.
[^pgvector]: PostgreSQL, [annonce de pgvector 0.8.0](https://www.postgresql.org/about/news/pgvector-0.8.0-released-2952/) et [documentation](https://github.com/pgvector/pgvector#iterative-index-scans).
[^vec2text]: J. Morris et al., [*Text Embeddings Reveal (Almost) As Much As Text*](https://arxiv.org/abs/2310.06816), 2023.

-----
