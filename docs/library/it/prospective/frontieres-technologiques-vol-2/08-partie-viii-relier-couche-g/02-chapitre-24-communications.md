---
title: Chapitre 24 — Communications
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VIII — Relier (couche G)
  - index.md
---

Ce chapitre passe en revue les moyens de faire voyager une information : par antenne, par satellite, par faisceau de lumière. Il présente aussi deux exigences particulières, arriver à l'heure et arriver malgré tout.

Un fait relie les six fiches. Les équipements modernes tirent presque tout ce que la physique permet d'une fréquence donnée. Les prochains progrès ne viendront donc pas d'un décodage plus astucieux. Ils viendront de fréquences supplémentaires, de liaisons parallèles ou d'antennes plus proches.

---

## ◆◆◆ Réseaux mobiles avancés

*Couche : Relier · Nature : infrastructure*

> **En clair.** Ce sont les réseaux de téléphonie de dernière génération, aujourd'hui la 5G et demain la 6G. Le chiffre désigne une version des règles que suivent tous les fabricants. Il ne garantit pas ce que votre opérateur a réellement installé.

![Pylône de téléphonie mobile vu du ciel au milieu des champs.](../../../../assets/frontieres-technologiques-vol-2-24-antenne.webp){ width="566" }

*Un pylône en zone rurale. Chaque panneau couvre un secteur, et une fibre ou un faisceau radio relie l'ensemble au réseau. Crédit : Wikideas1, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cell_tower_aerial.jpg), CC0, recadrée.*

**C'est le terme technique que vous entendrez le plus souvent sans qu'il désigne quelque chose de précis** — et le décalage entre les capacités annoncées d'une génération et son déploiement réel est un cas d'école pour ce volume.

### Une génération, qu'est-ce que c'est ?

Une génération n'est pas une technologie mais un **ensemble de spécifications** produit par un organisme de normalisation, publié par versions successives. Une même génération recouvre donc des capacités très différentes selon la version implémentée et selon ce que l'opérateur a réellement déployé.

Une nouvelle génération arrive tous les dix ans environ. La 1G transportait la voix, la 2G les SMS, la 3G un premier accès à Internet, la 4G la vidéo. La 5G devait surtout relier des machines. L'organisme qui rédige les règles se nomme **3GPP**.

**Trois leviers d'amélioration, indépendants les uns des autres.** L'**élargissement de la bande** — utiliser davantage de spectre, notamment dans des fréquences plus élevées, au prix d'une portée réduite. La **densification** — multiplier les points d'émission, ce qui rapproche l'utilisateur et améliore le débit disponible. Et l'**efficacité spectrale** — transmettre davantage d'information par unité de spectre, par des techniques d'antennes multiples.

**Pourquoi le logo ne suffit pas.** Beaucoup de réseaux ont ajouté des antennes 5G à un cœur de réseau 4G. L'utilisateur voit le bon symbole et gagne du débit. Mais la réservation d'une tranche de réseau ou une latence garantie demandent un cœur entièrement nouveau, dit **autonome**. C'est comme poser une façade neuve sur un bâtiment ancien : l'adresse a changé, pas la plomberie.

**Ce que la distance interdit.** Dans une fibre, la lumière parcourt environ 200 000 kilomètres par seconde. Un échange aller-retour avec un serveur situé à 1 000 kilomètres prend donc au moins 10 millisecondes, quelle que soit la génération d'antenne. Promettre une milliseconde oblige à placer le serveur à moins de cent kilomètres. La promesse de latence est donc aussi un projet immobilier.

### À quoi cela sert

Vous les rencontrerez dans la publicité des opérateurs, les réseaux privés d'usines, les véhicules, les objets connectés et les discours sur la souveraineté.

On obtient des débits élevés, une latence réduite dans certaines configurations, une portion de réseau réservée à un usage avec des garanties, et la connexion d'un très grand nombre d'objets qui parlent peu.

### Ce qui bloque encore

**L'écart entre spécification et déploiement.** Les capacités les plus mises en avant — latence très faible, garanties de service — exigent une architecture que la plupart des déploiements n'ont pas mise en œuvre. **Une génération se juge à ce qui est activé, pas à ce qui est spécifié.**

S'y ajoutent le **coût de densification**, qui croît fortement dans les fréquences élevées ; le **modèle économique**, les revenus par abonné ne suivant pas les investissements ; et la **disponibilité du spectre**, ressource attribuée par des procédures longues.

### Conséquences et dépendances

**Ce que cela implique.** La génération suivante est en cours de définition et fait l'objet d'annonces de capacités. **Le décalage entre annonce et service disponible se compte en années**, et la question utile devant toute affirmation de génération est : quelle version, quelle architecture, et déployée où.

**De quoi ça dépend.** Ils dépendent de fréquences attribuées, de milliers d'antennes, d'un cœur de réseau modernisé, de terminaux compatibles et d'une fibre qui relie chaque site.

### À ne pas confondre avec

Les **réseaux privés**, qui utilisent les mêmes technologies sur un périmètre restreint avec des exigences différentes — souvent la latence et la fiabilité plutôt que le débit.

### Où en est-on à la fin de 2026

Les chiffres confirment le décalage décrit plus haut. À l'été 2026, environ 390 opérateurs dans le monde proposaient la 5G, mais un peu plus de 90 seulement avaient ouvert un réseau autonome.[^f24-ericsson] Sept ans après les premières offres, les trois quarts ne peuvent donc pas fournir les fonctions les plus vantées. Les offres commerciales de tranches réservées progressent, avec 84 recensées contre 65 six mois plus tôt.

La génération suivante a désormais un calendrier. Les premières spécifications de la 6G doivent être écrites entre mars 2027 et la fin de 2028, pour des systèmes commerciaux attendus vers 2030.[^f24-6g] Tout produit vendu aujourd'hui comme « 6G » précède donc la norme qu'il invoque.

> ⏱ **État au 30/12/2026** — 🏭 déployé, avec une hétérogénéité forte : un peu plus de 90 réseaux 5G autonomes sur environ 390. Spécifications 6G prévues de mars 2027 à fin 2028, premiers services attendus vers 2030.
>
> 🔄 **À revoir si** les architectures permettant des garanties de service sont déployées à grande échelle dans un marché majeur.

**Renvois** — Couche : Relier · Courant : software-defined everything (ch. 34).

---

## ◆◆◆ Réseaux non terrestres

*Couche : Relier · Nature : infrastructure*

> **En clair.** Un téléphone communique directement avec un satellite, sans antenne au sol. On peut alors envoyer un message au milieu de l'océan ou après un tremblement de terre qui a détruit le réseau.

C'est **une rupture d'architecture réelle**, et non une amélioration incrémentale : la couverture cesse de dépendre d'une infrastructure au sol.

### Comment ça fonctionne

Historiquement, une liaison satellitaire exigeait un terminal spécifique — antenne directive, puissance d'émission élevée. Deux évolutions ont changé cela : les **constellations en orbite basse**, qui réduisent la distance d'un facteur considérable par rapport à l'orbite géostationnaire, et donc l'affaiblissement du signal ; et l'**intégration aux normes terrestres**, qui permet à un terminal standard de dialoguer avec un satellite comme avec une station au sol.

Le terme « non terrestre » inclut aussi des plateformes très hautes dans l'atmosphère, des ballons ou des avions solaires qui tournent vers 20 kilomètres d'altitude. Elles sont bien plus rares que les satellites.

**Soixante-quinze mille fois plus faible.** Votre téléphone parle d'ordinaire à une antenne située à deux kilomètres. Un satellite en orbite basse passe à 550 kilomètres, soit 275 fois plus loin. Comme le signal s'affaiblit avec le carré de la distance, il en arrive environ 75 000 fois moins. On compense avec des antennes de plusieurs mètres, et l'on commence par des messages courts plutôt que par la vidéo.

**Tout le village dans la même cellule.** Une antenne de ville dessert quelques rues. Le faisceau d'un satellite couvre des dizaines de kilomètres, et tous les habitants de cette zone se partagent sa capacité. Dans un désert, dix personnes sont ravies. Dans une métropole, un million de personnes n'obtiendraient presque rien. Le satellite complète l'antenne là où elle n'existe pas ; il ne la remplace pas.

### À quoi cela sert

Vous les rencontrerez sous les noms de *direct-to-device*, D2D ou *direct-to-cell*, dans les appels d'urgence des téléphones récents et dans la couverture des bateaux, des avions et des zones blanches.

On garde une liaison en mer, en montagne ou au désert, on envoie un message après la destruction du réseau terrestre et l'on relie des objets isolés sans antenne à proximité.

### Ce qui bloque encore

**Le bilan de liaison.** Un terminal ordinaire émet peu et possède une antenne non directive : la liaison montante est le maillon faible, ce qui limite les débits et impose des satellites à très grandes antennes. **La capacité par zone** : un satellite couvre une surface étendue et partage sa capacité entre tous les utilisateurs de cette surface — l'architecture convient aux zones peu denses et sature dans les zones peuplées.

S'y ajoutent le **spectre**, dont l'usage partagé entre terrestre et spatial exige une coordination internationale ; le **coût du segment spatial**, qui doit être renouvelé au rythme de la durée de vie des satellites en orbite basse ; et la **latence**, faible en orbite basse mais non nulle.

### Conséquences et dépendances

**Ce que cela implique.** Ces réseaux ne remplacent pas le terrestre : ils le **complètent là où il n'est pas rentable**. L'économie change entièrement selon la densité de population, ce qui en fait une technologie de couverture et non de capacité.

**Sûreté et sécurité.** Dépendre d'un seul fournisseur privé, étranger ou non, crée un risque de décision autant que de panne. Le service peut être ralenti, limité à certains usages ou facturé autrement. Un plan de continuité doit donc préciser qui peut couper la liaison, et ce que l'on fait ce jour-là.

**De quoi ça dépend.** Ils dépendent d'un grand nombre de satellites, de fréquences partagées avec les opérateurs terrestres, d'accords commerciaux pays par pays et de très grandes antennes en orbite.

### À ne pas confondre avec

Les **communications satellitaires classiques**, qui exigent un terminal dédié et dont la latence géostationnaire interdit certains usages.

### Où en est-on à la fin de 2026

Le passage au service commercial a eu lieu. Des opérateurs proposent désormais cette fonction aux États-Unis, au Royaume-Uni, au Japon et aux Philippines, presque toujours en s'appuyant sur Starlink.[^f24-o2] Le concurrent AST SpaceMobile a repoussé son lancement au début de 2027.[^f24-gulf]

La question de la dépendance est devenue centrale. En octobre, SpaceX a limité la vitesse à laquelle ses terminaux fonctionnaient en Ukraine, ce qui a perturbé des opérations militaires. L'entreprise l'a reconnu en décembre, en invoquant une utilisation contraire au contrat.[^f24-spacex] Le même mois, Deutsche Telekom, Orange, Telefónica et Vodafone ont annoncé étudier une candidature commune aux fréquences européennes de ces services.[^f24-quatre] La technique fonctionne ; c'est la maîtrise de l'interrupteur que l'on négocie désormais.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour la messagerie et les données légères dans plusieurs pays, 🔬 émergent pour le haut débit sur téléphone ordinaire. Forte concentration autour d'un fournisseur, avec une réponse européenne à l'étude.
>
> 🔄 **À revoir si** un service à haut débit sur terminal ordinaire, sans antenne spécifique, devient disponible commercialement à grande échelle.

**Renvois** — Couche : Relier · Voir aussi : constellations en orbite basse (ch. 26).

---

## ◆◆ Communications optiques

*Couche : Relier · Nature : capacité*

> **En clair.** On envoie des données avec un faisceau laser à travers l'air ou l'espace, au lieu d'une onde radio ou d'un câble. Le débit est très élevé, mais il faut viser juste, et un nuage suffit à couper la liaison.

![Boîtier extérieur muni d'une grande lentille entourée de huit petites.](../../../../assets/frontieres-technologiques-vol-2-24-lien-laser.webp){ width="587" }

*Une liaison laser à travers l'air, sur deux kilomètres environ. La grande lentille reçoit, les huit petites émettent. Crédit : Adamantios, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:FSO-gigabit-laser-link-0a.jpg), CC BY-SA 3.0.*

### Pourquoi la lumière

Une onde lumineuse vibre des dizaines de milliers de fois plus vite qu'une onde de téléphone portable. Elle peut donc transporter beaucoup plus d'informations. Son faisceau reste étroit, comme celui d'un pointeur laser, alors qu'une antenne arrose toute une zone. Il est difficile à intercepter, il ne gêne pas les voisins, et il n'exige pas de licence de fréquence. La fibre utilise les mêmes signaux, avec un guide de verre qui rend la visée inutile.

Les liaisons en espace libre, atmosphériques et intersatellitaires reposent sur le même principe et se distinguent par le milieu traversé — **les traiter séparément suggérerait deux technologies distinctes qui n'existent pas**.

**Viser une maison depuis un autre continent.** À 5 000 kilomètres de distance, le faisceau d'un laser spatial ne s'est élargi qu'à quelques dizaines de mètres. L'émetteur doit donc viser un point de cette taille, alors que les deux satellites se déplacent à près de 7,5 kilomètres par seconde. La moindre vibration d'un moteur suffit à manquer la cible. Cette difficulté explique pourquoi l'idée, ancienne, a attendu si longtemps son usage courant.

**Un raccourci par le vide.** La lumière va environ une fois et demie plus vite dans le vide que dans le verre d'une fibre. Sur une très longue distance, un trajet de satellite en satellite peut donc arriver avant un câble sous-marin, malgré la montée et la descente. Pour une liaison entre deux villes voisines, en revanche, le câble gagne toujours.

### À quoi cela sert

Elles relient les satellites d'une même constellation, certains immeubles séparés par une rue ou un fleuve et, dans des essais, des sondes très éloignées.

On transmet de très hauts débits sans demander de fréquences, avec un faisceau si étroit qu'il gêne peu les autres et se laisse difficilement intercepter, et l'on relie des satellites entre eux.

### Ce qui bloque encore

**L'atmosphère**, dans les liaisons sol-espace ou sol-sol : nuages, brouillard et turbulence interrompent ou dégradent la liaison. Cela impose soit une redondance de sites géographiquement distants, soit un usage limité aux liaisons où l'interruption est tolérable. **Le pointage** : la directivité qui fait la force impose un alignement d'une précision extrême entre objets mobiles.

### Conséquences et dépendances

**Ce que cela implique.** L'usage qui a le plus progressé est **intersatellitaire** — hors atmosphère, la contrainte principale disparaît, et la liaison optique devient nettement supérieure à la radio. Cela change l'architecture des constellations, qui peuvent acheminer le trafic en orbite plutôt que de redescendre à chaque saut.

**De quoi ça dépend.** Elles dépendent de lasers stables, de miroirs orientables très précis, de détecteurs sensibles et, vers le sol, de plusieurs stations éloignées les unes des autres pour contourner les nuages.

### À ne pas confondre avec

La **fibre optique**, où le faisceau est guidé et l'atmosphère absente. **L'éclairage communicant**, qui utilise la lumière visible sur de très courtes distances.

### Où en est-on à la fin de 2026

Les liaisons laser entre satellites sont devenues une composante normale des grandes constellations. Google prévoit de tester en 2027 une liaison entre deux de ses satellites de calcul, étape indispensable à son projet de machines réparties en orbite.[^f24-suncatcher] La liaison avec le sol reste, elle, à la merci du ciel : la condition de révision de cette fiche n'est pas remplie.

> ⏱ **État au 30/12/2026** — 🏭 déployé en intersatellitaire, 🔬 émergent pour les liaisons sol-espace à haut débit.
>
> 🔄 **À revoir si** une liaison optique sol-espace atteint une disponibilité comparable à celle d'une liaison radio dans un climat tempéré.

**Renvois** — Couche : Relier · Voir aussi : photonique intégrée (ch. 9), constellations (ch. 26).

---

## ◆◆ Réseaux déterministes

*Couche : Relier · Nature : capacité*

> **En clair.** Sur Internet, un message arrive en général vite, mais on ne sait jamais exactement quand. Un réseau déterministe promet une limite : ce message arrivera avant tant de millisecondes, toujours, même si le réseau est chargé.

**C'est la condition des systèmes cyber-physiques** : une boucle de contrôle ne tolère pas un délai imprévisible, et la gigue est souvent plus gênante que la latence elle-même.

### Comment ça fonctionne

Un réseau ordinaire fonctionne au mieux : les messages sont acheminés dès que possible, et un encombrement produit un retard variable. Un réseau déterministe **réserve des ressources** — créneaux temporels, chemins, priorités — de sorte qu'un flux critique dispose d'une garantie indépendante de la charge du reste.

La technique la plus répandue s'appelle **TSN** (*time-sensitive networking*). Toutes les machines partagent une horloge commune et suivent un emploi du temps. À telle microseconde, seul le message d'arrêt d'urgence a le droit de passer.

**Une moyenne excellente et un bras qui tremble.** Un réseau livre 99 % des messages en deux millisecondes et 1 % en cinquante. La moyenne est de 2,5 millisecondes, un résultat flatteur. Mais une machine qui envoie mille ordres par seconde en reçoit dix trop tard chaque seconde. Le bras vibre ou s'arrête par sécurité. Un réseau qui livre **toujours** en cinq millisecondes a une moyenne deux fois moins bonne, et il est le seul utilisable.

**Le couloir de bus.** Pour garantir le délai, on réserve un créneau, même quand il reste vide. Les autres véhicules le voient libre et ne peuvent pas l'emprunter. Le déterminisme se paie donc en capacité inutilisée. C'est un choix raisonnable pour un ordre d'arrêt, absurde pour une vidéo de surveillance.

### À quoi cela sert

Vous les rencontrerez dans les usines, les voitures, les avions, la production audiovisuelle en direct et les postes électriques, souvent derrière le sigle TSN.

On fait circuler sur la même infrastructure des ordres critiques et des données ordinaires, on remplace des réseaux industriels cloisonnés et l'on commande à distance des machines avec un délai borné.

### Ce qui bloque encore

**La configuration.** Garantir un délai suppose de connaître à l'avance les flux, leurs besoins et leur ordonnancement — ce qui est lourd à établir et fragile aux changements. **L'interopérabilité** entre équipements de fournisseurs différents. Et **la borne physique** : aucun mécanisme ne réduit le temps de propagation, seulement l'attente.

### Conséquences et dépendances

**Ce que cela implique.** Le déterminisme est **une propriété d'ingénierie de réseau, pas de technologie** : il s'obtient en renonçant à l'usage opportuniste des ressources, donc en acceptant un moindre taux d'utilisation.

**De quoi ça dépend.** Ils dépendent d'horloges synchronisées, d'équipements compatibles entre eux, d'un inventaire exact des flux et de personnes qui comprennent à la fois le réseau et la machine.

### À ne pas confondre avec

La **basse latence**, qui est une moyenne ; le déterminisme est une garantie de borne supérieure — c'est une propriété qualitativement différente.

### Où en est-on à la fin de 2026

Le besoin s'élargit avec les robots industriels et les véhicules. L'automatisation de la configuration, condition de révision de cette fiche, progresse surtout chez les fabricants qui contrôlent toute la chaîne. Entre marques différentes, elle demande encore des spécialistes.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Normes disponibles, déploiements en environnement industriel, généralisation limitée par la complexité de configuration.
>
> 🔄 **À revoir si** la configuration devient assez automatisée pour être déployée sans expertise réseau spécialisée.

**Renvois** — Couche : relier.

---

## ◆◆ Communications en environnement dégradé

*Couche : Relier · Nature : capacité*

> **En clair.** C'est l'ensemble des moyens de continuer à communiquer quand les conditions sont mauvaises : antennes détruites, câble coupé, ondes saturées, coupure de courant.

### Les principes

La **redondance de chemins** — plusieurs liaisons de natures différentes, dont les conditions de défaillance ne sont pas corrélées. La **tolérance au délai** — des protocoles capables de stocker et de retransmettre plus tard, adaptés aux liaisons intermittentes. La **réduction du débit** — transmettre moins, mais sûrement, en dégradant volontairement la qualité pour préserver la continuité. Et la **communication indirecte** — relais par des nœuds intermédiaires quand la liaison directe est impossible.

Poursuivre une mission ou maintenir un service quand la liaison nominale est indisponible, détecter une dégradation et basculer avant l'interruption.

Vous les appliquez en randonnée. Vous convenez d'une heure de rendez-vous au cas où le téléphone ne passerait pas, vous envoyez un SMS plutôt qu'une vidéo, et vous dites où vous serez si personne n'arrive à se joindre. Un second moyen, un message plus léger et un plan décidé à l'avance.

**Deux liaisons, une seule prise de courant.** Une liaison disponible 99 % du temps est en panne environ 88 heures par an. Avec deux liaisons indépendantes, les pannes simultanées tombent à moins d'une heure. Supposons maintenant que les deux équipements partagent une armoire électrique, en panne 0,5 % du temps. On remonte à plus de 40 heures. La seconde liaison a coûté cher et n'a presque rien changé. Cherchez toujours l'armoire commune.

**L'exercice du lundi matin.** Coupez le réseau principal pendant une heure, un jour ouvrable, après avoir prévenu. Vous découvrirez que le téléphone satellite est déchargé, que le code est dans un document en ligne et que deux personnes sur trois ignorent la procédure. Ces défauts se corrigent en une semaine, à condition de les avoir vus avant la vraie panne.

**Périmètre de traitement.** Ce volume traite les **principes, les architectures et les conséquences systémiques**. Il ne décrit aucune technique de perturbation, aucune contre-mesure opérationnelle, aucun paramètre d'emploi.

### À quoi cela sert

Le sujet concerne les secours, les hôpitaux, la navigation maritime, les armées, l'énergie et toute organisation qui doit continuer à fonctionner lors d'une panne générale.

### Ce qui bloque encore

**La corrélation des défaillances.** Une redondance ne vaut que si les liaisons ne tombent pas ensemble — or elles partagent souvent une infrastructure, une source d'énergie ou une référence de temps. **C'est la défaillance de mode commun du volume 1**, appliquée aux communications.

S'y ajoutent le **coût** de maintenir plusieurs moyens rarement utilisés, et la **complexité de bascule**, qui devient elle-même un composant critique.

### Conséquences et dépendances

**Ce que cela implique.** La question utile n'est pas « ce système résiste-t-il ? » mais **« qu'est-ce qui est commun à toutes ses liaisons ? »** — alimentation, référence de temps, opérateur, chemin physique.

**De quoi ça dépend.** Elles dépendent d'une alimentation électrique autonome, de moyens réellement différents, d'un annuaire accessible hors ligne et surtout d'exercices réguliers.

### Où en est-on à la fin de 2026

Les ruptures de câbles en mer Baltique et la coupure ibérique du chapitre 23 ont fait entrer ce sujet dans la vie civile. Dans plusieurs incidents baltes, le trafic a été dérouté sans gêne notable pour le public,[^f24-glesys] ce qui montre l'intérêt de routes multiples. La directive européenne NIS 2 demande par ailleurs aux entités concernées, lorsque c'est approprié, des systèmes de communication d'urgence sécurisés.[^f24-nis2] C'est un premier pas vers la condition de révision, sans exigence technique précise sur le nombre ou la nature des moyens.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les domaines où l'exigence est ancienne — maritime, aéronautique, secours. 🔬 émergent comme préoccupation dans les infrastructures civiles.
>
> 🔄 **À revoir si** la redondance de moyens de communication devient une exigence réglementaire pour des infrastructures civiles critiques.

**Renvois** — Couche : relier.

---

## ◆ Réseaux privés

*Couche : Relier · Nature : doctrine*

> **En clair.** Une entreprise installe son propre réseau 4G ou 5G sur son site, avec ses antennes et ses règles, au lieu de dépendre du réseau public.

### Comment on s'y prend

Trois formules existent. Dans la première, l'entreprise possède tout, antennes et cœur de réseau, et utilise des fréquences qu'un régulateur lui attribue localement. Dans la deuxième, un opérateur installe et exploite l'ensemble pour elle. Dans la troisième, l'opérateur lui réserve une partie de son réseau public, une **tranche** (*network slicing*). On va ainsi de la maîtrise complète à la simplicité complète.

**Quand le Wi-Fi suffit, et quand il ne suffit plus.** Dans un bureau, le Wi-Fi est moins cher et fonctionne très bien. Dans un port de deux kilomètres, une grue qui se déplace change sans cesse de borne, traverse des couloirs métalliques et partage les ondes avec tous les appareils alentour. Le réseau cellulaire a été conçu pour ce mouvement, et sa fréquence réservée le protège des voisins. La surface, la mobilité et le coût d'un arrêt décident, bien plus que le débit.

### À quoi cela sert

Des ports, des mines, des usines automobiles, des hôpitaux, des aéroports et des stades en exploitent.

On maîtrise la couverture et la capacité, on obtient des garanties qu'un réseau public partagé n'offre pas, on garde les données sur place et l'on remplace plusieurs réseaux hétérogènes par un seul.

### Ce qui bloque encore

**L'accès au spectre**, dont les modalités varient fortement selon les juridictions — certaines réservent des bandes à cet usage, d'autres non, ce qui rend le sujet très inégal d'un pays à l'autre. **Les compétences** : exploiter un réseau cellulaire est un métier qu'une industrie ne possède pas nécessairement. Et **la concurrence** des solutions sans licence, souvent suffisantes et bien moins coûteuses.

### Conséquences et dépendances

**De quoi ça dépend.** Ils dépendent d'une licence ou d'une bande ouverte, d'équipements compatibles, d'un exploitant compétent et de terminaux industriels parfois difficiles à trouver.

### À ne pas confondre avec

Un **réseau local sans fil**, dont les caractéristiques de couverture, de mobilité et de gestion de la charge sont différentes.

### Où en est-on à la fin de 2026

La demande vient surtout de sites étendus ou dangereux, avec des véhicules et des robots autonomes. Le principal frein n'est plus la radio. C'est l'exploitation dans la durée, que la plupart des entreprises confient à un prestataire, ce qui réintroduit une partie de la dépendance que le réseau privé devait supprimer.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec un déploiement très inégal selon la disponibilité du spectre dédié.
>
> 🔄 **À revoir si** des bandes dédiées deviennent largement disponibles dans les principales juridictions industrielles.

**Renvois** — Couche : relier.

[^f24-ericsson]: Ericsson, [Mobility Report, juin 2026](https://ericsson.com/en/reports-and-papers/mobility-report/reports/june-2026).
[^f24-6g]: Ericsson, [les étapes de la normalisation de la 6G](https://www.ericsson.com/en/blog/2026/6/6g-standardization-key-milestones-and-ran-decisions), juin 2026.
[^f24-o2]: Computer Weekly, [le service satellite d'un opérateur britannique](https://computerweekly.com/news/366643852/Virgin-Media-O2-to-switch-on-O2-Satellite-for-iPhone), 2026.
[^f24-gulf]: Gulf News, [quand chaque téléphone devient un téléphone satellite](https://gulfnews.com/technology/when-every-phone-becomes-a-satellite-phone-whats-next-1.500650110), 2026.
[^f24-spacex]: Breaking Defense, [SpaceX reconnaît avoir ralenti ses services en Ukraine](https://breakingdefense.com/2026/12/spacex-admits-to-slowing-ukrainian-starshield-speeds-citing-contract-violations/), décembre 2026.
[^f24-quatre]: Numerama, [quatre opérateurs européens face à Starlink](https://www.numerama.com/tech/2356627-face-a-starlink-orange-et-les-geants-europeens-sallient-pour-connecter-nos-smartphones-par-satellite.html), octobre 2026.
[^f24-suncatcher]: Next, [les premières puces de Google en orbite](https://next.ink/258610/suncatcher-google-envoie-en-orbite-ses-premiers-tpu-pour-lia/), septembre 2026.
[^f24-glesys]: Internet Society, [menaces et résilience des câbles sous-marins](https://pulse.internetsociety.org/en/news/fragile-lifelines-the-rising-threats-and-resilience-of-submarine-cable-networks/).
[^f24-nis2]: Union européenne, [directive (UE) 2022/2555, article 21](https://eur-lex.europa.eu/eli/dir/2022/2555/oj).

---
