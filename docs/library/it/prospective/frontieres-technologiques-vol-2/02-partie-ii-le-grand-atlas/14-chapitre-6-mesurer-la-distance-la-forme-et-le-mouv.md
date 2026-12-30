---
title: Chapitre 6 — Mesurer la distance, la forme et le mouvement
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Le chapitre 5 traitait de ce qui se voit. Celui-ci traite de ce qui se **mesure** : à quelle distance, à quelle vitesse, dans quelle direction, et où se trouve le capteur lui-même.
>
> **Une contrainte commune à toutes les entrées.** Mesurer une distance revient à mesurer un temps — celui que met un signal à faire l'aller-retour — ou à mesurer un déphasage. La précision d'une distance est donc bornée par la précision d'une horloge, et c'est ce qui relie ce chapitre au positionnement.
>
> **Huit entrées**, dont trois traitent d'un sujet que la plupart des ouvrages omettent : que se passe-t-il quand le positionnement satellitaire n'est plus disponible.

---

## ◆◆◆ Lidar

**Niveau** — composant · **Couche** — percevoir

**En une phrase.** Un capteur qui émet de la lumière et mesure son retour pour produire une carte de distances.

**Pourquoi on en parle.** C'est le capteur emblématique de l'autonomie mobile, celui dont le coût a le plus baissé en une décennie, et celui autour duquel se cristallise un débat d'architecture — faut-il un lidar, ou une caméra suffit-elle ?

**Comment ça fonctionne.** Deux principes coexistent. Le **temps de vol** : on émet une impulsion très brève et on mesure le délai de retour ; la distance s'en déduit directement. La **modulation de fréquence continue** : on émet un signal dont la fréquence varie et on compare l'émis au reçu ; le déphasage donne la distance, et l'effet Doppler donne en prime **la vitesse radiale du point mesuré** — ce que le temps de vol ne fournit pas.

Le balayage peut être mécanique, à micro-miroirs, ou entièrement électronique. Le passage au balayage sans pièce mobile est le principal enjeu industriel de la famille, parce qu'il conditionne la durée de vie et le coût.

**Où vous rencontrerez le terme.** Les véhicules autonomes l'ont rendu célèbre. Il sert aussi aux robots d'entrepôt, aux tondeuses, aux topographes, aux archéologues qui cherchent des ruines sous la forêt, aux agriculteurs et aux gestionnaires d'infrastructures.

**Ce que ça permet.** Il donne une mesure de distance directe et dense, indépendante de l'éclairage. Sa précision se dégrade beaucoup moins avec la distance que celle d'une estimation tirée d'images.

**Ce qui bloque.** **Les conditions atmosphériques** : brouillard, pluie forte et poussière diffusent le faisceau et dégradent fortement la portée utile. **Les surfaces peu réfléchissantes** renvoient peu de signal. **Les interférences** entre systèmes voisins deviennent un sujet quand la densité de lidars augmente. Et **le coût**, qui a beaucoup baissé sans être négligeable.

**De quoi ça dépend.** Il faut une source laser, des détecteurs très rapides, une électronique capable de dater l'arrivée de la lumière à la fraction de milliardième de seconde, une optique de balayage et du calcul pour traiter le nuage de points.

**Ce que cela implique.** Un lidar produit une géométrie, pas une sémantique : il dit qu'il y a quelque chose à trois mètres, pas ce que c'est. Il est donc **complémentaire et non concurrent** d'une caméra — et le débat d'architecture porte en réalité sur le coût d'une redondance, pas sur la supériorité d'un capteur.

**Sûreté et sécurité.** Un capteur actif émet, donc il se signale et peut être perturbé. Ce volume traite ces phénomènes au niveau du principe et de leurs conséquences systémiques.

**Mesurer un mètre avec une horloge.** La lumière parcourt un mètre et revient en moins de sept milliardièmes de seconde. Pour mesurer à un centimètre près, il faut distinguer deux instants séparés de 67 millièmes de milliardième de seconde. Voilà ce que fait, des centaines de milliers de fois par seconde, un appareil vendu dans une tondeuse. La performance d'un lidar est d'abord celle de son chronomètre.

**Pourquoi le débat « lidar ou caméra » est mal posé.** Une caméra voit très bien un camion blanc devant un ciel clair, mais peut mal en estimer la distance. Un lidar mesure la distance sans hésiter, et ne sait pas que c'est un camion. Un constructeur qui retire le lidar fait un pari raisonné : que l'estimation par image deviendra suffisante assez souvent. Un constructeur qui le garde paie une assurance contre les cas où elle ne l'est pas. La question à poser est donc : quel événement cette redondance évite-t-elle, et à quelle fréquence survient-il ?

**À ne pas confondre avec.** **Le radar**, qui exploite des longueurs d'onde des milliers de fois plus grandes : il traverse mieux les conditions dégradées et mesure directement la vitesse, mais offre une résolution angulaire bien plus grossière à taille d'antenne raisonnable. **La stéréovision**, qui estime la distance par calcul à partir de deux images, sans rien émettre.

**Termes voisins.** *ToF* et *FMCW* désignent les deux principes, non deux produits. *Télémètre laser* désigne un dispositif à point unique, sans balayage.

**Où en est-on à la fin de 2026.** Le lidar est sorti de sa période artisanale. Le premier fabricant mondial, le chinois Hesai, a livré environ 1,6 million d'unités en 2025, trois fois plus que l'année précédente, et vise 3 à 3,5 millions en 2026.[^f06-hesai] Son concurrent RoboSense a vendu au premier trimestre 2026 près de quinze fois plus de lidars pour robots qu'un an plus tôt.[^f06-robosense] Le jardin, l'entrepôt et le trottoir deviennent ainsi un débouché aussi important que la voiture.

Cette réussite a une contrepartie : la production est très concentrée en Chine. Un capteur qui cartographie finement son environnement et se fabrique dans un seul pays pose la même question que la caméra du chapitre précédent, avec davantage de précision.

> ⏱ **État au 30/12/2026** — 🏭 déployé, en production de masse. Plusieurs millions d'unités par an, une filière très concentrée en Chine et une demande des robots qui rejoint celle de l'automobile.
>
> 🔄 **À revoir si** un lidar à balayage entièrement électronique atteint une production en grande série à un coût comparable à celui d'une caméra de qualité automobile.

**Renvois** — Couche : percevoir · Courant : autonomous systems (ch. 33) · Convergences : autonomie mobile (39), robotique généraliste (36).

---

## ◆◆ Radar imageur

**Niveau** — capacité · **Couche** — percevoir

**En une phrase.** Utiliser des ondes radio pour produire non plus une simple détection, mais une image ou une carte de l'environnement.

**Pourquoi on en parle.** Parce que le radar traverse ce que l'optique ne traverse pas — nuit, brouillard, pluie, poussière — et qu'il mesure directement la vitesse.

**Comment ça fonctionne.** On émet une onde et on analyse l'écho. La distance vient du délai, la vitesse de l'effet Doppler, la direction de la géométrie de l'antenne. Les architectures modernes utilisent plusieurs émetteurs et récepteurs pour synthétiser une ouverture plus grande que l'antenne physique, ce qui améliore la résolution angulaire.

**Où vous rencontrerez le terme.** Votre voiture en possède probablement un. On le rencontre aussi dans l'aéronautique, la surveillance maritime, la météorologie, la mesure de niveau dans les cuves industrielles et la détection de présence dans une pièce.

**Ce que ça permet.** Il fonctionne là où l'optique échoue, mesure la vitesse d'un objet sans calcul supplémentaire et détecte à travers certains matériaux, comme le plastique d'un pare-chocs ou une cloison légère.

**Ce qui bloque.** **La résolution angulaire**, bornée par le rapport entre longueur d'onde et taille d'antenne : c'est la contrainte structurante, et elle explique pourquoi un radar ne « voit » pas comme une caméra. S'y ajoutent les **échos parasites** et **l'encombrement du spectre**, ressource attribuée et non achetée.

**Ce que cela implique.** Radar et optique ne se remplacent pas : leurs conditions d'échec sont différentes, et c'est précisément ce qui rend leur combinaison utile — une redondance dissemblable, au sens du volume 1.

**De quoi ça dépend.** Il repose sur des circuits à très haute fréquence, sur la géométrie de l'antenne, sur une forte capacité de calcul et sur une ressource que l'on n'achète pas librement : une bande de fréquences attribuée par les autorités.

**Pourquoi un radar voit flou.** Un radar automobile utilise des ondes d'environ quatre millimètres. Avec une antenne de dix centimètres, son faisceau s'ouvre d'un peu plus de deux degrés. À cent mètres, il couvre donc près de quatre mètres de large : une voiture et la moto qui la longe forment une seule tache. Pour les séparer, on peut agrandir l'antenne, monter en fréquence ou combiner plusieurs émetteurs et récepteurs. Toutes les avancées du domaine jouent sur l'un de ces trois leviers.

**Ce qu'il fait mieux que tous les autres.** Un piéton surgit entre deux voitures, la nuit, sous la pluie. L'image est sombre, le lidar est gêné par les gouttes, et le radar mesure en quelques millièmes de seconde un objet qui avance à cinq kilomètres par heure. Il ne sait pas dire que c'est un piéton. Il sait que quelque chose vient.

**À ne pas confondre avec.** **Le lidar**, et **le SAR**, qui est une technique particulière traitée séparément.

**Où en est-on à la fin de 2026.** La détection des petits drones est devenue le moteur du secteur. En novembre 2026, le spécialiste de l'autonomie Shield AI a annoncé le rachat du fabricant de radars Echodyne pour 5,3 milliards de dollars, avec la lutte antidrone pour motif principal.[^f06-echodyne] La difficulté est réelle : un petit drone renvoie à peu près autant d'énergie qu'un oiseau. Des appareils non autorisés ont ainsi été repérés près de la base navale de Toulon en octobre, pendant un exercice consacré à sa protection.[^f06-toulon]

> ⏱ **État au 30/12/2026** — 🏭 déployé. Généralisé dans l'automobile, avec une résolution en progrès ; la détection des petits drones devient un moteur majeur d'investissement.
>
> 🔄 **À revoir si** des radars à haute résolution angulaire atteignent un coût de série permettant de remplacer plutôt que de compléter d'autres capteurs.

**Renvois** — Couche : percevoir · Convergence : autonomie mobile (39).

---

## ◆◆◆ SAR — ouverture synthétisée

**Niveau** — capacité · **Couche** — percevoir

**En une phrase.** Obtenir la résolution d'une très grande antenne en déplaçant une petite antenne et en combinant les mesures successives.

**Pourquoi on en parle.** C'est la technique qui rend l'observation radar depuis l'espace utile — et donc la seule manière d'observer un point du globe indépendamment des nuages et de la lumière du jour.

**Comment ça fonctionne.** Le principe repose sur la contrainte du chapitre précédent : la finesse de détail dépend du rapport entre longueur d'onde et taille d'ouverture. Aux longueurs d'onde radar, obtenir une résolution fine exigerait une antenne de plusieurs kilomètres, impossible à embarquer.

La solution consiste à **utiliser le déplacement du porteur comme antenne**. En enregistrant l'écho depuis des positions successives et en combinant ces mesures en tenant compte de leur phase, on synthétise une ouverture équivalente à la distance parcourue. La résolution obtenue ne dépend alors plus de la taille de l'antenne réelle.

Une variante importante, l'**interférométrie**, compare deux acquisitions du même lieu à des dates différentes : la différence de phase révèle des déplacements du sol de l'ordre du centimètre, voire moins.

**Où vous rencontrerez le terme.** Le SAR sert à l'observation de la Terre, à la surveillance maritime, au suivi des glissements de terrain et des volcans, à l'agriculture, à la gestion des catastrophes et au renseignement.

**Ce que ça permet.** On observe de nuit et à travers les nuages, on mesure l'affaissement d'un quartier au millimètre par an, on repère un navire qui a éteint son transpondeur et l'on compare deux dates avec une rigueur que l'image optique ne permet pas.

**Ce qui bloque.** **Le calcul** : la formation d'une image SAR est un traitement lourd, historiquement effectué au sol. **La puissance émise**, donc l'énergie disponible sur le satellite. **La complexité d'interprétation** : une image SAR ne ressemble pas à une photographie, et sa lecture demande une compétence spécifique — c'est un frein d'adoption souvent sous-estimé.

**De quoi ça dépend.** La technique exige une trajectoire connue très précisément, une référence de temps stable, beaucoup de calcul, de l'énergie pour émettre et une liaison capable de descendre des volumes considérables.

**Ce que cela implique.** Le SAR est un cas où **le capteur ne produit pas l'information** : il produit une mesure dont l'information doit être extraite par calcul. C'est ce qui a longtemps limité son usage, et ce que la baisse du coût du calcul est en train de changer.

**Le calcul qui a motivé l'invention.** Un satellite vole à 600 kilomètres d'altitude, avec des ondes de trois centimètres et une antenne de dix mètres. Son faisceau couvre au sol près de deux kilomètres : on ne verrait qu'une bouillie. Pour distinguer un mètre, il faudrait une antenne de dix-huit kilomètres. Le satellite la fabrique en avançant. Il enregistre des milliers d'échos le long de sa trajectoire, puis un calcul les additionne comme s'ils avaient été reçus au même moment par une antenne géante.

**Lire une image radar sans se tromper.** Une surface lisse, comme un lac ou une piste, renvoie l'onde ailleurs et paraît noire. Un angle de bâtiment la renvoie vers le satellite et brille. Une montagne semble pencher vers le capteur, parce que son sommet est plus proche que son pied. Un navire en mouvement apparaît décalé par rapport à son propre sillage. Aucun de ces effets n'est un défaut, et tous trompent un lecteur habitué aux photographies.

**À ne pas confondre avec.** **Le radar imageur classique**, qui n'exploite pas le déplacement du porteur. **L'imagerie optique**, dont les produits ne sont pas comparables — une image SAR ne montre pas la couleur ni la texture visuelle, mais la rugosité et les propriétés électriques des surfaces.

**Termes voisins.** *InSAR* pour l'interférométrie. *Ouverture synthétique* est la traduction directe et s'emploie.

**Où en est-on à la fin de 2026.** Le secteur change d'échelle et de finesse à la fois. L'entreprise finlandaise ICEYE a mis en orbite plus de 80 satellites radar depuis 2018, selon l'Agence spatiale européenne.[^f06-iceye] En novembre, elle et l'américain Umbra ont annoncé de futurs satellites capables de résolutions de 5 à 16 centimètres.[^f06-umbra] Côté public, la mission NISAR des agences américaine et indienne diffuse depuis juillet 2026 ses données indiennes en production régulière.[^f06-nisar]

La valeur militaire de ces images se lit dans les réactions qu'elles provoquent. Depuis le 16 octobre, un satellite militaire russe accompagne de près un satellite d'ICEYE dont l'Ukraine utilise les images.[^f06-kosmos] Un capteur commercial est donc devenu une cible potentielle, ce qui concerne aussi les entreprises et les administrations civiles qui l'utilisent.

> ⏱ **État au 30/12/2026** — 🏭 déployé, en forte croissance. Constellations de plusieurs dizaines de satellites, résolutions annoncées sous dix centimètres, traitement à bord encore naissant. Les satellites commerciaux entrent dans les rapports de force entre États.
>
> 🔄 **À revoir si** la formation d'images SAR devient couramment embarquée, ce qui supprimerait la contrainte de descente de données brutes.

**Renvois** — Couche : percevoir · Courant : SpaceTech (ch. 35) · Convergence : intelligence distribuée (38).

---

## ◆◆ Capteurs inertiels

**Niveau** — composant · **Couche** — percevoir

**En une phrase.** Mesurer ses propres accélérations et rotations, pour en déduire son déplacement sans aucune référence extérieure.

**Pourquoi on en parle.** Parce que c'est le seul moyen de continuer à savoir où l'on est quand toute référence externe disparaît — et parce que ce moyen se dégrade inexorablement.

**Comment ça fonctionne.** Des accéléromètres mesurent les accélérations selon trois axes, des gyromètres les vitesses de rotation. En intégrant ces mesures dans le temps, on estime vitesse puis position.

**La difficulté est dans l'intégration.** Chaque petite erreur de mesure s'accumule : une erreur d'accélération devient une erreur de vitesse qui croît linéairement, puis une erreur de position qui croît quadratiquement. **Quand la durée double, l'erreur de position est multipliée par quatre.**

**Où vous rencontrerez le terme.** Il y en a dans chaque téléphone et dans chaque manette de jeu. On les trouve aussi dans les avions, les robots, les nacelles stabilisées, les têtes de forage et les sous-marins, avec des performances et des prix sans rapport.

**Ce que ça permet.** Ils offrent une navigation totalement autonome, insensible au brouillage et disponible en intérieur, sous l'eau et sous terre, pendant un temps limité.

**Ce qui bloque.** **La dérive.** L'écart entre les classes de performance couvre plusieurs ordres de grandeur. La grandeur usuelle est la **stabilité de biais du gyromètre**, exprimée en degrés par heure : de l'ordre de la dizaine à la centaine de degrés par heure pour un capteur de grande diffusion, de l'ordre de l'unité au dixième de degré par heure pour un capteur dit tactique, et en deçà du centième pour un équipement de navigation de haut de gamme — au prix d'un coût, d'une masse et d'un volume sans commune mesure.

**Trois précautions de lecture, et elles comptent plus que les chiffres.** Les noms de classes — grand public, industriel, tactique, navigation — sont des **conventions commerciales sans définition normative**, et leurs bornes varient d'un fournisseur à l'autre. La stabilité de biais *en fonctionnement* n'est pas la **répétabilité au démarrage**, souvent bien plus mauvaise et rarement mise en avant. Et une bonne stabilité de biais ne borne pas seule la dérive : la marche aléatoire angulaire et la sensibilité thermique y contribuent autant. **Un chiffre unique de dérive, sans le protocole qui l'a produit, n'est pas une information exploitable** — c'est le cas d'école du chapitre 4.

**Ce que cela implique.** L'inertiel est presque toujours **couplé** à une source de recalage périodique. Cette architecture — un système précis à court terme associé à un système stable à long terme — est un motif que l'on retrouve dans de nombreux domaines de la mesure.

**De quoi ça dépend.** Leur qualité dépend de la microfabrication pour les modèles courants, de l'optique ou de la mécanique de très haute précision pour les meilleurs, et dans tous les cas d'un étalonnage soigneux en température.

**La dérive en chiffres.** Supposons un accéléromètre qui se trompe d'un millième de la pesanteur, ce qui est courant dans un appareil grand public. Après dix secondes, la position calculée est fausse d'un demi-mètre. Après une minute, de dix-huit mètres. Après dix minutes, de près de deux kilomètres. Avec un capteur vingt fois meilleur, on descend à une centaine de mètres au bout des mêmes dix minutes, avant tout effet correcteur. Le prix, lui, est multiplié par mille.

**L'idée qui sauve tout le monde.** On associe un instrument précis sur l'instant et un instrument stable dans la durée. L'inertiel comble les trous entre deux positions du satellite, et chaque position remet l'inertiel à zéro. Un tunnel de trente secondes se traverse ainsi sans peine. Un tunnel d'une demi-heure exige autre chose : une roue qui compte ses tours, une carte, une balise.

**À ne pas confondre avec.** **Le positionnement satellitaire**, qui est une référence externe. Les deux sont complémentaires et non substituables.

**Où en est-on à la fin de 2026.** L'intérêt pour ces capteurs suit celui du brouillage. À mesure que le satellite devient incertain, un inertiel de qualité intermédiaire se justifie dans des véhicules, des drones et des engins agricoles qui n'en avaient pas besoin. Les technologies de très haute performance restent chères et soumises, pour certaines classes, à un contrôle à l'exportation : c'est une dépendance à examiner dès la conception.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Les capteurs microfabriqués ont diffusé massivement à bas coût ; les technologies de haute performance restent coûteuses et soumises à contrôle à l'exportation dans certaines classes.
>
> 🔄 **À revoir si** une technologie de gyromètre de haute performance devient fabricable par les procédés de la microélectronique de masse.

**Renvois** — Couche : percevoir · Convergences : autonomie mobile (39), robotique généraliste (36).

---

## ◆◆ GNSS et positionnement par satellite

**Niveau** — infrastructure · **Couche** — percevoir, relier

**En une phrase.** Déterminer sa position en mesurant le temps de propagation de signaux émis par plusieurs satellites.

**Pourquoi on en parle.** Parce qu'une part considérable du monde technologique en dépend — et pas seulement pour se déplacer.

**Comment ça fonctionne.** Chaque satellite émet en continu un signal horodaté par une horloge très stable. Un récepteur qui reçoit plusieurs de ces signaux compare leurs temps d'arrivée et en déduit sa distance à chaque satellite, donc sa position. **Positionner, c'est fondamentalement mesurer du temps** — et le récepteur obtient donc, en prime, une référence temporelle d'une précision inaccessible autrement.

**Où vous rencontrerez le terme.** Tout le monde pense à la navigation et à la logistique. Les usages les plus sensibles sont ailleurs : la synchronisation des réseaux mobiles, l'horodatage des transactions financières, la coordination des réseaux électriques et la mise en ordre des journaux de sécurité.

**Ce que ça permet.** Une position et une heure exactes, gratuitement, presque partout, avec un récepteur devenu négligeable en prix et en taille.

**Ce qui bloque.** **Le signal reçu est extrêmement faible.** Il provient d'émetteurs distants de milliers de kilomètres et arrive au sol à un niveau très bas — il est donc facilement perturbable, y compris involontairement. Il ne fonctionne pas en intérieur, sous l'eau, sous terre, et mal en environnement urbain dense où les réflexions produisent des erreurs. Enfin, **les signaux civils historiques ne sont pas authentifiés** : rien dans le signal n'atteste son origine.

**Ce que cela implique.** C'est l'exemple le plus net de ce que le chapitre 2 appelle une **infrastructure** : un système dont d'innombrables autres dépendent sans le posséder, sans l'avoir choisi et souvent sans le savoir. La dépendance la plus critique n'est pas la navigation — c'est **le temps**.

**Sûreté et sécurité.** En cas de perte du signal, les systèmes ne s'arrêtent pas tous : certains basculent sur une référence interne et **dérivent lentement**, d'autres continuent avec une position ou un temps faux. La dégradation est progressive, hétérogène et silencieuse — la pire combinaison pour un diagnostic. Les parades relèvent du principe : référence de temps locale de bonne stabilité, constellations multiples, croisement avec des sources non spatiales, contrôle de vraisemblance.

**De quoi ça dépend.** Le service dépend de satellites et d'horloges entretenus par quelques États, de stations au sol qui corrigent les orbites, d'une propagation radio perturbée par l'ionosphère et d'un spectre protégé contre les émissions voisines.

**Pourquoi quatre satellites.** Trois distances suffiraient à trouver un point dans l'espace. Mais votre téléphone n'a pas d'horloge atomique, et une erreur d'un millionième de seconde déplace la position de 300 mètres. Le quatrième satellite sert à calculer cette erreur d'horloge. Le récepteur résout donc quatre inconnues, trois pour le lieu et une pour l'heure. C'est ainsi qu'un objet de quelques euros obtient une heure de laboratoire.

**Un murmure venu de vingt mille kilomètres.** La puissance reçue au sol est de l'ordre d'un dix-millionième de milliardième de watt, sous le bruit naturel du récepteur. Celui-ci ne retrouve le signal que parce qu'il en connaît le code à l'avance. Un émetteur modeste, volontaire ou non, suffit à le couvrir dans un large rayon. Cette faiblesse ne se corrige pas : elle tient à la distance.

**Faites l'inventaire du temps.** Dans une organisation, peu de personnes savent dire d'où vient l'heure de leurs serveurs. Remontez la chaîne : serveur, serveur de temps, antenne sur le toit, satellite. Demandez ensuite combien d'heures l'ensemble tient si l'antenne ne reçoit plus rien, et qui serait averti. C'est un exercice d'une matinée, et il révèle souvent un unique point de défaillance.

**À ne pas confondre avec.** **« GPS »**, qui désigne l'une des constellations et s'emploie abusivement comme nom générique. **Les systèmes d'augmentation**, qui améliorent la précision par des corrections transmises séparément.

**Où en est-on à la fin de 2026.** Les perturbations sont devenues ordinaires. L'Association internationale du transport aérien relevait une hausse de 220 % des pertes de signal en vol entre 2021 et 2024.[^f06-iata] Le 3 novembre 2026, le brouillage a formé, selon la presse spécialisée, une ligne d'environ 2 000 kilomètres le long des frontières de l'OTAN, sans que son origine soit officiellement établie.[^f06-otan]

La réponse européenne avance. L'authentification des messages de navigation de Galileo est désormais un service opérationnel, présent dans plus de vingt modèles de récepteurs, gratuit et souvent ajouté par simple mise à jour logicielle.[^f06-osnma] Elle est obligatoire dans les nouveaux chronotachygraphes européens. Sa limite est connue : elle prouve l'origine du **message**, pas celle de la **mesure de distance**. Un second service, testé en conditions réelles en 2026, doit combler ce manque.[^f06-esa] Aucun des deux ne protège contre le brouillage, qui n'imite pas le signal mais le recouvre.

> ⏱ **État au 30/12/2026** — 🏭 déployé, infrastructure critique. Perturbations fréquentes et géographiquement étendues ; authentification européenne en service et intégrée à plusieurs récepteurs, sans effet sur le brouillage.
>
> 🔄 **À revoir si** une part significative du parc de récepteurs critiques bascule sur des signaux authentifiés — ou si une source de temps alternative de précision comparable devient largement disponible.

**Renvois** — Couche : percevoir, relier · Convergences : autonomie mobile (39), intelligence distribuée (38) · Voir aussi : chapitre 45 — les dépendances que personne n'a décidées.

---

## ◆◆◆ Navigation sans référence satellitaire

**Niveau** — capacité · **Couche** — percevoir

**En une phrase.** Savoir où l'on se trouve quand le positionnement par satellite est indisponible, dégradé ou non fiable.

**Pourquoi on en parle.** Parce que la dépendance décrite à l'entrée précédente est massive, largement invisible, et que sa remise en cause est devenue un sujet d'ingénierie sérieux dans de nombreux domaines civils.

**Comment ça fonctionne.** Cinq familles de méthodes, souvent combinées.

**L'inertiel**, traité plus haut : autonome, mais dérivant.

**L'odométrie visuelle** : estimer son déplacement en suivant le mouvement apparent de points caractéristiques dans des images successives. Précise à court terme, dépendante de la texture de l'environnement et de l'éclairement, et dérivant elle aussi.

**L'appariement de terrain** : comparer ce que l'on perçoit — relief, image, signature magnétique, profondeur — à une carte de référence embarquée. Ne dérive pas, mais exige une carte, à jour, du territoire survolé ou parcouru.

**La navigation par signaux d'opportunité** : exploiter des émissions non destinées à la navigation — télécommunications, diffusion — dont la position des émetteurs est connue.

**La navigation céleste**, retrouvée avec l'automatisation : mesurer la position d'astres, ce qui est insensible à toute perturbation terrestre mais exige une visibilité du ciel et une référence de temps.

**Où vous rencontrerez le terme.** Le sujet concerne l'aéronautique, la marine, les sous-marins, les robots en intérieur, les tunnels et les mines, les engins forestiers et la défense.

**Ce que ça permet.** On poursuit une mission quand le signal manque, on travaille là où il n'a jamais existé et l'on repère une incohérence entre deux sources. Ce dernier point compte souvent davantage que les deux autres : savoir que sa position est fausse évite l'accident.

**Ce qui bloque.** **Aucune méthode n'est bonne partout.** L'inertiel dérive, la visuelle dépend de la scène, l'appariement dépend d'une carte, les signaux d'opportunité dépendent d'une infrastructure tierce. La combinaison est donc la règle — mais **elle ajoute ses propres modes de défaillance** : recalage entre sources, arbitrage en cas de désaccord, et corrélation des erreurs quand deux sources sont affectées par la même cause.

**De quoi ça dépend.** Il faut des capteurs inertiels, des caméras ou d'autres capteurs de l'environnement, des cartes de référence à jour, du calcul embarqué et une horloge locale.

**Ce que cela implique.** Ce domaine illustre un mécanisme général : **une dépendance devient visible au moment où elle devient contestable.** Le positionnement satellitaire était une commodité gratuite ; il est traité comme une infrastructure dont il faut prévoir l'indisponibilité.

**Sûreté et sécurité.** Traitement au niveau du principe et des conséquences systémiques uniquement : ce volume ne décrit aucune technique de perturbation ni aucune contre-mesure opérationnelle.

**Un exemple complet.** Un drone inspecte une ligne électrique dans une vallée où le signal se perd. Pendant les premières secondes, l'inertiel suffit. Ensuite, une caméra tournée vers le sol suit le défilement du terrain et limite la dérive. Toutes les minutes, l'appareil compare ce qu'il voit à une image aérienne enregistrée avant le vol et se recale. Si les trois sources se contredisent, il ne choisit pas : il ralentit, monte et revient. La qualité de l'ensemble se juge à cette dernière règle.

**Les anciens avaient raison.** Au XVIIIe siècle, un navigateur tenait son estime en notant cap et vitesse, puis la corrigeait en observant un phare ou une étoile. C'est exactement l'architecture décrite ici. Les capteurs ont changé, le raisonnement est resté le même, et la discipline aussi : on ne fait jamais confiance à une source unique.

**À ne pas confondre avec.** **Le SLAM**, qui construit une carte tout en s'y localisant, sans référence absolue — il fournit une position relative, pas une position dans un repère global.

**Où en est-on à la fin de 2026.** Les résultats se multiplient et se diversifient. Des chercheurs du MIT localisent un robot terrestre à deux mètres près à partir d'une image aérienne ordinaire.[^f06-meridian] En août 2026, l'entreprise australienne Q-CTRL a rapporté une navigation en mer fondée sur les variations locales de la pesanteur, avec une précision d'environ un mille marin.[^f06-qctrl] Ces deux chiffres se complètent bien : le premier sert à traverser un bois, le second à traverser un océan. Tous deux émanent des équipes qui ont mené les essais.

L'aviation civile, elle, conserve ou réhabilite des moyens anciens, balises radio et inertiel, au lieu d'en exiger de nouveaux. La condition de révision de cette fiche, une obligation de navigation de secours inscrite dans une certification civile générale, n'est pas remplie.

> ⏱ **État au 30/12/2026** — 🔬 émergent en diffusion, sous l'effet direct du brouillage. Démonstrations convaincantes sur image aérienne et sur carte de pesanteur ; pas encore d'obligation générale dans le civil.
>
> 🔄 **À revoir si** un référentiel de certification impose une capacité de navigation de secours dans un secteur civil réglementé — ce qui transformerait un sujet d'ingénierie en obligation de conception.

**Renvois** — Couche : percevoir · Convergences : autonomie mobile (39) · Voir aussi : chapitre 45.

---

## ◆◆ Caméras événementielles

**Niveau** — composant · **Couche** — percevoir

**En une phrase.** Un capteur dont chaque pixel signale indépendamment un changement de luminosité, au lieu de produire des images entières à cadence fixe.

**Pourquoi on en parle.** Parce qu'il change la nature de la donnée produite : au lieu d'un flux d'images dont la plupart sont redondantes, on obtient un flux d'événements qui ne contient que ce qui bouge.

**Où vous rencontrerez le terme.** Vous les rencontrerez dans la mesure de vibrations, le comptage d'objets très rapides, le suivi du regard, l'observation de satellites et la recherche en robotique.

**Comment ça fonctionne.** Chaque pixel compare en permanence la luminosité qu'il reçoit à celle de son dernier signalement. Quand l'écart dépasse un seuil, il émet un événement horodaté. Il n'y a **ni image, ni cadence, ni temps de pose** — trois notions qui disparaissent.

**Ce que ça permet.** Elles datent chaque changement au millionième de seconde environ, supportent des contrastes extrêmes, puisque chaque pixel s'adapte seul, et produisent très peu de données lorsque rien ne bouge.

**Ce qui bloque.** **L'écosystème.** Les algorithmes, les jeux de données, les outils et les compétences ont tous été construits pour des images ; presque rien ne se transpose directement. C'est un cas typique du coût de sortie d'un standard dominant. S'y ajoutent le coût du capteur et l'absence d'information sur les zones immobiles.

**Ce que cela implique.** C'est une technologie qui gagne là où la cadence ou la dynamique sont le verrou — vibration, impact, scène très contrastée, mouvement rapide — et qui perd partout ailleurs, non pour des raisons physiques mais parce que l'écosystème n'existe pas.

**De quoi ça dépend.** Elles exigent des pixels complexes, donc plus grands, et surtout des algorithmes capables de travailler sur des événements isolés au lieu d'images entières.

**Une comparaison en débit.** Une caméra d'un million de pixels filmant mille images par seconde produit environ un gigaoctet par seconde, que la scène change ou non. Une caméra événementielle placée devant une machine à l'arrêt ne produit presque rien. Mais si l'éclairage scintille ou si le capteur lui-même se déplace, tous les pixels changent à la fois et l'avantage disparaît. C'est la première question à poser : dans votre usage, quelle part de l'image bouge ?

**À ne pas confondre avec.** **Une caméra rapide**, qui produit beaucoup d'images ordinaires. Ici, il n'y a pas d'images du tout.

**Où en est-on à la fin de 2026.** La progression est régulière et discrète. Le suivi du regard dans les lunettes et les casques, où la sobriété compte plus que tout, apparaît comme un débouché naturel. Du côté des algorithmes, on convertit encore souvent les événements en pseudo-images afin de réutiliser les modèles existants, ce qui abandonne une partie de leur intérêt. La condition de révision vise précisément la fin de ce compromis.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Capteurs disponibles commercialement, applications industrielles de niche établies, adoption générale limitée par l'écosystème logiciel.
>
> 🔄 **À revoir si** des modèles d'apprentissage traitant nativement des flux d'événements atteignent des performances comparables à celles obtenues sur images sur une tâche de référence.

**Renvois** — Couche : percevoir · Convergences : robotique généraliste (36), intelligence distribuée (38).

---

## ◆ Acoustique sous-marine

**Niveau** — famille · **Couche** — percevoir

**En une phrase.** Utiliser le son pour détecter, mesurer et communiquer sous l'eau, où les ondes électromagnétiques ne se propagent pratiquement pas.

**Où vous rencontrerez le terme.** Hydrographie · pêche · offshore et énergies marines · surveillance d'infrastructures sous-marines · robotique sous-marine · applications de défense.

**Ce que ça permet.** On cartographie les fonds, on localise un objet immergé, on écoute l'activité d'un port ou d'une espèce et l'on transmet quelques données à un engin en plongée.

**Ce qui bloque.** **La vitesse du son.** Environ mille cinq cents mètres par seconde, soit deux cent mille fois plus lent que la lumière : les délais de mesure et de communication se comptent en secondes, ce qui borne toute boucle de contrôle et toute coordination. S'y ajoutent la forte dépendance aux conditions du milieu — température, salinité, profondeur courbent les trajets — et un débit de communication très faible.

**Sentir le délai.** Un sonar interroge un objet situé à dix kilomètres. L'écho revient au bout de treize secondes. Pendant ce temps, un navire à vingt nœuds s'est déplacé de 130 mètres. Aucun progrès de l'électronique ne raccourcira cette attente. Voilà pourquoi, sous l'eau, on conçoit des engins qui décident seuls et des opérateurs qui raisonnent en intentions.

**À ne pas confondre avec.** **Le radar**, inutilisable sous l'eau, et **le lidar**, dont la portée y est de quelques dizaines de mètres au mieux.

**Où en est-on à la fin de 2026.** La protection des câbles et des conduites sous-marines relance le domaine. Le Royaume-Uni propose par exemple des peines allant jusqu'à quatorze ans de prison pour leur sabotage, en rappelant que ces câbles transportent 99 % de son trafic international de données.[^f06-cables] Surveiller des milliers de kilomètres de fond suppose des capteurs acoustiques, des engins autonomes et, comme le montre le chapitre suivant, le câble lui-même transformé en microphone.

> ⏱ **État au 30/12/2026** — 🏭 déployé, domaine mature, relancé par la surveillance des infrastructures sous-marines et par l'autonomie des engins porteurs.
>
> 🔄 **À revoir si** un moyen de communication sous-marine à haut débit et longue portée devient disponible — ce qui lèverait la contrainte la plus structurante du domaine.

**Renvois** — Couche : percevoir · Convergence : autonomie mobile (39).

---

## Panorama à la fin de 2026 : quand la position devient contestable

### Un service gratuit que tout le monde croyait acquis

Pendant trente ans, le positionnement par satellite a fonctionné comme l'eau courante. Les concepteurs l'ont branché partout : dans les avions, les ports, les réseaux mobiles, les tracteurs. Puis il s'est mis à manquer. D'abord près des zones de guerre, ensuite dans des régions entières traversées par des vols et des navires civils. Personne n'a changé de technologie entre-temps. Ce qui a changé, c'est qu'une dépendance oubliée est redevenue visible.

### Deux attaques différentes, deux parades différentes

Le **brouillage** recouvre le signal par du bruit. L'appareil sait qu'il a perdu sa position et peut prévenir. Le **leurrage** envoie un faux signal bien formé. L'appareil affiche alors une position nette, stable et fausse. Le premier est gênant, le second est dangereux.

Le tableau suivant résume ce que chaque parade apporte réellement.

| Parade | Face au brouillage | Face au leurrage |
|---|---|---|
| Plusieurs constellations et fréquences | aide partielle | aide partielle |
| Authentification des signaux | aucun effet | forte, si le récepteur l'exploite |
| Inertiel de bonne qualité | tient un temps limité | révèle l'incohérence |
| Image ou carte embarquée | forte si l'environnement s'y prête | révèle l'incohérence |
| Horloge locale stable | protège l'heure pendant des heures ou des jours | révèle l'incohérence |

On y lit une règle simple : aucune ligne ne suffit seule, et trois d'entre elles servent surtout à **détecter que quelque chose ne va pas**.

### Ce qu'une organisation ordinaire peut faire

Il n'est pas nécessaire d'exploiter des avions pour être concerné. Quatre actions sont à la portée de la plupart des structures.

1. Recenser les équipements qui utilisent une antenne satellite, y compris pour l'heure seulement.
2. Vérifier ce que chacun fait en cas de perte du signal : s'arrête-t-il, continue-t-il, prévient-il ?
3. Ajouter une seconde source d'heure indépendante pour les systèmes qui en dépendent, notamment les journaux de sécurité.
4. Demander aux fournisseurs, lors du prochain renouvellement, si le récepteur exploite l'authentification de Galileo.

La troisième action est la plus rentable. Une heure fausse de quelques secondes suffit à rendre incohérente l'enquête qui suit un incident informatique.

[^f06-hesai]: Automotive World, [Hesai dépasse 1,6 million de lidars livrés](https://www.automotiveworld.com/news/hesai-posts-first-ever-profit-as-lidar-shipments-pass-1-6m-units/), 2026.
[^f06-robosense]: Gasgoo, [la croissance du lidar hors automobile](https://autonews.gasgoo.com/articles/news/lidar-growth-accelerates-as-non-automotive-markets-take-off-2074499746373615616), 2026.
[^f06-echodyne]: Breaking Defense, [Shield AI rachète Echodyne](https://breakingdefense.com/2026/11/shield-ai-acquires-radar-firm-echodyne-in-5-3b-deal/), novembre 2026.
[^f06-toulon]: Zone Militaire, [des drones près de sites militaires de la région de Toulon](https://www.opex360.com/2026/10/21/des-drones-non-autorises-ont-ete-detectes-aux-abords-et-au-dessus-de-sites-militaires-de-la-region-de-toulon/), octobre 2026.
[^f06-iceye]: Agence spatiale européenne, [la mission ICEYE](https://earth.esa.int/web/guest/missions/3rd-party-missions/current-missions/iceye), consulté en décembre 2026.
[^f06-umbra]: Breaking Defense, [les nouveaux satellites radar d'Umbra et d'ICEYE](https://breakingdefense.com/2026/11/umbra-iceye-tout-higher-resolution-radar-imaging-with-new-satellites/), novembre 2026.
[^f06-nisar]: ISRO, [diffusion des données NISAR en bande S](https://www.isro.gov.in/NISARS_Band_SAR_Data_Products_Release.html), 2026.
[^f06-kosmos]: Numerama, [un satellite militaire russe suit un satellite radar](https://www.numerama.com/sciences/2355735-une-etape-sans-precedent-un-satellite-militaire-russe-traque-un-satellite-radar-utilise-par-lukraine.html), octobre 2026.
[^f06-iata]: IATA, [plan commun avec l'EASA face aux interférences GNSS](https://www.iata.org/en/pressroom/2025-releases/2025-06-18-01/), juin 2025.
[^f06-otan]: Spécial Défense, [le brouillage du 3 novembre](https://specialdefense.over-blog.com/2026/11/guerre-en-ukraine-le-brouillage-gps-atteint-des-sommets-une-ligne-de-front-de-2000-km-identifiee-le-long-des-frontieres-de-l-otan.html), novembre 2026.
[^f06-osnma]: EUSPA, [Galileo OSNMA Day 2026](https://www.euspa.europa.eu/newsroom-events/news/galileo-osnma-day-2026), février 2026.
[^f06-esa]: Agence spatiale européenne, [Galileo face au leurrage, essais en conditions réelles](https://www.esa.int/Applications/Satellite_navigation/Galileo_vs._spoofing_ESA_tests_in_real-world_environments), septembre 2026.
[^f06-meridian]: Décryptage DCOD, [Meridian, la localisation sans GPS du MIT](https://dcod.ch/2026/12/24/mit-meridian-robots-sans-gps/), décembre 2026.
[^f06-qctrl]: The Quantum Insider, [l'essai en mer de Q-CTRL](https://thequantuminsider.com/2026/08/27/q-ctrl-demonstrates-gps-free-quantum-gravimetric-navigation-demonstration-in-maritime-field-trial/), août 2026.
[^f06-cables]: The Record, [les peines proposées au Royaume-Uni](https://therecord.media/uk-undersea-cables-sabotage-new-sentencing-guidelines), octobre 2026.

---
