---
title: Chapitre 17 — Mobilité autonome
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie V — Agir (couche D)
  - index.md
---

La rue est l'environnement le plus difficile de toute la couche. Une mine est fermée au public, le fond de la mer est vide. Dans une rue, un enfant court après un ballon, un livreur roule à contresens, un agent contredit le feu. Personne n'a été prévenu qu'une machine passait.

Des quatre fiches, la plus utile est sans doute la deuxième. Le **domaine de conception opérationnelle** est peu connu du public, mais il donne la bonne question à poser devant n'importe quelle machine dite autonome.

---

## ◆◆◆ Véhicules autonomes

*Couche : Agir, Percevoir, Apprendre et décider · Nature : plateforme*

> **En clair.** C'est une voiture, un taxi ou un camion qui conduit sans humain, au moins dans certaines conditions. Le passager peut lire ou dormir, et personne ne tient le volant.

C'est **le cas d'école de l'écart entre annonce et déploiement** — le volume 1 l'a instruit — et la capacité est désormais démontrée en exploitation commerciale, ce qui déplace la question.

![Voiture d'essai blanche et verte avec capteurs sur le toit, dans une rue ensoleillée.](../../../../assets/frontieres-technologiques-vol-2-17-voiture-autonome.webp){ width="587" }

*Une voiture d'essai de Zoox à Miami, en avril 2026. Les capteurs dépassent du toit et des angles. Crédit : Phillip Pessar, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Zoox_Self_Driving_Car_Brickell,_Miami_April_2026.jpg), CC BY 4.0.*

### Comment ça fonctionne

Une chaîne en quatre étages : **perception** — combiner caméras, radars et souvent lidars pour construire une représentation de l'environnement ; **localisation** — se situer précisément, généralement par rapport à une carte préétablie ; **prédiction et planification** — anticiper le comportement des autres usagers et choisir une trajectoire ; **contrôle** — exécuter cette trajectoire.

**Les niveaux d'automatisation.** Une échelle normalisée à six niveaux structure le vocabulaire du secteur. Le point qui compte : **la frontière décisive se situe entre le niveau où l'humain doit rester prêt à reprendre et celui où il ne le doit plus**. En dessous, la responsabilité reste au conducteur ; au-dessus, elle bascule vers le système et son exploitant — ce qui change entièrement l'économie, l'assurance et les exigences de preuve.

| Niveau | Qui conduit | Exemple |
|---|---|---|
| 0 | l'humain, éventuellement averti par une alarme | alerte de franchissement de ligne |
| 1 | l'humain, aidé sur la vitesse ou sur la direction | régulateur de distance |
| 2 | l'humain, aidé sur les deux, qui surveille en permanence | la plupart des « pilotes automatiques » vendus au public |
| 3 | la machine, mais l'humain doit reprendre quand elle le demande | embouteillages sur autoroute |
| 4 | la machine seule, dans une zone et des conditions fixées | robotaxis |
| 5 | la machine seule, partout et toujours | n'existe pas |

Cette échelle vient de l'organisme américain SAE. Un niveau élevé n'est pas forcément meilleur : le niveau 3 est souvent jugé le plus délicat, puisqu'il demande à quelqu'un qui ne regardait plus la route de redevenir conducteur en quelques secondes.

**Pourquoi les kilomètres ne suffisent pas.** Aux États-Unis, il survient un peu plus d'un mort pour cent millions de miles parcourus. Pour démontrer par la seule statistique qu'un véhicule autonome fait mieux, il faudrait donc des centaines de millions de miles, avec un logiciel inchangé.[^f17-rand] Or le logiciel change tous les mois. Les exploitants comparent pour cette raison des événements plus fréquents, blessures ou déclenchements d'airbag, et complètent avec la simulation.

**Lire une statistique de sécurité.** Quatre questions suffisent. À quels conducteurs compare-t-on : tous, ou les conducteurs attentifs ? Sur les mêmes routes, aux mêmes heures ? Qui a compté ? Et que fait-on des perturbations sans blessé, comme un véhicule arrêté devant des pompiers ?

### À quoi cela sert

Vous rencontrerez le sujet sous quatre formes qu'il faut séparer : le taxi sans conducteur dans quelques villes, le camion sur autoroute, la navette sur trajet fixe et l'aide à la conduite de votre propre voiture. Seules les deux premières changent aujourd'hui l'économie du transport.

On peut offrir un service de transport dont le prix ne comprend pas de conducteur, réduire les accidents dus à l'inattention, l'alcool ou la fatigue, et rendre leur mobilité à des personnes qui ne conduisent pas.

### Ce qui bloque encore

**La démonstration de sûreté, très loin devant la perception.** Le volume 1 l'a établi : on ne peut pas énumérer les situations d'un système ouvert sur le monde, donc on ne peut pas démontrer exhaustivement, donc l'assureur ne peut pas tarifer facilement le risque. **L'assurabilité est un meilleur indicateur avancé de déploiement que n'importe quelle annonce technique.**

S'y ajoutent l'**extension du domaine d'exploitation**, qui se fait ville par ville et condition par condition ; le **coût de la supervision à distance**, dont le ratio détermine l'économie réelle ; et le **renouvellement du parc** pour les véhicules particuliers, qui borne toute transformation à l'échelle du parc quel que soit le succès sur le flux.

### Conséquences et dépendances

**Ce que cela implique.** La question n'est plus « est-ce que ça marche » mais **« dans quel domaine, à quel ratio de supervision, et sous quel régime de responsabilité »**. Ces trois grandeurs sont observables et rarement publiées ensemble.

**Sûreté et sécurité.** Le logiciel agit sur le monde physique : l'intégrité des commandes et la disponibilité du contrôle passent avant la confidentialité. Il faut aussi examiner la dépendance à une carte et à un signal de positionnement, le comportement en cas de perte de liaison et la capacité de l'exploitant à immobiliser proprement toute une flotte.

### À ne pas confondre avec

**L'assistance à la conduite**, où le conducteur reste responsable et doit rester prêt — la confusion entre les deux est la plus dangereuse du domaine, et elle a des conséquences documentées.

### Où en est-on à la fin de 2026

Le changement d'échelle est réel. Waymo dit avoir terminé 2026 avec plus de 7 000 véhicules dans 15 villes américaines, contre cinq villes en début d'année, et près d'un million de trajets par semaine.[^f17-waymo] D'après ses propres données, ses véhicules sont impliqués dans 84 % d'accidents corporels de moins que des conducteurs humains sur la même distance.[^f17-gcn] Des spécialistes contestent la comparaison ; aucune évaluation indépendante de même ampleur n'est disponible.

Les limites se voient en même temps. En novembre, la Californie a interdit à l'entreprise toutes les autoroutes de l'État après des incursions répétées dans des zones de travaux.[^f17-californie] Un rappel logiciel antérieur concernait des véhicules qui repartaient devant des bus scolaires arrêtés.[^f17-bus] Ces deux défauts ont un point commun : ce sont des règles sociales locales, provisoires et mal signalées, que tout conducteur comprend d'un regard.

Le camion progresse à une autre échelle. Aurora annonçait 250 000 miles sans conducteur au début de 2026, sur des itinéraires du Texas à l'Arizona, tout en indiquant que la météo immobilisait ses camions environ 40 % du temps au Texas l'année précédente.[^f17-aurora] En Europe, les États membres ont approuvé en décembre l'homologation du système de Tesla. Il s'agit d'une **assistance**, qui exige la surveillance permanente du conducteur, et son nom européen le dit désormais clairement.[^f17-tesla]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le taxi sans conducteur dans une quinzaine de villes américaines, 🔬 émergent pour le camion. Extension rapide, accompagnée de restrictions locales ; pas de véhicule particulier autonome.
>
> 🔄 **À revoir si** un référentiel de démonstration de sûreté applicable aux systèmes apprenants devient opposable dans une juridiction majeure — ce qui rendrait l'assurabilité traitable et permettrait une extension par cadre plutôt que par négociation locale.

**Renvois** — Couche : Agir · Courant : autonomous mobility (ch. 33) · Convergence : autonomie mobile (39).

---

## ◆◆◆ Domaine de conception opérationnelle

*Couche : Apprendre et décider, Vérifier · Nature : capacité et notion de conception*

> **En clair.** C'est la liste des conditions dans lesquelles une machine a été conçue et testée : type de route, vitesse, météo, heure, lieu. À l'intérieur, on sait comment elle se comporte. À l'extérieur, personne ne peut rien promettre.

### Ce que cette liste contient

Types de voies, plages de vitesse, conditions météorologiques, luminosité, densité de trafic, zones géographiques, état de l'infrastructure, présence ou non de piétons. Un système peut être parfaitement validé sur autoroute par temps clair et n'avoir aucun comportement caractérisé en ville sous la pluie.

**Écrire un domaine, exemple à l'appui.** « Le robot de livraison circule sur les trottoirs du campus, larges d'au moins 1,50 mètre, de 7 h à 20 h, hors neige et verglas, à 6 km/h au plus, avec une liaison mobile active. S'il perd la liaison pendant dix secondes, il s'arrête contre le mur et allume son feu. » Ces trois lignes se vérifient, se testent et s'assurent. Comparez-les à la formule « navigation urbaine autonome ».

### Trois questions à poser devant toute machine autonome

**Un — le système sait-il quand il sort de son domaine ?** C'est le problème le plus difficile, et c'est exactement la détection de sortie de distribution du chapitre 13. Un système qui ne sait pas qu'il est hors domaine continue d'agir avec la même assurance apparente.

**Deux — que fait-il alors ?** Quatre réponses possibles, aux coûts très différents : s'arrêter en sécurité, si l'arrêt est sûr ; continuer malgré la défaillance, ce qui exige de la redondance sur toute la chaîne et coûte considérablement plus ; rendre la main, ce qui suppose un humain disponible et attentif — voir l'entrée précédente ; ou réduire ses capacités, souvent la meilleure réponse et la plus difficile à concevoir, puisqu'il faut avoir prévu à l'avance ce qui peut être abandonné.

**Trois — qui en est informé, et dans quel délai ?**

**Le domaine se déplace sans prévenir.** Un chantier ouvre, un arbre pousse devant un panneau, une loi autorise les trottinettes sur la chaussée. Le système n'a pas changé, mais il vient de sortir de son domaine. Il faut donc surveiller le domaine lui-même et pas seulement la machine.

### À quoi cela sert

Vous rencontrerez la notion sous le sigle ODD, pour *operational design domain*, dans l'automobile. Elle existe ailleurs sous d'autres noms : domaine de vol en aviation, indications d'un médicament, conditions d'emploi d'une machine.

Elle rend comparable ce qui ne l'était pas, elle dit à l'assureur ce qu'il assure et elle donne à l'exploitant le droit de dire non : hors de ce domaine, le service s'arrête.

### Ce qui bloque encore

**La spécification du domaine elle-même.** Décrire exhaustivement des conditions d'usage est difficile, et un domaine trop étroit limite l'usage tandis qu'un domaine trop large ne peut pas être validé. La normalisation de ces descriptions progresse et reste incomplète.

### Conséquences et dépendances

**Ce que cela implique.** La question utile devant tout système automatisé n'est jamais « est-il autonome ? » ni « est-il fiable ? », mais : **dans quelles conditions son comportement a-t-il été validé, sait-il quand il en sort, et que fait-il alors ?** Cette formulation s'applique à un robot, à un agent logiciel, à un système d'exploitation autonome, à un dispositif médical.

### À ne pas confondre avec

**Les niveaux d'automatisation**, qui décrivent le partage de tâches entre humain et machine. Un système de niveau élevé sur un domaine étroit et un système de niveau modeste sur un domaine large sont deux propositions différentes, et le seul niveau ne permet pas de les comparer.

### Où en est-on à la fin de 2026

L'interdiction californienne en est l'illustration la plus nette. Les véhicules concernés savaient rouler sur autoroute. Ce qu'ils ne savaient pas reconnaître, c'est une autoroute **en travaux**.[^f17-californie] L'autorité a donc réduit le domaine, sans retirer l'autorisation entière. Cette réponse graduée est exactement ce que permet une description précise, et elle vaut mieux qu'un débat général sur la sûreté des voitures autonomes.

> ⏱ **État au 30/12/2026** — 🔬 émergent comme pratique formalisée, installé dans l'automobile. En 2026, un régulateur s'en est servi pour restreindre un service sans l'arrêter.
>
> 🔄 **À revoir si** la description du domaine d'emploi devient une exigence normalisée dans un secteur hors automobile.

**Renvois** — Couche : Apprendre et décider, Vérifier · Convergence : autonomie mobile (39) · Voir aussi : architecture de sûreté (ch. 30), détection de sortie de domaine (ch. 30).

---

## ◆◆ Autonomie maritime, aérienne et ferroviaire civiles

*Couche : Agir, Apprendre et décider · Nature : plateforme*

> **En clair.** Les trains, les navires et les avions s'automatisent eux aussi, mais à des vitesses très différentes. Tout dépend de ce qui se passe quand la machine ne sait plus quoi faire.

![Avant d'une rame de métro automatique, sans cabine de conduite.](../../../../assets/frontieres-technologiques-vol-2-17-metro-automatique.webp){ width="587" }

*L'avant d'une rame automatique du métro de Singapour. Le pupitre est replié et les voyageurs peuvent regarder la voie. Crédit : S5A-0043, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cab_of_T251_set_2037.jpg), CC BY-SA 2.0.*

### Trois modes, trois difficultés

La catégorie *autonomous mobility* les réunit alors que **leurs contraintes sont opposées**, et la comparaison est instructive.

**Le ferroviaire** est le mode le plus avancé et le moins commenté : voie dédiée, absence d'obstacles imprévus, signalisation coopérative. Des lignes fonctionnent sans conducteur depuis des décennies. **La difficulté n'y est pas la conduite mais l'infrastructure** : équiper une ligne existante coûte cher, et la coexistence avec des trains non équipés complique tout.

**L'aérien** dispose d'un pilotage automatique très ancien pour les phases de croisière. La difficulté se concentre sur les phases critiques, la gestion des situations non nominales, et surtout **le cadre de certification**, qui est le plus exigeant de tous les modes.

**Le maritime** de surface bénéficie de temps de réaction longs et d'un environnement peu encombré, mais souffre d'un **vide juridique international** : les conventions supposent un équipage à bord.

**Une même question, trois réponses.** Que fait la machine quand elle ne sait plus ? Un train s'arrête : c'est presque toujours sûr. Un navire ralentit et tient sa position : c'est souvent sûr. Un avion, lui, doit continuer à voler. Voilà pourquoi l'automatisation complète est banale sur certains métros et lointaine dans la cabine d'un avion de ligne, alors que les avions sont pilotés automatiquement pendant l'essentiel du vol. La possibilité de s'arrêter vaut plus que toutes les prouesses techniques.

### À quoi cela sert

Vous prenez peut-être déjà un métro sans conducteur. Le terme apparaît aussi à propos des ferrys, des cargos côtiers, des avions-taxis et du fret aérien.

Le rail y gagne de la fréquence, le maritime de la place et de l'endurance, l'aérien des vols de fret sur des lignes trop peu rentables pour un équipage.

### Conséquences et dépendances

**Ce que cela implique.** Sur les trois modes, **la difficulté dominante est institutionnelle et non technique** — infrastructure pour le rail, certification pour l'aérien, droit international pour le maritime. C'est l'inverse du routier, où la difficulté technique de l'environnement ouvert reste réelle.

### À ne pas confondre avec

**Le pilotage automatique**, présent depuis longtemps dans l'aérien et le maritime, qui exécute une consigne sans gérer les situations imprévues.

### Où en est-on à la fin de 2026

Le maritime vient de recevoir son premier texte mondial. Le code sur les navires autonomes, non obligatoire, s'applique depuis le 1er juillet 2026 aux navires de charge, et une version contraignante est visée pour 2032.[^f17-imo] Il ne remplace pas les conventions qui supposent un équipage, mais il donne un vocabulaire commun aux États, aux assureurs et aux armateurs. Dans l'aérien, la réduction de l'équipage sur les vols commerciaux reste un sujet disputé, où les pilotes, les autorités et les compagnies ne s'accordent pas.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le ferroviaire sur lignes dédiées, 🔬 émergent pour le maritime, qui dispose depuis juillet 2026 d'un code international non obligatoire ; cadre en construction pour l'aérien.
>
> 🔄 **À revoir si** une convention internationale sur la navigation commerciale sans équipage aboutit.

**Renvois** — Couche : Agir, décider.

---

## ◆◆ Localisation et cartographie

*Couche : Percevoir, Apprendre et décider · Nature : capacité*

> **En clair.** Se localiser, c'est savoir où l'on est. Cartographier, c'est dessiner les lieux. Une machine doit souvent faire les deux à la fois, comme un explorateur dans une grotte qui trace son plan en avançant.

### Deux approches complémentaires

**La cartographie préétablie.** On relève au préalable l'environnement avec une précision élevée, et le véhicule s'y localise en comparant ce qu'il perçoit à cette carte. Précision excellente, mais **la carte doit être maintenue** : travaux, marquages effacés, signalisation modifiée. C'est un coût d'exploitation continu, et c'est ce qui limite l'extension géographique.

**La cartographie et localisation simultanées.** Le système construit sa carte en se déplaçant, tout en s'y localisant. Aucune préparation nécessaire, mais la position obtenue est relative et dérive — sauf recalage sur une référence externe.

La seconde approche porte le sigle **SLAM** (*simultaneous localization and mapping*). Elle ressemble à un problème sans début : pour dessiner la carte, il faut savoir où l'on est, et pour savoir où l'on est, il faut une carte. La solution consiste à estimer les deux ensemble et à corriger l'une par l'autre à chaque nouvelle observation.

**La boucle qui se referme.** Marchez les yeux bandés en comptant vos pas : votre erreur grandit à chaque mètre. Touchez soudain une porte que vous reconnaissez, et toute l'erreur accumulée se corrige d'un coup. C'est ce que fait un robot lorsqu'il revient à un endroit connu. Toute la qualité de ces systèmes tient à cette reconnaissance. S'il confond deux couloirs semblables, il corrige à tort et déforme toute sa carte.

**Une carte est aussi un document sensible.** Elle décrit l'intérieur d'une usine, d'un hôpital ou d'un domicile avec une précision qu'aucun plan n'avait. Demandez où elle est stockée, qui peut la consulter et comment on l'efface.

### À quoi cela sert

Vous utilisez ces techniques sans le savoir : un aspirateur robot qui dessine votre appartement, un casque de réalité mixte qui garde un objet virtuel sur la table, un téléphone qui affiche une flèche dans la rue.

Une machine sait où elle se trouve là où le satellite est muet, retrouve un lieu déjà visité et partage une même carte avec d'autres.

### Ce qui bloque encore

**Le coût de maintien de la carte**, qui croît avec la surface couverte et qui est le facteur limitant réel de l'extension. **La dérive** pour l'approche sans carte. **Les environnements peu texturés ou répétitifs**, où la localisation visuelle échoue — couloirs identiques, tunnels, champs.

### Conséquences et dépendances

**Ce que cela implique.** Le choix entre les deux approches est un arbitrage entre **coût de préparation** et **précision garantie**. C'est un cas où le verrou est logistique — qui relève la carte, à quelle fréquence, et qui paie — plutôt que technique.

### À ne pas confondre avec

**Le positionnement par satellite** (ch. 6), qui donne une position absolue mais insuffisamment précise et indisponible en intérieur, en tunnel ou en environnement urbain dense.

### Où en est-on à la fin de 2026

La tendance est à des cartes plus légères. Les travaux du MIT cités au chapitre 14 localisent un robot à environ deux mètres à partir d'une image aérienne ordinaire.[^f17-meridian] C'est insuffisant pour tenir une voie de circulation, mais suffisant pour traverser un parc ou rejoindre un bâtiment, sans aucune préparation du terrain. Le compromis entre précision et préparation n'a pas disparu, il s'est déplacé.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Les cartes fines restent coûteuses à tenir à jour ; des méthodes sans préparation couvrent un nombre croissant d'usages qui tolèrent quelques mètres d'erreur.
>
> 🔄 **À revoir si** un système atteint des performances de localisation suffisantes sans cartographie préétablie dans un environnement urbain dense.

**Renvois** — Couche : Percevoir, Apprendre et décider · Convergence : autonomie mobile (39).

[^f17-rand]: RAND, [Driving to Safety](https://www.rand.org/pubs/research_reports/RR1478.html), 2016.
[^f17-waymo]: Waymo, [bilan de l'année 2026](https://waymo.com/blog/2026/12/2026-year-in-review/), décembre 2026.
[^f17-gcn]: GCN, [les chiffres de sécurité annoncés par Waymo](https://gcn.com/waymo-closes-2026-000-robotaxis-across/24222/), décembre 2026.
[^f17-californie]: The Robot Report, [la Californie interdit les autoroutes à Waymo](https://www.therobotreport.com/california-dmv-bars-waymo-avs-from-operating-on-the-states-freeways/), novembre 2026.
[^f17-bus]: The Robot Report, [le rappel logiciel lié aux bus scolaires](https://www.therobotreport.com/waaymo-recalls-robotaxi-software-after-school-bus-safety-failures/), décembre 2025.
[^f17-aurora]: Transport Topics, [l'extension du réseau d'Aurora](https://www.ttnews.com/articles/aurora-earnings-q4-2025), février 2026.
[^f17-tesla]: Next, [l'homologation européenne de la conduite assistée de Tesla](https://next.ink/274115/la-conduite-assistee-de-tesla-obtient-le-feu-vert-des-etats-membres-de-lue/), décembre 2026.
[^f17-imo]: Organisation maritime internationale, [adoption du code MASS](https://www.imo.org/en/mediacentre/pressbriefings/pages/imo-adopts-mass-code.aspx), mai 2026.
[^f17-meridian]: Décryptage DCOD, [Meridian, la localisation sans GPS du MIT](https://dcod.ch/2026/12/24/mit-meridian-robots-sans-gps/), décembre 2026.

---
