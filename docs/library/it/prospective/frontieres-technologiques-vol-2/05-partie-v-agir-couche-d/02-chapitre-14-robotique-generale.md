---
title: Chapitre 14 — Robotique générale
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie V — Agir (couche D)
  - index.md
---

Un robot ne se juge pas à son apparence mais à l'endroit où il travaille. Ce chapitre va donc du plus rangé au moins rangé : d'abord l'usine, où tout est à sa place, puis l'entrepôt, le terrain accidenté, le corps humain et le champ.

Au milieu se trouve la fiche la plus importante, celle de la manipulation. Elle explique pourquoi des machines capables d'un saut périlleux peinent à vider un lave-vaisselle.

---

## ◆◆ Robotique industrielle et cobots

*Couche : Agir · Nature : plateforme*

> **En clair.** Un robot industriel est un bras mécanique qui répète le même geste, jour et nuit, avec une grande précision. Un cobot, ou robot collaboratif, est un bras plus léger et plus lent, conçu pour partager un espace avec des personnes.

C'est **la base installée de référence**, celle à laquelle toute nouvelle promesse robotique se compare — et ses limites expliquent ce que les autres familles tentent de dépasser.

![Bras robotisé orange devant une presse de fonderie.](../../../../assets/frontieres-technologiques-vol-2-14-robot-industriel.webp){ width="330" }

*Un bras industriel dans une fonderie. Il répète le même geste dans la chaleur, derrière une clôture. Crédit : KUKA Roboter GmbH, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Automation_of_foundry_with_robot.jpg), domaine public.*

### De quoi il est fait

Un bras classique compte six articulations, chacune animée par un moteur. Une armoire électrique le commande. Un technicien lui apprend sa trajectoire, soit en écrivant un programme, soit en le guidant point par point avec un boîtier. Il soude, peint, visse, déplace ou découpe selon l'outil fixé à son extrémité.

Un bras articulé répète une trajectoire avec une précision élevée et une répétabilité remarquable. La perception, quand elle existe, sert à confirmer une position attendue plutôt qu'à découvrir une scène. **L'environnement est adapté à la machine**, pas l'inverse : pièces présentées en position connue, éclairage maîtrisé, zone délimitée.

Le **cobot** modifie un paramètre : il est conçu pour opérer sans barrière, avec une limitation de vitesse et de force et une détection de contact. Il échange de la performance contre de la coexistence.

Un cobot ajoute des capteurs d'effort dans ses articulations. S'il heurte quelque chose, il s'arrête. En échange, il porte moins et va moins vite, car une masse rapide reste dangereuse même quand elle sait freiner.

**Le calcul que fait un industriel.** Un bras coûte par exemple 40 000 euros. Le poste complet, avec la pince, le convoyeur, la vision, les protections et la mise au point, en coûte 150 000. S'il remplace un poste occupé par deux équipes, l'investissement se rembourse en deux ans environ. Si le produit change tous les six mois et que chaque changement réclame trois semaines de réglage, il ne se rembourse jamais. Ces chiffres sont indicatifs, mais le raisonnement est exact : le prix du robot est rarement le sujet.

**La sécurité d'un cobot n'est pas dans le cobot.** Un bras doux et lent qui tient un couteau reste dangereux. La norme demande d'évaluer l'application complète : l'outil, la pièce, le geste, la personne. Beaucoup de cobots travaillent ainsi derrière une barrière, parce que ce qu'ils manipulent l'exige.

### À quoi cela sert

L'automobile et l'électronique concentrent l'essentiel des installations. Viennent ensuite l'agroalimentaire, la logistique, les laboratoires d'analyse et le chargement de machines-outils, où le cobot a trouvé sa place chez des entreprises qui n'avaient jamais acheté de robot.

Un bras industriel tient une cadence et une répétabilité hors de portée d'un humain. Il travaille la nuit, garde la même qualité au millième exemplaire et évite aux personnes les gestes pénibles ou dangereux.

### Ce qui bloque encore

**Le coût d'intégration**, qui dépasse souvent celui de la machine : préhenseurs spécifiques, adaptation du poste, programmation, sécurité, formation. C'est pourquoi la robotisation reste économiquement liée à la longueur des séries. S'y ajoute **l'inflexibilité** : changer de produit suppose de reprogrammer et souvent de réoutiller.

Pour le cobot, la limitation de vitesse réduit la cadence, ce qui restreint son domaine de rentabilité.

### Conséquences et dépendances

**Ce que cela implique.** La question pertinente n'est jamais « robot ou humain » mais **à partir de quelle taille de série l'intégration s'amortit**. C'est cette frontière que les familles suivantes cherchent à déplacer.

### À ne pas confondre avec

**La robotique collaborative** au sens d'une machine qui coopère : un cobot partage un espace, il ne collabore pas à une tâche. **L'automatisation** au sens large, qui n'implique pas de machine mobile.

### Où en est-on à la fin de 2026

La Fédération internationale de robotique comptait un peu plus de cinq millions de robots en service dans les usines à la fin de 2025, soit 9 % de plus en un an, et environ 603 000 installations dans l'année.[^f14-ifr] La Chine en a installé 59 %. L'Union européenne a reculé de 11 %, avec 60 500 unités.[^f14-tnw] Un seul chiffre résume donc deux histoires opposées.

La frontière avec l'apprentissage s'estompe. Des fournisseurs équipent des bras ordinaires d'un logiciel qui reconnaît et saisit des objets variés, par exemple pour traiter des retours de commandes ; Teradyne et Sereact disent en avoir déjà livré des centaines à des clients européens.[^f14-teradyne] C'est probablement ainsi, par la mise à niveau de machines éprouvées, que l'IA entre le plus vite dans les ateliers.

> ⏱ **État au 30/12/2026** — 🏭 déployé, filière mature : plus de cinq millions de robots en service fin 2025, dont l'essentiel des nouveaux en Chine. L'apprentissage arrive par le logiciel ajouté à des bras classiques.
>
> 🔄 **À revoir si** le coût d'intégration par poste baisse d'un facteur significatif — ce qui déplacerait le seuil de série rentable.

**Renvois** — Couche : Agir · Convergence : robotique généraliste (36).

---

## ◆◆ Robots mobiles autonomes

*Couche : Agir, Percevoir · Nature : plateforme*

> **En clair.** Ce sont des chariots intelligents. Ils transportent des bacs, du linge ou des repas dans un bâtiment, en choisissant leur chemin et en évitant les gens.

![Petit véhicule jaune et noir sans conducteur qui tire des chariots dans une usine.](../../../../assets/frontieres-technologiques-vol-2-14-robot-mobile.webp){ width="640" }

*Un véhicule guidé tire des chariots dans une usine. Crédit : MakoGomez90, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AGV_con_carro.jpg), CC BY-SA 4.0.*

### Comment ça fonctionne

Deux générations coexistent, et leur confusion est fréquente. Les **véhicules à guidage automatique** suivent une infrastructure physique — bande magnétique, rail, marquage au sol — et s'arrêtent devant un obstacle. Les **robots mobiles autonomes** construisent et utilisent une carte, se localisent dedans et **contournent** un obstacle plutôt que de s'arrêter.

La différence est économique autant que technique : le premier exige d'équiper le bâtiment, le second de cartographier.

La première génération porte le sigle **AGV** (*automated guided vehicle*), la seconde **AMR** (*autonomous mobile robot*). La différence se voit devant une palette oubliée dans une allée. L'AGV attend qu'on la retire. L'AMR passe à côté ou prend une autre allée.

**Pourquoi la flotte est plus difficile que le robot.** Un robot seul évite facilement un obstacle. Cinquante robots dans des allées étroites créent des embouteillages, se bloquent face à face et arrivent tous à la borne de recharge en même temps. Le logiciel qui les coordonne ressemble à une tour de contrôle, et c'est lui qui décide du débit réel de l'entrepôt.

**Deux méthodes pour préparer une commande.** Dans la première, le robot apporte l'étagère à une personne qui ne bouge plus. Dans la seconde, il accompagne la personne dans les allées. La première demande un entrepôt conçu pour elle, la seconde s'installe en quelques semaines. Dans les deux cas, la main humaine reste au bout de la chaîne.

### À quoi cela sert

Vous les croiserez dans les entrepôts de commerce en ligne, les hôpitaux, où ils portent linge et repas, les ateliers, les aéroports et les grandes surfaces, où ils nettoient les sols.

On automatise le transport interne sans creuser le sol ni poser de rails, on s'adapte à des flux qui changent et l'on fait cohabiter machines, chariots et piétons.

### Ce qui bloque encore

**La gestion de flotte** plus que la machine : coordonner des dizaines d'unités, éviter les blocages mutuels, gérer la recharge et les priorités. **Les environnements encombrés et changeants**, où la carte se périme. Et **la manipulation** : un robot mobile transporte, il ne charge ni ne décharge — le maillon final reste humain dans la plupart des déploiements.

### Conséquences et dépendances

**Ce que cela implique.** C'est la famille robotique dont le déploiement est le plus large et le moins visible. **Elle démontre que l'autonomie de déplacement est un problème résolu en environnement semi-structuré** — ce qui isole précisément ce qui ne l'est pas : saisir et poser.

### À ne pas confondre avec

**Les véhicules autonomes routiers** (ch. 17), dont l'environnement n'est pas structuré et dont les conséquences d'erreur sont sans commune mesure.

### Où en est-on à la fin de 2026

Le déplacement sans GPS continue de s'améliorer hors des bâtiments. Une équipe du MIT a guidé un robot en forêt à environ deux mètres près, en comparant ce qu'il voyait à une simple image aérienne prise à une autre saison.[^f14-meridian] Le déplacement n'est donc plus le problème. La saisie, si.

> ⏱ **État au 30/12/2026** — 🏭 déployé, en croissance. Le déplacement est maîtrisé en environnement semi-structuré ; la coordination de flottes hétérogènes et la saisie restent les points durs.
>
> 🔄 **À revoir si** une plateforme mobile intègre une capacité de manipulation fiable en environnement d'entrepôt non préparé.

**Renvois** — Couche : Agir · Convergence : robotique généraliste (36).

---

## ◆◆◆ Manipulation et préhension

*Couche : Agir · Nature : capacité*

> **En clair.** La préhension consiste à saisir un objet. La manipulation comprend tout ce qui suit : le tourner, l'insérer, le poser au bon endroit. Un enfant de trois ans le fait mieux que la plupart des robots.

**C'est ce qui sépare une machine qui se déplace d'une machine qui travaille**, et la difficulté est constamment sous-estimée par ceux qui observent des démonstrations.

### Pourquoi c'est si difficile

Quatre raisons, qui n'existent pas dans le déplacement.

**Le contact change brutalement la dynamique.** Tant qu'il n'y a pas contact, la machine bouge librement ; à l'instant du contact, les forces changent discontinûment. Un régulateur réglé pour le mouvement libre est inadapté au contact, et réciproquement — il faut donc détecter la transition et changer de régime, ce qui est un problème de commande difficile.

**Il faut contrôler des forces, pas seulement des positions.** Serrer trop fort abîme, pas assez fait glisser. Cela suppose de mesurer des efforts, ce qui est plus bruité et plus lent que mesurer une position.

**Les objets diffèrent alors qu'ils se ressemblent.** Deux objets d'apparence identique peuvent avoir des masses, des rigidités et des coefficients de frottement différents. **La perception visuelle ne renseigne pas sur la masse ni sur le frottement** — il faut le découvrir en touchant.

**Certaines erreurs sont irréversibles.** Un objet lâché tombe, un objet cassé est cassé. Contrairement au déplacement, où l'on corrige en continu, la manipulation comporte des instants sans rattrapage.

**Faites l'expérience.** Fermez les yeux et prenez une clé dans votre poche. Vous la reconnaissez au toucher, vous la retournez entre vos doigts, vous l'orientez vers la serrure et vous corrigez l'insertion par de petites pressions. Aucune de ces quatre opérations n'a demandé la vue. Un robot qui ne dispose que d'une caméra doit s'en passer, au moment précis où sa propre pince cache l'objet.

**Ce que cache un taux de réussite.** Un préparateur de commandes expérimenté traite plusieurs centaines d'articles par heure et se trompe très rarement. À 99 % de réussite et 400 prises par heure, un robot échoue quatre fois par heure. À 99,9 %, il échoue une fois toutes les deux heures et demie. Entre ces deux chiffres se trouve la différence entre une machine qu'il faut accompagner et une machine que l'on peut laisser travailler.

### À quoi cela sert

Vous rencontrerez le sujet partout où des objets différents passent entre des mains : préparation de commandes, tri de déchets, cuisine, assemblage de câbles, rangement. Ce sont souvent les métiers que l'on croyait les plus simples à automatiser.

### Ce qui bloque encore

Le taux de succès. Une démonstration montre une saisie réussie ; une exploitation exige un taux d'échec assez faible pour que le traitement des échecs ne coûte pas plus que le gain. **L'écart entre les deux se compte en ordres de grandeur**, et il n'est pas visible dans une vidéo.

### Conséquences et dépendances

**Ce que cela implique.** Une démonstration de déplacement et une démonstration de manipulation ne prouvent pas des choses de même difficulté. Devant une manipulation, les questions utiles sont : **combien de prises, quelle variété d'objets, quelle préparation de la scène, et que se passe-t-il quand ça rate**.

### À ne pas confondre avec

**La préhension seule**, qui est le geste de saisie ; la manipulation inclut l'insertion, l'assemblage, la réorientation en main — dont la difficulté est supérieure d'un cran.

### Où en est-on à la fin de 2026

Les performances annoncées montent, en saisie surtout. L'entreprise Eka revendique environ 1 500 prises par heure sur des objets jamais vus,[^f14-eka] et les essais en usine de la fin 2026 affichent 96 à 98 % de réussite sur des tâches étroites, comme le raconte le panorama du chapitre 13. Ces résultats restent communiqués par les entreprises elles-mêmes. La condition de révision de cette fiche, plusieurs mois d'exploitation publiés, n'est toujours pas remplie.

> ⏱ **État au 30/12/2026** — 🔬 émergent. La saisie d'objets variés progresse vite ; l'assemblage et l'insertion restent en retrait, et aucun bilan indépendant de longue durée n'a été publié.
>
> 🔄 **À revoir si** un système démontre un taux de succès en manipulation d'objets variés compatible avec une exploitation continue, publié sur plusieurs mois d'exploitation réelle.

**Renvois** — Couche : Agir · Courants : Physical AI, general-purpose robotics (ch. 33) · Convergence : robotique généraliste (36) · Voir aussi : peau électronique (ch. 7), VLA (ch. 13).

---

## ◆◆ Locomotion

*Couche : Agir · Nature : capacité*

> **En clair.** C'est la façon dont un robot se déplace. Les roues sont économes, les chenilles passent dans la boue, les pattes montent les escaliers. Aucune ne gagne partout.

### Roues, chenilles ou pattes ?

Le choix du mode de locomotion est un arbitrage entre efficacité énergétique et franchissement. **Les roues sont largement plus efficaces** sur sol praticable — un ordre de grandeur en énergie par distance parcourue. Les pattes permettent de franchir des obstacles discontinus — marches, gravats, terrain accidenté — au prix d'une consommation supérieure, d'une complexité de commande et d'une usure accrue.

Le progrès des machines à pattes vient moins de la mécanique que du **contrôle** : maintenir l'équilibre d'un système intrinsèquement instable suppose une boucle rapide et une bonne estimation de l'état, ce que la puissance de calcul embarquée a rendu possible.

| Mode | Il excelle | Il échoue | Dépense d'énergie |
|---|---|---|---|
| Roues | sol lisse, longues distances | marches, gravats | la plus faible |
| Chenilles | boue, neige, pentes meubles | marches hautes, sols fragiles | moyenne |
| Quatre pattes | escaliers, terrain accidenté | longues distances | élevée |
| Deux jambes | lieux conçus pour l'humain | équilibre, chutes | la plus élevée |

Marcher suppose de tomber sans cesse et de se rattraper. Un robot à roues arrêté est stable. Un bipède arrêté travaille encore, car il corrige son équilibre en permanence.

**Pourquoi tomber est devenu rare.** Un robot à pattes est comme un crayon que l'on tient en équilibre sur le doigt : il faut corriger sans arrêt. Pendant longtemps, des ingénieurs ont écrit ces corrections à la main. Aujourd'hui, le robot s'entraîne en simulation, sur des millions de pas et de terrains imaginaires, jusqu'à trouver des réflexes que personne n'aurait programmés. C'est l'un des plus grands succès du passage de la simulation au réel.

**Reste la facture d'énergie.** À chaque pas, la machine soulève son propre poids, même sur un sol plat. Une roue ne le fait pas. Sur sol lisse, la roue gagnera toujours. Beaucoup de constructeurs combinent donc les deux, avec des roues au bout des pattes.

### À quoi cela sert

On accède à des lieux conçus pour l'humain sans les modifier : escaliers, échelles, passages encombrés. On inspecte des sites non aménagés et l'on intervient après un sinistre, là où envoyer une personne serait dangereux.

### Ce qui bloque encore

**L'énergie.** Une machine à pattes consomme davantage pour la même distance, ce qui aggrave la boucle masse-énergie de la couche. **L'usure** : les articulations sollicitées en permanence limitent la durée entre maintenances. Et **la valeur d'usage** : le franchissement n'est utile que là où le terrain l'exige, ce qui restreint le domaine économique.

### Conséquences et dépendances

**Ce que cela implique.** La question n'est pas quelle locomotion est supérieure, mais **quelle fraction des environnements visés exige réellement le franchissement**. Dans la plupart des sites industriels, la réponse est faible — ce qui explique la domination des plateformes à roues malgré la visibilité des machines à pattes.

### À ne pas confondre avec

**La navigation**, qui est le choix du chemin ; la locomotion est la manière de le parcourir.

### Où en est-on à la fin de 2026

Les humanoïdes industriels adoptent eux-mêmes des bases roulantes, plus sobres et plus faciles à certifier.[^f14-roues] Du côté des normes, le texte qui doit traiter les robots dont l'équilibre dépend d'une commande active, l'ISO 25785-1, était encore à l'état de projet de comité en 2026.[^f14-iso] Tant qu'il n'existe pas, la question « que se passe-t-il si on lui coupe le courant ? » n'a pas de réponse normalisée : un robot à roues s'arrête, un robot à pattes s'effondre.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les roues, 🔬 émergent pour les quadrupèdes, surtout en inspection. La norme de sécurité des robots à équilibre actif est en préparation.
>
> 🔄 **À revoir si** l'autonomie énergétique d'une plateforme à pattes atteint celle d'une plateforme à roues de mission comparable.

**Renvois** — Couche : Agir · Convergence : robotique généraliste (36).

---

## ◆◆ Robotique souple

*Couche : Agir · Nature : famille*

> **En clair.** Ce sont des robots faits de matières molles, comme le silicone, au lieu de métal et d'engrenages. Leur modèle est la trompe de l'éléphant ou le tentacule du poulpe.

![Bras robotisé souple formé d'anneaux, semblable à une trompe d'éléphant.](../../../../assets/frontieres-technologiques-vol-2-14-robot-souple.webp){ width="640" }

*Un bras souple présenté à la foire de Hanovre en 2012. Sa forme s'inspire de la trompe de l'éléphant. Crédit : Ra Boe, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hannover-Messe_2012_by-RaBoe_225.jpg), CC BY-SA 3.0 de.*

### Comment ça fonctionne

Au lieu d'un squelette rigide avec des articulations, la structure elle-même se déforme — par actionnement pneumatique, par matériaux à mémoire de forme, ou par câbles internes. **La conformité remplace la précision** : au lieu de calculer la position exacte à atteindre, on laisse la structure épouser l'objet.

**Une pince qui n'a pas besoin de savoir.** Pour saisir une fraise, une pince rigide doit connaître sa position, sa taille et sa fermeté. Des doigts en silicone gonflés à l'air s'enroulent autour et répartissent la pression d'eux-mêmes. Une partie de l'intelligence est passée du programme à la matière. L'expression consacrée est « intelligence mécanique », et elle décrit bien pourquoi ces systèmes très simples réussissent là où des robots sophistiqués échouent.

### À quoi cela sert

Vous rencontrerez ces machines dans le tri de fruits, l'emballage alimentaire, les endoscopes, les aides à la rééducation et les laboratoires qui s'inspirent du poulpe ou de la trompe de l'éléphant.

On saisit des objets fragiles, irréguliers ou mal positionnés. On travaille près des personnes avec un risque réduit par la matière elle-même. On se glisse dans des espaces étroits, comme un conduit ou un vaisseau.

### Ce qui bloque encore

**La commande.** Un système déformable a une infinité de configurations possibles ; le modéliser et le piloter précisément est difficile — la conformité qui fait sa force fait aussi sa difficulté. **La force disponible**, limitée par les matériaux. **La durabilité**, les éléments souples se fatiguant. Et **l'alimentation** pneumatique, qui impose un compresseur et des conduites.

### Conséquences et dépendances

**Ce que cela implique.** C'est une famille qui gagne là où **la variabilité de l'objet est le problème**, et perd là où la force et la précision comptent — typiquement dans l'agroalimentaire et la manipulation de produits frais.

### À ne pas confondre avec

**Les cobots**, dont la sécurité vient d'une limitation de puissance et non d'une propriété mécanique.

### Où en est-on à la fin de 2026

Les déploiements restent concentrés sur la préhension de produits variables, surtout alimentaires. La recherche avance sur des muscles artificiels électriques, qui supprimeraient le compresseur. Aucun n'a encore réuni force, durée de vie et prix acceptables dans un produit répandu : la condition de révision demeure donc pertinente.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des déploiements industriels établis en préhension de produits variables.
>
> 🔄 **À revoir si** un actionnement souple électrique — sans pneumatique — atteint des forces et une durabilité comparables.

**Renvois** — Couche : agir.

---

## ◆ Microrobotique

*Couche : Agir · Nature : famille*

> **En clair.** Ce sont des machines plus petites qu'un grain de sable, parfois plus petites qu'une cellule. On espère un jour les guider dans le corps pour déposer un médicament au bon endroit.

### Une autre physique

**Ce n'est pas de la robotique miniaturisée.** À cette échelle, les forces de surface — adhérence, tension superficielle, frottement — dominent le poids et l'inertie. Un objet microscopique colle plutôt qu'il ne tombe. Les principes de conception et d'actionnement sont donc entièrement différents, et l'actionnement est souvent externe — champ magnétique, lumière, écoulement — plutôt qu'embarqué.

Une fourmi porte dix fois son poids et une goutte d'eau tient sous une feuille. À petite échelle, le poids compte peu et l'adhérence domine. Un microrobot n'a donc ni roues ni moteur classique. On le fait souvent avancer de l'extérieur, avec un champ magnétique, un faisceau de lumière ou des ultrasons. Le mot « robot » est alors un peu généreux : l'intelligence reste dans l'appareil qui le guide.

**Un monde où l'eau est du miel.** Pour un engin de quelques micromètres, l'eau paraît aussi visqueuse que du miel pour nous. Battre des nageoires d'avant en arrière ne fait pas avancer : ce que l'on gagne à l'aller se perd au retour. Les bactéries tournent donc une hélice, et les microrobots les imitent. Voilà un bon exemple de ce que change l'échelle : ce n'est pas la taille de la machine qui est différente, c'est la physique dominante.

### À quoi cela sert

Vous rencontrerez le terme dans la recherche médicale, où l'on imagine déposer un médicament au bon endroit, dans la microfabrication et dans l'inspection de canalisations très fines.

### Ce qui bloque encore

**L'énergie et le contrôle.** Embarquer une source d'énergie et un calculateur à cette échelle reste largement hors de portée, ce qui limite l'autonomie réelle.

### À ne pas confondre avec

**Les MEMS** (ch. 7), qui sont des composants et non des machines mobiles.

### Où en est-on à la fin de 2026

La prudence reste de mise. Les résultats publiés portent surtout sur des animaux ou des maquettes. Entre guider un objet dans un tube et le faire dans un corps humain vivant, il faut encore pouvoir le voir en temps réel, le récupérer et prouver qu'il ne laisse rien derrière lui.

> ⏱ **État au 30/12/2026** — 🔭 prospectif hors laboratoire. Guidage magnétique démontré en recherche ; pas d'usage clinique ou industriel établi.
>
> 🔄 **À revoir si** un dispositif microrobotique atteint un usage clinique ou industriel établi.

**Renvois** — Couche : agir.

---

## ◆◆ Robotique médicale

*Couche : Agir · Nature : famille*

> **En clair.** Ce sont des machines qui aident un praticien à opérer, à placer une prothèse ou à guider une aiguille. Dans presque tous les cas, c'est le médecin qui commande et la machine qui exécute.

C'est **le domaine robotique le plus régulé et le mieux documenté**, et donc celui qui montre le mieux ce que coûte une démonstration de sûreté.

![Robot chirurgical à plusieurs bras au-dessus d'une table d'opération.](../../../../assets/frontieres-technologiques-vol-2-14-robot-chirurgical.webp){ width="489" }

*Le système da Vinci. Le chirurgien commande les bras depuis une console, à quelques mètres. Crédit : Nimur, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Laproscopic_Surgery_Robot.jpg), CC BY-SA 3.0, recadrée.*

### Comment ça fonctionne

La majorité des systèmes déployés sont **téléopérés** : le praticien commande, la machine reproduit avec une précision et une stabilité supérieures, filtre les tremblements et démultiplie ou réduit les mouvements. L'autonomie réelle est très limitée et confinée à des gestes bien définis.

Le système le plus connu, da Vinci, se compose d'une console et de plusieurs bras. Le chirurgien est assis, le visage dans un viseur qui montre l'intérieur du corps en relief. Ses doigts bougent de deux centimètres, l'instrument de quelques millimètres. D'autres machines, en orthopédie, tiennent un guide de coupe et empêchent la scie de sortir de la zone prévue. La **robotique de rééducation**, avec ses exosquelettes, forme une troisième branche.

**Pourquoi l'autonomie est si lente à venir ici.** Un tissu vivant bouge, saigne, se déforme et n'est jamais deux fois le même. En 2025, un système de l'université Johns Hopkins a pourtant enchaîné seul les étapes d'une ablation de vésicule biliaire, sur huit organes de porc prélevés, en corrigeant ses propres erreurs.[^f14-jhu] C'est un résultat remarquable. Il reste loin du patient : pas de saignement, pas de respiration, pas d'imprévu anatomique grave.

**Qui est responsable ?** Tant que le chirurgien commande, le droit est clair. Le jour où la machine choisit un geste, il faudra dire qui répond de ce choix : le fabricant, l'hôpital ou le médecin qui l'a laissée faire. Aucun pays n'a encore tranché de façon générale.

### À quoi cela sert

Vous rencontrerez ces systèmes en urologie, en gynécologie, en chirurgie digestive et en orthopédie, ainsi que dans la rééducation et la préparation automatisée de médicaments.

Le geste devient plus précis et souvent moins invasif, le praticien travaille assis plutôt que penché pendant des heures, et une partie du geste se reproduit de façon constante.

### Ce qui bloque encore

**Le coût d'acquisition et de consommables**, qui restreint la diffusion. **La démonstration de bénéfice clinique**, qui exige des études longues et dont les résultats sont inégaux selon les interventions. Et **le cadre** : chaque évolution logicielle significative peut relever d'une procédure d'autorisation.

### Conséquences et dépendances

**Ce que cela implique.** C'est le domaine qui illustre le mieux **l'écart entre capacité technique et déploiement** : la technologie n'est pas le facteur limitant. Le sont le coût, la preuve clinique et la formation des praticiens.

### À ne pas confondre avec

**Une chirurgie autonome**, qui n'existe pas en pratique clinique.

### Où en est-on à la fin de 2026

La concurrence s'est ouverte. Plusieurs systèmes pilotés par un chirurgien ont obtenu des autorisations américaines récentes, dont Versius Plus de CMR Surgical et Dexter de Distalmotion.[^f14-cmr] Le signal le plus surprenant vient de la recherche animale. En octobre 2026, une jeune entreprise a rapporté qu'un agent d'IA avait choisi une thérapie génique et sa cible, puis piloté l'injection dans le cerveau d'une souris épileptique.[^f14-souris] L'annonce émane de l'entreprise et porte sur l'animal. Elle montre toutefois que la décision et le geste commencent à se rejoindre dans un même système.

> ⏱ **État au 30/12/2026** — 🏭 déployé sous commande d'un praticien, avec davantage de constructeurs. L'autonomie complète n'existe qu'en laboratoire, sur organes prélevés ou chez l'animal.
>
> 🔄 **À revoir si** un geste chirurgical est autorisé en exécution autonome sous supervision, dans une juridiction majeure.

**Renvois** — Couche : agir.

---

## ◆ Robotique agricole

*Couche : Agir · Nature : famille*

> **En clair.** Ce sont des machines qui traient les vaches, arrachent les mauvaises herbes, surveillent les cultures ou cueillent des fruits sans conducteur.

### Ce que ces machines savent faire

**La traite** repère les pis au laser, les nettoie et branche les gobelets. **Le désherbage** photographie le sol, distingue la culture de l'herbe indésirable, puis bine, brûle au laser ou dépose une goutte de produit. **Le guidage** conduit un tracteur au centimètre près grâce au positionnement par satellite. **La récolte** doit trouver un fruit sous les feuilles, juger s'il est mûr et le détacher sans le meurtrir. Dans cet ordre, la difficulté augmente et la diffusion diminue, à l'exception du guidage, déjà banal.

**Le problème des trois semaines.** Une machine de 200 000 euros utilisée toute l'année coûte moins de 100 euros par jour sur six ans. Utilisée trois semaines par an, elle en coûte plus de 1 500. La technique n'y change rien. Seules trois réponses existent : vendre un service plutôt qu'une machine, suivre les récoltes d'une région à l'autre, ou concevoir un porte-outil qui sert à plusieurs travaux.

**Pourquoi la traite a réussi.** Elle a lieu tous les jours, au même endroit, sur des animaux identifiés, et elle libère l'éleveur de deux rendez-vous quotidiens. Aucune récolte de fruits ne réunit autant de conditions favorables. Ce contraste vaut pour toute la robotique : cherchez d'abord la tâche quotidienne et répétée.

### À quoi cela sert

Vous rencontrerez ces machines dans la traite, qui est de loin l'usage le plus ancien, dans le désherbage de précision, la surveillance des cultures et, plus timidement, la récolte.

On réduit les herbicides en ne traitant que la plante visée, on allège des tâches pénibles et l'on travaille la nuit ou pendant de courtes fenêtres météorologiques.

### Ce qui bloque encore

**La saisonnalité.** Une machine utilisable trois semaines par an doit amortir son coût sur ces trois semaines — c'est la contrainte économique dominante, et elle explique la préférence pour des machines polyvalentes ou louées. S'y ajoutent **la variabilité du végétal**, qui est un cas extrême du problème de manipulation, et **les conditions** — boue, poussière, pluie, luminosité changeante.

### Conséquences et dépendances

**Ce que cela implique.** Les usages qui réussissent sont ceux où le travail humain est cher, rare ou pénible, et où la tâche est répétitive : désherbage mécanique, surveillance, traite. La récolte de fruits fragiles reste un problème ouvert, et c'est précisément un problème de manipulation.

### Où en est-on à la fin de 2026

Le désherbage mécanique et au laser gagne du terrain, porté autant par la réglementation des herbicides que par la technique. La cueillette de fruits fragiles demeure un problème de manipulation non résolu à un coût compétitif.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des segments 🏭 déployés dans la traite et le désherbage. L'amortissement saisonnier pèse plus que la performance.
>
> 🔄 **À revoir si** un récolteur robotisé de fruits atteint un coût par kilogramme compétitif avec la main-d'œuvre dans une région à coût du travail élevé.

**Renvois** — Couche : agir.

[^f14-ifr]: Fédération internationale de robotique, [World Robotics 2026, synthèse](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf), septembre 2026.
[^f14-tnw]: The Next Web, [la Chine installe 59 % des nouveaux robots, l'Union européenne recule](https://thenextweb.com/news/industrial-robots-world-robotics-2026-china-59-eu-falls), septembre 2026.
[^f14-teradyne]: The Robot Report, [Teradyne Robotics et Sereact](https://www.therobotreport.com/teradyne-robotics-partners-sereact-scale-physical-ai-retail-logistics/), octobre 2026.
[^f14-meridian]: Décryptage DCOD, [Meridian, la localisation sans GPS du MIT](https://dcod.ch/2026/12/24/mit-meridian-robots-sans-gps/), décembre 2026.
[^f14-eka]: The Robot Report, [Eka Robotics](https://www.therobotreport.com/eka-robotics-raises-150m-scale-vision-force-action-model-robots/), octobre 2026.
[^f14-roues]: IEEE Spectrum, [les humanoïdes à roues](https://spectrum.ieee.org/wheeled-humanoid-robot), décembre 2026.
[^f14-iso]: ISO, [projet ISO/CD 25785-1, robots mobiles à stabilité commandée](https://www.iso.org/fr/standard/91469.html), consulté en décembre 2026.
[^f14-jhu]: Johns Hopkins University, [une intervention réaliste sans aide humaine](https://hub.jhu.edu/2025/07/09/robot-performs-first-realistic-surgery-without-human-help), juillet 2025.
[^f14-cmr]: The Robot Report, [l'autorisation américaine de Versius Plus](https://www.therobotreport.com/cmr-surgical-receives-fda-clearance-for-versius-plus-surgical-robot/), 2025 ; MassDevice, [celle de Dexter](https://www.massdevice.com/distalmotion-fda-nod-gallbladder-removal-surgical-robot/), 2025.
[^f14-souris]: The Decoder, [un agent choisit une thérapie génique et opère une souris](https://the-decoder.com/a-claude-model-autonomously-chose-a-gene-therapy-and-operated-on-a-mouse-brain-with-no-human-decision-making/), octobre 2026.

---
