---
title: Chapitre 8 — Le calcul spécialisé
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute à la carte de couche.** La carte a posé la contrainte dominante : déplacer une donnée coûte plusieurs centaines de fois plus que la traiter, et cet écart s'est creusé. Ce chapitre traite des réponses apportées **à l'intérieur du paradigme électronique existant** — spécialisation, assemblage, hiérarchie mémoire, réduction de précision.
>
> Le chapitre 9 traitera des réponses qui sortent de ce paradigme, et le chapitre 10 d'une rupture d'une autre nature.
>
> **Six entrées.** Deux définissent l'économie du domaine, deux attaquent directement le mur de la mémoire, deux sont des leviers.

---

## ◆◆◆ Accélérateurs de calcul spécialisés

**Niveau** — composant · **Couche** — calculer

**En une phrase.** Des puces conçues pour exécuter très efficacement une famille restreinte d'opérations, plutôt que n'importe quel programme.

**Pourquoi on en parle.** Parce que la performance ne vient plus de la fréquence ni de la généralité, mais de la spécialisation — et que la disponibilité de ces composants est devenue une contrainte stratégique.

**Comment ça fonctionne.** Un processeur généraliste consacre l'essentiel de sa surface à décider quoi faire : prédiction de branchement, réordonnancement, hiérarchie de caches. Un accélérateur supprime cette machinerie et consacre sa surface à des unités de calcul disposées pour un motif fixe — typiquement la multiplication de matrices, opération dominante de l'apprentissage.

**Le gain vient de trois sources**, et la première est la moins évidente : la **régularité des accès mémoire**, qui permet de réutiliser une donnée chargée pour de nombreuses opérations ; le **parallélisme massif** ; et la **précision réduite**, traitée plus loin.

**Où vous rencontrerez le terme.** On pense aux centres de calcul, mais votre téléphone en contient un, votre voiture récente aussi. Les équipements industriels, les instruments scientifiques, les caméras et les routeurs en embarquent à leur tour.

**Ce que ça permet.** On exécute des charges qui seraient trop coûteuses autrement, avec une énergie par opération bien inférieure à celle d'un processeur généraliste sur la même tâche.

**Ce qui bloque.** **L'alimentation de la puce en données.** Un accélérateur puissant est souvent sous-utilisé parce que la mémoire ne suit pas : c'est le mur de la couche, et il commande la conception. **La spécialisation elle-même** : une puce optimisée pour un motif de calcul devient inefficace si le motif change, or les architectures logicielles évoluent plus vite que les cycles de conception matérielle, qui se comptent en années. Enfin **la chaîne d'approvisionnement**, extrêmement concentrée en fabrication comme en assemblage.

**De quoi ça dépend.** La liste est longue et chaque maillon est étroit : semi-conducteurs de pointe, assemblage avancé, mémoires à forte bande passante, alimentation électrique, refroidissement, outils de conception et écosystème logiciel.

**Ce que cela implique.** L'écosystème logiciel pèse autant que la performance. Un accélérateur supérieur sans compilateurs, bibliothèques et personnes formées reste inutilisé — c'est le coût de sortie d'un standard dominant, et il explique la persistance des positions acquises.

**Sûreté et sécurité.** Vous faites confiance à un composant que vous n'avez pas fabriqué et que vous ne pouvez pas inspecter sans le détruire. Vous dépendez aussi d'une chaîne industrielle concentrée dans quelques pays, et de compilateurs dont une compromission toucherait tout ce qu'ils produisent.

**Une image pour comprendre.** Un processeur généraliste ressemble à un cuisinier capable de préparer n'importe quel plat, qui passe une bonne partie de son temps à lire la commande et à chercher ses ustensiles. Un accélérateur ressemble à une chaîne qui ne fabrique que des sandwichs. Elle en sort mille fois plus, à condition que l'on commande des sandwichs et que le pain arrive à temps. Les deux verrous du domaine tiennent dans cette phrase : l'approvisionnement et le changement de menu.

**Entraîner et exécuter sont deux métiers.** L'entraînement d'un modèle demande des milliers de puces reliées entre elles pendant des semaines. L'exécution, appelée **inférence**, demande surtout de répondre vite et à bas prix à des millions de personnes. Une même puce fait correctement les deux, sans exceller dans la seconde. C'est la raison pour laquelle le marché se divise.

**Lire une annonce de puissance.** Un fabricant annonce un nombre d'opérations par seconde. Demandez la précision des nombres utilisés, puisqu'un calcul sur quatre bits coûte bien moins qu'un calcul sur seize. Demandez la quantité et le débit de la mémoire. Demandez enfin la performance mesurée sur votre propre charge. Il est courant d'atteindre 30 à 50 % du chiffre affiché.

**À ne pas confondre avec.** **Le processeur généraliste**, qui reste indispensable pour orchestrer. **Le FPGA**, reconfigurable et donc plus souple, mais moins efficace à motif fixe.

**Termes voisins.** *GPU*, *TPU*, *NPU*, *ASIC* désignent des points sur un continuum entre généralité et spécialisation — et non quatre familles distinctes.

**Où en est-on à la fin de 2026.** L'inférence a désormais ses propres puces. AMD a racheté Taalas, qui grave un modèle directement dans le silicium,[^f08-taalas] et Amazon associe à son accélérateur une seconde puce remplie de mémoire rapide, qui multiplierait par cinq la vitesse de génération selon ses propres mesures.[^f08-trainium] Microsoft prévoit que ses puces maison deviennent son principal moteur d'inférence dès 2027,[^f08-maia] et Google revendique près de cent clients externes pour les siennes.[^f08-tpu] Nvidia reste central : Amazon lui commande en parallèle deux millions de processeurs.

La puce est aussi devenue un instrument diplomatique. Le durcissement des contrôles américains a interrompu des livraisons de TSMC et de Samsung vers des clients chinois.[^f08-controles] DeepSeek et Huawei répondent par des outils de programmation ouverts pour les puces chinoises, afin de se passer de l'environnement logiciel de Nvidia.[^f08-huawei] Ils s'attaquent ainsi exactement au verrou décrit plus haut : l'écosystème.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Séparation nette entre puces d'entraînement et puces d'inférence ; montée des puces maison des grands services en ligne ; contrôles à l'exportation renforcés, avec une filière chinoise qui construit ses propres outils.
>
> 🔄 **À revoir si** une architecture logicielle dominante s'écarte suffisamment du motif matriciel pour rendre inefficace la génération d'accélérateurs en place.

**Renvois** — Couche : calculer · Courants : IA générative, AI factories (ch. 32) · Convergences : énergie et calcul (40), intelligence distribuée (38).

---

## ◆◆◆ Chiplets et assemblage avancé

**Niveau** — procédé · **Couche** — calculer

**En une phrase.** Construire un composant en assemblant plusieurs petites puces plutôt qu'en fabriquant une seule grande.

**Pourquoi on en parle.** Parce que c'est devenu **le principal levier de performance** de la microélectronique, davantage que la réduction des dimensions — et parce que ce déplacement est mal connu hors du secteur.

**Comment ça fonctionne.** La raison est économique avant d'être technique. Des défauts microscopiques se répartissent au hasard sur une plaquette ; plus une puce est grande, plus elle a de chances d'en contenir un, et la proportion de puces conformes s'effondre. Doubler la surface ne double pas le coût : il peut le tripler.

**La solution consiste à découper la fonction.** On fabrique plusieurs puces plus petites — chacune avec un bon rendement, chacune éventuellement dans le procédé le mieux adapté à sa fonction — et on les assemble sur un support commun avec des liaisons très courtes et très nombreuses. On peut aussi les empiler, ce qui réduit encore les distances.

**Où vous rencontrerez le terme.** Les processeurs et les accélérateurs récents sont presque tous assemblés de cette manière. Les mémoires, les équipements réseau et, peu à peu, l'automobile adoptent la même approche.

**Ce que ça permet.** On contourne la limite de taille imposée par les défauts de fabrication, on combine des procédés de générations différentes et l'on rapproche la mémoire du calcul.

**Ce qui bloque.** **Le test.** Il faut vérifier chaque puce avant assemblage, car une seule défectueuse ruine l'ensemble — et certains défauts n'apparaissent qu'après assemblage. **La thermique** : empiler des sources de chaleur réduit la surface d'évacuation par unité de puissance, ce qui est le carré-cube appliqué à la puce. **L'interopérabilité** : assembler des puces d'origines différentes suppose des interfaces normalisées, et cette normalisation est récente et incomplète.

**De quoi ça dépend.** Il faut des équipements d'une précision extrême, des supports appelés interposeurs, des matériaux d'interconnexion, des moyens de mesure et des normes d'interface communes.

**Ce que cela implique.** Le goulet s'est **déplacé de la fabrication vers l'assemblage**, qui a sa propre concentration industrielle et ses propres délais. C'est un cas d'école du mécanisme du volume 1 : résoudre une contrainte ne la supprime pas, il la déplace — et le nouveau goulet n'est pas là où l'attention se portait.

**Le calcul du rendement.** Supposons en moyenne un défaut tous les dix centimètres carrés. Une puce d'un centimètre carré est bonne neuf fois sur dix. Une puce de quatre centimètres carrés l'est deux fois sur trois. Une puce de huit, moins d'une fois sur deux. En doublant la surface de quatre à huit centimètres carrés, on multiplie donc le coût par trois : deux fois plus de matière, et une fois et demie plus de rebuts. Huit petites puces testées une à une et réunies ensuite reviennent bien moins cher, tant que l'assemblage réussit.

**Une conséquence pour la souveraineté.** Posséder une usine de gravure ne suffit pas. Si l'assemblage se fait ailleurs, le composant fait un aller-retour intercontinental avant d'être utilisable. Un plan industriel qui ne parle que de gravure oublie la moitié du chemin.

**À ne pas confondre avec.** **Le multi-puce classique**, qui plaçait plusieurs composants indépendants dans un boîtier sans liaison à haute densité. Ici, l'assemblage fait partie de la conception du composant.

**Termes voisins.** *Packaging avancé*, *intégration 2.5D et 3D*, *collage hybride* désignent des techniques d'un même mouvement.

**Où en est-on à la fin de 2026.** La capacité d'assemblage reste comptée. Des estimations de la presse taïwanaise situent celle de TSMC autour de 130 000 plaques par mois à la fin de 2026, avec un doublement visé d'ici la fin de 2028.[^f08-cowos] Il s'agit d'estimations d'analystes, pas de chiffres de l'entreprise. Des concurrents récupèrent une partie de la demande qu'elle ne peut pas satisfaire.

Le verrou s'est encore déplacé. Il se trouve désormais autant dans la mémoire que dans l'assemblage, comme le montre la fiche suivante.

> ⏱ **État au 30/12/2026** — 🏭 déployé et généralisé. Capacité en forte expansion mais toujours insuffisante ; les interfaces normalisées progressent sans avoir créé un véritable marché de puces interchangeables.
>
> 🔄 **À revoir si** une norme d'interface entre puces d'origines différentes devient assez répandue pour qu'un marché de composants assemblables apparaisse.

**Renvois** — Couche : calculer · Convergence : énergie et calcul (40).

---

## ◆◆ Mémoires à forte bande passante

**Niveau** — composant · **Couche** — calculer

**En une phrase.** Des mémoires empilées et connectées très largement au processeur, conçues pour livrer beaucoup de données par seconde plutôt que pour stocker beaucoup.

**Pourquoi on en parle.** Parce que **c'est le vrai goulet de l'inférence**, et parce que leur disponibilité conditionne celle des accélérateurs.

**Où vous rencontrerez le terme.** Vous rencontrerez le sigle HBM, pour *high bandwidth memory*, dans toute description d'accélérateur, dans les résultats financiers des fabricants de mémoire et, depuis 2026, dans l'explication du prix de votre prochain téléphone.

**Comment ça fonctionne.** Plutôt que de placer la mémoire à côté du processeur et de la relier par un nombre limité de connexions, on empile plusieurs couches de mémoire et on les relie par un très grand nombre de liaisons courtes traversant les couches. La bande passante augmente d'un ordre de grandeur, et l'énergie par donnée transférée diminue.

**Ce que ça permet.** Alimenter un accélérateur assez vite pour qu'il soit effectivement utilisé — sans quoi la puissance de calcul annoncée reste théorique.

**Ce qui bloque.** **La fabrication et le rendement de l'empilement**, qui exigent un alignement de très haute précision. **Le coût**, sensiblement supérieur à celui d'une mémoire classique à capacité égale. **La thermique**, la mémoire empilée se trouvant à proximité immédiate d'une source de chaleur importante. Et **la capacité** : ces mémoires offrent moins de gigaoctets qu'une mémoire classique de même prix.

**Ce que cela implique.** Le dimensionnement d'un système d'inférence est souvent commandé par la mémoire disponible, non par la puissance de calcul — ce qui explique pourquoi la taille d'un modèle exécutable dépend d'abord de ce paramètre.

**De quoi ça dépend.** Trois fabricants dans le monde maîtrisent cette production : SK hynix, Samsung et Micron. Elle demande un amincissement extrême des plaques, un empilement aligné au micromètre et des lignes d'assemblage dédiées.

**Pourquoi la mémoire décide de la vitesse.** Pour écrire un mot, un modèle doit relire l'ensemble de ses paramètres. S'il en compte 70 milliards, codés sur un octet, cela représente 70 gigaoctets à lire pour chaque fragment de mot. Avec une mémoire qui débite mille gigaoctets par seconde, on obtient donc une quinzaine de fragments par seconde, quelle que soit la puissance de calcul. Doubler le nombre d'unités de calcul ne changerait rien. Doubler le débit de la mémoire doublerait la vitesse. En pratique, on traite plusieurs demandes ensemble et l'on n'active qu'une partie des modèles récents, mais la règle demeure.

**Un choix de fabricant devenu un problème public.** Une plaque utilisée pour de la mémoire rapide ne produit pas de mémoire ordinaire, et elle en produit d'ailleurs moins de gigaoctets. Quand les centres de calcul paient mieux, les fabricants basculent leurs lignes. La mémoire ordinaire se raréfie alors pour tous les autres : ordinateurs, voitures, hôpitaux, laboratoires.

**À ne pas confondre avec.** **La mémoire vive classique**, dont l'objectif est la capacité. **Le cache**, intégré au processeur, bien plus rapide et bien plus petit.

**Où en est-on à la fin de 2026.** C'est l'événement matériel de l'année. Micron et Samsung prévoient une pénurie au moins jusqu'en 2028.[^f08-penurie] Samsung a annoncé pour l'été un bénéfice trimestriel d'environ 80 milliards de dollars, près de neuf fois celui de l'année précédente.[^f08-samsung] En face, les ventes mondiales de téléphones ont reculé de 20 % au troisième trimestre,[^f08-smartphones] et des laboratoires français peinent à acheter du matériel dans le cadre de leurs marchés publics.[^f08-labos]

En Chine, faute d'accès légal à ces mémoires, Huawei demanderait à certains clients de se les procurer eux-mêmes.[^f08-hbm] La nouvelle génération, dite HBM4, est livrée depuis février 2026 et ne suffit pas à détendre le marché.[^f08-hbm4]

> ⏱ **État au 30/12/2026** — 🏭 déployé. Pénurie de mémoire annoncée au moins jusqu'en 2028, avec des effets sur l'ensemble de l'électronique grand public et professionnelle.
>
> 🔄 **À revoir si** une technologie de mémoire offre simultanément la bande passante de l'empilement et la capacité de la mémoire classique.

**Renvois** — Couche : calculer · Convergences : énergie et calcul (40), intelligence distribuée (38).

---

## ◆◆◆ Calcul en mémoire

**Niveau** — capacité · **Couche** — calculer

**En une phrase.** Effectuer l'opération là où la donnée réside, au lieu de la déplacer vers une unité de calcul.

**Pourquoi on en parle.** Parce que c'est **la seule approche qui attaque frontalement la contrainte dominante de la couche** — si déplacer coûte des centaines de fois plus que traiter, la meilleure optimisation consiste à ne pas déplacer.

**Où vous rencontrerez le terme.** Le terme apparaît dans la recherche, chez quelques jeunes entreprises de puces pour appareils à piles et dans les feuilles de route des fabricants de mémoire.

**Comment ça fonctionne.** Deux familles très différentes portent ce nom.

Le **calcul près de la mémoire** place des unités de calcul simples dans le composant mémoire lui-même. L'approche est modérée, compatible avec les procédés existants, et les gains sont réels sans être spectaculaires.

Le **calcul dans la mémoire** au sens strict utilise les propriétés physiques du réseau de cellules pour réaliser l'opération. Dans une matrice de cellules dont chacune stocke une valeur sous forme de conductance, appliquer des tensions en entrée produit, par simple addition de courants, le résultat d'une multiplication matricielle — **en une seule opération physique, sans qu'aucune donnée ne circule**. Le gain énergétique potentiel est d'un ou deux ordres de grandeur.

**Ce que ça permet.** On réduit fortement l'énergie consacrée au transport des données, ce qui intéresse d'abord les appareils alimentés par pile, puis, à plus long terme, les centres de calcul.

**Ce qui bloque.** **La précision.** L'approche stricte est analogique : la valeur stockée est une grandeur physique, donc bruitée, dérivant avec la température et variant d'une cellule à l'autre. **La précision atteignable est limitée et, surtout, elle n'est pas reproductible d'un exemplaire à l'autre** — ce qui pose des problèmes de conception, de test et de qualification que le numérique n'a pas.

S'y ajoutent la conversion entre analogique et numérique aux frontières du bloc, qui consomme et peut annuler le gain ; l'endurance en écriture des cellules ; et l'absence d'écosystème de conception.

**Ce que cela implique.** L'approche convient aux calculs **tolérants à une précision modeste** — ce qui inclut une partie des traitements d'apprentissage, où une précision réduite dégrade peu les résultats. Elle ne convient pas au calcul exact.

**De quoi ça dépend.** La voie prudente dépend des fabricants de mémoire. La voie analogique dépend de cellules mémoire stables, de convertisseurs très sobres et d'outils qui adaptent un modèle aux défauts d'une puce particulière.

**Multiplier avec la loi d'Ohm.** Une résistance traversée par un courant obéit à une relation simple : le courant est égal à la tension multipliée par la conductance. Si la conductance représente le premier nombre et la tension le second, le courant donne leur produit. Reliez ensuite plusieurs résistances au même fil : leurs courants s'ajoutent, et l'on obtient la somme des produits. C'est exactement l'opération que répètent les réseaux de neurones, réalisée ici par la physique, d'un seul coup.

**Et ce que l'on perd.** Le lendemain, il fait plus chaud, et la réponse a changé de 2 %. Cela n'a aucune importance pour reconnaître un mot, et c'est inacceptable pour une facture. La question utile n'est donc pas « est-ce précis ? », mais « mon application supporte-t-elle que deux appareils neufs donnent deux réponses légèrement différentes ? ».

**À ne pas confondre avec.** **Le cache**, qui rapproche la donnée sans changer le lieu du calcul. **Le neuromorphique**, qui partage la colocalisation mais s'en distingue par le mode de communication.

**Où en est-on à la fin de 2026.** La version modérée, le calcul placé près de la mémoire, avance le plus sûrement, parce que la pénurie donne aux fabricants une raison de vendre des composants plus élaborés. La version analogique reste cantonnée à de petits modèles, pour l'audio ou les capteurs. On observe surtout une voie intermédiaire que cette fiche n'annonçait pas : remplir une puce entière de mémoire rapide classique, ou graver le modèle dans le circuit. On supprime ainsi une grande part des transferts en restant numérique et reproductible, au prix d'une forte surface et d'une moindre souplesse.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Le calcul près de la mémoire progresse chez les fabricants ; l'analogique reste limité à de petits modèles ; des puces d'inférence numériques riches en mémoire intégrée visent le même but par une autre voie.
>
> 🔄 **À revoir si** un composant de calcul en mémoire atteint une précision suffisante pour une charge d'inférence courante, avec des performances reproductibles d'un exemplaire à l'autre.

**Renvois** — Couche : calculer · Convergences : énergie et calcul (40), intelligence distribuée (38) · Voir aussi : calcul analogique (ch. 9).

---

## ◆◆ Calcul à faible précision

**Niveau** — capacité · **Couche** — calculer

**En une phrase.** Représenter les nombres sur moins de bits, ce qui réduit simultanément l'énergie, la mémoire et le temps de transfert.

**Pourquoi on en parle.** Parce que c'est le levier d'efficacité le plus employé et le moins spectaculaire — il n'exige aucune rupture technologique et produit des gains d'un facteur significatif.

**Où vous rencontrerez le terme.** Le mot **quantification** désigne cette technique dans la documentation des modèles ouverts. Vous verrez des versions dites « 8 bits » ou « 4 bits » d'un même modèle, proposées au téléchargement.

**Comment ça fonctionne.** Une multiplication sur des nombres courts coûte beaucoup moins d'énergie qu'une multiplication sur des nombres longs, et le gain est plus que proportionnel. Surtout, **la donnée occupe moins de place et se transfère plus vite** — ce qui attaque la contrainte dominante de la couche.

L'observation qui a rendu la technique possible est empirique : sur de nombreuses charges d'apprentissage, réduire la précision dégrade peu la qualité du résultat, à condition de traiter correctement les valeurs extrêmes.

**Ce que ça permet.** On fait tenir un modèle plus grand dans la même mémoire, on réduit l'énergie de chaque requête et l'on rend possible l'exécution sur un ordinateur portable ou un téléphone.

**Ce qui bloque.** **La dégradation n'est pas uniforme** : certaines tâches y sont sensibles, et l'effet peut être invisible sur les tests courants tout en apparaissant sur des cas rares. C'est une forme de défaillance silencieuse : le système continue de produire des résultats plausibles avec une qualité légèrement dégradée que rien ne signale. S'y ajoute la prolifération de formats, qui fragmente l'écosystème.

**De quoi ça dépend.** Il faut un matériel qui sache calculer avec ces formats courts, une méthode de conversion soignée et surtout un jeu de tests représentatif de vos usages.

**Ce que cela implique.** La précision devient un réglage économique parmi d'autres. Un fournisseur peut la modifier sans changer le nom du modèle, et l'utilisateur ne perçoit qu'une réponse un peu moins bonne, parfois. Il est donc raisonnable de demander quelle version est servie et d'être averti de tout changement.

**Le même modèle en trois tailles.** Reprenons un modèle de 70 milliards de paramètres. Codé sur 16 bits, il occupe 140 gigaoctets et réclame plusieurs cartes professionnelles. Sur 8 bits, il descend à 70. Sur 4 bits, à 35, et il tient dans un ordinateur de bureau bien équipé. La qualité mesurée baisse souvent de quelques points seulement.

**Où regarder pour voir la perte.** Elle n'apparaît pas dans une conversation ordinaire. Elle apparaît dans les langues peu représentées, les longs calculs, le code peu courant et les documents très longs. Testez précisément ces cas-là avant d'adopter une version compacte, et comparez-la à la version d'origine sur les mêmes questions.

**À ne pas confondre avec.** **Le calcul analogique**, dont l'imprécision est physique et non choisie. Ici, la précision est réduite délibérément et reste parfaitement reproductible.

**Où en est-on à la fin de 2026.** Les formats de quatre bits sont devenus ordinaires pour l'exécution, et des modèles sont désormais entraînés en tenant compte dès le départ de cette contrainte. La pénurie de mémoire renforce la pratique : réduire de moitié la taille d'un modèle équivaut à trouver de la mémoire que personne ne vend. La méthode d'évaluation commune des cas rares, elle, n'existe toujours pas.

> ⏱ **État au 30/12/2026** — 🏭 déployé, pratique standard, renforcée par la pénurie de mémoire. Aucune méthode commune ne mesure la dégradation sur les cas rares.
>
> 🔄 **À revoir si** une méthode d'évaluation devient standard pour mesurer la dégradation induite sur les cas rares — ce qui rendrait l'arbitrage explicite plutôt qu'empirique.

**Renvois** — Couche : calculer · Convergence : intelligence distribuée (38).

---

## ◆ FPGA

**Niveau** — composant · **Couche** — calculer

**En une phrase.** Un circuit dont la fonction logique est configurée après fabrication, et reconfigurable ensuite.

**Où vous rencontrerez le terme.** Les télécommunications, l'instrumentation, l'aéronautique, le spatial, la finance à très faible latence et le prototypage de puces en utilisent couramment.

**Ce que ça permet.** On obtient un temps de réponse très court et constant, on adapte un équipement déjà installé à un nouveau protocole et l'on produit de petites séries sans payer la fabrication d'un circuit dédié.

**Ce qui bloque.** **Le coût de développement.** Concevoir pour un FPGA relève de la conception matérielle et non de la programmation ; les compétences sont rares et les cycles longs. À grande série, un circuit dédié est plus efficace et moins cher.

**Un exemple qui dit tout.** Un satellite est lancé pour quinze ans. Trois ans plus tard, une nouvelle norme de communication apparaît, ou une faiblesse est trouvée dans un algorithme de chiffrement. Avec un circuit figé, rien n'est possible. Avec un FPGA, on envoie une nouvelle configuration. Cette souplesse a un revers : ce que l'exploitant peut modifier à distance, un attaquant peut aussi tenter de le modifier. La configuration doit donc être signée et vérifiée comme un logiciel critique.

**À ne pas confondre avec.** **L'ASIC**, figé mais optimal. **Le processeur**, programmable au sens logiciel. Le FPGA occupe une position intermédiaire : plus souple qu'un ASIC, plus efficace qu'un processeur, plus difficile à mettre en œuvre que les deux.

**Où en est-on à la fin de 2026.** Les assistants de programmation réduisent en partie la barrière d'entrée, en écrivant et en testant des descriptions matérielles. L'éditeur Synopsys développe avec OpenAI un modèle spécialisé pour la conception de puces.[^f08-synopsys] La vérification demeure le travail principal : un circuit presque juste ne sert à rien. La migration vers la cryptographie post-quantique donne par ailleurs un nouvel argument à ces composants, puisqu'elle oblige à modifier des équipements en service.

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
