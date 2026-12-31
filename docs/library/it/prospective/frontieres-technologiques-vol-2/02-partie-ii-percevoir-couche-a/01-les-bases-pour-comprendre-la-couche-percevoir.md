---
title: Les bases pour comprendre la couche Percevoir
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Percevoir (couche A)
  - index.md
---

> Cette page rassemble les notions de physique utilisées dans les trois chapitres suivants : l'onde, le spectre, la résolution, le bruit, la dérive. Aucune formule n'est nécessaire.

## Le capteur : de la grandeur au nombre

Un capteur comporte presque toujours trois étages. Un élément sensible réagit au phénomène : un métal se dilate, un cristal se déforme, un atome libère un électron. Un circuit amplifie cette réaction et la transforme en tension électrique. Un **convertisseur** traduit enfin cette tension en nombre. C'est la **numérisation**.

Le nombre obtenu n'a de sens que grâce à l'**étalonnage** : on a exposé le capteur à une valeur connue, par exemple de la glace fondante, et noté ce qu'il indiquait.

## L'onde, la fréquence et la longueur d'onde

Une onde est une vibration qui se propage. Jetez un caillou dans un étang : les rides avancent, mais l'eau reste sur place. Deux nombres décrivent une onde. La **fréquence** compte les vibrations par seconde, en hertz. La **longueur d'onde** mesure la distance entre deux crêtes. Quand l'une augmente, l'autre diminue.

Le son est une onde qui a besoin de matière : de l'air, de l'eau, un mur. La lumière et la radio sont des ondes **électromagnétiques**. Elles se passent de support et avancent à près de 300 000 kilomètres par seconde.

## Le spectre : la lumière que l'on voit et toutes les autres

La radio, le four à micro-ondes, l'infrarouge, la lumière visible, l'ultraviolet, les rayons X et gamma sont un seul et même phénomène. Seule la longueur d'onde change : des mètres pour la radio, quelques millimètres pour un radar de voiture, moins d'un millième de millimètre pour la lumière visible, beaucoup moins encore pour les rayons X. L'ensemble s'appelle le **spectre électromagnétique**. Notre œil n'en perçoit qu'une tranche minuscule.

| Domaine | Longueur d'onde | Ce qu'on en fait |
|---|---|---|
| Radio | du mètre au kilomètre | diffusion, communications lointaines |
| Micro-ondes et radar | du millimètre à la dizaine de centimètres | téléphonie, Wi-Fi, radar |
| Infrarouge | de 0,75 micromètre à 1 millimètre | thermographie, télécommande, fibre optique |
| Visible | de 0,4 à 0,75 micromètre | vision, photographie |
| Ultraviolet | de 10 à 400 nanomètres | désinfection, gravure des puces |
| Rayons X et gamma | moins de 10 nanomètres | imagerie médicale, contrôle de soudures |

Un **micromètre** est un millième de millimètre ; un cheveu en mesure environ 70. Un **nanomètre** est mille fois plus petit encore.

## Ce que l'onde traverse, et ce qui l'arrête

Une onde interagit surtout avec ce qui a sa taille. Une goutte de brouillard mesure une dizaine de micromètres. Elle disperse la lumière visible, dont les ondes sont bien plus courtes, et laisse passer une onde radar de quelques millimètres. C'est pourquoi un radar voit dans le brouillard et une caméra non. En échange, le radar distingue beaucoup moins de détails.

## La résolution : jusqu'où peut-on distinguer ?

La **résolution** est la capacité à séparer deux points proches. Elle dépend du rapport entre la longueur d'onde et la taille de l'instrument. Une onde courte et un grand miroir donnent une image fine. Une onde longue et une petite antenne donnent une tache.

Cette règle s'appelle la **diffraction**. Elle explique pourquoi les télescopes sont immenses. Ajouter des pixels ne permet pas d'y échapper : on découpe la même tache en plus petits morceaux.

## Signal, bruit et sensibilité

Dans une pièce silencieuse, on entend une montre. Dans une gare, on ne l'entend plus, et pourtant elle fait toujours le même bruit. Ce qui compte n'est pas la force du signal, mais son rapport avec le **bruit** ambiant.

Tout capteur produit un peu de bruit par lui-même, parce que ses atomes s'agitent sous l'effet de la chaleur. Le refroidir réduit cette agitation. C'est la raison pour laquelle certains détecteurs travaillent à deux cents degrés sous zéro.

## Justesse, précision et dérive

Une balance qui affiche toujours 2 kilos de trop est **fidèle** mais pas **juste**. Une balance qui oscille autour de la bonne valeur est juste en moyenne, mais peu fidèle. La première se corrige, à condition de connaître son erreur.

La **dérive** est le cas où cette erreur change lentement avec le temps. Le capteur vieillit, s'encrasse ou chauffe. Il affiche toujours quelque chose de vraisemblable. On ne la détecte qu'en comparant avec une référence.

## Actif ou passif

Un appareil photo sans flash est **passif** : il reçoit. Un appareil photo avec flash, un radar, un lidar et un sonar sont **actifs** : ils émettent, puis écoutent l'écho. L'actif fonctionne dans le noir et mesure directement les distances. Il consomme davantage et révèle sa présence.

## La fusion de capteurs

Aucun capteur n'est bon partout. La **fusion** consiste à en combiner plusieurs : la caméra reconnaît, le radar mesure la vitesse, le lidar mesure la forme. Elle est utile quand les capteurs échouent pour des raisons différentes. Deux caméras aveuglées par le même soleil ne se secourent pas.

---
