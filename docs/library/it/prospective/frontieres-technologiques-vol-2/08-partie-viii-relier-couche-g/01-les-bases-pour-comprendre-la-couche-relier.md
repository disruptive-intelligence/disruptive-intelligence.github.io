---
title: Les bases pour comprendre la couche Relier
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VIII — Relier (couche G)
  - index.md
---

Cette page explique ce qu'est une onde radio, comment un message traverse un réseau et pourquoi les mots débit, latence et bande passante désignent trois choses différentes.

## Comment une information devient-elle un signal ?

**On modifie quelque chose que l'autre peut observer.** Deux enfants se parlent d'une fenêtre à l'autre avec une lampe : allumée, éteinte. Une fibre optique fait cela des milliards de fois par seconde. Un câble de cuivre fait varier une tension. Une antenne fait varier une onde.

Une **onde radio** est de la même nature que la lumière, avec des vagues plus longues et invisibles. On la caractérise par sa **fréquence**, le nombre de vagues par seconde, en hertz. Pour transporter un message, on modifie légèrement sa hauteur, son rythme ou son décalage. C'est la **modulation**.

## Fréquence basse ou fréquence haute ?

| Fréquence | Comportement | Usage |
|---|---|---|
| Basse (700 à 900 MHz) | va loin, traverse les murs, transporte peu | couverture des campagnes |
| Moyenne (1,8 à 3,8 GHz) | compromis | l'essentiel de la 4G et de la 5G en ville |
| Très haute (26 GHz et plus) | transporte énormément, s'arrête au premier mur | stades, gares, liaisons fixes |

Le grave d'une fête traverse les cloisons, l'aigu reste dans la pièce. Les ondes radio se comportent de façon comparable. Aucune fréquence ne réunit la portée et le débit, et un opérateur doit donc en combiner plusieurs.

## Débit, latence, bande passante, gigue

- **Le débit** est la quantité transmise par seconde. C'est la largeur d'une autoroute.
- **La latence** est le temps que met un message pour arriver. C'est la durée du trajet.
- **La bande passante**, au sens strict, est la largeur de la plage de fréquences utilisée. Plus elle est large, plus le débit peut être élevé. Dans le langage courant, on dit souvent bande passante pour débit.
- **La gigue** est l'irrégularité du délai. Un bus qui passe toutes les dix minutes à l'heure près est plus utile qu'un bus qui passe en moyenne toutes les huit minutes, n'importe quand.

Le débit maximal d'une liaison dépend de sa largeur de bande et du rapport entre le signal et le bruit. Claude Shannon l'a démontré en 1948. Dans une pièce calme, on se comprend en chuchotant. Dans un bar, il faut parler lentement ou crier. Les systèmes actuels approchent de cette limite. Pour aller plus loin, il faut donc plus de spectre, plus d'antennes ou des antennes plus proches.

## Comment un message traverse-t-il un réseau ?

![Coupe d'un câble sous-marin : huit couches concentriques numérotées, de la gaine extérieure aux fibres du centre.](../../../../assets/frontieres-technologiques-vol-2-08-cable-sous-marin.webp){ width="574" }

*Un câble sous-marin en coupe. Les fibres optiques (8) n'occupent que le centre. Tout le reste, dont les fils d'acier (3), sert à les protéger. Crédit : Oona Räisänen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Submarine_cable_cross-section_3D_plain.svg), domaine public.*

**Par petits paquets.** Votre photo est découpée en morceaux numérotés. Chacun porte l'adresse d'arrivée, comme une carte postale. Des machines de tri, les **routeurs**, l'aiguillent de proche en proche. Les morceaux peuvent emprunter des chemins différents et se présenter dans le désordre. L'appareil du destinataire les remet dans l'ordre et redemande ceux qui manquent.

Ce fonctionnement est robuste, puisque l'on contourne une panne. Il est aussi imprévisible, car un paquet peut attendre derrière d'autres. Vous verrez pourquoi un robot s'en accommode mal.

Une règle partagée par tous s'appelle un **protocole**. C'est l'équivalent de la politesse au téléphone : qui parle en premier, comment signaler que l'on a compris, comment raccrocher.

## De quoi un réseau mobile est-il fait ?

Votre téléphone dialogue avec une **antenne**, qui couvre une **cellule**. Quand vous vous déplacez, une cellule vous confie à la suivante. L'ensemble des antennes forme le **réseau d'accès**. Derrière se trouve le **cœur de réseau** : des serveurs qui vérifient votre abonnement, savent où vous êtes et relient votre appel ou votre connexion au reste du monde.

Retenez cette séparation. Beaucoup de promesses de la 5G dépendent du cœur, alors que le logo affiché sur votre écran ne parle que de l'antenne.

## Cloud, serveur, périphérie

**Le cloud** n'est pas un nuage. Ce sont les ordinateurs de quelqu'un d'autre, dans de grands bâtiments, que l'on loue à la demande. **Un serveur** est un ordinateur qui répond à des demandes. **La périphérie** (*edge*) désigne tout ce qui se trouve près de vous plutôt que dans ces grands bâtiments : une armoire au pied d'une antenne, une machine dans l'atelier.

## Les mots que l'on emploie souvent de travers

- **Mégabit et mégaoctet.** Un octet vaut huit bits. Une connexion de 100 mégabits par seconde télécharge environ 12 mégaoctets par seconde. Les opérateurs annoncent des bits, les fichiers se mesurent en octets.
- **Couverture** ne dit rien du débit. Une carte de couverture indique où l'on capte quelque chose, pas ce que l'on peut en faire.
- **Wi-Fi** n'est pas synonyme d'**Internet**. Le premier est une liaison radio de quelques dizaines de mètres, le second un réseau mondial.

---
