---
title: Les bases pour comprendre la couche Calculer
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie III — Calculer (couche B)
  - index.md
---

> Cette page part de zéro. Elle explique ce qu'est un semi-conducteur, comment on en fait un transistor, comment des milliards de transistors forment un processeur, et pourquoi cet ensemble se heurte aujourd'hui à des murs. Presque toutes les autres couches de l'atlas s'appuient sur ces notions.

## Conducteur, isolant, semi-conducteur

Le courant électrique est un déplacement d'**électrons**, de minuscules particules qui entourent le noyau des atomes. Dans un métal comme le cuivre, certains électrons circulent librement. Le courant passe : c'est un **conducteur**. Dans le verre ou le plastique, tous les électrons sont attachés. Le courant ne passe pas : c'est un **isolant**.

Un **semi-conducteur** se situe entre les deux. À l'état pur, il conduit très mal. Mais on peut changer cela à volonté, de deux façons : en y ajoutant quelques atomes étrangers, ou en lui appliquant une tension électrique. C'est cette seconde propriété qui a changé le monde. Un matériau dont on commande la conduction est un robinet à électrons.

Le **silicium** est le semi-conducteur le plus utilisé. On l'extrait du sable de quartz. Il est abondant, solide, supporte bien la chaleur et forme naturellement à sa surface un excellent isolant. Il en existe d'autres : le germanium, l'arséniure de gallium, le nitrure de gallium, le carbure de silicium. Chacun a un domaine où il fait mieux.

### Le dopage

Un atome de silicium possède quatre électrons pour se lier à ses voisins. Remplaçons un atome sur un million par du phosphore, qui en a cinq. Le cinquième est en trop et devient mobile. Le silicium est alors dit **de type N**, avec des charges négatives. Avec du bore, qui n'en a que trois, il manque un électron. Ce vide, appelé **trou**, se déplace comme une bulle dans l'eau et se comporte comme une charge positive : c'est le **type P**.

Cet ajout s'appelle le **dopage**. En juxtaposant des zones N et P, on fabrique des passages à sens unique (les **diodes**), des émetteurs de lumière (les **LED**), des capteurs de lumière et des panneaux solaires.

## Le transistor : un interrupteur sans pièce mobile

Un **transistor** est un interrupteur commandé par l'électricité. Il possède une entrée, une sortie et une commande appelée **grille**. Si l'on applique une tension sur la grille, le courant passe entre l'entrée et la sortie. Sinon, il est bloqué.

Un interrupteur mural a la même fonction, mais il faut un doigt pour l'actionner. Ici, la sortie d'un transistor peut commander la grille d'un autre. Des interrupteurs qui commandent des interrupteurs : c'est tout ce qu'il faut pour calculer.

Un transistor moderne bascule des milliards de fois par seconde et mesure quelques dizaines de nanomètres. Plusieurs centaines tiendraient dans l'épaisseur d'un cheveu.

## De l'interrupteur au calcul

Placez deux interrupteurs l'un à la suite de l'autre. La lampe ne s'allume que si le premier **et** le second sont fermés. Placez-les côte à côte : elle s'allume si l'un **ou** l'autre l'est. Ces petits montages s'appellent des **portes logiques**. En les combinant, on compare deux nombres, on les additionne, on garde un résultat en mémoire.

Tout est représenté par des 0 et des 1, c'est-à-dire « le courant ne passe pas » et « le courant passe ». Ce choix, le **numérique**, a un grand avantage. Un signal un peu abîmé reste reconnaissable, comme un feu rouge un peu sale reste rouge. On peut donc recopier et transformer l'information des milliards de fois sans la dégrader.

## La puce et sa fabrication

Une **puce**, ou **circuit intégré**, réunit des milliards de transistors et leurs liaisons sur un morceau de silicium. Voici comment on la fabrique.

![Disque de silicium irisé, quadrillé de puces, sous un couvercle transparent.](../../../../assets/frontieres-technologiques-vol-2-03-wafer.webp){ width="494" }

*Une tranche de silicium, ou wafer. Chaque petit rectangle est une puce, que l'on découpera ensuite. Crédit : FxJ, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ICC_2008_Poland_Silicon_Wafer_1_edit.png), domaine public.*

1. **La plaque.** On fait croître un cylindre de silicium presque parfait, que l'on coupe en disques de 30 centimètres de diamètre, les **plaquettes** (*wafers*).
2. **Le dépôt.** On recouvre la plaquette d'une couche très fine de matière.
3. **La lithographie.** On étale une résine sensible à la lumière, puis on projette le dessin du circuit à travers un masque, comme on tire une photo.
4. **La gravure.** On retire la matière là où le dessin l'indique.
5. **La répétition.** On recommence avec d'autres couches et d'autres matières. Il y a plusieurs centaines d'étapes, étalées sur environ trois mois.
6. **La découpe et le boîtier.** On teste chaque puce, on découpe la plaquette et l'on monte chaque morceau dans un boîtier.

Pour dessiner des traits très fins, il faut une lumière de très courte longueur d'onde. Les machines les plus avancées emploient l'**ultraviolet extrême** (EUV), à 13,5 nanomètres. Cette lumière est absorbée par l'air et par le verre : tout se passe donc dans le vide, avec des miroirs. Une machine pèse plus de cent tonnes et coûte de l'ordre de 200 millions d'euros, davantage pour la génération suivante.

### Que veut dire « 3 nanomètres » ?

Une génération de fabrication s'appelle un **nœud**. Autrefois, son nom indiquait la longueur réelle d'une partie du transistor. Ce n'est plus vrai. « 3 nm » est un nom commercial, qui signifie « plus dense que 5 nm ». Les plus petits éléments mesurent en réalité une dizaine de nanomètres ou davantage. Ne comparez donc pas directement les nœuds de deux fabricants.

### Qui fait quoi

Certaines entreprises conçoivent les puces sans les fabriquer, comme Nvidia, AMD, Apple ou Qualcomm. On les dit **sans usine** (*fabless*). D'autres fabriquent pour le compte des autres : ce sont les **fondeurs**, dont TSMC. Intel et Samsung font les deux. Construire une usine de pointe coûte 20 milliards de dollars ou plus, ce qui explique que si peu d'entreprises s'y risquent.

## Le processeur : lire, calculer, écrire

Un **processeur** (CPU) exécute un programme, c'est-à-dire une longue suite d'instructions simples : « prends ce nombre, ajoute celui-ci, range le résultat, passe à la ligne 12 ». Une **horloge** donne la cadence. À 4 gigahertz, elle bat quatre milliards de fois par seconde.

On a longtemps augmenté cette cadence. Vers 2005, il a fallu s'arrêter, car la chaleur devenait impossible à évacuer. Depuis, on multiplie les **cœurs**, c'est-à-dire les processeurs placés côte à côte sur la même puce. Mais tous les travaux ne se partagent pas : neuf femmes ne font pas un bébé en un mois.

## La mémoire et sa hiérarchie

Une mémoire peut être rapide ou grande, rarement les deux. Les ordinateurs en empilent donc plusieurs sortes, comme une cuisine qui a un plan de travail, un placard et une cave.

| Niveau | Rôle | Capacité courante | Temps d'accès |
|---|---|---|---|
| Registres | ce que le processeur a en main | quelques kilo-octets | moins d'un milliardième de seconde |
| Mémoire cache (SRAM) | le plan de travail | quelques dizaines de mégaoctets | de 1 à 20 milliardièmes de seconde |
| Mémoire vive (DRAM) | le placard | de 16 gigaoctets à quelques téraoctets | environ 100 milliardièmes de seconde |
| Stockage (mémoire flash) | la cave | des téraoctets | environ 100 millionièmes de seconde |

La **mémoire vive** s'efface quand on coupe le courant. Le stockage conserve.

Deux grandeurs ne doivent pas être confondues. La **latence** est le temps d'attente avant l'arrivée de la première donnée. La **bande passante** est la quantité qui arrive ensuite chaque seconde. Un camion chargé de disques durs a une bande passante énorme et une latence d'une journée.

## Le mur de la mémoire

Dans presque tous les ordinateurs, la mémoire et le calcul sont séparés. Cette organisation porte le nom du mathématicien **John von Neumann**. Elle est souple : on change de programme sans toucher au matériel. Mais tout doit passer par le chemin qui relie les deux. Les processeurs se sont améliorés beaucoup plus vite que ce chemin, et ils passent aujourd'hui une grande partie de leur temps à attendre. C'est ce que l'on appelle le **mur de la mémoire**.

## Compter la puissance de calcul

Un **FLOPS** est une opération par seconde sur un nombre à virgule. Un ordinateur portable en fait quelques milliers de milliards. Les plus grands supercalculateurs dépassent le milliard de milliards, ou **exaflop**. Ces chiffres n'ont de sens que si l'on précise la longueur des nombres utilisés, car il est bien plus facile de multiplier des nombres courts.

## Pourquoi l'IA a besoin de matrices

Une **matrice** est un tableau de nombres. Un réseau de neurones, le cœur des IA actuelles, se ramène à une succession de multiplications entre ces tableaux. L'opération est très répétitive et chaque case se calcule sans attendre les autres. Mille petites unités de calcul peuvent donc travailler en même temps. C'est ce qui a donné aux processeurs graphiques, conçus au départ pour colorier des millions de pixels à la fois, un rôle que personne n'avait prévu.

## Watt, joule, wattheure

Le **joule** mesure une quantité d'énergie. Le **watt** mesure un débit : un joule par seconde. Le **wattheure** est l'énergie consommée par un appareil d'un watt pendant une heure. Une carte d'IA récente demande de 700 à plus de 1 000 watts, autant qu'un petit radiateur. Un site de 100 000 cartes, avec le refroidissement et le réseau, atteint 150 mégawatts ou davantage.

---
