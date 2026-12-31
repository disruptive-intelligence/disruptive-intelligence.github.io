---
title: Partie 10 — Cloud, API, conteneurs et supply chain
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

## Chapitre 218 — Cloud security : principes

**Définition.** Ensemble des pratiques sécurisant les ressources et données hébergées dans le cloud (IaaS/PaaS/SaaS).

**Principe central : la responsabilité partagée.** Le fournisseur sécurise *l'infrastructure* (« sécurité *du* cloud ») ; le client sécurise *ses configurations, identités et données* (« sécurité *dans* le cloud »). La frontière varie selon le modèle (IaaS → plus de responsabilité client ; SaaS → moins). La majorité des incidents cloud viennent d'erreurs *côté client* (mauvaise configuration, identités, secrets).

Une location d'appartement illustre bien ce partage. Le propriétaire répond du toit et de la serrure de l'immeuble. Si vous laissez vos fenêtres ouvertes, il n'y peut rien. Écrivez cette répartition pour chacun de vos services, en une page : qui sauvegarde, qui corrige, qui surveille, qui prévient en cas d'incident ? Vous découvrirez presque toujours une ligne pour laquelle chacun pensait à l'autre. La sauvegarde des services en ligne est l'exemple le plus courant.

🧭 **Taxonomie** — Dans le cloud, la *mauvaise configuration* (chapitre 67) et l'*identité* (chapitre 57) remplacent souvent la vulnérabilité logicielle comme cause première.

⚠️ **Erreur fréquente** — Croire que « migrer dans le cloud » délègue toute la sécurité au fournisseur.

🎯 **À retenir** — Comprendre la responsabilité partagée est le préalable : le fournisseur sécurise le socle, vous restez responsable de vos configurations, identités et données.


## Chapitre 219 — IAM cloud

Gestion des identités et des droits dans le cloud — qui (utilisateur, service, rôle) peut faire quoi sur quelles ressources. L'IAM cloud est extrêmement granulaire et puissant ; mal maîtrisé, il crée des permissions excessives et des *chemins d'élévation* (un rôle pouvant en assumer un autre, plus privilégié).

Dans un centre de données, il fallait une clé pour entrer dans la salle. Dans le cloud, une ligne de configuration en tient lieu. Le nom d'un droit ne dit pas toujours son pouvoir : pouvoir « modifier une fonction » revient parfois à pouvoir tout faire, si cette fonction possède un rôle puissant. Regardez donc ce qu'une identité peut *devenir*, et pas seulement ce qu'elle peut faire aujourd'hui.

🔧 **Exemple** — Un rôle peu privilégié peut en assumer un autre plus puissant, ouvrant un chemin d'élévation non prévu.

**Où la ranger.** Identité / autorisation (cœur de la sécurité cloud). Formes rencontrées : permissions excessives, rôles assumables en chaîne, politiques trop larges, clés/identités de service surpuissantes.

**Conséquences possibles :** élévation de privilèges, accès étendu aux ressources/données, prise de contrôle du tenant.

**Signaux à surveiller :** analyse des politiques (permissions effectives), usage anormal de rôles, journaux cloud, surveillance.

🛡️ **Comment s'en protéger** — **Moindre privilège** strict, analyse des permissions effectives, suppression des chemins d'élévation, séparation, revue d'accès, journalisation, MFA.

⚠️ **Erreur fréquente** — Politiques permissives « pour que ça marche » (wildcards de permissions) jamais resserrées.

🎯 **À retenir** — L'IAM est le vrai périmètre du cloud : moindre privilège, analyse des permissions effectives et suppression des chemins d'élévation sont prioritaires.


## Chapitre 220 — Bucket public

Espace de stockage objet (bucket) exposé publiquement par mauvaise configuration. Un stockage destiné à être privé est rendu accessible à tous (lecture, voire écriture) par une configuration trop ouverte — cause récurrente de fuites massives.

Le fichier devait être partagé une heure avec un prestataire. L'accès public est resté ouvert trois ans. Aucun pirate n'est nécessaire ; un moteur spécialisé trouve l'espace, un curieux l'ouvre. Les fournisseurs bloquent désormais l'accès public par défaut, ce qui a beaucoup aidé. Les espaces anciens conservent cependant leur réglage d'origine, et c'est par eux qu'il faut commencer.

🔧 **Exemple** — Un espace de stockage contenant des données sensibles est accessible sans authentification à cause d'un réglage public.

**Où la ranger.** Mauvaise configuration (chapitre 67) / exposition de données. Formes rencontrées : lecture publique (fuite), écriture publique (altération/empoisonnement), permissions héritées trop larges.

**Conséquences possibles :** fuite massive de données, altération de contenus, atteinte réglementaire.

**Signaux à surveiller :** outils de posture cloud (CSPM), audit des configurations d'accès, surveillance des accès anonymes.

🛡️ **Comment s'en protéger** — **Blocage de l'accès public par défaut**, CSPM, chiffrement, moindre privilège, revue régulière, journalisation des accès.

⚠️ **Erreur fréquente** — Rendre un bucket public « temporairement » et l'oublier ; permissions héritées non vérifiées.

🎯 **À retenir** — Le bucket public est une cause classique de fuite : bloquer l'accès public par défaut et surveiller la posture (CSPM).


## Chapitre 221 — Secret exposé

Secret (mot de passe, jeton, certificat) rendu accessible dans un contexte cloud (configuration, stockage, variables, dépôt). Les secrets se retrouvent dans des fichiers de configuration, des images, des variables d'environnement, des dépôts — accessibles à qui ne devrait pas, offrant un accès direct.

Retirer le secret du fichier ne le rend pas secret à nouveau. Il a pu être copié, et l'historique du dépôt le conserve. On le considère donc comme perdu : on le révoque d'abord, on nettoie ensuite. L'ordre compte, car beaucoup d'équipes passent une matinée à réécrire l'historique pendant que la clé fonctionne encore.

🔧 **Exemple** — Un fichier de configuration exposé contient un secret donnant accès à un service cloud.

**Où la ranger.** Exposition de secrets (chapitre 77) en contexte cloud. Formes rencontrées : secrets dans le code/IaC, dans des images de conteneurs, dans des journaux, dans des buckets.

**Conséquences possibles :** accès direct aux services/données, élévation, mouvement latéral cloud.

**Signaux à surveiller :** secrets scanning, surveillance des dépôts/images/journaux, détection d'usage anormal de secrets.

🛡️ **Comment s'en protéger** — **Gestionnaire de secrets** dédié, interdiction des secrets en dur, scanning (pré-commit/CI), rotation/révocation rapide, moindre privilège.

⚠️ **Erreur fréquente** — Stocker des secrets dans le code/l'IaC ou les variables, au lieu d'un coffre dédié.

🎯 **À retenir** — Un secret exposé donne un accès immédiat : externaliser dans un coffre, scanner et faire tourner les secrets.


## Chapitre 222 — Clé API exposée

Cas particulier (et fréquent) de secret exposé : une clé d'API laissée accessible. Les clés d'API authentifient des appels ; exposées (dépôt public, application cliente, journaux), elles permettent d'utiliser le service au nom du propriétaire, parfois avec des droits étendus et sans limite.

Des robots surveillent en permanence les dépôts publics. Une clé publiée par erreur est souvent essayée dans les minutes qui suivent. Sa valeur dépend de ses droits : une clé qui ne peut que lire la météo n'intéresse personne, une clé d'administration peut servir à lancer des centaines de machines à vos frais. Fixez un budget d'alerte, car la facture est parfois le premier signal.

🔧 **Exemple** — Une clé d'API trouvée dans un dépôt public permet d'appeler le service associé.

**Où la ranger.** Exposition de secrets / accès aux services. Formes rencontrées : clés dans dépôts publics, dans applications mobiles/front, dans journaux, surprivilégiées.

**Conséquences possibles :** usage frauduleux (coûts), accès aux données, abus du service.

**Signaux à surveiller :** secrets scanning, surveillance d'usage anormal des clés, alertes des fournisseurs.

🛡️ **Comment s'en protéger** — Coffre à secrets, **portée minimale** des clés, rotation, restriction (par IP/domaine/usage), ne pas exposer de clés sensibles côté client, scanning.

⚠️ **Erreur fréquente** — Embarquer une clé puissante dans une application cliente (donc extractible).

🎯 **À retenir** — Une clé d'API exposée est exploitable immédiatement : portée minimale, rotation, restriction et scanning sont indispensables.


## Chapitre 223 — Metadata service abuse

Abus du *service de métadonnées* d'instance cloud pour récupérer des identifiants temporaires. Les instances exposent en interne un service fournissant configuration et crédentiels de rôle ; un accès indu (via SSRF ou compromission de l'instance) permet de récupérer ces identifiants et d'usurper le rôle.

Chaque machine virtuelle peut demander à une adresse interne : « Qui suis-je, et quels sont mes droits ? » La réponse contient un badge temporaire. Tout programme de la machine peut poser la question, y compris une page web détournée. La version renforcée exige un échange préalable qu'une simple redirection ne sait pas accomplir. Vérifiez qu'elle est *obligatoire*, et pas seulement disponible.

🔧 **Exemple** — Une faille permet d'interroger le point de métadonnées et d'obtenir les identifiants du rôle de l'instance.

**Où la ranger.** Credential access cloud (souvent via SSRF — chapitre 107). Formes rencontrées : via SSRF, via compromission d'instance, selon la version (renforcée ou non) du service.

**Conséquences possibles :** vol d'identifiants cloud, élévation, mouvement latéral, accès aux ressources.

**Signaux à surveiller :** accès anormaux au point de métadonnées, usage inattendu d'identifiants de rôle, journaux.

🛡️ **Comment s'en protéger** — **Version renforcée** du service de métadonnées, blocage de cet accès depuis les applications, moindre privilège des rôles d'instance, allowlist SSRF, surveillance.

⚠️ **Erreur fréquente** — Service de métadonnées en version permissive + rôles d'instance surprivilégiés.

🎯 **À retenir** — Le service de métadonnées peut livrer des identifiants : le durcir et appliquer le moindre privilège aux rôles d'instance.


## Chapitre 224 — Privilege escalation cloud

Élévation de privilèges au sein d'un environnement cloud, souvent via l'IAM. En exploitant des permissions mal configurées (créer/modifier des politiques, assumer des rôles, modifier des identités), un accès limité peut être transformé en accès étendu, voire administrateur du tenant.

Il est inutile de chercher une faille lorsqu'un droit permet de s'en accorder d'autres. L'opération passe par l'interface normale, signée du nom d'un compte valide. Le journal d'audit en garde une trace très claire. La création d'un utilisateur, d'une clé ou d'une politique par une identité qui ne le fait jamais figure donc parmi les premières alertes à mettre en place, avant toute analyse plus savante.

🔧 **Exemple** — Un droit de modification de politique permet de s'octroyer des permissions supplémentaires.

**Où la ranger.** Privilege Escalation cloud. Formes rencontrées : via chaînes de rôles, via droits de modification de politiques, via secrets/métadonnées, via services privilégiés.

**Conséquences possibles :** contrôle étendu du tenant, accès aux données, persistance.

**Signaux à surveiller :** modifications de politiques/rôles anormales, analyse des chemins d'élévation, journaux cloud, surveillance.

🛡️ **Comment s'en protéger** — Moindre privilège, suppression des permissions « dangereuses » de modification, analyse des chemins d'élévation, séparation, surveillance, MFA.

⚠️ **Erreur fréquente** — Accorder des droits de modification d'IAM sans en mesurer le potentiel d'auto-élévation.

🎯 **À retenir** — L'élévation cloud passe surtout par l'IAM : traquer et supprimer les chemins d'auto-élévation est la défense clé.


## Chapitre 225 — Lateral movement cloud

Déplacement entre ressources/comptes/services cloud après un accès initial. L'attaquant rebondit via identités (rôles assumables), relations de confiance entre comptes, services interconnectés, secrets et métadonnées, jusqu'aux ressources de valeur.

Le déplacement n'emprunte plus des câbles, mais des relations de confiance. Le compte de test fait confiance au compte de production ; l'outil de sauvegarde peut entrer partout ; le prestataire a gardé un accès. Dessinez ces relations sur une feuille. Elles sont souvent nées d'un besoin passager, et personne ne se souvient de les avoir acceptées.

🔧 **Exemple** — Des identifiants récupérés sur une ressource permettent d'accéder à d'autres services puis à un autre compte lié.

**Où la ranger.** Lateral Movement cloud. Formes rencontrées : via rôles/identités, via relations inter-comptes, via services partagés, via secrets récupérés.

**Conséquences possibles :** extension de la compromission, accès aux données, contrôle multi-comptes.

**Signaux à surveiller :** usage anormal d'identités/rôles, accès inter-services/comptes inhabituels, journaux cloud, surveillance.

🛡️ **Comment s'en protéger** — Moindre privilège, segmentation des comptes/ressources, maîtrise des relations de confiance, gestion des secrets, surveillance, détection comportementale.

⚠️ **Erreur fréquente** — Relations de confiance trop larges entre comptes/services, facilitant le rebond.

🎯 **À retenir** — Le lateral movement cloud suit les identités et relations de confiance : les minimiser et surveiller leur usage le freine.


## Chapitre 226 — API security : principes

**Définition.** Pratiques sécurisant les API (chapitre 45), socle des applications modernes et des microservices.

**Principe.** Les API exposent directement données et fonctions. Leurs failles dominantes ne sont pas l'injection classique mais l'**autorisation** (par objet et par fonction), l'**exposition excessive de données**, et l'**absence de limites**. L'OWASP API Security Top 10 (2023) structure ces risques.

Une API n'a pas d'écran, et cette absence trompe. L'interface de l'application cache un bouton aux utilisateurs ordinaires, et l'équipe en conclut que la fonction est protégée. Or l'attaquant ne regarde pas l'interface, il parle directement au service. Reprenez donc la documentation de vos API, ou à défaut leurs journaux, et demandez pour chaque opération : qui a le droit de l'appeler, sur quels objets, et combien de fois par minute ? Une case vide dans l'une de ces trois colonnes désigne déjà une faiblesse probable.

🧭 **Taxonomie** — Les chapitres 227–231 déclinent les principaux risques API ; BOLA/BFLA sont les équivalents API du Broken Access Control (Partie 6).

🎯 **À retenir** — La sécurité des API se joue surtout sur l'autorisation fine, la minimisation des données exposées et les limites de consommation.


## Chapitre 227 — BOLA (Broken Object Level Authorization)

Faille d'autorisation *au niveau objet* : accéder aux objets d'autrui faute de vérification de propriété (équivalent API de l'IDOR — chapitre 83). L'API identifie un objet par sa référence sans vérifier que l'appelant y a droit ; en changeant la référence, on accède à d'autres objets.

Le mot de passe est juste, le jeton est valide et la réponse est correcte. Seul le propriétaire de l'objet est différent. Comme aucune erreur n'apparaît, la surveillance doit compter autrement : combien d'objets différents ce compte a-t-il lus en une heure ? Un client consulte ses trois commandes. Celui qui en ouvre trois mille n'est pas un client pressé.

🔧 **Exemple** — Un endpoint renvoyant un objet par identifiant laisse accéder aux objets d'autres utilisateurs en variant l'identifiant.

**Où la ranger.** API Security Top 10 (risque n°1). Contrôle d'accès cassé. Formes rencontrées : en lecture/écriture/suppression, sur identifiants séquentiels ou non.

**Conséquences possibles :** fuite/altération massive de données, violation de confidentialité.

**Signaux à surveiller :** accès à des objets hors périmètre, énumération d'identifiants, schémas anormaux, journaux API.

🛡️ **Comment s'en protéger** — **Vérification de propriété/autorisation par objet** côté serveur, deny by default, références liées à la session, tests d'autorisation.

⚠️ **Erreur fréquente** — Se fier à l'imprévisibilité de l'identifiant plutôt qu'à un contrôle d'accès.

🎯 **À retenir** — BOLA est le risque API n°1 : toujours vérifier que l'appelant a le droit sur *cet objet*.


## Chapitre 228 — BFLA (Broken Function Level Authorization)

Faille d'autorisation *au niveau fonction* : accéder à des opérations (souvent privilégiées/administratives) sans en avoir le droit. Certaines fonctions (administration, actions sensibles) ne vérifient pas le rôle de l'appelant ; un utilisateur standard les invoque directement.

BOLA pose la question « cet objet est-il à vous ? », BFLA demande « avez-vous le droit de faire cela ? ». Les fonctions d'administration sont souvent faciles à deviner, car leur nom suit celui des autres. La documentation de l'application mobile les cite parfois. Le meilleur test rejoue chaque appel d'administration avec un compte ordinaire et exige un refus. Il s'automatise une fois et protège ensuite chaque nouvelle version.

🔧 **Exemple** — Un endpoint d'administration est appelable par un compte standard faute de contrôle de rôle.

**Où la ranger.** API Security Top 10. Contrôle d'accès cassé (équivalent de l'élévation verticale). Formes rencontrées : accès à des endpoints d'administration, à des méthodes non autorisées, à des actions privilégiées.

**Conséquences possibles :** élévation de privilèges, actions non autorisées, compromission.

**Signaux à surveiller :** appels à des fonctions privilégiées par des comptes non autorisés, journaux API, surveillance.

🛡️ **Comment s'en protéger** — **Contrôle d'autorisation par fonction** côté serveur, deny by default, séparation des rôles, tests d'autorisation, refus d'exposer des fonctions sans contrôle.

⚠️ **Erreur fréquente** — Protéger les fonctions d'administration uniquement en les « cachant » de l'interface, sans contrôle serveur.

🎯 **À retenir** — BFLA = fonctions privilégiées accessibles sans droit : vérifier le rôle pour *chaque* fonction, côté serveur.


## Chapitre 229 — Excessive data exposure

Une API renvoie *plus de données que nécessaire*, laissant au client le soin de filtrer (ce qui expose les champs sensibles). L'API renvoie des objets complets (incluant des champs sensibles) en comptant sur le client pour n'afficher que l'utile ; l'attaquant lit la réponse brute.

L'écran affiche le prénom. La réponse, elle, contient la date de naissance, l'adresse et une note interne. Personne ne l'a voulu : le développeur a renvoyé l'objet entier parce que c'était plus rapide. Ouvrez les outils du navigateur sur votre propre site et lisez les réponses brutes. Cet exercice de dix minutes réserve presque toujours une surprise.

🔧 **Exemple** — Une réponse destinée à afficher un nom renvoie aussi des champs sensibles non utilisés par l'interface.

**Où la ranger.** API Security Top 10 (exposition de données). Formes rencontrées : champs sensibles non filtrés, objets entiers renvoyés, données internes exposées.

**Conséquences possibles :** fuite de données sensibles, atteinte à la confidentialité.

**Signaux à surveiller :** analyse des réponses (champs superflus/sensibles), revue de schéma, tests.

🛡️ **Comment s'en protéger** — **Filtrer côté serveur** (ne renvoyer que les champs nécessaires), schémas de réponse explicites, minimisation, revue, classification.

⚠️ **Erreur fréquente** — Compter sur le client (interface) pour masquer des données pourtant transmises.

🎯 **À retenir** — Ne jamais déléguer le filtrage au client : l'API ne doit renvoyer que les données strictement nécessaires.


## Chapitre 230 — Unrestricted resource consumption

Absence de limites sur la consommation de ressources via l'API, permettant l'épuisement ou la surfacturation. Sans quotas/limites, l'attaquant déclenche des opérations massives ou coûteuses (requêtes, calculs, stockage), provoquant déni de service ou explosion des coûts cloud.

L'attaque peut viser la caisse plutôt que le serveur. Si chaque demande envoie un SMS payant ou interroge un modèle d'IA, mille appels coûtent de l'argent même si le service reste disponible. Le cloud, qui s'agrandit tout seul, supporte la charge et envoie la facture. Prévoyez donc deux limites : une pour la technique, une autre pour la dépense.

🔧 **Exemple** — Des requêtes coûteuses répétées épuisent les ressources ou génèrent des coûts cloud importants.

**Où la ranger.** API Security Top 10 (lié au rate limiting — chapitre 79). Formes rencontrées : volume de requêtes, opérations coûteuses, requêtes profondes (GraphQL — chapitre 126), consommation de stockage/calcul.

**Conséquences possibles :** déni de service, surcoûts, dégradation.

**Signaux à surveiller :** volumes/coûts anormaux, requêtes coûteuses répétées, surveillance, alertes de coût.

🛡️ **Comment s'en protéger** — **Limitation de débit et quotas**, plafonds de complexité/taille, pagination, time-outs, contrôles de coût cloud, détection d'anomalies.

⚠️ **Erreur fréquente** — Exposer des opérations coûteuses sans aucun plafond ni quota.

🎯 **À retenir** — Sans limites, une API devient un levier de DoS et de surcoût : quotas, plafonds et contrôles de coût sont indispensables.


## Chapitre 231 — Unsafe consumption of APIs

Faire *trop confiance* aux données reçues d'API tierces/en amont, sans les valider. En consommant une API tierce, on suppose ses données sûres ; si cette API est compromise ou renvoie des données malveillantes, l'application aval les traite en confiance (injection, corruption).

Nous vérifions ce que tape l'internaute, et nous croyons ce qu'envoie le partenaire. Or ce partenaire peut être piraté, changer de propriétaire ou simplement se tromper. Ses données méritent les mêmes contrôles que les autres : type attendu, longueur raisonnable, délai limité. Demandez aussi ce que devient votre service s'il ne répond plus. Une dépendance sans solution de repli est déjà un risque.

🔧 **Exemple** — Une application traite sans validation les données d'une API partenaire, propageant un contenu malveillant si celle-ci est compromise.

**Où la ranger.** API Security Top 10 / rupture de frontière de confiance (chapitre 80). Formes rencontrées : confiance excessive en réponses tierces, suivi aveugle de redirections, absence de validation des données amont.

**Conséquences possibles :** injection, corruption de données, propagation de compromission via la chaîne d'API.

**Signaux à surveiller :** anomalies dans les données amont, comportements inattendus, surveillance des intégrations.

🛡️ **Comment s'en protéger** — **Valider et assainir** les données reçues des API tierces, traiter l'amont comme non fiable, time-outs/contrôles, surveillance des intégrations, segmentation.

⚠️ **Erreur fréquente** — Considérer une API « partenaire » comme intrinsèquement fiable et ne pas valider ses réponses.

🎯 **À retenir** — Les données d'une API tierce franchissent une frontière de confiance : les valider comme toute entrée non fiable.


## Chapitre 232 — Kubernetes RBAC abuse

Abus des droits (RBAC) au sein d'un cluster Kubernetes pour élever ses privilèges ou accéder à des ressources. Le RBAC Kubernetes accorde des droits sur les ressources du cluster ; des permissions trop larges (créer des pods, lire des secrets, exécuter dans des pods) permettent l'élévation ou la prise de contrôle du cluster.

Kubernetes accorde les droits avec beaucoup de finesse, et cette finesse décourage. Une équipe pressée attribue donc le rôle d'administration « en attendant ». Le droit de créer une charge est trompeur : il permet souvent d'emprunter l'identité et les secrets de l'espace où on la crée. Commencez par les comptes utilisés par les outils d'intégration, qui sont puissants, permanents et rarement relus.

![Un nœud maître avec API Server, contrôleur, ordonnanceur et etcd ; deux nœuds avec Kubelet, Kube-Proxy et pods](../../../assets/taxonomie-de-la-cybersecurite-kubernetes-architecture.webp)

*Autant d’objets à maintenir : le plan de contrôle en vert (aujourd’hui appelé « control plane »), les nœuds en bleu, et les images qui tournent dans les pods. Image : Khtan66, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kubernetes.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

🔧 **Exemple** — Un compte de service au RBAC trop large peut lire des secrets ou créer des charges privilégiées.

**Où la ranger.** Conteneurs/orchestration (chapitre 47) / autorisation. Formes rencontrées : droits excessifs sur pods/secrets/nœuds, comptes de service surprivilégiés, accès à l'API server.

**Conséquences possibles :** élévation, accès aux secrets, prise de contrôle du cluster, mouvement latéral.

**Signaux à surveiller :** analyse du RBAC (permissions effectives), actions anormales sur l'API server, journaux d'audit Kubernetes.

🛡️ **Comment s'en protéger** — **Moindre privilège RBAC**, comptes de service minimaux, restriction de l'accès à l'API server, audit, séparation, surveillance.

⚠️ **Erreur fréquente** — Comptes de service par défaut surprivilégiés, RBAC permissif jamais audité.

🎯 **À retenir** — Le RBAC Kubernetes est le contrôle d'accès du cluster : moindre privilège et audit des permissions effectives sont essentiels.


## Chapitre 233 — Container escape

Évasion d'un conteneur vers l'hôte (ou vers d'autres conteneurs), brisant l'isolation. Un conteneur mal isolé (privilégié, capacités excessives, montages sensibles, vulnérabilité du runtime/noyau) permet à l'attaquant de « sortir » vers l'hôte, compromettant potentiellement toutes les charges hébergées.

Un conteneur n'est pas une petite machine, c'est un programme auquel on a mis des œillères. Il partage le noyau avec ses voisins. Si on lui retire les œillères par confort, en mode privilégié ou en lui montrant le disque de l'hôte, l'évasion ne demande aucun exploit. Une politique d'admission qui refuse ces réglages vaut mieux que dix rappels dans un document.

![Trois empilements : machines virtuelles, conteneurs sur serveur physique, conteneurs dans des machines virtuelles](../../../assets/taxonomie-de-la-cybersecurite-vm-conteneurs.webp)

*Qui faut-il maintenir ? À gauche, chaque machine virtuelle a son propre système : autant de systèmes à corriger. Au centre, les conteneurs partagent celui de l’hôte. À droite, le cas le plus courant, les deux se cumulent. Figure : NIST, [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), figure 2 (recadrée).*

🔧 **Exemple** — Un conteneur disposant de privilèges/montages excessifs accède à l'hôte sous-jacent.

**Où la ranger.** Conteneurs (chapitre 47) / élévation. Formes rencontrées : via conteneur privilégié, capacités/montages dangereux, vulnérabilité du runtime ou du noyau.

**Conséquences possibles :** compromission de l'hôte et des autres conteneurs, élévation, mouvement latéral.

**Signaux à surveiller :** comportements d'évasion, accès anormaux à l'hôte, EDR/runtime security, audit.

🛡️ **Comment s'en protéger** — **Conteneurs non privilégiés**, capacités minimales, pas de montages sensibles, security contexts/policies, isolation renforcée, runtime à jour, durcissement du noyau, admission control.

⚠️ **Erreur fréquente** — Exécuter des conteneurs en mode privilégié ou avec des montages hôte sensibles.

🎯 **À retenir** — Un conteneur n'est pas une frontière de sécurité parfaite : minimiser privilèges/capacités/montages évite l'évasion vers l'hôte.


## Chapitre 234 — Image vulnérable

Image de conteneur contenant des composants vulnérables ou des configurations dangereuses. Les images embarquent un système et des dépendances ; si ceux-ci sont obsolètes/vulnérables (ou contiennent des secrets), chaque conteneur lancé hérite de ces faiblesses.

L'image ressemble à une photographie : elle vieillit sans changer. Elle était à jour le jour de sa construction. Six mois plus tard, elle contient les failles découvertes entre-temps, et chaque redémarrage les remet en service. On ne corrige pas un conteneur en marche, on reconstruit son image. Une reconstruction hebdomadaire automatique, même sans changement de code, règle l'essentiel.

🔧 **Exemple** — Une image basée sur un système non patché déploie partout les mêmes vulnérabilités.

**Où la ranger.** Conteneurs / dépendances vulnérables (chapitre 71). Formes rencontrées : dépendances vulnérables, image obsolète, secrets embarqués, configuration non durcie.

**Conséquences possibles :** exploitation à l'échelle des déploiements, fuite de secrets, point d'entrée.

**Signaux à surveiller :** **scan d'images** (vulnérabilités, secrets), inventaire, surveillance.

🛡️ **Comment s'en protéger** — Images **minimales** et à jour, scan en CI et au registre, SBOM, base d'images de confiance, durcissement, pas de secrets en image, mises à jour régulières.

⚠️ **Erreur fréquente** — Déployer des images jamais re-scannées ni mises à jour (vulnérabilités héritées en masse).

🎯 **À retenir** — Une image vulnérable se réplique à chaque conteneur : images minimales, scannées et à jour, sans secrets.


## Chapitre 235 — Registre exposé

Registre d'images de conteneurs accessible/modifiable indûment. Un registre exposé permet de *lire* des images (fuite de code/secrets) ou d'y *pousser* des images malveillantes ensuite déployées en confiance (empoisonnement de la chaîne).

Lire un registre permet d'apprendre comment vos applications sont faites, et parfois d'y trouver un secret oublié. Y écrire permet de livrer du code en production sans toucher à vos serveurs. Les deux risques n'ont pas la même gravité. Déployer une image d'après son empreinte exacte, et non d'après une étiquette comme « latest », empêche qu'un contenu soit remplacé sous le même nom.

🔧 **Exemple** — Un registre accessible en écriture permet de remplacer une image légitime par une version piégée.

**Où la ranger.** Conteneurs / supply chain. Formes rencontrées : lecture publique (fuite), écriture non contrôlée (empoisonnement), absence de contrôle d'intégrité.

**Conséquences possibles :** fuite de code/secrets, déploiement d'images malveillantes, compromission de la supply chain.

**Signaux à surveiller :** accès/poussées anormaux, modifications d'images, surveillance du registre, vérification d'intégrité.

🛡️ **Comment s'en protéger** — Registres **privés** et authentifiés, contrôle d'accès strict, **signature et vérification d'images**, scan, journalisation, moindre privilège.

⚠️ **Erreur fréquente** — Registre accessible largement, sans signature ni vérification des images déployées.

🎯 **À retenir** — Un registre exposé empoisonne la chaîne : accès strict + signature/vérification des images sont indispensables.


## Chapitre 236 — CI/CD compromise

Compromission de la chaîne d'intégration/déploiement continus (chapitre 48). La CI/CD a des droits puissants (déployer en production) et manipule code et secrets ; la compromettre permet d'injecter du code malveillant dans *tout ce qui est déployé*, « légitimement ».

L'usine logicielle possède les clés de la production, et reçoit pourtant moins d'attention que la production. Un robot de construction exécute le code que lui remettent des dizaines de personnes, parfois extérieures. Traitez-le comme un serveur critique : une machine neuve pour chaque tâche, un jeton valable quelques minutes, et aucun droit de publier depuis une simple proposition de modification.

🔧 **Exemple** — Un accès au système de CI/CD permet d'altérer le processus de build pour insérer une charge dans les artefacts produits.

**Où la ranger.** Supply chain logicielle (à fort effet de levier). Formes rencontrées : vol de secrets de pipeline, pipeline poisoning (chapitre 237), abus de tokens CI, compromission du build (chapitre 241).

**Conséquences possibles :** distribution massive de code malveillant, accès production, compromission profonde et de confiance.

**Signaux à surveiller :** modifications anormales des pipelines/configurations, usage anormal de secrets/tokens, intégrité des artefacts, surveillance.

🛡️ **Comment s'en protéger** — **Moindre privilège** des pipelines, gestion des secrets dédiée, isolation des runners, revue de code obligatoire, **signature/provenance** (SLSA), SBOM, journalisation.

⚠️ **Erreur fréquente** — Pipelines aux droits de production illimités, secrets en clair, runners non isolés.

🎯 **À retenir** — Compromettre la CI/CD = empoisonner la source : moindre privilège, isolation, secrets gérés et provenance/signature sont critiques.


## Chapitre 237 — Pipeline poisoning

Injection de code/étapes malveillants *dans le processus de build* lui-même. En modifiant la configuration de pipeline, des scripts de build, ou en injectant via une dépendance/entrée de build, l'attaquant fait produire des artefacts piégés tout en gardant l'apparence d'un build légitime.

La recette n'a pas changé, mais quelqu'un a ajouté une étape en cuisine. Le code relu est propre, et l'application livrée ne l'est pas. Les fichiers qui décrivent la chaîne de construction doivent donc être relus avec plus de soin que le code lui-même, par une personne désignée. Leur modification au milieu d'une correction banale d'orthographe est un signal classique.

🔧 **Exemple** — Une étape ajoutée au pipeline insère une charge dans l'artefact final, sans alerter.

**Où la ranger.** Supply chain / CI/CD. Formes rencontrées : modification de la définition de pipeline, injection via dépendances de build, abus d'entrées contrôlables du pipeline (poisoned pipeline execution).

**Conséquences possibles :** artefacts compromis distribués, accès, persistance, compromission de confiance.

**Signaux à surveiller :** modifications de pipeline/scripts inattendues, écarts d'intégrité des artefacts, surveillance, revue.

🛡️ **Comment s'en protéger** — Contrôle/validation des définitions de pipeline, isolation des étapes, **provenance/signature** (SLSA), revue obligatoire, moindre privilège, builds reproductibles.

⚠️ **Erreur fréquente** — Laisser modifier les définitions de pipeline sans revue ni contrôle d'intégrité des artefacts.

🎯 **À retenir** — Le pipeline poisoning insère le mal dans le build : revue, isolation et provenance/signature des artefacts sont les parades.


## Chapitre 238 — Dependency confusion

Attaque où un paquet *public* malveillant, portant le nom d'un paquet *interne*, est récupéré à la place de ce dernier par le gestionnaire de dépendances. Si le gestionnaire de paquets privilégie (ou peut atteindre) un dépôt public, un attaquant publie un paquet public au même nom qu'un paquet interne, avec une version supérieure ; le build récupère le paquet malveillant.

En 2021, le chercheur Alex Birsan a montré, avec leur accord, que ce simple jeu de noms fonctionnait chez des dizaines de grandes entreprises. L'outil d'installation cherchait partout et choisissait le numéro le plus élevé. Il n'y avait aucune faille à corriger, seulement une priorité à fixer. Réservez vos noms internes et indiquez explicitement de quel dépôt vient chaque famille de paquets.

🔧 **Exemple** — Un nom de paquet interne, publié publiquement par un attaquant avec une version élevée, est résolu à la place du paquet interne légitime.

**Où la ranger.** Supply chain logicielle (chapitre 81). Formes rencontrées : selon l'écosystème de paquets et la configuration des dépôts.

**Conséquences possibles :** exécution de code malveillant dans le build/les déploiements, compromission.

**Signaux à surveiller :** résolution de paquets depuis des sources inattendues, écarts de version/source, surveillance des dépendances.

🛡️ **Comment s'en protéger** — **Dépôts internes prioritaires/exclusifs** (scoping, namespaces réservés), verrouillage des sources et versions (lockfiles), vérification d'intégrité, allowlist de paquets, SBOM.

⚠️ **Erreur fréquente** — Configuration de paquets autorisant la résolution publique pour des noms internes.

🎯 **À retenir** — La dependency confusion exploite la résolution de noms : prioriser/réserver les dépôts internes et verrouiller sources et versions.


## Chapitre 239 — Typosquatting package

Publication de paquets malveillants aux noms proches de paquets populaires (fautes de frappe), pour piéger les développeurs. L'attaquant mise sur l'erreur de saisie ou la confusion ; un développeur installe par mégarde le paquet piégé, dont le nom imite un paquet légitime.

Une lettre inversée, un tiret en trop, et l'on installe autre chose. Une variante récente profite des assistants d'IA : lorsqu'ils inventent un nom de paquet plausible, quelqu'un peut l'enregistrer avant vous. Avant d'ajouter une dépendance, regardez son ancienneté, son dépôt et son nombre d'utilisateurs. Trente secondes suffisent, et la question se pose une seule fois par paquet.

🔧 **Exemple** — Un paquet au nom presque identique à une bibliothèque connue contient une charge malveillante.

**Où la ranger.** Supply chain logicielle. Formes rencontrées : variantes de nom (fautes, tirets, ordre), imitation de paquets populaires.

**Conséquences possibles :** exécution de code malveillant à l'installation/au build, compromission.

**Signaux à surveiller :** dépendances aux noms suspects, écarts par rapport aux paquets officiels, scan, surveillance.

🛡️ **Comment s'en protéger** — Allowlist de paquets, vérification des noms officiels, verrouillage (lockfiles), SBOM, dépôts internes filtrés, revue des dépendances.

⚠️ **Erreur fréquente** — Installer un paquet sans vérifier son nom/source exacts.

🎯 **À retenir** — Le typosquatting piège par la ressemblance des noms : vérifier les sources officielles et verrouiller les dépendances.


## Chapitre 240 — Malicious package

Paquet/dépendance intentionnellement malveillant (au-delà du typosquatting/dependency confusion), incluant les paquets légitimes *détournés*. Un paquet contient du code malveillant dès l'origine, ou un paquet légitime est compromis (compte mainteneur piraté, mise à jour piégée), distribuant le mal à tous ses utilisateurs.

Le paquet était sain hier, et son auteur est honnête. Seul son compte a été volé. Attendre quelques jours avant d'adopter une nouvelle version, sauf correctif urgent, laisse à la communauté le temps de découvrir le piège : beaucoup de versions malveillantes sont retirées en quelques heures. L'affaire XZ, en 2024, rappelle toutefois qu'un contributeur patient peut préparer son coup pendant deux ans.

🔧 **Exemple** — Une mise à jour d'une bibliothèque répandue, compromise à la source, distribue une charge à ses utilisateurs.

**Où la ranger.** Supply chain logicielle. Formes rencontrées : paquet malveillant dès l'origine, paquet légitime compromis (mainteneur/mise à jour), charge déclenchée à l'installation ou à l'exécution.

**Conséquences possibles :** compromission massive et de confiance, exécution de code, exfiltration.

**Signaux à surveiller :** comportements anormaux de dépendances, analyse de composition (SCA), surveillance des mises à jour, intégrité.

🛡️ **Comment s'en protéger** — SCA, **SBOM**, verrouillage et revue des mises à jour, vérification d'intégrité/signature, dépôts internes filtrés, minimisation des dépendances, surveillance des avis.

⚠️ **Erreur fréquente** — Mettre à jour automatiquement des dépendances sans revue ni contrôle d'intégrité.

🎯 **À retenir** — Un paquet de confiance peut devenir malveillant : SBOM, SCA, verrouillage et revue des mises à jour réduisent le risque.


## Chapitre 241 — Build system compromise

Compromission directe du *système de build* (serveurs, outils, environnement) qui produit les artefacts. En contrôlant le système qui compile/assemble, l'attaquant peut altérer les artefacts produits *même si* le code source est sain — d'où la nécessité de garantir l'intégrité et la provenance du build.

C'est le scénario de SolarWinds : le code examiné par les développeurs était propre, et la modification apparaissait seulement pendant la fabrication. La signature était valable, puisque l'usine signait elle-même le produit piégé. Pour s'en apercevoir, on construit deux fois, sur deux installations indépendantes, puis on compare. Cette exigence est lourde ; réservez-la aux logiciels dont dépendent beaucoup d'autres.

![Des développeurs aux tests, puis au registre, à l’orchestrateur et aux hôtes](../../../assets/taxonomie-de-la-cybersecurite-chaine-conteneurs.webp)

*Le trajet d’un correctif : il entre par la gauche, dans l’image, et ressort par la droite. Il ne s’applique jamais sur un conteneur qui tourne. Figure : NIST, [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), figure 3 (recadrée).*

🔧 **Exemple** — Un système de build compromis insère une modification dans l'artefact final, indépendamment du code source.

**Où la ranger.** Supply chain logicielle (la plus profonde). Formes rencontrées : compromission des serveurs de build, des outils/dépendances de build, de l'environnement d'exécution.

**Conséquences possibles :** artefacts piégés et signés « légitimement », compromission massive et difficile à détecter.

**Signaux à surveiller :** écarts d'intégrité, builds non reproductibles, anomalies de l'environnement de build, surveillance.

🛡️ **Comment s'en protéger** — **Builds isolés/éphémères et reproductibles**, **provenance** (SLSA), intégrité de l'environnement, moindre privilège, durcissement, journalisation, vérification des artefacts.

⚠️ **Erreur fréquente** — Faire confiance à l'artefact « parce que le code source est revu », sans garantir l'intégrité du build.

🎯 **À retenir** — Un build compromis produit du mal à partir d'un code sain : builds reproductibles et provenance (SLSA) sont la garantie.


## Chapitre 242 — Signature et intégrité logicielle

**Définition.** Mécanismes garantissant qu'un artefact (paquet, image, binaire) provient bien de sa source légitime et n'a pas été altéré.

**Principe.** La **signature** (cryptographique) atteste l'origine ; la **vérification** côté consommateur garantit l'intégrité. La **provenance** (qui a produit quoi, comment, à partir de quelles entrées — formalisée par SLSA) étend cette garantie à toute la chaîne. C'est la défense de fond contre la supply chain : ne déployer/exécuter que ce qui est signé et vérifié.

La signature indique qui a fabriqué l'objet, non qu'il est inoffensif. Un éditeur piraté signe très régulièrement un programme piégé. C'est là qu'intervient la provenance : elle décrit comment l'objet a été fabriqué, à partir de quel code et par quelle machine. On peut alors refuser un programme pourtant bien signé, parce qu'il n'est pas sorti de la chaîne de construction attendue. La version 1.2 de SLSA décrit plusieurs niveaux, que l'on franchit progressivement ; le premier, qui consiste simplement à enregistrer cette provenance, est accessible à une petite équipe.

🧭 **Taxonomie** — Antidote transversal des chapitres 235–241 ; relie intégrité (chapitre 81), CI/CD et déploiement.

⚠️ **Erreur fréquente** — Signer sans *vérifier* à la consommation (la signature seule ne protège pas si personne ne contrôle).

🎯 **À retenir** — Signer *et vérifier* les artefacts, et tracer leur provenance (SLSA), est la parade structurante contre la compromission de la supply chain.


## Chapitre 243 — SBOM (Software Bill of Materials)

**Définition.** Inventaire détaillé des composants logiciels (dépendances, versions, origines) d'une application — sa « liste d'ingrédients ».

**Principe.** On ne peut sécuriser que ce qu'on connaît (chapitre 33). Le SBOM permet, lorsqu'une vulnérabilité (ou un paquet malveillant) est révélé, de savoir *immédiatement* si on est concerné et où. Il est le socle de la gestion des dépendances (chapitre 71), de la SCA et de la réponse aux incidents supply chain.

🔧 **Exemple concret** — À l'annonce d'une vulnérabilité critique dans une bibliothèque répandue, le SBOM indique en minutes quels systèmes l'embarquent, au lieu de jours de recherche.

Produire le document est facile, s'en servir l'est moins. Beaucoup d'entreprises en génèrent un par application et les rangent dans un dossier que personne n'ouvre. L'épreuve tient en une question : combien de temps nous faut-il pour trouver toutes les applications qui contiennent la bibliothèque X en version Y ? Faites l'essai avec une bibliothèque banale. Si la réponse demande plus de quelques minutes, les fichiers existent mais l'outil manque. En Europe, le règlement sur la cyberrésilience demande aux fabricants de produits numériques d'établir cet inventaire.[^cra-2]

🧭 **Taxonomie** — Inventaire au niveau logiciel ; pendant de la gestion des actifs (chapitre 33) côté code.

🎯 **À retenir** — Le SBOM transforme « sommes-nous touchés ? » d'une enquête longue en une requête immédiate : c'est un prérequis de la sécurité de la supply chain.


## Chapitre 244 — Secrets management

**Définition.** Gestion centralisée et sécurisée des secrets (mots de passe, clés, jetons, certificats) tout au long de leur cycle de vie.

**Principe.** Antidote transversal à l'exposition de secrets (chapitres 77, 221, 222). Un gestionnaire de secrets (coffre-fort) : stocke les secrets chiffrés hors du code, contrôle/audite les accès, distribue les secrets de façon dynamique (idéalement à durée de vie courte), assure la **rotation** et la **révocation** rapides. Couplé au secrets scanning (détecter les fuites) et au moindre privilège.

Le meilleur secret est celui qui n'existe pas. Lorsque deux services du même cloud doivent se parler, ils peuvent souvent prouver leur identité sans mot de passe, grâce à un jeton délivré pour quelques minutes. Rien n'est alors à cacher, à renouveler ni à voler durablement. Réservez le coffre aux cas où cette solution est impossible. Et protégez bien l'accès au coffre lui-même, car une application qui possède la clé du coffre dans un fichier de configuration n'a fait que déplacer le problème d'une ligne.

🧭 **Taxonomie** — Défense centrale du cloud, de la CI/CD et des conteneurs ; relie identité, configuration et supply chain.

⚠️ **Erreur fréquente** — Déployer un coffre à secrets tout en laissant subsister des secrets en dur dans le code/l'IaC.

🎯 **À retenir** — Centraliser, chiffrer, faire tourner et auditer les secrets (et scanner les fuites) coupe l'un des chemins d'attaque les plus directs.

---

> Vous savez sécuriser les surfaces modernes : cloud (responsabilité partagée, IAM, configuration, secrets, métadonnées, élévation/lateral movement), API (autorisation par objet/fonction, minimisation des données, limites, consommation sûre), conteneurs/Kubernetes (RBAC, évasion, images, registres), et supply chain (CI/CD, pipeline poisoning, dependency confusion, typosquatting, paquets/build compromis, signature/provenance, SBOM, gestion des secrets).

---

> Parties 11 à 14 et annexes A à J
>
> La partie 11 traite de la réponse à incident et la partie 12 rassemble les défenses. La partie 13 relie ces notions. La partie 14 les applique à six cas d’investigation. Les annexes regroupent le glossaire, les tableaux de correspondance et les fiches réflexes.

[^cra-2]: [Règlement (UE) 2024/2847](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R2847) sur la cyberrésilience, articles 13 et 14 et annexe I.

---
