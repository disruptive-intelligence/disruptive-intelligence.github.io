---
title: Partie 9 — Réseau physique et télécom
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Le cours [Réseau](../../reseau/reseau/index.md) explique comment les données trouvent leur chemin. Celui-ci s'intéresse à ce qu'elles traversent : du cuivre, du verre et des ondes. Une bonne partie des pannes dites « réseau » se jouent à ce niveau, avant toute question d'adresse ou de configuration.

## 34. RJ45, Ethernet et catégories de câbles

La **RJ45** est la prise à clip ; **Ethernet** est le protocole qui y circule. Le nom exact du connecteur est *8P8C*, pour huit positions et huit contacts, mais personne ne l'emploie au quotidien.

![Cordon réseau rouge terminé par une fiche RJ45](../../../assets/materiel-informatique-connectique-rj45.webp)

*Un cordon de brassage terminé par une fiche RJ45. On voit les huit contacts et la languette de verrouillage. Image : www.heimnetzwerke.net, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Patch_cable_with_RJ45_connector.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Le câble contient quatre **paires torsadées**. Les deux fils d'une paire transportent des signaux opposés, comme dans un câble XLR, et la torsion fait qu'une perturbation les touche également. Chaque paire a un pas de torsion différent, pour ne pas perturber ses voisines.

La **catégorie** garantit un comportement jusqu'à une certaine fréquence, donc un débit sur une distance donnée.

| Catégorie | Débit garanti | Distance | Remarque |
|---|---|---|---|
| **Cat5e** | 1 Gb/s, et 2,5 Gb/s le plus souvent | 100 m | Encore très répandu |
| **Cat6** | 1 à 5 Gb/s, 10 Gb/s sur une courte distance | 100 m, jusqu'à 55 m à 10 Gb/s | Bon choix domestique |
| **Cat6a** | 10 Gb/s | 100 m | Bon choix pour une installation neuve |
| **Cat7** | 10 Gb/s | 100 m | Norme prévue pour d'autres prises que la RJ45 |
| **Cat8** | 25 à 40 Gb/s | 30 m | Centres de données |

La distance de 55 mètres en Cat6 suppose de bonnes conditions. Dans un faisceau serré de nombreux câbles, elle descend plutôt vers 37 mètres, parce que les câbles se perturbent entre eux.

Méfiez-vous des câbles vendus comme Cat7 ou Cat8 pour la maison. Beaucoup ne respectent pas la norme dont ils portent le nom. Évitez surtout les câbles **CCA**, en aluminium recouvert de cuivre. Moins chers, ils résistent plus au courant, chauffent en PoE et cassent facilement. Un bon câble porte la mention « cuivre » ou *bare copper*.

### Blindage

Le blindage entoure les paires, ou le câble entier, d'une feuille ou d'une tresse métallique. L'écriture normalisée comporte deux parties : ce qui entoure l'ensemble, puis ce qui entoure chaque paire. Un **U/UTP** n'a aucun blindage, un **F/UTP** possède une feuille autour de l'ensemble, un **S/FTP** cumule une tresse générale et une feuille par paire. Les vieux sigles FTP et STP se rencontrent encore.

Le câble non blindé suffit chez soi. Le blindage devient utile près de moteurs, dans un atelier, ou quand un câble longe des lignes électriques. Il doit être relié à la terre, sans quoi il peut se comporter comme une antenne et aggraver ce qu'il devait corriger.

### Vitesses négociées et auto-négociation

Quand on relie deux équipements, ils comparent leurs capacités et retiennent la vitesse la plus élevée qu'ils ont en commun : 100 Mb/s, 1, 2,5, 5 ou 10 Gb/s. Si une paire est coupée ou que le signal est mauvais, ils se rabattent sur une vitesse inférieure. La liaison *fonctionne*, mais lentement, et personne ne s'en aperçoit pendant des mois.

> **À retenir.** Chez soi, un câble Cat6 non blindé, en cuivre, couvre les besoins pour longtemps. Pour des câbles noyés dans les murs, le Cat6a coûte un peu plus et évite d'y revenir. Le débit réel reste celui du plus lent de la chaîne : carte réseau, câble, commutateur ou box.

**Cas concret.** Une offre fibre à 2 Gb/s plafonne à 940 Mb/s en filaire. Rien n'est en panne : c'est ce que donne une liaison à 1 Gb/s une fois retirées les informations de service. La carte de l'ordinateur ou la prise de la box ne va pas plus loin. Pour dépasser cette limite, il faut du 2,5 Gb/s à *chaque* maillon. La section 47.8 traite le cas d'une liaison bloquée à 100 Mb/s.

## 35. PoE en détail

Le **PoE**, ou *Power over Ethernet*, fait passer l'alimentation électrique dans le câble réseau, en plus des données. Un seul câble suffit pour une caméra, une borne Wi-Fi au plafond, un téléphone de bureau ou un lecteur de badge.

### Les standards et leur puissance

| Norme | Nom courant | Fournie par le commutateur | Disponible pour l'appareil |
|---|---|---|---|
| 802.3af | PoE | 15,4 W | 12,95 W |
| 802.3at | PoE+ | 30 W | 25,5 W |
| 802.3bt, type 3 | PoE++ | 60 W | 51 W |
| 802.3bt, type 4 | PoE++ | 90 W | 71,3 W |

L'écart entre les deux dernières colonnes correspond aux pertes dans un câble de cent mètres. Comme avec l'USB, une négociation précède l'envoi du courant : le commutateur vérifie que l'appareil accepte le PoE. On peut donc brancher sans crainte un ordinateur ordinaire sur un port PoE.

Il existe une exception, le PoE **passif**, employé par certains équipements bon marché. Il envoie sa tension en permanence, sans rien demander. Branché sur un appareil qui ne l'attend pas, il peut le détruire. On vérifie donc la présence d'une norme 802.3 sur la fiche.

### Qui fournit le courant

Le plus simple est un **commutateur PoE**, qui alimente directement ce que l'on y branche. Un **injecteur** ajoute le courant sur une seule liaison, quand le commutateur ne sait pas le faire. À l'autre bout, un **splitter** sépare les données et le courant pour un appareil qui ne connaît pas le PoE.

> **À retenir.** Un commutateur a un **budget PoE** total, inférieur à la somme de ses ports. Un modèle de 24 ports PoE+ annoncé à 370 W ne peut pas fournir 30 W partout, ce qui en demanderait 720. On additionne la consommation des appareils avant l'achat, et l'on garde une marge.

**Cas concret.** Une caméra extérieure redémarre chaque soir. De jour, tout va bien. La nuit, elle allume son éclairage infrarouge et son chauffage, et sa consommation dépasse ce que le port peut fournir. L'interface du commutateur confirme les coupures. On place la caméra sur un port PoE+, ou l'on remplace le câble s'il est trop long ou de mauvaise qualité.

**Sécurité.** Une prise réseau alimentée à l'extérieur d'un bâtiment est aussi un accès au réseau. Quelqu'un peut décrocher la caméra et brancher son ordinateur. On isole donc ces prises dans un réseau à part, et l'on active le contrôle d'accès 802.1X quand l'équipement le permet.

## 36. Fibre optique, SFP/SFP+ et téléphonie

### Fibre optique

Dans une fibre, l'information voyage sous forme de *lumière*, guidée par un fil de verre plus fin qu'un cheveu. Elle ne craint pas les parasites électriques, parcourt des kilomètres et n'a pas de limite de débit que l'on atteigne en pratique : pour aller plus vite, on change les équipements aux extrémités, pas la fibre.

La fibre **monomode** a un cœur très fin, de 9 micromètres environ, dans lequel la lumière suit un seul trajet. Elle convient aux longues distances et équipe les opérateurs. La fibre **multimode** a un cœur plus large ; la lumière y emprunte plusieurs trajets qui finissent par se brouiller. Elle se limite à quelques centaines de mètres, à l'intérieur d'un bâtiment, avec des équipements moins chers. Les deux ne se mélangent pas. La couleur aide à les reconnaître : jaune pour le monomode, orange, turquoise ou violet pour le multimode.

Les connecteurs courants sont le **SC**, carré, que l'on pousse, et le **LC**, deux fois plus petit, à clip. Leur extrémité est polie droite (**UPC**, repérée en bleu) ou en biais (**APC**, repérée en vert). On ne relie jamais un connecteur vert à un connecteur bleu : les faces ne se touchent pas correctement, le signal est mauvais et l'on peut les abîmer.

![Jarretière optique jaune à connecteurs bleus, dans son sachet](../../../assets/materiel-informatique-connectique-lc.webp)

*Une jarretière monomode, à gaine jaune, terminée par des connecteurs SC bleus, donc à polissage droit. Image : Asurnipal, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Optical_fiber_connectors-optical_patch_cable-01ASD.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Dans un logement, l'offre **FTTH** amène la fibre jusqu'à une prise murale. Un boîtier appelé **ONT**, parfois intégré à la box, convertit alors la lumière en signal électrique.

### SFP / SFP+ : les modules enfichables

Un équipement professionnel n'a pas toujours de prise fibre fixe. Il possède des cages où l'on glisse un petit module, le **SFP**, choisi selon le câble et la distance.

| Module | Débit | Usage |
|---|---|---|
| SFP | 1 Gb/s | Liaisons entre commutateurs d'accès |
| SFP+ | 10 Gb/s | Serveurs, cœur de petits réseaux |
| SFP28 | 25 Gb/s | Serveurs récents |
| QSFP+, QSFP28 | 40 et 100 Gb/s | Cœur de réseau |
| QSFP-DD, OSFP | 400 Gb/s et plus | Grands centres de données |

Pour relier deux équipements voisins, on emploie un **DAC**, un câble de cuivre terminé à chaque bout par un module. Il est économique, fiable et consomme peu, sur quelques mètres. Le sigle est le même que celui du convertisseur audio du [chapitre 31](08-partie-8-audio.md#31-jack-audio-numerique-et-dac), sans aucun rapport.

> **À retenir.** Les modules rendent un commutateur modulaire : le même port accueille de la fibre ou du cuivre. Deux vérifications s'imposent. Les deux extrémités d'une liaison doivent utiliser le même type de lumière. Et certains fabricants refusent les modules d'une autre marque.

**Sécurité.** Ne regardez jamais dans une fibre ou un module en service. La lumière est infrarouge, donc invisible, et peut blesser l'œil sans que vous vous en rendiez compte.

### Téléphonie : RJ11

La **RJ11** est la petite prise du téléphone et de l'ADSL, plus étroite que la RJ45. Elle entre dans une prise RJ45, sans y fonctionner.

Le réseau téléphonique en cuivre est en cours de fermeture en France, commune par commune, avec un achèvement prévu pour 2030[^m36-cuivre]. Une étape importante est prévue le 31 janvier 2027, avec l'arrêt technique dans plus de deux mille communes. La box n'est pas seule concernée. Des ascenseurs, des alarmes, des terminaux de paiement, des téléassistances et des équipements industriels utilisent encore une ligne en cuivre, parfois sans que personne ne s'en souvienne. Leur recensement est la vraie difficulté pour une organisation.

**Erreur fréquente.** Plier une jarretière optique comme un câble Ethernet. Un rayon trop serré laisse la lumière s'échapper, voire casse le verre. Un cordon pincé derrière un meuble suffit à couper une connexion. La poussière est l'autre ennemi : on laisse les capuchons en place, et l'on nettoie un connecteur avec un outil prévu pour cela, jamais avec le doigt.

## 37. Wi-Fi (jusqu'à Wi-Fi 7) et protocoles sans fil

### Les générations

| Norme | Nom | Bandes | Année |
|---|---|---|---|
| 802.11n | Wi-Fi 4 | 2,4 et 5 GHz | 2009 |
| 802.11ac | Wi-Fi 5 | 5 GHz | 2013 |
| 802.11ax | Wi-Fi 6 | 2,4 et 5 GHz | 2019 |
| 802.11ax | Wi-Fi 6E | Ajout de la bande des 6 GHz | 2021 |
| **802.11be** | **Wi-Fi 7** | 2,4, 5 et 6 GHz | 2024 |
| 802.11bn | Wi-Fi 8 | 2,4, 5 et 6 GHz | Norme attendue vers 2028 |

Le **Wi-Fi 8** change de priorité. Il ne cherche pas un débit de pointe supérieur, mais une liaison plus régulière : moins de coupures en se déplaçant, une meilleure coordination entre les bornes, un signal plus stable en limite de portée. Des composants ont été annoncés avant la fin de la normalisation, comme à chaque génération. Il n'y a pas de raison d'attendre.

### Les bandes — un compromis portée/débit

Plus une onde a une fréquence élevée, plus elle transporte de données, et moins elle traverse les murs. La bande des **2,4 GHz** porte loin, mais elle est lente et partagée avec les voisins, le Bluetooth et le four à micro-ondes. La bande des **5 GHz** est plus rapide et porte moins loin. La bande des **6 GHz** est rapide et peu encombrée, avec une portée encore plus courte.

### Ce qu'apporte le Wi-Fi 7

Trois nouveautés expliquent un débit théorique qui dépasse 40 Gb/s. La première est la largeur des **canaux**, qui peut atteindre 320 MHz dans la bande des 6 GHz, comme une route dont on double les voies. La deuxième est une modulation plus fine, la **4096-QAM**, qui transmet davantage d'information à chaque signal, à condition d'être très près de la borne.

La troisième, la plus utile, est le **MLO**, pour *Multi-Link Operation*. Un appareil peut entretenir des liens dans plusieurs bandes, et passer de l'une à l'autre presque instantanément, ou les utiliser ensemble. La latence devient plus régulière.

Il faut tempérer ces chiffres. En Europe, la partie autorisée de la bande des 6 GHz est plus étroite qu'aux États-Unis, et n'offre la place que d'un seul canal de 320 MHz. La plupart des téléphones ne possèdent que deux antennes. Surtout, l'air est un milieu *partagé* : tous les appareils d'une borne se relaient. À quelques mètres, 1 à 2 Gb/s réels constituent déjà un excellent résultat.

Pour couvrir une grande surface, plusieurs bornes forment un seul réseau. On parle de réseau **maillé**, ou *mesh*, quand elles communiquent entre elles sans fil. Reliées par un câble Ethernet, elles fonctionnent nettement mieux.

> **À retenir.** Le Wi-Fi est lent *loin* de la box ? C'est une question de couverture : rapprochez-vous, ou ajoutez une borne. Il est lent *près* de la box, dans un immeuble ? C'est une question d'encombrement : passez en 5 ou en 6 GHz.

**Sécurité.** On choisit **WPA3** dès que les appareils l'acceptent, et une longue phrase de passe. La bande des 6 GHz l'impose d'ailleurs, ou son équivalent pour les réseaux ouverts, ce qui en exclut les vieux réglages. Ce n'est pas une protection à elle seule : la séparation des réseaux compte autant, avec les invités et les objets connectés d'un côté, les ordinateurs de l'autre. La fiche [Segmentation réseau](../../../cyber/notions/segmentation-reseau.md) en explique le principe.

### Autres protocoles sans fil de courte portée

| Technologie | Portée | Usage |
|---|---|---|
| **Bluetooth** | Une dizaine de mètres | Audio, claviers, accessoires |
| **NFC** | Quelques centimètres | Paiement, badges, appairage |
| **UWB** | Une dizaine de mètres | Localisation précise, clés de voiture |
| **Zigbee** | Maillage | Capteurs et ampoules connectés |
| **Thread** | Maillage | Domotique récente |

Dans un réseau maillé, chaque appareil branché au secteur relaie les messages des autres, ce qui étend la portée. Zigbee et Thread consomment très peu : un capteur de porte fonctionne des mois ou des années sur une pile, ce que le Wi-Fi ne permettrait guère.

**Matter** se situe au-dessus. C'est un langage commun, qui fonctionne sur Thread, sur le Wi-Fi ou sur Ethernet, et permet à des produits de marques différentes de se comprendre. On retrouve la distinction du chapitre 2 : Thread transporte, Matter donne le sens.

**Sécurité.** Un badge sans contact n'est pas automatiquement un badge sûr. D'anciens modèles se copient en quelques secondes avec un appareil du commerce. Le chapitre 44 y revient.

## 38. Câblage domestique et baie de brassage

### Le principe : du fixe et du mobile

Une installation propre sépare deux sortes de câbles. Le **câblage fixe** court dans les murs et les faux plafonds ; on le pose une fois et l'on n'y touche plus. Il relie chaque prise murale à un point central. Les **cordons**, courts et souples, se branchent aux deux extrémités et se remplacent en une seconde.

Dans un logement, le point central est le **coffret de communication**, souvent près du tableau électrique. Dans un bureau, c'est une **baie**. Les câbles fixes y arrivent à l'arrière d'un **panneau de brassage**, dont la façade présente une rangée de prises numérotées. Un cordon relie ensuite chaque prise utile au commutateur.

```mermaid
flowchart LR
  P["Ordinateur"] ---|cordon| M["Prise murale<br/>bureau 12"]
  M ---|câble fixe dans le mur| B["Panneau de brassage<br/>port 12"]
  B ---|cordon| S["Commutateur"]
  S --- R["Routeur, box"]
```


### Pourquoi cette séparation

Un câble souple supporte d'être manipulé, un câble rigide non. En concentrant tous les changements sur les cordons, on protège la partie que l'on ne peut pas remplacer sans ouvrir un mur. Déplacer un poste, contourner un port en panne ou réorganiser le réseau se fait en façade, en quelques secondes.

Quelques règles de pose évitent la plupart des ennuis :

- laisser une distance avec les câbles électriques, et ne les croiser qu'à angle droit ;
- ne pas dépasser 90 mètres de câble fixe, ce qui laisse 10 mètres pour les cordons ;
- respecter le même ordre de couleurs aux deux bouts, T568A ou T568B ;
- ne détorsader les paires que sur un petit centimètre ;
- étiqueter les deux extrémités, puis tester chaque liaison.

> **À retenir.** Prise murale, câble fixe, panneau de brassage, commutateur : quatre éléments, et une étiquette à chaque bout. C'est l'étiquetage qui sépare une installation que l'on peut dépanner d'une installation que l'on subit.

**Cas concret.** Une prise murale ne donne plus de réseau. L'étiquette indique le port 12 du panneau. On remplace d'abord le cordon, coupable le plus fréquent, puis on essaie un autre port du commutateur. Si rien ne change, un testeur branché aux deux bouts montre qu'une paire est coupée dans le câble fixe. Sans étiquette, il aurait fallu essayer quarante-huit prises.

[^m36-cuivre]: Arcep, *La fermeture du réseau cuivre*. https://www.arcep.fr/la-regulation/grands-dossiers-reseaux-fixes/la-fermeture-du-reseau-cuivre.html
