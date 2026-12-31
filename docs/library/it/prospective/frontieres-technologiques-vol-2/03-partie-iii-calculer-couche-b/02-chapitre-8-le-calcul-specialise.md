---
title: Chapitre 8 — Le calcul spécialisé
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie III — Calculer (couche B)
  - index.md
---

Ce chapitre reste dans le monde des puces classiques, en silicium et en 0 et 1. Il montre comment on continue à progresser alors que les transistors ne deviennent plus spontanément plus rapides.

Les réponses se résument en quatre verbes. **Spécialiser** : construire une puce qui ne fait qu'une chose. **Assembler** : réunir plusieurs petites puces plutôt que d'en fabriquer une énorme. **Rapprocher** : amener la mémoire près du calcul, ou l'inverse. **Arrondir** : utiliser des nombres plus courts. La dernière fiche présente une puce que l'on peut recâbler après coup. Si les mots transistor, mémoire vive ou bande passante ne vous sont pas familiers, commencez par [les bases de la couche Calculer](01-les-bases-pour-comprendre-la-couche-calculer.md).

---

## ◆◆◆ Accélérateurs de calcul spécialisés

*Couche : Calculer · Nature : composant*

> **En clair.** Un accélérateur est une puce conçue pour un seul genre de calcul, qu'elle exécute beaucoup plus vite et avec beaucoup moins d'énergie qu'un processeur ordinaire. Ce sont ces puces qui font fonctionner l'IA.

![Carte électronique portant quatre processeurs, reliés par des tuyaux de refroidissement en métal.](../../../../assets/frontieres-technologiques-vol-2-08-tpu.webp){ width="617" }

*Une carte de Google équipée de quatre accélérateurs TPU de troisième génération. Les tuyaux font circuler le liquide qui évacue la chaleur. Crédit : Zinskauf, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tensor_Processing_Unit_3.0.jpg), CC BY-SA 4.0.*

### Pourquoi un processeur ordinaire ne suffit plus

Un processeur généraliste ressemble à un cuisinier capable de préparer n'importe quel plat, qui passe une bonne partie de son temps à lire la commande et à chercher ses ustensiles. Un accélérateur ressemble à une chaîne qui ne fabrique que des sandwichs. Elle en sort mille fois plus, à condition que l'on commande des sandwichs et que le pain arrive à temps. Les deux verrous du domaine tiennent dans cette phrase : l'approvisionnement et le changement de menu.

Regardons de plus près. Un processeur généraliste doit pouvoir exécuter n'importe quel programme : un tableur, un jeu, un antivirus. Il passe donc une grande partie de son énergie à s'organiser : lire l'instruction suivante, deviner la prochaine, aller chercher la bonne donnée. Le calcul lui-même n'occupe qu'une petite part de la puce.

Un réseau de neurones demande au contraire des milliards de fois la même opération : multiplier deux nombres, ajouter le résultat à un total. Comme on sait d'avance ce qui va se passer, on peut supprimer presque toute l'organisation et remplir la puce d'unités qui multiplient.

### D'où vient le gain

**Le travail en parallèle.** Des milliers d'unités calculent en même temps.

**La réutilisation des données.** Un nombre lu une fois en mémoire sert à de nombreuses multiplications successives. Dans certaines puces, dites **systoliques**, les nombres passent d'une unité à la voisine comme des seaux d'eau dans une chaîne de pompiers. On évite ainsi de retourner sans cesse à la mémoire.

**Les nombres courts.** Une réponse approchée suffit souvent, ce qu'explique la fiche sur la faible précision.

### Les noms à connaître

**Le GPU** (*Graphics Processing Unit*, processeur graphique) a été inventé pour l'affichage des jeux vidéo. Il reste programmable et sert aussi à la simulation et à l'IA. Nvidia domine ce marché, AMD est son principal concurrent.

**Le TPU** (*Tensor Processing Unit*) est la puce maison de Google, dessinée pour les réseaux de neurones. Amazon, Microsoft et Meta ont suivi avec les leurs.

**Le NPU** (*Neural Processing Unit*) est un petit accélérateur placé dans un téléphone ou un ordinateur portable. Il améliore les photos et reconnaît la voix sans vider la batterie.

**L'ASIC** (*Application-Specific Integrated Circuit*) est le terme général pour une puce dessinée en vue d'une seule application. Un TPU est un ASIC. Les machines à miner du bitcoin aussi.

Ces quatre sigles ne désignent pas des mondes séparés. Ils marquent des positions sur une même échelle, du plus souple au plus spécialisé.

**Entraîner et exécuter sont deux métiers.** L'entraînement d'un modèle demande des milliers de puces reliées entre elles pendant des semaines. L'exécution, appelée **inférence**, demande surtout de répondre vite et à bas prix à des millions de personnes. Une même puce fait correctement les deux, sans exceller dans la seconde. C'est la raison pour laquelle le marché se divise.

**Lire une annonce de puissance.** Un fabricant annonce un nombre d'opérations par seconde. Demandez la précision des nombres utilisés, puisqu'un calcul sur quatre bits coûte bien moins qu'un calcul sur seize. Demandez la quantité et le débit de la mémoire. Demandez enfin la performance mesurée sur votre propre charge. Il est courant d'atteindre 30 à 50 % du chiffre affiché.

### Le logiciel compte autant que la puce

Une puce ne sert à rien sans les outils qui permettent de la programmer. Nvidia a commencé à construire les siens, sous le nom de **CUDA**, en 2006. Près de vingt ans de bibliothèques, de cours et d'habitudes en dépendent. Un concurrent doit donc proposer une bonne puce et convaincre des millions de développeurs de changer leurs méthodes.

### À quoi cela sert

On pense aux centres de calcul, mais votre téléphone en contient un, votre voiture récente aussi. Les équipements industriels, les instruments scientifiques, les caméras et les routeurs en embarquent à leur tour.

On exécute des charges qui seraient trop coûteuses autrement, avec une énergie par opération bien inférieure à celle d'un processeur généraliste sur la même tâche.

### Ce qui bloque encore

**L'alimentation de la puce en données.** Un accélérateur puissant est souvent sous-utilisé parce que la mémoire ne suit pas : c'est le mur de la couche, et il commande la conception. **La spécialisation elle-même** : une puce optimisée pour un motif de calcul devient inefficace si le motif change, or les architectures logicielles évoluent plus vite que les cycles de conception matérielle, qui se comptent en années. Enfin **la chaîne d'approvisionnement**, extrêmement concentrée en fabrication comme en assemblage.

### Conséquences et dépendances

**Ce que cela implique.** L'écosystème logiciel pèse autant que la performance. Un accélérateur supérieur sans compilateurs, bibliothèques et personnes formées reste inutilisé — c'est le coût de sortie d'un standard dominant, et il explique la persistance des positions acquises.

**Sûreté et sécurité.** Vous faites confiance à un composant que vous n'avez pas fabriqué et que vous ne pouvez pas inspecter sans le détruire. Vous dépendez aussi d'une chaîne industrielle concentrée dans quelques pays, et de compilateurs dont une compromission toucherait tout ce qu'ils produisent.

**De quoi ça dépend.** La liste est longue et chaque maillon est étroit : semi-conducteurs de pointe, assemblage avancé, mémoires à forte bande passante, alimentation électrique, refroidissement, outils de conception et écosystème logiciel.

### À ne pas confondre avec

**Le processeur généraliste**, qui reste indispensable pour orchestrer. **Le FPGA**, reconfigurable et donc plus souple, mais moins efficace à motif fixe.

### Où en est-on à la fin de 2026

L'inférence a désormais ses propres puces. AMD a racheté Taalas, qui grave un modèle directement dans le silicium,[^f08-taalas] et Amazon associe à son accélérateur une seconde puce remplie de mémoire rapide, qui multiplierait par cinq la vitesse de génération selon ses propres mesures.[^f08-trainium] Microsoft prévoit que ses puces maison deviennent son principal moteur d'inférence dès 2027,[^f08-maia] et Google revendique près de cent clients externes pour les siennes.[^f08-tpu] Nvidia reste central : Amazon lui commande en parallèle deux millions de processeurs.

La puce est aussi devenue un instrument diplomatique. Le durcissement des contrôles américains a interrompu des livraisons de TSMC et de Samsung vers des clients chinois.[^f08-controles] DeepSeek et Huawei répondent par des outils de programmation ouverts pour les puces chinoises, afin de se passer de l'environnement logiciel de Nvidia.[^f08-huawei] Ils s'attaquent ainsi exactement au verrou décrit plus haut : l'écosystème.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Séparation nette entre puces d'entraînement et puces d'inférence ; montée des puces maison des grands services en ligne ; contrôles à l'exportation renforcés, avec une filière chinoise qui construit ses propres outils.
>
> 🔄 **À revoir si** une architecture logicielle dominante s'écarte suffisamment du motif matriciel pour rendre inefficace la génération d'accélérateurs en place.

**Renvois** — Couche : Calculer · Courants : IA générative, AI factories (ch. 32) · Convergences : énergie et calcul (40), intelligence distribuée (38).

---

## ◆◆◆ Chiplets et assemblage avancé

*Couche : Calculer · Nature : procédé*

> **En clair.** Au lieu de graver une seule très grande puce, on en grave plusieurs petites, on les teste, puis on les réunit dans un même boîtier avec des liaisons si courtes qu'elles se comportent comme une seule. Chacune de ces petites puces s'appelle un chiplet.

![Puce électronique nue vue au microscope, avec ses circuits et ses points de contact.](../../../../assets/frontieres-technologiques-vol-2-08-puce-nue.webp){ width="605" }

*Une puce sans son boîtier, vue au microscope. Celle-ci ne compte que 162 transistors actifs. Un processeur graphique récent en contient des dizaines de milliards. Crédit : Ashkananisi7, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:LM2576T_Damaged_die.jpg), CC BY-SA 4.0.*

### Pourquoi une grande puce coûte si cher

Une plaquette de silicium ressemble à une grande pâte sur laquelle on découpe des biscuits. Quelques poussières sont tombées au hasard sur la pâte. Un biscuit qui contient une poussière est jeté. Avec de petits biscuits, on en perd quelques-uns. Avec des biscuits géants, presque tous sont touchés. La proportion de puces bonnes s'appelle le **rendement**.

Supposons en moyenne un défaut tous les dix centimètres carrés. Une puce d'un centimètre carré est bonne neuf fois sur dix. Une puce de quatre centimètres carrés l'est deux fois sur trois. Une puce de huit, moins d'une fois sur deux. En doublant la surface de quatre à huit centimètres carrés, on multiplie donc le coût par trois : deux fois plus de matière, et une fois et demie plus de rebuts. Huit petites puces testées une à une et réunies ensuite reviennent bien moins cher, tant que l'assemblage réussit.

Il existe aussi une limite absolue : la machine de lithographie ne peut pas projeter un dessin de plus d'environ 8,5 centimètres carrés. Au-delà, il faut de toute façon assembler.

### Comment on assemble

**Côte à côte (2.5D).** On pose les puces sur un support appelé **interposeur**, une plaque de silicium qui ne contient que des fils très fins. Les puces communiquent à travers elle par des milliers de liaisons. CoWoS, la technique de TSMC utilisée pour les cartes d'IA, fonctionne ainsi.

**L'une sur l'autre (3D).** On empile les puces et on les relie par des trous remplis de cuivre qui traversent le silicium, les **TSV** (*through-silicon vias*). Les distances deviennent minuscules.

**Le collage hybride** (*hybrid bonding*) supprime les petites billes de soudure entre deux puces. Les surfaces sont polies jusqu'à devenir presque parfaites, puis mises en contact : le cuivre touche le cuivre. On obtient beaucoup plus de liaisons sur la même surface.

### Un avantage inattendu : mélanger les générations

Toutes les parties d'une puce ne profitent pas de la gravure la plus fine. Les circuits qui communiquent avec l'extérieur n'y gagnent presque rien. Avec les chiplets, on réserve la gravure chère au calcul et l'on fabrique le reste avec une technologie plus ancienne et moins coûteuse. Le même chiplet peut aussi servir dans plusieurs produits.

**Une conséquence pour la souveraineté.** Posséder une usine de gravure ne suffit pas. Si l'assemblage se fait ailleurs, le composant fait un aller-retour intercontinental avant d'être utilisable. Un plan industriel qui ne parle que de gravure oublie la moitié du chemin.

### À quoi cela sert

Les processeurs et les accélérateurs récents sont presque tous assemblés de cette manière. Les mémoires, les équipements réseau et, peu à peu, l'automobile adoptent la même approche.

On contourne la limite de taille imposée par les défauts de fabrication, on combine des procédés de générations différentes et l'on rapproche la mémoire du calcul.

### Ce qui bloque encore

**Le test.** Il faut vérifier chaque puce avant assemblage, car une seule défectueuse ruine l'ensemble — et certains défauts n'apparaissent qu'après assemblage. **La thermique** : empiler des sources de chaleur réduit la surface d'évacuation par unité de puissance, ce qui est le carré-cube appliqué à la puce. **L'interopérabilité** : assembler des puces d'origines différentes suppose des interfaces normalisées, et cette normalisation est récente et incomplète.

### Conséquences et dépendances

**Ce que cela implique.** Le goulet s'est **déplacé de la fabrication vers l'assemblage**, qui a sa propre concentration industrielle et ses propres délais. C'est un cas d'école du mécanisme du volume 1 : résoudre une contrainte ne la supprime pas, il la déplace — et le nouveau goulet n'est pas là où l'attention se portait.

**De quoi ça dépend.** Il faut des équipements d'une précision extrême, des supports appelés interposeurs, des matériaux d'interconnexion, des moyens de mesure et des normes d'interface communes.

### À ne pas confondre avec

**Le multi-puce classique**, qui plaçait plusieurs composants indépendants dans un boîtier sans liaison à haute densité. Ici, l'assemblage fait partie de la conception du composant.

### Où en est-on à la fin de 2026

La capacité d'assemblage reste comptée. Des estimations de la presse taïwanaise situent celle de TSMC autour de 130 000 plaques par mois à la fin de 2026, avec un doublement visé d'ici la fin de 2028.[^f08-cowos] Il s'agit d'estimations d'analystes, pas de chiffres de l'entreprise. Des concurrents récupèrent une partie de la demande qu'elle ne peut pas satisfaire.

Le verrou s'est encore déplacé. Il se trouve désormais autant dans la mémoire que dans l'assemblage, comme le montre la fiche suivante.

> ⏱ **État au 30/12/2026** — 🏭 déployé et généralisé. Capacité en forte expansion mais toujours insuffisante ; les interfaces normalisées progressent sans avoir créé un véritable marché de puces interchangeables.
>
> 🔄 **À revoir si** une norme d'interface entre puces d'origines différentes devient assez répandue pour qu'un marché de composants assemblables apparaisse.

**Renvois** — Couche : Calculer · Convergence : énergie et calcul (40).

---

## ◆◆ Mémoires à forte bande passante

*Couche : Calculer · Nature : composant*

> **En clair.** C'est une mémoire faite de plusieurs étages empilés et collée tout près du processeur. Elle n'est pas beaucoup plus grande qu'une autre, mais elle livre les données bien plus vite. On la désigne par son sigle anglais, HBM (*High Bandwidth Memory*).

**C'est le vrai goulet de l'inférence**, et leur disponibilité conditionne celle des accélérateurs.

### Le problème : un processeur affamé

Une usine moderne équipée de mille ouvriers ne sert à rien si un seul camion par heure lui apporte la matière. Les accélérateurs d'IA sont dans cette situation. Ils savent calculer bien plus vite que la mémoire ne sait fournir.

Pour écrire un mot, un modèle doit relire l'ensemble de ses paramètres. S'il en compte 70 milliards, codés sur un octet, cela représente 70 gigaoctets à lire pour chaque fragment de mot. Avec une mémoire qui débite mille gigaoctets par seconde, on obtient donc une quinzaine de fragments par seconde, quelle que soit la puissance de calcul. Doubler le nombre d'unités de calcul ne changerait rien. Doubler le débit de la mémoire doublerait la vitesse. En pratique, on traite plusieurs demandes ensemble et l'on n'active qu'une partie des modèles récents, mais la règle demeure.

### Comment ça fonctionne

Une barrette de mémoire ordinaire est posée à plusieurs centimètres du processeur et reliée par 64 fils. Pour aller plus vite, il faudrait ajouter des fils, mais la carte n'a pas la place.

La HBM change la géométrie. On amincit des puces de mémoire jusqu'à quelques dizaines de micromètres, on en empile huit, douze ou seize, et on les traverse de trous remplis de cuivre. La pile est ensuite posée sur le même support que le processeur, à quelques millimètres. On dispose alors de mille à deux mille fils au lieu de soixante-quatre. Chaque fil n'a pas besoin d'aller très vite. C'est une autoroute à deux mille voies.

La distance réduite a un second effet : transporter chaque donnée demande moins d'énergie.

### Les générations et les fabricants

Les versions se succèdent : HBM2, HBM3, HBM3E, HBM4. Chacune augmente le débit et la capacité. Trois entreprises seulement en produisent en grande quantité : SK Hynix et Samsung en Corée du Sud, Micron aux États-Unis.

**Un choix de fabricant devenu un problème public.** Une plaque utilisée pour de la mémoire rapide ne produit pas de mémoire ordinaire, et elle en produit d'ailleurs moins de gigaoctets. Quand les centres de calcul paient mieux, les fabricants basculent leurs lignes. La mémoire ordinaire se raréfie alors pour tous les autres : ordinateurs, voitures, hôpitaux, laboratoires.

### À quoi cela sert

Vous rencontrerez le sigle HBM, pour *high bandwidth memory*, dans toute description d'accélérateur, dans les résultats financiers des fabricants de mémoire et, depuis 2026, dans l'explication du prix de votre prochain téléphone.

Alimenter un accélérateur assez vite pour qu'il soit effectivement utilisé — sans quoi la puissance de calcul annoncée reste théorique.

### Ce qui bloque encore

**La fabrication et le rendement de l'empilement**, qui exigent un alignement de très haute précision. **Le coût**, sensiblement supérieur à celui d'une mémoire classique à capacité égale. **La thermique**, la mémoire empilée se trouvant à proximité immédiate d'une source de chaleur importante. Et **la capacité** : ces mémoires offrent moins de gigaoctets qu'une mémoire classique de même prix.

### Conséquences et dépendances

**Ce que cela implique.** Le dimensionnement d'un système d'inférence est souvent commandé par la mémoire disponible, non par la puissance de calcul — ce qui explique pourquoi la taille d'un modèle exécutable dépend d'abord de ce paramètre.

**De quoi ça dépend.** Trois fabricants dans le monde maîtrisent cette production : SK hynix, Samsung et Micron. Elle demande un amincissement extrême des plaques, un empilement aligné au micromètre et des lignes d'assemblage dédiées.

### À ne pas confondre avec

**La mémoire vive classique**, dont l'objectif est la capacité. **Le cache**, intégré au processeur, bien plus rapide et bien plus petit.

### Où en est-on à la fin de 2026

C'est l'événement matériel de l'année. Micron et Samsung prévoient une pénurie au moins jusqu'en 2028.[^f08-penurie] Samsung a annoncé pour l'été un bénéfice trimestriel d'environ 80 milliards de dollars, près de neuf fois celui de l'année précédente.[^f08-samsung] En face, les ventes mondiales de téléphones ont reculé de 20 % au troisième trimestre,[^f08-smartphones] et des laboratoires français peinent à acheter du matériel dans le cadre de leurs marchés publics.[^f08-labos]

En Chine, faute d'accès légal à ces mémoires, Huawei demanderait à certains clients de se les procurer eux-mêmes.[^f08-hbm] La nouvelle génération, dite HBM4, est livrée depuis février 2026 et ne suffit pas à détendre le marché.[^f08-hbm4]

> ⏱ **État au 30/12/2026** — 🏭 déployé. Pénurie de mémoire annoncée au moins jusqu'en 2028, avec des effets sur l'ensemble de l'électronique grand public et professionnelle.
>
> 🔄 **À revoir si** une technologie de mémoire offre simultanément la bande passante de l'empilement et la capacité de la mémoire classique.

**Renvois** — Couche : Calculer · Convergences : énergie et calcul (40), intelligence distribuée (38).

---

## ◆◆◆ Calcul en mémoire

*Couche : Calculer · Nature : capacité*

> **En clair.** Dans un ordinateur ordinaire, on va chercher les nombres, on calcule, puis on range le résultat. Le calcul en mémoire effectue l'opération là où les nombres sont stockés, ce qui supprime le voyage.

C'est **la seule approche qui attaque frontalement la contrainte dominante de la couche** — si déplacer coûte des centaines de fois plus que traiter, la meilleure optimisation consiste à ne pas déplacer.

### Deux idées sous le même nom

**Calculer près de la mémoire** (*near-memory computing*). On ajoute de petites unités de calcul dans la puce de mémoire, juste à côté des cases. C'est l'équivalent d'un petit bureau installé dans la salle des archives. La technique reste numérique, donc exacte, et les fabricants savent la produire. Les gains sont réels et modérés.

**Calculer dans la mémoire** (*in-memory computing*). Ici, les cases elles-mêmes participent au calcul. C'est beaucoup plus radical, et c'est de la physique plutôt que de la logique.

**Multiplier avec la loi d'Ohm.** Une résistance traversée par un courant obéit à une relation simple : le courant est égal à la tension multipliée par la conductance. Si la conductance représente le premier nombre et la tension le second, le courant donne leur produit. Reliez ensuite plusieurs résistances au même fil : leurs courants s'ajoutent, et l'on obtient la somme des produits. C'est exactement l'opération que répètent les réseaux de neurones, réalisée ici par la physique, d'un seul coup.

Les cases utilisées pour cela sont parfois des **memristances**, des composants dont la résistance se règle et reste en mémoire sans courant. On rencontre aussi les sigles **ReRAM** (mémoire résistive), **PCM** (à changement de phase, où un matériau devient ordonné ou désordonné) et **MRAM** (magnétique). La mémoire flash classique peut également servir.

**Et ce que l'on perd.** Le lendemain, il fait plus chaud, et la réponse a changé de 2 %. Cela n'a aucune importance pour reconnaître un mot, et c'est inacceptable pour une facture. La question utile n'est donc pas « est-ce précis ? », mais « mon application supporte-t-elle que deux appareils neufs donnent deux réponses légèrement différentes ? ».

### Le coût caché : les convertisseurs

Le calcul se fait avec des courants continus, mais le reste de la machine parle en 0 et en 1. Il faut donc des convertisseurs à l'entrée et à la sortie de chaque tableau. Ils prennent de la place et de l'énergie, parfois davantage que le calcul lui-même. Beaucoup de projets prometteurs ont perdu leur avantage à cet endroit.

### À quoi cela sert

Le terme apparaît dans la recherche, chez quelques jeunes entreprises de puces pour appareils à piles et dans les feuilles de route des fabricants de mémoire.

On réduit fortement l'énergie consacrée au transport des données, ce qui intéresse d'abord les appareils alimentés par pile, puis, à plus long terme, les centres de calcul.

### Ce qui bloque encore

**La précision.** L'approche stricte est analogique : la valeur stockée est une grandeur physique, donc bruitée, dérivant avec la température et variant d'une cellule à l'autre. **La précision atteignable est limitée et, surtout, elle n'est pas reproductible d'un exemplaire à l'autre** — ce qui pose des problèmes de conception, de test et de qualification que le numérique n'a pas.

S'y ajoutent la conversion entre analogique et numérique aux frontières du bloc, qui consomme et peut annuler le gain ; l'endurance en écriture des cellules ; et l'absence d'écosystème de conception.

### Conséquences et dépendances

**Ce que cela implique.** L'approche convient aux calculs **tolérants à une précision modeste** — ce qui inclut une partie des traitements d'apprentissage, où une précision réduite dégrade peu les résultats. Elle ne convient pas au calcul exact.

**De quoi ça dépend.** La voie prudente dépend des fabricants de mémoire. La voie analogique dépend de cellules mémoire stables, de convertisseurs très sobres et d'outils qui adaptent un modèle aux défauts d'une puce particulière.

### À ne pas confondre avec

**Le cache**, qui rapproche la donnée sans changer le lieu du calcul. **Le neuromorphique**, qui partage la colocalisation mais s'en distingue par le mode de communication.

### Où en est-on à la fin de 2026

La version modérée, le calcul placé près de la mémoire, avance le plus sûrement, parce que la pénurie donne aux fabricants une raison de vendre des composants plus élaborés. La version analogique reste cantonnée à de petits modèles, pour l'audio ou les capteurs. On observe surtout une voie intermédiaire que cette fiche n'annonçait pas : remplir une puce entière de mémoire rapide classique, ou graver le modèle dans le circuit. On supprime ainsi une grande part des transferts en restant numérique et reproductible, au prix d'une forte surface et d'une moindre souplesse.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Le calcul près de la mémoire progresse chez les fabricants ; l'analogique reste limité à de petits modèles ; des puces d'inférence numériques riches en mémoire intégrée visent le même but par une autre voie.
>
> 🔄 **À revoir si** un composant de calcul en mémoire atteint une précision suffisante pour une charge d'inférence courante, avec des performances reproductibles d'un exemplaire à l'autre.

**Renvois** — Couche : Calculer · Convergences : énergie et calcul (40), intelligence distribuée (38) · Voir aussi : calcul analogique (ch. 9).

---

## ◆◆ Calcul à faible précision

*Couche : Calculer · Nature : capacité*

> **En clair.** Un ordinateur peut écrire un nombre avec beaucoup de chiffres après la virgule ou seulement quelques-uns. En choisissant des nombres plus courts, on calcule plus vite, on occupe moins de mémoire et l'on consomme moins, au prix d'un arrondi.

### Pourquoi arrondir fait gagner autant

Multipliez 7 par 8 de tête, puis 7,3862 par 8,1947. Le second calcul est bien plus long, et pas seulement deux fois plus. Pour un circuit, c'est pareil : doubler la longueur des nombres multiplie par quatre environ la taille du multiplicateur.

Les longueurs les plus courantes sont 64 bits pour la simulation scientifique, 32 bits pour l'usage général, 16 bits pour entraîner une IA, puis 8 ou 4 bits pour l'utiliser. Avec 4 bits, un nombre ne peut prendre que seize valeurs. On a peine à croire qu'une intelligence artificielle fonctionne ainsi, et pourtant c'est le cas.

### Pourquoi cela marche avec l'IA

Un réseau de neurones additionne des milliers de petites contributions. Les erreurs d'arrondi vont dans un sens puis dans l'autre et se compensent en grande partie. C'est comme un sondage : une réponse mal notée ne change pas le résultat. Pour la trajectoire d'une fusée ou un compte bancaire, l'erreur s'accumulerait et la méthode serait inacceptable.

### Quantifier un modèle

La **quantification** consiste à convertir un modèle existant vers des nombres plus courts. La méthode simple arrondit après l'entraînement. Une méthode plus soignée entraîne le modèle en tenant compte dès le départ de l'arrondi futur. On garde souvent quelques parties sensibles en haute précision. Dans les noms de fichiers de modèles ouverts, les mentions `Q4`, `Q8`, `FP8` ou `INT4` indiquent la longueur retenue.

**Le même modèle en trois tailles.** Reprenons un modèle de 70 milliards de paramètres. Codé sur 16 bits, il occupe 140 gigaoctets et réclame plusieurs cartes professionnelles. Sur 8 bits, il descend à 70. Sur 4 bits, à 35, et il tient dans un ordinateur de bureau bien équipé. La qualité mesurée baisse souvent de quelques points seulement.

**Où regarder pour voir la perte.** Elle n'apparaît pas dans une conversation ordinaire. Elle apparaît dans les langues peu représentées, les longs calculs, le code peu courant et les documents très longs. Testez précisément ces cas-là avant d'adopter une version compacte, et comparez-la à la version d'origine sur les mêmes questions.

### À quoi cela sert

Le mot **quantification** désigne cette technique dans la documentation des modèles ouverts. Vous verrez des versions dites « 8 bits » ou « 4 bits » d'un même modèle, proposées au téléchargement.

On fait tenir un modèle plus grand dans la même mémoire, on réduit l'énergie de chaque requête et l'on rend possible l'exécution sur un ordinateur portable ou un téléphone.

### Ce qui bloque encore

**La dégradation n'est pas uniforme** : certaines tâches y sont sensibles, et l'effet peut être invisible sur les tests courants tout en apparaissant sur des cas rares. C'est une forme de défaillance silencieuse : le système continue de produire des résultats plausibles avec une qualité légèrement dégradée que rien ne signale. S'y ajoute la prolifération de formats, qui fragmente l'écosystème.

### Conséquences et dépendances

**Ce que cela implique.** La précision devient un réglage économique parmi d'autres. Un fournisseur peut la modifier sans changer le nom du modèle, et l'utilisateur ne perçoit qu'une réponse un peu moins bonne, parfois. Il est donc raisonnable de demander quelle version est servie et d'être averti de tout changement.

**De quoi ça dépend.** Il faut un matériel qui sache calculer avec ces formats courts, une méthode de conversion soignée et surtout un jeu de tests représentatif de vos usages.

### À ne pas confondre avec

**Le calcul analogique**, dont l'imprécision est physique et non choisie. Ici, la précision est réduite délibérément et reste parfaitement reproductible.

### Où en est-on à la fin de 2026

Les formats de quatre bits sont devenus ordinaires pour l'exécution, et des modèles sont désormais entraînés en tenant compte dès le départ de cette contrainte. La pénurie de mémoire renforce la pratique : réduire de moitié la taille d'un modèle équivaut à trouver de la mémoire que personne ne vend. La méthode d'évaluation commune des cas rares, elle, n'existe toujours pas.

> ⏱ **État au 30/12/2026** — 🏭 déployé, pratique standard, renforcée par la pénurie de mémoire. Aucune méthode commune ne mesure la dégradation sur les cas rares.
>
> 🔄 **À revoir si** une méthode d'évaluation devient standard pour mesurer la dégradation induite sur les cas rares — ce qui rendrait l'arbitrage explicite plutôt qu'empirique.

**Renvois** — Couche : Calculer · Convergence : intelligence distribuée (38).

---

## ◆ FPGA

*Couche : Calculer · Nature : composant*

> **En clair.** Un FPGA (*Field-Programmable Gate Array*, réseau de portes programmable sur place) est une puce livrée vierge, dont on décide le câblage interne en y chargeant un fichier. On peut le modifier autant de fois que l'on veut.

### Programmer un circuit plutôt qu'un logiciel

Un logiciel est une suite d'ordres que le processeur exécute l'un après l'autre. Un FPGA ne reçoit pas d'ordres : il **devient** le circuit que l'on a décrit. Il contient des centaines de milliers de petits blocs logiques et un immense réseau d'aiguillages. Le fichier de configuration règle chaque bloc et chaque aiguillage. Pensez à une plaque de briques de construction dont on pourrait changer l'assemblage en une seconde.

Comme les opérations se font dans des circuits distincts, elles se déroulent vraiment en même temps, avec un délai constant. Un processeur peut être interrompu par une autre tâche. Un FPGA répond toujours dans le même temps, à quelques milliardièmes de seconde près.

La contrepartie est l'encombrement. Tous ces aiguillages prennent de la place. À fonction égale, un FPGA est plus grand, plus lent et plus gourmand qu'une puce dessinée exprès.

**Un exemple qui dit tout.** Un satellite est lancé pour quinze ans. Trois ans plus tard, une nouvelle norme de communication apparaît, ou une faiblesse est trouvée dans un algorithme de chiffrement. Avec un circuit figé, rien n'est possible. Avec un FPGA, on envoie une nouvelle configuration. Cette souplesse a un revers : ce que l'exploitant peut modifier à distance, un attaquant peut aussi tenter de le modifier. La configuration doit donc être signée et vérifiée comme un logiciel critique.

### À quoi cela sert

Les télécommunications, l'instrumentation, l'aéronautique, le spatial, la finance à très faible latence et le prototypage de puces en utilisent couramment.

On obtient un temps de réponse très court et constant, on adapte un équipement déjà installé à un nouveau protocole et l'on produit de petites séries sans payer la fabrication d'un circuit dédié.

### Ce qui bloque encore

**Le coût de développement.** Concevoir pour un FPGA relève de la conception matérielle et non de la programmation ; les compétences sont rares et les cycles longs. À grande série, un circuit dédié est plus efficace et moins cher.

### À ne pas confondre avec

**L'ASIC**, figé mais optimal. **Le processeur**, programmable au sens logiciel. Le FPGA occupe une position intermédiaire : plus souple qu'un ASIC, plus efficace qu'un processeur, plus difficile à mettre en œuvre que les deux.

### Où en est-on à la fin de 2026

Les assistants de programmation réduisent en partie la barrière d'entrée, en écrivant et en testant des descriptions matérielles. L'éditeur Synopsys développe avec OpenAI un modèle spécialisé pour la conception de puces.[^f08-synopsys] La vérification demeure le travail principal : un circuit presque juste ne sert à rien. La migration vers la cryptographie post-quantique donne par ailleurs un nouvel argument à ces composants, puisqu'elle oblige à modifier des équipements en service.

> ⏱ **État au 30/12/2026** — 🏭 déployé, technologie mature. Concurrencé par les accélérateurs spécialisés sur les charges régulières, conservé pour la latence et l'adaptabilité.
>
> 🔄 **À revoir si** les outils de conception réduisent significativement le coût d'entrée en compétence.

**Renvois** — Couche : calculer.

[^f08-taalas]: LeMagIT, [AMD rachète Taalas](https://www.lemagit.fr/actualites/366655133/Puces-IA-AMD-consolide-son-offre-avec-les-puces-de-Taalas), novembre 2026.
[^f08-trainium]: The Decoder, [les nouvelles puces d'Amazon et sa commande à Nvidia](https://the-decoder.com/amazon-is-building-its-own-faster-ai-chips-while-still-planning-to-add-two-million-nvidia-processors-by-late-2028/), décembre 2026.
[^f08-maia]: The Decoder, [Microsoft et ses puces Maia](https://the-decoder.com/microsoft-plans-to-scale-its-own-maia-ai-chips-to-gigawatt-levels-by-2027/), octobre 2026.
[^f08-tpu]: The Decoder, [les variantes du TPU 8 de Google](https://the-decoder.com/google-ships-four-tpu-variants-in-one-year-as-it-ramps-up-competition-with-nvidia/), novembre 2026.
[^f08-controles]: The Decoder, [les effets des contrôles américains renforcés](https://the-decoder.com/chinese-tech-firms-face-a-double-hit-as-chip-shipments-stop-and-overseas-cloud-access-disappears/), novembre 2026.
[^f08-huawei]: The Decoder, [les outils ouverts de DeepSeek et Huawei](https://the-decoder.com/chinas-ai-industry-closes-ranks-as-deepseek-ships-open-source-software-for-huaweis-ascend-chips/), octobre 2026.
[^f08-cowos]: TrendForce, [l'extension des capacités d'assemblage de TSMC](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/), septembre 2026.
[^f08-penurie]: Ars Technica, [la pénurie de mémoire vue par Micron et Samsung](https://arstechnica.com/information-technology/2026/10/memory-supplies-are-only-getting-tighter-micron-ceo-says/), octobre 2026.
[^f08-samsung]: Siècle Digital, [les résultats de Samsung](https://siecledigital.fr/2026/10/08/samsung-affole-les-compteurs-avec-80-milliards-de-dollars-de-benefice-grace-a-lia/), octobre 2026.
[^f08-smartphones]: Next, [le recul des ventes de smartphones](https://next.ink/261453/le-marche-des-smartphones-recule-lui-aussi-de-20-au-troisieme-trimestre/), octobre 2026.
[^f08-labos]: Next, [le prix de la mémoire et les laboratoires](https://next.ink/258103/le-prix-de-la-memoire-complique-vraiment-lachat-de-materiel-informatique-dans-les-labos/), septembre 2026.
[^f08-hbm]: The Decoder, [Huawei et l'approvisionnement en HBM](https://the-decoder.com/huawei-tells-customers-to-find-their-own-ai-chip-memory-effectively-outsourcing-procurement-to-the-black-market/), novembre 2026.
[^f08-hbm4]: The Register, [les premières livraisons de HBM4](https://www.theregister.com/2026/02/13/samsung_and_micron_start_shipping/), février 2026.
[^f08-synopsys]: The Decoder, [OpenAI et Synopsys](https://the-decoder.com/openai-and-synopsys-team-up-to-build-an-ai-model-that-designs-chips-like-a-seasoned-engineer/), octobre 2026.

---
