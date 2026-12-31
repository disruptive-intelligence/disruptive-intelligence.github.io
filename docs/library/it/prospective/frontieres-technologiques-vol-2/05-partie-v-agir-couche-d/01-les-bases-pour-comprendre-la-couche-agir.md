---
title: Les bases pour comprendre la couche Agir
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie V — Agir (couche D)
  - index.md
---

Cette page explique les quelques notions de mécanique et de commande qui reviennent dans toutes les fiches. Aucune formule n'est nécessaire.

## Qu'est-ce qu'un robot ?

**Un robot est une machine qui perçoit, décide et agit, en boucle.** Un lave-vaisselle n'en est pas vraiment un, car il déroule un programme sans regarder la vaisselle. Un aspirateur qui contourne vos chaussures en est un. La forme n'a aucune importance : un bras boulonné au sol est un robot, un automate de fête foraine à visage humain n'en est pas un.

On y trouve toujours cinq éléments : une structure, des **capteurs**, un **calculateur**, des **actionneurs** et une source d'énergie. Au bout du bras se fixe un outil, appelé **effecteur** : une pince, une ventouse, un pistolet à peinture.

## Comment une machine corrige-t-elle son geste ?

**Par une boucle de rétroaction.** Pour garder l'eau de la douche à bonne température, vous la touchez, vous tournez un peu le robinet, vous touchez encore. Vous comparez sans cesse ce que vous obtenez à ce que vous voulez. Une machine fait de même : elle mesure, compare à la **consigne**, corrige. On parle de **boucle fermée**.

Sans mesure, la boucle est **ouverte**. C'est le cas d'un grille-pain, qui chauffe pendant deux minutes quel que soit l'état du pain.

La vitesse de cette boucle compte beaucoup. Un bras industriel se corrige environ mille fois par seconde. Et un retard est dangereux : si l'eau met dix secondes à changer de température, vous tournez trop le robinet, puis trop dans l'autre sens. Une machine dont la boucle réagit trop tard se met à osciller de la même manière.

## Que signifie « degré de liberté » ?

**C'est un mouvement indépendant que la machine peut faire.** Une porte en a un, elle pivote. Un tiroir en a un, il coulisse. Pour placer un objet n'importe où et dans n'importe quelle orientation, il en faut six : avant-arrière, gauche-droite, haut-bas, et trois rotations. C'est pour cela que la plupart des bras industriels ont six articulations. Votre bras en compte sept, ce qui vous permet de garder la main immobile en bougeant le coude.

## Force, couple, vitesse, puissance

**Le couple est la force d'une rotation.** Pour desserrer un écrou, vous prenez une clé plus longue : la même force de la main produit un couple plus grand. Un robot qui tient une charge bras tendu souffre pour la même raison, car la charge est loin de l'épaule.

Un moteur électrique tourne naturellement vite et sans grande force. Un robot a besoin du contraire. On intercale donc un **réducteur**, un jeu d'engrenages qui échange de la vitesse contre du couple, comme le petit pignon d'un vélo dans une côte.

La **puissance** combine les deux : la force multipliée par la vitesse. La **densité de puissance** la rapporte au poids du moteur. C'est la grandeur qui décide si une machine peut sauter ou seulement marcher.

## Ce que sont la précision et la répétabilité

Lancez dix fléchettes. Si elles se plantent toutes au même endroit, loin du centre, vous êtes **répétable** mais pas **précis**. Les robots industriels sont dans ce cas : ils reviennent au même point à quelques centièmes de millimètre, mais l'endroit exact dépend d'un réglage. Pour répéter un geste enseigné, la répétabilité suffit. Pour saisir un objet qu'une caméra vient de repérer, il faut aussi la précision.

## Structuré ou non structuré ?

Un **environnement structuré** est aménagé pour la machine : pièces toujours à la même place, lumière constante, aucun passant. Une usine en est l'exemple. Un **environnement non structuré** ne prévient pas : une chambre d'enfant, un chantier, un trottoir un jour de marché. Ce mot explique mieux que tout autre pourquoi une tâche est automatisée depuis quarante ans et une autre, apparemment semblable, toujours pas.

## Comment lire un taux de réussite ?

Un robot réussit 99 prises sur 100. Le chiffre impressionne. À 400 prises par heure, il échoue pourtant quatre fois par heure, et quelqu'un doit venir. La bonne question est donc : **combien de temps travaille-t-il entre deux interventions humaines ?** Passer de 99 à 99,9 % divise les interventions par dix, et ce dernier pas demande souvent plus d'efforts que tous les précédents.

## Les mots que l'on emploie souvent de travers

- **Automatique** : suit un programme. **Autonome** : choisit face à l'imprévu. **Téléopéré** : piloté par un humain à distance. Les trois peuvent se ressembler sur une vidéo.
- **Charge utile** : le poids que la machine peut porter en plus du sien.
- **Autonomie** a deux sens : la durée de fonctionnement sur une batterie et la capacité à décider seul. Les fiches précisent lequel.
- **Un drone** n'est pas forcément autonome. La plupart sont pilotés.

---
