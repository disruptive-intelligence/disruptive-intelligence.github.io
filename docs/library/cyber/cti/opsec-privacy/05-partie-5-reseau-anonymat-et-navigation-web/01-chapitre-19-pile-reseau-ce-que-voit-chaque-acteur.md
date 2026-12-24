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
- **DNSCrypt** : alternative open source plus ancienne, support variable. Sa variante **Oblivious DoH** sépare qui demande de ce qui est demandé, comme iCloud Private Relay.
- **DNSSEC** : signe cryptographiquement les réponses DNS pour vérifier leur intégrité (pas leur confidentialité). Complémentaire, pas substitut.

**Choix du résolveur, situation en France fin 2026** : la justice française ordonne désormais aussi aux résolveurs DNS de bloquer des sites de diffusion sportive illicite. Cela a changé l’offre[^quad9] :

- **Quad9** (fondation suisse, sans journalisation d’adresses IP) a **quitté la France** le 24 novembre 2026 plutôt que d’appliquer ces blocages. Il ne répond plus aux utilisateurs situés en France.
- **Mullvad** a fermé son DNS public en septembre 2026 ; son DNS reste utilisé à l’intérieur de son VPN.
- **Google** et **DNS4EU** appliquent les blocages ordonnés ; Cisco OpenDNS avait suspendu son service en France dès 2024.
- **Cloudflare** est rapide et audité, mais concentre une part énorme du web.
- **NextDNS** offre un filtrage personnalisable, avec un compte et des journaux réglables.
- **Son propre résolveur** (Pi-hole + Unbound) supprime l’intermédiaire, mais les requêtes partent alors de **ton adresse IP**, en clair vers les serveurs faisant autorité.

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

[^quad9]: TorrentFreak, [Quad9 exits France](https://torrentfreak.com/quad9-exits-france-as-expired-piracy-order-lingers-at-google-and-isps/), novembre 2026 ; Mullvad, [Shutting down our public encrypted DNS servers](https://mullvad.net/en/blog/shutting-down-our-public-encrypted-dns-servers-and-sponsoring-quad9-instead), 2026.
[^ech]: IETF, [RFC 9849, TLS Encrypted Client Hello](https://www.rfc-editor.org/rfc/rfc9849), mars 2026 ; mesure du déploiement : [IFIP Networking 2026](https://dl.ifip.org/db/conf/networking/networking2026/1571261276.pdf).

-----
