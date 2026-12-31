---
title: Partie III — Les techniques, une par une
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 9 — Le service de métadonnées

### 9.1 Une adresse qui donne des clés

Une machine virtuelle a souvent besoin d'accéder à d'autres services. Pour éviter d'y déposer une clé, le fournisseur lui attribue une identité. Les programmes de la machine l'obtiennent en interrogeant une adresse locale, le **service de métadonnées**, qui répond par des identifiants temporaires.

Tout programme de la machine peut poser la question. Y compris un programme que l'on a trompé.

### 9.2 La requête par procuration

Une application web propose de charger une image depuis une adresse fournie par l'utilisateur. Un visiteur donne l'adresse du service de métadonnées. L'application va chercher le contenu et le lui affiche. Il contient les clés. Cette faille, la SSRF, est à l'origine de la fuite de Capital One en 2019.

AWS a répondu par une seconde version du service, IMDSv2. Elle exige d'abord une requête d'un type particulier, pour obtenir un jeton, puis la présentation de ce jeton. La plupart des failles de ce genre ne permettent pas cette conversation en deux temps.[^imds]

On la rend **obligatoire** dans tous les comptes, par une politique d'organisation. On limite aussi le nombre de sauts réseau autorisés à un, pour qu'un conteneur de la machine n'y accède pas. Azure et Google exigent de leur côté un en-tête particulier, qui joue un rôle comparable.

### 9.3 Ce que cela laisse

Quand des identifiants destinés à une machine sont utilisés depuis une adresse extérieure, quelque chose ne va pas. GuardDuty en fait une alerte spécifique, `InstanceCredentialExfiltration`, avec une variante pour un usage depuis un autre compte AWS.[^gd9] C'est l'une des plus fiables du produit. Elle se traite dans l'heure.

[^imds]: AWS, [*Configure the Instance Metadata Service*](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html).
[^gd9]: AWS, [*GuardDuty active finding types*](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-active.html).

---


## Chapitre 10 — Le stockage

### 10.1 Public par accident

Les fournisseurs bloquent désormais l'accès public par défaut. Les espaces exposés qui subsistent sont anciens, ou volontaires, ou ouverts par un outil. On active le blocage au niveau du **compte entier**, et l'on traite chaque exception par écrit.

### 10.2 Le partage discret

Rendre un espace public est bruyant. Partager une **copie** avec un autre compte l'est beaucoup moins. Un disque, une image de machine, une sauvegarde de base peuvent être partagés d'un simple appel. Les données partent sans transiter par le réseau de la victime, ce qui rend toute surveillance réseau aveugle.

On interdit ces partages vers l'extérieur par une politique d'organisation. On surveille les appels qui modifient les attributs d'une copie. Le chiffrement avec une clé gérée par le client aide aussi : une copie partagée est illisible sans l'accès à la clé.

### 10.3 Chiffrer pour détruire

En janvier 2025, Halcyon a décrit une campagne nommée Codefinger. L'attaquant utilisait une fonction légitime d'Amazon S3, le chiffrement avec une clé **fournie par le client** (SSE-C), pour réécrire tous les fichiers avec sa propre clé. AWS ne la conserve pas. Sans l'attaquant, les fichiers étaient perdus.[^cf]

Depuis avril 2026, cette fonction est désactivée par défaut pour les nouveaux espaces, et pour les anciens dans les comptes qui ne s'en servaient pas.[^ssec] On vérifie les autres. La leçon générale reste : le **versionnement**, le verrouillage des objets et une copie dans un autre compte sont ce qui sauve. Le cours [Résilience au rançongiciel](../../gouvernance/resilience-au-rancongiciel/index.md) y consacre une partie.

### 10.4 Lire en masse

La lecture d'objets n'est pas enregistrée par défaut. On active ces **événements de données** au moins pour les espaces sensibles, et l'on accepte leur coût. Sans eux, à la question « qu'ont-ils pris ? », la seule réponse honnête sera : « Nous devons considérer que tout a été pris. » Cette réponse coûte bien plus cher, en notifications et en confiance.

[^cf]: Halcyon, [*Abusing AWS Native Services: Ransomware Encrypting S3 Buckets with SSE-C*](https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c), janvier 2025.
[^ssec]: AWS, [*Default SSE-C setting for new buckets FAQ*](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-s3-c-encryption-setting-faq.html).

---


## Chapitre 11 — Machines, fonctions et automatisation

### 11.1 Entrer sans SSH

Les fournisseurs proposent d'exécuter des commandes sur une machine depuis la console : *Systems Manager* chez AWS, *Run Command* chez Azure, les métadonnées de démarrage chez Google. C'est pratique, et cela contourne tous les pare-feu. Celui qui détient ce droit contrôle toutes les machines, **contrôleurs de domaine compris** s'ils sont hébergés là.

On réserve ce droit, on journalise les commandes, et l'on compare chaque usage aux habitudes.

### 11.2 Copier un disque plutôt qu'entrer

Pour lire les données d'une machine protégée, il n'est pas nécessaire d'y accéder. On prend une copie de son disque, on la rattache à une machine que l'on contrôle, et l'on lit tranquillement. Crimson Collective a procédé ainsi. L'agent de sécurité installé sur la première machine n'a rien vu.

La séquence *copie, nouvelle machine, rattachement*, par une identité qui ne le fait jamais, est un signal très parlant.

### 11.3 Les fonctions sans serveur

Une fonction s'exécute avec un rôle, souvent trop large, et contient parfois des secrets dans ses variables. Modifier son code revient à emprunter son rôle. En ajouter une, déclenchée chaque nuit, fournit une persistance que personne ne cherche. On surveille les mises à jour de code qui ne viennent pas de la chaîne de déploiement.

### 11.4 La facture comme butin

Une partie des attaquants ne veut ni données ni rançon. Ils veulent des machines : pour miner, pour envoyer du courrier, et de plus en plus pour consommer des **modèles d'IA** aux frais de la victime. GuardDuty a créé des alertes pour les appels anormaux à des modèles et pour la récolte de ressources coûteuses.[^gd11] Une alerte de dépense quotidienne, réglée bas, est un détecteur d'intrusion gratuit.

[^gd11]: AWS, [*GuardDuty active finding types*](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-active.html), familles `Impact:IAMUser/AnomalousModelInvocation` et `Impact:IAMUser/CostHarvesting`.

---


## Chapitre 12 — Rester et se cacher

### 12.1 Les cachettes

Un attaquant prévoyant s'attend à perdre son premier accès. Il en installe d'autres :

- une seconde clé sur un compte existant, qui en accepte deux ;
- un rôle dont la confiance inclut un compte extérieur ;
- un secret supplémentaire sur une application ;
- un fournisseur d'identité ou un domaine fédéré ;
- une fonction ou une tâche planifiée qui recrée l'accès ;
- une image de machine ou de conteneur modifiée, qui réintroduit la porte à chaque déploiement ;
- une ressource dans une région que personne ne regarde.

Cette liste sert deux fois : à surveiller, et à **vérifier après un incident** que l'on n'a rien oublié.

### 12.2 Éteindre la lumière

Couper le journal est tentant et bruyant. Des méthodes plus fines existent : exclure un type d'événement, réduire la conservation, supprimer l'espace où les journaux sont rangés, désactiver le détecteur dans une seule région.

On retire à tous, administrateurs compris, le droit de le faire, par une politique d'organisation. On envoie les journaux dans un **compte séparé**, verrouillé, où les équipes n'ont qu'un accès en lecture. Et l'on surveille l'**absence** : un compte qui n'envoie plus rien depuis une heure est un événement.

---
