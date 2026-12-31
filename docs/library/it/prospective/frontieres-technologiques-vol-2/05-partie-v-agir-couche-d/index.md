---
title: Partie V — Agir (couche D)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
---

*Chapitres 14 à 17 — 21 fiches*

**La question de cette partie : comment une machine modifie-t-elle le monde physique de façon contrôlée, répétable et sûre ?**

Un programme qui se trompe affiche une mauvaise réponse. Une machine qui se trompe casse un objet, blesse quelqu'un ou tombe du ciel. Cette partie réunit tout ce qui bouge : le bras qui soude une carrosserie, l'aspirateur qui fait le tour du salon, le drone qui inspecte un pont, le taxi sans conducteur, l'humanoïde des vidéos promotionnelles.

Tous ont le même squelette. Des capteurs observent, un calculateur choisit, un moteur agit, et l'on recommence aussitôt en regardant l'effet obtenu. Ce qui les distingue est surtout l'endroit où ils travaillent. Plus cet endroit est rangé et prévisible, plus la tâche est facile.

## Ce que vous allez trouver ici

### 1. Les robots et leurs milieux (chapitre 14)

- **Les robots industriels** sont des bras qui répètent un geste avec une grande précision dans un atelier conçu pour eux. **Les cobots** sont des versions plus douces, prévues pour travailler près des humains.
- **Les robots mobiles autonomes** transportent des charges dans un entrepôt ou un hôpital en trouvant leur chemin.
- **La manipulation et la préhension** désignent l'art de saisir et de déplacer des objets variés. C'est la capacité la plus difficile de toute la couche.
- **La locomotion** est la façon de se déplacer : roues, chenilles ou pattes.
- **La robotique souple** emploie des machines molles, qui épousent la forme de ce qu'elles touchent.
- **La microrobotique** étudie des engins si petits que les lois du quotidien ne s'y appliquent plus.
- **La robotique médicale** assiste le geste d'un praticien.
- **La robotique agricole** désherbe, trait ou récolte.

### 2. Le robot à forme humaine et ses organes (chapitre 15)

- **Le robot humanoïde** a deux jambes, deux bras et la taille d'un adulte, pour se servir de nos escaliers et de nos outils.
- **Les actionneurs** sont ses muscles : les moteurs placés dans chaque articulation.
- **Les mains et préhenseurs** sont ce qui touche l'objet, de la simple ventouse à la main à cinq doigts.
- **La téléopération** est le pilotage à distance par un humain, que beaucoup de démonstrations oublient de mentionner.

### 3. Les engins loin de leur opérateur (chapitre 16)

- **Les drones aériens** volent sans personne à bord.
- **Les systèmes terrestres sans équipage** roulent dans les mines, les champs ou les convois.
- **Les systèmes maritimes et sous-marins** naviguent seuls, parfois pendant des semaines sans contact.
- **Les essaims** sont des groupes de machines qui se coordonnent sans chef.
- **L'autonomie supervisée** est le régime le plus courant : la machine agit, un humain surveille.

### 4. Circuler parmi les humains (chapitre 17)

- **Les véhicules autonomes** conduisent sur route sans intervention.
- **Le domaine de conception opérationnelle** est la liste des conditions dans lesquelles un système a été validé. Il ne faut rien en attendre au-dehors.
- **L'autonomie maritime, aérienne et ferroviaire** montre pourquoi un métro peut se passer de conducteur et un avion de ligne beaucoup plus difficilement.
- **La localisation et la cartographie** répondent à la question « où suis-je ? ».

## Les deux contraintes qui commandent tout

**Une machine mobile porte son énergie, et cette énergie pèse.** Vous voulez qu'un drone vole plus longtemps ? Vous ajoutez une batterie. Il devient plus lourd, consomme donc davantage, et il lui faudrait encore une batterie. À partir d'un certain point, le poids ajouté mange tout le gain. C'est la même raison qui fait qu'un randonneur ne double pas la durée de sa marche en doublant ses provisions.

**Saisir est plus difficile que se déplacer.** On croit volontiers le contraire, parce que nous attrapons un verre sans y penser. Pourtant, au moment du contact, tout change d'un coup. Il faut doser une force et pas seulement viser une position. Deux gobelets identiques à l'œil n'ont pas le même poids selon qu'ils sont vides ou pleins. Et celui qui tombe ne remonte pas. Les robots savent marcher et ouvrir une porte de placard leur demande encore un effort considérable.

## De quoi cette couche dépend, et pourquoi

**Des couches Percevoir et Apprendre.** Une machine agit sur ce qu'elle a vu et selon ce qu'elle a décidé. Si l'image est fausse, le geste l'est aussi.

**De la couche Alimenter.** La batterie fixe la durée de travail et une partie du poids.

**De la mécanique de précision.** Les engrenages des articulations tolèrent des écarts de quelques millièmes de millimètre. Peu d'usines savent les produire en série.

**De l'électronique de puissance.** Elle transforme le courant de la batterie en ordres pour les moteurs, des milliers de fois par seconde.

**D'aimants puissants.** Les moteurs compacts contiennent des terres rares, dont le raffinage est très concentré en Chine.

## Ce que cette couche rend possible

Automatiser un travail physique, inspecter ce qu'on ne peut pas atteindre, transporter, opérer, cultiver, explorer un fond marin ou un site contaminé.

## Ce qui a le plus bougé en cinq ans

Les machines coûtent beaucoup moins cher et se trouvent facilement, surtout les drones et les robots à quatre pattes. Des entreprises emploient des opérateurs à plein temps pour enregistrer des gestes et nourrir l'apprentissage. Des modèles relient directement ce que voit la caméra et ce que font les moteurs. Et des taxis sans conducteur transportent des clients payants dans un nombre croissant de villes.

## Ce qui n'a pas bougé

La force qu'un moteur peut fournir pour un poids donné progresse lentement. Le compromis entre force, vitesse et précision demeure. L'usure crée du jeu dans les engrenages, si bien qu'un robot peut se croire au bon endroit et se tromper de quelques millimètres. Enfin, **une réussite filmée reste très loin d'une machine que l'on peut laisser travailler seule**.

## L'erreur la plus fréquente

**Prendre une démonstration préparée pour une autonomie générale.** Cinq questions remettent une vidéo à sa place. Combien d'essais a-t-il fallu ? À quelle vitesse la vidéo est-elle lue ? Qui a préparé la scène ? Quelqu'un pilotait-il à distance ? Et que se passe-t-il quand le geste rate ?

![Une boucle à quatre étapes : percevoir, décider, actionner, se maintenir. En dessous, deux taux de réussite, 95 % en démonstration et 99,9 % en exploitation.](../../../../assets/frontieres-technologiques-vol-2-couche-d-agir.svg)

*La boucle d'une machine qui agit, et les deux taux de réussite que l'on confond.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Agir](01-les-bases-pour-comprendre-la-couche-agir.md)
- [Chapitre 14 — Robotique générale](02-chapitre-14-robotique-generale.md)
- [Chapitre 15 — Humanoïdes et robots généralistes](03-chapitre-15-humanoides-et-robots-generalistes.md)
- [Chapitre 16 — Systèmes sans équipage](04-chapitre-16-systemes-sans-equipage.md)
- [Chapitre 17 — Mobilité autonome](05-chapitre-17-mobilite-autonome.md)
- [Clôture de la couche Agir](06-cloture-de-la-couche-agir.md)
