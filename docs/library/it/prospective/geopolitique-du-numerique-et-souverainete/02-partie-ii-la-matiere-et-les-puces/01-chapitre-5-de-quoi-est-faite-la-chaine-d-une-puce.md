---
title: Chapitre 5 — De quoi est faite la chaîne d'une puce
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie II — La matière et les puces
  - index.md
---

## 5.1 Le strict nécessaire sur les puces

Un **semi-conducteur** est un matériau, le plus souvent du silicium, dont on peut commander la capacité à laisser passer le courant. On s'en sert pour fabriquer des **transistors**, de minuscules interrupteurs électriques. Une **puce** (ou *circuit intégré*) regroupe des milliers à des dizaines de milliards de ces interrupteurs sur quelques centimètres carrés, et c'est leur ouverture et leur fermeture qui calcule, mémorise ou amplifie.

Plus les interrupteurs sont petits, plus on en loge et moins chacun consomme. Les fabricants désignent leurs générations par un nombre de **nanomètres** : « 7 nanomètres », « 3 nanomètres », « 2 nanomètres ». C'était autrefois une dimension réelle ; c'est devenu un nom commercial. Il suffit de retenir que plus le nombre est petit, plus la puce est récente, et moins d'usines savent la faire.

Deux familles comptent ici. Les puces **avancées** (7 nanomètres et moins) font tourner les téléphones et l'IA. Les puces **matures** (28 nanomètres et plus) commandent les voitures, les ascenseurs, les pompes à perfusion. Les premières font les gros titres, les secondes arrêtent les usines. Le cours [Frontières technologiques (vol. 2)](../../frontieres-technologiques-vol-2/index.md) explique la fabrication en détail.

## 5.2 Un tour du monde en dix étapes

Une puce d'IA sort rarement d'un seul pays. Voici son parcours, avec pour chaque étape l'endroit où la chaîne se resserre.

| Étape | Ce qu'on y fait | Où se concentre l'activité |
|---|---|---|
| 1. Logiciel de conception | Dessiner des milliards de transistors à la main est impossible : on emploie des logiciels appelés **EDA** (*Electronic Design Automation*) | États-Unis (Synopsys, Cadence), plus Siemens EDA, allemand par son propriétaire et américain par ses équipes |
| 2. Blocs réutilisables | On achète des morceaux de plan tout faits, comme le cœur de calcul | Royaume-Uni (Arm) |
| 3. Conception | Assembler le tout en un plan complet | États-Unis (Nvidia, AMD, Apple, Qualcomm) |
| 4. Silicium pur | Faire pousser un cristal parfait et le trancher en disques, les **plaquettes** (*wafers*) | Japon en tête |
| 5. Produits chimiques | Résines sensibles à la lumière, gaz ultra-purs | Japon en tête |
| 6. Lithographie | Projeter le plan sur la plaquette avec de la lumière, comme un pochoir | Pays-Bas (ASML) |
| 7. Autres machines | Déposer, graver, contrôler, couche après couche | États-Unis (Applied Materials, Lam, KLA), Japon (Tokyo Electron) |
| 8. Fabrication | Enchaîner plus de mille opérations en trois mois environ, dans une usine appelée **fab** | Taïwan (TSMC), Corée (Samsung) |
| 9. Mémoire rapide | Fabriquer la **HBM** (*High Bandwidth Memory*), des puces de mémoire empilées qui alimentent le processeur d'IA | Corée (SK Hynix, Samsung), États-Unis (Micron) |
| 10. Assemblage | Réunir processeur et mémoire dans un même boîtier, tester | Taïwan, Chine, Malaisie |

![Le tour du monde d'une puce d'IA](../../../../assets/geopolitique-du-numerique-et-souverainete-chaine-puce.svg){ width="820" }

## 5.3 Pourquoi il y a si peu d'acteurs

On pourrait croire à un complot ; l'explication est économique. Une usine avancée coûte entre 15 et 30 milliards de dollars. Elle doit tourner jour et nuit pour être rentable, donc trouver des clients dans le monde entier. Le savoir-faire s'acquiert en produisant : plus on fabrique, moins on rate de plaquettes, et l'avance se creuse toute seule. À chaque génération, des concurrents renoncent. Dans les années 2000, plus d'une dizaine d'entreprises gravaient les puces les plus fines. Il en reste trois : TSMC, Samsung et Intel.

![Opérateur en combinaison devant une machine expérimentale de lithographie à ultraviolet extrême](../../../../assets/geopolitique-du-numerique-et-souverainete-05-lithographie-euv.webp){ width="620" }

*Un prototype de lithographie à ultraviolet extrême. La recherche publique américaine en a posé les bases ; un industriel néerlandais en a fait une machine. Crédit : Lawrence Livermore National Laboratory, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Extreme_ultraviolet_lithography_tool.jpg), domaine public.*

Cette concentration n'a longtemps inquiété personne. Elle faisait baisser les prix. Deux événements ont changé le regard : la pénurie de 2021, quand des usines automobiles se sont arrêtées faute de puces à un dollar, et la rivalité sino-américaine.

## 5.4 Trois sortes de goulets

On les confond souvent, alors qu'ils ne se contournent pas de la même façon.

- **Le goulet de savoir-faire** : la lithographie, la fabrication avancée. L'argent ne suffit pas, il faut des années d'apprentissage et des milliers de spécialistes.
- **Le goulet de capacité** : la mémoire HBM, l'assemblage avancé. On sait faire, mais les usines sont pleines. Des investissements le résorbent en deux à quatre ans.
- **Le goulet de matière** : le gallium, les terres rares. Les gisements ne manquent pas sur Terre ; ce sont les raffineries qui manquent, parce qu'elles polluent et que le leader casse les prix.

> **À retenir.** Une puce avancée traverse une dizaine de métiers, dont plusieurs tenus par une à trois entreprises. Cette concentration vient des coûts et de l'apprentissage. Selon que le goulet tient au savoir-faire, à la capacité ou à la matière, il faut dix ans, trois ans ou une politique industrielle pour le desserrer.

---
