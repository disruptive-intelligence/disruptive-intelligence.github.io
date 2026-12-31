---
title: Bloc C — Espace, temps et échelle
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - 'Partie II — La carte : les briques du monde technologique'
  - index.md
---

## 8.7 La vitesse finie de l'information

Rien ne transporte d'information plus vite que la lumière. Dans une fibre optique, le signal se propage à environ **200 000 km/s**, soit environ **200 km par milliseconde**.

**Ce que cela borne.** Le chapitre 5 l'a établi sur un exemple : un aller-retour transatlantique ne peut pas descendre sous quelques dizaines de millisecondes. Aucun équipement, aucun protocole, aucun investissement ne franchira cette limite. C'est une borne physique, et c'est ce qui la distingue de toutes les autres contraintes de ce chapitre.

**Trois conséquences qui traverseront le volume.**

**La latence ne s'achète pas comme le débit.** On peut multiplier le débit en ajoutant de la capacité. On ne peut pas raccourcir une distance. C'est pourquoi certaines architectures rapprochent le traitement de la donnée plutôt que l'inverse.

**Un nombre utile pour les architectes de systèmes.** Une base de données copiée entre Paris et Francfort attend, à chaque écriture confirmée des deux côtés, un aller-retour d'environ mille kilomètres de fibre, soit au moins cinq millisecondes. Si une application enchaîne deux cents écritures, l'une après l'autre, l'utilisateur patiente une seconde entière. Doubler la puissance des serveurs n'y changera rien. En revanche, regrouper ces écritures en une seule fait disparaître presque toute l'attente. La physique fixe le prix d'un voyage ; à vous de choisir le nombre de voyages.

**La simultanéité n'existe pas gratuitement.** Deux systèmes distants ne peuvent pas savoir instantanément ce que fait l'autre. Toute coordination suppose des échanges, donc du délai, donc une incertitude sur l'état de l'autre pendant ce délai. Ce n'est pas un problème d'ingénierie logicielle : c'est une contrainte physique, et elle explique une bonne part de la difficulté des systèmes distribués et des systèmes autonomes coordonnés.

**Une boucle de contrôle est bornée par son délai.** Un système qui corrige sa trajectoire ne peut réagir plus vite que le temps nécessaire pour mesurer, décider et agir. Vouloir corriger plus vite que ce délai ne stabilise pas le système : cela le déstabilise. Le chapitre 16 y reviendra ; retenez que **le délai de boucle fixe un plafond de réactivité**, et que ce plafond n'est pas négociable.

**La douche de l'hôtel.** Chacun a vécu cette boucle. L'eau est froide, on ouvre le robinet d'eau chaude, rien ne change, on ouvre davantage, et l'eau devient soudain brûlante. On referme vivement, puis on gèle. Le tuyau met trois secondes à transmettre l'effet du geste, et l'on corrige toutes les secondes. On réagit donc à une situation déjà passée. La solution n'est ni de tourner plus vite ni d'acheter un robinet plus puissant : il faut attendre le retour avant de corriger à nouveau, ou raccourcir le tuyau. Les ingénieurs du contrôle passent une grande partie de leur temps à raccourcir des tuyaux.

## 8.8 Ondes et spectre : le cadre commun

Cette section est la plus dense du chapitre, et elle est celle qui vous servira le plus souvent. Elle établit une fois pour toutes un cadre qui servira à l'optique, au thermique, au radar, au lidar, aux télécommunications et à l'observation.

**Trois grandeurs liées.** Une onde électromagnétique se caractérise par sa **longueur d'onde** et sa **fréquence**, qui varient en sens inverse : longueur d'onde courte, fréquence élevée. L'énergie transportée par unité élémentaire croît avec la fréquence. Radio, micro-ondes, infrarouge, visible, ultraviolet, rayons X ne sont pas des phénomènes de nature différente : ce sont des régions d'un même continuum.

| Bande | Longueur d'onde | Usages typiques |
|---|---|---|
| Radio | mètres à kilomètres | radiodiffusion, communications longue portée |
| Micro-ondes | millimètres à centimètres | radar, réseaux mobiles, liaisons satellite |
| Infrarouge | micromètres à dizaines de micromètres | thermique, vision nocturne, télécoms optiques |
| Visible | environ 0,4 à 0,7 µm | vision humaine, imagerie courante |
| Ultraviolet et au-delà | plus court | stérilisation, lithographie, imagerie médicale |

**L'émission thermique — le point à retenir absolument.** Tout corps émet un rayonnement électromagnétique du seul fait de sa température, et **plus il est chaud, plus le rayonnement émis se déplace vers les courtes longueurs d'onde**.

Cela a une conséquence directe et très pratique :

| Objet | Température | Émet principalement dans |
|---|---|---|
| Corps humain, bâtiment, sol | environ 300 K | infrarouge lointain, autour de 10 µm |
| Moteur, échappement, foyer | quelques centaines de °C | infrarouge moyen |
| Filament, flamme vive | plus de 1 000 K | proche infrarouge et visible |
| Soleil | environ 5 800 K | visible, avec ses maxima au milieu de notre vision |

C'est pourquoi une caméra thermique voit dans le noir : elle ne capte pas de la lumière réfléchie, elle capte le rayonnement **émis** par les objets eux-mêmes. Et c'est pourquoi les capteurs infrarouges sont spécialisés par bande : détecter un corps humain et détecter une source très chaude ne se font pas dans la même région du spectre. Le Volume 2 en tirera tout son traitement de l'optronique ; vous avez ici le socle.

**Les fenêtres atmosphériques.** L'atmosphère n'est pas transparente partout. Certaines longueurs d'onde sont fortement absorbées par la vapeur d'eau ou le dioxyde de carbone, d'autres passent bien. Ces « fenêtres » ne sont pas un choix technique : elles dictent quelles bandes sont utilisables pour observer ou communiquer à travers l'atmosphère. Une bonne partie des choix de conception en observation et en télécommunications en découle directement.

**Le compromis universel.** Voici la règle qui, à elle seule, explique la plupart des architectures que vous rencontrerez.

| Longueur d'onde courte | Longueur d'onde longue |
|---|---|
| meilleure résolution pour une même taille d'antenne ou d'optique | résolution plus grossière |
| moins bonne pénétration : arrêtée par les nuages, la pluie, les murs | traverse mieux les obstacles et les conditions dégradées |
| antennes et optiques plus petites | antennes et optiques plus grandes |
| débit potentiel plus élevé | portée souvent meilleure |

**La finesse de détail accessible dépend du rapport entre la longueur d'onde et la taille de l'ouverture** — antenne, miroir, objectif. Pour un même détail à discerner, allonger la longueur d'onde impose d'agrandir l'ouverture. Cette relation explique la taille des antennes radar, celle des télescopes, la résolution des satellites d'observation, et pourquoi certaines mesures ne peuvent pas être miniaturisées.

**La règle en action.** La finesse angulaire vaut à peu près la longueur d'onde divisée par la taille de l'ouverture. Un satellite placé à 500 kilomètres, avec un miroir d'un mètre et de la lumière visible d'un demi-micromètre, distingue des détails de l'ordre de 25 centimètres. Le même satellite, avec une antenne radar d'un mètre et des ondes de trois centimètres, ne séparerait que des objets distants d'une quinzaine de kilomètres. Pour obtenir un détail d'un mètre par la même voie, il lui faudrait une antenne de quinze kilomètres. Personne ne l'a construite. On simule cette grande antenne en combinant les échos recueillis pendant que le satellite avance, ce qui revient à échanger de la taille contre du temps et du calcul. Vous retrouverez cet échange au chapitre 14.

> **Résout / coûte.** Passer à une longueur d'onde plus longue : *résout* la pénétration à travers nuages, pluie, poussière ou obstacles · *coûte* de la résolution à taille d'ouverture égale, donc de l'encombrement et de la masse.

## 8.9 Les lois d'échelle physiques

Quand on change la taille d'un objet, ses grandeurs ne suivent pas toutes le même rythme. C'est l'origine de nombreux échecs de mise à l'échelle, et le mécanisme est d'une simplicité désarmante.

**La règle du carré-cube.** Si l'on multiplie toutes les dimensions d'un objet par un facteur *k* :

* les longueurs sont multipliées par *k* ;
* les **surfaces** sont multipliées par *k²* ;
* les **volumes**, et donc les masses, par *k³*.

Un objet deux fois plus grand a quatre fois plus de surface et huit fois plus de masse.

**Première conséquence : la thermique.** La chaleur est produite en proportion du volume et évacuée en proportion de la surface. En grandissant, un objet produit donc de la chaleur plus vite qu'il ne peut l'évacuer. Un petit objet se refroidit tout seul ; un gros ne peut pas. C'est la raison profonde pour laquelle le refroidissement devient un problème dès que l'on agrandit — d'une cellule de batterie à un pack, d'une puce à une baie, d'une baie à un bâtiment.

**En chiffres.** Un cube de dix centimètres de côté a un volume d'un litre et une surface de six décimètres carrés, donc six décimètres carrés de peau par litre. Un cube d'un mètre contient mille litres pour six cents décimètres carrés, soit 0,6 par litre. À puissance égale par litre, le grand cube doit évacuer dix fois plus de chaleur par la même surface. C'est la raison pour laquelle une souris mange sans cesse pour rester chaude, tandis que l'éléphant a de grandes oreilles pour se refroidir. Dans une batterie de voiture, ces oreilles s'appellent des plaques froides parcourues d'un liquide.

**Deuxième conséquence : la structure.** La masse croît comme le cube, la section qui la supporte comme le carré. En grandissant, un objet devient proportionnellement plus lourd pour sa résistance. Il faut donc épaissir, ce qui alourdit encore. C'est pourquoi on ne peut pas simplement agrandir une structure qui fonctionne.

**Troisième conséquence, dans l'autre sens : le petit obéit à d'autres forces.** En réduisant la taille, les effets de surface — adhérence, tension superficielle, frottement — deviennent dominants devant le poids. Un très petit objet ne se comporte pas comme un grand objet miniaturisé : il vit dans un régime physique différent. C'est ce qui rend la microrobotique difficile pour des raisons qui n'ont rien à voir avec la miniaturisation de l'électronique.

**Ce que ce paragraphe vous permet de faire.** Le chapitre 31 vous demandera de dérouler un facteur mille. Vous savez maintenant que ce déroulé n'est pas une multiplication : **certaines grandeurs suivent, d'autres divergent**, et ce sont ces dernières qui décident.

---

## 8.10 Comment les trois blocs se recombinent

Les contraintes ne se rencontrent jamais isolément. Prenons un objet quelconque — disons un engin mobile autonome, sans préciser lequel — et voyons apparaître les trois blocs simultanément.

| Question de conception | Bloc | Contrainte à l'œuvre |
|---|---|---|
| Combien de temps peut-il fonctionner ? | A | énergie embarquée, densité, rendement de la chaîne |
| Pourquoi chauffe-t-il ? | A | pertes de conversion, toutes finissant en chaleur |
| Peut-on l'agrandir ? | C | carré-cube : masse et évacuation thermique divergent |
| Que voit-il dans le noir ? | C | émission thermique, choix de bande spectrale |
| Avec quelle finesse de détail ? | C | rapport longueur d'onde / ouverture |
| Sa perception est-elle fiable ? | B | bruit, plancher de détection, dynamique du capteur |
| Que fait-il quand un capteur dérive ? | B | la mesure fausse ne se signale pas |
| À quelle vitesse peut-il corriger sa trajectoire ? | C | délai de boucle |
| Peut-il coordonner son action avec un autre engin ? | C | vitesse finie, absence de simultanéité |

**Lisons le tableau comme une histoire.** On veut que l'engin fonctionne plus longtemps, donc on ajoute de la batterie. Il devient plus lourd, et ses moteurs doivent fournir davantage. Ils chauffent, on ajoute un refroidissement, qui pèse et consomme à son tour. Pour gagner du poids, on choisit un capteur plus petit, qui voit moins bien les détails. L'engin doit alors s'approcher davantage, donc réagir plus vite, alors que son délai de boucle n'a pas changé. Chaque décision était raisonnable et chacune a déplacé la difficulté. Concevoir un système consiste surtout à choisir où la difficulté finira par se loger.

Aucune de ces contraintes n'est propre à cet objet. Vous rencontrerez les mêmes, sous d'autres noms, dans un centre de calcul, une chaîne de production, un satellite ou un bioréacteur.

🖼 **SCHÉMA — Les trois blocs et les familles qu'ils traversent.** Lisez une colonne de haut en bas : la contrainte reste la même, seul son nom de métier change.

| Famille | Bloc A : énergie et matière | Bloc B : information et mesure | Bloc C : espace, temps et échelle |
|---|---|---|---|
| Information et calcul | coût énergétique d'une opération | corruption de données | latence d'accès à la mémoire |
| Semi-conducteurs | enveloppe thermique | défauts invisibles à l'inspection | finesse de gravure, longueur d'onde |
| Matière et fabrication | énergie de transformation | variabilité du procédé, tolérances | passage du laboratoire à la série |
| Énergie | pertes de conversion | état de charge estimé | équilibre du réseau à chaque instant |
| Réseaux et datacenters | chaleur à évacuer | rapport signal sur bruit d'une liaison | délai imposé par la distance |
| Capteurs | consommation, échauffement | plancher de détection, dérive | rapport entre longueur d'onde et ouverture |
| Intelligence artificielle | énergie par réponse | échec hors distribution | débit de la mémoire |
| Contrôle et robotique | énergie embarquée, moteurs qui chauffent | estimation de position | délai de boucle, masse et inertie |
| Biologie | nutriments, chaleur d'une cuve | variabilité du vivant | mélange et oxygène dans une grande cuve |
| Spatial | masse, refroidissement par rayonnement seul | incertitude d'orbite | délai de liaison, durée de passage |
| Calcul non classique | refroidissement extrême | bruit, perte de cohérence | nombre d'éléments à relier |

Le tableau a onze lignes et trois idées. Le chapitre 20 le reprendra avec cinq colonnes, une fois les familles parcourues.

🖼 **SCHÉMA — Le spectre électromagnétique en pratique.** Du plus long au plus court, avec ce que chaque région permet de faire et la manière dont l'atmosphère la traite.

| Région | Longueur d'onde | Usages typiques | Traversée de l'atmosphère | Corps qui émet surtout là |
|---|---|---|---|---|
| Radio longue | du kilomètre au mètre | radiodiffusion, navigation maritime | très bonne, contourne les obstacles | — |
| Micro-ondes | du mètre au millimètre | téléphonie, radar, liaisons satellites, positionnement | bonne ; la pluie gêne aux ondes les plus courtes | — |
| Infrarouge lointain | autour de 8 à 14 micromètres | caméra thermique, observation nocturne | fenêtre bien transparente par temps sec | un corps humain, un bâtiment (environ 300 K) |
| Infrarouge moyen | autour de 3 à 5 micromètres | détection de moteurs, de flammes, de gaz | seconde fenêtre, encadrée par de fortes absorptions | un objet à quelques centaines de degrés |
| Proche infrarouge | de 0,8 à 2 micromètres environ | fibre optique, télécommande, lidar | bonne, avec des bandes absorbées par la vapeur d'eau | un métal chauffé au rouge |
| Visible | de 0,4 à 0,8 micromètre | photographie, microscopie | très bonne par temps clair, nulle à travers les nuages | la surface du Soleil (environ 5 800 K) |
| Ultraviolet | moins de 0,4 micromètre | désinfection, gravure des puces | en grande partie arrêtée par l'ozone | une étoile très chaude |

Entre la première et la dernière ligne, la longueur d'onde est divisée par plusieurs milliards. Un seul phénomène physique porte donc des métiers qui ne se parlent presque jamais. Revenez à ce tableau en lisant les chapitres 13, 14 et 18.

🗣 **Vocabulaire de terrain**

| Ce que vous entendez | Ce que cela signifie probablement | La question à poser |
|---|---|---|
| « Ça consomme X kWh » | une quantité, sans nature précisée | de l'électricité ou de la chaleur ? à quelle température ? |
| « On récupère la chaleur fatale » | valorisation possible mais limitée | à quelle température, et pour quel usage acceptant ce niveau ? |
| « Le capteur est très précis » | une des trois qualités a été privilégiée | et sa dynamique ? sa cadence ? |
| « L'algorithme améliore l'image » | inférence, pas mesure | qu'est-ce qui est mesuré et qu'est-ce qui est reconstruit ? |
| « On réduira la latence » | vrai jusqu'à une borne | quelle part est due à la distance ? celle-là ne bougera pas |
| « Il suffit de faire plus grand » | ignore le carré-cube | comment la chaleur sort-elle, et que devient la masse ? |

🎓 **À ce stade, vous savez…**

* distinguer une impossibilité physique d'une difficulté d'ingénierie, et savoir que la première catégorie est étroite ;
* refuser de comparer deux énergies sans en connaître la nature et la température ;
* multiplier les rendements d'une chaîne de conversion et en tirer une conclusion ;
* expliquer pourquoi tout finit en chaleur et pourquoi l'évacuer devient plus difficile en grandissant ;
* dire pourquoi la matière réelle se comporte autrement qu'une fiche technique, et pourquoi les durées de vie se comptent souvent en cycles ;
* poser la question du rapport signal sur bruit et identifier laquelle des trois qualités d'un capteur a été sacrifiée ;
* distinguer une mesure d'une inférence, et savoir qu'aucun traitement ne recrée l'information absente ;
* reconnaître qu'une mesure insuffisante ne se signale pas ;
* borner une latence par la distance, et un système de contrôle par son délai de boucle ;
* placer une longueur d'onde sur le spectre, en déduire ce qui émet quoi, et énoncer le compromis résolution / pénétration / ouverture ;
* dérouler la règle du carré-cube et prévoir ce qui diverge quand on agrandit.

**Ce que vous ne savez pas encore :** comment ces contraintes se manifestent concrètement dans chaque domaine. C'est l'objet des onze chapitres suivants, qui commencent par celui où vous êtes le plus à l'aise — et où les limites de vos modèles habituels apparaîtront le plus vite.

---
