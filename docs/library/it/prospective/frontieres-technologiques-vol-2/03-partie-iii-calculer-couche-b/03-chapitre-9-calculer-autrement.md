---
title: Chapitre 9 — Calculer autrement
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie III — Calculer (couche B)
  - index.md
---

Le chapitre 8 améliorait les puces électroniques sans changer leur principe. Celui-ci en change un élément essentiel : la lumière à la place du courant, une grandeur continue à la place des 0 et des 1, des impulsions à la place d'une horloge, un froid extrême à la place de la température ambiante.

Ces idées sont anciennes, parfois plus que l'ordinateur moderne. Elles fonctionnent en laboratoire. Ce qui leur manque est rarement la physique. Il leur manque des outils de conception, des programmes, des méthodes de test, des ingénieurs formés et des clients prêts à tout recommencer. Gardez cette observation en tête : elle éclaire chacune des six fiches.

---

## ◆◆◆ Photonique intégrée

*Couche : Calculer, Relier · Nature : composant*

> **En clair.** C'est l'art de fabriquer sur une puce des circuits où circule de la lumière au lieu du courant. On s'en sert surtout pour transporter des données entre deux puces, plus vite et avec moins d'énergie qu'avec du cuivre.

Elle attaque le coût du déplacement des données à courte distance, et elle est passée récemment du laboratoire à la production en volume.

### De la fibre optique à la puce

Internet voyage déjà sous forme de lumière : une fibre de verre relie les continents. À l'arrivée, un appareil convertit cette lumière en courant électrique, et le reste du trajet se fait dans du cuivre. La photonique intégrée pousse la lumière plus loin, jusque dans l'équipement, et bientôt jusqu'au bord du processeur.

Un signal rapide s'affaiblit dans un câble de cuivre d'autant plus vite que son débit augmente. À très haut débit, deux ou trois mètres suffisent à l'effacer. On peut l'amplifier en chemin, et l'on paie alors en électricité et en chaleur. La lumière, elle, traverse des centaines de mètres sans perte sensible. Il suffit donc que la conversion coûte assez peu pour que l'optique devienne préférable à toutes les distances utiles d'une salle machine.

### Comment ça fonctionne

Une puce photonique contient des équivalents optiques des composants habituels.

- **Le guide d'onde** est le fil. C'est un ruban de silicium entouré de verre. La lumière reste prisonnière du silicium par réflexion, comme dans une fibre.
- **Le modulateur** est l'interrupteur. Il laisse passer ou bloque la lumière des milliards de fois par seconde, ce qui écrit les 1 et les 0.
- **Le multiplexeur** réunit plusieurs couleurs dans le même guide. Chaque couleur porte son propre message. C'est comme si une route laissait passer dix voitures exactement au même endroit, parce qu'elles sont de couleurs différentes.
- **Le détecteur** reconvertit la lumière en courant.
- **Le laser** fournit la lumière. C'est la pièce délicate, car le silicium émet très mal. On rapporte donc un laser fait d'un autre matériau, souvent du phosphure d'indium.

La lumière ne dissipe pas dans le guide comme un courant dans un conducteur. Plusieurs longueurs d'onde peuvent coexister dans le même guide, multipliant la capacité. Et la consommation d'une liaison optique dépend peu de la distance, contrairement à une liaison électrique.

### L'optique co-packagée

Aujourd'hui, la conversion se fait le plus souvent dans un module que l'on enfiche à l'avant de l'équipement. Le signal parcourt encore plusieurs dizaines de centimètres de cuivre. L'**optique co-packagée** (*co-packaged optics*, CPO) place le convertisseur dans le même boîtier que la puce.

**Le gain à l'échelle d'un site.** Selon Nvidia, une liaison optique intégrée consomme environ 5 watts par port, contre 25 pour un module enfichable.[^f09-nvidia] Un grand site en compte plusieurs centaines de milliers. Avec 400 000 ports, l'économie atteint huit mégawatts, soit la consommation d'une petite ville. Ces chiffres sont ceux du vendeur, mais ils expliquent à eux seuls l'intérêt des acheteurs.

**Le prix de l'intégration.** Un module enfichable en panne se remplace en une minute. Une optique soudée à côté du processeur, non. Les concepteurs ont donc placé la source laser, pièce la plus fragile, dans un boîtier séparé que l'on peut changer. Ce détail d'architecture a rendu la technologie acceptable pour les exploitants.

### À quoi cela sert

Les centres de calcul en sont le premier utilisateur. Elle sert aussi aux télécommunications, à certains lidars, aux capteurs médicaux, aux instruments de mesure et aux ordinateurs quantiques.

Elle remplace des liaisons électriques par des liaisons optiques à l'intérieur des équipements, là où la densité et la consommation deviennent limitantes. Ce déplacement est récent, l'optique ayant longtemps été réservée aux longues distances.

### Ce qui bloque encore

**Le seuil de conversion.** Passer de l'électronique à l'optique et revenir coûte de l'énergie et du temps. En dessous d'une certaine distance et d'un certain débit, ce coût dépasse le gain du transport optique. **C'est ce seuil qui détermine où la photonique gagne**, et il se déplace à mesure que les composants s'améliorent — c'est la grandeur à surveiller.

S'y ajoutent l'intégration de la source laser, la sensibilité en température, et l'alignement optique, qui exige des précisions submicrométriques en assemblage.

### Conséquences et dépendances

**Ce que cela implique.** La photonique **n'est pas une alternative au calcul électronique** : c'est une technologie d'interconnexion qui repousse un mur. Elle gagne progressivement du terrain vers l'intérieur des systèmes, et sa progression se mesure par une distance décroissante — celle en dessous de laquelle l'électrique reste préférable.

**De quoi ça dépend.** Elle repose sur les usines de microélectronique, sur des lasers fabriqués dans un autre matériau que le silicium, sur un alignement très fin des fibres et sur des méthodes de test optique encore lentes.

### À ne pas confondre avec

**Le calcul photonique**, traité séparément : effectuer l'opération dans le domaine optique est un problème entièrement différent de transporter l'information optiquement.

### Où en est-on à la fin de 2026

L'optique co-packagée est entrée en production. Nvidia déclare ses commutateurs réseau de ce type en pleine production et cite CoreWeave, Lambda, Meta, Microsoft et Oracle parmi les premiers utilisateurs.[^f09-nvidia] Il s'agit pour l'instant de relier des équipements entre eux. Relier directement les processeurs par la lumière, dans la même baie, est l'étape suivante, et la condition de révision de cette fiche la vise.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les liaisons de centre de calcul, y compris l'optique co-packagée dans les commutateurs réseau, en production depuis 2026. L'intégration directe aux accélérateurs reste 🔬 émergente.
>
> 🔄 **À revoir si** l'optique co-packagée devient l'architecture par défaut des accélérateurs de grande taille.

**Renvois** — Couche : Calculer, Relier · Convergence : énergie et calcul (40).

---

## ◆◆ Calcul photonique

*Couche : Calculer · Nature : capacité*

> **En clair.** Ici, la lumière ne transporte pas seulement les données : elle effectue le calcul. On fait passer des rayons à travers un dispositif, et le résultat se lit à la sortie.

### Comment la lumière peut-elle calculer ?

Prenez une lampe dont l'intensité vaut 8 et un verre fumé qui laisse passer la moitié de la lumière. À la sortie, vous lisez 4. Vous venez de multiplier 8 par 0,5. Dirigez maintenant plusieurs faisceaux vers le même détecteur : il additionne leurs intensités. Multiplier et additionner, c'est exactement ce que demande un réseau de neurones.

Un dispositif réel utilise des centaines de guides de lumière qui se croisent. À chaque croisement, on règle la proportion de lumière qui passe d'un côté ou de l'autre. L'ensemble réalise une multiplication de matrices en une seule traversée, soit en moins d'un milliardième de seconde.

**L'arithmétique du chaînage.** Supposons que l'opération optique soit gratuite, mais que chaque passage de l'électricité à la lumière et retour coûte une unité d'énergie. Si l'on calcule mille multiplications par aller-retour, le coût se dilue. Si l'on n'en fait que dix, il domine tout. Un système photonique doit donc être grand et bien rempli. Or plus une matrice optique est grande, plus ses défauts s'accumulent. Tout le domaine cherche le point d'équilibre entre ces deux tendances.

### À quoi cela sert

Le terme apparaît dans des annonces de jeunes entreprises, dans les revues scientifiques et, souvent à tort, dans des articles qui parlent en réalité de liaisons optiques.

Un débit d'opérations très élevé sur des calculs réguliers, avec une consommation potentiellement très inférieure.

### Ce qui bloque encore

**Les mêmes trois obstacles que le calcul analogique**, dont il est une variante physique : la **précision** est limitée et sensible aux conditions ; la **conversion** aux entrées et sorties consomme et peut annuler le gain ; et il n'existe **aucune mémoire optique** pratique, ce qui oblige à revenir dans le domaine électronique entre les étapes.

Ce dernier point est décisif : le calcul photonique excelle sur une opération isolée et perd son avantage dès qu'il faut chaîner.

### Conséquences et dépendances

**Ce que cela implique.** L'approche vise des niches où le motif de calcul est fixe, régulier et tolérant à l'imprécision. Elle ne vise pas le remplacement d'un processeur.

**De quoi ça dépend.** Il dépend de la photonique intégrée, de convertisseurs rapides et sobres, d'un contrôle fin de la température et d'un logiciel qui découpe un calcul entre l'optique et l'électronique.

### À ne pas confondre avec

**La photonique intégrée**, qui transporte. La confusion est fréquente et coûteuse : la première est déployée, le second est prospectif.

### Où en est-on à la fin de 2026

Des produits sortent des laboratoires. L'entreprise chinoise Lightelligence a montré un système en usage réel de contrôle d'accès et annoncé une puce à matrice optique de 256 par 256 destinée à l'inférence.[^f09-light] Une équipe européenne a présenté un processeur photonique logé dans une baie standard et pilotable avec un outil courant d'apprentissage.[^f09-enlightra] Aucun de ces travaux ne donne encore la comparaison demandée par la condition de révision : une charge complète, conversions incluses, face à un accélérateur électronique récent.

> ⏱ **État au 30/12/2026** — 🔭 prospectif, avec davantage de démonstrateurs et quelques produits de niche. Pas de comparaison indépendante sur une charge complète.
>
> 🔄 **À revoir si** un système photonique démontre un avantage net sur une charge complète — et non sur une opération isolée — conversions comprises.

**Renvois** — Couche : Calculer · Convergence : énergie et calcul (40).

---

## ◆◆◆ Neuromorphique

*Couche : Calculer · Nature : famille*

> **En clair.** Une puce neuromorphique s'inspire de l'organisation du cerveau. Elle est faite de nombreuses petites unités qui ont chacune leur mémoire, communiquent par brèves impulsions et restent au repos tant que rien ne se passe.

Le terme est employé pour des objets très différents, et l'approche attaque simultanément les deux contraintes de la couche : le déplacement des données et l'énergie.

### Ce que l'on emprunte au cerveau

Un **neurone** reçoit des impulsions d'autres neurones par des connexions appelées **synapses**. Il les accumule. Quand le total dépasse un seuil, il envoie à son tour une impulsion et remet son compteur à zéro. Le reste du temps, il ne fait rien.

Les réseaux de neurones de l'IA courante portent le même nom mais ont oublié ces deux détails. Ils n'ont ni impulsion ni repos : à chaque étape, tous les neurones calculent, même pour répondre zéro. Les puces neuromorphiques reviennent au modèle d'origine.

### Trois principes, que l'on peut adopter séparément

**Chaque unité garde sa mémoire.** Les réglages d'un neurone sont stockés à côté de lui. On ne fait plus traverser la puce aux données.

**Les unités échangent des impulsions.** Elles ne transmettent pas un nombre mais un bref signal. L'information tient au moment où il arrive et à sa fréquence. On parle de **réseaux de neurones à impulsions** (*spiking neural networks*, SNN).

**Il n'y a pas d'horloge commune.** Une unité ne travaille que si elle reçoit quelque chose. Le terme technique est **asynchrone**.

Certaines puces n'appliquent que le premier principe et se disent pourtant neuromorphiques, d'où la confusion. Les plus connues dans la recherche sont TrueNorth d'IBM, présentée en 2014, Loihi d'Intel et SpiNNaker, de l'université de Manchester.

**L'exemple d'une sonnette.** Un détecteur doit reconnaître un bris de verre, et reste silencieux 99,99 % du temps. Un processeur classique échantillonne et calcule des milliers de fois par seconde pour conclure qu'il ne se passe rien. Une puce événementielle attend. Seul un bruit déclenche une activité, et seules les parties concernées consomment. L'écart peut alors atteindre un facteur cent. Appliquez la même puce à un flux vidéo où tout bouge, et l'avantage fond. Le critère de choix est donc la rareté des événements, pas la modernité du principe.

**Une comparaison à manier avec prudence.** On cite souvent les vingt watts du cerveau humain. Le chiffre est juste, la conclusion ne l'est pas toujours. Le cerveau n'exécute pas les mêmes calculs qu'un centre de données, et l'on ne sait pas laquelle de ses propriétés explique sa sobriété.

### À quoi cela sert

Vous rencontrerez le terme dans les capteurs intelligents, les prothèses auditives expérimentales, la surveillance vibratoire, la robotique et les grands programmes de recherche sur le cerveau.

On traite un signal en continu avec une consommation minime. Cela convient à une détection permanente sur pile, au traitement des caméras événementielles et à la reconnaissance de motifs simples dans un son ou une vibration.

### Ce qui bloque encore

**L'entraînement.** Les méthodes qui ont fait le succès de l'apprentissage profond supposent des grandeurs continues et différentiables ; les impulsions ne le sont pas. On contourne par conversion depuis un réseau classique, au prix d'une partie du gain, ou par des méthodes spécifiques encore moins matures.

S'y ajoute **l'absence complète d'écosystème** : outils, formats, jeux de données, métriques et compétences ont tous été construits pour le paradigme dominant.

### Conséquences et dépendances

**Ce que cela implique.** C'est l'entrée qui illustre le mieux l'observation d'ouverture du chapitre : **le verrou n'est pas physique, il est écosystémique.** Les composants existent et fonctionnent ; ce qui manque est tout ce qui permettrait de les utiliser sans être spécialiste.

**De quoi ça dépend.** La filière dépend de capteurs adaptés, de méthodes d'entraînement propres et surtout d'un environnement logiciel commun, que chaque fabricant construit encore dans son coin.

### À ne pas confondre avec

**Les réseaux de neurones artificiels courants**, qui s'exécutent sur du matériel conventionnel et n'ont d'inspiration biologique que le nom. **Le calcul analogique**, avec lequel le neuromorphique se combine souvent sans se confondre.

### Où en est-on à la fin de 2026

Quelques composants sont réellement vendus, par exemple chez BrainChip et Innatera, pour des capteurs à très faible consommation.[^f09-peddie] Ils occupent le terrain prévu : un signal rare, une petite pile, une décision simple. L'entraînement reste le verrou, et les comparaisons entre puces demeurent difficiles, faute de mesure commune.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Des composants commerciaux existent pour les capteurs à très faible consommation ; l'entraînement et l'absence de mesure commune freinent le reste.
>
> 🔄 **À revoir si** une méthode d'entraînement native atteint des performances comparables au paradigme dominant sur une tâche de référence reconnue.

**Renvois** — Couche : Calculer · Convergence : intelligence distribuée (38) · Voir aussi : caméras événementielles (ch. 6).

---

## ◆◆ Calcul analogique

*Couche : Calculer · Nature : capacité*

> **En clair.** Un ordinateur numérique compte. Un calculateur analogique mesure. Il représente un nombre par une grandeur physique, comme une tension, et laisse les lois de la physique produire le résultat.

### Compter ou mesurer

Pour additionner 3 et 5 avec un boulier, on compte des perles. Pour les additionner avec des verres d'eau, on verse 3 centilitres, puis 5, et on lit le niveau. La seconde méthode est immédiate, mais la réponse n'est jamais exactement 8. Un peu d'eau reste au fond du verre, et l'œil hésite sur la graduation.

**Une machine à prévoir les marées.** Au XIXe siècle, on calculait les marées avec des poulies et des fils. Chaque poulie représentait l'influence d'un mouvement astronomique, et le fil additionnait le tout. La machine traçait en quelques heures une année de prévisions. Elle était rapide, élégante et parfaitement incapable de faire autre chose. Le calcul analogique garde ces trois qualités, et la troisième explique la victoire du numérique.

Dans un circuit, deux courants qui se rejoignent dans un fil s'additionnent d'eux-mêmes. Il n'y a ni instruction, ni horloge, ni transistor qui bascule des dizaines de fois. C'est ce qui rend la méthode si économe.

### Pourquoi le numérique a gagné

Le numérique n'est pas plus fidèle que l'analogique : il est **plus stable**. En ne conservant que deux niveaux largement séparés, il recopie l'information à l'identique indéfiniment, tant que le bruit reste sous le seuil de décision. L'analogique renonce à cette protection : chaque étape ajoute du bruit, et les erreurs s'accumulent.

La photocopie donne une bonne image de la différence. Photocopiez une photo, puis la photocopie, puis la photocopie de la photocopie : l'image se dégrade. Recopiez un numéro de téléphone cent fois : il reste exact, parce qu'un 7 un peu tordu est toujours lu comme un 7.

### À quoi cela sert

Il est présent partout sans porter ce nom : la radio de votre téléphone filtre et amplifie en analogique avant toute numérisation. Comme méthode de calcul, il réapparaît dans des puces d'inférence pour appareils à piles.

Une efficacité énergétique très supérieure sur des opérations simples et massivement répétées.

### Ce qui bloque encore

**La précision et sa non-reproductibilité.** Deux exemplaires du même circuit ne donnent pas exactement le même résultat — variations de fabrication, dérive en température, vieillissement. Cela impose un étalonnage par exemplaire, complique le test, et rend délicate toute qualification. C'est la contrainte que le volume 1 identifiait comme propre à cette famille.

### Conséquences et dépendances

**Ce que cela implique.** L'analogique revient là où **l'imprécision est tolérable et l'énergie critique** — c'est-à-dire dans une partie de l'inférence embarquée. Il ne revient pas dans le calcul exact, et cette frontière est stable.

**De quoi ça dépend.** Il dépend de composants stables dans le temps, de procédures d'étalonnage rapides et de concepteurs expérimentés, une compétence devenue rare.

### À ne pas confondre avec

**La faible précision numérique**, qui est un choix reproductible et contrôlé.

### Où en est-on à la fin de 2026

L'intérêt demeure concentré sur les très petits modèles embarqués et sur les étages d'entrée des capteurs, où le signal est déjà analogique et où l'on évite une conversion. Aucune méthode d'étalonnage automatique n'a encore rendu ces puces interchangeables à l'échelle d'une grande série.

> ⏱ **État au 30/12/2026** — 🔬 émergent, essentiellement sous la forme du calcul en mémoire.
>
> 🔄 **À revoir si** une technique d'étalonnage automatique rend les performances reproductibles à l'échelle d'une production de série.

**Renvois** — Couche : calculer.

---

## ◆ Calcul supraconducteur

*Couche : Calculer · Nature : famille*

> **En clair.** À très basse température, certains métaux n'opposent plus aucune résistance au courant. On peut en faire des circuits de calcul extrêmement rapides et très économes. Il faut malheureusement une grosse machine pour les garder froids.

### Le phénomène

Dans un fil ordinaire, les électrons se cognent aux atomes et perdent de l'énergie. C'est pour cela que votre chargeur est tiède. Dans un **supraconducteur** refroidi sous une température précise, les électrons s'associent par paires et avancent sans frottement. Un courant lancé dans un anneau peut y tourner pendant des années. La fiche du chapitre 19 décrit les matériaux ; celle-ci s'intéresse au calcul.

### L'interrupteur de Josephson

Séparez deux supraconducteurs par une couche isolante de quelques atomes d'épaisseur. Les paires d'électrons la traversent quand même, par un effet quantique. Cette **jonction Josephson** bascule en un millième de milliardième de seconde. En la plaçant dans une boucle, on peut y enfermer ou en libérer une quantité minimale de magnétisme. Sa présence représente un 1, son absence un 0. Cette famille de circuits se nomme **RSFQ** ou **SFQ** (*single flux quantum*).

Ces mêmes jonctions servent à fabriquer certains qubits, dans les ordinateurs quantiques du chapitre suivant. Il ne faut pas confondre les deux usages. Ici, le calcul est ordinaire, avec des 0 et des 1.

**La facture du froid.** Évacuer un watt de chaleur à quatre kelvins demande en pratique plusieurs centaines de watts à température ambiante. Un circuit supraconducteur doit donc être plusieurs centaines de fois plus sobre que son concurrent pour seulement arriver à égalité. Certains y parviennent sur le papier. Il faut ensuite payer la mémoire, les câbles qui entrent dans l'enceinte et la chaleur qu'ils y apportent.

### À quoi cela sert

Il sert dans des instruments de mesure extrêmes, dans des détecteurs astronomiques et dans des projets d'électronique de contrôle pour ordinateurs quantiques.

Des commutations à plusieurs dizaines de milliards par seconde, pour une énergie par opération des centaines ou des milliers de fois plus faible que celle d'un transistor, avant de compter le refroidissement.

### Ce qui bloque encore

**Le refroidissement.** Ces circuits fonctionnent à quelques kelvins ; l'énergie dépensée pour les maintenir à cette température dépasse largement celle qu'ils économisent, sauf à très grande échelle. S'y ajoutent l'absence de mémoire dense compatible et un écosystème inexistant.

### À ne pas confondre avec

**Le calcul quantique à supraconducteurs**, qui utilise des circuits similaires mais pour un tout autre principe — il s'agit ici de logique classique très rapide, pas de qubits.

### Où en est-on à la fin de 2026

La condition de révision mérite l'attention. Les ordinateurs quantiques à supraconducteurs imposent déjà des installations de froid de grande taille, au point que les États-Unis ont ajouté en décembre 2026 certains équipements de refroidissement à leurs contrôles à l'exportation.[^f09-froid] L'électronique supraconductrice pourrait y trouver sa première place utile : commander des qubits depuis l'intérieur de l'enceinte, là où le froid est déjà payé.

> ⏱ **État au 30/12/2026** — 🔭 prospectif. Domaine de recherche ancien, applications limitées à l'instrumentation.
>
> 🔄 **À revoir si** la cryogénie devient de toute façon nécessaire à grande échelle pour une autre raison — le coût du refroidissement serait alors déjà payé.

**Renvois** — Couche : calculer.

---

## ◆ Architectures non von Neumann

*Couche : Calculer · Nature : cadrage*

> **En clair.** L'expression désigne toutes les machines qui ne séparent pas la mémoire et le calcul comme le fait un ordinateur classique. Elle dit ce que ces machines ne sont pas, sans dire ce qu'elles sont.

### Ce qu'est une architecture de von Neumann

En 1945, le mathématicien John von Neumann a décrit une machine en trois blocs : une mémoire qui contient à la fois les données et le programme, une unité qui calcule, et une unité qui lit les instructions l'une après l'autre. Presque tous les ordinateurs construits depuis suivent ce plan. Son avantage est la souplesse : pour changer d'usage, il suffit de charger un autre programme. Son défaut est le couloir unique entre la mémoire et le calcul, où tout se bouscule.

### Ce que l'on range sous l'étiquette

- **Le calcul en mémoire** supprime le couloir (chapitre 8).
- **Le neuromorphique** répartit la mémoire et réagit à des événements.
- **Le flot de données** (*dataflow*) supprime la liste d'instructions. Chaque opération se déclenche dès que ses données arrivent, comme sur une chaîne de montage.
- **Le quantique et l'analogique** changent la nature même du calcul.

**C'est un terme fourre-tout**, défini par ce qu'il n'est pas. Il recouvre le calcul en mémoire, le neuromorphique, les architectures à flot de données et plusieurs autres approches qui n'ont en commun ni leurs principes, ni leurs verrous, ni leurs applications.

**Une traduction à garder en poche.** Quand un document parle d'« architecture non von Neumann », remplacez l'expression par l'une de ces quatre questions. Le calcul se fait-il dans la mémoire ? L'activité est-elle déclenchée par des événements ? Les données circulent-elles dans un circuit fixe, sans suite d'instructions ? Le modèle est-il gravé dans la puce ? Si l'auteur ne sait pas répondre, le mot servait de décor.

**Ce qu'il vous fait manquer.** **Lequel des trois murs est attaqué.** Chaque approche vise une contrainte précise — le déplacement, l'énergie, ou la nature du problème. Le terme générique efface cette distinction, qui est la seule qui compte.

### À ne pas confondre avec

Une famille technologique. Employé dans une phrase du type « les architectures non von Neumann vont remplacer », le terme ne désigne rien de vérifiable.

> ⏱ **État au 23/08/2026** — sans objet : cadrage et non technologie.

**Renvois** — Couche : calculer.

[^f09-nvidia]: Nvidia, [réseaux à photonique sur silicium](https://www.nvidia.com/en-us/networking/products/silicon-photonics/) et [présentation technique de l'optique co-packagée](https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/), consultés en décembre 2026.
[^f09-light]: Pandaily, [la commercialisation du calcul optique par Lightelligence](https://pandaily.com/lightelligence-optical-computing-commercialization-jul2026), juillet 2026.
[^f09-enlightra]: TechInsights, [le moteur photonique de l'équipe d'Enlightra](https://www.techinsights.com/blog/enlightra-team-demos-photonic-ai-engine), 2026.
[^f09-peddie]: Jon Peddie Research, [panorama des processeurs neuromorphiques](https://www.jonpeddie.com/?p=52839), 2026.
[^f09-froid]: Le Monde, [les contrôles américains sur l'informatique quantique](https://www.lemonde.fr/economie/article/2026/12/12/les-etats-unis-durcissent-les-regles-d-exportation-sur-l-informatique-quantique-pour-proteger-la-securite-nationale_6820939_3234.html), décembre 2026.

---
