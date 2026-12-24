---
title: Chapitre 6 — Onion services (hidden services)
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie II — Infrastructures techniques et anonymat
  - index.md
---

Les sites `.onion` sont l'une des fonctionnalités les plus emblématiques de Tor. Ils permettent à un serveur d'être **anonyme lui-même** — pas seulement ses visiteurs. Le serveur n'expose pas son IP, et les visiteurs qui s'y connectent ne connaissent pas non plus son IP.

## 6.1 Principe des hidden services

Un hidden service (aussi appelé **onion service**) est un service accessible uniquement via Tor, identifié par une adresse se terminant en `.onion`. L'adresse elle-même est dérivée cryptographiquement de la **clé publique** du service — elle n'est **pas résolue par DNS**.

**Architecture** :

- Le serveur hidden service choisit plusieurs relais Tor comme **introduction points** et leur annonce qu'il est disponible via eux.
- Le serveur publie cette information dans la **hidden service directory** (une table répartie sur certains relais), sous une forme signée et chiffrée appelée descripteur.
- Quand un client veut se connecter, il recherche dans la directory l'adresse `.onion` du service, trouve ses introduction points, et négocie avec eux.
- Un **rendezvous point** (relais tiers) est établi où client et serveur se rencontrent.
- Les deux parties communiquent via ce rendezvous, chacune masquée par son propre circuit Tor.

Cette architecture implique **six hops** (trois côté client + trois côté serveur) pour la communication — ce qui explique la lenteur relative des sites .onion.

![Connexion à un service onion : trois relais côté client, trois côté serveur](../../../../assets/dark-web-service-onion.webp)

*Vers un service onion, chaque côté apporte ses relais. Le trafic ne quitte jamais Tor : il n’y a pas de relais de sortie. Image : Tga.D, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tor_Onion_Service_Diagram.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 6.2 Onion v3 : les adresses modernes

Les adresses .onion historiques (« v2 ») étaient des hashs tronqués de 16 caractères, calculés avec SHA-1 et RSA 1024 bits. Cette génération, trop faible, a été **retirée** en 2021.

Les **onion v3** (actives depuis 2017, seules supportées depuis 2021) sont des adresses de **56 caractères**, dérivées d'une clé Ed25519 (256 bits), d'une somme de contrôle et d'un octet de version. Exemple : `duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion` (DuckDuckGo).

Les propriétés des v3 :

- Sécurité cryptographique forte (résistant aux attaques actuellement connues).
- **Le serveur s'authentifie, pas le client** : l'adresse contient sa clé publique. Le client reste anonyme par défaut.
- **Autorisation de client**, en option : seul un client dont la clé est enregistrée peut déchiffrer le descripteur, donc même savoir où se connecter.
- Meilleure résistance au « directory scraping » — l'adresse est « masquée » chaque jour. Les relais annuaires peuvent compter les services, pas en lire les adresses. **Conséquence** : aucun outil ne peut prétendre surveiller « tout le dark web », seulement les adresses qu'il connaît.

## 6.3 Propriétés de sécurité

Un hidden service bien configuré offre plusieurs propriétés.

**Anonymat du serveur** : l'IP réelle du serveur n'est pas exposée aux clients. Même un attaquant qui compromet un client ne peut pas remonter à l'IP du serveur via des moyens cryptographiques simples.

**Authentification du serveur** : l'adresse `.onion` **est** la clé publique du service. L'interception entre vous et le service est écartée par conception ; le vrai risque est de partir d'une **mauvaise adresse** (faux miroir, §6.6). Si vous vous connectez à `xxxxxxx.onion`, vous êtes cryptographiquement certain de parler à celui qui détient la clé privée correspondante.

**Pas de dépendance aux autorités de certification** : contrairement à HTTPS qui dépend d'une PKI centralisée (autorités de certification), les hidden services n'ont pas ce point de centralisation.

**Résistance aux saisies** : l'infrastructure est globalement distribuée. Pour saisir un service, les autorités doivent identifier et saisir le serveur physique — ce qui nécessite de dé-anonymiser l'opérateur.

**Cependant, ces propriétés ne garantissent pas que le service soit inviolable**. L'histoire des saisies montre que la chaîne faible est souvent :

- L'**OPSEC de l'opérateur** (Ulbricht, Cazes identifiés par leurs erreurs personnelles).
- Les **vulnérabilités applicatives** du service (SQL injection, RCE) qui exposent l'IP via des misconfigurations.
- Les **leaks d'infrastructure** (serveurs DNS publics mal configurés, headers HTTP, fuites via iframes).
- L'**infiltration** (opérations de police sur des années, compromission des clés).

## 6.4 Les services légitimes en .onion

Beaucoup d'organisations légitimes maintiennent des miroirs .onion pour servir les utilisateurs dans des contextes sensibles (censure, surveillance) ou simplement comme service additionnel.

- **DuckDuckGo** : `duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion`
- **BBC News** et **Deutsche Welle** : pour les pays où elles sont bloquées.
- **New York Times**, **Guardian** : accès au site ; l'envoi de documents passe par une autre adresse, celle de SecureDrop.
- **ProPublica** : un des premiers grands médias à s'y être mis (2016).
- **Facebook** : depuis 2014, notamment pour les pays qui le bloquent.
- **Proton Mail** : accès à la messagerie chiffrée.
- **CIA** : consultation et prise de contact.
- **Bellingcat** : site d'enquête en sources ouvertes.
- **SecureDrop** : chaque instance est un onion service.
- **Tor Project** lui-même : site, documentation, téléchargements.

La liste entretenue par Alec Muffett donne les adresses et leur état[^onion-liste]. **Wikipédia n'a pas d'adresse .onion officielle**, et celle de Twitter/X n'est plus maintenue.
**Moteurs de recherche** : **Ahmia** filtre les contenus pédocriminels et publie sa politique. **Torch**, **Haystak** et d'autres indexent sans vrai filtre et mêlent copies frauduleuses et publicités : à utiliser comme piste, jamais comme preuve d'authenticité.

Ces miroirs légitimes sont peu nombreux mais très fréquentés — contre-exemple direct au cliché « tout ce qui est .onion est criminel ».

## 6.5 Les limites pratiques pour les opérateurs

Exploiter un hidden service n'est pas trivial. Plusieurs difficultés.

**Latence élevée** : six hops + chiffrement multiple = latence sensible, souvent de plusieurs secondes par page. Un site .onion interactif (forum, marché) est intrinsèquement lent. Les utilisateurs habitués au web clearnet le ressentent.

**DDoS**. Les hidden services sont notoirement vulnérables aux DDoS. Un attaquant peut saturer le service en générant du trafic via Tor (qui le masque) — la cible ne peut pas bloquer l'origine puisqu'elle ne la connaît pas. De nombreux grands forums ont été indisponibles des jours ou semaines suite à des DDoS concurrents. Depuis la version 0.4.8 (août 2023), un service peut exiger une **preuve de travail** quand il est saturé : le client légitime paie un petit calcul, l'attaquant en paie des millions[^tor-pow]. Onionbalance répartit la charge. Ces protections restent imparfaites.

**Maintenance**. Maintenir un service .onion stable dans la durée est techniquement exigeant. Patching, monitoring, gestion des attaques, renouvellement d'infrastructure — beaucoup de services échouent par épuisement opérationnel des admins plus que par saisie.

**Référencement**. Google n'explore pas les .onion (il indexe parfois leurs copies servies par des passerelles web). La découverte se fait par liste communautaires (Hidden Wiki historique, The Onion Link List), word-of-mouth, posts sur forums clearnet, moteurs de recherche .onion eux-mêmes (Ahmia, Haystak — indexation partielle).

## 6.6 Vanity addresses et reconnaissance

Les adresses .onion sont dérivées cryptographiquement, mais il est possible de générer des **vanity addresses** (adresses contenant un préfixe choisi) en brute-forçant des clés jusqu'à trouver une qui donne le préfixe voulu.

Exemples historiques :

- `facebookwkhpilnemxj7asaniu7vnjjbiltxjqhye3mhbshg7kx5tfyd.onion` commence par `facebook`.
- Les adresses v3 du New York Times (`nytimes…`), de la BBC (`bbcnews…`) et de Deutsche Welle (`dwnews…`) suivent le même principe.

Chaque caractère de plus multiplie le calcul par 32 : 5 ou 6 caractères se trouvent vite sur un PC, 8 demandent des moyens sérieux, une dizaine devient hors de portée courante. Facebook a choisi 8 lettres ; le reste de l'adresse est aléatoire.

Cette pratique permet aux services légitimes de signaler leur authenticité par un préfixe reconnaissable, mais aussi aux scammers de créer des adresses qui ressemblent aux vrais services (typosquatting .onion — un faux AlphaBay avec un préfixe similaire à l'original).

L'investigateur vérifie toujours l'adresse complète avant de conclure à l'authenticité d'un service.

[^onion-liste]: Alec Muffett, [Real-World Onion Sites](https://github.com/alecmuffett/real-world-onion-sites).
[^tor-pow]: Tor Project, [la défense par preuve de travail des onion services](https://blog.torproject.org/introducing-proof-of-work-defense-for-onion-services/), août 2023.

---
