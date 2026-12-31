---
title: Partie III — Calculer (couche B)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
---

*Chapitres 8 à 10 — 15 fiches*

**La question de cette partie : comment exécuter davantage d'opérations utiles pour une énergie et un coût donnés ?**

Quand vous posez une question à un assistant d'IA, quand un médecin reconstruit une image de scanner ou quand un météorologue prépare la carte du lendemain, des machines effectuent des milliards de multiplications et d'additions. Elles le font dans des puces, c'est-à-dire de petites plaques de silicium gravées. Cette partie explique ce que sont ces puces, pourquoi elles butent aujourd'hui sur des limites physiques, et quelles idées permettent de les contourner.

Pendant cinquante ans, il suffisait d'attendre : les puces devenaient deux fois plus rapides tous les deux ans environ, sans que les programmes aient à changer. Cette époque est terminée. Le progrès continue, mais il faut désormais aller le chercher ailleurs.

## Ce que vous allez trouver ici

### 1. Spécialiser et mieux assembler les puces actuelles (chapitre 8)

- **Les accélérateurs** sont des puces qui ne savent faire qu'un type de calcul, mais très vite. Les processeurs graphiques, ou GPU, qui font tourner l'IA en sont les plus connus.
- **Les chiplets** sont de petites puces assemblées dans un même boîtier pour en remplacer une grande, trop difficile à fabriquer.
- **Les mémoires à forte bande passante** sont des mémoires empilées tout contre le processeur pour le nourrir plus vite.
- **Le calcul en mémoire** effectue l'opération à l'endroit où la donnée est rangée, au lieu de la faire voyager.
- **Le calcul à faible précision** utilise des nombres plus courts, donc moins lourds, quand on peut se permettre d'arrondir.
- **Le FPGA** est une puce dont on peut modifier le câblage après sa fabrication.

### 2. Calculer par d'autres moyens (chapitre 9)

- **La photonique intégrée** transporte les données avec de la lumière au lieu du courant, directement dans la puce.
- **Le calcul photonique** va plus loin et confie l'opération elle-même à la lumière.
- **Le neuromorphique** imite l'organisation du cerveau : de petites unités qui ne travaillent que lorsqu'il se passe quelque chose.
- **Le calcul analogique** représente un nombre par une tension ou un courant, et laisse la physique faire l'addition.
- **Le calcul supraconducteur** emploie des circuits sans résistance électrique, à très basse température.
- **Les architectures non von Neumann** sont une étiquette qui regroupe plusieurs des idées précédentes.

### 3. Une machine d'une autre nature (chapitre 10)

- **Le calcul quantique** utilise les lois de la physique des atomes pour résoudre certains problèmes particuliers, inaccessibles autrement.
- **La correction d'erreur quantique** est la technique qui permettrait à ces machines très fragiles de calculer assez longtemps pour être utiles.
- **Les communications quantiques** transmettent des clés secrètes de telle sorte qu'une écoute laisse une trace.

## Les deux contraintes qui commandent tout

**Transporter une donnée coûte beaucoup plus cher que la calculer.** Aller chercher un nombre dans la mémoire principale consomme plusieurs centaines de fois l'énergie nécessaire pour l'additionner. Imaginez un comptable qui met une seconde à faire une opération et dix minutes à aller chercher chaque dossier à la cave. Le rendre plus rapide en calcul ne servirait à rien. Il faut rapprocher les dossiers. Presque toutes les fiches de cette partie sont des réponses à ce problème.

**Tout finit en chaleur.** Un ordinateur transforme en chaleur la quasi-totalité de l'électricité qu'il reçoit, comme un radiateur. Une puce de la taille d'un timbre peut dissiper autant qu'un petit chauffage d'appoint. Si l'on n'évacue pas cette chaleur, la puce ralentit ou se détruit. La question se pose aussi à l'échelle du bâtiment, puis du réseau électrique.

## De quoi cette couche dépend, et pourquoi

**Des semi-conducteurs.** C'est la matière première des puces. La page suivante explique ce mot depuis le début.

**Des matériaux.** Il faut du silicium d'une pureté extrême, mais aussi du cuivre, du cobalt, du tungstène, des gaz rares et des résines dont quelques entreprises seulement maîtrisent la fabrication.

**De l'énergie et du refroidissement.** Un grand centre de calcul consomme autant qu'une ville. L'électricité disponible sur un site décide désormais de sa taille, davantage que le nombre de puces que l'on peut acheter.

**De chaînes d'approvisionnement très étroites.** Les machines de gravure les plus avancées viennent d'une seule entreprise, ASML, aux Pays-Bas. La plupart des puces de pointe sortent des usines d'une seule autre, TSMC, à Taïwan. Un séisme, un conflit ou une décision politique à l'un de ces endroits touche la planète entière.

## Ce que cette couche rend possible

Tout le reste. L'IA, le traitement des images, la simulation, les télécommunications, la recherche de médicaments et le pilotage des réseaux électriques reposent sur elle. Avec l'énergie, c'est la couche la plus en amont de l'atlas.

## Ce qui a bougé en cinq ans, et ce qui n'a pas bougé

L'assemblage des puces est devenu aussi important que leur gravure. La mémoire est désormais reconnue comme le principal frein à l'IA. Les liaisons optiques sont entrées dans les équipements. Et les annonces quantiques sérieuses parlent maintenant de qubits « logiques », c'est-à-dire corrigés, et plus seulement de qubits bruts.

La hiérarchie des mémoires, rapides mais petites ou grandes mais lentes, n'a pas disparu. Un calcul analogique ne donne toujours pas exactement le même résultat sur deux puces. Et quitter le fournisseur dominant reste très coûteux, parce que les outils, les programmes et les compétences ont été construits autour de lui. Une solution concurrente doit être plusieurs fois meilleure, pas un peu meilleure.

## L'erreur la plus fréquente dans ce domaine

Elle consiste à **confondre la vitesse d'une pièce avec celle de la machine**. Un moteur deux fois plus puissant ne fait pas rouler deux fois plus vite une voiture coincée dans un embouteillage. Devant une annonce de performance, demandez ce qui a été mesuré, puis ce qui limite réellement le système : la puce, la mémoire, le refroidissement ou la prise de courant.

![Six cases de hauteurs différentes reliées en chaîne : la puce, la mémoire, l'énergie, la chaleur, le raccordement et les équipements électriques.](../../../../assets/frontieres-technologiques-vol-2-couche-b-calculer.svg)

*La chaîne dont dépend un calcul. Sa vitesse est celle du passage le plus étroit, et ce passage est rarement la puce.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Calculer](01-les-bases-pour-comprendre-la-couche-calculer.md)
- [Chapitre 8 — Le calcul spécialisé](02-chapitre-8-le-calcul-specialise.md)
- [Chapitre 9 — Calculer autrement](03-chapitre-9-calculer-autrement.md)
- [Chapitre 10 — Le quantique](04-chapitre-10-le-quantique.md)
- [Clôture de la couche Calculer](05-cloture-de-la-couche-calculer.md)
