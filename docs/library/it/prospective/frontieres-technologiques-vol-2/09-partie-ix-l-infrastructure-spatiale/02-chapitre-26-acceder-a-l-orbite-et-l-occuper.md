---
title: Chapitre 26 — Accéder à l'orbite et l'occuper
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie IX — L'infrastructure spatiale
  - index.md
---

Avant de rendre un service depuis l'espace, il faut y aller, s'y maintenir et garder le contact. Ce chapitre suit cet ordre : la fusée, les satellites en nombre, ce qu'ils observent, la taille de leurs instruments et les antennes qui les écoutent.

Ces systèmes ont une particularité. Beaucoup de gens en dépendent sans les avoir choisis ni même savoir qu'ils les utilisent. C'est la définition d'une **infrastructure**, donnée au chapitre 2.

---

## ◆◆◆ Lanceurs réutilisables

*Couche : Infrastructure spatiale · Nature : plateforme*

> **En clair.** Une fusée classique est détruite à chaque vol, comme si l'on jetait un avion après chaque trajet. Un lanceur réutilisable revient se poser, on le contrôle, on refait le plein et il repart.

C'est **le seul changement de régime de production observable en direct dans tout cet atlas** — et le mécanisme est exactement celui que le volume 1 a établi sans pouvoir l'observer sur un cas ouvert.

![Premier étage de fusée se posant à la verticale dans la nuit, moteur allumé.](../../../../assets/frontieres-technologiques-vol-2-26-atterrissage-falcon.webp){ width="451" }

*Le 21 décembre 2015, un premier étage de Falcon 9 se pose pour la première fois après avoir servi à une mise en orbite. Crédit : SpaceX, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ORBCOMM-2_%2823282658734%29.jpg), CC0, recadrée.*

### Comment récupère-t-on une fusée ?

Après avoir donné son élan au second étage, le premier se retourne et rallume ses moteurs pour freiner. Des ailettes le guident dans l'atmosphère. Un dernier allumage le dépose à la verticale, sur une barge en mer ou près du pas de tir. SpaceX a réussi cette manœuvre avec un lanceur orbital pour la première fois en décembre 2015. D'autres méthodes existent : des parachutes, des ailes, ou des bras qui attrapent l'étage au vol.

### Ce que cela change vraiment

Le volume 1 l'a montré : le spatial n'a jamais bénéficié d'apprentissage industriel, parce qu'on produisait quelques exemplaires par an d'objets non identiques. La loi de Wright ne s'applique pas à ce régime.

**La réutilisation change deux choses simultanément.** Elle supprime le coût du matériel perdu — ce qui est l'argument évident. Mais surtout, **elle impose une cadence** : un lanceur réutilisé vole plusieurs fois par an, ce qui produit des données de vol, des retours d'exploitation et un apprentissage que le tir unique ne permettait pas. **C'est le second effet qui compte le plus, et il est rarement énoncé.**

**Le dixième vol compte plus que le deuxième.** Supposons un étage qui coûte 60 et une remise en état à 4. Jeté après usage, il pèse 60 par vol. Avec deux vols, on descend à 34. Avec dix, à 10. Avec trente, à 6. Au-delà, on ne gagne presque plus : le coût de remise en état domine. L'effort se déplace alors de la récupération vers l'atelier. Une entreprise qui récupère bien et répare lentement n'a fait que la moitié du chemin.

**Le deuxième étage, une autre affaire.** Le premier étage revient à quelques milliers de kilomètres par heure. Le second doit perdre plus de 27 000 kilomètres par heure, dans une chaleur qui détruit la plupart des matériaux. Chaque kilogramme de bouclier est aussi un kilogramme de charge utile en moins, sans aucun partage. C'est pour cela que la réutilisation partielle est banale et que la complète a résisté si longtemps.

### À quoi cela sert

Le sujet revient à chaque lancement filmé, dans les débats sur l'autonomie européenne et dans les plans d'affaires de presque toutes les entreprises spatiales.

On vole plus souvent, on lance de grandes constellations, on remplace vite un satellite perdu et l'on accepte des charges utiles moins parfaites, puisqu'une autre suivra.

### Ce qui bloque encore

**La masse récupérée.** Récupérer un étage suppose d'emporter le carburant du retour, des structures d'atterrissage et des protections thermiques — autant de masse retirée à la charge utile. **La réutilisation coûte en performance ce qu'elle gagne en coût**, et le bilan dépend entièrement du nombre de vols par exemplaire.

S'y ajoutent **l'inspection et la remise en vol**, qui doivent rester rapides et peu coûteuses sous peine d'annuler le gain ; **la fatigue** des structures, dont la tenue au nombre de cycles conditionne l'économie ; et **la demande** : la réutilisation n'a de sens qu'avec une cadence suffisante, ce qui suppose un marché.

### Conséquences et dépendances

**Ce que cela implique.** **Le signal à surveiller n'est pas le coût annoncé au kilogramme mais le nombre de vols par exemplaire et le délai de remise en vol.** Ces deux grandeurs déterminent si l'apprentissage s'installe.

Et une conséquence de second ordre, plus importante que la première : **une baisse du coût de lancement ne divise pas le coût d'une mission**. Le lancement n'est qu'une part du coût d'un système spatial — segment sol, charge utile, exploitation et renouvellement en constituent l'essentiel.

**Sûreté et sécurité.** Un étage qui revient survole des zones habitées ou maritimes. Il faut donc un système capable de le détruire ou de le détourner, une zone d'exclusion et une autorisation à chaque campagne. La cadence élevée transforme ces précautions exceptionnelles en opérations courantes, avec le risque d'habitude que cela comporte.

**De quoi ça dépend.** Ils dépendent de moteurs capables de se rallumer, de protections thermiques, d'une inspection rapide, d'un pas de tir disponible et d'un carnet de vols assez rempli.

### À ne pas confondre avec

La **réduction du coût d'accès à l'espace** en général, qui dépend aussi de la miniaturisation des charges utiles et de la production en série des satellites.

### Où en est-on à la fin de 2026

Nous sommes en train d'assister à l'événement que cette fiche demandait de surveiller. Starship a atteint l'orbite pour la première fois en septembre 2026. Lors de son seizième vol, les 21 et 22 décembre, ses **deux** étages ont été récupérés, une première pour une fusée orbitale.[^f26-starship] Reste la seconde moitié de la condition : faire revoler rapidement ces mêmes étages. SpaceX parle d'un vol par semaine au premier semestre 2027, et la source qui rapporte cet objectif rappelle que son dirigeant donne souvent des délais très optimistes.[^f26-cadence]

En novembre, l'échec de la fusée Vulcan a détruit quarante satellites d'Amazon et retardé un concurrent déjà en difficulté.[^f26-vulcan] L'écart se creuse donc aussi par le bas : l'accès à l'orbite dépend de plus en plus d'un seul acteur.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le premier étage. Première récupération des deux étages d'une même fusée orbitale en décembre 2026 ; remise en vol rapide non démontrée ; concentration croissante du marché autour d'un acteur.
>
> 🔄 **À revoir si** un lanceur atteint une réutilisation complète — tous étages — avec un délai de remise en vol de quelques jours.

**Renvois** — Couche : infrastructure spatiale · Courant : New Space (ch. 35) · Voir aussi : volume 1, chapitre 22.

---

## ◆◆◆ Constellations en orbite basse

*Couche : Infrastructure spatiale, Relier · Nature : infrastructure*

> **En clair.** Ce sont des centaines ou des milliers de satellites qui tournent assez près de la Terre et se relaient. Quand l'un disparaît à l'horizon, un autre arrive. Starlink est la plus connue.

### Pourquoi il en faut autant

Un satellite en orbite basse ne voit qu'une petite portion de la surface et défile rapidement. **Assurer une couverture continue exige donc le nombre** — c'est une conséquence géométrique, pas un choix commercial.

Imaginez que vous éclairiez un ballon avec des lampes de poche. De loin, une seule lampe éclaire presque la moitié du ballon. Tout près, elle n'éclaire qu'un petit disque, et il en faut beaucoup pour tout couvrir.

**Ce que l'orbite basse apporte.** Une **latence faible** — la distance étant réduite d'un facteur considérable par rapport au géostationnaire, l'aller-retour passe de centaines à quelques dizaines de millisecondes, ce qui rend possibles des usages interactifs. Une **meilleure résolution** pour l'observation, à instrument égal. Et un **bilan de liaison plus favorable**, ce qui permet des terminaux plus petits.

**Ce que cela coûte.** **Le nombre.** Il faut produire, lancer, exploiter et renouveler des centaines d'objets — ce qui suppose une production en série des satellites eux-mêmes, rupture au moins aussi importante que celle des lanceurs.

**La durée de vie courte.** En orbite basse, l'atmosphère résiduelle freine les satellites, qui finissent par retomber. Leur durée de vie se compte en quelques années : **une constellation est un système en renouvellement permanent**, ce qui est une charge d'exploitation continue et non un investissement unique.

**La complexité opérationnelle** : gérer les passages d'un satellite à l'autre, les manœuvres d'évitement, et la coordination avec les autres opérateurs.

**Une usine qui ne s'arrête jamais.** Un réseau de 5 000 satellites qui vivent cinq ans doit en remplacer 1 000 par an, soit presque trois par jour, simplement pour ne pas rétrécir. Si la production s'arrête un an, un cinquième du service disparaît. L'investisseur doit donc comparer cette dépense à celle d'un abonnement : ce n'est pas un pont que l'on construit une fois, c'est une flotte de taxis.

**De la demi-seconde à la conversation.** Un satellite géostationnaire se trouve à 36 000 kilomètres. Une question et sa réponse parcourent quatre fois cette distance, ce qui prend près d'une demi-seconde. À 550 kilomètres, le même trajet dure moins de dix millisecondes, auxquelles s'ajoute le réseau. On passe d'un échange pénible à une conversation ordinaire.

### À quoi cela sert

Vous les verrez parfois à l'œil nu, comme un train de points lumineux. Elles fournissent de l'internet, de l'imagerie, de l'écoute radio et des liaisons militaires.

On apporte une connexion interactive loin des villes, on photographie un même lieu plusieurs fois par jour et l'on garde un service même après la perte de quelques satellites.

### Ce qui bloque encore

**Le modèle économique**, le coût de renouvellement étant permanent et la base d'abonnés devant être mondiale pour l'amortir. **Le spectre**, dont l'attribution et la coordination internationale sont des procédures longues. Et **la congestion orbitale**, traitée à l'entrée dédiée.

### Conséquences et dépendances

**Ce que cela implique.** Le point remarquable est que **la durée de vie courte, qui est un inconvénient, produit un effet favorable** : le renouvellement permanent permet d'améliorer continuellement les satellites, ce qu'un système géostationnaire de vingt ans ne permet pas. **Une constellation se met à jour comme un parc informatique.**

**Sûreté et sécurité.** Une constellation commerciale peut devenir en quelques mois une infrastructure militaire, donc une cible. Ses clients civils partagent alors un risque qu'ils n'ont pas choisi. Il faut poser la question avant de signer : que devient mon service si ce réseau est attaqué, saturé ou réservé à d'autres usages ?

**De quoi ça dépend.** Elles dépendent de lanceurs fréquents, d'usines de satellites, de fréquences, de stations au sol, de terminaux bon marché et d'une surveillance permanente des risques de collision.

### À ne pas confondre avec

Les systèmes **géostationnaires**, dont l'architecture, la latence, la durée de vie et l'économie sont entièrement différentes.

### Où en est-on à la fin de 2026

La course s'est élargie. Amazon a produit son millième satellite à l'automne, avec une ouverture commerciale annoncée pour la fin de l'année,[^f26-amazon] avant l'échec de lancement cité plus haut. En Europe, Eutelsat a commandé 229 satellites supplémentaires pour prolonger OneWeb jusqu'en 2034.[^f26-eutelsat]

Plusieurs États cherchent leur propre réseau, depuis que l'Ukraine a vu ses liaisons ralenties par son fournisseur. Et l'échelle pourrait encore changer : l'autorité américaine des télécommunications a accordé en novembre une autorisation conditionnelle pour une constellation allant jusqu'à un million de satellites, destinée au calcul.[^f26-million] Ce nombre multiplierait par cinquante la population actuelle de l'orbite. Il s'agit d'un plafond administratif, avec sept ans pour mettre en service un premier satellite.

> ⏱ **État au 30/12/2026** — 🏭 déployé, avec de nouveaux entrants et des projets souverains. Autorisation américaine conditionnelle allant jusqu'à un million de satellites ; aucune limite internationale au nombre d'objets.
>
> 🔄 **À revoir si** une contrainte réglementaire limite le nombre d'objets déployables en orbite basse.

**Renvois** — Couche : infrastructure spatiale, Relier · Voir aussi : réseaux non terrestres (ch. 24), débris (ch. 27).

---

## ◆◆◆ Observation de la Terre

*Couche : Infrastructure spatiale, Percevoir · Nature : capacité*

> **En clair.** Des satellites photographient et mesurent la planète. On leur doit les prévisions météo, les images de cartes en ligne, le suivi des incendies, des récoltes et du niveau des mers.

### Trois manières de regarder

**L'optique** prend des photos en lumière visible et infrarouge. L'image se lit facilement, mais il faut du jour et un ciel dégagé. **Le radar** envoie ses propres ondes et écoute l'écho. Il voit la nuit et à travers les nuages, avec des images plus difficiles à interpréter. **Les instruments de mesure** ne produisent pas toujours une image : ils estiment une température, une concentration de gaz ou la hauteur de l'eau.

### Quatre qualités qui s'opposent

La **résolution** — la finesse du détail, bornée par le rapport entre longueur d'onde et ouverture, à l'altitude considérée.

La **revisite** — la fréquence de repassage au-dessus d'un même point, qui dépend du nombre de satellites.

La **fauchée** — la largeur de la bande observée, qui s'oppose à la résolution : un instrument très résolvant couvre une bande étroite.

La **bande spectrale** — selon qu'on observe dans le visible, l'infrarouge ou les micro-ondes, on voit ce qui est éclairé, ce qui est chaud, ou ce qui est visible malgré les nuages.

**Ces quatre grandeurs s'opposent deux à deux.** Les améliorer ensemble exige davantage de satellites — ce qui referme la boucle sur le coût d'accès à l'orbite.

**La taille du miroir.** Pour distinguer un détail de cinquante centimètres depuis 500 kilomètres d'altitude, la physique de la lumière impose un miroir d'environ 60 centimètres. Pour dix centimètres, il en faudrait un de trois mètres. Aucun logiciel ne contourne cette limite ; il peut seulement deviner un détail absent. Face à une image « améliorée », demandez donc quelle partie a été mesurée et quelle partie a été ajoutée.

**La valeur vient souvent de la veille.** Une image montre un parking plein. Est-ce exceptionnel ? Impossible à dire. Cent images du même parking révèlent qu'il est vide tous les mardis, sauf celui-ci. L'archive transforme une photographie en information. Un nouvel acteur peut lancer de meilleurs satellites que ses concurrents et rester des années sans cette mémoire.

**Et surtout, l'exploitation.** Une image n'est pas une information : l'extraire suppose des modèles, des données de référence et une expertise du domaine. **Le goulet s'est déplacé de l'acquisition vers l'interprétation**, et c'est ce qui explique l'écart entre la profusion d'images disponibles et le nombre restreint d'usages opérationnels.

**Sûreté, sécurité et vie privée.** La résolution accessible commercialement, la fréquence de revisite et la capacité d'analyse automatisée posent des questions de vie privée, de sécurité et de souveraineté que ce volume traite au niveau des principes et de la gouvernance, sans prendre position.

### À quoi cela sert

Elle se trouve derrière la météo, les alertes d'inondation, le suivi des récoltes, les cartes en ligne, l'assurance et une partie du journalisme d'enquête.

On suit l'usage des sols, les récoltes et la déforestation, on surveille des ouvrages et des navires, on mesure un affaissement de l'ordre du centimètre, on évalue les dégâts d'une catastrophe et l'on construit de longues séries climatiques.

### Ce qui bloque encore

**La météo**, dans les bandes optiques : une couverture nuageuse rend l'observation impossible, ce qui réduit fortement le nombre d'images exploitables sur certaines régions. C'est ce qui rend le radar complémentaire et non concurrent.

**Le volume de données** et sa descente : un satellite très résolvant produit davantage qu'il ne peut transmettre pendant ses fenêtres de visibilité — ce qui pousse au traitement à bord.

### Conséquences et dépendances

**De quoi ça dépend.** Elle dépend de grandes optiques ou d'antennes radar, de stations de réception, d'archives comparables dans le temps, d'algorithmes et de personnes qui connaissent le terrain observé.

### À ne pas confondre avec

La **cartographie**, qui est un produit dérivé ; l'observation fournit des mesures répétées, dont la valeur vient souvent de la comparaison entre dates.

### Où en est-on à la fin de 2026

Le radar commercial atteint une finesse longtemps réservée aux États. Umbra annonce des images à 5 centimètres pour un satellite prévu en 2028, et ICEYE propose 16 centimètres à ses clients commerciaux, avec des services attendus en 2027.[^f26-radar] Ces satellites voient la nuit et à travers les nuages, ce qui rend beaucoup plus difficile de cacher un mouvement.

La condition de révision avance également. Loft Orbital, Mistral AI et Marlan Space préparent cinquante satellites d'observation dotés d'une capacité d'IA à bord.[^f26-eutelsat] Le tri se ferait alors avant la descente, et l'image brute deviendrait une exception.

> ⏱ **État au 30/12/2026** — 🏭 déployé, en forte croissance. Radar commercial annoncé entre 5 et 16 centimètres ; constellations avec traitement à bord en préparation ; l'interprétation reste le goulet.
>
> 🔄 **À revoir si** le traitement automatisé à bord devient standard, ce qui supprimerait la contrainte de descente de données brutes.

**Renvois** — Couche : infrastructure spatiale, Percevoir · Voir aussi : SAR (ch. 6), hyperspectral (ch. 5).

---

## ◆◆ Charges utiles et miniaturisation

*Couche : Infrastructure spatiale · Nature : composant*

> **En clair.** La charge utile est l'instrument que l'on veut envoyer là-haut : un appareil photo, un radar, une antenne. La miniaturisation le réduit, ce qui permet de l'embarquer sur un petit satellite, beaucoup moins cher à lancer.

### Des satellites de toutes les tailles

![Cube métallique d'une dizaine de centimètres couvert de cellules solaires, posé sur une table.](../../../../assets/frontieres-technologiques-vol-2-26-cubesat.webp){ width="330" }

*Un CubeSat construit par des étudiants norvégiens. Il tient dans une main. Crédit : Bjørn Pedersen, NTNU, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ncube2.jpg), CC BY 1.0.*

| Catégorie | Masse | Ordre de grandeur |
|---|---|---|
| CubeSat | 1 à 20 kg | un cube de 10 cm de côté, ou plusieurs assemblés |
| Petit satellite | 20 à 500 kg | du réfrigérateur au piano |
| Grand satellite | plus de 1 000 kg | de la voiture à l'autobus |

Le format **CubeSat** a été inventé en 1999 dans deux universités californiennes pour que des étudiants puissent construire un vrai satellite. Il fixe des dimensions communes, comme un conteneur maritime. Tout le monde peut alors partager les mêmes éjecteurs et les mêmes composants.

**Ce qui l'a permis.** L'usage de composants électroniques issus de filières commerciales plutôt que spécifiquement qualifiés — au prix d'une durée de vie moindre, acceptable si le satellite est renouvelé rapidement. La standardisation de formats de plateformes. Et la production en série, qui a fait passer le satellite de l'objet unique à l'objet manufacturé.

**La fraction de masse utile étant de quelques pour cent, chaque kilogramme économisé sur la charge utile a une valeur disproportionnée** — et la miniaturisation a autant contribué à la baisse du coût d'accès à l'espace que la réutilisation des lanceurs.

**Un sûr ou vingt risqués ?** Un satellite très soigné a 95 % de chances de fonctionner et coûte autant que vingt petits, qui en ont 80 %. Avec le premier, on joue tout sur un seul objet : une fois sur vingt, on perd la mission entière. Avec les seconds, on obtient en moyenne seize satellites utiles, et la probabilité de tout perdre est pratiquement nulle. Ce raisonnement vaut pour une mission que l'on peut répartir. Un télescope géant ne se découpe pas ainsi.

### À quoi cela sert

Des universités et des lycées ont fait voler des satellites de la taille d'une boîte de chaussures. Les mêmes principes servent aux constellations industrielles.

On essaie une idée en deux ans au lieu de dix, on accepte un échec et l'on place plusieurs instruments là où l'on ne pouvait en financer qu'un.

### Ce qui bloque encore

**L'environnement spatial** : vide, cycles thermiques, rayonnement. Un composant commercial y dure moins longtemps, ce qui n'est acceptable que pour des missions courtes.

**Les lois physiques** : une optique de petite taille ne peut pas atteindre la résolution d'une grande, quelle que soit la qualité de l'électronique. **La miniaturisation a des limites qui ne sont pas technologiques.**

### Conséquences et dépendances

**Ce que cela implique.** Le choix n'est pas entre gros et petit satellites mais entre **peu d'objets durables et nombreux objets renouvelés** — deux modèles économiques différents, adaptés à des missions différentes.

**De quoi ça dépend.** Elles dépendent de formats communs, de composants commerciaux testés aux radiations, de lancements partagés et de petites propulsions capables de ramener l'objet en fin de vie.

### Où en est-on à la fin de 2026

Le robot ASTRA, conçu par Caltech, a assemblé en orbite une partie d'antenne sans aide humaine, ce qui touche directement à la condition de révision. La démonstration portait sur une seule section parmi les onze prévues.[^f26-astra] L'idée est de lancer des pièces compactes, puis de construire sur place un instrument plus grand que n'importe quelle coiffe de fusée.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les plateformes standardisées. Première structure assemblée de manière autonome en orbite fin 2026, à l'échelle d'une démonstration partielle.
>
> 🔄 **À revoir si** une mission exigeant une grande optique est réalisée par assemblage en orbite plutôt que par lancement d'un objet unique.

**Renvois** — Couche : infrastructure spatiale.

---

## ◆◆ Segment sol

*Couche : Infrastructure spatiale, Relier · Nature : infrastructure*

> **En clair.** C'est la partie du système spatial qui reste sur Terre : les grandes antennes, les réseaux et les équipes qui commandent les satellites et reçoivent leurs données. On en parle peu, alors que c'est souvent elle qui limite tout.

![Six grandes antennes paraboliques éclairées la nuit, dans un paysage de collines.](../../../../assets/frontieres-technologiques-vol-2-26-antennes-sol.webp){ width="587" }

*Les antennes de la NASA près de Madrid. Elles écoutent des sondes dont le signal arrive avec une puissance infime. Crédit : NASA/JPL-Caltech, [banque d'images de la NASA](https://images.nasa.gov/details/PIA26147), domaine public.*

**C'est le facteur limitant réel de nombreux systèmes spatiaux**, et il n'appartient pas à celui qui exploite le satellite — c'est un complément au sens du volume 1.

### Comment ça fonctionne

Un satellite en orbite basse n'est visible d'une station donnée que quelques minutes par passage. Pour descendre un volume de données important ou pour commander en continu, il faut **multiplier les stations**, **relayer entre satellites**, ou **stocker à bord et transmettre plus tard**.

Une station remplit trois fonctions. Elle **écoute** la santé du satellite, c'est la **télémesure**. Elle lui **envoie des ordres**, c'est la **télécommande**. Elle **reçoit** ses données, les images par exemple. Les stations proches des pôles sont les plus recherchées, car beaucoup de satellites d'observation passent au-dessus d'elles à chaque tour.

**Huit minutes pour tout dire.** Un satellite en orbite basse reste visible d'une station pendant environ huit minutes. À un gigabit par seconde, il peut transmettre 60 gigaoctets. S'il en a collecté 600 depuis le passage précédent, il lui faut dix stations, ou bien choisir. Ce calcul simple précède toute discussion sur la qualité de l'instrument : à quoi bon photographier ce que l'on ne pourra jamais envoyer ?

### À quoi cela sert

Des paraboles aux pôles, des salles de contrôle et, désormais, des stations louées à la minute comme une ressource informatique le composent.

On commande les satellites, on récupère leurs données, on suit leur santé et l'on réagit à un risque de collision.

### Ce qui bloque encore

**Le coût et l'implantation** des stations, qui exigent du foncier, une connectivité terrestre et des autorisations dans des pays parfois nombreux. **La coordination de spectre**. Et **la saturation** : à mesure que le nombre de satellites croît, la capacité de descente devient le goulet du système entier.

### Conséquences et dépendances

**Ce que cela implique.** Deux réponses ont émergé, et elles se répondent : **les liaisons intersatellitaires**, qui permettent d'acheminer le trafic en orbite jusqu'à un satellite visible d'une station ; et **le traitement à bord**, qui réduit le volume à descendre en n'envoyant que le résultat plutôt que la donnée brute. **La seconde est la plus structurante**, car elle déplace le calcul vers l'orbite.

**Sûreté et sécurité.** Il est plus facile d'attaquer un centre de contrôle qu'un satellite. En février 2022, une cyberattaque contre un réseau satellitaire commercial a mis hors service des dizaines de milliers de modems, sans toucher un seul objet en orbite.[^f26-viasat] Le segment sol mérite donc les mêmes exigences qu'un système industriel critique.

**De quoi ça dépend.** Il dépend de terrains bien placés, d'une liaison terrestre à haut débit, de fréquences, d'accords avec des pays hôtes et d'une cybersécurité sérieuse.

### À ne pas confondre avec

Le **segment spatial**, c'est-à-dire les satellites eux-mêmes. La distinction est standard dans le domaine et elle est éclairante : les coûts se répartissent entre les deux de façon souvent inattendue.

### Où en est-on à la fin de 2026

La location de stations partagées et les relais entre satellites réduisent ce goulet pour les petits opérateurs. Le traitement à bord avance au même moment, avec les projets décrits dans la fiche précédente et au chapitre 27. Les deux solutions ne visent pas le même problème : l'une augmente le débit du tuyau, l'autre réduit ce que l'on y verse.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Développement de services de stations partagées, ce qui abaisse la barrière d'entrée pour les petits opérateurs.
>
> 🔄 **À revoir si** le traitement à bord réduit significativement les besoins de descente pour les missions d'observation.

**Renvois** — Couche : infrastructure spatiale · Voir aussi : calcul en orbite (ch. 27), communications optiques (ch. 24).

[^f26-starship]: Ars Technica, [la récupération des deux étages de Starship](https://arstechnica.com/space/2026/12/spacex-just-seized-the-holy-grail-of-rocketry-on-the-mudflats-of-south-texas/), décembre 2026.
[^f26-cadence]: Ars Technica, [l'objectif d'un vol hebdomadaire](https://arstechnica.com/space/2026/10/spacex-will-attempt-to-reach-weekly-starship-launches-by-early-2027/), octobre 2026.
[^f26-vulcan]: Ars Technica, [l'échec de la fusée Vulcan](https://arstechnica.com/space/2026/11/vulcan-rocket-fails-during-launch-dealing-major-blow-to-spacex-competitors/), novembre 2026.
[^f26-amazon]: Ars Technica, [le millième satellite d'Amazon](https://arstechnica.com/space/2026/10/amazon-builds-1000th-satellite-is-weeks-away-from-space-internet-rollout/), octobre 2026.
[^f26-eutelsat]: INCYBER, [le numérique au sommet spatial de Paris](https://incyber.org/article/sommet-spatial-international-lenjeu-numerique-au-coeur-de-lespace/), septembre 2026.
[^f26-million]: Ars Technica, [l'autorisation d'un million de satellites](https://arstechnica.com/space/2026/11/the-fcc-has-authorized-spacex-to-deploy-1-million-satellites/), novembre 2026.
[^f26-radar]: Breaking Defense, [les nouveaux satellites radar d'Umbra et d'ICEYE](https://breakingdefense.com/2026/11/umbra-iceye-tout-higher-resolution-radar-imaging-with-new-satellites/), novembre 2026.
[^f26-astra]: Numerama, [un robot assemble une structure en orbite](https://www.numerama.com/sciences/2375541-ce-robot-finance-par-le-pentagone-a-assemble-une-structure-dans-lespace-sans-aide-humaine.html), novembre 2026.
[^f26-viasat]: Conseil de l'Union européenne, [déclaration sur la cyberattaque contre le réseau KA-SAT](https://www.consilium.europa.eu/en/press/press-releases/2022/05/10/russian-cyber-operations-against-ukraine-declaration-by-the-high-representative-on-behalf-of-the-european-union/), mai 2022.

---
