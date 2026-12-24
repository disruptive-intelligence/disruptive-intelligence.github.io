---
title: Chapitre 7 — I2P, Freenet et réseaux alternatifs
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie II — Infrastructures techniques et anonymat
  - index.md
---

Tor n'est pas le seul darknet. Plusieurs réseaux alternatifs coexistent, avec des propriétés différentes. Pour un analyste CTI, leur connaissance est utile : certains acteurs migrent vers ces réseaux quand Tor devient trop surveillé ou quand ils cherchent des propriétés spécifiques.

## 7.1 I2P (Invisible Internet Project)

**I2P** ([geti2p.net](https://geti2p.net/fr/)) est un darknet développé depuis 2003, conçu pour les communications peer-to-peer dans un réseau fermé (contrairement à Tor qui permet aussi de sortir vers l'Internet clearnet).

**Architecture — « garlic routing »** : variation de l'onion routing où plusieurs messages sont **regroupés en ail** (garlic) avant d'être chiffrés. Cette approche offre des propriétés d'obfuscation du trafic différentes.

**Tunnels unidirectionnels** : contrairement à Tor qui utilise des circuits bidirectionnels, I2P utilise des tunnels séparés pour l'entrée et la sortie. Un serveur a ses tunnels entrants, un client a ses tunnels sortants — cette séparation complique l'analyse de trafic.

![Tunnels entrants et sortants entre Alice, Bob, Charlie et Dave](../../../../assets/dark-web-i2p-tunnels.webp)

*Les tunnels d’I2P : en rose ceux qui sortent, en vert ceux qui entrent. L’aller et le retour ne passent jamais par le même chemin. Image : I2P Team, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:I2P_network_topology.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Distribution peer-to-peer** : I2P n'a pas de directory authorities centraux (contrairement aux 9 directory authorities Tor). Chaque nœud participe au routage. Cette décentralisation renforce la résilience mais complique le bootstrap.

**Terminologie propre** : les sites sur I2P s'appellent des **eepsites** et utilisent des adresses en `.i2p` (par exemple `stats.i2p`, `i2p-projekt.i2p`).

**Usages**. I2P est moins populaire que Tor — réseau plus petit (15 000 à 20 000 machines par jour en temps normal selon un de ses acteurs[^kimwolf]), interface moins accessible, écosystème applicatif restreint. Les forums cybercriminels russophones maintiennent souvent un miroir I2P en plus de leur .onion, par résilience. Certains acteurs préfèrent I2P pour des communications ciblées où Tor est perçu comme trop surveillé (perception plutôt qu'évidence technique).

**Exemple concret** : IndustrialLeaks (le forum fictif de DARKSTREAM) mentionne un miroir I2P. C'est un pattern typique — un forum sérieux maintient deux points d'entrée indépendants pour résilience face aux saisies.

**Attaques et limites**. I2P a été moins étudié académiquement que Tor, et moins attaqué publiquement — mais les propriétés de sécurité sont similaires. La décentralisation peut être un faux confort : un adversaire qui participe en masse au réseau (attaque Sybil) peut le dégrader ou menacer l'anonymat. **C'est arrivé** : le 3 février 2026, le botnet Kimwolf a tenté d'y connecter environ 700 000 appareils infectés, pour s'en servir de canal de secours, et a rendu I2P presque inutilisable[^kimwolf].

## 7.2 Freenet / Hyphanet

**Freenet**, lancé en 2000 par Ian Clarke, est l'un des plus anciens darknets. Depuis 2023, **deux projets** se partagent l'histoire : le réseau d'origine, décrit ici, s'appelle **Hyphanet**[^hyphanet] ; le nom Freenet désigne un **nouveau réseau**, entièrement réécrit, en service depuis 2026[^freenet-neuf] et qui ne promet pas le même anonymat. Modèle radicalement différent de Tor et I2P : **stockage distribué**.

**Principe** : les utilisateurs contribuent de l'espace disque local au réseau. Les contenus publiés sont **chiffrés et dispersés** sur les machines des utilisateurs, sans qu'aucune ne connaisse l'intégralité d'un contenu. Les contenus populaires sont automatiquement répliqués ; les contenus oubliés s'effacent.

![Une requête passe de nœud en nœud jusqu’au détenteur de la donnée, puis revient](../../../../assets/dark-web-freenet-requete.webp)

*Une requête Freenet, de A jusqu’à D. Chaque nœud ne connaît que ses voisins : aucun ne sait qui a posé la question. Image : contributeurs de Wikimedia, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Freenet_Request_Sequence_ZP.svg), domaine public.*

**Propriétés** :

- **Résistance à la censure** : supprimer un contenu de Freenet est très difficile — il faudrait saisir toutes les machines qui en hébergent un fragment.
- **Déni plausible** : un utilisateur hébergeant des fragments chiffrés peut plausiblement ignorer ce qu'il héberge.
- **Usage principal** : publication de contenu (sites statiques, blogs, fichiers) plutôt que communication en temps réel.

**Opennet vs Darknet** : Freenet offre deux modes. **Opennet** : tout nœud peut rejoindre. **Darknet** (« friend-to-friend ») : vous n'êtes connecté qu'à des nœuds opérés par des personnes que vous connaissez — résilience maximale mais effet réseau limité.

**Usages criminels** : Freenet a historiquement été un canal de diffusion de CSAM, raison pour laquelle de nombreuses opérations de police l'ont visé. Les enquêteurs y participent avec des nœuds modifiés et estiment statistiquement si un voisin **demande** un fichier ou ne fait que relayer ; la fiabilité de cette méthode est contestée devant les tribunaux.

**Population** : très modeste par rapport à Tor. Usage résiduel, plutôt activiste/libertaire que cybercriminel organisé.

## 7.3 ZeroNet, Lokinet et autres

**ZeroNet** : réseau décentralisé basé sur Bitcoin (identité et signature via clés Bitcoin) et BitTorrent (hosting distribué). Développement arrêté de fait depuis plusieurs années ; sans Tor en complément, il exposait l'IP des participants.

**Lokinet** : darknet associé à la cryptomonnaie Loki/Oxen, basé sur une architecture type onion routing mais incentivée par la crypto. Usage limité, écosystème jeune.

**Yggdrasil, cjdns** : réseaux expérimentaux de mesh networking, pas spécifiquement orientés anonymat mais parfois utilisés comme alternatives.

**GNUnet** : projet académique de longue date, très peu déployé en pratique.

**Matrix fédéré** : pas un darknet à proprement parler, mais Matrix (protocole de messagerie fédéré) est parfois utilisé sur Tor pour des communications chiffrées de groupe. **Session**, née de l'écosystème Oxen, a quitté Lokinet et Oxen en 2025 pour son propre réseau de nœuds ; en 2026, l'équipe a été réduite et le développement repris par Gnosis Guild[^session] (Ch.13).

## 7.4 Pourquoi la multiplicité des darknets ?

Aucun darknet ne domine totalement. Les raisons de la coexistence :

- **Préférences techniques** : Tor pour latence modérée + grande communauté ; I2P pour architectures peer-to-peer ; Freenet pour publication résistante.
- **Segmentation communautaire** : certains acteurs préfèrent se concentrer là où ils sont connus.
- **Redondance** : les opérateurs sérieux maintiennent souvent deux ou trois points d'entrée (.onion, .i2p, parfois un domaine classique). Ces entrées mènent souvent au **même serveur** : elles protègent d'une panne ou d'un blocage, pas d'une saisie du serveur.
- **Évolution défensive** : quand un darknet devient intensément surveillé (perception), une partie de la population migre.

Pour l'investigateur CTI, l'implication pratique : **toujours vérifier si un service cible a un miroir sur un autre darknet**. Après une saisie, un miroir encore actif se lit de deux façons : serveur distinct qui survit, ou **leurre**. Dans le doute, observer sans se connecter à un compte.

[^kimwolf]: Krebs on Security, [le botnet Kimwolf submerge I2P](https://krebsonsecurity.com/2026/02/kimwolf-botnet-swamps-anonymity-network-i2p/), février 2026.
[^hyphanet]: [Freenet devient Hyphanet](https://www.hyphanet.org/freenet-renamed-to-hyphanet.html), 2023.
[^freenet-neuf]: Slashdot, [le nouveau réseau Freenet est en service](https://tech.slashdot.org/story/26/03/15/0512246/), mars 2026.
[^session]: It's FOSS, [Session change d'équipe et de modèle](https://itsfoss.com/news/session-fold-token-swap/), 2026.

---
