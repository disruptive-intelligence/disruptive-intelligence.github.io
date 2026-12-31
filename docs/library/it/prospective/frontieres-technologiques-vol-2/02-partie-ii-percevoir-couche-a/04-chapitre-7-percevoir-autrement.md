---
title: Chapitre 7 — Percevoir autrement
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Percevoir (couche A)
  - index.md
---

Tout ne se voit pas. Une fuite de gaz, une infection, un contact, une cavité sous une route, une secousse à l'autre bout d'un câble : ce chapitre rassemble les capteurs qui mesurent autre chose que des images et des distances.

Ils ont un point commun : ils cherchent des signaux très faibles, à la limite de ce que le bruit laisse passer. Cela explique leur coût, leur encombrement et le temps qu'il leur a fallu pour quitter les laboratoires. La dernière fiche est d'une autre nature. Elle ne présente pas un capteur, mais une façon d'en associer un grand nombre.

---

## ◆◆◆ Capteurs quantiques

*Couche : Percevoir · Nature : famille*

> **En clair.** Ce sont des instruments qui utilisent des atomes, ou des grains de lumière, comme éléments de mesure. Un atome de césium est identique à tous les autres atomes de césium de l'univers. Il ne s'use pas et ne se dérègle pas. C'est un étalon parfait.

### Ce que « quantique » veut dire ici

À l'échelle de l'atome, l'énergie ne varie pas de façon continue. Un atome occupe des niveaux bien précis, comme les barreaux d'une échelle, et ne peut pas se tenir entre deux barreaux. Pour passer de l'un à l'autre, il absorbe une onde d'une fréquence exacte, toujours la même.

Si l'environnement change un peu, un champ magnétique par exemple, l'écart entre les barreaux change aussi. En mesurant la fréquence absorbée, on mesure l'environnement. L'instrument de mesure est l'atome lui-même.

Il s'agit bien des mêmes lois que pour l'ordinateur quantique, mais l'usage est inverse. L'ordinateur cherche à protéger ses atomes de toute perturbation. Le capteur les expose à la perturbation qu'il veut mesurer. C'est beaucoup plus facile, et c'est pourquoi les capteurs sont en avance.

### Les trois familles

**Les horloges atomiques** comptent les vibrations de l'onde absorbée. La seconde est définie depuis 1967 par 9 192 631 770 vibrations liées à l'atome de césium. Les meilleures horloges actuelles, dites **optiques**, ne se décaleraient pas d'une seconde en plusieurs milliards d'années. Il en existe des versions de la taille d'une boîte d'allumettes, bien moins précises, pour les équipements de terrain.

**Les magnétomètres** mesurent des champs magnétiques infimes. L'un des procédés utilise un défaut dans un diamant, un atome d'azote logé à côté d'un emplacement vide, appelé **centre NV**. Il fonctionne à température ambiante. Ces instruments peuvent capter le champ magnétique du cœur ou du cerveau, ou les petites anomalies du sous-sol.

**Les capteurs à atomes froids** mesurent la pesanteur, l'accélération et la rotation. Des lasers ralentissent un nuage d'atomes jusqu'à presque l'arrêter, ce qui équivaut à le refroidir près du zéro absolu. On le laisse ensuite tomber. En physique quantique, un atome se comporte aussi comme une onde : on peut le diviser en deux chemins puis le recombiner. Le résultat dépend de façon extrêmement sensible de la pesanteur rencontrée. On parle d'**interférométrie atomique**.

### L'avantage décisif : la stabilité

Un capteur classique se déforme, vieillit et doit être réétalonné par comparaison à une référence. Un capteur quantique se réfère à des constantes physiques : il **est** sa propre référence. Cela supprime le problème que le chapitre 6 a identifié comme le plus dangereux de la couche.

**Une précision sur l'absence de dérive.** L'argument vaut pleinement pour les horloges et les atomes froids, qui se réfèrent à une propriété immuable de l'atome. Il vaut moins pour l'appareil qui les entoure : le laser vieillit, la température varie, le champ magnétique ambiant change. Un capteur quantique réduit le besoin d'étalonnage, il ne dispense pas de contrôler l'instrument.

**Un exemple concret : chercher un tunnel.** Une cavité sous une route contient de l'air à la place de la terre. La pesanteur y est plus faible d'environ un cent-millionième. Un gravimètre classique sensible à ce niveau existe, mais il faut l'immobiliser longtemps à chaque point et corriger sa dérive. Un instrument à atomes froids laisse tomber un nuage d'atomes dans le vide et mesure sa chute avec un laser. Deux nuages superposés, mesurés ensemble, annulent les vibrations du sol. On gagne ainsi du temps de terrain, plus encore que de la sensibilité.

### À quoi cela sert

La métrologie les utilise depuis des décennies sous forme d'horloges. On les rencontre désormais en prospection du sous-sol, en imagerie du cerveau, en surveillance d'ouvrages, en synchronisation de réseaux et dans les programmes de navigation sans satellite.

On mesure avec une dérive très faible, on détecte depuis la surface une cavité ou une nappe, on dispose d'une heure locale de très haute stabilité et l'on espère, à terme, une navigation inertielle nettement plus endurante.

### Ce qui bloque encore

**L'encombrement et l'environnement de fonctionnement.** Beaucoup de ces dispositifs exigent un vide poussé, un refroidissement, un blindage magnétique ou une immobilité relative — conditions difficiles à réunir sur un porteur mobile, qui est précisément là où ils seraient les plus utiles. S'y ajoutent le coût, la consommation, et la disponibilité de composants optiques et laser spécialisés.

### Conséquences et dépendances

**Ce que cela implique.** Le verrou de cette famille est **la miniaturisation, pas la physique**. La capacité est démontrée ; ce qui reste à franchir est industriel. C'est une situation différente de celle du calcul quantique, où des questions de principe restent ouvertes — et c'est exactement pourquoi les réunir sous un même mot induit en erreur.

**Sûreté et sécurité.** Une référence de temps locale de haute stabilité réduit la dépendance à une source externe. C'est traité au niveau du principe ; ce volume ne décrit aucune technique de perturbation ni de contre-mesure.

**De quoi ça dépend.** Il faut des lasers stabilisés, une optique de précision, du vide ou du froid selon les familles, un blindage magnétique, une électronique de contrôle et des cristaux dont les défauts sont maîtrisés.

### À ne pas confondre avec

**Le calcul quantique**, dont ces capteurs ne partagent ni la maturité, ni les verrous, ni les applications. Un progrès en capteurs quantiques n'indique **rien** sur le calcul quantique — c'est le coût direct de la catégorie *Quantum Tech* signalé au chapitre 35.

### Où en est-on à la fin de 2026

Les essais ont quitté le laboratoire pour des avions et des navires. Q-CTRL a rapporté en août 2026 une navigation par la pesanteur en mer de Corail, à environ un mille marin près,[^f07-qctrl] après avoir fait fonctionner un gravimètre à bord d'un navire australien pendant 144 heures sans intervention.[^f07-ieee] Le Japon prévoit des essais sur drones dès 2027 pour la détection de sous-marins.[^f07-japon] Les performances publiées proviennent des entreprises, et la confirmation indépendante manque encore.

L'imagerie médicale progresse en parallèle : des capteurs portés sur la tête, sans refroidissement, commencent à remplacer des appareils massifs pour mesurer l'activité du cerveau. L'enjeu est toujours le même, faire tenir une physique connue dans un objet que l'on peut déplacer.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des segments 🏭 déployés. Horloges atomiques matures ; gravimètres et magnétomètres testés en mer et en vol, avec des résultats publiés par leurs fabricants ; capteurs inertiels quantiques toujours en miniaturisation.
>
> 🔄 **À revoir si** un capteur inertiel quantique atteint un volume et une consommation compatibles avec une intégration sur porteur mobile standard.

**Renvois** — Couche : Percevoir · Courants : Quantum Tech (ch. 35), Deep Tech (ch. 35) · Convergence : autonomie mobile (39) · Voir aussi : calcul quantique (ch. 10), pour la distinction.

---

## ◆◆ Biocapteurs

*Couche : Percevoir · Nature : famille*

> **En clair.** Un biocapteur utilise une molécule du vivant pour en reconnaître une autre, puis transforme cette rencontre en signal lisible. Le test de grossesse, le test antigénique et le capteur de glucose porté sur le bras en sont.

### La clé et la serrure

Dans le corps, les molécules se reconnaissent par leur forme. Un **anticorps** s'accroche à un virus précis et ignore les autres. Une **enzyme** transforme une seule sorte de sucre. Un brin d'**ADN** ne s'attache qu'au brin complémentaire. L'évolution a mis des millions d'années à produire cette sélectivité, et le biocapteur l'emprunte.

### Les deux étages

Deux étages. Un **élément de reconnaissance** biologique se lie sélectivement à la molécule recherchée. Un **transducteur** convertit cet événement de liaison en signal — variation de courant, de masse, de couleur, de fluorescence. La sélectivité vient du biologique ; la sensibilité vient du transducteur.

Suivons un test de grossesse. L'urine monte dans une bandelette de papier, comme l'eau dans un buvard. Elle entraîne des anticorps attachés à de minuscules billes colorées. Si l'hormone recherchée est présente, elle s'accroche aux billes. Plus loin, une ligne d'autres anticorps, fixés au papier, retient l'hormone et donc les billes. La couleur s'accumule et la ligne apparaît. Une seconde ligne vérifie que le liquide a bien circulé.

Le capteur de glucose fonctionne autrement. Un filament très fin placé sous la peau porte une enzyme. Elle dégrade le glucose, ce qui libère des électrons. Plus il y a de sucre, plus le courant est fort.

**Pourquoi le glucose et pas le reste.** Le glucose est présent en grande quantité, il varie d'heure en heure et une enzyme bon marché le reconnaît très bien. Aucune autre molécule courante ne réunit ces trois avantages. Une hormone est un million de fois plus rare. Un marqueur d'infarctus ne se mesure utilement qu'au moment de la crise. Quand une entreprise promet « le même capteur pour tout », vérifiez donc ces trois conditions pour chaque molécule citée.

**Une erreur célèbre du raisonnement.** Un test fiable à 99 % est appliqué à une maladie qui touche une personne sur mille. Sur mille personnes, il trouvera la personne malade et désignera à tort une dizaine de bien-portants. Un résultat positif ne signifie alors une maladie qu'une fois sur onze environ. La qualité du capteur ne change rien à cette arithmétique : il faut confirmer.

### À quoi cela sert

Le capteur de glucose porté sur le bras est le plus répandu. Le test de grossesse et le test antigénique en sont deux autres. On en trouve aussi dans le contrôle alimentaire, le suivi de l'eau et la sécurité industrielle.

On obtient une mesure spécifique sans laboratoire, sans préparation lourde et parfois en continu. Cette continuité change le plus les usages : au lieu d'une photographie à l'instant de la prise de sang, on observe une courbe.

### Ce qui bloque encore

**La stabilité de l'élément biologique.** Une enzyme ou un anticorps se dégrade avec le temps, la température et l'usage : la durée de vie utile est souvent le facteur limitant, davantage que la sensibilité. S'y ajoutent **l'encrassement** en milieu réel — protéines et cellules se déposent sur la surface et modifient la réponse — et la difficulté d'obtenir une mesure quantitative stable plutôt qu'une simple détection.

### Conséquences et dépendances

**Ce que cela implique.** Un biocapteur en service dérive, et sa dérive ne se signale pas. En usage ponctuel, on utilise des consommables à usage unique ; en usage continu, il faut une stratégie de recalage — le problème central de la couche, sous une forme biologique.

**De quoi ça dépend.** Le domaine associe la biologie moléculaire, la chimie de surface, la microfabrication et une électronique à faible bruit.

### À ne pas confondre avec

**Les capteurs chimiques**, qui reposent sur une réaction physico-chimique sans élément biologique : moins sélectifs, mais bien plus stables dans le temps.

### Où en est-on à la fin de 2026

Une voie concurrente progresse : au lieu d'un nouveau capteur, un nouveau traitement. Google Research a publié un modèle qui repère des signes d'hypertension à partir des capteurs de pouls et de mouvement d'une montre ordinaire.[^f07-montre] Il ne mesure pas la tension, il l'infère à partir d'indices. C'est utile pour inviter quelqu'un à consulter, et insuffisant pour adapter un traitement. La distinction du chapitre 5 entre mesurer et reconstruire arrive ainsi au poignet.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour quelques applications de masse, 🔬 émergent pour la mesure continue de plusieurs molécules. Des modèles tirent de capteurs ordinaires des indices de santé, sans remplacer une mesure.
>
> 🔄 **À revoir si** un élément de reconnaissance non biologique atteint la sélectivité d'un anticorps avec la stabilité d'un capteur physique.

**Renvois** — Couche : Percevoir · Courant : HealthTech (ch. 35) · Convergences : découverte scientifique (37), biologie programmable (41).

---

## ◆ Capteurs chimiques

*Couche : Percevoir · Nature : famille*

> **En clair.** Un capteur chimique signale la présence d'un gaz ou d'une substance, parce que celle-ci modifie un matériau sensible. Le détecteur de monoxyde de carbone d'un logement est le plus familier.

### Quelques principes simples

**Le capteur électrochimique** laisse le gaz réagir sur une électrode. La réaction produit un petit courant proportionnel à la concentration. C'est le principe des détecteurs de monoxyde de carbone et des éthylotests de bonne qualité.

**L'oxyde métallique chauffé** voit sa résistance électrique changer quand un gaz s'y dépose. Il est très bon marché et réagit à beaucoup de choses, y compris à l'humidité et aux vapeurs de cuisine.

**L'absorption infrarouge** fait passer un rayon dans l'air. Chaque gaz absorbe une couleur infrarouge précise. C'est ainsi que l'on mesure sérieusement le dioxyde de carbone d'une salle de classe.

**Le spectromètre de masse** pèse les molécules une par une après leur avoir donné une charge électrique. C'est la référence des laboratoires et le point de comparaison de tous les autres. Des versions transportables existent, mais elles restent coûteuses.

**Un nez, pas un dictionnaire.** Votre nez possède environ quatre cents types de récepteurs, dont aucun n'est spécifique d'une odeur. C'est leur combinaison qui permet de reconnaître le café. Le nez électronique suit le même principe avec quelques dizaines de capteurs. Il fonctionne bien pour répondre à une question fermée, « ce lot ressemble-t-il aux précédents ? », et beaucoup moins bien pour une question ouverte, « qu'est-ce que cette odeur ? ».

### À quoi cela sert

Le détecteur de monoxyde de carbone de votre logement en est un. L'industrie, le contrôle de l'air, l'agroalimentaire, la recherche de fuites et la sécurité civile en utilisent des milliers.

On déclenche une alerte en quelques secondes, on suit une concentration dans la durée et l'on équipe des sites entiers à faible coût.

### Ce qui bloque encore

**La sélectivité.** Un capteur chimique répond souvent à plusieurs composés à la fois, ce qui produit des fausses alarmes ou masque la cible. La parade consiste à combiner plusieurs capteurs peu sélectifs et à traiter la signature d'ensemble — c'est le principe du « nez électronique » —, ce qui déplace la difficulté vers l'étalonnage et vers la constitution de bases de référence.

### À ne pas confondre avec

**Les biocapteurs**, plus sélectifs et moins stables. **La spectrométrie**, qui identifie par analyse spectrale plutôt que par interaction chimique, avec une sélectivité supérieure et un encombrement sans commune mesure.

### Où en est-on à la fin de 2026

La baisse des prix a surtout multiplié les capteurs de qualité de l'air chez les particuliers et les collectivités. Leur intérêt est réel lorsqu'ils sont nombreux et comparés à une station de référence. Pris isolément, un appareil bon marché réagit aussi à l'humidité et à la température : il montre bien une tendance, et mal une valeur absolue.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Progrès continus sur la miniaturisation et sur le traitement de signatures multi-capteurs.
>
> 🔄 **À revoir si** un capteur miniature atteint une sélectivité comparable à celle d'un instrument de laboratoire.

**Renvois** — Couche : percevoir.

---

## ◆ MEMS avancés

*Couche : Percevoir, Agir · Nature : composant*

> **En clair.** MEMS signifie *Micro-Electro-Mechanical Systems*, systèmes micro-électromécaniques. Ce sont des mécanismes minuscules, avec des ressorts, des masses et des membranes, gravés dans du silicium comme une puce.

### Une mécanique que l'on ne voit pas

Un accéléromètre de téléphone est une minuscule masse de silicium tenue par des lames flexibles. Quand vous bougez, elle se déplace d'une fraction de la taille d'un atome à quelques nanomètres, et l'on mesure ce déplacement par la variation d'une capacité électrique. Un tel objet, produit à des milliards d'exemplaires, est l'une des grandes réussites industrielles de notre époque, et presque personne ne sait qu'il en possède.

### Comment on fabrique un ressort de quelques micromètres

On emploie les méthodes des puces électroniques : on dépose des couches, on dessine un motif avec de la lumière, on creuse. Il y a une étape de plus. Sous la pièce mobile, on a placé une couche que l'on dissout à la fin. La pièce se retrouve suspendue, libre de bouger. Des milliers d'exemplaires sont produits en même temps sur une seule plaque, ce qui explique leur prix.

### Ce que l'on trouve sous ce nom

Les **accéléromètres** et les **gyromètres** sentent le mouvement. Les **microphones** contiennent une membrane qui vibre avec le son. Les **capteurs de pression** servent dans les pneus, les tensiomètres et les altimètres. Les **micromiroirs** orientent la lumière dans les vidéoprojecteurs et certains lidars. Les **filtres** sélectionnent les fréquences radio dans les téléphones. Les **têtes d'imprimante** projettent des gouttes microscopiques.

Un MEMS peut donc être un capteur, qui mesure, ou un **actionneur**, qui agit. C'est pourquoi la fiche porte sur deux couches.

### À quoi cela sert

Un téléphone en contient une dizaine : le microphone, l'accéléromètre qui tourne l'écran, le gyromètre, le baromètre. On en trouve aussi dans les coussins gonflables, les imprimantes, les projecteurs et les filtres radio.

Une mesure physique à un coût unitaire de quelques dizaines de centimes, dans un volume de quelques millimètres cubes — c'est ce qui a rendu possible l'instrumentation de masse.

### Ce qui bloque encore

**La performance plafonne** pour des raisons d'échelle : plus une structure est petite, plus elle est sensible aux effets de surface et au bruit thermique. C'est pourquoi les instruments de haute performance ne sont pas des MEMS agrandis mais des dispositifs de conception entièrement différente. S'y ajoute la sensibilité aux contraintes mécaniques du boîtier, qui provoque une dérive difficile à distinguer d'un signal réel.

### Conséquences et dépendances

**De quoi ça dépend.** Ils dépendent des usines de microélectronique, souvent de générations anciennes, et d'une étape délicate de mise en boîtier sous vide ou sous gaz.

### À ne pas confondre avec

**Les capteurs de haute performance** de même fonction : un gyromètre MEMS et un gyromètre optique portent le même nom de fonction et sont séparés par plusieurs ordres de grandeur de performance et de prix.

### Où en est-on à la fin de 2026

Deux prolongements retiennent l'attention. Les micro-haut-parleurs en silicium arrivent dans des écouteurs, avec une fabrication plus régulière que celle des membranes classiques. Et l'intelligence descend dans le capteur : un petit calculateur logé dans le même boîtier reconnaît seul une marche, une chute ou un mot, sans réveiller le processeur principal. On gagne en autonomie et en vie privée, puisque la donnée brute ne sort plus.

> ⏱ **État au 30/12/2026** — 🏭 déployé, technologie de masse mature.
>
> 🔄 **À revoir si** un procédé compatible avec la microfabrication de masse atteint des performances aujourd'hui réservées aux technologies non-MEMS.

**Renvois** — Couche : Percevoir, Agir · Convergence : intelligence distribuée (38).

---

## ◆◆ Peau électronique et perception tactile

*Couche : Percevoir · Nature : capacité*

> **En clair.** C'est une surface souple couverte de capteurs, qui donne à un robot ou à une prothèse le sens du toucher : la force d'un appui, un glissement, une texture, une chaleur.

### Pourquoi le toucher est si important

Essayez de craquer une allumette avec les doigts engourdis par le froid. Vous voyez parfaitement l'allumette et vous connaissez le geste, mais vous échouez. Il manque l'information du contact. C'est exactement la situation d'un robot équipé d'excellentes caméras : au moment où il saisit l'objet, sa propre main lui cache la vue.

C'est **le verrou identifié de la manipulation robotique**, et l'un des rares cas où l'absence d'un sens explique directement l'échec d'une capacité.

### Les quatre façons de sentir

**La résistance.** Un matériau conducteur mêlé à du caoutchouc laisse mieux passer le courant quand on l'écrase. C'est simple et bon marché, mais peu précis.

**La capacité.** Deux feuilles conductrices séparées par une mousse se rapprochent sous la pression, ce qui change leur propriété électrique. C'est le principe des écrans tactiles, adapté à la mesure d'une force.

**L'optique.** On place une petite caméra derrière un gel souple. Quand le gel touche un objet, il en prend l'empreinte, et la caméra la filme. On lit alors la texture d'un tissu ou le relief d'une pièce de monnaie. Le détail est remarquable, mais le doigt devient volumineux.

**La force dans les articulations.** On ne sent plus la surface, mais l'effort transmis au bras. C'est moins fin et beaucoup plus solide.

**La main comme référence.** La pulpe d'un doigt distingue deux points séparés de deux à trois millimètres et sent une vibration infime. Surtout, elle se répare toute seule. Une peau artificielle n'a pas cette dernière qualité, et c'est elle qui manque le plus. Une solution pragmatique se répand : traiter le bout du doigt comme une pièce d'usure, bon marché, que l'on change comme un pneu.

### À quoi cela sert

Vous rencontrerez le terme à propos des mains robotiques, des prothèses, de la chirurgie assistée et des vêtements instrumentés.

On saisit un objet dont on ignore la masse et la fermeté, on sent le glissement avant la chute, on ajuste la force et l'on manipule sans voir, comme nous le faisons tous en cherchant nos clés dans un sac.

### Ce qui bloque encore

**La durabilité.** Un capteur tactile est, par construction, la partie qui frotte, qui reçoit les chocs et qui s'use. Une peau qui se dégrade produit des mesures fausses sans le signaler. S'y ajoutent le **câblage** — connecter des milliers de points sur une surface souple et mobile est un problème mécanique difficile — et l'absence de standard, qui empêche de mutualiser les données entre plateformes.

### Conséquences et dépendances

**Ce que cela implique.** C'est une capacité où **le verrou n'est pas la sensibilité mais la tenue dans le temps**. Les démonstrations sont convaincantes ; les déploiements butent sur le nombre d'heures de fonctionnement.

**De quoi ça dépend.** Il faut des matériaux souples et résistants, un câblage qui suit les mouvements, une électronique répartie et des modèles capables d'interpréter le toucher.

### À ne pas confondre avec

**Les capteurs de force articulaires**, qui mesurent l'effort global d'un membre et non le contact local — ils ne détectent pas le glissement.

### Où en est-on à la fin de 2026

La valeur se déplace vers la donnée. Des entreprises font porter des gants à capteurs à des ouvriers pour enregistrer ce que ressent une main qui travaille, puis entraînent les robots avec ces enregistrements ; les chapitres 13 et 15 y reviennent.[^f07-genesis] L'absence de format commun reste un obstacle : un gant et une main robotique ne ressentent pas la même chose aux mêmes endroits. L'endurance, critère de révision de cette fiche, n'est toujours pas publiée.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Nombreuses démonstrations, quelques intégrations industrielles, pas de solution dominante.
>
> 🔄 **À revoir si** une peau tactile démontre plusieurs milliers d'heures de fonctionnement sans dérive significative sur une plateforme en exploitation.

**Renvois** — Couche : Percevoir · Convergence : robotique généraliste (36).

---

## ◆◆ La fibre optique comme capteur

*Couche : Percevoir · Nature : capacité*

> **En clair.** Une fibre optique est un fil de verre qui transporte de la lumière. En observant les minuscules reflets qui reviennent en arrière, on peut sentir une vibration, une déformation ou un changement de température en n'importe quel point du câble.

### Comment un câble devient une oreille

Aucun verre n'est parfaitement pur. Tout au long de la fibre, d'infimes irrégularités renvoient un peu de lumière vers le départ, comme la poussière qui rend visible un rayon de soleil. On envoie une impulsion laser et l'on écoute ce retour. Le délai indique d'où vient chaque reflet, sur le même principe que le radar.

Si une pelleteuse creuse à proximité, elle fait vibrer le sol, donc le câble. À cet endroit, les irrégularités se déplacent de quelques milliardièmes de mètre et le reflet change. Un appareil placé à une seule extrémité, l'**interrogateur**, repère le changement et le situe.

### Trois mesures, trois sigles

**Le DAS** (*Distributed Acoustic Sensing*) mesure les vibrations et les sons. **Le DTS** (*Distributed Temperature Sensing*) mesure la température ; il sert à surveiller les câbles électriques et les tunnels. **Le DSS** (*Distributed Strain Sensing*) mesure l'allongement, utile pour un pont ou un barrage. Ces trois mesures exploitent des reflets de nature différente dans le même verre.

**Cinq mille microphones dans un câble.** Dans une fibre de cinquante kilomètres, on sait distinguer ce qui se passe tous les dix mètres : cela revient à disposer cinq mille points d'écoute. La lumière met un demi-millième de seconde pour l'aller-retour, ce qui permet jusqu'à deux mille mesures par seconde en chaque point. On entend donc une pelleteuse, un pas, un train, un petit séisme. Et l'on enregistre plusieurs téraoctets par jour, dont l'essentiel est le bruit de la circulation.

**Une question de vie privée que l'on oublie.** Une fibre de télécommunications passe sous nos rues. Si elle capte les vibrations, elle capte aussi des allées et venues. Aucun visage, aucune parole claire, mais des habitudes. Un opérateur qui ouvre un tel service devrait dire ce qu'il conserve, pendant combien de temps et à quelle finesse.

### À quoi cela sert

On l'emploie le long des oléoducs, des voies ferrées et des clôtures, dans les puits, sur les ouvrages d'art, en sismologie et, de plus en plus, sur les câbles sous-marins.

On dispose d'un capteur continu sur plusieurs dizaines de kilomètres, sans alimentation ni électronique le long du parcours, et souvent sur une fibre déjà posée pour autre chose.

### Ce qui bloque encore

**L'interprétation.** Le système produit un volume considérable de signaux dont l'exploitation exige de distinguer un événement pertinent d'un bruit ambiant — travaux, trafic, météo. C'est un problème de classification, et il conditionne l'utilité entière du dispositif. S'y ajoutent le coût de l'interrogateur et la difficulté de localiser précisément un événement en trois dimensions.

### Conséquences et dépendances

**Ce que cela implique.** C'est un exemple net d'une technologie dont **le verrou n'est pas dans le capteur mais dans le traitement**, et dont l'infrastructure était déjà là. Le déploiement dépend donc du coût du calcul et de la disponibilité de données annotées, non de la physique.

**De quoi ça dépend.** Le dispositif dépend d'un laser très stable, d'un appareil de lecture encore coûteux, d'un accès à la fibre, d'un stockage important et de données annotées pour entraîner la classification.

### À ne pas confondre avec

**Les réseaux de Bragg**, qui utilisent des fibres spécialement gravées pour mesurer en des points définis — mesure ponctuelle et précise, contre mesure continue et statistique.

### Où en est-on à la fin de 2026

La surveillance des câbles sous-marins est devenue l'usage le plus visible, sous l'effet des coupures suspectes en Baltique et des lois plus sévères qui ont suivi.[^f07-cables] L'attrait est évident : l'infrastructure à protéger est elle-même le capteur, et l'on peut entendre une ancre qui racle avant qu'elle n'arrache. Encore faut-il qu'un navire soit assez près pour intervenir, ce que la fibre ne règle pas.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans plusieurs secteurs, en croissance, avec la protection des câbles sous-marins pour moteur récent. Le coût de lecture et la classification restent les facteurs limitants.
>
> 🔄 **À revoir si** l'interrogateur descend à un coût permettant l'équipement systématique de réseaux de télécommunications existants.

**Renvois** — Couche : Percevoir · Convergence : intelligence distribuée (38).

---

## ◆ Détection radiologique

*Couche : Percevoir · Nature : famille*

> **En clair.** Certains atomes instables émettent des rayonnements invisibles et parfois dangereux. La détection radiologique les repère, mesure leur intensité et, avec de bons instruments, identifie l'atome qui les émet.

### Ce que l'on cherche à mesurer

Un atome **radioactif** se transforme en éjectant une particule ou un rayon. On distingue les rayons **alpha**, arrêtés par une feuille de papier, **bêta**, arrêtés par une plaque de métal, et **gamma**, très pénétrants. Les **neutrons** forment un cas à part et signalent souvent une matière nucléaire. Ces rayonnements sont dits **ionisants** parce qu'ils arrachent des électrons à la matière qu'ils traversent, y compris à nos cellules.

Trois unités reviennent. Le **becquerel** compte les transformations par seconde. Le **gray** mesure l'énergie déposée dans la matière. Le **sievert** estime l'effet sur le corps. En France, une personne reçoit en moyenne quelques millisieverts par an, pour l'essentiel d'origine naturelle et médicale.

### Trois types d'instruments

**Le compteur Geiger** contient un gaz qui devient brièvement conducteur au passage d'un rayon. Il émet un « clic ». Il compte, sans dire de quoi il s'agit.

**Le scintillateur** est un cristal qui produit un éclair de lumière. L'intensité de l'éclair indique l'énergie du rayon, ce qui aide à reconnaître la source.

**Le semi-conducteur**, en germanium ou en tellurure de cadmium et de zinc, mesure cette énergie avec finesse. Le germanium est le plus précis et doit être refroidi.

**La distinction entre détecter et identifier.** Détecter un rayonnement est relativement simple ; déterminer quel isotope l'émet exige une résolution spectrale que seuls certains détecteurs offrent, souvent au prix d'un refroidissement. S'y ajoute le compromis entre sensibilité et encombrement : un détecteur sensible est un détecteur volumineux, parce qu'il faut de la matière pour arrêter le rayonnement.

**Détecter n'est pas alerter.** Un portique placé à l'entrée d'une déchetterie sonne régulièrement : pour un patient qui sort d'un examen de médecine nucléaire, pour un lot de carrelage, pour des bananes en grande quantité, riches en potassium. Tous ces rayonnements sont réels et banals. L'instrument qui identifie l'isotope vaut donc bien plus que celui qui crie plus fort. Sans lui, les agents finissent par ignorer l'alarme.

### À quoi cela sert

La sûreté nucléaire, les hôpitaux, la recherche, le contrôle des soudures sur les canalisations et la surveillance des ports et des frontières l'utilisent quotidiennement.

On contrôle un site, on suit un patient traité, on vérifie une soudure sans la couper et l'on repère une source égarée dans un chargement de ferraille.

### À ne pas confondre avec

**La dosimétrie**, qui mesure une exposition cumulée pour la protection des personnes, et non la présence instantanée d'une source.

### Où en est-on à la fin de 2026

Les détecteurs à semi-conducteurs qui fonctionnent sans refroidissement gagnent du terrain dans l'imagerie médicale et les appareils portables. Leur prix tient à la difficulté de produire de grands cristaux sans défaut. La relance du nucléaire décrite au chapitre 22 entretient la demande, tant pour l'exploitation des sites que pour le démantèlement.

> ⏱ **État au 30/12/2026** — 🏭 déployé, domaine mature. Progrès sur les détecteurs à semi-conducteurs fonctionnant sans refroidissement.
>
> 🔄 **À revoir si** un détecteur à résolution spectrale fonctionnant à température ambiante atteint un coût de série.

**Renvois** — Couche : percevoir.

---

## ◆◆ Perception distribuée

*Couche : Percevoir, Relier · Nature : système*

> **En clair.** Au lieu d'un seul capteur excellent, on emploie un grand nombre de capteurs ordinaires placés à des endroits différents et l'on assemble ce qu'ils voient en une seule description.

### Pourquoi plusieurs regards valent mieux qu'un

Un vigile placé à une fenêtre ne voit pas ce qui se passe derrière le bâtiment, même avec d'excellentes jumelles. Quatre personnes munies de téléphones, une à chaque angle, couvrent tout. C'est un changement d'architecture et non de technologie : **la question devient combien de capteurs médiocres valent un capteur excellent, et à quelles conditions**.

**Quand la quantité vaut la qualité.** Si cent thermomètres se trompent chacun d'un degré, au hasard et indépendamment, leur moyenne se trompe d'un dixième de degré. C'est l'effet recherché. Mais si tous sont posés au soleil, ils se trompent ensemble, et la moyenne garde l'erreur entière. La formule est la même, et l'indépendance fait toute la différence. Avant de multiplier les capteurs, cherchez donc ce qu'ils ont en commun : le fabricant, l'alimentation, l'emplacement, la mise à jour logicielle.

### Les trois problèmes à résoudre

**Se mettre d'accord sur l'endroit.** Chaque capteur décrit le monde depuis sa propre position. Il faut convertir toutes les observations dans un même repère. C'est le **recalage**.

**Se mettre d'accord sur l'instant.** Une voiture roule à 90 km/h, soit 25 mètres par seconde. Si deux caméras ont un dixième de seconde d'écart, elles la placent à 2,5 mètres d'intervalle. On croira voir deux voitures.

**Se mettre d'accord sur l'objet.** Le point vu par le premier capteur et la tache vue par le deuxième sont-ils la même chose ? C'est l'**association**. Une erreur crée des objets fantômes ou en fait disparaître de vrais.

Le calcul peut se faire en un point central, ce qui est plus simple, ou être réparti entre les capteurs, ce qui résiste mieux à la perte de l'un d'eux.

**L'exemple des téléphones.** Des millions de téléphones posés sur des tables forment déjà un réseau de détection des séismes. Chacun est un très mauvais sismomètre. Leur nombre et leur dispersion permettent pourtant de déclencher une alerte quelques secondes avant l'arrivée des secousses les plus fortes, là où aucun réseau officiel n'existe.

### À quoi cela sert

Le terme apparaît à propos des véhicules qui échangent leurs observations, des flottes de robots, des exploitations agricoles, des réseaux d'alerte sismique, de la défense et des villes équipées de capteurs.

On voit au-delà de l'horizon d'un capteur unique, on observe le même objet sous plusieurs angles, on conserve une vision quand un nœud tombe en panne et l'on remplace un appareil coûteux par beaucoup d'appareils simples.

### Ce qui bloque encore

**La datation.** Combiner des observations suppose de savoir précisément quand chacune a été prise ; une erreur de datation produit une erreur de fusion qui ressemble à une erreur de mesure. Cela renvoie directement à la dépendance temporelle décrite au chapitre 6. S'y ajoutent la bande passante, l'énergie des nœuds, et **la confiance** : un nœud compromis injecte des observations authentiques et fausses.

### Conséquences et dépendances

**Ce que cela implique.** La perception distribuée **ajoute ses propres modes de défaillance** — elle n'additionne pas seulement des qualités. Une fusion bien réglée produit une estimation plus précise et une incertitude annoncée plus faible ; si cette incertitude est sous-estimée, le système devient confiant à tort, ce qui est plus dangereux qu'un système incertain.

**De quoi ça dépend.** Elle repose sur une heure commune, des liaisons, de l'énergie en chaque point, une convention sur la forme des observations et un moyen de savoir quels nœuds méritent confiance.

### À ne pas confondre avec

**La fusion de capteurs** sur une même plateforme, où le recalage est un problème de conception résolu une fois. Ici, les nœuds sont indépendants, mobiles, de qualités inégales et parfois non fiables.

### Où en est-on à la fin de 2026

La défense accélère le domaine, face à des objets petits, nombreux et bas que nul radar isolé ne suit bien. Associer radars, caméras et microphones bon marché devient la réponse habituelle à la menace des drones. Le civil bute sur une autre difficulté, plus politique : relier des caméras existantes à un traitement commun change leur nature. La proposition d'expérimenter la reconnaissance faciale dans les transports franciliens en donne la mesure :[^f07-transports] les capteurs sont déjà là, et c'est le traitement qui fait débat.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Déployée dans des périmètres maîtrisés et en forte demande contre les drones ; la confiance entre nœuds hétérogènes et l'acceptabilité du traitement commun restent ouvertes.
>
> 🔄 **À revoir si** un mécanisme d'attestation au niveau du capteur devient déployable à grande échelle, ce qui rendrait traitable la question de la confiance entre nœuds.

**Renvois** — Couche : Percevoir, Relier · Convergences : intelligence distribuée (38), découverte scientifique (37) · Voir aussi : identité machine (ch. 29).

[^f07-qctrl]: The Quantum Insider, [l'essai en mer de Q-CTRL](https://thequantuminsider.com/2026/08/27/q-ctrl-demonstrates-gps-free-quantum-gravimetric-navigation-demonstration-in-maritime-field-trial/), août 2026.
[^f07-ieee]: IEEE Spectrum, [un gravimètre quantique à bord d'un navire australien](https://spectrum.ieee.org/quantum-gravity-sensor).
[^f07-japon]: Zone Militaire, [des capteurs quantiques sur drones au Japon](https://www.opex360.com/2026/09/13/le-japon-veut-equiper-des-drones-avec-des-capteurs-quantiques-pour-mieux-detecter-les-sous-marins/), septembre 2026.
[^f07-montre]: The Decoder, [l'hypertension repérée par une montre ordinaire](https://the-decoder.com/googles-ai-detects-high-blood-pressure-from-a-regular-smartwatch-without-a-cuff/), novembre 2026.
[^f07-genesis]: ActuIA, [Genesis AI et les robots Eno](https://www.actuia.com/actualite/genesis-ai-leve-500-millions-de-dollars-pour-mettre-ses-robots-eno-a-lusine/), novembre 2026.
[^f07-cables]: The Record, [les peines proposées au Royaume-Uni contre le sabotage de câbles](https://therecord.media/uk-undersea-cables-sabotage-new-sentencing-guidelines), octobre 2026.
[^f07-transports]: Clubic, [la reconnaissance faciale envisagée dans les transports franciliens](https://www.clubic.com/actualite-641338-valerie-pecresse-veut-tester-la-reconnaissance-faciale-dans-les-transports-a-paris.html), novembre 2026.

---
