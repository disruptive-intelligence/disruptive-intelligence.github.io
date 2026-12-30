---
title: Chapitre 1 — Pourquoi virtualiser
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 1.1 Le serveur qui dormait

Pendant longtemps, la règle était simple : une application, un serveur. Les administrateurs avaient de bonnes raisons. Deux logiciels sur une même machine se gênaient, réclamaient des versions différentes d'une même bibliothèque, et tombaient ensemble. Alors on isolait, en achetant un serveur de plus.

Le résultat était absurde. La plupart de ces machines travaillaient à 5 ou 10 % de leur capacité. Elles occupaient de la place, consommaient de l'électricité, chauffaient une salle qu'il fallait refroidir, et vieillissaient toutes en même temps. Chez HELIOMED, le serveur de la badgeuse tournait à 2 % depuis sept ans, et personne n'osait l'éteindre.

La **virtualisation** a résolu ce problème par une idée ancienne : faire croire à plusieurs systèmes qu'ils possèdent chacun une machine, alors qu'ils se partagent la même. IBM le faisait déjà sur ses grands ordinateurs dans les années 1960. VMware l'a apportée au monde du PC à la fin des années 1990, et les processeurs ont intégré des fonctions dédiées à partir de 2005.

![Pupitre de configuration d'un ordinateur IBM System/360 modèle 67, avec ses rangées d'interrupteurs](../../../../assets/virtualisation-conteneurs-et-automatisation-ibm.webp)

*Le pupitre d'un IBM System/360 modèle 67, vers 1968. Cette machine a accueilli certains des premiers systèmes capables de présenter à chaque utilisateur son propre ordinateur virtuel. Image : Scott Gerstenberger, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM-S360-67ConfigurationConsoleCloseup.jpg), domaine public.*

## 1.2 Ce qu'est une machine virtuelle

Une **machine virtuelle**, ou VM, est un ordinateur complet simulé par logiciel. Elle a un processeur, de la mémoire, un disque, une carte réseau et même un firmware. Un système d'exploitation s'y installe comme sur une vraie machine, et ne voit pas la différence.

Du point de vue de celui qui l'héberge, elle est tout autre chose : *quelques fichiers* et *un processus*. Un fichier décrit sa configuration, un ou deux autres contiennent son disque, et un programme l'exécute. C'est ce double visage qui explique tout le reste. Une machine devenue fichier se copie, se déplace, se sauvegarde, se restaure et se supprime. Elle se *vole* aussi, comme nous le verrons.

Le logiciel qui crée et fait tourner ces machines s'appelle l'**hyperviseur**. La machine physique est l'**hôte**, et les machines virtuelles sont les **invités**.

```mermaid
flowchart TB
  subgraph A["Avant : un serveur par application"]
    direction LR
    A1["Paie<br/>6 % utilisé"]
    A2["Messagerie<br/>12 %"]
    A3["Badgeuse<br/>2 %"]
  end
  subgraph B["Après : un hôte, plusieurs invités"]
    direction TB
    V1["VM paie"] --> H["Hyperviseur"]
    V2["VM messagerie"] --> H
    V3["VM badgeuse"] --> H
    H --> P["Serveur physique<br/>55 % utilisé"]
  end
  A --> B
```


## 1.3 Ce que l'on y gagne

Le premier gain est la **consolidation**. HELIOMED est passée de quarante serveurs à trois. La facture d'électricité a baissé, la salle a cessé de surchauffer, et l'entreprise a rendu une partie des locaux.

Le deuxième gain s'est révélé plus important que le premier : l'**indépendance vis-à-vis du matériel**. Une VM ne connaît pas le vrai modèle de sa carte réseau. On peut donc remplacer le serveur physique sans réinstaller le système. L'application écrite en 2009, dont l'éditeur a disparu, survit ainsi au matériel qui la portait.

Le troisième est la **souplesse**. On crée une machine en deux minutes, on la clone pour un test, on revient en arrière si une mise à jour échoue. On déplace un service d'un hôte à l'autre sans l'arrêter.

Le quatrième est l'**isolement**. Chaque application retrouve sa machine, avec son système et ses versions, sans le coût d'un serveur de plus.

## 1.4 Ce que l'on y perd

Ces gains ont un prix, et un cours honnête doit l'annoncer d'emblée.

On met beaucoup d'œufs dans peu de paniers. Quand un serveur physique tombait, HELIOMED perdait une application. Quand un hôte tombe, elle en perd quinze d'un coup, si rien n'a été prévu.

On ajoute une couche, avec ses propres pannes, ses propres correctifs et ses propres administrateurs. Et cette couche voit *tout* : celui qui contrôle l'hyperviseur contrôle les disques et la mémoire de chaque machine.

On crée trop facilement. Une VM oubliée ne prend pas de place dans une salle, et personne ne la remarque. Trois ans plus tard, elle existe toujours, sans correctifs, avec un mot de passe d'essai. Ce phénomène a un nom, la **prolifération**.

> **À retenir.** Virtualiser, c'est transformer des machines en fichiers. Tout ce que l'on y gagne, et tout ce que l'on y risque, vient de là.
