---
title: "Cryptanalyse par l'IA : la NSA, les laboratoires et le retour des « crypto wars »"
date: 2026-12-06
kind: dossier
slug: "cryptanalyse-par-l-ia-la-nsa-les-laboratoires-et-le-retour-des-crypto-wars"
themes:
  - cyber
  - ia
  - geo-ie
rubriques:
  - ia-gouvernance
  - ia-risques-surete
  - geo-souverainete
tags:
  - cryptographie
  - cryptanalyse
  - NSA
  - cryptographie post-quantique
  - IA de frontière
  - Anthropic
  - OpenAI
  - régulation de la recherche
  - crypto wars
---

# Cryptanalyse par l'IA : la NSA, les laboratoires et le retour des « crypto wars »

Date de rédaction : 2026-12-06

## Sources de synthèse

- **[A1]** [Europol et UC3M : données chiffrées captées aujourd'hui, risque de déchiffrement demain](../analyses/europol-et-uc3m-donnees-chiffrees-captees-aujourd-hui-risque-de-dechiffrement-demain.md)
- **[A2]** [Europol : cryptomonnaies face au quantique, signatures exposées et migration à organiser](../analyses/europol-cryptomonnaies-face-au-quantique-signatures-exposees-et-migration-a-organiser.md)
- **[A3]** [OpenAI : verrouiller le raisonnement des modèles contre la distillation adverse](../analyses/openai-verrouiller-le-raisonnement-des-modeles-contre-la-distillation-adverse.md)
- **[A4]** [FBI : ARTEX, l'outil de pentest autonome devenu arme d'intrusion à la vitesse machine](../analyses/fbi-artex-l-outil-de-pentest-autonome-devenu-arme-d-intrusion-a-la-vitesse-machine.md)

Le dossier part de quatre articles de presse du 6 décembre 2026 (l'exclusivité de Reuters et ses reprises par Bloomberg, Investing.com et Unite.AI), qu'il recoupe avec les textes officiels américains et européens, les déclarations des entreprises, la presse spécialisée et l'histoire des relations entre la NSA et la recherche cryptographique. Les quatre analyses internes éclairent la migration post-quantique, le risque de déchiffrement différé et la diffusion des capacités offensives de l'IA.

## Sujet et périmètre

En une semaine, du 2 au 6 décembre 2026, trois événements se sont enchaînés. Le gouvernement américain a annoncé que des entreprises d'IA lui avaient signalé des découvertes affaiblissant « une partie de la cryptographie actuellement utilisée ». OpenAI et Anthropic ont confirmé que leurs modèles non publiés en étaient à l'origine. Puis Reuters a révélé que la NSA envisageait des restrictions sans équivalent depuis les années 1990 sur la recherche cryptographique menée avec l'IA. Le dossier cherche à répondre à quatre questions : **que sait-on réellement de ces découvertes, que veut la NSA, quels précédents éclairent la situation, et que doivent faire les organisations ?**

Trois limites de méthode encadrent la lecture. Les projets de la NSA ne sont connus que par **deux sources anonymes** de Reuters, relayées ensuite ; ni la NSA ni les entreprises ne les ont confirmés. L'article de Reuters n'a pas pu être lu sur son site, mais dans sa reprise intégrale par Yahoo Actualités ; celui de Bloomberg n'était pas accessible, et ses éléments sont connus par Investing.com et Unite.AI, qui citent Reuters. Enfin, **aucun texte public ne nomme l'algorithme affaibli** : tout ce qui touche à la nature des découvertes relève de l'indice ou de l'inférence, et le dossier le signale à chaque fois.

## Résumé exécutif

Le 2 décembre 2026, la NSA, la CISA et le bureau du directeur national de la cybersécurité (ONCD) ont déclaré que des modèles d'IA « de frontière » d'entreprises américaines avaient produit des découvertes « qui affectent la sécurité d'une partie de la cryptographie actuellement utilisée », tout en estimant qu'elles ne présentaient pas de menace « immédiate et généralisée ». La NSA a demandé dans la foulée une transition « immédiate » vers la cryptographie post-quantique pour les systèmes de sécurité nationale, appuyée par neuf grandes entreprises. Le 5 décembre, OpenAI et Anthropic ont confirmé que leurs chercheurs avaient trouvé ces faiblesses en testant des modèles non publiés, que ces faiblesses « ont toujours existé » dans les mathématiques sous-jacentes, et qu'elles n'affectent pas les nouveaux standards post-quantiques du NIST. Aucun algorithme n'a été nommé.

Le 6 décembre, Reuters a révélé que la NSA envisageait trois mesures : exiger une **habilitation de sécurité** des personnes qui mènent, dans l'industrie de l'IA, des travaux cryptographiques sensibles ; **limiter la capacité des utilisateurs commerciaux** des modèles à trouver des faiblesses cryptographiques ; et obtenir un **droit de premier regard** sur toute découverte importante de cryptanalyse assistée par IA. Google, OpenAI et Anthropic auraient déjà suspendu ces recherches à la demande de l'agence, Anthropic dès octobre et Google en novembre. Reuters juge qu'une telle obligation serait la restriction la plus sévère sur la technologie cryptographique depuis l'échec des contrôles des années 1990.

La lecture croisée conduit à quatre conclusions. **D'abord, l'alerte est sérieuse mais sa portée est inconnue** : Mozilla dit comprendre qu'il s'agit d'une « avancée substantielle » en cryptanalyse classique d'au moins un système à clé publique largement déployé, à la portée d'États bien dotés, mais personne n'a publié de preuve. **Ensuite, l'histoire ne plaide pas pour la NSA** : de la lettre de 1977 contre la publication de travaux cryptographiques à l'affaire Bernstein, en passant par la puce Clipper, les tentatives de contrôler la recherche et la diffusion de la cryptographie ont échoué ou abîmé la confiance, et la porte dérobée présumée de Dual_EC_DRBG a rappelé que l'agence est à la fois bouclier et épée. **Troisièmement, la situation diffère du passé** : la capacité de découverte est désormais logée dans des modèles commerciaux, utilisables par des millions de clients, et des modèles étrangers les suivent à quelques mois. **Enfin, la conséquence pratique est claire, quelle que soit l'issue du débat** : la migration post-quantique, jusqu'ici justifiée par l'ordinateur quantique futur, devient urgente pour les secrets de longue durée, et la cryptographie classique perd son statut de socle stable.

## Chronologie

La séquence montre que l'alerte de décembre s'inscrit dans une accélération engagée depuis l'été.

- **22 juin 2026** — le président Trump signe le décret 14412, *Securing the Nation Against Advanced Cryptographic Attacks*, qui avance les échéances de migration post-quantique des systèmes fédéraux sensibles à fin 2030 pour l'établissement de clés et fin 2031 pour les signatures ([Maison-Blanche](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) ; [Cloudflare](https://blog.cloudflare.com/post-quantum-eo-2026), 23 juin 2026).
- **3 septembre 2026** — le groupe de travail cybersécurité du G7 et la CISA appellent à adopter dès maintenant la cryptographie post-quantique ([The Record](https://therecord.media/g7-urges-organizations-to-prepare-for-quantum-threats), 4 septembre 2026).
- **Octobre 2026** — aux Assises de la cybersécurité, Thales avertit qu'un algorithme post-quantique peut aussi tomber sous des attaques assistées par IA ([Next](https://next.ink/261215/en-cryptographie-post-quantique-nest-pas-post-ia/), 13 octobre 2026). Selon Reuters, la recherche cryptographique d'Anthropic est « en suspens » depuis ce mois-là.
- **27 octobre 2026** — le NIST publie la version définitive de son rapport IR 8547 sur la transition vers les standards post-quantiques ([NIST](https://csrc.nist.gov/pubs/ir/8547/final)).
- **Novembre 2026** — Google interrompt de fait ses travaux, selon Reuters.
- **Fin novembre 2026** — Anthropic publie quatre articles sur la cryptographie à base de réseaux euclidiens, découverts par un modèle interne et formalisés par des IA ([GitHub d'Anthropic](https://github.com/anthropics/formal-math/tree/main/lattices)).
- **1er-2 décembre 2026** — la NSA publie un avis pressant d'agir vers le post-quantique ; déclaration conjointe ONCD, NSA et CISA ([CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2 décembre 2026) ; déclaration de soutien de neuf entreprises ([Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), 2 décembre 2026) ; déclaration du directeur général du NCSC britannique ([NCSC](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography), 2 décembre 2026).
- **3 décembre 2026** — le bitcoin chute à son plus bas niveau depuis deux ans ; Mozilla accélère son calendrier post-quantique ; le BSI allemand appelle à une migration rapide ; le *New York Times* rapporte que la NSA a demandé à OpenAI et Anthropic de suspendre leurs recherches.
- **4 décembre 2026** — tribune de Shafi Goldwasser, lauréate du prix Turing, contre le ralentissement de la recherche ([Fortune](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)).
- **5 décembre 2026** — déclaration commune d'OpenAI et d'Anthropic ([Anthropic](https://www.anthropic.com/news/joint-statement-cryptography) ; [OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/)).
- **6 décembre 2026** — exclusivité de Reuters sur les restrictions envisagées par la NSA ([Reuters, reprise par Yahoo Actualités](https://www.yahoo.com/news/politics/articles/exclusive-us-nsa-weighing-restrictions-200234818.html)), reprise par [Bloomberg](https://www.bloomberg.com/news/articles/2026-12-06/nsa-mulls-curbs-on-ai-backed-cryptography-work-reuters-says), [Investing.com](https://www.investing.com/news/economy-news/us-nsa-weighs-sweeping-restrictions-on-aipowered-cryptography-research--reuters-5069744) et [Unite.AI](https://www.unite.ai/nsa-considers-security-clearances-for-sensitive-ai-cryptography-work/).

## Repères pour comprendre le dossier

L'affaire mêle trois domaines : la cryptographie, les capacités des modèles d'IA et les pouvoirs de l'État américain sur la recherche. Il faut distinguer deux familles de cryptographie. La **cryptographie symétrique** (AES, par exemple) chiffre les données avec une clé partagée ; elle n'est pas en cause publiquement. La **cryptographie à clé publique** (RSA, courbes elliptiques) permet d'échanger des clés et de signer sans secret préalable ; elle protège les connexions web, les certificats, les mises à jour logicielles et les cryptomonnaies. C'est elle que menacerait un ordinateur quantique, et c'est très probablement elle que visent les découvertes de décembre, sans que cela soit confirmé.

Il faut aussi distinguer deux types d'attaque. La **cryptanalyse quantique** suppose un ordinateur quantique puissant, qui n'existe pas encore ; la **cryptanalyse classique** trouve un raccourci mathématique exploitable avec des ordinateurs ordinaires. La seconde est immédiatement utilisable par qui la connaît, d'où l'inquiétude. Les définitions ci-dessous sont pédagogiques.

- **RSA** — système à clé publique fondé sur la difficulté de factoriser de grands nombres ; RSA-2048 désigne une clé de 2 048 bits.
- **Cryptographie sur courbes elliptiques (ECC)** — famille fondée sur le logarithme discret sur une courbe : ECDH pour l'échange de clés, ECDSA et EdDSA (Ed25519) pour les signatures ; P-256, P-384 et X25519 sont des courbes courantes.
- **Cryptographie post-quantique (PQC)** — algorithmes conçus pour résister aussi à un ordinateur quantique ; le NIST a publié en 2024 ses premiers standards, dont **ML-KEM** (échange de clés) et **ML-DSA** (signatures), fondés sur des problèmes de réseaux euclidiens.
- **Réseaux euclidiens, LWE, Module-LWE** — familles de problèmes mathématiques sur des grilles de points en grande dimension, réputés difficiles même pour un ordinateur quantique ; ils fondent ML-KEM et ML-DSA.
- **Mode hybride** — combinaison d'un algorithme classique et d'un algorithme post-quantique (par exemple X25519MLKEM768 dans TLS) : la connexion reste sûre tant que l'un des deux tient.
- **CNSA 2.0** — suite d'algorithmes imposée par la NSA aux systèmes de sécurité nationale américains, avec un calendrier de migration propre.
- **« Collecter maintenant, déchiffrer plus tard » (HNDL)** — stratégie qui consiste à enregistrer aujourd'hui des données chiffrées pour les lire après une percée cryptanalytique [A1].
- **Agilité cryptographique** — capacité à remplacer un algorithme sans perturber les systèmes ; le NCSC britannique en fait un pilier de la migration.
- **Habilitation de sécurité** — autorisation d'accès à des informations classifiées, délivrée par l'État après enquête ; elle suppose en principe la nationalité américaine.
- **Examen avant publication** — soumission d'un travail scientifique à une autorité avant diffusion ; la NSA l'a obtenu à titre volontaire pour la cryptographie en 1981.
- **Exportation réputée (*deemed export*)** — en droit américain, la communication d'une technologie contrôlée à un ressortissant étranger, même sur le territoire américain, vaut exportation et peut exiger une licence.
- **« SI » (*Super Intelligence*)** — terme employé par les textes officiels américains de décembre pour désigner l'IA ; certains médias le remplacent par « IA » dans leurs citations.

## 1. Ce que l'on sait des découvertes

### 1.1 Ce que disent les gouvernements

La déclaration conjointe du 2 décembre est brève et soigneusement pesée. Elle affirme que la dernière génération de modèles « de frontière » développés par des entreprises américaines a démontré la capacité de résoudre certains des problèmes mathématiques « les plus complexes et jusqu'ici non résolus », que ces entreprises « ont récemment divulgué des découvertes qui affectent la sécurité d'une partie de la cryptographie actuellement utilisée », et que, selon l'évaluation menée avec elles, ces avancées « ne présentent pas de menace immédiate et généralisée » ([CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2 décembre 2026). Elle ne nomme ni entreprise, ni algorithme, ni découverte.

La NSA l'a accompagnée d'un avis destiné aux propriétaires, exploitants et fournisseurs des systèmes de sécurité nationale, qui demande d'accélérer « immédiatement » la transition : inventaire cryptographique, modernisation de TLS, autorités de certification et racines de confiance post-quantiques, remplacement des certificats et de la signature de code, mise à niveau des logiciels et micrologiciels, et isolement des systèmes impossibles à mettre à niveau ([ClearanceJobs](https://news.clearancejobs.com/2026/12/04/nsa-says-frontier-ai-advances-are-accelerating-the-push-to-post-quantum-cryptography/), 4 décembre 2026). Selon l'analyse qu'en fait Sophos, l'avis range hors des suites de la NSA DSA, EdDSA (dont Ed25519), « certains algorithmes à courbes elliptiques », des groupes Diffie-Hellman obsolètes et la cryptographie à couplages, tout en conservant RSA-3072, avec une tolérance pour RSA-2048 ; Sophos précise que cette liste « n'établit pas » que ces algorithmes ont été cassés ([Sophos](https://www.sophos.com/en-us/blog/ai-and-cryptography-what-we-know-what-to-do), décembre 2026).

Les alliés ont réagi dans le même sens, sans en savoir davantage. Le NCSC britannique demande de suivre ses calendriers, en terminant les actions les plus prioritaires d'ici au 1er janvier 2031, et d'adopter une approche « mesurée » pour la plupart des organisations ([NCSC](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography), 2 décembre 2026). Le BSI allemand estime qu'il n'y a pas de menace immédiate et généralisée, mais qu'elle ne peut être « exclue de façon fiable dans un avenir prévisible », et que si l'IA progresse encore de façon significative, les calendriers fondés sur le seul risque quantique devront être « nettement raccourcis » ([BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html), 3 décembre 2026).

### 1.2 Ce que disent les entreprises

La déclaration commune d'OpenAI et d'Anthropic du 5 décembre apporte quatre précisions ([Anthropic](https://www.anthropic.com/news/joint-statement-cryptography), 5 décembre 2026) :

1. **L'origine** : des chercheurs des deux entreprises ont trouvé « séparément » des faiblesses dans une partie de la cryptographie qui protège Internet, en testant des modèles non publiés, et les ont signalées rapidement au gouvernement, avec lequel ils ont décidé de ce qui serait divulgué et quand.
2. **La nature** : les faiblesses « sont dans les mathématiques sous-jacentes et ont toujours existé » ; elles ne résultent pas d'un défaut d'implémentation.
3. **La portée** : elles n'affectent pas les standards post-quantiques du NIST, qui reposent sur des principes mathématiques différents, et ne constituent pas une menace immédiate pour le public ; elles sont sans rapport avec les articles récents d'Anthropic sur les réseaux euclidiens.
4. **Les mesures** : accès restreint aux résultats, sécurité renforcée autour des modèles les plus capables, non-publication des méthodes et des dates de découverte, garde-fous accrus pour empêcher les modèles commerciaux et internes d'aider à concevoir de nouvelles attaques, et migration des deux entreprises vers le post-quantique au premier semestre 2027.

Neuf entreprises (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI et Oracle) ont signé dès le 2 décembre une déclaration soutenant la migration vers les standards du NIST « dès que possible » ([Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), 2 décembre 2026).

### 1.3 Les indices sur la cible

Aucune source officielle ne nomme l'algorithme. Trois indices permettent cependant de circonscrire la cible, sous réserve :

- **Mozilla**, qui n'a pas été informée du détail, dit comprendre qu'il y a eu « une avancée substantielle en cryptanalyse classique d'au moins un système à clé publique largement déployé », et suppose qu'il pourrait désormais être « à la portée d'acteurs étatiques bien dotés ». En conséquence, Firefox conserve en priorité l'échange hybride X25519MLKEM768 mais **fait passer la courbe P-384 devant X25519 et P-256** lorsque l'hybride n'est pas disponible, et Mozilla étudie le passage de certains composants de P-256, Curve25519 ou RSA-2048 vers P-384 ou RSA-4096 ([Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/), 3 décembre 2026).
- **Le président de Cloudflare**, Matthew Prince, a conseillé sur X de supposer que « tout ce qui utilise RSA ou la cryptographie sur courbes elliptiques » pouvait être concerné ; une réponse, depuis supprimée, à une question sur RSA-2048 indiquait qu'il y avait « pire » ([TechCrunch](https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/), 5 décembre 2026).
- **L'avis de la NSA** exclut de ses suites plusieurs schémas à courbes elliptiques et EdDSA, tout en conservant RSA-3072 (voir 1.1).

*Synthèse du dossier :* ces indices convergent vers la cryptographie à clé publique classique, et plus probablement vers une partie des courbes elliptiques et des tailles de clés courantes, mais rien ne permet de dire laquelle, ni si l'avancée rend une attaque pratique ou seulement moins coûteuse. Les rumeurs d'un « cassage de RSA-2048 » ne sont étayées par aucune source vérifiable ([Cybersecurity Dive](https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/), 3 décembre 2026).

### 1.4 Les articles d'Anthropic sur les réseaux euclidiens

L'affaire a été compliquée par une publication distincte. Fin novembre, Anthropic a mis en ligne quatre articles sur les réseaux euclidiens, avec leur formalisation en Lean 4, présentés comme découverts par un modèle de recherche interne et formalisés par des IA. Le premier décrit un algorithme quantique qui résoudrait une version de Module-LWE, la famille de problèmes qui fonde ML-KEM et ML-DSA, en temps quasi polynomial dans certaines conditions. Anthropic précise que les résultats sont **asymptotiques** et que les algorithmes **ne sont pas praticables** pour les paramètres de ML-KEM et ML-DSA ([GitHub d'Anthropic](https://github.com/anthropics/formal-math/tree/main/lattices)).

Ces travaux ont été rapprochés de l'alerte gouvernementale, notamment par le chercheur Nicholas Weaver ([Cybersecurity Dive](https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/), 3 décembre 2026), avant que la déclaration commune ne les dise « sans rapport ». *Synthèse du dossier :* ils comptent néanmoins pour deux raisons. Ils montrent qu'un modèle d'IA produit des résultats de recherche fondamentale sur la cryptographie, jusqu'à leur preuve formelle. Et ils touchent la famille mathématique sur laquelle repose toute la migration post-quantique : même sans effet pratique, ils rappellent que la sécurité de ces standards est une hypothèse, pas un théorème.

### 1.5 Établi, probable, non établi

| Affirmation | Statut | Source |
| --- | --- | --- |
| Des modèles d'IA américains ont découvert des faiblesses dans une partie de la cryptographie en usage | **Établi** par les gouvernements et les deux entreprises | [CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) ; [Anthropic](https://www.anthropic.com/news/joint-statement-cryptography) |
| Pas de menace immédiate et généralisée | **Évaluation officielle**, non vérifiable de l'extérieur | Mêmes sources ; [BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) |
| Les standards post-quantiques du NIST ne sont pas touchés | **Affirmé** par OpenAI et Anthropic | [Anthropic](https://www.anthropic.com/news/joint-statement-cryptography) |
| La cible est la cryptographie à clé publique classique | **Probable** (Mozilla, avis de la NSA, Cloudflare) | [Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) ; [Sophos](https://www.sophos.com/en-us/blog/ai-and-cryptography-what-we-know-what-to-do) |
| RSA-2048 est cassé | **Non établi** ; aucune source vérifiable | [Cybersecurity Dive](https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/) |
| Les articles d'Anthropic sur les réseaux sont liés à l'alerte | **Démenti** par les entreprises ; résultats asymptotiques non praticables | [GitHub d'Anthropic](https://github.com/anthropics/formal-math/tree/main/lattices) |
| Google, OpenAI et Anthropic ont suspendu leurs recherches à la demande de la NSA | **Rapporté** par Reuters et le *New York Times*, non confirmé par les intéressés | [Reuters via Yahoo](https://www.yahoo.com/news/politics/articles/exclusive-us-nsa-weighing-restrictions-200234818.html) |
| La NSA envisage habilitations, limitation des usages commerciaux et droit de premier regard | **Rapporté** par deux sources anonymes ; forme juridique inconnue | Même source |

## 2. Ce que la NSA envisagerait

### 2.1 Trois mesures

Selon les deux sources de Reuters, la NSA envisage des restrictions « de grande ampleur » sur la recherche cryptographique menée avec l'IA par les entreprises du secteur ([Reuters via Yahoo](https://www.yahoo.com/news/politics/articles/exclusive-us-nsa-weighing-restrictions-200234818.html), 6 décembre 2026) :

1. **Des habilitations de sécurité** délivrées par le gouvernement pour les personnes de l'industrie de l'IA qui mènent des travaux cryptographiques sensibles.
2. **Des mesures pour limiter la capacité des utilisateurs commerciaux** de l'IA à découvrir des faiblesses dans les algorithmes cryptographiques, autrement dit des garde-fous imposés aux modèles vendus au public.
3. **Un droit de premier regard** de la NSA sur toute découverte significative de cryptanalyse assistée par IA.

L'agence a communiqué ces projets aux entreprises. Reuters n'a pu établir ni s'il s'agirait d'obligations formelles, ni comment elles seraient imposées, ni quelle administration les ferait respecter, ni leur champ d'application ; elle ignore aussi comment une obligation d'habilitation serait mise en œuvre. Le département du Commerce, historiquement chargé de contrôler la diffusion des technologies et de la cryptographie américaines, n'a pas répondu, pas plus que la NSA, Google, OpenAI et Anthropic.

### 2.2 Les pauses déjà en place

Les mesures envisagées prolongent une pratique déjà engagée. Selon Reuters, Google, OpenAI et Anthropic ont suspendu à la demande de la NSA leurs recherches cryptographiques assistées par IA : Google les a de fait arrêtées en novembre, Anthropic les a mises « en suspens » depuis octobre, au prix de « près de deux mois » de recherche selon une source. Le *New York Times* avait rapporté le 3 décembre que la NSA avait demandé à OpenAI et Anthropic de suspendre leurs travaux avant de « franchir une ligne » irréversible, et de les réserver à l'avenir à de petites équipes coordonnées avec l'agence ; *The Information* avait indiqué qu'OpenAI avait demandé à ses chercheurs de cesser de s'attaquer à des problèmes algorithmiques susceptibles de casser la cryptographie (rapports relayés par Reuters et [Gizmodo](https://gizmodo.com/nsa-asks-ai-labs-to-please-stop-trying-to-break-cryptography-2000848817), 3 décembre 2026).

### 2.3 Les conséquences pour les chercheurs étrangers

L'aspect le plus lourd concerne les personnes. Une habilitation américaine suppose en principe la nationalité américaine. Selon une source de Reuters, des cryptographes non américains pourraient voir leurs propres travaux classifiés au point de ne plus pouvoir y accéder, et les entreprises américaines, qui emploient des experts du monde entier, devraient demander des dérogations ou réserver les recherches clés à leur personnel américain. La même source cite des estimations selon lesquelles les modèles chinois n'auraient que « 90 jours » de retard sur les modèles américains.

### 2.4 Quels outils juridiques ?

Reuters ne dit rien de la base juridique. *Synthèse du dossier :* plusieurs instruments existent, aucun ne correspond exactement au besoin.

- **Les contrats et accords volontaires** sont la voie la plus simple : la NSA travaille déjà avec ces entreprises, et les pauses actuelles semblent consenties. Ils ne lient pas les entreprises qui refusent, ni les chercheurs indépendants.
- **Le contrôle des exportations** (règlement EAR du département du Commerce, catégorie 5 partie 2 pour la cryptographie) peut viser des technologies et, par la règle de l'« exportation réputée », leur communication à des étrangers aux États-Unis. Il s'applique mal aux mathématiques publiées, que la jurisprudence Bernstein protège au titre de la liberté d'expression (partie 3).
- **L'*Invention Secrecy Act* de 1951** permet d'imposer le secret sur une demande de brevet jugée sensible ; il ne vise que les inventions déposées.
- **La classification** ne s'applique qu'aux informations détenues ou produites pour le gouvernement ; hors du nucléaire, le droit américain ne connaît pas d'informations « nées secrètes » dans le secteur privé.
- **Les obligations imposées aux fournisseurs de modèles** (limiter ce que les clients peuvent faire) n'ont pas de base légale générale identifiée ; elles passeraient par des engagements, des conditions d'accès aux marchés publics ou une loi nouvelle.

## 3. Le précédent des « crypto wars »

Reuters et Unite.AI rapprochent le projet de la NSA des années 1990. L'histoire est plus longue, et elle éclaire chacune des mesures envisagées.

### 3.1 Des années 1970 à 1981 : contrôler la publication

La cryptographie moderne est née dans les universités au milieu des années 1970, avec le chiffrement à clé publique de Diffie et Hellman (1976) puis RSA (1977), au moment où la NSA détenait de fait un monopole sur le domaine. En 1977, une lettre d'un employé de la NSA à l'IEEE mit en garde contre la publication de travaux cryptographiques au regard des règles d'exportation ; une commission du Sénat conclut plus tard qu'il s'agissait d'une initiative personnelle. En 1978, un **ordre de secret** fondé sur l'*Invention Secrecy Act* frappa une demande de brevet de George Davida, de l'université du Wisconsin, avant d'être levé après protestations. En 1980, le directeur de la NSA, l'amiral Bobby Inman, intervint auprès de la National Science Foundation à propos de projets de recherche de Leonard Adleman et Ronald Rivest ([National Research Council, « Cryptography's Role in Securing the Information Society »](https://uwnxt.nationalacademies.org/read/5131/chapter/19), 1996 ; [*Christian Science Monitor*](https://www.csmonitor.com/1981/0624/062435.html), 24 juin 1981).

Le compromis vint d'un groupe d'étude de l'American Council on Education, qui recommanda en 1981 un **examen volontaire avant publication** : les chercheurs pouvaient soumettre leurs articles à la NSA, qui pouvait demander des retraits sans pouvoir les imposer. *Synthèse du dossier :* le « droit de premier regard » envisagé en 2026 ressemble beaucoup à ce dispositif, mais avec une différence décisive : il viserait des entreprises qui disposent elles-mêmes de la capacité de découverte, et non des universitaires isolés.

### 3.2 Les années 1990 : contrôler l'exportation et l'usage

Jusqu'en 1996, la cryptographie forte était classée comme munition sous le régime ITAR : l'exporter, y compris sous forme de logiciel, exigeait une licence, et les versions internationales des navigateurs étaient bridées à des clés de 40 bits. En 1993, l'administration Clinton proposa la **puce Clipper**, qui chiffrait les communications en confiant une copie des clés à l'État ; une faille publiée en 1994 et l'opposition des industriels et des défenseurs des libertés la firent abandonner. Le mathématicien Daniel Bernstein contesta l'obligation de licence pour publier son code ; en 1999, une cour d'appel fédérale jugea que le code source relevait de la liberté d'expression ([EFF — *Bernstein v. US Department of Justice*](https://www.eff.org/cases/bernstein-v-us-dept-justice)). Le contrôle fut transféré au département du Commerce en 1996, puis largement assoupli en 2000. C'est cet échec que Reuters invoque : une obligation d'habilitation serait la restriction la plus sévère depuis lors.

### 3.3 2013 : l'épée et le bouclier

En 2013, les documents d'Edward Snowden révélèrent que la NSA avait poussé un générateur de nombres aléatoires, Dual_EC_DRBG, dans les standards du NIST, avec une porte dérobée probable ; le NIST le retira en 2014 ([Wikipédia — Dual_EC_DRBG](https://en.wikipedia.org/wiki/Dual_EC_DRBG)). Cet épisode fonde la méfiance que résume Christopher Soghoian dans Reuters : avec la NSA, « on ne sait jamais si c'est l'épée ou le bouclier qui décide ». L'agence a une double mission, protéger les communications américaines et casser celles des adversaires ; une faiblesse découverte peut servir l'une ou l'autre.

### 3.4 Les leçons

*Synthèse du dossier :* trois leçons ressortent de cinquante ans de conflits. **Contrôler les mathématiques a toujours échoué** : les idées publiées ou redécouvertes à l'étranger rendaient les restrictions inefficaces et pénalisaient surtout l'industrie américaine. **La coopération volontaire a mieux fonctionné que la contrainte** : l'examen de 1981 a duré parce qu'il ne liait personne. **La confiance est la ressource rare** : chaque épisode où l'agence a semblé privilégier l'attaque sur la défense a durablement affaibli sa crédibilité auprès des chercheurs et des industriels.

## 4. Pourquoi la situation diffère du passé

### 4.1 La découverte est devenue un produit

Dans les années 1980, contrôler la recherche cryptographique revenait à surveiller quelques dizaines de laboratoires. En 2026, la capacité de découverte est logée dans des **modèles commercialisés** : la déclaration du gouvernement souligne que les modèles de frontière résolvent des problèmes mathématiques jusqu'ici ouverts, et les entreprises disent tester les capacités cryptographiques de leurs modèles avant publication. D'où la deuxième mesure envisagée par la NSA : limiter ce que les **clients** peuvent obtenir. *Synthèse du dossier :* c'est une forme de régulation des capacités, plus proche des garde-fous biologiques que des anciens contrôles d'exportation.

### 4.2 Les garde-fous existent déjà, et ils fuient

Les analyses internes montrent les limites de cette approche. [A3](../analyses/openai-verrouiller-le-raisonnement-des-modeles-contre-la-distillation-adverse.md) décrit comment OpenAI protège le raisonnement de ses modèles contre la distillation, précisément parce que des capacités cyber peuvent être transférées à un modèle concurrent sans ses garde-fous ; l'entreprise relie ce combat à la sécurité nationale et au contrôle des exportations de puces. [A4](../analyses/fbi-artex-l-outil-de-pentest-autonome-devenu-arme-d-intrusion-a-la-vitesse-machine.md) montre que les attaquants qui utilisent le cadre ARTEX privilégient les modèles chinois, DeepSeek en tête, pour leur coût et l'absence de garde-fous visibles. *Synthèse du dossier, à partir de [A3] et [A4] :* une restriction des modèles américains peut retarder la diffusion d'une capacité cryptanalytique, mais ne l'empêche pas si des modèles étrangers ou distillés atteignent le même niveau, ce que suggèrent les « 90 jours » de retard cités par Reuters.

### 4.3 Le précédent de la sécurité des vulnérabilités

Les entreprises d'IA ont déjà dû gérer la découverte massive de failles par leurs modèles : en septembre 2026, le bilan de Claude Mythos, plus de 26 000 vulnérabilités logicielles repérées en cinq mois dont une faible part corrigée, posait déjà le problème de leur traitement ([Numerama](https://www.numerama.com/cyberguerre/2331613-le-raisonnement-des-ia-echappe-a-openai-hugging-face-nargue-les-pirates-claude-mythos-peine-a-convaincre-on-vous-raconte-la-semaine-cyberguerre.html), 13 septembre 2026). La cryptographie change d'échelle : une faiblesse mathématique ne se corrige pas par un correctif, elle impose de **remplacer l'algorithme partout**, ce qui prend des années. *Synthèse du dossier :* c'est la raison de fond des pauses et du droit de premier regard : gagner le temps de migrer avant que l'information ne circule.

### 4.4 L'arbitrage des vulnérabilités

Les États-Unis disposent d'un processus d'arbitrage des vulnérabilités (*Vulnerabilities Equities Process*), dont la charte a été rendue publique en 2017, qui décide si une faille découverte par l'État doit être signalée pour correction ou conservée pour le renseignement. Le « premier regard » de la NSA reviendrait à soumettre les découvertes cryptographiques privées à une logique comparable. *Synthèse du dossier :* sans règle publique sur la destination de ces découvertes, la crainte exprimée par Soghoian, celle d'une agence qui garderait une faiblesse pour espionner plutôt que de la faire corriger, reste entière.

## 5. Les positions en présence

- **La NSA et l'exécutif américain.** Leur position publique est celle de la prudence : pas de menace immédiate, mais migration urgente. Leur position non publique, selon Reuters, est celle du contrôle : pauses, habilitations, premier regard. L'agence ne s'est pas exprimée sur les projets rapportés.
- **OpenAI et Anthropic.** Elles ont coopéré (signalement, divulgation coordonnée, pauses, restrictions internes) tout en marquant leur désaccord sur le fond : « l'IA progresse vite, et les laboratoires américains ne sont pas les seuls », et ralentir la recherche légitime « n'empêchera pas les adversaires » de faire des découvertes similaires (déclaration du 5 décembre citée par Reuters).
- **Les cryptographes.** Shafi Goldwasser plaide pour davantage de cryptographie et pour l'usage de l'IA aux côtés des experts humains afin d'éprouver les systèmes, et juge que les avancées mathématiques ne peuvent être confinées à des frontières ou à quelques laboratoires ([Fortune](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/), 4 décembre 2026 ; tribune d'une cofondatrice d'une entreprise de chiffrement). Christopher Soghoian juge l'entreprise vouée à l'échec : « il n'y a aucun moyen de garder le monopole des mathématiques ». Reuters rapporte la frustration des chercheurs devant les pauses.
- **Les anciens responsables.** Rob Joyce, ancien directeur de la cybersécurité de la NSA, parle d'un « appel stratégique à l'action », pas d'une urgence tactique ; Chris Krebs, ancien directeur de la CISA, ne lit pas l'avis comme l'annonce d'un chiffrement cassé ; Steven Bellovin envisage que les agences anticipent des progrès significatifs sur la factorisation ou les courbes elliptiques ; Nicholas Weaver ne juge pas l'annonce nouvelle ([Cybersecurity Dive](https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/), 3 décembre 2026).
- **Les praticiens.** Sophos recommande de ne pas traiter les rumeurs des réseaux sociaux comme la confirmation d'une percée technique ([Sophos](https://www.sophos.com/en-us/blog/ai-and-cryptography-what-we-know-what-to-do)) ; Mozilla agit sur l'hypothèse d'une menace « immédiate mais étroite » contre des cibles de grande valeur ([Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)).

## 6. Les conséquences

### 6.1 Les marchés et les cryptomonnaies

L'annonce du 2 décembre a provoqué une chute du bitcoin, de l'ordre de 10 à 14 % selon les sources, jusqu'à son plus bas niveau depuis deux ans autour de 51 000 dollars le 3 décembre ([Motley Fool](https://www.fool.com/investing/2026/12/03/why-bitcoin-just-dropped-again/), 3 décembre 2026 ; [Hedgeweek](https://hedgeweek.com/news/bitcoin-plunges-14-as-us-security-warning-raises-encryption-fears)). Aucune autorité n'a pourtant mentionné le bitcoin. *Synthèse du dossier, à partir de [A2] :* la réaction est cohérente avec la vulnérabilité structurelle que décrivait Europol : les cryptomonnaies reposent sur des signatures à courbes elliptiques (ECDSA, Schnorr), et leur migration exige une coordination lente entre développeurs, mineurs, portefeuilles et détenteurs, qui doivent déplacer leurs fonds par des transactions réelles [A2](../analyses/europol-cryptomonnaies-face-au-quantique-signatures-exposees-et-migration-a-organiser.md). Une faiblesse classique, contrairement au risque quantique, ne laisserait pas d'années de préavis.

### 6.2 La migration post-quantique change de nature

Jusqu'ici, la migration post-quantique répondait à une menace future et datable à grands traits. Elle répond désormais à une **menace classique, inconnue et peut-être déjà exploitable** par certains États. Les calendriers en vigueur sont les suivants :

- **États-Unis, systèmes fédéraux** : le décret 14412 fixe le 31 décembre 2030 pour l'établissement de clés et le 31 décembre 2031 pour les signatures des systèmes sensibles, impose une nomenclature cryptographique et oblige les prestataires fédéraux à utiliser des modules conformes aux standards post-quantiques d'ici à fin 2030 ([Cloudflare](https://blog.cloudflare.com/post-quantum-eo-2026), 23 juin 2026). Les systèmes de sécurité nationale suivent le calendrier propre de la NSA (CNSA 2.0).
- **Royaume-Uni** : le NCSC fixe trois jalons : objectifs, inventaire et plan initial d'ici à 2028, migrations prioritaires d'ici à 2031, migration complète d'ici à 2035 ([NCSC — PQC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)).
- **Allemagne** : le BSI ne fixe pas de nouvelle date mais prévient que les calendriers devront être raccourcis si l'IA progresse encore ([BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)).
- **Industrie** : OpenAI et Anthropic visent le premier semestre 2027 ; Google et Cloudflare s'étaient fixé 2029 ; plus de deux tiers du trafic des navigateurs vers Cloudflare et 52 % des connexions TLS de Firefox sont déjà protégés par un échange de clés hybride ([Cloudflare](https://blog.cloudflare.com/post-quantum-eo-2026) ; [Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)).

*Synthèse du dossier, à partir de [A1] :* le risque de « collecter maintenant, déchiffrer plus tard » change d'horizon. Europol et l'université Carlos III le jugeaient crédible mais sans preuve d'exploitation systématique, et dépendant d'une future capacité de casser la protection [A1](../analyses/europol-et-uc3m-donnees-chiffrees-captees-aujourd-hui-risque-de-dechiffrement-demain.md). Si une avancée classique est à la portée d'États bien dotés, les échanges ECDH ou les clés RSA enregistrés aujourd'hui, voire ces dernières années, peuvent devenir lisibles bien avant l'ordinateur quantique. Le mode hybride, déjà largement déployé pour les échanges de clés, protège les connexions récentes ; les signatures et les certificats, beaucoup moins avancés, restent le maillon faible.

### 6.3 La recherche et la souveraineté

Si les restrictions étaient adoptées, la recherche cryptographique assistée par IA la plus avancée se ferait dans des équipes habilitées américaines, sous le regard de la NSA. *Synthèse du dossier :* pour les Européens, trois conséquences se dessinent. Les chercheurs non américains des laboratoires d'IA pourraient être exclus des travaux les plus sensibles. Les découvertes faites par des modèles américains pourraient être connues de la NSA avant les agences européennes, comme l'illustre le fait que Mozilla, le BSI ou le NCSC réagissent sans connaître la faiblesse. Et l'Europe, qui n'a pas de modèle de frontière comparable, dépendra de la bonne volonté américaine pour savoir quels algorithmes sont fragilisés.

## 7. Que faire

Quelle que soit l'issue du débat américain, les recommandations convergent. Elles s'adressent à toute organisation qui gère des secrets durables ou des infrastructures de confiance :

1. **Faire l'inventaire de sa cryptographie** : services exposés à Internet, identités, autorités de certification, VPN, signature de code, en priorité là où des données doivent rester confidentielles longtemps (Sophos, NSA, BSI).
2. **Généraliser TLS 1.3 avec échange de clés hybride post-quantique** (X25519MLKEM768) partout où c'est possible, et vérifier les configurations des fournisseurs cloud et des équipements.
3. **Prévoir une solution d'attente pour le reste** : préférer P-384 ou RSA-3072 et plus aux courbes et tailles de clés courantes là où l'hybride n'est pas disponible, à l'image de Mozilla, tout en sachant que ce n'est qu'une protection partielle face à une faiblesse inconnue.
4. **Préparer les signatures et les certificats post-quantiques**, plus lents à migrer, et suivre l'arrivée des autorités de certification et des certificats adaptés (Merkle Tree Certificates pour le web).
5. **Construire l'agilité cryptographique** : pouvoir changer d'algorithme sans refonte, comme le demande le NCSC.
6. **Réévaluer le risque sur les données déjà échangées** : les secrets de longue durée transmis avec un échange classique peuvent être exposés rétroactivement [A1].
7. **Ne pas céder à la panique** : aucune preuve publique ne montre une attaque pratique, et les autorités maintiennent leur évaluation d'une menace non immédiate ; les décisions doivent suivre les avis officiels, pas les rumeurs.

## Signaux à suivre

- **La forme juridique des mesures de la NSA** : accord volontaire, conditions contractuelles, règlement d'exportation ou loi nouvelle ; et l'administration chargée de les faire respecter.
- **La divulgation de la faiblesse** : date, algorithme, coût de l'attaque, et éventuelle redécouverte indépendante, notamment par des laboratoires non américains.
- **La réaction des chercheurs et des universités**, et l'apparition d'un équivalent moderne du dispositif volontaire de 1981.
- **Les garde-fous cryptographiques des modèles** commerciaux et leur contournement par des modèles ouverts ou distillés.
- **Les calendriers européens** : nouvelles positions de l'ANSSI, du BSI et de la Commission sur la migration post-quantique.
- **L'écosystème des cryptomonnaies** : propositions de migration des signatures et évolution de la confiance.

## Limites et questions ouvertes

1. **Des sources anonymes pour l'essentiel du projet de la NSA.** Les trois mesures et les pauses de Google, OpenAI et Anthropic ne reposent que sur deux sources de Reuters et sur des articles du *New York Times* et de *The Information* lus de seconde main. Aucune des parties n'a confirmé.
2. **Une découverte non décrite.** Sans algorithme nommé ni preuve publique, l'ampleur de la menace ne peut être évaluée de l'extérieur ; les indices de Mozilla et de la NSA restent des indices.
3. **Une évaluation officielle invérifiable.** L'absence de menace « immédiate et généralisée » est le jugement des agences et des entreprises concernées, qui ont aussi intérêt à éviter la panique.
4. **Une base juridique inconnue.** L'analyse des instruments possibles (partie 2.4) est une interprétation du dossier ; aucun texte n'a été publié.
5. **Des sources secondaires pour certains détails** : le contenu de l'avis de la NSA est connu par Sophos et ClearanceJobs, le site de la NSA étant inaccessible ; les chiffres de la chute du bitcoin varient selon les sources.
6. **Une question de fond non tranchée** : un État peut-il, et doit-il, contrôler une capacité de découverte mathématique logée dans des produits commerciaux et accessible à des concurrents étrangers ? Les précédents historiques suggèrent que non ; la vitesse des modèles d'IA suggère que le temps gagné peut compter.

## Pour aller plus loin

- [CISA — déclaration conjointe ONCD, NSA et CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) — le texte officiel du 2 décembre 2026.
- [Anthropic et OpenAI — déclaration commune sur les avancées en cryptographie](https://www.anthropic.com/news/joint-statement-cryptography) — la seule description par les entreprises de leurs découvertes et des mesures prises.
- [Mozilla — « Accelerating our post-quantum transition »](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) — le seul acteur à décrire concrètement ce qu'il change et pourquoi.
- [Sophos — « AI and cryptography: what we know, what we don't, and what to do next »](https://www.sophos.com/en-us/blog/ai-and-cryptography-what-we-know-what-to-do) — une mise au point prudente et des recommandations opérationnelles.
- [NCSC — calendrier de migration post-quantique](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) — le cadre européen le plus précis.
- [National Research Council — « Cryptography's Role in Securing the Information Society »](https://uwnxt.nationalacademies.org/read/5131/chapter/19) — l'histoire des conflits entre la NSA et la recherche cryptographique.

## Analyses internes utilisées et provenance

- **[A1]** [Europol et UC3M : données chiffrées captées aujourd'hui, risque de déchiffrement demain](../analyses/europol-et-uc3m-donnees-chiffrees-captees-aujourd-hui-risque-de-dechiffrement-demain.md) — mécanisme du déchiffrement différé selon les protocoles (TLS 1.2, TLS 1.3, SSH, OpenPGP) et absence de preuve d'exploitation systématique ; sert à mesurer ce qu'une avancée classique changerait.
- **[A2]** [Europol : cryptomonnaies face au quantique, signatures exposées et migration à organiser](../analyses/europol-cryptomonnaies-face-au-quantique-signatures-exposees-et-migration-a-organiser.md) — exposition des signatures des cryptomonnaies et lenteur de leur migration ; éclaire la réaction du bitcoin.
- **[A3]** [OpenAI : verrouiller le raisonnement des modèles contre la distillation adverse](../analyses/openai-verrouiller-le-raisonnement-des-modeles-contre-la-distillation-adverse.md) — transfert de capacités cyber par distillation, garde-fous des laboratoires et cadrage de sécurité nationale.
- **[A4]** [FBI : ARTEX, l'outil de pentest autonome devenu arme d'intrusion à la vitesse machine](../analyses/fbi-artex-l-outil-de-pentest-autonome-devenu-arme-d-intrusion-a-la-vitesse-machine.md) — usage offensif de l'IA et préférence des attaquants pour des modèles étrangers sans garde-fous.
