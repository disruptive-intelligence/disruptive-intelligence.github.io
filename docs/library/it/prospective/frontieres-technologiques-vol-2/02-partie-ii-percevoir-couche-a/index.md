---
title: Partie II — Percevoir (couche A)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
tome: Tome II — Le grand atlas des technologies
---

*Chapitres 5 à 7 — 22 fiches*

**La question de cette partie : comment une machine transforme-t-elle le monde physique en information qu'elle peut utiliser ?**

Un ordinateur ne voit rien, n'entend rien et ne sent rien. Il ne connaît que des nombres. Entre le monde et lui, il faut un intermédiaire qui transforme une lumière, une vibration, une température ou une odeur en nombres. Cet intermédiaire s'appelle un **capteur**. Un thermomètre électronique, le micro d'un téléphone et l'antenne d'un radar sont des capteurs.

Tout ce que fait une machine dans le monde réel commence ici. Un robot qui ne sent pas ce qu'il tient l'écrase ou le lâche. Une voiture qui perd sa position sort de sa voie. Un médecin qui ne mesure pas ne soigne pas.

## Ce que vous allez trouver ici

### 1. Voir (chapitre 5)

- **L'optronique** est le métier des appareils qui voient avec de la lumière, visible ou non : jumelles électroniques, caméras thermiques, tourelles d'observation.
- **Les bandes infrarouges** sont des « couleurs » que notre œil ne perçoit pas. Certaines montrent la chaleur des objets, d'autres traversent la brume ou distinguent deux plastiques.
- **Les détecteurs refroidis et non refroidis** sont les deux sortes de puces sensibles à la chaleur. Les premières sont excellentes, chères et fragiles ; les secondes sont simples et bon marché.
- **L'imagerie hyperspectrale** mesure des centaines de nuances là où une photo en mesure trois. Elle permet de reconnaître une matière à distance.
- **L'imagerie computationnelle** fait terminer par le calcul une image que l'objectif n'a captée qu'en partie. Le mode nuit d'un téléphone en est l'exemple courant.
- **L'intensification d'image** amplifie la faible lumière de la nuit. C'est la vision nocturne verte ou blanche des films.

### 2. Mesurer la distance, la forme et le mouvement (chapitre 6)

- **Le lidar** mesure des distances avec des éclairs laser et dessine le relief d'une scène en milliers de points.
- **Le radar imageur** fait la même chose avec des ondes radio, qui passent à travers la pluie et le brouillard.
- **Le SAR**, ou radar à ouverture synthétique, permet à un satellite de produire une image fine du sol, de nuit et sous les nuages.
- **Les capteurs inertiels** sentent les accélérations et les rotations, comme notre oreille interne.
- **Le GNSS** est le nom général des systèmes de positionnement par satellite. Le GPS américain et Galileo européen en sont deux.
- **La navigation sans satellite** regroupe les méthodes qui permettent de savoir où l'on est quand ce signal manque.
- **Les caméras événementielles** ne filment pas des images : elles signalent seulement ce qui change.
- **L'acoustique sous-marine** utilise le son, parce que ni la lumière ni la radio ne vont loin dans l'eau.

### 3. Percevoir autrement (chapitre 7)

- **Les capteurs quantiques** utilisent des atomes comme instruments de mesure, avec une précision et une stabilité hors du commun.
- **Les biocapteurs** se servent d'une molécule vivante, enzyme ou anticorps, pour en reconnaître une autre. Le test de grossesse est le plus connu.
- **Les capteurs chimiques** détectent un gaz ou un composé, comme l'avertisseur de monoxyde de carbone.
- **Les MEMS** sont des mécanismes microscopiques gravés dans le silicium. Ils font basculer l'écran de votre téléphone.
- **La peau électronique** donne le sens du toucher à une machine.
- **La fibre optique comme capteur** transforme un câble de télécommunications en oreille de plusieurs kilomètres.
- **La détection radiologique** mesure la radioactivité.
- **La perception distribuée** assemble les observations de nombreux capteurs pour obtenir une vue commune.

## La contrainte qui commande tout

**Un capteur ne donne pas accès au monde. Il en donne une projection.** Une photo est plate, une température est une moyenne, une image radar ne montre que ce qui renvoie les ondes. Toute mesure contient en plus du **bruit**, c'est-à-dire des variations qui ne viennent pas de l'objet mesuré ; elle a une finesse limitée, une plage au-delà de laquelle elle sature, et des conditions en dehors desquelles elle se trompe. Passer de cette projection à une conclusion utile est un raisonnement, pas une lecture.

Trois qualités se disputent les mêmes ressources : la finesse du détail, la rapidité et la capacité à traiter en même temps le très faible et le très fort. On améliore l'une aux dépens des autres, ou bien on paie en taille, en énergie et en argent. **Devant un capteur vanté pour une seule qualité, demandez laquelle a été sacrifiée.**

## De quoi cette couche dépend, et pourquoi

**Des semi-conducteurs.** Presque tous les capteurs modernes sont des puces. Un pixel d'appareil photo est une minuscule zone de silicium qui libère des électrons quand la lumière la frappe. La fabrication de ces puces est expliquée dans [les bases de la couche Calculer](../03-partie-iii-calculer-couche-b/01-les-bases-pour-comprendre-la-couche-calculer.md).

**De l'optique de précision.** Une lentille ou un miroir doit avoir une surface exacte à une fraction de micromètre. Ce polissage est lent, et le prix monte très vite avec la taille.

**Des matériaux.** Chaque gamme de lumière demande son matériau. Le silicium voit la lumière visible, mais il est aveugle à la chaleur. Il faut alors du germanium pour les lentilles et des composés plus rares pour le détecteur.

**Du calcul embarqué.** Un lidar ou une caméra produit des millions de mesures par seconde. Il faut les trier sur place, car on ne peut pas toutes les transmettre.

**De l'énergie.** Un capteur **actif**, qui envoie un signal et écoute l'écho, consomme bien plus qu'un capteur **passif**, qui se contente de recevoir. Il se fait aussi repérer.

**De l'espace.** Le positionnement dépend de satellites qu'aucun utilisateur ne contrôle.

## Ce que cette couche rend possible

Elle permet à une machine de se déplacer seule, à un médecin de suivre un patient à distance, à une usine de contrôler chaque pièce, à un agriculteur de repérer une maladie avant qu'elle ne soit visible, et à un pays d'observer un territoire sans y mettre le pied.

## Ce qui a bougé en cinq ans, et ce qui n'a pas bougé

Le prix des lidars s'est effondré. Les caméras thermiques sans refroidissement sont devenues abordables. On sait placer beaucoup de calcul à côté du capteur, et de nouvelles manières de capter sont sorties des laboratoires, comme les caméras événementielles.

Les lois physiques, elles, n'ont pas bougé. Le détail visible dépend toujours du rapport entre la longueur d'onde et la taille de l'instrument. Un capteur actif se signale toujours. Et surtout, **un capteur qui se dérègle continue de donner des valeurs plausibles**. C'est la panne la plus dangereuse de toute la couche, parce que rien ne l'annonce.

## L'erreur la plus fréquente dans ce domaine

Elle consiste à **confondre ce que le capteur mesure et ce que le système en déduit**. Une caméra mesure des quantités de lumière. « Il y a un piéton » est une déduction du logiciel. Quand une performance annoncée dépasse ce que permet la physique du capteur, c'est qu'une déduction a été ajoutée. Elle peut être excellente. Il faut simplement le savoir.

![Le spectre électromagnétique, des ondes radio aux rayons X, avec les capteurs qui exploitent chaque bande. Quatre familles restent en dehors : inertielle, acoustique, tactile et chimique.](../../../../assets/frontieres-technologiques-vol-2-couche-a-percevoir.svg)

*Où travaille chaque capteur. Vers la gauche, les ondes traversent mieux les obstacles. Vers la droite, elles montrent des détails plus fins.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Percevoir](01-les-bases-pour-comprendre-la-couche-percevoir.md)
- [Chapitre 5 — Voir : optronique et bandes spectrales](02-chapitre-5-voir-optronique-et-bandes-spectrales.md)
- [Chapitre 6 — Mesurer la distance, la forme et le mouvement](03-chapitre-6-mesurer-la-distance-la-forme-et-le-mouv.md)
- [Chapitre 7 — Percevoir autrement](04-chapitre-7-percevoir-autrement.md)
- [Clôture de la couche Percevoir](05-cloture-de-la-couche-percevoir.md)
