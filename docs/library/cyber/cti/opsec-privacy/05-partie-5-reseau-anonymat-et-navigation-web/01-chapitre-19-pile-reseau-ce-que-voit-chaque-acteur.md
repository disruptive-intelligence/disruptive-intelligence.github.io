---
title: 'Chapitre 19 — Pile réseau : ce que voit chaque acteur'
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 5 — Réseau, anonymat et navigation web
  - index.md
---

## 19.1 Anatomie d’une requête web

Tu tapes `https://example.org` dans ton navigateur. Voilà ce qui se passe, et ce qui fuit à chaque étape :

1. **Résolution DNS** : ton OS demande à un résolveur DNS l’adresse IP de `example.org`. Sans DNS chiffré, cette requête est en clair sur le réseau local et le FAI voit le nom de domaine.
1. **Établissement TCP** : connexion à l’IP du serveur. Visible : IP source, IP destination.
1. **Négociation TLS** : ton navigateur envoie un *ClientHello* contenant, entre autres, le **SNI** (Server Name Indication) — c’est-à-dire le nom de domaine que tu joins, *en clair*, même si tu utilises HTTPS. C’est pour permettre à un serveur hébergeant plusieurs sites de savoir lequel servir.
1. **Échange chiffré** : à partir de là, contenu chiffré.

Conséquence : même en HTTPS, ton FAI sait le plus souvent **quel site tu visites** (via DNS et SNI), juste pas *ce que tu fais* sur ce site.

## 19.2 DNS en clair : mouchard universel

Le DNS classique (port 53, UDP) est en clair. Toute personne sur le chemin (FAI, opérateur Wi-Fi, employeur sur réseau d’entreprise) voit chaque résolution. C’est trivial à intercepter, à enregistrer, à monétiser, à censurer.

## 19.3 DoH, DoT, DNSCrypt, DNSSEC

Trois protocoles modernes de DNS chiffré :

- **DoH (DNS over HTTPS)** : DNS dans des requêtes HTTPS. Avantage : indiscernable du trafic HTTPS normal, contournement de certains blocages. Inconvénient : nécessite un résolveur DoH configurable, parfois géré par un acteur centralisé (Cloudflare, Google, Quad9, NextDNS, DNS4EU).
- **DoT (DNS over TLS)** : DNS dans une connexion TLS dédiée sur port 853. Détectable comme « DNS chiffré » (donc bloquable spécifiquement) mais propre techniquement.
- **DNSCrypt** : alternative open source plus ancienne, support variable. Sa variante **Anonymized DNSCrypt** passe par un relais, qui sépare qui demande de ce qui est demandé. Côté DoH, l’équivalent est **Oblivious DoH** (RFC 9230), utilisé par iCloud Private Relay.
- **DNSSEC** : signe cryptographiquement les réponses DNS pour vérifier leur intégrité (pas leur confidentialité). Complémentaire, pas substitut.

**Choix du résolveur, situation en France fin 2026** : la justice française ordonne désormais aussi aux résolveurs DNS de bloquer des sites de diffusion sportive illicite. Cela a changé l’offre[^quad9] :

- **Quad9** (fondation suisse, sans journalisation d’adresses IP) a **quitté la France** le 24 novembre 2026 plutôt que d’appliquer ces blocages. Il ne répond plus aux utilisateurs situés en France.
- **Mullvad** a fermé son DNS public le 2 novembre 2026 ; son DNS reste utilisé à l’intérieur de son VPN.
- **Google** et **DNS4EU** appliquent les blocages ordonnés ; Cisco OpenDNS avait suspendu son service en France dès 2024.
- **Cloudflare** (1.1.1.1) est rapide et audité, mais concentre une part énorme du web. Sa politique de confidentialité change le 15 janvier 2027 (encadré ci-dessous).
- **FDN**, association française et fournisseur d’accès, ouvre son DoH et son DoT à tout le monde. Son DNS classique, lui, est réservé à ses membres depuis 2025[^fdn].
- **NextDNS** offre un filtrage personnalisable, avec un compte et des journaux réglables, que l’on peut couper.
- **Son propre résolveur** (AdGuard Home ou Pi-hole, avec Unbound) supprime l’intermédiaire, mais les requêtes partent alors de **ton adresse IP**, en clair vers les serveurs faisant autorité. Le montage est détaillé en 19.10.

> 🟧 **Cloudflare : ce qui change le 15 janvier 2027**[^cfdns]
>
> - **Retiré** : l’engagement de ne pas croiser les requêtes DNS avec d’autres données « d’une façon qui permettrait d’identifier » un utilisateur. Cloudflare le réaffirmait encore publiquement au printemps 2026.
> - **Maintenu** : le résolveur ne journalise pas de données personnelles, et ces données ne servent pas à identifier qui fait la requête.
> - **Déplacé** : la suppression des journaux sous 25 heures sort du texte général. Elle reste sur la page consacrée au résolveur, avec une exception : un échantillon d’au plus 0,05 % du trafic, adresse IP comprise, gardé pour le dépannage et la lutte contre les attaques.
> - **Ajouté** : les empreintes JA4 et les données DNS sont citées parmi les données réseau utilisées pour la sécurité. Ce passage est général : il ne dit pas que les requêtes envoyées à 1.1.1.1 y sont versées.
>
> **Lecture** : rien ne montre un croisement réel. Mais une promesse précise et vérifiable devient une promesse générale, chez un acteur qui voit déjà passer une grande part du web. L’application mobile 1.1.1.1 a sa propre politique, différente.

> 🟧 **À vérifier chez toi.** Mullvad Browser utilisait Quad9 par défaut. Depuis la France, il faut choisir un autre fournisseur dans les réglages de confidentialité, ou utiliser le DNS de ton VPN. Avec un VPN actif, le bon choix est presque toujours **le DNS du VPN** : un résolveur tiers te distingue des autres abonnés.

## 19.4 SNI et ECH

Même avec DNS chiffré, le **SNI** trahit ta destination. Le **ECH (Encrypted Client Hello)** chiffre le SNI dans le ClientHello TLS, en s’appuyant sur une clé publique du serveur récupérée via DNS (typiquement via un enregistrement HTTPS / SVCB).

**État du déploiement, fin 2026** : ECH est une norme depuis mars 2026 (RFC 9849)[^ech].

- **Navigateurs** : activé par défaut dans Chrome (depuis la version 117) et Firefox (depuis la 119), à condition que le site publie ses clés.
- **Serveurs** : le déploiement réel repose presque entièrement sur **Cloudflare**. Hors de ses clients, l’adoption reste marginale.
- **Limite 1** : le FAI voit toujours l’**adresse IP** de destination. ECH ne cache le nom du site que parmi tous ceux qui partagent cette adresse. Un site seul sur son IP reste identifiable.
- **Limite 2** : sans DNS chiffré, le nom fuit par la requête DNS, et un attaquant peut retirer la clé ECH de la réponse.
- **Limite 3** : ECH se repère, donc se bloque. La Russie bloque depuis novembre 2024 les connexions ECH vers Cloudflare.

**Bonne pratique** : garder les réglages par défaut du navigateur, activer le DNS chiffré, et vérifier l’effet réel sur une page de test ECH. Ne pas compter sur ECH pour cacher une visite sensible : c’est le rôle de Tor.

## 19.5 QUIC et HTTP/3

**QUIC** est un protocole de transport conçu par Google et standardisé par l’IETF (RFC 9000+) en 2021. Il remplace TCP+TLS pour les nouveaux usages : intégration native du chiffrement TLS 1.3, établissement de connexion en 1-RTT (voire 0-RTT), multiplexage sans head-of-line blocking, migration de connexion sans rupture (utile pour mobile en bascule Wi-Fi → 4G).

**HTTP/3** est HTTP au-dessus de QUIC. Adopté par Cloudflare, Google, Facebook, Akamai. Représente une part croissante du trafic web (de l’ordre d’un tiers des sites).

**Implications privacy** :

- **Plus difficile à observer en surface** que TCP/TLS classique : QUIC chiffre une partie des en-têtes de transport, pas seulement l’application.
- **Fingerprint** : QUIC introduit un nouveau vecteur de fingerprinting (paramètres de connexion, comportement). JA4, successeur de JA3, calcule une empreinte du client TLS, y compris sur QUIC. C’est grâce à elle qu’un site repère un script déguisé en navigateur, ou un navigateur qui ment sur son nom.
- **Blocage par DPI** : QUIC en UDP/443 est plus difficile à classifier que TCP/443. Certains États (Russie, Iran) ont périodiquement bloqué UDP/443 dans son ensemble.
- **Pour les VPN** : WireGuard est en UDP par nature ; ECH+QUIC complète le tableau de protocoles modernes.

## 19.6 Fuites IP : WebRTC, IPv6, captive portals

- **WebRTC** : protocole de communication temps réel (visio, voix) qui peut révéler ton IP réelle même derrière un VPN, parce qu’il négocie des connexions P2P. À désactiver ou contrôler dans le navigateur.
- **IPv6 mal géré** : ton VPN tunnelise peut-être seulement IPv4 ; les requêtes IPv6 contournent le tunnel. À tester. À forcer IPv4-only si le VPN ne gère pas bien IPv6.
- **Captive portals** (Wi-Fi hôtel, café) : le navigateur tente de joindre des URLs de test pour détecter le portail. Ces requêtes révèlent ta présence avant que tu sois authentifié.
- **mDNS** (multicast DNS) : annonce des services locaux. Peut fuiter le nom de ton machine sur le réseau local.

## 19.7 Ce que voit chacun

|Acteur                 |Voit                                                                    |Ne voit pas                              |
|-----------------------|------------------------------------------------------------------------|-----------------------------------------|
|**FAI** (sans VPN)     |IP, DNS (sauf DoH), SNI (sauf ECH), métadonnées (volumes, timing)       |Contenu HTTPS                            |
|**VPN**                |IP source réelle, IP destination, SNI (sauf ECH), métadonnées           |Contenu HTTPS                            |
|**Site visité**        |IP source (FAI ou VPN), User-Agent, fingerprint, cookies, contenu envoyé|Identité réelle si pas de compte connecté|
|**App mobile**         |Tout ce qu’elle demande comme permission + traffic                      |(selon permissions)                      |
|**Réseau Wi-Fi public**|Mêmes choses que FAI, sur ton trafic clair                              |Contenu HTTPS                            |

> 🟧 **Évolution récente : l’opérateur comme acteur AdTech**
>
> Les opérateurs télécoms ne sont pas seulement des transporteurs de trafic. Avec des initiatives comme Utiq, certains opérateurs européens cherchent à valoriser leur position dans l’infrastructure réseau pour proposer des identifiants publicitaires post-cookie. Cela ne signifie pas que l’opérateur lit le contenu HTTPS, mais cela rappelle qu’il dispose d’une position privilégiée : relation contractuelle avec l’abonné, attribution d’IP, connaissance du réseau d’accès, signaux mobiles, et capacité à participer à des mécanismes d’identification publicitaire sous consentement.

Cette table cadre toutes les décisions des chapitres suivants.

## 19.8 Corrélation par horaires, volumes, destinations

Au-delà des contenus, l’analyse statistique des métadonnées révèle énormément :

- Tu te connectes tous les jeudis à 22h à un même service (timing + destination = profil de comportement).
- Tu envoies un gros volume juste après avoir reçu un message (corrélation conversation/envoi).
- Tu ouvres une session de 3 heures sur Wikipedia (intérêt approfondi sur un sujet).

Cette analyse est faite à l’échelle massive par les FAI et les agences. Elle est à la base de la « surveillance par métadonnées » (cf. Ch 1).

## 19.9 Outils de diagnostic

- **dnsleaktest.com** : vérifie que tes requêtes DNS passent par où tu crois.
- **browserleaks.com** : audit complet (WebRTC, IPv6, fonts, canvas, etc.).
- **ipleak.net** : autre référence.
- **AmIUnique.org** : mesure le caractère unique de ton fingerprint navigateur (cf. Ch 23).
- **dnscheck.tools** : montre les résolveurs réellement utilisés et l’état de DNSSEC. **mullvad.net/check** : fuites DNS et WebRTC, utile même sans être client.

À tester systématiquement après installation d’un VPN, d’un navigateur, d’une config DNS.

## 19.10 Monter son propre DNS à la maison

**Le but** : ne plus confier la liste de ses recherches à un résolveur public, et bloquer publicités et pisteurs sur tous les appareils du foyer, y compris ceux où l’on ne peut rien installer, comme une télévision.

**Ce que ce n’est pas** : un outil d’anonymat. Les sites voient toujours l’adresse IP de la maison.

![Petite carte électronique Raspberry Pi Zero 2 W posée sur un fond clair](../../../../assets/opsec-privacy-raspberry-pi-zero-2w.webp)

*Un Raspberry Pi Zero 2 W suffit à faire tourner ce montage pour un foyer. Image : Anil Öztas, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Raspberry_Pi_Zero_2_W_--_2024_--_0008.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

**Trois briques, trois rôles.** **AdGuard Home** (ou **Pi-hole**) reçoit les requêtes des appareils et bloque les domaines indésirables. **Unbound** fait la résolution lui-même : il interroge la racine, puis l’extension, puis le serveur du domaine, et vérifie aussi les signatures DNSSEC. **WireGuard** permet au téléphone d’utiliser le tout à distance, en 4G ou 5G.

```mermaid
flowchart TD
    A["Ordinateur, TV,<br/>objets connectés"] --> C["AdGuard Home<br/>filtre"]
    B["Téléphone<br/>en 4G ou 5G"] -->|"tunnel WireGuard"| C
    C -->|"choix 1"| D["Unbound<br/>résout lui-même"]
    C -->|"choix 2, chiffré"| E["Résolveur DoH ou DoT<br/>FDN, NextDNS…"]
    D -->|"en clair"| F["Serveurs racine, extension,<br/>puis domaine"]
```


**Le choix à faire : à qui cacher ses requêtes ?**

|Montage|Le FAI lit les noms demandés ?|Qui voit toute la liste ?|Bloque la publicité ?|
|---|---|---|---|
|DNS de la box|Oui|Le FAI|Non|
|Résolveur public chiffré|Non|Le résolveur|Selon le service|
|AdGuard Home + Unbound|**Oui, en clair**|Le FAI, s’il regarde|Oui|
|AdGuard Home + résolveur chiffré|Non|Le résolveur|Oui|
|VPN avec son propre DNS|Non|Le VPN|Selon le service|

Il faut bien comprendre ce que change Unbound : **il supprime un intermédiaire, pas l’observateur**. Entre lui et les serveurs du domaine, rien n’est chiffré, car le chiffrement de ce trajet reste expérimental (RFC 9539). Unbound limite seulement ce que voient la racine et l’extension, en ne leur envoyant que la partie utile du nom[^unbound]. Et dans tous les cas sans VPN, le FAI voit l’adresse IP jointe et, le plus souvent, le nom du site dans le SNI (19.4).

**Les étapes :**

1. Choisir une machine **allumée en permanence** : Raspberry Pi, mini-PC ou NAS. Le Pi Zero 2 W n’a que le Wi-Fi ; un modèle avec prise réseau est plus stable.
1. Lui donner une **adresse fixe** sur le réseau local.
1. Installer AdGuard Home et Unbound dessus, puis déclarer Unbound comme **seul** serveur en amont.
1. Annoncer cette adresse à tous les appareils, par le DHCP de la box ou du routeur. Certaines box ne le permettent pas : on confie alors le DHCP à AdGuard Home, ou on règle chaque appareil.
1. Vérifier l’**IPv6** : beaucoup de box y annoncent leur propre DNS, et les appareils contournent alors le filtre.
1. Installer WireGuard et n’ouvrir sur la box que **son port UDP**. WireGuard ne répond pas à un inconnu : un scan ne le voit pas[^wg].
1. Tester avec dnscheck.tools : le résolveur affiché doit être **ta propre adresse IP**.

**Les erreurs qui coûtent cher :**

- **Ouvrir le port 53 sur Internet.** Un résolveur ouvert est vite trouvé et sert à amplifier des attaques par déni de service. L’interface d’administration ne s’expose pas non plus.
- **Mettre un résolveur public en « DNS secondaire ».** Ce n’est pas un secours : les appareils l’utilisent quand ils veulent, et le filtre fuit.
- **Garder des mois de journaux.** AdGuard Home enregistre ce que chaque membre du foyer consulte. Réduire la durée au minimum, masquer les adresses, et prévenir les personnes concernées.
- **Oublier la panne.** Si la machine s’arrête, plus rien ne s’ouvre à la maison. Noter comment revenir au DNS de la box.
- **Oublier les mises à jour.** C’est un serveur de plus à entretenir.

**Les limites** tiennent aux appareils autant qu’au montage. Une application ou une télévision peut embarquer son propre DoH et ignorer le réglage. Le blocage par nom de domaine ne retire pas non plus les publicités servies par le site lui-même, comme sur YouTube : on garde donc uBlock Origin dans le navigateur (Ch 24).

Un tunnel WireGuard vers chez soi fait enfin sortir le téléphone avec **l’adresse IP de la maison**. C’est utile sur un Wi-Fi public, mais cela ne remplace ni un VPN mutualisé, ni Tor.

**Quel montage choisir ?**

- **Débuter sans matériel** : DNS chiffré dans le navigateur et sur le téléphone. Android accepte un nom de serveur DoT dans « DNS privé ».
- **Autonomie et filtrage du foyer** : AdGuard Home + Unbound + WireGuard.
- **Cacher ses requêtes au FAI, en gardant le filtre** : AdGuard Home + résolveur chiffré, ou mieux (19.11). Quad9, souvent conseillé pour cela, ne répond plus en France.
- **Recherche sensible ou anonyme** : DNS du VPN, ou Tor Browser, qui résout les noms à la sortie du réseau Tor. Le DNS de la maison n’a rien à y faire.

## 19.11 Empêcher le FAI de lire ses requêtes DNS

**Le principe : quelqu’un voit toujours quelque chose.** Unbound seul supprime le résolveur public, mais laisse tout lire au FAI. Chiffrer vers un résolveur aveugle le FAI, mais informe le résolveur. On ne supprime pas l’observateur, on choisit lequel, ou on partage l’information entre deux acteurs.

**Deux fuites, pas une.** Le nom du site part dans la requête DNS, puis presque toujours dans le SNI (19.4). Chiffrer le DNS ferme la première. Seul un tunnel qui emporte **tout** le trafic, VPN ou Tor, ferme les deux.

|Montage|Ce que le FAI voit encore|Qui peut lire les requêtes|
|---|---|---|
|**Unbound seul**|Tous les noms, en clair|Le FAI|
|**1. Résolveur chiffré** (DoT ou DoH)|Adresses IP et SNI|Le résolveur, avec ton adresse IP|
|**2. Relais anonymisé** (dnscrypt-proxy)|Adresses IP et SNI|Le résolveur, **sans** ton adresse IP|
|**3. Unbound sur un serveur loué**|Adresses IP et SNI, si seul le DNS y passe|L’hébergeur|
|**4. VPN sur tout le trafic**|Un tunnel, des volumes, des horaires|Le VPN|
|**5. Tor Browser**|Une connexion à Tor|Le nœud de sortie, sans savoir qui demande|

**1. Résolveur chiffré.** Le plus simple : AdGuard Home envoie ses requêtes en DoT ou DoH à FDN ou NextDNS. Unbound sait aussi le faire, mais il devient alors un simple relais avec mémoire : il ne résout plus lui-même.

**2. Relais anonymisé.** Le programme **dnscrypt-proxy** se place derrière AdGuard Home. Il chiffre la requête pour le résolveur, mais la confie à un relais[^relais].

- Le relais connaît ton adresse IP, pas la question. Le résolveur connaît la question, pas ton adresse IP.
- La protection tombe si les deux appartiennent au même opérateur : les choisir **différents**.
- Deux techniques : **Anonymized DNSCrypt**, le plus fourni en relais, et **Oblivious DoH**, dont la liste publique ne compte que trois relais fin 2026.

**3. Serveur loué.** Unbound tourne chez un hébergeur, et la maison le rejoint par WireGuard. Le FAI ne lit plus les requêtes. Mais le serveur est loué à ton nom, et son adresse IP ne sert qu’à toi.

**4. VPN sur tout le trafic.** C’est la seule option de la maison qui cache aussi le SNI et les adresses IP. Le tunnel se monte sur le routeur (22.7), AdGuard Home filtre, puis envoie ses requêtes au DNS du VPN.

- **Garder Unbound derrière le VPN** est possible, mais à tester. Des utilisateurs de Mullvad rapportent que leurs requêtes DNS sont redirigées vers le résolveur du VPN, ce qui empêche Unbound de travailler[^vpndns].
- **Régler la coupure** : si le tunnel tombe, rien ne doit repartir en clair par le FAI.
- **Prévoir des exceptions** : les services de vidéo et certaines banques refusent les adresses de VPN. Les laisser sortir en direct est un choix raisonnable.

**5. Tor Browser.** Rien à régler : le nom est résolu à la sortie du réseau Tor. Il ne protège que ce qui passe par lui, pas le reste de l’ordinateur.

**Quel choix ?**

- **Meilleur résultat à la maison** : VPN sur le routeur + AdGuard Home + DNS du VPN.
- **Sans VPN** : AdGuard Home + dnscrypt-proxy avec relais.
- **Autonomie avant tout** : Unbound seul, en acceptant que le FAI puisse lire.
- **Recherche sensible** : Tor Browser, quel que soit le montage de la maison.

## 19.12 Autonomie, confidentialité, anonymat : trois buts différents

- **Autonomie** : « Est-ce que ça marche encore si ce fournisseur ferme, change ses règles ou me coupe ? » Quad9, Mullvad et Cloudflare ont chacun changé la donne pour leurs utilisateurs en moins de trois mois.
- **Confidentialité** : « Qui peut lire ? »
- **Anonymat** : « Peut-on savoir que c’est moi ? »

**Gagner sur l’un peut faire perdre sur l’autre.** Un serveur à la maison rend autonome, mais il porte ton adresse IP et parfois un nom de domaine à ton nom. Un VPN mutualisé cache mieux, mais rend dépendant.

**Ce qui se reprend en main, du plus simple au plus lourd :**

|Service|Version autonome|Le prix à payer|
|---|---|---|
|Mots de passe|KeePassXC, un simple fichier chiffré (29.7)|Synchroniser et sauvegarder soi-même|
|Synchronisation de fichiers|Syncthing, d’appareil à appareil (30.7)|Un appareil doit être allumé en face|
|DNS et filtrage|AdGuard Home + Unbound (19.10)|Une machine allumée en permanence|
|Accès à distance|WireGuard vers chez soi|Un port ouvert, un accès à tenir à jour|
|Routeur|OpenWrt ou OPNsense derrière la box (22.7)|Temps d’apprentissage|
|IA|Modèle local (34.4)|Matériel, qualité moindre|
|Cloud familial|Nextcloud (30.6)|Vraie administration, correctifs rapides|

**À ne pas reprendre soi-même** : l’e-mail. Les grands fournisseurs classent facilement en indésirable les messages d’un petit serveur, et une panne coupe la récupération de tous les comptes. Un fournisseur sérieux avec **son propre nom de domaine** suffit : on peut en changer sans changer d’adresse (Ch 27).

**Les règles :**

1. Un service à la fois, tenu trois mois avant le suivant.
1. Rien d’exposé sur Internet, sauf le port WireGuard. Tout le reste passe par lui.
1. Une sauvegarde **testée**, hors de la maison.
1. Une page de papier qui explique à un proche comment tout arrêter et revenir à la box.

[^quad9]: TorrentFreak, [Quad9 exits France](https://torrentfreak.com/quad9-exits-france-as-expired-piracy-order-lingers-at-google-and-isps/), novembre 2026 ; Mullvad, [Shutting down our public encrypted DNS servers](https://mullvad.net/en/blog/shutting-down-our-public-encrypted-dns-servers-and-sponsoring-quad9-instead), 2026.
[^ech]: IETF, [RFC 9849, TLS Encrypted Client Hello](https://www.rfc-editor.org/rfc/rfc9849), mars 2026 ; mesure du déploiement : [IFIP Networking 2026](https://dl.ifip.org/db/conf/networking/networking2026/1571261276.pdf).

[^cfdns]: Cloudflare, [politique en vigueur jusqu’au 14 janvier 2027](https://www.cloudflare.com/privacypolicy/) et [politique applicable au 15 janvier 2027](https://www.cloudflare.com/privacypolicy-update/), comparées le 27 décembre 2026 ; [engagements propres à 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/) ; [examen de confidentialité 2026](https://blog.cloudflare.com/1111-privacy-examination-2026) ; [annonce des nouvelles conditions](https://blog.cloudflare.com/terms-and-privacy-policy-update/).
[^fdn]: FDN, [Résolveurs DNS ouverts](https://www.fdn.fr/actions/dns/), consulté le 27 décembre 2026.
[^unbound]: Pi-hole, [Unbound, le résolveur récursif](https://docs.pi-hole.net/guides/dns/unbound/) ; NLnet Labs, [réglages d’Unbound](https://unbound.docs.nlnetlabs.nl/en/latest/manpages/unbound.conf.html) ; IETF, [RFC 9539](https://www.rfc-editor.org/rfc/rfc9539), 2024 ; comparaison des filtres : [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome).
[^wg]: WireGuard, [Protocol & Cryptography](https://www.wireguard.com/protocol/).

[^relais]: DNSCrypt, [Anonymized DNS](https://github.com/DNSCrypt/dnscrypt-proxy/wiki/Anonymized-DNS) et [relais ODoH publics](https://github.com/DNSCrypt/dnscrypt-resolvers/blob/master/v3/odoh-relays.md), consultés le 27 décembre 2026 ; IETF, [RFC 9230](https://www.rfc-editor.org/rfc/rfc9230), 2022.
[^vpndns]: Témoignages d’utilisateurs, non confirmés par une documentation officielle : [forum Netgate](https://forum.netgate.com/post/1029291).

-----
