---
title: Chapitre 22 — Wi-Fi, Bluetooth, cellulaire, MAC, IMSI
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 5 — Réseau, anonymat et navigation web
  - index.md
---

## 22.1 Le téléphone éteint qui n’est pas éteint

**Mode avion** : sur les appareils récents, il coupe bien l’émission vers le réseau mobile. Mais il ne coupe pas tout : le Wi-Fi et le Bluetooth peuvent rester ou être réactivés, le GPS continue de recevoir, et les applications enregistrent la position pour l’envoyer plus tard. Et il repose sur un logiciel, qu’un spyware peut simuler.

**Éteint n’est pas toujours silencieux** :

- **iPhone 11 et suivants** : après extinction, le téléphone reste localisable plusieurs heures par le réseau Localiser (Bluetooth). C’est annoncé sur l’écran d’extinction : « iPhone localisable après l’arrêt ». Toucher cette ligne permet de le désactiver, à chaque fois ; ou couper « Réseau Localiser » dans les réglages du compte.
- **Pixel 8 et suivants** : même principe avec Localiser de Google, réglable dans Sécurité > Localisateur.

**Pochette Faraday** : elle bloque les ondes si elle est de qualité et bien fermée. Teste-la : appelle le téléphone, puis vérifie qu’un message Wi-Fi n’arrive pas. Deux pièges : le téléphone cherche le réseau à pleine puissance et se vide ; et la disparition puis la réapparition du signal, **au même endroit et à la même heure** que celles d’une autre personne, est en soi un indice. Le plus sûr reste de laisser le téléphone ailleurs.

## 22.2 IMSI catchers et générations cellulaires

Un **IMSI catcher** (Stingray, DRT box, Hailstorm) simule une antenne-relais légitime. Le téléphone du sujet, par fonctionnement normal du protocole cellulaire, se connecte à l’antenne offrant le meilleur signal sans authentifier en retour cette antenne — c’est l’asymétrie d’authentification historique du GSM. L’IMSI catcher capture les IMSI (identifiants SIM) des téléphones présents, peut downgrader la connexion vers du 2G (où le chiffrement est faible ou absent), et selon les variantes, intercepter ou injecter des SMS/appels.

![IMSI-catcher exposé dans un musée : deux antennes, un boîtier radio et un ordinateur portable](../../../../assets/opsec-privacy-imsi-catcher.webp)

*Un IMSI-catcher fonctionnel fabriqué par un amateur, exposé au Musée allemand des techniques de Berlin : deux antennes, un boîtier radio, un ordinateur. Image : 1971markus, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IMSI-Catcher.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Génération par génération** :

- **2G (GSM)** : authentification du téléphone par le réseau, *pas* d’authentification du réseau par le téléphone. IMSI catcher trivial. Chiffrement A5/1 et A5/2 cassables.
- **3G (UMTS)** : authentification mutuelle introduite. L’IMSI catcher doit forcer un retour vers la 2G ou exploiter des failles.
- **4G (LTE)** : authentification mutuelle. IMSI catchers 4G existent mais plus complexes (capture du TMSI plutôt que de l’IMSI dans certaines configurations).
- **5G NSA (Non Standalone)** : architecture mixte qui réutilise le cœur 4G ; pas de réelle protection IMSI supplémentaire en pratique.
- **5G SA (Standalone)** : chiffre l’IMSI (devenu SUPI) à l’aide d’une clé publique du réseau (SUCI). Réellement protecteur si l’opérateur déploie en mode SA, ce qui reste partiel en Europe (déploiement progressif 2024-2026, plus avancé en Asie).

**La 2G en France, fin 2026.** Orange, SFR et Bouygues Telecom éteignent leur 2G en métropole d’ici la mi-décembre 2026 ; la 3G suivra entre 2028 et 2029[^arcep2g]. Attention à la conclusion : que l’opérateur n’émette plus en 2G **n’empêche pas** une fausse antenne d’en émettre. Tant que ton téléphone accepte la 2G, il peut s’y accrocher. Les « SMS blasters », fausses antennes 2G placées dans des voitures pour envoyer des SMS d’hameçonnage, ont déjà été utilisés à Paris. C’est donc sur le **téléphone** qu’il faut couper la 2G.

**Usages documentés des IMSI catchers** : forces de l’ordre (US, Allemagne, France pour terrorisme et certaines enquêtes graves, Suisse, etc.), services de renseignement, criminalité organisée (cas documentés, notamment au Mexique). Déploiement sur manifestations rapporté en plusieurs pays. ACLU et La Quadrature du Net ont documenté l’usage en juridictions diverses.

**Détection** :

- **Rayhunter** (EFF) : logiciel libre à installer sur un petit routeur 4G d’occasion. Il analyse les échanges avec les antennes et signale les comportements anormaux, dont la rétrogradation vers la 2G. C’est l’outil de référence en 2026, avec des limites : faux positifs, et pas de détection d’un équipement 5G natif.
- **Android 16 et plus** : une page « Sécurité du réseau mobile » peut prévenir quand un réseau demande l’identifiant de l’appareil ou n’est pas chiffré. Elle n’apparaît que sur les modèles dont le modem le permet[^android2g].
- AIMSICD est abandonné et SnoopSnitch exige un vieux téléphone rooté : ne plus compter dessus.
- iPhone : pas d’alerte accessible à l’utilisateur.

**Défenses** :

- **Couper la 2G** :
    - Android : Paramètres > Réseau et Internet > SIM > désactiver « Autoriser la 2G » (les appels d’urgence restent possibles). Automatique avec la Protection avancée.
    - iPhone : pas d’interrupteur séparé ; le **mode Isolement** coupe la 2G et la 3G.

- Vérifier si l’opérateur propose 5G SA et basculer si possible.
- Laisser le téléphone ailleurs, ou l’éteindre et le mettre en pochette Faraday **avant** d’arriver dans la zone.
- Pour profils Niveau 3 : usage d’un téléphone sans SIM (Wi-Fi only via routeur de voyage VPN), ou téléphone secondaire. Un second téléphone ne vaut que s’il ne se trouve **jamais allumé au même endroit** que le premier : deux appareils qui voyagent ensemble se relient en quelques jours.

## 22.3 MAC randomization

L’adresse MAC d’une interface réseau (Wi-Fi, Bluetooth) est en théorie unique et permanente. Les OS modernes la **randomisent** par défaut pour réduire le tracking :

- **iOS** : adresse privée par réseau depuis iOS 14 ; l’option « Alternative » (iOS 18 et plus) la fait changer régulièrement.
- **Android 10 et plus** : adresse aléatoire par réseau.
- **GrapheneOS** : nouvelle adresse à **chaque connexion**, par défaut.
- **Windows 10 et 11** : option « Adresses matérielles aléatoires », à activer manuellement.
- **macOS** : adresse privée réglable par réseau depuis macOS Sequoia (15).
- **Linux** : via NetworkManager (option `wifi.cloned-mac-address=random`) ou `macchanger`. Tails le fait par défaut.

**Limite** : l’adresse est souvent aléatoire *par réseau*, pas à chaque connexion. Deux passages dans le même café gardent alors la même adresse. Et un portail d’accès qui demande ton e-mail ou ton numéro annule tout l’intérêt.

## 22.4 Wi-Fi probing

Quand le Wi-Fi est activé, le téléphone émet des **sondes** (*probe requests*) pour trouver des réseaux. Les appareils anciens y inscrivaient en clair le nom des réseaux connus, donc ton historique de lieux. Les systèmes récents envoient des sondes anonymes, avec une adresse aléatoire. Une exception subsiste : un réseau enregistré comme **masqué** oblige l’appareil à crier son nom partout. Masquer le SSID de chez soi est donc une fausse bonne idée.

**Mitigation** : **Action** : sur appareils sensibles, désactiver Wi-Fi quand non utilisé, et supprimer périodiquement les SSID enregistrés.

## 22.5 Bluetooth et BLE beacons

Le Bluetooth Low Energy (BLE) permet aux magasins, aéroports, transports de te tracker passivement via beacons. AirTags d’Apple et équivalents (Tile, Samsung) permettent aussi le tracking. Apple et Google ont introduit une norme commune d’alerte (iOS 17.5 et Android 6 et plus) quand un traqueur inconnu se déplace avec toi. Elle ne couvre que les traqueurs qui la respectent : un traqueur GPS avec carte SIM, ou un AirTag modifié, reste muet.

**Cas d’usage offensif** : un harceleur peut glisser un AirTag dans tes affaires. iOS et Android alertent, mais parfois après plusieurs heures. Sur Android, lancer aussi une recherche manuelle : Paramètres > Sécurité et urgence > Alertes de traceur inconnu. Pense à la **voiture** : c’est la cachette la plus courante, et le véhicule connecté a lui-même une application qui donne sa position à qui possède le compte.

## 22.6 Hotspots Wi-Fi publics

Vraies vs fausses menaces 2025 :

- **Faux Wi-Fi (« evil twin »)** : reste un risque. Atténué par HTTPS partout.
- **Sniffing** : la quasi-totalité du trafic est en HTTPS aujourd’hui. Le risque a baissé.
- **Captive portal** : peut injecter des cookies ou rediriger.
- **Réinjection MITM sur applications mal configurées** : applications mobiles avec certificat pinning défaillant.

Le Wi-Fi public est moins dangereux qu’il y a 10 ans. Un VPN reste utile pour cacher le trafic à l’opérateur du Wi-Fi, et pour éviter les captive portals intrusifs.

## 22.7 Routeur domestique et box opérateur

La box opérateur est une boîte noire dont le firmware est contrôlé par l’opérateur. Pour profil sérieusement durci : placer derrière elle son propre routeur (OpenWrt, OPNsense ou pfSense) et réduire la box au rôle de modem quand l’opérateur le permet.

Configuration minimale du routeur :

- Wi-Fi WPA3 si supporté, WPA2-AES sinon.
- SSID non identifiable (pas ton nom).
- Réseau invité séparé pour visiteurs.
- DNS chiffré au niveau routeur (DNS via DoH/DoT vers résolveur de confiance), ou résolveur maison (19.10).
- Pas d’UPnP (ouverture automatique de ports) sauf si vraiment nécessaire.
- Firmware à jour.
- Un routeur que le fabricant ne met plus à jour se remplace. Ces appareils servent de relais à des attaquants, étatiques compris, qui sortent alors sur Internet **avec ton adresse IP**.

## 22.8 Routeur de voyage

Pour voyage à risque, un **routeur de voyage** (GL.iNet, Mango, Slate) peut faire un VPN au niveau routeur, fournir un Wi-Fi local à tes appareils, et router tout via VPN ou Tor (avec firmware OpenWrt). Tu te connectes à *un seul* routeur, tes appareils restent simples.

## 22.9 Segmentation réseau domestique

Quatre VLANs typiques :

- **Pro** : appareils de travail.
- **Perso** : appareils personnels.
- **IoT** : tout l’IoT (TV connectée, thermostat, etc.) isolé.
- **Invités** : pour visiteurs.

Aucune communication entre VLANs sauf règles explicites. La TV connectée compromise ne peut pas joindre ton laptop.

## 22.10 Modes avion, faraday bag, isolation

- **Mode avion logiciel** : suffit pour l’usage courant, mais vérifie que le Wi-Fi et le Bluetooth sont coupés aussi.
- **Faraday bag** : garantie physique. Pour manifestation, frontière, contexte à haut risque.
- **Retrait de batterie** : ancienne mesure ultime. Plus possible sur la plupart des téléphones modernes.

![Boîte de Faraday de laboratoire, avec un écran et des ouvertures gantées](../../../../assets/opsec-privacy-boite-faraday.webp)

*La version laboratoire : une boîte de Faraday, avec des gants pour manipuler le téléphone sans qu’aucun signal n’entre ni ne sorte. Image : The wub, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Faraday_box.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 22.11 *Fil rouge* — Sophie en manifestation

Sophie R., activiste, prépare une manifestation à risque d’arrestation. Configuration :

- Téléphone secondaire sous GrapheneOS encore pris en charge, aucune donnée personnelle, trois contacts essentiels, code long, **biométrie désactivée**, 2G coupée, port USB en charge seule. Il est préparé loin de chez elle et n’a jamais été allumé à côté de son téléphone principal.
- Téléphone principal **laissé à la maison, allumé**, comme un jour ordinaire.
- Le téléphone secondaire reste éteint dans son sac et ne sort que si nécessaire.
- La carte SIM ne la rend pas anonyme : en France comme en Belgique, une carte prépayée exige une pièce d’identité. L’intérêt de ce téléphone n’est pas de la cacher de la police, mais de **ne pas transporter sa vie numérique** dans un lieu où il peut être saisi.
- Numéros importants notés sur papier (avocat, contact d’urgence, hotline juridique).

[^arcep2g]: Arcep, [Fermeture des réseaux mobiles 2G et 3G](https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/extinction-reseaux-mobiles-2g-3g.html).
[^android2g]: Android Open Source Project, [Mobile network security](https://source.android.com/docs/security/features/cellular-security/mobile-network-security).

-----
