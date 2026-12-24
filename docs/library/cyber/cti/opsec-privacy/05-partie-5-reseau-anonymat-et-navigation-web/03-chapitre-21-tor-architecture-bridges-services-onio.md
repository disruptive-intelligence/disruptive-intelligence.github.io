---
title: 'Chapitre 21 — Tor : architecture, bridges, services onion, OPSEC'
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 5 — Réseau, anonymat et navigation web
  - index.md
---

> **Niveau de posture (cf. Ch 2.6)** : Tor n’est *pas* requis au Niveau 1 (la majorité des lecteurs n’en ont pas besoin pour leur posture quotidienne). Au Niveau 2, Tor Browser est utilisé ponctuellement pour navigation anonyme (recherches sensibles, accès à services onion légitimes, premières prises de contact source). Au Niveau 3, Tor devient routage par défaut pour certaines identités via Whonix, avec bridges et transports obfusqués si l’environnement le requiert. Tor n’est pas toujours protecteur — l’utiliser depuis un environnement qui t’identifie localement peut être contre-productif (cf. cas Eldo Kim, Annexe 8.2).

## 21.1 Architecture Tor en bref

Tor (The Onion Router) route ton trafic à travers **trois relais successifs** :

1. **Guard** : connaît ton IP réelle mais pas la destination.
1. **Middle** : ne connaît ni l’origine ni la destination.
1. **Exit** : connaît la destination mais pas l’origine.

![Circuit Tor : client, guard, middle, exit, serveur](../../../../assets/opsec-privacy-circuit-tor.webp)

*Les trois relais. Chacun ne connaît que ses deux voisins. Image : Tga.D, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tor_Circuit_Diagram.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Chaque couche est chiffrée de manière à ce qu’aucun relais individuel n’ait l’image complète. C’est l’essence du *onion routing*.

## 21.2 Limites du modèle

- **Corrélation de trafic** : un adversaire qui observe à la fois l’entrée *et* la sortie peut relier les deux par l’analyse des volumes et des horaires. C’est la principale limite de Tor face à un État.
- **Le cas concret, à connaître.** En 2024, des journalistes allemands ont révélé que la police allemande avait surveillé des relais Tor pendant des mois et démasqué des administrateurs de la plateforme pédocriminelle *Boystown* par analyse temporelle, jusqu’à trouver leur nœud d’entrée. Ils utilisaient la messagerie Ricochet dans une version **ancienne**, sans protection contre cette recherche du nœud d’entrée. Le Tor Project a répondu que les versions à jour intègrent cette défense (*vanguards*).
- **Les services onion sont plus exposés que les visiteurs** : ils restent en ligne longtemps et répondent à qui les sollicite, donc on peut provoquer du trafic pour le suivre. Plusieurs travaux de 2026 vont dans ce sens. Pour une source, un service éphémère (OnionShare ouvert une heure) vaut mieux qu’un service permanent.
- **Relais malveillants en nombre** : un acteur surnommé KAX17 a exploité jusqu’à plusieurs centaines de relais entre 2017 et 2021. Le réseau les expulse, mais après coup.
- **Exit malveillant** : un nœud de sortie peut espionner le trafic non chiffré qui passe par lui. D’où : **toujours HTTPS** sur Tor.
- **Performances** : latence élevée, débit limité. Tor n’est pas pour le streaming.

**Ce qui s’est amélioré** : depuis Tor 0.4.9 (février 2026), clients et relais peuvent négocier un nouveau chiffrement des circuits, **Counter Galois Onion**. Il empêche un relais malveillant de marquer le trafic pour le reconnaître plus loin[^cgo]. Comme toujours, seul un Tor Browser à jour en profite.

## 21.3 Bridges et transports obfusqués

Dans les pays qui bloquent Tor (Chine, Iran, Russie, etc.), les IPs publiques des relais Tor sont bannies. Les **bridges** (relais non publiés) permettent un point d’entrée alternatif. Les **transports obfusqués** déguisent le trafic Tor en autre chose :

- **obfs4** : trafic sans signature reconnaissable. Le plus déployé. Sa faiblesse : un trafic qui ne ressemble à *rien* peut lui-même être bloqué, comme l’a fait la Chine.
- **WebTunnel** : imite une connexion HTTPS ordinaire vers un vrai site web. Le meilleur choix là où seuls les sites « normaux » passent.
- **Snowflake** : passe par des proxys de volontaires en WebRTC, qui changent sans cesse. Facile à lancer, débit variable.
- **meek** : trafic déguisé en connexion vers un grand hébergeur. Très lent, à garder en dernier recours ; plusieurs hébergeurs ont fermé cette possibilité.

Pour obtenir des bridges : `bridges.torproject.org`, ou via email (`bridges@torproject.org`), ou via le bot Telegram `@GetBridgesBot`. Plus simple : Tor Browser > Paramètres > Connexion > **Assistance à la connexion**, qui choisit selon le pays. Prépare tes ponts **avant** d’entrer dans un pays qui bloque Tor.

## 21.4 Services onion v3

Les **services onion** (anciennement « hidden services ») permettent à un serveur d’être accessible *uniquement* via Tor, sous une adresse `.onion`. L’adresse onion est dérivée de la clé publique du serveur. Avantages :

- **Anonymat du serveur**, pas seulement du client.
- **Authentification cryptographique** intégrée : pas besoin de TLS pour vérifier qu’on parle au bon serveur (l’adresse onion *est* la clé). Encore faut-il avoir la **bonne** adresse : les copies aux adresses presque identiques sont l’arnaque la plus courante. La prendre sur le site officiel, puis l’enregistrer.
- **Pas de sortie sur le réseau public** : le trafic ne passe pas par un exit node.

Usages : SecureDrop (Ch 28), partage de fichiers OnionShare, sites publiquement militants en environnement hostile (Facebook, NY Times et BBC ont des miroirs onion).

## 21.5 OPSEC Tor

Tor *peut* être cassé par mauvais usage applicatif :

- **Ne pas mélanger** : tu ne te connectes pas à ton compte Gmail nominal via Tor. Ça ne sert à rien et ça t’identifie.
- **Tor Browser uniquement** : ne pas utiliser Tor avec Firefox normal, qui n’a pas le hardening fingerprint nécessaire (cf. Ch 24).
- **Niveau de sécurité** : le régler sur « Le plus sûr » (JavaScript coupé) pour un usage sensible. Presque tous les cas connus d’utilisateurs démasqués par la technique sont passés par une faille du navigateur, pas par le réseau. N’ajouter aucune extension.
- **Ne pas ouvrir en ligne un fichier téléchargé** : un document Office ou PDF peut charger une image distante **hors de Tor** et livrer ton adresse IP. L’ouvrir hors connexion, dans Tails, une VM coupée du réseau ou Dangerzone.
- **Ne pas redimensionner ni maximiser** la fenêtre sans raison : la taille sert d’empreinte. Tor Browser ajoute des marges grises pour limiter l’effet.
- **Time zone** : Tor Browser force UTC ; si tu modifies, tu te révèles.
- **Identité dans le contenu** : tu peux être anonyme techniquement mais écrire « moi journaliste à Bruxelles 35 ans », ce qui annule l’effort.

## 21.6 Tor seul, VPN+Tor, Tor+VPN

Configurations possibles et leurs implications :

- **Tor seul** : configuration standard, recommandée pour la plupart.
- **VPN avant Tor (VPN→Tor)** : ton FAI voit un VPN, pas Tor ; le VPN voit que tu utilises Tor ; le nœud d’entrée voit l’IP du VPN. Utile si le simple usage de Tor te signale (réseau d’entreprise, campus, pays hostile) et si le VPN n’est pas à ton nom. Un pont obfusqué rend le même service sans intermédiaire commercial.
- **Tor avant VPN (Tor→VPN)** : presque toujours **mauvaise idée**. Casse le modèle Tor, identifie tes sessions au VPN.

**Recommandation** : Tor seul, ou Tor avec bridges si environnement bloquant.

## 21.7 Tests de fuite

- **check.torproject.org** : valide que tu es bien sur Tor.
- **dnsleaktest** depuis Tor Browser : valide que DNS passe par Tor.
- **AmIUnique** : pour vérifier le fingerprint.

## 21.8 Cas d’utilisateurs démasqués

- **Eldo Kim**, étudiant Harvard 2013 : envoie une fausse alerte à la bombe via Tor + Guerrilla Mail. Identifié parce qu’il figurait parmi les rares personnes connectées à Tor depuis le réseau de l’université à ce moment-là. Cf. Annexe 8.
- **Ross Ulbricht** : son arrestation ne tient *pas* à un cassage de Tor, mais à une erreur OPSEC (pseudonyme de la première publicité du site réutilisé dans une annonce donnant son adresse Gmail). Cf. Annexe 8.

Leçon constante : **le plus souvent, Tor tient et c’est l’OPSEC qui casse**. Quand Tor lui-même a cédé, l’adversaire était un État patient, face à une cible qui restait longtemps en ligne avec un logiciel ancien.

## 21.9 *Fil rouge* — Anya publie via Tor

Anya V., opposante russe en exil à Berlin, publie ses analyses politiques sur un blog. Stack : Tor Browser sur un laptop dédié, hébergement chez un fournisseur acceptant Tor, paiement en cryptomonnaies achetées en Allemagne. Pseudonymat stable mais isolation stricte de son identité civile berlinoise. Elle n’ouvre la boîte mail du blog que par Tor, et seulement depuis cet appareil. Elle rédige hors connexion et publie à des heures **variables**, en différé : des publications toujours à la même heure dessineraient son fuseau et son rythme de vie. Elle ne commente jamais un événement auquel elle a assisté le jour même.

[^cgo]: Tor Project, [Counter Galois Onion](https://blog.torproject.org/introducing-cgo/), novembre 2025.

-----
