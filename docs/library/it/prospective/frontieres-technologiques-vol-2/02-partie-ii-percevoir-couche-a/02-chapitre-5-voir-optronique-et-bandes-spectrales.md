---
title: 'Chapitre 5 — Voir : optronique et bandes spectrales'
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Percevoir (couche A)
  - index.md
---

Voir à distance, sans toucher, est la première façon de percevoir. Ce chapitre traite de ce que l'on capte avec de la lumière, au sens large : la lumière visible et sa voisine invisible, l'infrarouge.

Les deux premières fiches posent le domaine et la distinction la plus utile, celle entre voir ce qui est éclairé et voir ce qui est chaud. Les trois suivantes décrivent des moyens d'aller plus loin : refroidir le détecteur, multiplier les couleurs, faire finir l'image par le calcul. La dernière dissipe une confusion courante entre deux « visions nocturnes ». Les notions d'onde, de spectre et de résolution sont expliquées dans [les bases de la couche Percevoir](01-les-bases-pour-comprendre-la-couche-percevoir.md).

---

## ◆◆◆ Optronique — *electro-optics, EO/IR*

*Couche : Percevoir · Nature : catégorie industrielle*

> **En clair.** L'optronique est la technique des appareils qui voient grâce à la lumière et à l'électronique. Le mot associe *optique* et *électronique*. Une caméra thermique, une paire de jumelles électroniques, la tourelle ronde placée sous un hélicoptère de gendarmerie en relèvent.

### Pourquoi un mot plutôt que « caméra » ?

C'est le vocabulaire dominant de la perception à distance dans l'industrie, l'aéronautique, le spatial et la défense. Vous l'entendrez plus souvent que « caméra » ou « capteur d'image », et il désigne quelque chose de plus large.

Une tourelle d'hélicoptère, par exemple, contient une caméra couleur avec un puissant zoom, une caméra thermique, un télémètre laser qui mesure la distance, un moteur qui compense les vibrations et un ordinateur qui suit une cible. Le détecteur d'image n'est qu'une pièce parmi d'autres.

### Les quatre étages d'une chaîne optronique

**L'optique** recueille la lumière. C'est l'ensemble des lentilles ou des miroirs. Plus elle est large, plus elle ramasse de lumière et plus elle distingue de détails.

**Le détecteur** transforme la lumière en électricité. Il s'agit d'une puce couverte de millions de points sensibles, les **pixels**. Quand un grain de lumière, un **photon**, frappe un pixel, il arrache un électron. On compte les électrons, et l'on obtient la luminosité du point.

**L'électronique de proximité** amplifie ces charges minuscules, les convertit en nombres et corrige les défauts. Aucun pixel ne réagit exactement comme son voisin. Sans correction, l'image serait couverte d'un motif parasite.

**Le traitement** transforme ces nombres en information : une image nette, un contour, une alerte, une trajectoire.

La qualité finale est celle de l'étage le plus faible. Un détecteur remarquable derrière une lentille médiocre donne une image médiocre.

**Une limite que l'on calcule de tête.** La finesse de détail dépend du rapport entre la longueur d'onde et le diamètre de l'objectif. Avec une optique de dix centimètres, en lumière visible, on sépare au mieux deux points distants d'environ sept centimètres à dix kilomètres. Dans l'infrarouge thermique, à dix micromètres de longueur d'onde, la même optique ne sépare plus que des points distants de plus d'un mètre. Aucun détecteur, aucun logiciel ne peut faire apparaître un détail que l'optique n'a pas laissé passer. Il peut seulement en inventer un.

### Les sigles à connaître

**EO** (*electro-optical*) désigne en général la voie visible et **IR** la voie infrarouge ; **EO/IR** est l'association des deux, très courante dans les documents techniques. **Boule optronique** ou **tourelle gyrostabilisée** désigne le boîtier sphérique orienté par moteurs. **Télémétrie laser** signifie mesure de distance par laser.

**Lire une fiche commerciale.** Quand un fabricant annonce qu'un équipement « détecte un véhicule à 15 kilomètres », demandez ce qu'il entend par détecter. L'usage distingue trois niveaux : **détecter** qu'il y a quelque chose, **reconnaître** la catégorie d'objet, **identifier** le modèle précis. Chaque niveau exige plusieurs fois plus de points sur la cible que le précédent. La même caméra détecte donc à quinze kilomètres, reconnaît à cinq et identifie à deux ou trois. Les trois chiffres sont exacts, et un seul figure en gros caractères.

### À quoi cela sert

Le mot domine dans la défense, l'aéronautique et l'observation de la Terre. Vous le croiserez aussi dans le contrôle industriel, la vision des véhicules, la surveillance d'infrastructures et l'instrumentation scientifique.

Une chaîne optronique permet de voir loin, de voir dans l'obscurité et parfois à travers la brume. Elle mesure aussi sans contact : elle détecte un écart de température sur un moteur ou distingue deux matériaux que l'œil confond.

### Ce qui bloque encore

Trois choses, dans cet ordre. **Le coût de l'optique**, qui croît fortement avec le diamètre et la qualité de surface — et non le coût du détecteur, qui a beaucoup baissé. **Le refroidissement**, quand la bande l'exige : il ajoute masse, consommation, bruit mécanique et une durée de vie limitée. Et **la disponibilité de certains matériaux de détection**, dont la chaîne est étroite.

### Conséquences et dépendances

**Ce que cela implique.** L'optronique est une filière **où l'assemblage vaut davantage que le composant**. Deux équipements à détecteur identique peuvent avoir des performances opérationnelles très différentes selon l'optique, la stabilisation et le traitement. C'est pourquoi les comparaisons par caractéristique de détecteur sont peu informatives.

**Sûreté et sécurité.** Un système optronique est un capteur : il peut être ébloui, saturé ou trompé par l'environnement, sans que rien ne distingue une saturation d'une absence de cible. Ce volume traite ces phénomènes au niveau du principe et de leurs conséquences systémiques, sans élément de mise en œuvre.

**De quoi ça dépend.** Six métiers doivent se rencontrer : l'optique de précision, les matériaux de détection, la microélectronique de lecture, le calcul embarqué, la mécanique de stabilisation et l'alimentation en énergie. Un pays ou une entreprise qui en maîtrise cinq achète le sixième, et en dépend.

### À ne pas confondre avec

**La vision par ordinateur**, qui est un traitement et non une chaîne de capture. **Le radar**, qui exploite des longueurs d'onde bien plus grandes et n'a ni les mêmes performances ni les mêmes limites. **La « caméra »**, qui désigne le plus souvent le seul étage de capture visible.

### Où en est-on à la fin de 2026

La filière est mature, et ce sont ses usages qui changent. La caméra embarquée est devenue un sujet de sécurité nationale : plusieurs armées, dont celles des États-Unis, du Royaume-Uni et de la Norvège, ont pris des mesures face aux caméras des voitures chinoises connectées.[^f05-voitures] Le capteur n'a rien d'exceptionnel. C'est la combinaison d'une image de bonne qualité, d'une position précise et d'une liaison permanente vers un serveur étranger qui transforme un équipement de confort en instrument de collecte.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Filière mature, tirée par l'observation, l'autonomie et la défense. Les caméras embarquées dans des objets connectés deviennent un sujet de sécurité à part entière.
>
> 🔄 **À revoir si** un procédé de fabrication d'optiques de grande dimension à coût significativement réduit atteint la production série.

**Renvois** — Couche : Percevoir · Courant : optronique (ch. 35) · Convergences : autonomie mobile (39), robotique généraliste (36).

---

## ◆◆◆ Les bandes infrarouges — *NIR, SWIR, MWIR, LWIR*

*Couche : Percevoir · Nature : capacité*

> **En clair.** L'infrarouge est une lumière que notre œil ne voit pas. On la découpe en plusieurs « bandes », comme des couleurs. Certaines montrent les objets éclairés, d'autres montrent directement leur chaleur, même dans le noir complet.

![Façade d'immeuble vue par une caméra thermique : le bâtiment ancien, au fond, apparaît en jaune et en rouge, le bâtiment isolé reste bleu.](../../../../assets/frontieres-technologiques-vol-2-05-thermographie.webp){ width="330" }

*Un immeuble bien isolé, au premier plan, et un immeuble ancien, au fond, vus en infrarouge. La caméra ne reçoit aucune lumière visible : elle mesure la chaleur qui s'échappe des murs. Crédit : Passivhaus Institut, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Passivhaus_thermogram_gedaemmt_ungedaemmt.png), CC BY-SA 3.0.*

### Deux manières de voir

Regardez un morceau de charbon. En plein jour, vous le voyez parce que le soleil l'éclaire et qu'il renvoie une partie de cette lumière. C'est la vision **par réflexion**. Chauffez-le : il devient rouge et se voit dans l'obscurité. Il **émet** alors sa propre lumière.

Or tous les objets émettent de la lumière à cause de leur température, même un glaçon. Simplement, cette lumière est invisible tant que l'objet n'est pas très chaud. Une caméra sensible à cet infrarouge n'a donc besoin d'aucun éclairage. Elle voit la chaleur des choses.

**Trouver la bonne bande avec une division.** Une loi de physique simple relie la température d'un corps à la longueur d'onde où il rayonne le plus : on divise 2 900 par la température en kelvins, et l'on obtient des micromètres. Pour un corps humain, vers 300 kelvins, cela donne un peu moins de dix micromètres : c'est le LWIR. Pour une pièce de moteur à 600 °C, soit environ 870 kelvins, cela donne un peu plus de trois micromètres : c'est le MWIR. Pour la surface du Soleil, à 5 800 kelvins, on trouve un demi-micromètre, en plein dans le visible. Votre œil est adapté à la lampe qui l'éclaire.

### Le tableau à retenir

| Bande | Domaine approximatif | Ce qu'on voit | Particularité |
|---|---|---|---|
| Visible | 0,4 – 0,7 µm | scène éclairée | proche de la perception humaine |
| NIR | 0,7 – 1 µm | scène faiblement éclairée | détecteurs silicium, peu coûteux |
| SWIR | 1 – 2,5 µm | réflexion, avec meilleure pénétration de brume | discrimination de matériaux, lecture à travers certains matériaux |
| MWIR | 3 – 5 µm | émission de corps chauds | fort contraste thermique, détecteurs souvent refroidis |
| LWIR | 8 – 14 µm | émission de corps à température ambiante | vision nocturne sans éclairage, détecteurs non refroidis possibles |

### Les quatre bandes en langage courant

**Le proche infrarouge (NIR)** se comporte presque comme la lumière visible. Les capteurs ordinaires en silicium le perçoivent. Les caméras de surveillance l'utilisent la nuit avec des lampes invisibles pour nous, et la végétation y brille fortement, ce qui permet de juger sa santé.

**L'infrarouge à ondes courtes (SWIR)** montre encore des objets éclairés, mais autrement. L'eau y paraît noire, certaines peintures deviennent transparentes et la brume légère gêne moins. Les capteurs en silicium n'y voient rien ; il faut un matériau plus coûteux.

**L'infrarouge moyen (MWIR)** montre surtout ce qui est très chaud : un moteur, une flamme, un réacteur. Il offre de belles images à longue distance, le plus souvent avec un détecteur refroidi.

**L'infrarouge lointain (LWIR)** montre les objets à température ordinaire : un corps, un mur, un animal. C'est la bande des caméras thermiques de pompier et de chauffagiste.

**L'atmosphère n'est pas transparente partout.** Certaines longueurs d'onde sont fortement absorbées par la vapeur d'eau et le dioxyde de carbone. Les bandes utilisées correspondent aux **fenêtres** où l'absorption est faible — ce n'est pas un choix technique mais une contrainte physique, et elle explique les intervalles du tableau ci-dessus.

**Trois exemples pour fixer les idées.** Un inspecteur cherche une fuite de chaleur dans une façade : il utilise une caméra LWIR, la nuit de préférence, quand le soleil ne fausse plus la mesure. Un centre de tri veut séparer deux plastiques transparents : il éclaire en SWIR, où ils n'absorbent pas la même lumière. Un pompier cherche une personne dans la fumée : il prend du LWIR, dont la longueur d'onde est bien plus grande que les particules de suie.

**Le piège du verre.** Une caméra thermique braquée sur une fenêtre ne montre pas la pièce située derrière. Elle montre la température de la vitre, et le reflet de l'opérateur. Beaucoup de scènes de fiction ignorent ce détail, et quelques cahiers des charges aussi.

### À quoi cela sert

Vous rencontrerez ces sigles en vision nocturne, en thermographie de bâtiment, en maintenance prédictive et en sécurité incendie. L'agriculture, le tri industriel, l'observation spatiale et la médecine les emploient également, chacun avec sa bande de prédilection.

On voit sans éclairage, on repère un échauffement anormal avant qu'il ne soit visible, on distingue des matériaux d'apparence identique et l'on voit en partie à travers la brume ou la fumée, selon la bande choisie.

### Ce qui bloque encore

**Le refroidissement**, pour les bandes moyennes : atteindre une sensibilité utile suppose souvent de descendre le détecteur à très basse température, ce qui ajoute un cryogénérateur — masse, consommation, bruit, durée de vie de quelques milliers d'heures. **La résolution**, bornée par le rapport entre longueur d'onde et diamètre d'optique : à ouverture égale, plus la longueur d'onde est grande, plus le détail accessible est grossier. Et **le coût des matériaux de détection** hors silicium.

### Conséquences et dépendances

**Ce que cela implique.** Un système de perception sérieux **combine plusieurs bandes**, parce qu'aucune n'est bonne partout. Et une performance annoncée n'a de sens qu'accompagnée de la bande : « voit dans le noir » peut désigner un dispositif à quelques centaines d'euros ou à plusieurs dizaines de milliers.

**De quoi ça dépend.** Chaque bande a son semi-conducteur et ses optiques. Le verre ordinaire devient opaque au-delà de quelques micromètres : les objectifs thermiques sont taillés dans du germanium ou des verres spéciaux, ce qui explique une bonne part de leur prix. Certaines applications ajoutent la cryogénie.

### À ne pas confondre avec

**La vision nocturne par intensification**, qui amplifie la lumière résiduelle et exige donc qu'il en reste — voir l'entrée dédiée. **Le thermique et l'infrarouge en général** : tout thermique est infrarouge, tout infrarouge n'est pas thermique.

**Termes voisins.** *Imagerie thermique* désigne l'usage des bandes d'émission. *Bolométrie* désigne une technologie de détection, pas une bande.

### Où en est-on à la fin de 2026

Le SWIR reste la bande la plus surveillée, parce que son prix est anormalement élevé. Il faut aujourd'hui un semi-conducteur particulier, assemblé pièce par pièce sur un circuit de lecture. Des laboratoires déposent maintenant des nanocristaux, appelés **points quantiques**, directement sur des plaques de silicium de 300 millimètres. Le centre de recherche belge imec en a présenté une version sans plomb, puis une intégration sur ces grandes plaques, en décrivant l'étape suivante comme une production en petit volume.[^f05-imec] La condition de révision de cette fiche se rapproche donc, sans être remplie : aucune production de masse n'a été annoncée publiquement.

> ⏱ **État au 30/12/2026** — 🏭 déployé, avec des maturités inégales selon les bandes. LWIR non refroidi : diffusion large, y compris grand public. SWIR : encore cher, avec des procédés sur silicium qui sortent du laboratoire. MWIR refroidi : réservé aux hautes performances.
>
> 🔄 **À revoir si** une technologie de détection SWIR compatible avec les procédés silicium standard atteint la production série — cela déplacerait le coût de cette bande d'un ordre de grandeur.

**Renvois** — Couche : Percevoir · Courant : optronique (ch. 35) · Convergences : autonomie mobile (39).

---

## ◆◆ Détecteurs refroidis et non refroidis

*Couche : Percevoir · Nature : composant*

> **En clair.** Il existe deux sortes de puces pour capter la chaleur. L'une doit être maintenue vers −200 °C : elle est très sensible, chère et s'use. L'autre fonctionne à température ambiante : elle est simple, robuste et moins performante.

### Pourquoi refroidir un détecteur de chaleur ?

Essayez de photographier une bougie avec un appareil dont l'intérieur serait lui-même incandescent. Son propre éclat noierait l'image. C'est exactement ce qui arrive à un détecteur infrarouge à température ambiante : il émet le même rayonnement que celui qu'il cherche. En le refroidissant, on éteint sa propre lumière.

### Le détecteur refroidi

Il transforme directement chaque photon en électron. Il est rapide, sensible, et distingue des écarts de quelques millièmes de degré. Pour qu'il fonctionne, on l'enferme dans une petite bouteille isolante, avec un **cryogénérateur** : un réfrigérateur miniature qui comprime et détend un gaz. La température visée est souvent de 77 kelvins, soit −196 °C, celle de l'azote liquide.

Les matériaux sont particuliers. Le **HgCdTe**, alliage de mercure, de cadmium et de tellure, est le plus performant et le plus difficile à produire. L'**InSb**, antimoniure d'indium, est courant dans l'infrarouge moyen.

### Le détecteur non refroidi

Il ne compte pas les photons. Il mesure un échauffement. Chaque pixel est une minuscule membrane suspendue au-dessus de la puce, comme un trampoline. Le rayonnement la réchauffe d'une fraction de degré, sa résistance électrique change, et l'on mesure ce changement. Ce pixel s'appelle un **microbolomètre**.

La membrane met quelques millisecondes à chauffer puis à refroidir. Le détecteur est donc plus lent, et l'image d'un objet rapide devient floue. Mais il n'y a rien à refroidir, aucune pièce qui bouge, et l'ensemble tient dans un téléphone.

### Comment choisir

| | Refroidi | Non refroidi |
|---|---|---|
| Ce qu'il mesure | des photons | un échauffement |
| Sensibilité | quelques millièmes de degré | quelques centièmes de degré |
| Mise en route | plusieurs minutes | quelques secondes |
| Pièce qui s'use | le cryogénérateur, après quelques milliers à dizaines de milliers d'heures | aucune |
| Usage typique | longue distance, cibles rapides, science | bâtiment, secours, conduite de nuit, petits drones |

**Une question à poser avant d'acheter.** Combien de temps faut-il à l'appareil pour être prêt ? Un détecteur refroidi demande plusieurs minutes de mise en froid. Un système qui doit réagir en quelques secondes doit donc rester froid en permanence, ce qui use la machine même lorsqu'elle ne sert à rien. Ce coût n'apparaît dans aucune fiche, et l'exploitant le découvre au premier remplacement.

Cette distinction commande le prix, la masse, la consommation et la durée de vie de tout système d'imagerie thermique — et elle n'apparaît presque jamais dans les descriptions commerciales.

### À quoi cela sert

La distinction figure dans les cahiers des charges de caméras thermiques, de systèmes de surveillance à longue distance, de détection de fuites de gaz et d'instruments scientifiques. Elle est souvent la première ligne qui explique un écart de prix.

Le détecteur refroidi voit loin, sépare de très faibles écarts de température et suit des phénomènes rapides. Le détecteur non refroidi donne une imagerie thermique compacte, silencieuse, sobre et assez bon marché pour équiper un artisan, un drone léger ou un camion de pompiers.

### Ce qui bloque encore

Pour le refroidi, le **cryogénérateur** : c'est une pièce mécanique en mouvement permanent, dont la durée de vie borne celle du système et qui produit vibrations et consommation. Pour le non refroidi, **la sensibilité et la cadence**, qui plafonnent pour des raisons physiques.

### Conséquences et dépendances

**Ce que cela implique.** Le choix se fait sur la durée et non sur la performance maximale. Un détecteur refroidi qui fonctionne en permanence use son cryogénérateur ; s'il tient dix mille heures, une surveillance continue l'épuise en un peu plus d'un an. Un détecteur non refroidi n'a aucune pièce mobile, et on l'oublie pendant des années. Pour une surveillance fixe à quelques centaines de mètres, le moins performant est donc presque toujours le bon.

**De quoi ça dépend.** Les deux familles dépendent des matériaux de détection, de la microfabrication et des circuits de lecture. La première y ajoute une chaîne cryogénique complète, avec ses pièces en mouvement et son entretien.

### À ne pas confondre avec

La distinction **refroidi / non refroidi** n'est pas la distinction **MWIR / LWIR**, bien qu'elles se recoupent largement dans la pratique.

### Où en est-on à la fin de 2026

Le non refroidi continue de gagner du terrain par le bas, avec des pixels plus petits et des optiques plus légères, portées par la demande des drones. Le refroidi se défend par le haut, notamment avec des matériaux qui acceptent de fonctionner à une température moins basse. Quelques dizaines de degrés gagnés suffisent à alléger le cryogénérateur et à prolonger sa vie. L'écart de sensibilité et de rapidité, lui, demeure.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Le non refroidi domine en volume et gagne en résolution ; le refroidi reste nécessaire aux longues portées et devient moins gourmand grâce à des températures de fonctionnement plus hautes.
>
> 🔄 **À revoir si** un détecteur non refroidi atteint une sensibilité et une cadence comparables à celles d'un détecteur refroidi de génération courante.

**Renvois** — Couche : Percevoir · Convergence : autonomie mobile (39).

---

## ◆◆ Imagerie hyperspectrale

*Couche : Percevoir · Nature : capacité*

> **En clair.** Une photographie mesure trois couleurs par point : rouge, vert et bleu. Une image hyperspectrale en mesure des centaines, y compris dans l'invisible. Chaque matière y laisse une sorte de code-barres qui permet de la reconnaître à distance.

![Cube de données : une vue aérienne sur la face avant, et des dizaines de bandes de couleur empilées en profondeur.](../../../../assets/frontieres-technologiques-vol-2-05-cube-hyperspectral.webp){ width="310" }

*Un cube hyperspectral. La face avant est l'image du terrain. La profondeur contient, pour chaque point, sa mesure dans des dizaines de couleurs. Crédit : Dr. Nicholas M. Short, Sr., [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HyperspectralCube.jpg), domaine public.*

### Pourquoi trois couleurs ne suffisent pas

Une feuille en plastique et une feuille d'arbre peuvent avoir exactement le même vert sur une photo. Elles ne sont pourtant pas faites de la même matière. Chaque molécule absorbe certaines longueurs d'onde et en renvoie d'autres. La chlorophylle absorbe le rouge et renvoie fortement le proche infrarouge ; le plastique non. Si l'on mesure la lumière nuance par nuance, on obtient une courbe caractéristique, la **signature spectrale**.

Votre œil et votre appareil photo résument cette courbe en trois nombres. Ils perdent presque toute l'information.

### Comment on la capte

La lumière entre par une fente, puis traverse un **prisme** ou un **réseau** (une surface finement striée) qui l'étale comme un arc-en-ciel. Le détecteur mesure chaque nuance séparément. L'appareil balaie la scène ligne par ligne, souvent parce qu'il est porté par un avion, un satellite ou placé au-dessus d'un tapis roulant.

Le résultat s'appelle un **cube de données**. Imaginez une pile de deux cents photographies de la même scène, chacune prise à travers un filtre différent. En perçant la pile en un point, on lit la signature de ce point.

On parle d'imagerie **multispectrale** quand il y a une dizaine de bandes, larges et choisies d'avance, et **hyperspectrale** quand il y en a des centaines, étroites et contiguës. La première répond à une question connue. La seconde permet d'en poser de nouvelles après coup.

### De la courbe à la matière

On compare la signature à une bibliothèque de courbes connues. En pratique, un pixel de satellite couvre souvent plusieurs matières à la fois, par exemple de l'herbe, de la terre et une ombre. Il faut alors retrouver les proportions du mélange, ce que l'on nomme le **démixage**.

**Pourquoi une bibliothèque ne voyage pas.** La signature d'une feuille de vigne dépend de sa variété, de son âge, de l'heure, de l'humidité et du sol visible entre les rangs. Une bibliothèque constituée en Bourgogne se trompe en Andalousie. Le client croit acheter une caméra, alors que l'essentiel de sa dépense ira dans des campagnes de mesure répétées, chez lui, saison après saison.

**Le poids d'un cube.** Prenons une image modeste d'un million de points, mesurée dans 200 bandes, avec deux octets par mesure. Elle pèse 400 mégaoctets, contre quelques mégaoctets pour une photographie. Un satellite qui en produit une par seconde sature sa liaison vers le sol en quelques minutes. C'est pourquoi le traitement se rapproche du capteur : on n'envoie plus le cube, on envoie la réponse à la question posée.

### À quoi cela sert

L'observation spatiale et la minéralogie l'emploient depuis longtemps. Elle progresse dans le tri des déchets, le contrôle alimentaire, l'agriculture de précision, la surveillance environnementale et certaines recherches médicales.

Elle identifie un matériau, un degré de maturité, un taux d'humidité ou une contamination, là où une photographie ordinaire ne montrerait qu'une légère différence de teinte.

### Ce qui bloque encore

**Le compromis fondamental** : mesurer beaucoup de bandes signifie moins de photons par bande, donc soit un temps de pose plus long, soit une résolution spatiale plus grossière, soit une optique plus grande. On ne peut pas maximiser résolution spatiale, résolution spectrale et cadence. S'y ajoutent le **volume de données** produit et le fait que **l'exploitation exige des bibliothèques de référence** propres à chaque application.

### Conséquences et dépendances

**Ce que cela implique.** L'hyperspectral est une technologie où **la donnée brute vaut peu et le modèle d'interprétation vaut beaucoup**. C'est ce qui rend son déploiement sectoriel plutôt que général.

**De quoi ça dépend.** Il faut une optique capable de séparer finement les couleurs, un détecteur à faible bruit, une capacité de calcul adaptée au volume produit et surtout des bibliothèques de signatures mesurées sur le terrain.

### À ne pas confondre avec

**Le multispectral**, qui mesure quelques bandes choisies plutôt que des centaines contiguës. La différence n'est pas de degré : le multispectral cible des signatures connues, l'hyperspectral permet d'en découvrir.

### Où en est-on à la fin de 2026

L'effort porte aujourd'hui sur deux fronts : des capteurs plus compacts, où des filtres gravés directement sur chaque pixel remplacent le réseau optique, et des modèles d'apprentissage entraînés sur de grandes archives satellitaires, qui réduisent le nombre d'échantillons à étiqueter. La difficulté des bibliothèques locales n'a pas disparu pour autant. Elle est devenue une difficulté de validation : il faut vérifier que le modèle général vaut aussi pour votre champ.

> ⏱ **État au 30/12/2026** — 🔬 émergent en diffusion. Mature en observation spatiale et en tri industriel ; en croissance en agriculture ; coût encore élevé pour les usages embarqués.
>
> 🔄 **À revoir si** des capteurs hyperspectraux compacts atteignent un coût compatible avec une intégration sur plateformes mobiles de masse.

**Renvois** — Couche : Percevoir · Convergence : intelligence distribuée (38).

---

## ◆◆ Imagerie computationnelle

*Couche : Percevoir, Calculer · Nature : capacité*

> **En clair.** Au lieu de demander à l'objectif de former une belle image, on lui demande de capter des informations brutes, et l'on charge un programme de fabriquer l'image ensuite.

### L'exemple que vous avez dans la poche

Il prend une dizaine de photographies très brèves, les aligne pour compenser le tremblement de la main, écarte les zones qui ont bougé, moyenne le reste pour réduire le bruit, puis ajuste les couleurs. L'image affichée n'a donc existé à aucun instant. Elle est pourtant plus fidèle à la scène que chacune des dix prises. Voilà un bon usage de la reconstruction : elle combine des mesures réelles.

L'objectif d'un téléphone est plus petit qu'un ongle. Selon l'optique classique, ses photos de nuit devraient être inutilisables. Le calcul a compensé ce que la taille interdisait.

### Le principe général

Dans un appareil classique, l'optique fait tout le travail, et le capteur enregistre le résultat. Ici, les deux sont conçus ensemble. On accepte que l'optique fournisse une image incomplète, floue ou codée, pourvu que l'on sache mathématiquement comment elle a été déformée. Le programme inverse cette déformation.

Voici quatre formes courantes :

- **la fusion d'images** combine plusieurs prises pour réduire le bruit ou pour conserver à la fois les détails du ciel et ceux de l'ombre ;
- **la profondeur calculée** compare deux points de vue légèrement différents pour estimer les distances et flouter l'arrière-plan d'un portrait ;
- **l'ouverture codée** place devant le capteur un masque percé de trous selon un motif précis, ce qui permet de se passer d'une lentille épaisse ;
- **la tomographie** reconstruit un volume à partir de vues prises sous tous les angles. Le scanner médical fonctionne ainsi depuis les années 1970. C'est le plus ancien succès du domaine.

**Pourquoi on en parle.** Parce qu'elle déplace une partie du coût de l'optique vers le calcul — ce qui, dans un monde où le calcul est bon marché et l'optique chère, change les architectures possibles.

### Mesurer, déduire, inventer

Un autre procédé agrandit un visage flou en ajoutant des détails vraisemblables, appris sur d'autres visages. Le résultat est net, et il ne représente personne. Entre les deux, la frontière n'est pas visible à l'écran. Un service qui utilise des images comme preuve doit donc conserver le fichier d'origine, noter chaque traitement et refuser toute amélioration qui ajoute de l'information.

### À quoi cela sert

Vous l'utilisez chaque jour : le mode nuit d'un téléphone en est un exemple. Elle est aussi employée en microscopie, en imagerie médicale, en observation spatiale et dans les capteurs très compacts.

Elle réduit l'encombrement de l'optique, dépasse certaines limites de profondeur de champ ou de contraste et reconstitue une information de distance à partir de plusieurs prises de vue.

### Ce qui bloque encore

**La reconstruction est une inférence.** Ce qui est produit dépend d'hypothèses sur la scène ; quand ces hypothèses ne tiennent pas, l'algorithme produit une image plausible et fausse, sans le signaler. S'y ajoute le coût en calcul, qui déplace la contrainte vers l'énergie du dispositif.

### Conséquences et dépendances

**Ce que cela implique.** **La distinction entre mesure et inférence devient opérationnelle.** Dans une chaîne computationnelle, une partie de ce que vous voyez a été acquise et une partie a été reconstruite. Pour un usage esthétique, la distinction importe peu ; pour une mesure, une preuve ou une décision automatique, elle est décisive.

**De quoi ça dépend.** Elle suppose une connaissance fine de l'optique utilisée, une puissance de calcul proche du capteur et, de plus en plus, des modèles entraînés sur un grand nombre d'images.

### À ne pas confondre avec

**Le post-traitement d'image**, qui améliore une image déjà formée. Ici, l'optique elle-même est conçue pour ne pas former d'image.

### Où en est-on à la fin de 2026

Les outils de traçabilité avancent plus vite que les obligations. Le standard ouvert C2PA permet de joindre à un fichier la liste signée des opérations qu'il a subies, de la prise de vue à la retouche.[^f05-c2pa] Il répond à la question « d'où vient ce fichier ? ». Il ne dit pas si un détail a été mesuré ou reconstruit à l'intérieur même de l'appareil, et cette seconde question reste ouverte.

> ⏱ **État au 30/12/2026** — 🏭 déployé en photographie grand public, 🔬 émergent en instrumentation.
>
> 🔄 **À revoir si** une exigence réglementaire ou probatoire impose de distinguer, dans une image, ce qui est mesuré de ce qui est reconstruit.

**Renvois** — Couche : Percevoir, Calculer · Convergence : intelligence distribuée (38).

---

## ◆ Intensification d'image

*Couche : Percevoir · Nature : composant*

> **En clair.** Un intensificateur capte la très faible lumière de la lune ou des étoiles et la multiplie des dizaines de milliers de fois. Il ne crée pas de lumière et ne voit pas la chaleur.

![Un œil devant une lunette de vision nocturne, dans une lumière verte.](../../../../assets/frontieres-technologiques-vol-2-05-vision-nocturne.webp){ width="616" }

*Des jumelles de vision nocturne éclairent l'œil de l'utilisateur en vert, couleur de l'écran interne. Crédit : PEO Soldier, armée des États-Unis, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PEO_ANAVS-6_NVG.jpg), domaine public.*

### Comment ça fonctionne

La scène se forme sur une plaque sensible qui transforme chaque photon en électron. Cet électron est accéléré par une haute tension vers une galette percée de millions de canaux microscopiques. En rebondissant dans un canal, il arrache d'autres électrons, qui en arrachent d'autres. Un seul en donne des milliers. Ils frappent enfin un petit écran phosphorescent, vert dans les modèles anciens, blanc dans les récents, et l'œil voit l'image.

Tout se passe dans un tube de quelques centimètres, sans ordinateur et sans délai perceptible. C'est ce qui explique la longévité de cette technique des années 1960 : pour conduire ou piloter, l'absence de retard compte beaucoup.

On parle de **générations** pour situer les tubes. La troisième, dont la plaque sensible est en arséniure de gallium, est celle des équipements militaires actuels. Leur exportation est contrôlée.

### À quoi cela sert

Ces tubes équipent les jumelles de vision nocturne des armées, de la police et des équipages d'hélicoptères de secours. Les naturalistes s'en servent pour observer les animaux, et certains astronomes amateurs pour voir des galaxies à l'oculaire.

Elle donne une vision naturelle, immédiate et très détaillée d'une scène éclairée par la Lune ou les étoiles, avec un appareil léger et une consommation minime. On y lit un panneau ou une expression, ce qu'une image thermique ne montre pas.

### Deux « visions nocturnes » à ne pas confondre

Posez la question de l'usage. Pour marcher, conduire ou reconnaître un visage, l'intensification l'emporte, parce qu'elle montre les textures et les inscriptions. Pour trouver une personne cachée dans un champ, le thermique l'emporte, parce qu'un corps chaud y brille comme une lampe. Les équipements les plus complets superposent les deux images.

### Ce qui bloque encore

**Il faut qu'il reste de la lumière.** Un intensificateur ne crée rien : il amplifie des photons existants. Dans l'obscurité totale, il ne voit rien — contrairement à un imageur thermique.

### À ne pas confondre avec

**L'imagerie thermique.** C'est la confusion la plus fréquente du chapitre : les deux sont appelés « vision nocturne » et reposent sur des principes opposés. L'un amplifie la lumière réfléchie, l'autre capte l'émission propre des objets. L'un est aveuglé par une source vive, l'autre non ; l'un ne voit rien sans lumière, l'autre voit un corps chaud dans le noir absolu.

### Où en est-on à la fin de 2026

Les capteurs numériques très sensibles réduisent l'écart et offrent ce que le tube ne sait pas faire : enregistrer, transmettre, superposer une carte. Ils introduisent en échange un léger retard d'affichage et une consommation continue. Pour une personne en mouvement, ce retard de quelques dizaines de millisecondes suffit à provoquer une gêne, et il explique la longévité d'une technique que l'on annonce dépassée depuis vingt ans.

> ⏱ **État au 30/12/2026** — 🏭 déployé, technologie mature. Progressivement concurrencée par les capteurs à très faible bruit en bandes visible et proche infrarouge.
>
> 🔄 **À revoir si** des capteurs numériques à faible bruit atteignent des performances équivalentes à un coût et une consommation comparables.

**Renvois** — Couche : percevoir.

[^f05-voitures]: Spécial Défense, [les voitures chinoises et leurs caméras embarquées](https://specialdefense.over-blog.com/2026/11/les-voitures-chinoises-peuvent-elles-servir-d-outils-d-espionnage-grace-a-leurs-cameras-embarquees-plusieurs-armees-dont-celles-des-etats-unis-du-royaume-uni-d-israel-et-de-la-norvege-ont-pris-des-mesures-de-protection.html), novembre 2026.
[^f05-imec]: iConnect007, [le capteur SWIR sans plomb d'imec](https://iconnect007.com/article/143528/imec-partners-unveil-swir-sensor-with-leadfree-quantum-dot-photodiodes/143525/smt), décembre 2024 ; eeNews Europe, [l'intégration sur plaques de 300 mm](https://www.eenewseurope.com/en/imec-advances-300mm-quantum-dot-swir-integration).
[^f05-c2pa]: Coalition for Content Provenance and Authenticity, [présentation du standard C2PA](https://c2pa.org/).

---
