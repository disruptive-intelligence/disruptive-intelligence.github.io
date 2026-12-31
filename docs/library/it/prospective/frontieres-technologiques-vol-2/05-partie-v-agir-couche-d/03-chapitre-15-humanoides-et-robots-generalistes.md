---
title: Chapitre 15 — Humanoïdes et robots généralistes
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie V — Agir (couche D)
  - index.md
---

L'humanoïde est l'objet le plus photographié de tout l'atlas et l'un des plus mal évalués. Ce chapitre l'examine comme on examinerait une voiture : de quoi il est fait, ce qu'il coûte, ce qui s'use et ce qu'il sait vraiment faire. Sa fiche est donc plus longue que les autres.

Trois fiches l'accompagnent, sur ses moteurs, ses mains et l'humain qui le pilote parfois à distance. La question plus large de la **généralité**, c'est-à-dire d'un robot capable de n'importe quelle tâche quelle que soit sa forme, est traitée au chapitre 36.

---

## ◆◆◆ Robot humanoïde — *monographie*

*Couche : Agir · Nature : plateforme*

> **En clair.** C'est un robot qui a la silhouette d'un humain : deux jambes, deux bras, une tête munie de caméras, la taille d'un adulte. Le but n'est pas de nous ressembler. Il est de se servir des lieux et des outils faits pour nous.

C'est l'objet technologique le plus visible de la période, celui qui concentre le plus d'investissement et de démonstrations — et celui où l'écart entre ce qui est montré et ce qui est exploitable est le plus grand.

![Robot humanoïde métallique debout dans un hangar, câbles apparents.](../../../../assets/frontieres-technologiques-vol-2-15-atlas.webp){ width="640" }

*Une ancienne version du robot Atlas, pendant des essais de la DARPA. Ses mains ne sont pas encore montées. Crédit : DARPA, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Atlas_during_testing.jpg), domaine public, recadrée.*

### Pourquoi une morphologie humaine

L'argument est précis et mérite d'être compris avant d'être discuté : **le monde bâti est conçu pour des humains**. Escaliers, poignées, interrupteurs, hauteurs de plan de travail, largeurs de passage, outils à main. Une machine de forme humaine peut, en principe, opérer dans cet environnement sans le modifier — ce qui supprime le coût d'aménagement qui domine l'économie de la robotique industrielle.

**Le contre-argument est tout aussi précis.** La forme humaine résulte d'une évolution biologique sous des contraintes qui ne sont pas celles d'une machine. Elle est instable par construction, énergétiquement coûteuse, et impose de porter une masse en hauteur. Une machine libre de sa forme choisirait rarement celle-là.

**Le vrai critère est donc économique** : la fraction des tâches visées qui exige réellement la forme humaine, comparée au coût qu'elle impose. Cette fraction n'est pas nulle et n'est pas la majorité — c'est ce que le dossier 36 instruira.

### Ce qui compose la machine

**Les actionneurs** dominent le coût, la masse et la performance. Un humanoïde en compte plusieurs dizaines, chacun devant produire un couple élevé dans un volume réduit, avec une réponse rapide et une capacité à absorber les chocs. Ils font l'objet d'une entrée dédiée.

**Les mains** concentrent la difficulté : c'est là que se joue la généralité, et c'est le sous-système le moins mature.

**L'énergie embarquée** est soumise à la boucle de la couche : ajouter de la batterie ajoute de la masse, qu'il faut déplacer, ce qui consomme davantage. L'autonomie utile des plateformes actuelles se compte en heures, et le gain d'autonomie est moins que proportionnel à l'énergie ajoutée.

**Le calcul embarqué** doit exécuter la perception et la commande dans une enveloppe thermique et énergétique contrainte — ce qui renvoie aux modèles compacts du chapitre 11.

**La structure** doit être légère et rigide, et supporter des cycles de sollicitation qui produisent du jeu et de l'usure.

### Ce qui bloque

**La fiabilité, très loin devant tout le reste.** Une démonstration montre une tâche réussie ; une exploitation exige un taux d'échec compatible avec une supervision légère. Sur des tâches de manipulation variées, l'écart entre les deux se compte en ordres de grandeur.

**Le coût.** Il est dominé par les actionneurs et l'intégration, et sa baisse dépend de la série — donc de la demande, donc de la fiabilité. **C'est une boucle** : sans fiabilité, pas de série ; sans série, pas de baisse de coût ; sans baisse de coût, pas de demande.

**La maintenance.** Une machine à plusieurs dizaines d'articulations sollicitées produit du jeu, de l'usure et des pannes. Le nombre de techniciens formés borne le déploiement bien avant la capacité de production.

**Les données.** L'apprentissage de tâches variées dépend de démonstrations acquises une à une, généralement par téléopération.

### Pourquoi la démonstration est particulièrement trompeuse ici

Cinq raisons, toutes vérifiables :

**La téléopération n'est pas toujours déclarée.** Une machine pilotée à distance et une machine autonome produisent des images identiques.

**Le nombre de prises n'est pas indiqué.** Une réussite sur cinquante donne la même vidéo qu'une réussite sur deux.

**La scène est préparée.** Objets connus, positions favorables, éclairage maîtrisé, sol plan.

**Le montage masque les durées.** Une accélération, une coupure, un changement de plan suffisent à effacer une reprise.

**L'échec n'est jamais montré**, alors que c'est l'information la plus utile — un système qui échoue proprement est très différent d'un système qui échoue dangereusement.

**Ce qu'il faut demander devant toute démonstration :** combien de prises ; quelle part de téléopération ; quelle variété d'objets et de positions ; quelle durée continue sans intervention ; et que se passe-t-il quand ça rate.

### Ce que cela implique

L'humanoïde est **une plateforme, pas une capacité**. Sa présence dans une démonstration ne dit rien sur la généralité du système qui la pilote, laquelle relève des architectures du chapitre 13.

Et les premiers déploiements crédibles se situent là où **l'environnement est humain mais la tâche répétitive** — manutention en entrepôt, chargement, transfert entre postes. C'est-à-dire précisément là où une machine spécialisée serait souvent moins chère, ce qui explique que le débat économique reste ouvert.

### Un ordre de grandeur pour juger l'économie

Supposons une machine à 50 000 euros, amortie sur trois ans, avec 10 000 euros d'entretien annuel. Elle coûte environ 27 000 euros par an. Comparé à un poste occupé en deux équipes, le calcul paraît imbattable. Ajoutons maintenant ce que montrent les essais : une cadence moitié moindre, donc deux machines pour un poste, et une personne qui en surveille quatre. Le coût par pièce rejoint alors celui du travail humain, parfois le dépasse.

La conclusion n'est pas que l'humanoïde échouera. C'est que trois nombres décideront de tout : la cadence, le nombre de machines par surveillant et la durée de vie des mains et des articulations. Le prix d'achat, que tout le monde commente, vient seulement après.

### Un objet devenu stratégique

La Chine soumet depuis le 29 décembre 2026 l'exportation de certains robots à pattes, articulations et mains à une licence.[^f15-chine] En France, le ministère des Armées prépare des essais pour 2027, alors que la Direction générale de l'armement juge l'utilité militaire peu évidente, hormis l'entretien dans des espaces très contraints comme ceux d'un sous-marin.[^f15-410] Cette réserve d'un acheteur averti vaut bien des démonstrations.

### À ne pas confondre avec

**La robotique généraliste** (dossier 36), qui est une capacité et non une forme. **L'embodied AI** (ch. 13), qui est une thèse sur l'apprentissage. **Physical AI** (ch. 33), qui est un cadrage.

### Où en est-on à la fin de 2026

Trois mouvements marquent la fin de l'année. Le premier est **l'essai chiffré en usine**. Chez Hyundai, le robot Atlas a mené 98 % de ses séquences à leur terme en une semaine, à la moitié de la cadence requise et avec une aide humaine toutes les vingt minutes environ.[^f15-atlas] C'est la première fois qu'un constructeur publie ensemble ces trois grandeurs, et la monographie qui précède en demandait exactement la communication.

Le deuxième est **l'argent**. Agility Robotics est devenue en novembre la première entreprise américaine d'humanoïdes à jambes cotée en Bourse, avec environ 465 millions de dollars levés à cette occasion.[^f15-agility] Toyota envisagerait de déployer 400 000 robots, humanoïdes compris, d'abord dans ses propres usines.[^f15-toyota] Le constructeur chinois XPENG annonce une production dès janvier 2027, pour des robots qui seraient d'abord vendeurs en magasin.[^f15-xpeng] Ces chiffres sont des intentions, pas des machines au travail.

Le troisième est **le doute sur les jambes**. Plusieurs fabricants montent désormais un buste humain sur une base à roues, et l'un d'eux constate que la plupart de ses clients ne demandent pas de jambes. Selon IEEE Spectrum, aucun humanoïde n'est encore déployé commercialement à grande échelle.[^f15-roues] La forme se simplifie dès qu'un acheteur paie.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Premiers essais industriels publiés avec réussite, cadence et assistance ; bases à roues en progression ; objectifs de production très élevés, aucune exploitation autonome à grande échelle.
>
> 🔄 **À revoir si** un exploitant tiers publie des données d'exploitation sur plusieurs mois — taux d'intervention humaine, disponibilité, coût de maintenance — sur une flotte en production.

**Renvois** — Couche : Agir · Courants : humanoid robotics, Physical AI (ch. 33) · Convergence : robotique généraliste (36).

---

## ◆◆◆ Actionneurs robotiques

*Couche : Agir · Nature : composant*

> **En clair.** Un actionneur est un muscle artificiel. C'est la pièce qui transforme de l'énergie, le plus souvent électrique, en mouvement. Chaque articulation d'un robot en contient au moins un.

C'est **la brique déterminante de toute la couche et la moins discutée**. Les débats portent sur les modèles et la perception ; les limites viennent le plus souvent d'ici.

### Trois familles

**Électrique.** Un moteur associé à un réducteur. Précis, propre, facile à commander, rendement élevé. Mais un moteur tourne vite avec peu de couple, alors que l'application demande l'inverse : il faut donc un **réducteur**, qui introduit du jeu, du frottement, de l'inertie et de l'usure. **Le réducteur devient souvent le composant qui limite la précision et la durée de vie de l'ensemble** — cas net du mécanisme du volume 1 : résoudre le problème du couple crée le problème du jeu.

**Hydraulique.** Densité de puissance très supérieure, capacité à encaisser les chocs. Mais une centrale, des conduites, des fuites, un rendement moindre et un entretien lourd.

**Quasi-direct.** Un moteur à couple élevé avec une réduction faible ou nulle. On perd en couple maximal, on gagne en absence de jeu, en réversibilité — la machine peut être poussée à la main — et en capacité à mesurer les efforts sans capteur dédié. **C'est l'approche qui a rendu praticables les machines à pattes et une partie des humanoïdes.**

La première famille équipe presque tous les robots d'usine. La deuxième anime les pelleteuses et les anciens robots de Boston Dynamics. La troisième se sent à la main : si vous poussez la jambe du robot, elle cède comme la vôtre, au lieu de résister comme un cric.

**Les grandeurs qui comptent.** Couple maximal ; densité de puissance par kilogramme ; précision et jeu ; rendement ; durée de vie en cycles ; et **capacité à encaisser un choc**, souvent oubliée alors qu'elle décide de la survie de la machine en usage réel.

**Le prix d'un corps.** Un humanoïde compte trente à quarante articulations motorisées. À 500 euros pièce, elles coûtent 15 000 à 20 000 euros ; à 2 000 euros, 60 000 à 80 000. Tout ce que l'on dit du « robot à 20 000 euros » dépend donc de la production en très grande série d'un seul objet : un petit moteur muni d'un réducteur, d'une carte électronique et de roulements. C'est un métier de motoriste, pas d'informaticien.

**Deux pièces que l'on ne remplace pas facilement.** Les aimants puissants contiennent des terres rares, dont le raffinage est très concentré en Chine. Les vis à rouleaux, qui transforment une rotation en poussée dans les jambes et les bras, demandent une rectification de précision que peu d'usines maîtrisent. Un projet industriel sérieux traite ces deux approvisionnements avant le logiciel.

### À quoi cela sert

Vous rencontrerez le sujet dans toutes les articulations : bras industriels, robots à pattes, prothèses, exosquelettes, commandes de vol. Il apparaît rarement dans les communiqués, et presque toujours dans le prix.

Un bon actionneur donne une machine vive, précise, capable d'encaisser un choc et de sentir ce qu'elle touche. À l'inverse, aucun logiciel ne rattrape une articulation qui a du jeu.

### Ce qui bloque encore

**La dissipation.** Un actionneur perd son énergie en chaleur, dans un volume restreint, souvent sans circulation d'air. **La densité de puissance réellement utilisable est bornée par l'évacuation thermique**, non par les caractéristiques électriques — c'est pourquoi un actionneur peut délivrer un couple élevé brièvement et pas en continu.

S'y ajoutent le **coût**, qui domine celui d'une machine multi-articulée, et **l'usure**, qui produit du jeu et donc une imprécision que les capteurs articulaires ne voient pas.

### Conséquences et dépendances

**Ce que cela implique.** Une machine peut être précise selon ses capteurs et imprécise en réalité, parce que le jeu se situe en aval de la mesure. **C'est une défaillance silencieuse d'origine mécanique**, et elle croît avec l'usage.

### À ne pas confondre avec

**Le moteur seul**, qui n'est qu'un élément de l'actionneur — lequel comprend aussi la réduction, l'électronique de commande, les capteurs et souvent le refroidissement.

### Où en est-on à la fin de 2026

La dépendance s'est précisée en droit. Les contrôles chinois entrés en vigueur le 29 décembre 2026 visent nommément les articulations intégrées et les mains robotiques à hautes performances.[^f15-chine] Pékin menace par ailleurs de restreindre davantage ses terres rares en réponse à la loi américaine sur les puces.[^f15-terres] La brique la moins discutée de la robotique est ainsi devenue un levier diplomatique.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Architectures quasi directes répandues ; le coût en série et l'accès aux aimants et aux vis de précision déterminent le prix des machines.
>
> 🔄 **À revoir si** un actionneur combine densité de puissance hydraulique et propreté électrique à un coût de série.

**Renvois** — Couche : Agir · Convergence : robotique généraliste (36) · Voir aussi : électronique de puissance (ch. 23).

---

## ◆◆ Mains et préhenseurs

*Couche : Agir · Nature : composant*

> **En clair.** Le préhenseur est ce qui touche l'objet, au bout du bras. Cela va de la simple ventouse à la main artificielle à cinq doigts. Ce choix décide de ce que le robot pourra saisir, donc de ce à quoi il servira.

![Main robotique noire à cinq doigts tenant une ampoule électrique.](../../../../assets/frontieres-technologiques-vol-2-15-main-robotique.webp){ width="513" }

*La main articulée de Shadow Robot tient une ampoule. Serrer assez pour la tenir et pas assez pour la casser résume toute la difficulté. Crédit : Richard Greenhill et Hugo Elias, Shadow Robot, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Shadow_Hand_Bulb_large_Alpha.png), CC BY-SA 3.0, recadrée.*

### Du plus simple au plus général

Un continuum, du plus spécialisé au plus général. La **ventouse** saisit rapidement des surfaces planes et lisses, à faible coût. La **pince à deux doigts** couvre une large variété d'objets rigides. La **main multi-doigts** permet en principe la réorientation en main et la manipulation fine, au prix d'une complexité considérable.

**L'arbitrage est net** : plus le préhenseur est général, plus il est cher, fragile et difficile à commander. En pratique, la plupart des déploiements industriels utilisent le préhenseur le plus spécialisé que la tâche autorise.

**Pourquoi la ventouse gagne si souvent.** Elle n'a pas besoin de connaître la forme de l'objet, elle prend en un dixième de seconde et coûte quelques dizaines d'euros. Elle échoue sur un filet d'oranges ou un tissu. Avant d'admirer une main complexe, demandez donc quelle part des objets à traiter résiste à la ventouse. Si c'est 5 %, une personne s'en chargera longtemps encore.

**Le toucher, enfin mesuré.** Une technique répandue place une petite caméra derrière une peau souple et observe comment celle-ci se déforme. On obtient une image de la pression et du glissement, avec des composants bon marché. Le point faible est la peau elle-même, qui s'use exactement à l'endroit où le travail se fait.

### À quoi cela sert

Vous rencontrerez des ventouses dans tous les entrepôts, des pinces dans tous les ateliers et des mains à cinq doigts dans presque toutes les vidéos. Cet écart entre les trois lieux est en soi une information.

Une main polyvalente éviterait de changer d'outil, utiliserait les objets conçus pour nous et réorienterait une pièce sans la reposer.

### Ce qui bloque encore

**La perception du contact.** Sans retour tactile, la machine ne sait pas si elle tient, si elle serre trop, si l'objet glisse. C'est le lien direct avec la peau électronique du chapitre 7, et c'est le verrou. **La durabilité** : le préhenseur est la pièce qui frotte et qui reçoit les chocs. Et **le nombre d'actionneurs** d'une main multi-doigts, qui multiplie coût, masse et modes de panne.

### Conséquences et dépendances

**Ce que cela implique.** La généralité d'une machine se mesure moins à sa morphologie qu'à **la variété d'objets que son préhenseur peut saisir sans changement d'outil**. C'est une grandeur observable, rarement publiée.

### À ne pas confondre avec

**La main humaine**, dont la densité de capteurs et la capacité de réorientation restent hors de portée — la comparaison est trompeuse et alimente des attentes non fondées.

### Où en est-on à la fin de 2026

Les jeux de données récents enregistrent de plus en plus les efforts en même temps que les images. Genesis AI fait ainsi porter des gants à capteurs à des ouvriers.[^f15-genesis] L'enjeu a changé de nature : il s'agit moins de construire une main que de savoir ce qu'elle doit ressentir. La durée de vie en exploitation des mains multi-doigts, elle, n'est toujours pas documentée publiquement.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour ventouses et pinces, 🔬 émergent pour les mains multi-doigts. La mesure du toucher progresse, l'endurance reste non documentée.
>
> 🔄 **À revoir si** une main multi-doigts démontre plusieurs milliers d'heures d'exploitation avec un taux de panne compatible avec un usage industriel.

**Renvois** — Couche : agir.

---

## ◆◆ Téléopération

*Couche : Agir, Relier · Nature : capacité et doctrine*

> **En clair.** C'est le pilotage d'une machine à distance. Quelqu'un regarde par ses caméras et commande ses gestes, depuis la pièce d'à côté ou depuis un autre continent.

Pour deux raisons de nature opposée, et il faut les tenir ensemble. **C'est la principale source de données** pour l'apprentissage de la manipulation. Et **c'est ce que masquent la plupart des démonstrations spectaculaires**.

### Comment ça fonctionne

Un opérateur pilote via une interface — manettes, exosquelette, capture de mouvement — et reçoit un retour visuel, parfois haptique. Trois régimes coexistent : **pilotage direct**, l'humain fait tout ; **assistance**, la machine corrige et sécurise ; **supervision**, la machine agit seule et l'humain intervient sur demande — un opérateur pouvant alors superviser plusieurs machines.

Le **retour haptique** mentionné ici transmet à l'opérateur une sensation de contact, comme une manette de jeu qui vibre. Sans lui, on pilote avec des mains anesthésiées.

**Le ratio qui dit la vérité.** Prenez un service de dix robots. Avec dix opérateurs à distance, c'est du télétravail avec des machines coûteuses. Avec deux opérateurs, c'est une automatisation avancée. Avec un opérateur pour cinquante, c'est une industrie. Les trois situations produisent les mêmes images promotionnelles.

**Une question de droit et de société.** L'opérateur peut se trouver à l'autre bout du monde. Se posent alors des questions simples et peu traitées : quel droit du travail s'applique, qui voit l'intérieur de votre logement par la caméra du robot, et combien de temps ces images sont-elles gardées ? Demandez-le avant d'accueillir une telle machine chez vous.

### À quoi cela sert

On intervient là où une personne ne peut pas aller. On déploie un service avant que l'autonomie soit prête. On collecte les démonstrations dont les modèles ont besoin. Et l'on répartit une présence humaine sur plusieurs machines, dès que celles-ci savent travailler seules la plupart du temps.

### Ce qui bloque encore

**La latence.** Au-delà de quelques centaines de millisecondes, le pilotage direct devient difficile et le retour de force instable. Cela borne la distance et impose une liaison de qualité. **Le retour haptique**, dont la fidélité reste limitée. Et **le ratio opérateurs par machine**, qui détermine l'économie : une machine supervisée à un opérateur pour une machine ne réduit pas le coût du travail, elle le déplace.

### Conséquences et dépendances

**Ce que cela implique.** Le **ratio de supervision** est la grandeur économique décisive de toute la couche, et elle est rarement publiée. Une flotte de machines supervisées à un pour un est une solution de mobilité du travail, pas d'automatisation.

**Sûreté et sécurité.** Une liaison de commande est une surface d'attaque dont la compromission produit un effet physique. Traitement au niveau du principe.

### À ne pas confondre avec

**L'autonomie supervisée** (ch. 16), où la machine décide et l'humain surveille — ici, l'humain décide.

### Où en est-on à la fin de 2026

La téléopération sort des laboratoires pour devenir une étape assumée des produits. L'intervention humaine toutes les vingt minutes rapportée chez Hyundai montre que des industriels acceptent enfin de publier ce ratio.[^f15-atlas] C'est la meilleure nouvelle méthodologique de l'année, et la condition de révision de cette fiche commence à se réaliser.

> ⏱ **État au 30/12/2026** — 🏭 déployé en milieu dangereux et en médecine, et infrastructure de collecte de données. Quelques industriels commencent à publier la fréquence des interventions humaines.
>
> 🔄 **À revoir si** des exploitants publient couramment leur ratio d'opérateurs par machine — ce qui rendrait comparable l'économie réelle des déploiements.

**Renvois** — Couche : Agir, Relier · Convergence : robotique généraliste (36) · Voir aussi : apprentissage par imitation (ch. 13), haptique (ch. 31).

[^f15-atlas]: The Robot Report, [le bilan de l'essai d'Atlas chez Hyundai](https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/), décembre 2026.
[^f15-agility]: The Robot Report, [Agility Robotics entre au Nasdaq](https://www.therobotreport.com/agility-robotics-begins-trading-on-nasdaq/), novembre 2026.
[^f15-toyota]: The Decoder, [le plan robotique de Toyota, d'après le Financial Times](https://the-decoder.com/toyota-is-betting-6-4-billion-a-year-on-humanoid-robots-and-factory-automation/), octobre 2026.
[^f15-xpeng]: Next, [XPENG lance la production de son humanoïde](https://next.ink/271734/robots-humanoides-la-chine-restreint-les-exportations-xpeng-se-lance-en-production/), décembre 2026.
[^f15-roues]: IEEE Spectrum, [les humanoïdes à roues](https://spectrum.ieee.org/wheeled-humanoid-robot), décembre 2026.
[^f15-chine]: The Robot Report, [contrôles chinois à l'exportation sur la robotique](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), décembre 2026.
[^f15-410]: Zone Militaire, [le programme 410](https://www.opex360.com/2026/12/07/avec-le-programme-410-le-ministere-des-armees-veut-experimenter-des-robots-humanoides/), décembre 2026.
[^f15-terres]: Ars Technica, [la menace chinoise sur les terres rares](https://arstechnica.com/tech-policy/2026/12/chip-crunch-expected-to-worsen-in-2027-as-trump-warns-of-large-scale-trade-war/), décembre 2026.
[^f15-genesis]: ActuIA, [Genesis AI et les robots Eno](https://www.actuia.com/actualite/genesis-ai-leve-500-millions-de-dollars-pour-mettre-ses-robots-eno-a-lusine/), novembre 2026.

---
