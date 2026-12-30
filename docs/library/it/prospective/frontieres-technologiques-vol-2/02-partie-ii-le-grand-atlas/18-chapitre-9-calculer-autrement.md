---
title: Chapitre 9 — Calculer autrement
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Le chapitre 8 optimisait à l'intérieur du paradigme électronique numérique. Celui-ci en sort — par le support, par la représentation, ou par le mode de communication.
>
> **Une observation commune aux six entrées.** Aucune ne bute principalement sur la physique. **Toutes butent sur l'écosystème** : outils de conception, compilateurs, bibliothèques, méthodes de test, personnes formées, base installée. C'est le mécanisme le plus important de ce chapitre, et il commande la lecture de chaque fiche.

---

## ◆◆◆ Photonique intégrée

**Niveau** — composant · **Couche** — calculer, relier

**En une phrase.** Réaliser sur une puce des fonctions optiques — guider, moduler, détecter la lumière — en utilisant les procédés de la microélectronique.

**Pourquoi on en parle.** Parce qu'elle attaque le coût du déplacement des données à courte distance, et parce qu'elle est passée récemment du laboratoire à la production en volume.

**Comment ça fonctionne.** On grave dans le silicium des guides d'onde qui conduisent la lumière comme des pistes conduisent le courant. On y ajoute des modulateurs, des multiplexeurs et des détecteurs. Le silicium n'émettant pas efficacement de lumière, la source laser est généralement rapportée — c'est l'une des difficultés d'intégration du domaine.

**L'intérêt vient de trois propriétés.** La lumière ne dissipe pas dans le guide comme un courant dans un conducteur. Plusieurs longueurs d'onde peuvent coexister dans le même guide, multipliant la capacité. Et la consommation d'une liaison optique dépend peu de la distance, contrairement à une liaison électrique.

**Où vous rencontrerez le terme.** Les centres de calcul en sont le premier utilisateur. Elle sert aussi aux télécommunications, à certains lidars, aux capteurs médicaux, aux instruments de mesure et aux ordinateurs quantiques.

**Ce que ça permet.** Elle remplace des liaisons électriques par des liaisons optiques à l'intérieur des équipements, là où la densité et la consommation deviennent limitantes. Ce déplacement est récent, l'optique ayant longtemps été réservée aux longues distances.

**Ce qui bloque.** **Le seuil de conversion.** Passer de l'électronique à l'optique et revenir coûte de l'énergie et du temps. En dessous d'une certaine distance et d'un certain débit, ce coût dépasse le gain du transport optique. **C'est ce seuil qui détermine où la photonique gagne**, et il se déplace à mesure que les composants s'améliorent — c'est la grandeur à surveiller.

S'y ajoutent l'intégration de la source laser, la sensibilité en température, et l'alignement optique, qui exige des précisions submicrométriques en assemblage.

**Ce que cela implique.** La photonique **n'est pas une alternative au calcul électronique** : c'est une technologie d'interconnexion qui repousse un mur. Elle gagne progressivement du terrain vers l'intérieur des systèmes, et sa progression se mesure par une distance décroissante — celle en dessous de laquelle l'électrique reste préférable.

**De quoi ça dépend.** Elle repose sur les usines de microélectronique, sur des lasers fabriqués dans un autre matériau que le silicium, sur un alignement très fin des fibres et sur des méthodes de test optique encore lentes.

**Pourquoi le cuivre finit par perdre.** Un signal rapide s'affaiblit dans un câble de cuivre d'autant plus vite que son débit augmente. À très haut débit, deux ou trois mètres suffisent à l'effacer. On peut l'amplifier en chemin, et l'on paie alors en électricité et en chaleur. La lumière, elle, traverse des centaines de mètres sans perte sensible. Il suffit donc que la conversion coûte assez peu pour que l'optique devienne préférable à toutes les distances utiles d'une salle machine.

**Le gain à l'échelle d'un site.** Selon Nvidia, une liaison optique intégrée consomme environ 5 watts par port, contre 25 pour un module enfichable.[^f09-nvidia] Un grand site en compte plusieurs centaines de milliers. Avec 400 000 ports, l'économie atteint huit mégawatts, soit la consommation d'une petite ville. Ces chiffres sont ceux du vendeur, mais ils expliquent à eux seuls l'intérêt des acheteurs.

**Le prix de l'intégration.** Un module enfichable en panne se remplace en une minute. Une optique soudée à côté du processeur, non. Les concepteurs ont donc placé la source laser, pièce la plus fragile, dans un boîtier séparé que l'on peut changer. Ce détail d'architecture a rendu la technologie acceptable pour les exploitants.

**À ne pas confondre avec.** **Le calcul photonique**, traité séparément : effectuer l'opération dans le domaine optique est un problème entièrement différent de transporter l'information optiquement.

**Termes voisins.** *Silicon photonics* · *optique co-packagée* désigne l'intégration au plus près du processeur.

**Où en est-on à la fin de 2026.** L'optique co-packagée est entrée en production. Nvidia déclare ses commutateurs réseau de ce type en pleine production et cite CoreWeave, Lambda, Meta, Microsoft et Oracle parmi les premiers utilisateurs.[^f09-nvidia] Il s'agit pour l'instant de relier des équipements entre eux. Relier directement les processeurs par la lumière, dans la même baie, est l'étape suivante, et la condition de révision de cette fiche la vise.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les liaisons de centre de calcul, y compris l'optique co-packagée dans les commutateurs réseau, en production depuis 2026. L'intégration directe aux accélérateurs reste 🔬 émergente.
>
> 🔄 **À revoir si** l'optique co-packagée devient l'architecture par défaut des accélérateurs de grande taille.

**Renvois** — Couche : calculer, relier · Convergence : énergie et calcul (40).

---

## ◆◆ Calcul photonique

**Niveau** — capacité · **Couche** — calculer

**En une phrase.** Effectuer l'opération elle-même dans le domaine optique, plutôt que de convertir en électronique pour calculer.

**Où vous rencontrerez le terme.** Le terme apparaît dans des annonces de jeunes entreprises, dans les revues scientifiques et, souvent à tort, dans des articles qui parlent en réalité de liaisons optiques.

**Comment ça fonctionne.** Certaines opérations se prêtent naturellement à une réalisation optique. Faire passer un faisceau à travers un réseau d'éléments qui l'atténuent et le recombinent réalise, physiquement, une multiplication matricielle — à la vitesse de la lumière et sans consommation liée à l'opération elle-même.

**Ce que ça permet.** Un débit d'opérations très élevé sur des calculs réguliers, avec une consommation potentiellement très inférieure.

**Ce qui bloque.** **Les mêmes trois obstacles que le calcul analogique**, dont il est une variante physique : la **précision** est limitée et sensible aux conditions ; la **conversion** aux entrées et sorties consomme et peut annuler le gain ; et il n'existe **aucune mémoire optique** pratique, ce qui oblige à revenir dans le domaine électronique entre les étapes.

Ce dernier point est décisif : le calcul photonique excelle sur une opération isolée et perd son avantage dès qu'il faut chaîner.

**Ce que cela implique.** L'approche vise des niches où le motif de calcul est fixe, régulier et tolérant à l'imprécision. Elle ne vise pas le remplacement d'un processeur.

**De quoi ça dépend.** Il dépend de la photonique intégrée, de convertisseurs rapides et sobres, d'un contrôle fin de la température et d'un logiciel qui découpe un calcul entre l'optique et l'électronique.

**L'arithmétique du chaînage.** Supposons que l'opération optique soit gratuite, mais que chaque passage de l'électricité à la lumière et retour coûte une unité d'énergie. Si l'on calcule mille multiplications par aller-retour, le coût se dilue. Si l'on n'en fait que dix, il domine tout. Un système photonique doit donc être grand et bien rempli. Or plus une matrice optique est grande, plus ses défauts s'accumulent. Tout le domaine cherche le point d'équilibre entre ces deux tendances.

**À ne pas confondre avec.** **La photonique intégrée**, qui transporte. La confusion est fréquente et coûteuse : la première est déployée, le second est prospectif.

**Où en est-on à la fin de 2026.** Des produits sortent des laboratoires. L'entreprise chinoise Lightelligence a montré un système en usage réel de contrôle d'accès et annoncé une puce à matrice optique de 256 par 256 destinée à l'inférence.[^f09-light] Une équipe européenne a présenté un processeur photonique logé dans une baie standard et pilotable avec un outil courant d'apprentissage.[^f09-enlightra] Aucun de ces travaux ne donne encore la comparaison demandée par la condition de révision : une charge complète, conversions incluses, face à un accélérateur électronique récent.

> ⏱ **État au 30/12/2026** — 🔭 prospectif, avec davantage de démonstrateurs et quelques produits de niche. Pas de comparaison indépendante sur une charge complète.
>
> 🔄 **À revoir si** un système photonique démontre un avantage net sur une charge complète — et non sur une opération isolée — conversions comprises.

**Renvois** — Couche : calculer · Convergence : énergie et calcul (40).

---

## ◆◆◆ Neuromorphique

**Niveau** — famille · **Couche** — calculer

**En une phrase.** Des architectures inspirées de l'organisation du système nerveux : calcul et mémoire colocalisés, communication par impulsions brèves, activité déclenchée par l'événement plutôt que par une horloge.

**Pourquoi on en parle.** Parce que le terme est employé pour des objets très différents, et parce que l'approche attaque simultanément les deux contraintes de la couche : le déplacement des données et l'énergie.

**Où vous rencontrerez le terme.** Vous rencontrerez le terme dans les capteurs intelligents, les prothèses auditives expérimentales, la surveillance vibratoire, la robotique et les grands programmes de recherche sur le cerveau.

**Comment ça fonctionne.** Trois principes, qui peuvent être adoptés séparément — d'où la confusion.

**La colocalisation** : chaque unité de calcul possède sa propre mémoire locale, supprimant les transferts longue distance.

**La communication par impulsions** : les unités n'échangent pas des valeurs continues mais des impulsions brèves, dont l'information réside dans l'instant d'émission. Une unité qui n'a rien à dire ne consomme rien.

**Le fonctionnement événementiel** : il n'y a pas d'horloge globale ; l'activité se déclenche à l'arrivée d'un événement. Sur des données naturellement éparses, la consommation chute d'un ou deux ordres de grandeur.

**Ce que ça permet.** On traite un signal en continu avec une consommation minime. Cela convient à une détection permanente sur pile, au traitement des caméras événementielles et à la reconnaissance de motifs simples dans un son ou une vibration.

**Ce qui bloque.** **L'entraînement.** Les méthodes qui ont fait le succès de l'apprentissage profond supposent des grandeurs continues et différentiables ; les impulsions ne le sont pas. On contourne par conversion depuis un réseau classique, au prix d'une partie du gain, ou par des méthodes spécifiques encore moins matures.

S'y ajoute **l'absence complète d'écosystème** : outils, formats, jeux de données, métriques et compétences ont tous été construits pour le paradigme dominant.

**Ce que cela implique.** C'est l'entrée qui illustre le mieux l'observation d'ouverture du chapitre : **le verrou n'est pas physique, il est écosystémique.** Les composants existent et fonctionnent ; ce qui manque est tout ce qui permettrait de les utiliser sans être spécialiste.

**De quoi ça dépend.** La filière dépend de capteurs adaptés, de méthodes d'entraînement propres et surtout d'un environnement logiciel commun, que chaque fabricant construit encore dans son coin.

**L'exemple d'une sonnette.** Un détecteur doit reconnaître un bris de verre, et reste silencieux 99,99 % du temps. Un processeur classique échantillonne et calcule des milliers de fois par seconde pour conclure qu'il ne se passe rien. Une puce événementielle attend. Seul un bruit déclenche une activité, et seules les parties concernées consomment. L'écart peut alors atteindre un facteur cent. Appliquez la même puce à un flux vidéo où tout bouge, et l'avantage fond. Le critère de choix est donc la rareté des événements, pas la modernité du principe.

**Une comparaison à manier avec prudence.** On cite souvent les vingt watts du cerveau humain. Le chiffre est juste, la conclusion ne l'est pas toujours. Le cerveau n'exécute pas les mêmes calculs qu'un centre de données, et l'on ne sait pas laquelle de ses propriétés explique sa sobriété.

**À ne pas confondre avec.** **Les réseaux de neurones artificiels courants**, qui s'exécutent sur du matériel conventionnel et n'ont d'inspiration biologique que le nom. **Le calcul analogique**, avec lequel le neuromorphique se combine souvent sans se confondre.

**Où en est-on à la fin de 2026.** Quelques composants sont réellement vendus, par exemple chez BrainChip et Innatera, pour des capteurs à très faible consommation.[^f09-peddie] Ils occupent le terrain prévu : un signal rare, une petite pile, une décision simple. L'entraînement reste le verrou, et les comparaisons entre puces demeurent difficiles, faute de mesure commune.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Des composants commerciaux existent pour les capteurs à très faible consommation ; l'entraînement et l'absence de mesure commune freinent le reste.
>
> 🔄 **À revoir si** une méthode d'entraînement native atteint des performances comparables au paradigme dominant sur une tâche de référence reconnue.

**Renvois** — Couche : calculer · Convergence : intelligence distribuée (38) · Voir aussi : caméras événementielles (ch. 6).

---

## ◆◆ Calcul analogique

**Niveau** — capacité · **Couche** — calculer

**En une phrase.** Représenter une valeur par une grandeur physique continue — tension, courant, charge, conductance — et laisser la physique effectuer le calcul.

**Où vous rencontrerez le terme.** Il est présent partout sans porter ce nom : la radio de votre téléphone filtre et amplifie en analogique avant toute numérisation. Comme méthode de calcul, il réapparaît dans des puces d'inférence pour appareils à piles.

**Comment ça fonctionne.** Additionner deux courants réalise une addition, sans aucune opération logique. Le calcul devient une propriété du circuit plutôt qu'une séquence d'instructions. C'est l'approche historique, abandonnée au profit du numérique dans les années 1960 pour une raison précise.

**Cette raison est toujours valable.** Le numérique n'est pas plus fidèle que l'analogique : il est **plus stable**. En ne conservant que deux niveaux largement séparés, il recopie l'information à l'identique indéfiniment, tant que le bruit reste sous le seuil de décision. L'analogique renonce à cette protection : chaque étape ajoute du bruit, et les erreurs s'accumulent.

**Ce que ça permet.** Une efficacité énergétique très supérieure sur des opérations simples et massivement répétées.

**Ce qui bloque.** **La précision et sa non-reproductibilité.** Deux exemplaires du même circuit ne donnent pas exactement le même résultat — variations de fabrication, dérive en température, vieillissement. Cela impose un étalonnage par exemplaire, complique le test, et rend délicate toute qualification. C'est la contrainte que le volume 1 identifiait comme propre à cette famille.

**Ce que cela implique.** L'analogique revient là où **l'imprécision est tolérable et l'énergie critique** — c'est-à-dire dans une partie de l'inférence embarquée. Il ne revient pas dans le calcul exact, et cette frontière est stable.

**De quoi ça dépend.** Il dépend de composants stables dans le temps, de procédures d'étalonnage rapides et de concepteurs expérimentés, une compétence devenue rare.

**Une machine à prévoir les marées.** Au XIXe siècle, on calculait les marées avec des poulies et des fils. Chaque poulie représentait l'influence d'un mouvement astronomique, et le fil additionnait le tout. La machine traçait en quelques heures une année de prévisions. Elle était rapide, élégante et parfaitement incapable de faire autre chose. Le calcul analogique garde ces trois qualités, et la troisième explique la victoire du numérique.

**À ne pas confondre avec.** **La faible précision numérique**, qui est un choix reproductible et contrôlé.

**Où en est-on à la fin de 2026.** L'intérêt demeure concentré sur les très petits modèles embarqués et sur les étages d'entrée des capteurs, où le signal est déjà analogique et où l'on évite une conversion. Aucune méthode d'étalonnage automatique n'a encore rendu ces puces interchangeables à l'échelle d'une grande série.

> ⏱ **État au 30/12/2026** — 🔬 émergent, essentiellement sous la forme du calcul en mémoire.
>
> 🔄 **À revoir si** une technique d'étalonnage automatique rend les performances reproductibles à l'échelle d'une production de série.

**Renvois** — Couche : calculer.

---

## ◆ Calcul supraconducteur

**Niveau** — famille · **Couche** — calculer

**En une phrase.** Utiliser des circuits supraconducteurs, sans résistance électrique, pour commuter à très haute fréquence en dissipant très peu.

**Où vous rencontrerez le terme.** Il sert dans des instruments de mesure extrêmes, dans des détecteurs astronomiques et dans des projets d'électronique de contrôle pour ordinateurs quantiques.

**Ce que ça permet.** Des commutations à plusieurs dizaines de milliards par seconde, pour une énergie par opération des centaines ou des milliers de fois plus faible que celle d'un transistor, avant de compter le refroidissement.

**Ce qui bloque.** **Le refroidissement.** Ces circuits fonctionnent à quelques kelvins ; l'énergie dépensée pour les maintenir à cette température dépasse largement celle qu'ils économisent, sauf à très grande échelle. S'y ajoutent l'absence de mémoire dense compatible et un écosystème inexistant.

**La facture du froid.** Évacuer un watt de chaleur à quatre kelvins demande en pratique plusieurs centaines de watts à température ambiante. Un circuit supraconducteur doit donc être plusieurs centaines de fois plus sobre que son concurrent pour seulement arriver à égalité. Certains y parviennent sur le papier. Il faut ensuite payer la mémoire, les câbles qui entrent dans l'enceinte et la chaleur qu'ils y apportent.

**À ne pas confondre avec.** **Le calcul quantique à supraconducteurs**, qui utilise des circuits similaires mais pour un tout autre principe — il s'agit ici de logique classique très rapide, pas de qubits.

**Où en est-on à la fin de 2026.** La condition de révision mérite l'attention. Les ordinateurs quantiques à supraconducteurs imposent déjà des installations de froid de grande taille, au point que les États-Unis ont ajouté en décembre 2026 certains équipements de refroidissement à leurs contrôles à l'exportation.[^f09-froid] L'électronique supraconductrice pourrait y trouver sa première place utile : commander des qubits depuis l'intérieur de l'enceinte, là où le froid est déjà payé.

> ⏱ **État au 30/12/2026** — 🔭 prospectif. Domaine de recherche ancien, applications limitées à l'instrumentation.
>
> 🔄 **À revoir si** la cryogénie devient de toute façon nécessaire à grande échelle pour une autre raison — le coût du refroidissement serait alors déjà payé.

**Renvois** — Couche : calculer.

---

## ◆ Architectures non von Neumann

**Niveau** — cadrage · **Couche** — calculer

**En une phrase.** Terme générique désignant toute architecture qui s'écarte de la séparation classique entre une mémoire, une unité de calcul et un flux d'instructions.

**Ce qu'il faut en savoir.** **C'est un terme fourre-tout**, défini par ce qu'il n'est pas. Il recouvre le calcul en mémoire, le neuromorphique, les architectures à flot de données et plusieurs autres approches qui n'ont en commun ni leurs principes, ni leurs verrous, ni leurs applications.

**Une traduction à garder en poche.** Quand un document parle d'« architecture non von Neumann », remplacez l'expression par l'une de ces quatre questions. Le calcul se fait-il dans la mémoire ? L'activité est-elle déclenchée par des événements ? Les données circulent-elles dans un circuit fixe, sans suite d'instructions ? Le modèle est-il gravé dans la puce ? Si l'auteur ne sait pas répondre, le mot servait de décor.

**À ne pas confondre avec.** Une famille technologique. Employé dans une phrase du type « les architectures non von Neumann vont remplacer », le terme ne désigne rien de vérifiable.

**Ce qu'il vous fait manquer.** **Lequel des trois murs est attaqué.** Chaque approche vise une contrainte précise — le déplacement, l'énergie, ou la nature du problème. Le terme générique efface cette distinction, qui est la seule qui compte.

> ⏱ **État au 23/08/2026** — sans objet : cadrage et non technologie.

**Renvois** — Couche : calculer.

[^f09-nvidia]: Nvidia, [réseaux à photonique sur silicium](https://www.nvidia.com/en-us/networking/products/silicon-photonics/) et [présentation technique de l'optique co-packagée](https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/), consultés en décembre 2026.
[^f09-light]: Pandaily, [la commercialisation du calcul optique par Lightelligence](https://pandaily.com/lightelligence-optical-computing-commercialization-jul2026), juillet 2026.
[^f09-enlightra]: TechInsights, [le moteur photonique de l'équipe d'Enlightra](https://www.techinsights.com/blog/enlightra-team-demos-photonic-ai-engine), 2026.
[^f09-peddie]: Jon Peddie Research, [panorama des processeurs neuromorphiques](https://www.jonpeddie.com/?p=52839), 2026.
[^f09-froid]: Le Monde, [les contrôles américains sur l'informatique quantique](https://www.lemonde.fr/economie/article/2026/12/12/les-etats-unis-durcissent-les-regles-d-exportation-sur-l-informatique-quantique-pour-proteger-la-securite-nationale_6820939_3234.html), décembre 2026.

---
