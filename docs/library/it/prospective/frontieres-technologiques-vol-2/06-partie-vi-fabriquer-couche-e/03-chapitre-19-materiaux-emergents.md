---
title: Chapitre 19 — Matériaux émergents
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VI — Fabriquer (couche E)
  - index.md
---

Un matériau annoncé comme révolutionnaire met couramment dix à vingt ans à devenir un produit, quand il y parvient. Ce chapitre présente huit familles de matériaux, avec la même méthode pour chacune : ce que c'est, ce que l'on sait en faire aujourd'hui, ce qui bloque et ce qui changerait la situation.

La dernière fiche est particulière. Elle ne décrit pas un matériau mais une dépendance, celle de nos industries envers des métaux que peu de pays savent raffiner. Elle éclaire presque toutes les autres couches.

---

## ◆◆◆ Semi-conducteurs à grand gap

*Couche : Fabriquer, Alimenter · Nature : composant*

> **En clair.** Ce sont des cousins du silicium, plus robustes. Le **carbure de silicium** et le **nitrure de gallium** supportent davantage de tension et de chaleur, et s'ouvrent ou se ferment plus vite. Ils servent à convertir l'électricité avec moins de pertes, par exemple dans un chargeur ou une voiture électrique.

![Bloc sombre et brillant de carbure de silicium cristallin.](../../../../assets/frontieres-technologiques-vol-2-19-carbure-de-silicium.webp){ width="518" }

*Un cristal de carbure de silicium, tel qu'il sort du four, avant d'être découpé en tranches. Crédit : David Monniaux, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SiC_p1390066.jpg), CC BY-SA 3.0.*

**Ce sont les composants qui conditionnent l'électrification**, et leur effet se multiplie : chaque point de rendement gagné sur une conversion se répercute sur toute la chaîne.

### Que veut dire « grand gap » ?

Dans un semi-conducteur, un électron doit recevoir une certaine énergie pour se libérer et conduire le courant. Cette marche à franchir s'appelle la **bande interdite**, *band gap* en anglais, d'où le mot « gap ». Dans le silicium, elle est assez basse. Sous une forte tension ou à haute température, trop d'électrons la franchissent sans permission, et le composant ne bloque plus rien. Une marche trois fois plus haute résiste mieux.

### Pourquoi convertit-on sans cesse l'électricité ?

La prise fournit un courant alternatif de 230 volts. Votre téléphone veut un courant continu de quelques volts. Une batterie de voiture fournit du continu, son moteur demande de l'alternatif. Entre les deux travaille un **convertisseur** : un interrupteur électronique qui découpe le courant des dizaines de milliers de fois par seconde pour le remodeler.

Un convertisseur de puissance ne dissipe presque rien quand l'interrupteur est franchement passant ou franchement bloqué : **l'essentiel des pertes se produit pendant la transition**. Commuter plus vite réduit donc la perte par cycle. Ces matériaux commutent plus vite et supportent des tensions plus élevées, ce qui permet à la fois de réduire les pertes et de diminuer la taille des composants passifs associés — bobines et condensateurs, dont le volume décroît quand la fréquence augmente.

**Le carbure de silicium** domine les hautes tensions — traction ferroviaire, véhicules, réseau. **Le nitrure de gallium** domine les fréquences élevées à tension modérée — alimentations, chargeurs, télécommunications.

**Pourquoi la tension change tout.** Une baie d'un mégawatt alimentée en 54 volts demande plus de 18 000 ampères. Il faudrait des barres de cuivre épaisses comme un bras. À 800 volts, 1 250 ampères suffisent. Comme les pertes dans un conducteur augmentent avec le carré du courant, elles sont divisées par plus de deux cents à section égale. On ne peut pourtant pas alimenter une puce en 800 volts : il faut abaisser la tension plusieurs fois, très près du processeur. C'est là que ces matériaux deviennent indispensables.

### À quoi cela sert

Le petit chargeur puissant de votre ordinateur contient probablement du nitrure de gallium. On trouve aussi ces composants dans les véhicules électriques, les bornes de recharge, les onduleurs solaires, les trains, les télécommunications et les centres de calcul.

On gagne plusieurs points de rendement sur les conversions, on réduit la masse et le volume des convertisseurs et l'on travaille à une tension plus élevée, donc avec moins de courant et moins de pertes.

### Ce qui bloque encore

**Le coût du substrat**, plus élevé que le silicium, même s'il baisse avec le volume. **La qualité cristalline** : ces matériaux tolèrent moins bien les défauts, ce qui pèse sur le rendement de production. **La commutation rapide elle-même**, qui génère des perturbations électromagnétiques exigeant une conception soignée — le gain ne s'obtient pas en remplaçant simplement un composant. Et **la chaîne d'approvisionnement**, étroite en substrats.

### Conséquences et dépendances

**Ce que cela implique.** C'est une brique dont le progrès **se propage à toute la couche Alimenter** sans jamais être visible pour l'utilisateur final. Le chapitre 23 y renverra ; c'est un exemple net de technologie habilitante au sens du volume 1.

**De quoi ça dépend.** La filière dépend de la croissance de cristaux très purs, de fours fonctionnant à plus de 2 000 °C pour le carbure de silicium, d'un polissage difficile et de boîtiers capables d'évacuer la chaleur.

### À ne pas confondre avec

**Le silicium**, qui reste dominant en volume et parfaitement adapté à la majorité des applications de puissance modérée.

### Où en est-on à la fin de 2026

Les centres de calcul sont devenus le second moteur du secteur, après la voiture. Le fabricant américain Wolfspeed vise explicitement le passage des baies à 800 volts,[^f19-liteon] et le spécialiste européen Infineon a signé avec lui un contrat pluriannuel pour des plaques de 200 millimètres.[^f19-infineon] Une première plaque de carbure de silicium de 300 millimètres a été présentée en janvier 2026.[^f19-300] C'est un jalon technique, pas encore une production. Le levier de coût annoncé par cette fiche, l'augmentation du diamètre, se réalise donc sous nos yeux.

> ⏱ **État au 30/12/2026** — 🏭 déployé et en croissance rapide. Passage industriel aux plaques de 200 mm, démonstration à 300 mm ; l'alimentation des centres de calcul en 800 volts devient un débouché majeur à côté du véhicule électrique.
>
> 🔄 **À revoir si** le coût par ampère commuté atteint la parité avec le silicium sur les gammes de tension intermédiaires.

**Renvois** — Couche : Fabriquer, Alimenter · Convergence : énergie et calcul (40) · Voir aussi : électronique de puissance (ch. 23), actionneurs (ch. 15).

---

## ◆◆ Métamatériaux

*Couche : Fabriquer · Nature : famille*

> **En clair.** Un métamatériau est une matière ordinaire sur laquelle on a gravé un motif minuscule et répété. C'est le motif, et non la matière, qui lui donne des propriétés inhabituelles, comme dévier la lumière d'une façon qu'aucun verre ne permet.

![Assemblage de plaques couvertes de petits motifs en cuivre, avec une règle pour l'échelle.](../../../../assets/frontieres-technologiques-vol-2-19-metamateriau.webp){ width="330" }

*Un métamatériau de la NASA. L'effet ne vient pas du cuivre, mais de la forme et de l'espacement des motifs. Crédit : NASA Glenn, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Split-ring_resonator_array_10K_sq_nm.jpg), domaine public.*

### Comment ça fonctionne

En disposant des motifs réguliers plus petits que la longueur d'onde d'une onde — électromagnétique, acoustique, mécanique —, on obtient un comportement d'ensemble que ne présente aucun matériau naturel : dévier une onde de façon inhabituelle, l'absorber sélectivement, ou concentrer une énergie.

Une **métasurface** est la version plate. On y grave des milliers de petits piliers qui retardent plus ou moins la lumière selon l'endroit. L'ensemble agit comme une lentille, avec une épaisseur inférieure à celle d'un cheveu. Quand on peut modifier électriquement les motifs, la surface devient reconfigurable et dirige une onde où l'on veut.

**La structure plutôt que la matière.** Un filet de basket et une plaque de même matière n'ont pas le même comportement. L'un se déforme, l'autre résiste. Le métamatériau pousse l'idée plus loin : le motif est si fin que l'onde ne voit pas les détails, seulement leur effet moyen. On dessine donc une propriété, au lieu de la chercher dans un catalogue de matières.

### À quoi cela sert

On les rencontre dans des antennes de satellites, dans des panneaux acoustiques, dans la recherche sur les objectifs plats pour téléphones et dans certaines semelles de chaussures, sans que l'étiquette le dise.

Ils donnent des antennes plus compactes ou orientables sans moteur, des absorbants acoustiques minces, des lentilles plates et des structures mécaniques rigides dans une direction et souples dans une autre.

### Ce qui bloque encore

**La bande passante.** Une structure conçue pour une longueur d'onde fonctionne mal ailleurs, ce qui limite l'usage général. **La fabrication** : les motifs doivent être réguliers à une échelle fine, sur une surface étendue. Et **le coût**, qui reste élevé au regard de solutions conventionnelles souvent suffisantes.

### Conséquences et dépendances

**Ce que cela implique.** Les applications qui percent sont celles où **la contrainte d'encombrement domine le coût** — antennes de terminaux, surfaces reconfigurables pour les réseaux, absorbants dans des espaces contraints. C'est une famille qui gagne par la géométrie, non par la performance brute.

**De quoi ça dépend.** Ils dépendent d'une gravure fine et régulière sur de grandes surfaces, de la simulation d'ondes et, pour les versions pilotables, de composants électroniques placés dans chaque motif.

### À ne pas confondre avec

**Les nanomatériaux**, définis par leur échelle et non par leur structuration périodique.

### Où en est-on à la fin de 2026

Les lentilles plates progressent vers les capteurs compacts, et l'on a vu au chapitre 5 qu'imec les associe à ses détecteurs infrarouges. Les surfaces reconfigurables, elles, sont étudiées pour la future génération de réseaux mobiles. Le déploiement significatif attendu par la condition de révision n'a pas eu lieu.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des applications établies en antennes et en acoustique.
>
> 🔄 **À revoir si** une surface reconfigurable atteint un déploiement significatif dans les réseaux de télécommunications.

**Renvois** — Couche : fabriquer.

---

## ◆◆ Matériaux bidimensionnels

*Couche : Fabriquer · Nature : famille*

> **En clair.** Ce sont des feuilles d'un ou de quelques atomes d'épaisseur. La plus célèbre est le graphène, une couche unique de graphite, la matière des mines de crayon. On l'a isolée en 2004 avec un simple ruban adhésif.

![Réseau d'hexagones formé par des atomes de carbone, vu en perspective.](../../../../assets/frontieres-technologiques-vol-2-19-graphene.webp){ width="550" }

*Le graphène : une seule couche d'atomes de carbone, disposés en nid d'abeille. Crédit : AlexanderAlUS, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Graphen.jpg), CC BY-SA 3.0.*

### Pourquoi une feuille aussi mince intéresse

Dans un bloc, les électrons circulent dans tous les sens. Dans une feuille d'un atome, ils n'ont pas le choix, et chacun est accessible depuis la surface. Le graphène conduit donc remarquablement bien, résiste à la traction mieux que l'acier à masse égale et laisse passer la lumière. Il ne fait pas de bons interrupteurs, en revanche, parce que rien ne bloque ses électrons. D'autres feuilles, comme le **disulfure de molybdène**, possèdent la bande interdite qui lui manque.

**C'est le cas de sur-anticipation le mieux documenté de la période récente**. Des propriétés exceptionnelles mesurées en laboratoire — conductivité, résistance mécanique, transparence — ont produit deux décennies d'annonces d'applications qui, pour l'essentiel, ne se sont pas matérialisées à l'échelle industrielle.

**Ce qui explique l'écart.** Les propriétés exceptionnelles sont mesurées sur des échantillons **parfaits et minuscules**. Produire de grandes surfaces de qualité constante est un problème différent, et les propriétés se dégradent fortement avec les défauts. S'y ajoute une difficulté d'intégration : un matériau d'une couche atomique est difficile à manipuler, à transférer et à connecter.

**Une astuce pour lire une annonce.** Cherchez la taille de l'échantillon. « Dix fois plus conducteur » sur un fragment de dix micromètres ne dit rien d'une plaque de trente centimètres. Cherchez ensuite la comparaison : par rapport au meilleur produit vendu, ou à un matériau ordinaire ? Enfin, demandez la quantité utilisée. Un produit « au graphène » qui en contient un millième vend souvent un mot.

### À quoi cela sert

Vous rencontrerez le graphène dans des peintures, des batteries, des raquettes, des écouteurs et des communiqués. Les autres membres de la famille, comme le disulfure de molybdène, restent surtout connus des laboratoires de microélectronique.

En additif, ils améliorent une conductivité, une solidité ou une barrière à l'humidité. En électronique, ils permettraient des transistors plus fins que ne l'autorise le silicium.

### Conséquences et dépendances

**Ce que cela implique.** Un matériau se juge par **ses propriétés à l'échelle et à la qualité industriellement atteignables**, pas par ses propriétés maximales en laboratoire. Cet écart est structurel et il vaut pour toutes les entrées de ce chapitre.

**Les usages réels** se situent aujourd'hui dans des additifs — améliorer un composite, une batterie, un revêtement — plutôt que dans des dispositifs où le matériau serait l'élément principal.

**De quoi ça dépend.** Ils dépendent d'une croissance régulière sur de grandes plaques, d'un transfert sans pli ni déchirure et de contacts électriques de bonne qualité, qui constituent souvent le vrai point faible.

### À ne pas confondre avec

**Les nanomatériaux** en général, catégorie bien plus large.

### Où en est-on à la fin de 2026

L'industrie des puces reste le juge de paix. Les grands fabricants étudient ces matériaux pour les générations de transistors qui suivront celles en développement, avec un horizon qui se situe après la décennie en cours. Aucun dispositif de série n'utilise encore un matériau bidimensionnel comme élément actif : la condition de révision n'est pas remplie.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des usages établis comme additif. Production de grandes surfaces de qualité électronique encore limitée.
>
> 🔄 **À revoir si** un dispositif électronique utilisant un matériau bidimensionnel comme élément actif atteint la production de série.

**Renvois** — Couche : fabriquer.

---

## ◆◆ Composites avancés

*Couche : Fabriquer · Nature : famille*

> **En clair.** Un composite associe deux matériaux qui se complètent : des fibres très résistantes et une matière qui les tient ensemble. Le béton armé suit cette idée. Un cadre de vélo en carbone aussi.

![Tissu de fibres de carbone noires entrecroisées.](../../../../assets/frontieres-technologiques-vol-2-19-fibre-de-carbone.webp){ width="587" }

*Un tissu de fibres de carbone, avant l'ajout de la résine qui le rendra rigide. Crédit : Acheolg, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Woven_carbon_fiber_fabric.jpg), CC BY-SA 4.0.*

### Comment ça fonctionne

Une corde résiste quand on tire dessus et s'effondre quand on la pousse. Une fibre de carbone se comporte ainsi. Noyée dans une résine, la **matrice**, elle garde sa solidité et prend une forme rigide. La fibre porte l'effort, la résine le répartit et protège.

La pièce est solide dans le sens des fibres et faible en travers, comme une planche de bois dans le sens du fil. Les ingénieurs superposent donc des nappes orientées différemment, selon les efforts attendus. On choisit la solidité direction par direction, ce qu'un métal ne permet pas. Les fibres de **verre** sont bon marché, celles de **carbone** légères et rigides, celles d'**aramide** (le Kevlar) absorbent les chocs.

**Ce que vaut un kilo.** Un avion de ligne vole environ 60 000 heures dans sa vie. Un kilo de moins représente une économie de plusieurs tonnes de carburant sur cette durée. On accepte donc des fibres chères et des contrôles réguliers. Une voiture familiale, elle, roule cinq mille heures. Le même kilo ne rembourse pas la fibre, et l'acier l'emporte. Le matériau n'est ni bon ni mauvais, il a un métier.

**L'outil tombé.** Un mécanicien laisse tomber une clé sur une aile. Sur du métal, la marque se voit et se mesure. Sur un composite, la surface semble intacte, alors que les couches se sont décollées en dessous. La règle de maintenance devient donc humaine : il faut que la personne ose signaler l'incident. Une technologie peut dépendre de la qualité d'un climat de travail.

### À quoi cela sert

L'aéronautique, les pales d'éoliennes, les réservoirs sous pression, les vélos, les voiliers et la formule 1 les utilisent largement.

On allège à résistance égale, on oriente la solidité dans la direction des efforts et l'on intègre des fonctions dans la structure, par exemple une antenne ou un capteur.

### Ce qui bloque encore

**L'inspection.** Un composite se dégrade par délaminage interne, invisible en surface : détecter un dommage exige des moyens non destructifs coûteux. **La réparation**, difficile et souvent limitée à des zones restreintes. **Le recyclage**, la séparation fibre-matrice n'ayant pas de solution industrielle satisfaisante. Et **le mode de rupture** : un composite rompt brutalement, sans déformation préalable — il ne prévient pas, contrairement à un métal.

### Conséquences et dépendances

**Ce que cela implique.** Le choix entre composite et métal se joue sur la durée de vie complète : inspection, réparation, fin de vie. C'est pourquoi les secteurs qui les emploient massivement sont ceux où chaque kilo gagné rapporte pendant des décennies.

**De quoi ça dépend.** La fibre de carbone dépend d'un précurseur chimique et de fours très consommateurs d'énergie. Le reste dépend du savoir-faire de mise en forme et de moyens d'inspection adaptés.

### Où en est-on à la fin de 2026

La fin de vie des pales d'éoliennes concentre l'attention, parce que les premières générations arrivent au démontage. Des résines conçues pour se dissoudre et des matrices thermoplastiques que l'on peut refondre progressent. Elles s'appliquent aux pièces neuves et ne résolvent rien pour le stock déjà installé. Cette différence entre le neuf et l'existant revient dans toutes les filières de cet atlas.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Progrès sur les procédés hors autoclave et sur les matrices thermoplastiques, qui améliorent la cadence et la recyclabilité.
>
> 🔄 **À revoir si** un procédé de recyclage préservant les propriétés des fibres atteint l'échelle industrielle.

**Renvois** — Couche : fabriquer.

---

## ◆◆ Matériaux programmables et intelligents

*Couche : Fabriquer · Nature : famille*

> **En clair.** Ce sont des matériaux qui réagissent d'eux-mêmes. Ils se déplient, durcissent, changent de couleur ou de forme quand on les chauffe, les éclaire, les mouille ou leur applique un courant.

### Quelques exemples concrets

- **L'alliage à mémoire de forme** se tord à froid et reprend sa forme d'origine quand on le chauffe.
- **Le matériau piézoélectrique** se déforme sous une tension électrique et produit une tension quand on le presse. C'est l'étincelle de l'allume-gaz.
- **Le verre électrochrome** s'assombrit sous un faible courant.
- **Le polymère thermosensible** gonfle ou se rétracte selon la température.
- **L'impression 4D** combine l'impression 3D et l'un de ces matériaux : l'objet imprimé change de forme plus tard. La quatrième dimension est le temps.

Ils désignent la même chose avec deux accents : *intelligent* insiste sur la réponse au stimulus, *programmable* sur le fait que cette réponse est inscrite à la fabrication. **Les traiter séparément suggérerait deux familles distinctes qui n'existent pas.**

**L'exemple du stent.** L'implant est comprimé à froid, glissé dans une artère, puis libéré. À la température du corps, il reprend la forme apprise lors de sa fabrication. Aucun moteur, aucune pile, aucune électronique ne pourrait tenir à cet endroit. Voilà le bon terrain : un seul mouvement, un lieu inaccessible et une panne inacceptable. Pour ouvrir une porte cent fois par jour, un moteur reste préférable.

### À quoi cela sert

Un stent qui se déploie dans une artère, une monture de lunettes qui reprend sa forme, un vitrage qui s'assombrit au soleil : vous en connaissez déjà.

On supprime des moteurs, puisque la structure fait le travail, on conçoit des objets qui se déploient seuls et l'on assemble des produits qui se démontent sur commande.

### Ce qui bloque encore

**La cinétique et la force.** La réponse est souvent lente et le travail mécanique disponible faible. **La fatigue** : la répétition du cycle dégrade la propriété. **Le contrôle**, le stimulus étant souvent global alors que la réponse voulue est locale. Et **la fabrication**, qui exige de structurer le matériau à une échelle fine.

### Conséquences et dépendances

**Ce que cela implique.** Ces matériaux ne remplacent pas des actionneurs à performance égale : ils occupent des niches où **la simplicité mécanique vaut plus que la performance** — dispositifs à usage unique, déploiement spatial, biomédical, environnements où un moteur ne peut pas être placé.

**De quoi ça dépend.** Ils dépendent d'alliages ou de polymères très précisément dosés, d'une fabrication qui inscrit la réponse voulue et d'essais de fatigue longs.

### À ne pas confondre avec

**Les composites**, dont les propriétés sont fixes. **La robotique souple** (ch. 14), qui emploie parfois ces matériaux mais désigne des machines.

### Où en est-on à la fin de 2026

Une application originale progresse sous la pression de la réparabilité : des colles et des fixations qui se libèrent à la chaleur ou sous un courant électrique, pour démonter une batterie ou un écran sans les casser. L'intérêt vient du droit autant que de la technique, puisque le règlement européen sur les batteries impose à partir de février 2027 que celles des appareils portables soient facilement remplaçables.[^f19-batteries]

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des usages établis en médical et en spatial.
>
> 🔄 **À revoir si** un matériau actif atteint une densité de travail mécanique comparable à celle d'un actionneur électrique compact.

**Renvois** — Couche : fabriquer.

---

## ◆ Nanomatériaux

*Couche : Fabriquer · Nature : famille*

> **En clair.** Ce sont des matières divisées en grains, en fils ou en feuilles de quelques milliardièmes de mètre. À cette taille, une substance connue change de comportement : l'or devient rouge, et un oxyde blanc devient transparent dans une crème solaire.

### Une taille, pas une fonction

**C'est une catégorie définie par une échelle, pas par une fonction** — elle rassemble des objets sans propriété commune autre que leur taille. Les usages réels sont massivement des **additifs** : renforcer un composite, améliorer une électrode, modifier un revêtement, catalyser une réaction.

**Pourquoi la taille change les propriétés.** Coupez un cube d'un centimètre en petits cubes de dix nanomètres. La quantité de matière reste la même, mais la surface totale passe de six centimètres carrés à six cents mètres carrés, soit plus de deux terrains de tennis. Presque tout ce qui se passe à la surface, réaction chimique, accrochage, échange, se trouve multiplié d'autant. Cela explique l'efficacité de ces matériaux et aussi la prudence des toxicologues, puisque la réactivité ne choisit pas ses cibles.

### À quoi cela sert

Les crèmes solaires, les pneus, les revêtements anti-rayures, les catalyseurs et les électrodes en contiennent.

En offrant une surface immense pour une très petite masse, ils accélèrent une réaction, renforcent un plastique ou modifient une couleur avec peu de matière.

### Ce qui bloque encore

La **dispersion** — obtenir une répartition homogène dans une matrice est le problème pratique dominant. Et la **toxicologie**, l'évaluation des effets sanitaires et environnementaux étant plus lente que le développement des applications, ce qui produit une incertitude réglementaire.

### À ne pas confondre avec

**La nanotechnologie** au sens de machines à l'échelle nanométrique, qui relève d'un autre registre et n'a pas d'existence industrielle.

### Où en est-on à la fin de 2026

Le contentieux et la réglementation avancent substance par substance, sans cadre mondial commun. Pour un acheteur, la bonne pratique consiste à demander la forme exacte employée, la fiche de sécurité et ce que devient la particule lorsque l'objet s'use, est poncé ou brûlé.

> ⏱ **État au 30/12/2026** — 🏭 déployé comme additif dans de nombreux secteurs.
>
> 🔄 **À revoir si** un cadre réglementaire harmonisé sur les nanomatériaux entre en vigueur dans une juridiction majeure.

**Renvois** — Couche : fabriquer.

---

## ◆◆ Supraconductivité

*Couche : Fabriquer, Alimenter · Nature : famille*

> **En clair.** Un supraconducteur laisse passer le courant sans aucune perte. Il faut pour cela le refroidir énormément. Les appareils d'IRM des hôpitaux en utilisent depuis des décennies.

C'est **la promesse récurrente la plus ancienne du chapitre**, et la distinction entre ce qui est déployé et ce qui est prospectif y est particulièrement mal faite dans le discours public.

![Pastille givrée flottant au-dessus d'un rail d'aimants.](../../../../assets/frontieres-technologiques-vol-2-19-supraconducteur.webp){ width="640" }

*Un supraconducteur refroidi à l'azote liquide flotte au-dessus d'aimants. Il suffit de le laisser se réchauffer pour qu'il tombe. Crédit : Henry Mühlpfordt, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stickstoff_gek%C3%BChlter_Supraleiter_schwebt_%C3%BCber_Dauermagneten_2009-06-21.jpg), CC BY-SA 3.0.*

### Trois situations à ne pas mélanger

**Ce qui est déployé depuis des décennies.** Les supraconducteurs à basse température, refroidis à l'hélium liquide, sont une technologie industrielle mature : imagerie médicale par résonance magnétique, aimants d'accélérateurs, instruments scientifiques. **Le marché existe, il est stable, et il n'a rien de prospectif.**

**Ce qui est émergent.** Les supraconducteurs à plus haute température critique — refroidis à l'azote liquide, bien moins coûteux — sous forme de rubans. Ils permettent des aimants plus compacts et plus intenses, ce qui intéresse directement les projets de fusion par confinement magnétique et certaines applications de réseau électrique.

**Ce qui est prospectif, voire spéculatif.** La supraconductivité à température ambiante et pression ordinaire. Des annonces périodiques suscitent une attention considérable et n'ont pas été confirmées par réplication indépendante. **C'est un domaine où l'échelon « réplication » de l'échelle des preuves doit être appliqué avec une rigueur particulière.**

Quelques repères de température aident à s'y retrouver. L'hélium liquide bout à −269 °C et coûte cher. L'azote liquide bout à −196 °C et coûte à peu près le prix du lait. Un supraconducteur « à haute température » fonctionne au-dessus de cette seconde limite : il reste donc bien plus froid que l'Antarctique.

**Le jour où tout s'arrête d'un coup.** Un aimant supraconducteur stocke une énergie considérable. Si un point du fil se réchauffe, il redevient résistant, chauffe davantage et entraîne ses voisins. En quelques secondes, l'énergie de toute la bobine se transforme en chaleur. On appelle cela un *quench*. Un bon système le détecte en millièmes de seconde et évacue l'énergie ailleurs. Une grande partie de l'ingénierie des aimants consiste à préparer cet événement, que l'on espère ne jamais voir.

### À quoi cela sert

Un appareil d'imagerie par résonance magnétique en contient plusieurs kilomètres de fil. Vous croiserez aussi le terme à propos des accélérateurs, de la fusion, de quelques câbles urbains et des ordinateurs quantiques.

On crée des champs magnétiques intenses et stables sans dépenser d'énergie dans la bobine, on transporte beaucoup de courant dans un petit conduit et l'on mesure des signaux infimes.

### Ce qui bloque encore

**Le refroidissement**, dont le coût et la complexité dominent l'économie de tout système supraconducteur. **La densité de courant critique**, qui chute en présence d'un champ magnétique intense — précisément la condition d'usage. Et **la fabrication des rubans**, procédé délicat et coûteux au mètre.

### Conséquences et dépendances

**Ce que cela implique.** Même une supraconductivité à température ambiante ne supprimerait pas toutes les difficultés : il resterait la densité de courant, le comportement sous champ, la mise en forme et la protection en cas de perte brutale de supraconductivité. **La température n'est qu'un des paramètres.**

**De quoi ça dépend.** Elle dépend de la cryogénie, d'une ressource limitée en hélium pour la filière classique, de rubans fabriqués par quelques entreprises dans le monde et de systèmes de protection rapides.

### À ne pas confondre avec

**La simple bonne conductivité**. La supraconductivité est une propriété qualitativement différente, et elle disparaît brutalement au-delà de seuils de température, de champ ou de courant.

### Où en est-on à la fin de 2026

Les rubans à haute température sont tirés par la fusion, dont les projets commandent des longueurs jamais produites auparavant ; le chapitre 22 y revient. Le rêve de la température ambiante attire de nouveaux moyens : la jeune entreprise Periodic Labs, qui associe IA et laboratoires automatisés, en a fait un but déclaré.[^f19-periodic] Aucune annonce de température ambiante à pression ordinaire n'a été confirmée de façon indépendante.

> ⏱ **État au 30/12/2026** — 🏭 déployé à basse température, 🔬 émergent pour les rubans à haute température, tirés par la fusion, 🔭 prospectif pour la température ambiante, sans réplication indépendante.
>
> 🔄 **À revoir si** une supraconductivité à température ambiante et pression ordinaire fait l'objet d'une réplication indépendante confirmée par plusieurs équipes.

**Renvois** — Couche : Fabriquer, Alimenter · Voir aussi : fusion (ch. 22), calcul supraconducteur (ch. 9).

---

## ◆◆◆ Matériaux critiques et substitution

*Couche : Fabriquer · Nature : contrainte*

> **En clair.** Un matériau est dit critique quand on en a absolument besoin, que peu de pays le produisent et qu'il est difficile de le remplacer. Le lithium, le cobalt, le gallium ou les terres rares en font partie.

![Bloc de roche brune avec une pièce de monnaie pour l'échelle.](../../../../assets/frontieres-technologiques-vol-2-19-minerai-terres-rares.webp){ width="500" }

*Un minerai de terres rares. La roche n'a rien de spectaculaire. La difficulté est d'en séparer des métaux qui se ressemblent beaucoup. Crédit : gouvernement des États-Unis, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:RareEarthOreUSGOV.jpg), domaine public.*

### Quelques noms, et ce qu'ils font

| Matériau | Où il se cache | Ce qu'il apporte |
|---|---|---|
| Lithium | batteries | l'élément le plus léger capable de stocker la charge |
| Cobalt, nickel | batteries, superalliages | stabilité et densité d'énergie |
| Néodyme, dysprosium (terres rares) | aimants de moteurs et d'éoliennes | des aimants puissants, qui résistent à la chaleur |
| Gallium, germanium | puces, fibres optiques, capteurs infrarouges | des propriétés optiques et électroniques que le silicium n'a pas |
| Graphite | batteries | l'électrode qui accueille le lithium |
| Cuivre | tout ce qui est électrique | la conduction, sans remplaçant simple |

### Ce qui rend un matériau critique

**La dispersion.** Un élément peut être abondant dans la croûte terrestre et rarement concentré en gisements exploitables.

**La coproduction.** Certains éléments sont extraits comme sous-produits d'un autre métal : leur production dépend d'une demande qui n'est pas la leur, et augmenter l'offre suppose d'augmenter la production du métal principal.

**La concentration du raffinage.** **C'est le point décisif et le plus mal compris.** Extraire un minerai est une chose ; le transformer en matériau de qualité industrielle en est une autre, qui suppose des installations spécialisées, une acceptabilité environnementale et un savoir-faire accumulé. **Le goulet est presque toujours au raffinage, pas à la mine.**

**La contrainte temporelle, qui est la plus dure.** Le développement d'une grande mine, de la découverte à la première production, demande couramment plus de quinze ans. ⏱ **Aucune décision prise aujourd'hui ne peut modifier substantiellement l'offre minière avant le milieu de la décennie suivante.** Toute analyse supposant une réponse rapide de l'offre à une hausse de demande est fausse par construction.

**S'y ajoute la baisse des teneurs.** À mesure que les gisements les plus riches sont exploités, on traite des minerais moins concentrés : il faut extraire, broyer et traiter davantage de roche pour la même quantité de métal, ce qui augmente l'énergie, l'eau et les déchets par tonne produite. Cette dérive est structurelle.

**Lire une chaîne maillon par maillon.** Prenons l'aimant d'un moteur. Une mine extrait un minerai qui contient dix-sept éléments mélangés. Une première usine en tire un concentré. Une deuxième sépare les éléments, opération longue et polluante parce qu'ils se ressemblent chimiquement. Une troisième produit le métal, une quatrième l'alliage, une cinquième l'aimant. Ouvrir une mine en Europe ne supprime donc aucune dépendance si les quatre usines suivantes restent ailleurs. Posez la question pour chaque maillon : combien de sites, dans combien de pays ?

### Que peut-on faire ?

**Réduire la quantité par unité** — le plus rapide et le plus négligé. Une reconception qui divise par deux la teneur en matériau critique équivaut à doubler l'offre, immédiatement.

**Substituer** — suppose de reconcevoir, avec souvent une perte de performance, et un délai de qualification qui se compte en années dans les secteurs réglementés.

**Recycler** — dépend du gisement disponible, c'est-à-dire de ce qui a été déployé une à deux décennies plus tôt. **Une filière en croissance rapide ne peut pas être alimentée majoritairement par le recyclage** : le stock disponible correspond à un déploiement bien plus petit. C'est arithmétique, non une question de volonté.

**La substitution, un travail d'ingénieur.** Tous les moteurs n'ont pas besoin des mêmes aimants. Certains s'en passent, en acceptant un peu plus de masse. D'autres changent seulement de recette, avec moins des éléments les plus rares. Le directeur de MP Materials rapporte ainsi qu'un grand client a déjà modifié son cahier des charges pour éliminer les terres rares lourdes.[^f19-aol] Une ligne modifiée dans une spécification vaut parfois une mine.

### À quoi cela sert

Le sujet apparaît derrière les aimants des moteurs, les batteries, les puces, l'éclairage, les munitions, les panneaux solaires et presque tous les plans industriels récents.

**Traitement neutre.** Les politiques de sécurisation d'approvisionnement et les mesures de contrôle à l'exportation relèvent de choix souverains que ce volume n'arbitre pas. Il en analyse les mécanismes : un contrôle produit un effet réel à court terme, déclenche des efforts de substitution et de recyclage à moyen terme, et a un coût pour celui qui l'impose.

### Conséquences et dépendances

**Ce que cela implique.** Devant toute technologie dépendant d'un matériau concentré, les questions utiles sont : **quelle quantité par unité, quelle capacité de raffinage existe, quel délai de substitution, et quel gisement recyclable dans quinze ans**.

### À ne pas confondre avec

**La rareté géologique**. Un matériau critique n'est pas nécessairement rare : il est difficilement disponible, ce qui est une propriété industrielle et politique autant que géologique.

### Où en est-on à la fin de 2026

La dépendance s'est aggravée politiquement sans se réduire industriellement. D'après l'Agence internationale de l'énergie, la Chine réalise 91 % du raffinage mondial des terres rares.[^f19-sp] Pour les terres rares lourdes, l'australien Lynas était au début de 2026 le seul raffineur non chinois, avec huit tonnes produites en un trimestre pour les deux éléments les plus recherchés.[^f19-bloomberg] Des usines se construisent aux États-Unis, en Malaisie et en Europe, avec des coûts estimés cinq à sept fois plus élevés.[^f19-aol]

Pékin a étendu en décembre ses contrôles à des composants de robotique, et menace d'aller plus loin si la loi américaine sur les puces s'applique.[^f19-ars] La France cherche des alternatives, notamment avec la Malaisie.[^f19-malaisie] On observe ainsi un échange de goulets : l'un tient les machines à fabriquer les puces, l'autre les matériaux des moteurs.

> ⏱ **État au 30/12/2026** — contrainte active, aggravée en 2026. La Chine conserve environ 91 % du raffinage des terres rares ; premières capacités de terres rares lourdes hors de Chine, encore minimes ; contrôles à l'exportation utilisés de part et d'autre. **Domaine à évolution rapide : vérification obligatoire avant toute réédition.**
>
> 🔄 **À revoir si** une capacité de raffinage significative entre en service hors des zones actuellement dominantes, ou si une substitution majeure est qualifiée dans une application de masse.

**Renvois** — Couche : Fabriquer · Courant : Deep Tech, Climate Tech (ch. 35) · Convergences : énergie et calcul (40), autonomie mobile (39) · Voir aussi : batteries (ch. 21), semi-conducteurs à grand gap (ch. 19).

[^f19-liteon]: Wolfspeed, [partenariat avec LITEON sur l'alimentation en 800 volts](https://www.wolfspeed.com/company/news-events/news/wolfspeed-and-liteon-partner-to-support-hyperscale-ai-data-center-deployments-with-800-vdc-power-solutions/), août 2026.
[^f19-infineon]: eeNews Europe, [l'accord entre Infineon et Wolfspeed](https://www.eenewseurope.com/en/infineon-secures-200mm-sic-wafer-supply-deal-with-wolfspeed/), octobre 2026.
[^f19-300]: Wolfspeed, [une plaque de carbure de silicium de 300 mm](https://www.wolfspeed.com/company/news-events/news/wolfspeed-achieves-300mm-silicon-carbide-sic-technology-breakthrough/), janvier 2026.
[^f19-batteries]: Union européenne, [règlement (UE) 2023/1542 relatif aux batteries, article 11](https://eur-lex.europa.eu/eli/reg/2023/1542/oj).
[^f19-periodic]: Contrary Research, [Periodic Labs](https://research.contrary.com/company/periodic-labs), 2026.
[^f19-aol]: Reuters, [le manque de terres rares lourdes en Occident](https://finance.yahoo.com/news/west-scrambles-fill-heavy-rare-081659104.html), novembre 2025.
[^f19-sp]: S&P Global, [cinq choses à savoir sur les terres rares](https://www.spglobal.com/energy/en/news-research/blog/metals/033126-rare-earths-unpacked-5-things-to-know-about-global-supply-chain-shakeup), mars 2026.
[^f19-bloomberg]: Bloomberg, [les terres rares lourdes et la défense américaine](https://www.bloomberg.com/graphics/2026-us-china-heavy-rare-earth-magnets-defense/), 2026.
[^f19-ars]: Ars Technica, [la menace chinoise sur les terres rares](https://arstechnica.com/tech-policy/2026/12/chip-crunch-expected-to-worsen-in-2027-as-trump-warns-of-large-scale-trade-war/), décembre 2026.
[^f19-malaisie]: Omerta, [le partenariat entre la France et la Malaisie](https://www.omertamedia.fr/france-malaisie-macron-annonce-un-partenariat-strategique-tourne-vers-la-defense-et-les-terres-rares/), novembre 2026.

---
