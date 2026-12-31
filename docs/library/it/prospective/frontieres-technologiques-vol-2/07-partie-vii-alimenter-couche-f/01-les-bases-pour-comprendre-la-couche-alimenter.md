---
title: Les bases pour comprendre la couche Alimenter
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VII — Alimenter (couche F)
  - index.md
---

Watt, kilowattheure, tension, rendement : ces mots reviennent partout et sont souvent confondus. Cette page les explique une fois pour toutes, avec des ordres de grandeur que vous pourrez réutiliser.

## Qu'est-ce que l'énergie ?

**C'est ce qu'il faut dépenser pour changer quelque chose** : chauffer de l'eau, soulever une caisse, éclairer une pièce, faire avancer un train. On ne la crée pas et on ne la détruit pas. On la transforme. L'essence contient une énergie chimique, le moteur la change en mouvement et surtout en chaleur.

« Produire de l'énergie » veut donc dire la mettre sous une forme utile. « Consommer » veut dire la rendre inutilisable, presque toujours en chaleur tiède dispersée dans l'air.

## Énergie et puissance : la confusion la plus répandue

**La puissance est un débit. L'énergie est une quantité.** Un robinet coule plus ou moins fort : c'est la puissance, en **watts** (W). Au bout d'une heure, la baignoire contient une certaine quantité d'eau : c'est l'énergie, en **wattheures** (Wh).

Un radiateur de 1 000 watts allumé une heure consomme 1 000 wattheures, soit 1 **kilowattheure** (kWh). Allumé deux heures, il en consomme 2. Sa puissance n'a pas changé.

| Repère | Puissance | Repère | Énergie |
|---|---|---|---|
| Ampoule LED | 10 W | Batterie de téléphone | 0,015 kWh |
| Bouilloire | 2 000 W (2 kW) | Batterie de voiture électrique | 50 à 80 kWh |
| Voiture en ville | 10 à 20 kW | Un litre d'essence | environ 9 kWh |
| Grande éolienne terrestre | 3 à 6 mégawatts (MW) | Un foyer français, par an, hors chauffage | environ 2 500 kWh |
| Réacteur nucléaire | environ 1 000 MW, soit 1 gigawatt (GW) | Consommation d'électricité de la France, par an | environ 450 milliards de kWh |

Ce tableau suffit à repérer beaucoup d'erreurs. Un article qui annonce « une batterie de 100 mégawatts » ne dit pas combien de temps elle tient. Il manque les mégawattheures.

## Tension et intensité

Comparez l'électricité à l'eau dans un tuyau. La **tension**, en volts, est la pression. L'**intensité**, en ampères, est le débit. La puissance est le produit des deux.

Pour transporter une même puissance, on peut donc choisir beaucoup de pression et peu de débit, ou l'inverse. Or c'est le débit qui échauffe les câbles, et les pertes augmentent avec son carré : diviser l'intensité par dix divise les pertes par cent. C'est pourquoi les grandes lignes transportent l'électricité à 400 000 volts, avant de l'abaisser près des villes.

**Continu ou alternatif ?** Dans un courant **continu**, celui d'une pile, les électrons vont toujours dans le même sens. Dans un courant **alternatif**, celui de la prise, ils changent de sens cent fois par seconde, soit cinquante allers-retours, ce que l'on note 50 hertz. L'alternatif s'est imposé parce qu'un simple **transformateur** suffit à changer sa tension.

## Le rendement

**C'est la part de l'énergie que l'on récupère sous la forme voulue.** Un moteur électrique restitue environ 90 % de l'électricité reçue. Un moteur à essence convertit en mouvement 20 à 40 % du carburant. Une ancienne ampoule changeait 5 % de l'électricité en lumière et le reste en chaleur.

Convertir de la **chaleur** en électricité coûte particulièrement cher. Une loi de la physique fixe un plafond, qui dépend de l'écart de température entre la source chaude et la source froide. Une centrale nucléaire actuelle convertit environ un tiers de sa chaleur. Le reste part dans la rivière ou dans le panache blanc des tours. Ce panache est de l'eau, pas de la fumée.

## Comment fonctionne une batterie ?

Une batterie a deux côtés, les **électrodes**, séparés par un milieu que traversent des atomes chargés, les **ions** : l'**électrolyte**. À la décharge, les ions passent d'un côté à l'autre à l'intérieur. Les électrons, qui ne peuvent pas emprunter ce chemin, font le tour par le fil et alimentent votre appareil au passage. À la charge, tout repart en sens inverse.

Une unité s'appelle une **cellule**. On en assemble plusieurs dans un **module**, puis des modules dans un **pack**, avec un refroidissement et une surveillance électronique. Un aller-retour complet est un **cycle**.

## Comment fonctionne une centrale ?

Presque toutes les grandes centrales font la même chose : elles chauffent de l'eau, la vapeur pousse une **turbine**, la turbine fait tourner un **alternateur**, une masse de cuivre et d'aimants qui produit le courant. Seule change la source de chaleur : charbon, gaz, uranium, sous-sol ou, un jour, fusion. Un barrage et une éolienne font tourner la machine directement. Un panneau solaire est l'exception, puisqu'il transforme la lumière en courant sans rien faire tourner.

**Capacité et production** diffèrent. Un gigawatt de solaire et un gigawatt de nucléaire ne livrent pas la même quantité d'électricité dans l'année. Le premier produit au maximum à midi l'été, le second presque tout le temps. Le rapport entre la production réelle et la production théorique maximale s'appelle le **facteur de charge** : environ 15 % pour le solaire en France, 25 % pour l'éolien terrestre, 70 à 80 % pour le nucléaire.

## Pourquoi un réseau est-il si délicat ?

L'électricité circule presque à la vitesse de la lumière et ne s'accumule pas dans les fils. Au moment où vous allumez une bouilloire, une centrale doit fournir un peu plus. Si elle ne le fait pas, tous les alternateurs du continent ralentissent légèrement, et la fréquence passe sous 50 hertz. Surveiller ce nombre revient à prendre le pouls du réseau. Un écart trop grand déclenche des coupures de protection, qui peuvent s'enchaîner. C'est ainsi que commence une panne générale.

## Les mots que l'on emploie souvent de travers

- **Pilotable** : que l'on allume quand on veut. **Variable** : qui dépend du vent ou du soleil.
- **Vecteur énergétique** : une forme de transport de l'énergie, comme l'électricité ou l'hydrogène. Ce n'est pas une source, puisqu'il faut d'abord le produire.
- **Kilowatt-crête** : la puissance d'un panneau solaire dans des conditions idéales de laboratoire.
- **Électricité** n'est pas synonyme d'**énergie**. En France, elle ne représente qu'un quart environ de l'énergie que l'on consomme. Le reste est surtout du pétrole et du gaz.

---
