---
title: 'Chapitre 5 — Voir : optronique et bandes spectrales'
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute à la carte de couche.** La carte a posé la contrainte générale — aucune mesure sans bruit, sans résolution finie, sans conditions d'observation. Ce chapitre traite de ce qui se voit par **rayonnement électromagnétique dans les bandes optiques**, c'est-à-dire de la manière dont on obtient une image sans contact.
>
> **Six entrées.** Deux définissent le domaine, trois traitent des manières de le pousser, une est là pour éviter une confusion très répandue.

---

## ◆◆◆ Optronique — *electro-optics, EO/IR*

**Niveau** — catégorie industrielle · **Couche** — percevoir

**En une phrase.** L'optronique désigne la filière des systèmes qui produisent une information exploitable à partir de rayonnement optique — du détecteur élémentaire jusqu'à l'équipement complet.

**Pourquoi on en parle.** C'est le vocabulaire dominant de la perception à distance dans l'industrie, l'aéronautique, le spatial et la défense. Vous l'entendrez plus souvent que « caméra » ou « capteur d'image », et il désigne quelque chose de plus large.

**Comment ça fonctionne.** Une chaîne optronique comporte quatre étages : une **optique** qui collecte le rayonnement et le concentre ; un **détecteur** qui le convertit en signal électrique ; une **électronique de proximité** qui amplifie, numérise et corrige ; et un **traitement** qui produit l'information utile. La performance d'ensemble est bornée par le maillon le plus faible, et rarement par le détecteur — c'est le contresens le plus fréquent du domaine.

À cela s'ajoutent, dans les équipements complets, une **stabilisation** — sans laquelle une optique à fort grossissement est inutilisable sur un porteur mobile — et parfois un **refroidissement**.

**Où vous rencontrerez le terme.** Le mot domine dans la défense, l'aéronautique et l'observation de la Terre. Vous le croiserez aussi dans le contrôle industriel, la vision des véhicules, la surveillance d'infrastructures et l'instrumentation scientifique.

**Ce que ça permet.** Une chaîne optronique permet de voir loin, de voir dans l'obscurité et parfois à travers la brume. Elle mesure aussi sans contact : elle détecte un écart de température sur un moteur ou distingue deux matériaux que l'œil confond.

**Ce qui bloque.** Trois choses, dans cet ordre. **Le coût de l'optique**, qui croît fortement avec le diamètre et la qualité de surface — et non le coût du détecteur, qui a beaucoup baissé. **Le refroidissement**, quand la bande l'exige : il ajoute masse, consommation, bruit mécanique et une durée de vie limitée. Et **la disponibilité de certains matériaux de détection**, dont la chaîne est étroite.

**De quoi ça dépend.** Six métiers doivent se rencontrer : l'optique de précision, les matériaux de détection, la microélectronique de lecture, le calcul embarqué, la mécanique de stabilisation et l'alimentation en énergie. Un pays ou une entreprise qui en maîtrise cinq achète le sixième, et en dépend.

**Ce que cela implique.** L'optronique est une filière **où l'assemblage vaut davantage que le composant**. Deux équipements à détecteur identique peuvent avoir des performances opérationnelles très différentes selon l'optique, la stabilisation et le traitement. C'est pourquoi les comparaisons par caractéristique de détecteur sont peu informatives.

**Sûreté et sécurité.** Un système optronique est un capteur : il peut être ébloui, saturé ou trompé par l'environnement, sans que rien ne distingue une saturation d'une absence de cible. Ce volume traite ces phénomènes au niveau du principe et de leurs conséquences systémiques, sans élément de mise en œuvre.

**Une limite que l'on calcule de tête.** La finesse de détail dépend du rapport entre la longueur d'onde et le diamètre de l'objectif. Avec une optique de dix centimètres, en lumière visible, on sépare au mieux deux points distants d'environ sept centimètres à dix kilomètres. Dans l'infrarouge thermique, à dix micromètres de longueur d'onde, la même optique ne sépare plus que des points distants de plus d'un mètre. Aucun détecteur, aucun logiciel ne peut faire apparaître un détail que l'optique n'a pas laissé passer. Il peut seulement en inventer un.

**Lire une fiche commerciale.** Quand un fabricant annonce qu'un équipement « détecte un véhicule à 15 kilomètres », demandez ce qu'il entend par détecter. L'usage distingue trois niveaux : **détecter** qu'il y a quelque chose, **reconnaître** la catégorie d'objet, **identifier** le modèle précis. Chaque niveau exige plusieurs fois plus de points sur la cible que le précédent. La même caméra détecte donc à quinze kilomètres, reconnaît à cinq et identifie à deux ou trois. Les trois chiffres sont exacts, et un seul figure en gros caractères.

**À ne pas confondre avec.** **La vision par ordinateur**, qui est un traitement et non une chaîne de capture. **Le radar**, qui exploite des longueurs d'onde bien plus grandes et n'a ni les mêmes performances ni les mêmes limites. **La « caméra »**, qui désigne le plus souvent le seul étage de capture visible.

**Termes voisins.** *Electro-optics* et *EO/IR* dans l'usage anglophone — les trois termes sont interchangeables. *Imagerie* désigne le résultat, pas la filière.

**Où en est-on à la fin de 2026.** La filière est mature, et ce sont ses usages qui changent. La caméra embarquée est devenue un sujet de sécurité nationale : plusieurs armées, dont celles des États-Unis, du Royaume-Uni et de la Norvège, ont pris des mesures face aux caméras des voitures chinoises connectées.[^f05-voitures] Le capteur n'a rien d'exceptionnel. C'est la combinaison d'une image de bonne qualité, d'une position précise et d'une liaison permanente vers un serveur étranger qui transforme un équipement de confort en instrument de collecte.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Filière mature, tirée par l'observation, l'autonomie et la défense. Les caméras embarquées dans des objets connectés deviennent un sujet de sécurité à part entière.
>
> 🔄 **À revoir si** un procédé de fabrication d'optiques de grande dimension à coût significativement réduit atteint la production série.

**Renvois** — Couche : percevoir · Courant : optronique (ch. 35) · Convergences : autonomie mobile (39), robotique généraliste (36).

---

## ◆◆◆ Les bandes infrarouges — *NIR, SWIR, MWIR, LWIR*

**Niveau** — capacité · **Couche** — percevoir

**En une phrase.** Selon la longueur d'onde observée, on ne voit pas la même chose : dans certaines bandes on voit ce qui est éclairé, dans d'autres on voit ce qui est chaud.

**Pourquoi on en parle.** C'est la distinction la plus utile de toute la couche, et la plus mal maîtrisée. Elle explique pourquoi il existe plusieurs familles de capteurs qui semblent faire la même chose, pourquoi leurs prix diffèrent d'un facteur cent, et pourquoi aucune ne remplace les autres.

**Comment ça fonctionne.** Tout corps émet un rayonnement du seul fait de sa température, et **plus il est chaud, plus ce rayonnement se déplace vers les courtes longueurs d'onde**. Un corps à température ambiante émet principalement autour de dix micromètres ; un moteur chaud dans l'infrarouge moyen ; le soleil dans le visible.

Il en découle deux manières de voir, radicalement différentes :

**Voir par réflexion** — une source éclaire la scène, les objets renvoient une partie du rayonnement. C'est le cas du visible, du proche infrarouge et du SWIR. Sans source, pas d'image.

**Voir par émission** — le capteur capte ce que les objets émettent eux-mêmes. C'est le cas du MWIR et du LWIR. **Aucun éclairage n'est nécessaire.**

| Bande | Domaine approximatif | Ce qu'on voit | Particularité |
|---|---|---|---|
| Visible | 0,4 – 0,7 µm | scène éclairée | proche de la perception humaine |
| NIR | 0,7 – 1 µm | scène faiblement éclairée | détecteurs silicium, peu coûteux |
| SWIR | 1 – 2,5 µm | réflexion, avec meilleure pénétration de brume | discrimination de matériaux, lecture à travers certains matériaux |
| MWIR | 3 – 5 µm | émission de corps chauds | fort contraste thermique, détecteurs souvent refroidis |
| LWIR | 8 – 14 µm | émission de corps à température ambiante | vision nocturne sans éclairage, détecteurs non refroidis possibles |

**L'atmosphère n'est pas transparente partout.** Certaines longueurs d'onde sont fortement absorbées par la vapeur d'eau et le dioxyde de carbone. Les bandes utilisées correspondent aux **fenêtres** où l'absorption est faible — ce n'est pas un choix technique mais une contrainte physique, et elle explique les intervalles du tableau ci-dessus.

**Où vous rencontrerez le terme.** Vous rencontrerez ces sigles en vision nocturne, en thermographie de bâtiment, en maintenance prédictive et en sécurité incendie. L'agriculture, le tri industriel, l'observation spatiale et la médecine les emploient également, chacun avec sa bande de prédilection.

**Ce que ça permet.** On voit sans éclairage, on repère un échauffement anormal avant qu'il ne soit visible, on distingue des matériaux d'apparence identique et l'on voit en partie à travers la brume ou la fumée, selon la bande choisie.

**Ce qui bloque.** **Le refroidissement**, pour les bandes moyennes : atteindre une sensibilité utile suppose souvent de descendre le détecteur à très basse température, ce qui ajoute un cryogénérateur — masse, consommation, bruit, durée de vie de quelques milliers d'heures. **La résolution**, bornée par le rapport entre longueur d'onde et diamètre d'optique : à ouverture égale, plus la longueur d'onde est grande, plus le détail accessible est grossier. Et **le coût des matériaux de détection** hors silicium.

**De quoi ça dépend.** Chaque bande a son semi-conducteur et ses optiques. Le verre ordinaire devient opaque au-delà de quelques micromètres : les objectifs thermiques sont taillés dans du germanium ou des verres spéciaux, ce qui explique une bonne part de leur prix. Certaines applications ajoutent la cryogénie.

**Ce que cela implique.** Un système de perception sérieux **combine plusieurs bandes**, parce qu'aucune n'est bonne partout. Et une performance annoncée n'a de sens qu'accompagnée de la bande : « voit dans le noir » peut désigner un dispositif à quelques centaines d'euros ou à plusieurs dizaines de milliers.

**Trouver la bonne bande avec une division.** Une loi de physique simple relie la température d'un corps à la longueur d'onde où il rayonne le plus : on divise 2 900 par la température en kelvins, et l'on obtient des micromètres. Pour un corps humain, vers 300 kelvins, cela donne un peu moins de dix micromètres : c'est le LWIR. Pour une pièce de moteur à 600 °C, soit environ 870 kelvins, cela donne un peu plus de trois micromètres : c'est le MWIR. Pour la surface du Soleil, à 5 800 kelvins, on trouve un demi-micromètre, en plein dans le visible. Votre œil est adapté à la lampe qui l'éclaire.

**Trois exemples pour fixer les idées.** Un inspecteur cherche une fuite de chaleur dans une façade : il utilise une caméra LWIR, la nuit de préférence, quand le soleil ne fausse plus la mesure. Un centre de tri veut séparer deux plastiques transparents : il éclaire en SWIR, où ils n'absorbent pas la même lumière. Un pompier cherche une personne dans la fumée : il prend du LWIR, dont la longueur d'onde est bien plus grande que les particules de suie.

**Le piège du verre.** Une caméra thermique braquée sur une fenêtre ne montre pas la pièce située derrière. Elle montre la température de la vitre, et le reflet de l'opérateur. Beaucoup de scènes de fiction ignorent ce détail, et quelques cahiers des charges aussi.

**À ne pas confondre avec.** **La vision nocturne par intensification**, qui amplifie la lumière résiduelle et exige donc qu'il en reste — voir l'entrée dédiée. **Le thermique et l'infrarouge en général** : tout thermique est infrarouge, tout infrarouge n'est pas thermique.

**Termes voisins.** *Imagerie thermique* désigne l'usage des bandes d'émission. *Bolométrie* désigne une technologie de détection, pas une bande.

**Où en est-on à la fin de 2026.** Le SWIR reste la bande la plus surveillée, parce que son prix est anormalement élevé. Il faut aujourd'hui un semi-conducteur particulier, assemblé pièce par pièce sur un circuit de lecture. Des laboratoires déposent maintenant des nanocristaux, appelés **points quantiques**, directement sur des plaques de silicium de 300 millimètres. Le centre de recherche belge imec en a présenté une version sans plomb, puis une intégration sur ces grandes plaques, en décrivant l'étape suivante comme une production en petit volume.[^f05-imec] La condition de révision de cette fiche se rapproche donc, sans être remplie : aucune production de masse n'a été annoncée publiquement.

> ⏱ **État au 30/12/2026** — 🏭 déployé, avec des maturités inégales selon les bandes. LWIR non refroidi : diffusion large, y compris grand public. SWIR : encore cher, avec des procédés sur silicium qui sortent du laboratoire. MWIR refroidi : réservé aux hautes performances.
>
> 🔄 **À revoir si** une technologie de détection SWIR compatible avec les procédés silicium standard atteint la production série — cela déplacerait le coût de cette bande d'un ordre de grandeur.

**Renvois** — Couche : percevoir · Courant : optronique (ch. 35) · Convergences : autonomie mobile (39).

---

## ◆◆ Détecteurs refroidis et non refroidis

**Niveau** — composant · **Couche** — percevoir

**En une phrase.** Deux familles de détecteurs infrarouges, dont l'une exige d'être portée à très basse température pour fonctionner utilement.

**Pourquoi on en parle.** Cette distinction commande le prix, la masse, la consommation et la durée de vie de tout système d'imagerie thermique — et elle n'apparaît presque jamais dans les descriptions commerciales.

**Où vous rencontrerez le terme.** La distinction figure dans les cahiers des charges de caméras thermiques, de systèmes de surveillance à longue distance, de détection de fuites de gaz et d'instruments scientifiques. Elle est souvent la première ligne qui explique un écart de prix.

**Comment ça fonctionne.** Un **détecteur quantique** convertit directement les photons en porteurs de charge. Il est rapide et sensible, mais son propre bruit thermique noierait le signal à température ambiante : il faut le refroidir, souvent autour de 77 kelvins, à l'aide d'un cryogénérateur mécanique.

Un **détecteur thermique**, ou bolomètre, mesure l'échauffement d'une microstructure sous l'effet du rayonnement. Il fonctionne à température ambiante, mais il est plus lent — sa constante de temps se compte en millisecondes — et moins sensible.

**Ce que ça permet.** Le détecteur refroidi voit loin, sépare de très faibles écarts de température et suit des phénomènes rapides. Le détecteur non refroidi donne une imagerie thermique compacte, silencieuse, sobre et assez bon marché pour équiper un artisan, un drone léger ou un camion de pompiers.

**Ce qui bloque.** Pour le refroidi, le **cryogénérateur** : c'est une pièce mécanique en mouvement permanent, dont la durée de vie borne celle du système et qui produit vibrations et consommation. Pour le non refroidi, **la sensibilité et la cadence**, qui plafonnent pour des raisons physiques.

**De quoi ça dépend.** Les deux familles dépendent des matériaux de détection, de la microfabrication et des circuits de lecture. La première y ajoute une chaîne cryogénique complète, avec ses pièces en mouvement et son entretien.

**Ce que cela implique.** Le choix se fait sur la durée et non sur la performance maximale. Un détecteur refroidi qui fonctionne en permanence use son cryogénérateur ; s'il tient dix mille heures, une surveillance continue l'épuise en un peu plus d'un an. Un détecteur non refroidi n'a aucune pièce mobile, et on l'oublie pendant des années. Pour une surveillance fixe à quelques centaines de mètres, le moins performant est donc presque toujours le bon.

**Une question à poser avant d'acheter.** Combien de temps faut-il à l'appareil pour être prêt ? Un détecteur refroidi demande plusieurs minutes de mise en froid. Un système qui doit réagir en quelques secondes doit donc rester froid en permanence, ce qui use la machine même lorsqu'elle ne sert à rien. Ce coût n'apparaît dans aucune fiche, et l'exploitant le découvre au premier remplacement.

**À ne pas confondre avec.** La distinction **refroidi / non refroidi** n'est pas la distinction **MWIR / LWIR**, bien qu'elles se recoupent largement dans la pratique.

**Où en est-on à la fin de 2026.** Le non refroidi continue de gagner du terrain par le bas, avec des pixels plus petits et des optiques plus légères, portées par la demande des drones. Le refroidi se défend par le haut, notamment avec des matériaux qui acceptent de fonctionner à une température moins basse. Quelques dizaines de degrés gagnés suffisent à alléger le cryogénérateur et à prolonger sa vie. L'écart de sensibilité et de rapidité, lui, demeure.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Le non refroidi domine en volume et gagne en résolution ; le refroidi reste nécessaire aux longues portées et devient moins gourmand grâce à des températures de fonctionnement plus hautes.
>
> 🔄 **À revoir si** un détecteur non refroidi atteint une sensibilité et une cadence comparables à celles d'un détecteur refroidi de génération courante.

**Renvois** — Couche : percevoir · Convergence : autonomie mobile (39).

---

## ◆◆ Imagerie hyperspectrale

**Niveau** — capacité · **Couche** — percevoir

**En une phrase.** Mesurer, pour chaque point d'une image, non pas trois couleurs mais des dizaines ou des centaines de bandes spectrales étroites.

**Pourquoi on en parle.** Parce que la signature spectrale d'un matériau permet de l'identifier sans contact — une capacité qui n'a aucun équivalent dans l'imagerie ordinaire.

**Comment ça fonctionne.** Le rayonnement collecté est décomposé — par un réseau, un prisme ou un filtre variable — et chaque bande est mesurée séparément. On obtient un **cube de données** : deux dimensions spatiales, une dimension spectrale. L'identification se fait en comparant la signature mesurée à des bibliothèques de référence.

**Où vous rencontrerez le terme.** L'observation spatiale et la minéralogie l'emploient depuis longtemps. Elle progresse dans le tri des déchets, le contrôle alimentaire, l'agriculture de précision, la surveillance environnementale et certaines recherches médicales.

**Ce que ça permet.** Elle identifie un matériau, un degré de maturité, un taux d'humidité ou une contamination, là où une photographie ordinaire ne montrerait qu'une légère différence de teinte.

**Ce qui bloque.** **Le compromis fondamental** : mesurer beaucoup de bandes signifie moins de photons par bande, donc soit un temps de pose plus long, soit une résolution spatiale plus grossière, soit une optique plus grande. On ne peut pas maximiser résolution spatiale, résolution spectrale et cadence. S'y ajoutent le **volume de données** produit et le fait que **l'exploitation exige des bibliothèques de référence** propres à chaque application.

**De quoi ça dépend.** Il faut une optique capable de séparer finement les couleurs, un détecteur à faible bruit, une capacité de calcul adaptée au volume produit et surtout des bibliothèques de signatures mesurées sur le terrain.

**Ce que cela implique.** L'hyperspectral est une technologie où **la donnée brute vaut peu et le modèle d'interprétation vaut beaucoup**. C'est ce qui rend son déploiement sectoriel plutôt que général.

**Le poids d'un cube.** Prenons une image modeste d'un million de points, mesurée dans 200 bandes, avec deux octets par mesure. Elle pèse 400 mégaoctets, contre quelques mégaoctets pour une photographie. Un satellite qui en produit une par seconde sature sa liaison vers le sol en quelques minutes. C'est pourquoi le traitement se rapproche du capteur : on n'envoie plus le cube, on envoie la réponse à la question posée.

**Pourquoi une bibliothèque ne voyage pas.** La signature d'une feuille de vigne dépend de sa variété, de son âge, de l'heure, de l'humidité et du sol visible entre les rangs. Une bibliothèque constituée en Bourgogne se trompe en Andalousie. Le client croit acheter une caméra, alors que l'essentiel de sa dépense ira dans des campagnes de mesure répétées, chez lui, saison après saison.

**À ne pas confondre avec.** **Le multispectral**, qui mesure quelques bandes choisies plutôt que des centaines contiguës. La différence n'est pas de degré : le multispectral cible des signatures connues, l'hyperspectral permet d'en découvrir.

**Où en est-on à la fin de 2026.** L'effort porte aujourd'hui sur deux fronts : des capteurs plus compacts, où des filtres gravés directement sur chaque pixel remplacent le réseau optique, et des modèles d'apprentissage entraînés sur de grandes archives satellitaires, qui réduisent le nombre d'échantillons à étiqueter. La difficulté des bibliothèques locales n'a pas disparu pour autant. Elle est devenue une difficulté de validation : il faut vérifier que le modèle général vaut aussi pour votre champ.

> ⏱ **État au 30/12/2026** — 🔬 émergent en diffusion. Mature en observation spatiale et en tri industriel ; en croissance en agriculture ; coût encore élevé pour les usages embarqués.
>
> 🔄 **À revoir si** des capteurs hyperspectraux compacts atteignent un coût compatible avec une intégration sur plateformes mobiles de masse.

**Renvois** — Couche : percevoir · Convergence : intelligence distribuée (38).

---

## ◆◆ Imagerie computationnelle

**Niveau** — capacité · **Couche** — percevoir, calculer

**En une phrase.** Concevoir conjointement l'optique et l'algorithme, de sorte que l'image finale soit reconstruite plutôt que directement captée.

**Pourquoi on en parle.** Parce qu'elle déplace une partie du coût de l'optique vers le calcul — ce qui, dans un monde où le calcul est bon marché et l'optique chère, change les architectures possibles.

**Comment ça fonctionne.** Plutôt que de former une image nette sur le détecteur, on capte une mesure volontairement encodée — par une ouverture codée, un masque, plusieurs prises de vue légèrement différentes — puis on reconstruit l'image par calcul. Le capteur ne mesure plus l'image : il mesure de quoi la reconstruire.

**Où vous rencontrerez le terme.** Vous l'utilisez chaque jour : le mode nuit d'un téléphone en est un exemple. Elle est aussi employée en microscopie, en imagerie médicale, en observation spatiale et dans les capteurs très compacts.

**Ce que ça permet.** Elle réduit l'encombrement de l'optique, dépasse certaines limites de profondeur de champ ou de contraste et reconstitue une information de distance à partir de plusieurs prises de vue.

**Ce qui bloque.** **La reconstruction est une inférence.** Ce qui est produit dépend d'hypothèses sur la scène ; quand ces hypothèses ne tiennent pas, l'algorithme produit une image plausible et fausse, sans le signaler. S'y ajoute le coût en calcul, qui déplace la contrainte vers l'énergie du dispositif.

**Ce que cela implique.** **La distinction entre mesure et inférence devient opérationnelle.** Dans une chaîne computationnelle, une partie de ce que vous voyez a été acquise et une partie a été reconstruite. Pour un usage esthétique, la distinction importe peu ; pour une mesure, une preuve ou une décision automatique, elle est décisive.

**De quoi ça dépend.** Elle suppose une connaissance fine de l'optique utilisée, une puissance de calcul proche du capteur et, de plus en plus, des modèles entraînés sur un grand nombre d'images.

**Ce que fait réellement un téléphone la nuit.** Il prend une dizaine de photographies très brèves, les aligne pour compenser le tremblement de la main, écarte les zones qui ont bougé, moyenne le reste pour réduire le bruit, puis ajuste les couleurs. L'image affichée n'a donc existé à aucun instant. Elle est pourtant plus fidèle à la scène que chacune des dix prises. Voilà un bon usage de la reconstruction : elle combine des mesures réelles.

**Où commence l'invention.** Un autre procédé agrandit un visage flou en ajoutant des détails vraisemblables, appris sur d'autres visages. Le résultat est net, et il ne représente personne. Entre les deux, la frontière n'est pas visible à l'écran. Un service qui utilise des images comme preuve doit donc conserver le fichier d'origine, noter chaque traitement et refuser toute amélioration qui ajoute de l'information.

**À ne pas confondre avec.** **Le post-traitement d'image**, qui améliore une image déjà formée. Ici, l'optique elle-même est conçue pour ne pas former d'image.

**Où en est-on à la fin de 2026.** Les outils de traçabilité avancent plus vite que les obligations. Le standard ouvert C2PA permet de joindre à un fichier la liste signée des opérations qu'il a subies, de la prise de vue à la retouche.[^f05-c2pa] Il répond à la question « d'où vient ce fichier ? ». Il ne dit pas si un détail a été mesuré ou reconstruit à l'intérieur même de l'appareil, et cette seconde question reste ouverte.

> ⏱ **État au 30/12/2026** — 🏭 déployé en photographie grand public, 🔬 émergent en instrumentation.
>
> 🔄 **À revoir si** une exigence réglementaire ou probatoire impose de distinguer, dans une image, ce qui est mesuré de ce qui est reconstruit.

**Renvois** — Couche : percevoir, calculer · Convergence : intelligence distribuée (38).

---

## ◆ Intensification d'image

**Niveau** — composant · **Couche** — percevoir

**En une phrase.** Amplifier la lumière résiduelle d'une scène nocturne pour la rendre visible.

**Où vous rencontrerez le terme.** Vision nocturne · sécurité · applications de défense · astronomie amateur.

**Ce que ça permet.** Elle donne une vision naturelle, immédiate et très détaillée d'une scène éclairée par la Lune ou les étoiles, avec un appareil léger et une consommation minime. On y lit un panneau ou une expression, ce qu'une image thermique ne montre pas.

**Ce qui bloque.** **Il faut qu'il reste de la lumière.** Un intensificateur ne crée rien : il amplifie des photons existants. Dans l'obscurité totale, il ne voit rien — contrairement à un imageur thermique.

**Comment choisir entre les deux « visions nocturnes ».** Posez la question de l'usage. Pour marcher, conduire ou reconnaître un visage, l'intensification l'emporte, parce qu'elle montre les textures et les inscriptions. Pour trouver une personne cachée dans un champ, le thermique l'emporte, parce qu'un corps chaud y brille comme une lampe. Les équipements les plus complets superposent les deux images.

**À ne pas confondre avec.** **L'imagerie thermique.** C'est la confusion la plus fréquente du chapitre : les deux sont appelés « vision nocturne » et reposent sur des principes opposés. L'un amplifie la lumière réfléchie, l'autre capte l'émission propre des objets. L'un est aveuglé par une source vive, l'autre non ; l'un ne voit rien sans lumière, l'autre voit un corps chaud dans le noir absolu.

**Où en est-on à la fin de 2026.** Les capteurs numériques très sensibles réduisent l'écart et offrent ce que le tube ne sait pas faire : enregistrer, transmettre, superposer une carte. Ils introduisent en échange un léger retard d'affichage et une consommation continue. Pour une personne en mouvement, ce retard de quelques dizaines de millisecondes suffit à provoquer une gêne, et il explique la longévité d'une technique que l'on annonce dépassée depuis vingt ans.

> ⏱ **État au 30/12/2026** — 🏭 déployé, technologie mature. Progressivement concurrencée par les capteurs à très faible bruit en bandes visible et proche infrarouge.
>
> 🔄 **À revoir si** des capteurs numériques à faible bruit atteignent des performances équivalentes à un coût et une consommation comparables.

**Renvois** — Couche : percevoir.

[^f05-voitures]: Spécial Défense, [les voitures chinoises et leurs caméras embarquées](https://specialdefense.over-blog.com/2026/11/les-voitures-chinoises-peuvent-elles-servir-d-outils-d-espionnage-grace-a-leurs-cameras-embarquees-plusieurs-armees-dont-celles-des-etats-unis-du-royaume-uni-d-israel-et-de-la-norvege-ont-pris-des-mesures-de-protection.html), novembre 2026.
[^f05-imec]: iConnect007, [le capteur SWIR sans plomb d'imec](https://iconnect007.com/article/143528/imec-partners-unveil-swir-sensor-with-leadfree-quantum-dot-photodiodes/143525/smt), décembre 2024 ; eeNews Europe, [l'intégration sur plaques de 300 mm](https://www.eenewseurope.com/en/imec-advances-300mm-quantum-dot-swir-integration).
[^f05-c2pa]: Coalition for Content Provenance and Authenticity, [présentation du standard C2PA](https://c2pa.org/).

---
