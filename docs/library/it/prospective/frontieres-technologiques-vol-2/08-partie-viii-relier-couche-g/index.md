---
title: Partie VIII — Relier (couche G)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
---

*Chapitres 24 à 25 — 8 fiches*

**La question de cette partie : comment transporter une information d'un point à un autre, vite et sans la perdre, et à quel endroit la traiter ?**

Quand vous envoyez une photo à un ami, elle quitte votre téléphone par radio, rejoint une antenne, descend dans une fibre, traverse peut-être un océan, puis refait le chemin inverse. Tout cela prend moins d'une seconde. Nous n'y pensons que le jour où la connexion disparaît, dans un tunnel, en montagne ou après une tempête.

Cette partie répond à deux questions qui vont ensemble. La première porte sur le transport : par quels moyens, et avec quelles limites ? La seconde porte sur le lieu du calcul. Puisque le voyage prend du temps, vaut-il mieux envoyer la donnée loin vers une grosse machine, ou la traiter sur place avec une petite ?

## Ce que vous allez trouver ici

### 1. Transporter l'information (chapitre 24)

- **Les réseaux mobiles avancés** sont la 5G et ce qui la suivra. Une « génération » est un ensemble de règles communes, et non une machine.
- **Les réseaux non terrestres** font passer la communication par des satellites, parfois directement vers un téléphone ordinaire.
- **Les communications optiques** transmettent par un faisceau de lumière à travers l'air ou le vide, sans fibre.
- **Les réseaux déterministes** garantissent qu'un message arrivera avant une heure limite, et pas seulement qu'il arrivera.
- **Les communications en environnement dégradé** sont l'art de garder un lien quand tout va mal.
- **Les réseaux privés** sont des réseaux mobiles réservés à une usine, un port ou un hôpital.

### 2. Choisir où l'on calcule (chapitre 25)

- **Edge, on-device et embarqué** sont trois mots pour dire que l'on calcule près de la source. Ils ne veulent pas dire la même chose.
- **Le continuum cloud-edge** est l'idée de répartir le travail entre l'appareil, un serveur voisin et un centre lointain, selon les besoins du moment.

## Les deux contraintes qui commandent tout

**Le temps dû à la distance ne s'achète pas.** On peut toujours ajouter des câbles pour transporter davantage de données à la fois. On ne peut pas faire aller la lumière plus vite. Dans une fibre, elle parcourt environ 200 kilomètres par milliseconde. Entre Paris et New York, une question et sa réponse demandent donc près de 60 millisecondes, quel que soit le budget. Une grande partie de cette couche s'organise contre cette limite.

**Deux machines éloignées ne partagent pas le même instant.** Vous retirez de l'argent à Paris pendant que quelqu'un utilise la même carte à Lyon. Chaque distributeur ignore ce que fait l'autre, jusqu'à ce qu'un message l'en informe. Pendant ce délai, le doute est inévitable. Ce n'est pas un défaut du logiciel, c'est une conséquence de la distance.

## De quoi cette couche dépend, et pourquoi

**Des semi-conducteurs et de la photonique.** Les antennes, les routeurs et les émetteurs optiques sont faits de puces.

**De l'énergie.** Une antenne sans électricité se tait, en général après quelques heures sur batterie. Un réseau ne survit donc pas longtemps à une panne de courant générale.

**Du spectre radio.** Les fréquences sont une ressource limitée, que les États attribuent ou vendent aux enchères. On ne peut pas en fabriquer.

**De l'infrastructure spatiale.** Les satellites couvrent les zones vides et fournissent l'heure exacte sans laquelle les antennes d'un réseau mobile se gêneraient.

**De câbles.** Plus de 95 % des échanges entre continents passent par des câbles posés au fond des mers, à peine plus épais qu'un tuyau d'arrosage.

## Ce que cette couche rend possible

Coordonner des machines éloignées, surveiller un parc d'équipements, corriger un défaut à distance, partager un grand ordinateur entre des millions de personnes.

## Ce qui a le plus bougé en cinq ans

Un téléphone ordinaire peut dialoguer avec un satellite. Des satellites se parlent entre eux par laser. Des modèles d'IA fonctionnent directement dans des appareils que nous possédons déjà. Et l'on admet désormais que le choix du lieu de calcul est une décision d'architecture, pas un détail technique.

## Ce qui n'a pas bougé

La vitesse de la lumière, évidemment. Le spectre reste limité et attribué. Les systèmes modernes approchent du débit maximal que la théorie autorise pour une largeur de bande et un bruit donnés. Enfin, un protocole très répandu résiste longtemps à un successeur meilleur : l'adressage d'Internet hérité des années 1980 est toujours en service à côté de celui qui devait le remplacer.

## L'erreur la plus fréquente

**Confondre le débit et la latence.** Un camion rempli de disques durs a un débit formidable et une latence de deux jours. Une conversation téléphonique a besoin de l'inverse. Devant une promesse de délai réduit, demandez quelle part vient de l'équipement, que l'on peut améliorer, et quelle part vient de la distance, à laquelle on ne peut rien.

![Graphique du délai aller-retour selon la distance. Une droite marque le minimum imposé par la lumière dans une fibre. Paris-New York, Paris-Tokyo et Paris-Sydney se situent au-dessus.](../../../../assets/frontieres-technologiques-vol-2-couche-g-relier.svg)

*Distance et délai. L'écart entre un point et la droite se réduit avec un meilleur équipement. La droite, elle, ne bouge pas.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Relier](01-les-bases-pour-comprendre-la-couche-relier.md)
- [Chapitre 24 — Communications](02-chapitre-24-communications.md)
- [Chapitre 25 — Edge et calcul distribué](03-chapitre-25-edge-et-calcul-distribue.md)
