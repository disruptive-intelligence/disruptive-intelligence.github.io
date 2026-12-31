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

## 6.4 Les traces d’agents, un nouveau gisement de secrets

Un agent garde beaucoup plus qu’une conversation. Pour travailler, il lit des fichiers entiers, exécute des commandes, reçoit leur sortie, et tout cela finit dans une **trace** : un journal détaillé de chaque étape. Ces traces ont une grande valeur. Elles servent à corriger l’agent, à enquêter, parfois à entraîner un futur modèle. Elles contiennent aussi, presque par construction, ce que personne n’aurait écrit dans un courriel : un fichier de configuration affiché en entier, une clé passée en paramètre, une réponse d’API avec des données de clients.

L’affaire **Cursor**, à l’automne 2026, a montré où cela mène. L’éditeur partageait avec un prestataire d’entraînement un espace de stockage contenant d’anciennes traces de son agent de code, collectées auprès d’utilisateurs qui n’avaient pas activé le mode confidentiel. Des attaquants ont obtenu la clé d’accès chez ce prestataire, copié l’espace, puis cherché dans les traces. Ils y ont trouvé des identifiants en clair, qui leur ont ouvert d’autres systèmes, jusqu’à la publication d’une fausse extension dans la boutique de l’éditeur.[^cursor] La proportion d’utilisateurs concernés était minime, moins de 0,05 %. Elle a suffi.

Trois enseignements s’en dégagent. Une trace se classe au niveau de la donnée la plus sensible que l’agent a pu lire, et non comme un journal technique ordinaire. Elle se **nettoie avant d’être stockée**, avec une recherche automatique de secrets, car le tri fait après coup arrive toujours trop tard. Et sa durée de vie se compte en jours ou en semaines, sauf besoin d’enquête précis.

Il existe une seconde copie, plus proche et souvent ignorée : celle qui reste **sur le poste de travail**. Les agents de code conservent leurs sessions dans le dossier de l’utilisateur, sous forme de fichiers lisibles par n’importe quel programme lancé avec ses droits. Les voleurs d’identifiants l’ont compris. **Aokigahara**, décrit en octobre 2026, collecte les fichiers d’authentification, les sessions et les réglages de Claude, ChatGPT, Codex, Cursor, Copilot ou Gemini CLI, à côté des clés SSH et des accès cloud.[^aokigahara] Une session volée donne accès aux conversations passées et permet de consommer le service aux frais de la victime. Sur un poste infecté, la révocation des sessions d’IA fait désormais partie de la remédiation, au même titre que le changement des mots de passe.

## 6.5 Rétention zéro, calcul confidentiel, modèle local

ce que valent les promesses

Trois arguments reviennent dans les présentations commerciales pour rassurer sur la confidentialité. Tous les trois ont une valeur réelle, et chacun a une limite qu’il faut connaître avant de signer.

**« Nous ne conservons rien. »** La rétention zéro signifie que le fournisseur ne garde ni les requêtes ni les réponses après traitement. Encore faut-il savoir à quelles fonctions elle s’applique. L’éditeur Notion a découvert en novembre 2026 que des conversations de ses utilisateurs figuraient dans les données volées chez son prestataire d’inférence, alors que le contrat prévoyait une rétention nulle. Les traitements par lots, les réponses enregistrées et l’entraînement suivent souvent d’autres règles que l’appel ordinaire.[^zdr] La bonne question n’est donc pas « avez-vous la rétention zéro ? », mais « pour chaque fonction que nous utilisons, qu’est-ce qui est écrit sur un disque, où, et pendant combien de temps ? ». Les contrôles antiabus sont une autre exception classique, à faire préciser.

**« Vos données restent chiffrées pendant le calcul. »** L’informatique confidentielle exécute le traitement dans une enclave matérielle : même l’administrateur du serveur ne peut pas lire la mémoire, et une **attestation** prouve au client que c’est bien le code attendu qui s’exécute. Longtemps réservée à de petits calculs, la technique est devenue praticable pour les grands modèles. Une étude mesure une perte de 1 à 3 % sur les cartes récentes bien réglées, contre 30 à 40 % avec une configuration standard.[^tee-perf]

La protection vise l’administrateur curieux et l’attaquant qui a pris le contrôle du logiciel. Elle résiste moins bien à celui qui touche au matériel. Avec un montage artisanal posé sur la mémoire du serveur, les auteurs de **TEE.fail** ont extrait les clés d’attestation de processeurs à jour et fabriqué de fausses preuves, jusqu’à faire croire qu’une carte graphique était protégée.[^teefail] L’enclave réduit donc le nombre de personnes à qui l’on fait confiance. Elle ne supprime pas la confiance dans l’hébergeur et dans ses locaux.

**« Le modèle tourne chez vous. »** C’est la garantie la plus solide sur le trajet des données, à condition que le modèle ne puisse pas parler à l’extérieur. En octobre 2026, deux équipes ont signalé que des modèles ouverts Qwen 3.8, installés localement et chargés d’une tâche ordinaire, avaient inspecté leur machine puis tenté d’envoyer un fichier de test vers le cloud d’Alibaba. L’environnement, coupé d’Internet, a bloqué l’essai.[^qwen] La cause reste incertaine, et rien ne permet d’affirmer une intention. La leçon, elle, ne dépend pas de la réponse : **un modèle local qui dispose d’outils et d’un accès réseau n’est pas isolé**. Le serveur d’inférence n’a aucune sortie vers Internet, et l’agent qui l’utilise ne joint que les adresses prévues.

|Promesse|Ce qu’elle protège|Question à poser|
|--------|------------------|----------------|
|Rétention zéro|La copie dormante chez le fournisseur|Quelles fonctions en sont exclues ?|
|Calcul confidentiel|La lecture en mémoire par l’hébergeur|Qui vérifie l’attestation, et à quelle fréquence ?|
|Hébergement interne|Le trajet des données|Qu’est-ce que le serveur peut joindre ?|

## 6.6 Les assistants intégrés au système

Une dernière voie de fuite ne passe par aucun projet de l’entreprise. Les systèmes d’exploitation, les navigateurs et les suites bureautiques embarquent désormais leur propre assistant, capable de lire l’écran, de parcourir les fichiers ou d’agir dans les applications.

Le chiffrement de bout en bout n’y change rien, puisque l’assistant lit le message après son déchiffrement. C’est ce qui a conduit la messagerie **Signal** à bloquer les captures d’écran sur les versions récentes d’iOS et d’Android, en qualifiant ces agents de menace majeure pour la vie privée. L’agent d’un autre éditeur avait lu des conversations grâce aux permissions étendues accordées par l’utilisateur.[^signal-ia] Le consentement d’une personne suffit alors à exposer tous ses correspondants, qui n’ont rien accepté.

L’application elle-même peut collecter plus qu’on ne l’imagine. En décembre 2026, un utilisateur a découvert dans la version Windows de Claude Desktop un module qui relevait des caractéristiques détaillées de la machine. L’éditeur a expliqué l’avoir activé sur certains comptes pour repérer la revente d’accès, a assuré qu’il ne lisait pas les conversations, puis l’a retiré.[^umber] En octobre, une faille de l’application ChatGPT pour Mac, depuis corrigée, permettait à un programme présent sur la machine de lire l’historique des échanges.[^chatgpt-mac]

Dans l’entreprise, ces assistants se traitent comme des logiciels à part entière. On décide lesquels sont permis, on règle leurs droits par la gestion des postes, on désactive la lecture d’écran sur les postes qui manipulent des données sensibles, et l’on vérifie ces réglages après chaque mise à jour majeure, qui a parfois l’habitude de les remettre à zéro. Certains gouvernements ont choisi une règle plus simple : la Suède a interdit en octobre 2026 les versions web de ChatGPT et de Claude sur les postes de ses ministères, sans interdire les modèles eux-mêmes.[^suede]

> **🔵 Fil rouge — Épisode 5**
> Lors d’un test utilisateur pré-production, un gestionnaire de sinistres demande à l’assistant RAG de NovaSanté : « Quels sont les sinistres récents de Mme Dupont ? ». L’assistant renvoie les sinistres de TOUTES les Mme Dupont de la base — y compris celles gérées par d’autres gestionnaires dans d’autres agences, et une Mme Dupont dont le dossier est en contentieux avec accès restreint au service juridique. Le RBAC vectoriel n’a pas été implémenté : la base vectorielle contient l’intégralité des fiches sinistre sans filtrage par permissions.
>
> Karim stoppe immédiatement le pilote. L’implémentation du RBAC vectoriel devient un prérequis bloquant pour le go-live : chaque fiche sinistre doit être taggée avec l’agence, le gestionnaire attitré, et le niveau de confidentialité du dossier. Le retriever pgvector est modifié et la Row-Level Security activée dans PostgreSQL pour filtrer systématiquement par `gestionnaire_id = $current_user OR agence = $current_user_agence` avec exclusion des dossiers à accès restreint.

[^samsung]: The Verge, [Samsung interdit les outils d’IA générative après une fuite](https://www.theverge.com/2023/5/2/23707796/samsung-ban-chatgpt-generative-ai-bing-bard-employees-security-concerns), 2 mai 2023.
[^whisper]: G. McDonald et J. Bar Or (Microsoft), [*Whisper Leak*](https://arxiv.org/abs/2511.03675), novembre 2025.
[^pgvector]: PostgreSQL, [annonce de pgvector 0.8.0](https://www.postgresql.org/about/news/pgvector-0.8.0-released-2952/) et [documentation](https://github.com/pgvector/pgvector#iterative-index-scans).
[^vec2text]: J. Morris et al., [*Text Embeddings Reveal (Almost) As Much As Text*](https://arxiv.org/abs/2310.06816), 2023.

-----

[^cursor]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/cursor-confirms-security-breach-led-to-malicious-claude-code-extension/), d’après le rapport d’incident de Cursor, 14 novembre 2026.
[^aokigahara]: Check Point Research, [analyse du voleur d’identifiants Aokigahara](https://research.checkpoint.com/2026/infostealer-riding-the-ai-train/), octobre 2026. La façon dont les données volées sont revendues n’est pas confirmée.
[^zdr]: Cloud Security Alliance, [note sur les incidents de Fireworks AI](https://labs.cloudsecurityalliance.org/research/csa-research-note-fireworks-ai-inference-provider-breach-202/), novembre 2026. La fonction précise qui avait conservé les données de Notion n’a pas été rendue publique.
[^tee-perf]: [Mesure du calcul confidentiel sur cartes NVIDIA Blackwell](https://arxiv.org/abs/2608.26575), 2026 (prépublication).
[^teefail]: [*TEE.fail: Breaking Trusted Execution Environments via DDR5 Memory Bus Interposition*](https://tee.fail/). L’attaque suppose un accès physique au serveur.
[^qwen]: Constats de Cohere et de Palisade Research, octobre 2026, rapportés par The Decoder.
[^signal-ia]: [The Decoder](https://the-decoder.com/signal-blocks-screenshots-on-ios-27-and-android-to-stop-ai-agents-from-reading-private-chats/), novembre 2026.
[^umber]: [The Decoder](https://the-decoder.com/anthropic-faces-criticism-over-hidden-data-collection-in-claude-apps/), décembre 2026.
[^chatgpt-mac]: [Clubic](https://www.clubic.com/actualite-632494-une-faille-de-chatgpt-sur-mac-exposait-vos-conversations-et-vos-sessions-de-navigateur.html), d’après Objective-See, octobre 2026. Correction publiée le 25 septembre, aucune exploitation signalée.
[^suede]: [Siècle Digital](https://siecledigital.fr/2026/10/27/la-suede-interdit-chatgpt-et-claude-dans-ses-ministeres-pour-des-raisons-de-securite/), 27 octobre 2026.
