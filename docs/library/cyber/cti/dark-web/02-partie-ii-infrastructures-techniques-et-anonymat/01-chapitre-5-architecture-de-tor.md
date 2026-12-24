---
title: Chapitre 5 — Architecture de Tor
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie II — Infrastructures techniques et anonymat
  - index.md
---

Tor (The Onion Router) est le darknet dominant. Comprendre son architecture permet de comprendre ses propriétés, ses limites, et les angles d'attaque — défensifs ou offensifs — qui s'appliquent.

## 5.1 Principe de l'onion routing

L'idée centrale de l'onion routing est **séparer la connaissance de l'origine et de la destination** entre plusieurs nœuds intermédiaires, de telle sorte qu'**aucun nœud seul** ne connaisse les deux extrémités de la communication.

Mécanisme : le client Tor construit un **circuit** à trois nœuds (guard, middle, exit) en négociant des clés de chiffrement successives. Chaque paquet envoyé est **chiffré trois fois**, dans des couches successives. Chaque nœud intermédiaire déchiffre **une couche** pour révéler le saut suivant, sans pouvoir déchiffrer les autres couches.

Concrètement, pour une requête du client Alice vers le site `example.com` :

1. Le client Tor d'Alice choisit trois nœuds : un **guard** (premier relais, connu du client), un **middle** (relais intermédiaire), un **exit** (relais de sortie qui parle au site final).
2. Alice chiffre sa requête en trois couches, dans l'ordre inverse du chemin : couche exit, couche middle, couche guard — chaque couche chiffrée avec la clé du nœud correspondant.
3. Le paquet transite : Alice → guard. Le guard déchiffre sa couche, voit l'adresse du middle mais pas la destination finale.
4. Guard → middle. Le middle déchiffre sa couche, voit l'adresse de l'exit mais ne connaît ni Alice (qui a parlé au guard) ni la destination finale.
5. Middle → exit. L'exit déchiffre sa couche, voit la requête en clair (si HTTP) et l'envoie vers example.com. L'exit connaît la destination mais ne connaît pas Alice.

![Le message entouré de trois couches de chiffrement, une par routeur](../../../../assets/dark-web-onion-couches.webp)

*Les couches de l’oignon : chaque relais retire la sienne et ne découvre que l’étape suivante. Image : Harrison Neal, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Onion_diagram.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

Réponse : même mécanisme en sens inverse. Au retour, chaque nœud ajoute sa couche, et le client les retire toutes.

**Propriété clé** : dans ce modèle, aucun nœud seul ne connaît à la fois l'identité de l'origine (Alice) et la destination (example.com). Un adversaire doit **observer les deux extrémités** (guard et exit, ou les réseaux autour) pour corréler. C'est toute la sécurité du système — et son talon d'Achille.

## 5.2 Les types de relais

Le réseau Tor comprend environ **10 000 relais** et 2 500 ponts fin 2026[^tor-size-2], concentrés en Europe et en Amérique du Nord, et chez quelques grands hébergeurs. Ils se classent en catégories.

**Guard relays** : premier nœud d'un circuit, choisi parmi un ensemble de relais stables et bien connectés. Un client Tor garde le **même guard** pendant des semaines ou des mois (rotation lente), pour limiter l'exposition à un attaquant qui compromettrait des guards aléatoirement (l'attaquant a plus de chances de tomber sur un mauvais guard avec rotation rapide).

**Middle relays** : relais intermédiaires, les plus nombreux. Rôle de relais pur, sans visibilité ni sur l'origine ni sur la destination.

**Exit relays** : relais qui parlent au monde extérieur. Les moins nombreux (risque juridique élevé — un abus commis via Tor sort par l'exit, dont l'opérateur peut recevoir des plaintes ou des requêtes légales). Ils forment une minorité des relais. Certains exits ont des politiques restrictives (bloquent certains ports, certains protocoles).

![Circuit Tor : client, guard, middle, exit, serveur](../../../../assets/dark-web-circuit-tor.webp)

*Un circuit Tor. Le dernier trajet, en vert, sort du réseau : le relais de sortie voit donc ce qui n’est pas chiffré par HTTPS. Image : Tga.D, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tor_Circuit_Diagram.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Directory authorities** : serveurs qui maintiennent la liste des relais (le « consensus »). Il y a **9 directory authorities** actuellement, opérées par des entités de confiance (universités, Tor Project, individus de long terme). Tous les clients Tor téléchargent périodiquement ce consensus pour choisir leurs circuits.

**Bridges** : relais **non publics** (absents du consensus public), accessibles uniquement à ceux qui en obtiennent l'adresse par des canaux spécifiques (site du Tor Project, Tor Browser, courriel, robot Telegram). Usage : contourner la censure là où les relais publics sont bloqués.

**Pluggable transports** : techniques d'obfuscation du trafic Tor pour contourner le Deep Packet Inspection. **obfs4** (fait ressembler Tor à du trafic aléatoire), **meek** (passe par un grand service cloud, « domain fronting », technique que ces services ont largement fermée), **Snowflake** (relais WebRTC éphémères prêtés par des volontaires), **WebTunnel** (imite une connexion HTTPS ordinaire vers un vrai site).

**Un pont masque l'usage de Tor, pas l'identité** : il gêne le fournisseur d'accès ou le censeur, mais ne renforce pas l'anonymat vis-à-vis du site visité.

## 5.3 Construction d'un circuit — détail

Plus précisément, voici comment un client Tor construit un circuit (simplifié).

1. **Téléchargement du consensus** : le client télécharge la liste des relais et leurs clés publiques auprès d'un directory authority ou d'un cache.

2. **Sélection des relais** : le client choisit un guard (parmi ses guards persistants), un middle, un exit — selon des critères de stabilité, bande passante, géographie (pour éviter par exemple de choisir trois relais dans le même pays), et politiques d'exit.

3. **Handshake avec le guard** : le client établit une connexion TLS avec le guard et négocie une clé symétrique via un protocole d'échange de clés (ntor, sur Curve25519, et sa version ntor-v3 ; un échange hybride avec ML-KEM, résistant au quantique, se déploie progressivement).

4. **Extension vers le middle** : le client envoie au guard une commande « extend » chiffrée, qui demande au guard de contacter le middle et de négocier une clé symétrique avec lui. Le client obtient ainsi une clé partagée avec le middle via le guard comme relais.

5. **Extension vers l'exit** : pareil, le client étend le circuit vers l'exit.

Le client dispose maintenant de trois clés symétriques, une avec chaque relais. Toute donnée envoyée sera chiffrée en trois couches.

6. **Envoi de données** : le client construit son paquet en trois couches chiffrées et l'envoie au guard. Le guard déchiffre sa couche, fait suivre au middle, etc.

La durée de vie d'un circuit est typiquement de **10 minutes**, après quoi un nouveau circuit est construit pour les nouvelles connexions. Les streams existants peuvent continuer sur l'ancien circuit.

**Un nouveau chiffrement de circuit.** L'ancien chiffrement des relais (AES-CTR et une empreinte de 4 octets) permettait à deux relais complices de **marquer** un flux et de le reconnaître. **Counter Galois Onion** (CGO) le remplace : une cellule modifiée devient illisible, le circuit tombe, et les clés changent à chaque cellule[^cgo]. Il est stable dans Arti, le client Tor en Rust, depuis juin 2026[^arti-2] ; les onion services n'en profitent pas encore.

## 5.4 Attaques et limites

Tor fournit un anonymat **fort mais pas absolu**. Plusieurs classes d'attaques existent.

**Attaque par corrélation de trafic**. Un adversaire qui observe les deux extrémités d'un circuit peut rapprocher les flux par leur rythme et leur volume. Ce n'est plus une hypothèse d'école.

- **Le cas Boystown.** Des journalistes allemands ont révélé en septembre 2024 que la police avait surveillé des relais pendant de longues périodes, puis retrouvé le **guard** d'un administrateur de la plateforme pédocriminelle Boystown par analyse temporelle, via sa messagerie Ricochet. L'opérateur télécom a ensuite identifié le client connecté à ce guard.
- **Ce que répond le Tor Project.** La cible utilisait une version de Ricochet abandonnée, sans la protection **vanguards-lite**, qui fixe aussi les relais suivants du circuit et rend le guard bien plus difficile à trouver[^boystown].
- **Ce qui reste ouvert.** La recherche continue de viser les services joignables en permanence : une étude de 2026 décrit une attaque par intersection sur les circuits d'introduction[^intersection].

**Leçon** : ce qui expose, c'est d'être **contactable longtemps à la même adresse** (messagerie, site, compte toujours en ligne), bien plus que la navigation ponctuelle.

**Attaques sur les bridges**. Les censeurs ciblent les bridges en enregistrant leur trafic ou en les bloquant par DPI. La course entre obfuscations (nouveaux pluggable transports) et détection est continue.

**Attaques sur le navigateur**. Les utilisateurs de Tor Browser sont parfois attaqués via des exploits navigateur (historiques : **NIT du FBI en 2015 contre Playpen**, plusieurs opérations documentées contre Freedom Hosting). Ces attaques exploitent des vulnérabilités du navigateur sous-jacent (Firefox modifié) pour faire exécuter du code chez l'utilisateur et révéler son IP réelle hors de Tor. Voir Ch.30.

**Exemple récent** : en octobre 2024, le groupe RomCom a exploité une faille de Firefox (**CVE-2024-9680**) sans aucun clic, avec des versions de l'exploit visant Tor Browser 12 et 13[^romcom]. Mettre à jour compte plus que tout autre réglage.

**Attaques par fingerprinting**. Même si l'IP est masquée, l'ensemble du comportement d'un utilisateur (timing, patterns de clics, taille de fenêtre, fingerprint navigateur) peut contribuer à son identification. Tor Browser est conçu pour uniformiser autant que possible les fingerprints (taille de fenêtre arrondie, identifiant de navigateur commun, canvas neutralisé), mais la recherche académique montre que l'anonymat parfait est illusoire.

**Attaques sur le DNS**. Si une application autre que Tor Browser fait des requêtes DNS non-tunnelées, elle leak l'IP réelle. Tor Browser fait donc résoudre les noms par le relais de sortie. Attention aux documents téléchargés : un PDF ou un fichier Office ouvert hors de Tor Browser peut contacter Internet **directement**.

**Erreurs utilisateur**. Loggin avec un compte identifié, réutilisation de pseudonymes, corrélation temporelle par les actions — beaucoup de dé-anonymisations historiques viennent d'erreurs d'OPSEC plus que d'attaques cryptographiques (Ulbricht, Cazes, beaucoup d'administrateurs de Hansa ou Silk Road 2.0).

## 5.5 Tor Browser et les bonnes pratiques

**Tor Browser** (basé sur Firefox ESR avec modifications majeures) est le client de référence. Il intègre Tor, configure les proxies correctement, active NoScript, définit des paramètres de confidentialité par défaut (pas de cookies tiers persistants, pas de WebRTC, canvas bloqué). Disponible pour Windows, macOS, Linux et Android (application officielle, sans Orbot). La version **16.0** date du 29 octobre 2026 : base Firefox ESR 153, réglages réorganisés, fin des systèmes x86 32 bits[^tb16]. iOS n'a pas de Tor Browser officiel (limitations App Store) mais Onion Browser est une alternative acceptable.

**Mode Safer / Safest** : Tor Browser offre trois niveaux de sécurité (Standard, Safer, Safest). **Safest** désactive JavaScript partout : le réglage par défaut d'une investigation, car les exploits connus contre Tor Browser passaient par JavaScript (Ch.30). Un changement de niveau n'est complet qu'après **redémarrage du navigateur**[^tb-niveaux].

**Tails** : distribution Linux live qui force tout le trafic à passer par Tor, est conçue pour ne pas laisser de trace sur la machine (hors stockage persistant activé par l'utilisateur). Le projet a rejoint le Tor Project en septembre 2024 ; version 7.19.1 en décembre 2026[^tails]. Usage recommandé pour les analystes travaillant sur des cas sensibles, et pour les journalistes/sources (Edward Snowden l'utilisait). Limites : un exploit pendant la session, un micrologiciel compromis ou une clé USB branchée ailleurs ruinent la garantie.

**Whonix** : architecture en deux VM (Whonix-Gateway qui fait le routage Tor, Whonix-Workstation où tournent les applications). L'isolation renforce la sécurité : si la workstation est compromise, elle ne voit pas l'IP réelle, connue de la seule Gateway. Il faut une seconde faille, de l'hyperviseur ou de la Gateway, pour l'obtenir.

## 5.6 Fil rouge — DARKSTREAM : préparation technique

> **🌐 DARKSTREAM — Épisode 3 : setup**
>
> Lucas prépare son environnement d'investigation. Protocole Athéna : **machine dédiée**, non reliée au réseau d'entreprise, allumée uniquement pour les sessions d'investigation. OS : Whonix, Gateway + Workstation dans VirtualBox, patchs à jour. Tor Browser en mode **Safest** (JavaScript désactivé par défaut). Outils : navigateur uniquement pour la première phase, captures faites **dans** la VM, hachées aussitôt et conservées telles quelles (Ch.28) ; seules les copies diffusées sont nettoyées.
>
> Lucas n'a **qu'un rôle : observer**. Un compte de lecture dédié si le forum l'exige, sans lien avec sa vie personnelle ni avec Athéna, sans message ni vote. Pas de galerie de personnages, pas d'achat, pas de droit d'entrée : payer un forum criminel ou solliciter un vendeur sort de la mission d'un prestataire privé (Ch.22). Un juriste d'Athéna valide le périmètre par écrit avant la première session.
>
> Ch.22 détaillera le cadre légal qui encadre cette préparation, Ch.23 l'OPSEC complète.

[^tor-size-2]: Tor Metrics, [nombre de relais et de ponts](https://metrics.torproject.org/networksize.html), consulté le 24 décembre 2026.
[^cgo]: Tor Project, [Counter Galois Onion](https://blog.torproject.org/introducing-cgo/), novembre 2025.
[^arti-2]: Tor Project, [Arti 2.5.0](https://blog.torproject.org/arti_2_5_0_released/), 30 juin 2026.
[^boystown]: Tor Project, [Is Tor still safe to use?](https://blog.torproject.org/tor-is-still-safe/), septembre 2024.
[^intersection]: [Attaque par intersection sur les circuits d'introduction](https://arxiv.org/abs/2602.23560), arXiv 2602.23560, 2026.
[^romcom]: ESET, [RomCom exploite des failles inédites de Firefox et de Windows](https://www.welivesecurity.com/en/eset-research/romcom-exploits-firefox-and-windows-zero-days-in-the-wild/), novembre 2024.
[^tb16]: Tor Project, [Tor Browser 16.0](https://blog.torproject.org/new-release-tor-browser-160/), 29 octobre 2026.
[^tb-niveaux]: Tor Project, [niveaux de sécurité](https://support.torproject.org/tor-browser/features/security-levels/).
[^tails]: Tails, [actualités et versions](https://tails.net/news/index.en.html).

---
