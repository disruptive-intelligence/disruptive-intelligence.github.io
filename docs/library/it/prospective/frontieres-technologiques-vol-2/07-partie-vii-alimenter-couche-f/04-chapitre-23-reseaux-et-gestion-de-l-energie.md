---
title: Chapitre 23 — Réseaux et gestion de l'énergie
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VII — Alimenter (couche F)
  - index.md
---

Entre une centrale et une prise, il y a un réseau. On n'y pense jamais, sauf lorsqu'il tombe en panne ou lorsqu'il refuse un nouveau client. C'est pourtant là que se situe aujourd'hui l'obstacle le plus visible de toute la couche.

Quatre fiches décrivent des techniques. La quatrième, sur le raccordement, décrit un délai. C'est probablement la plus utile du chapitre à qui veut comprendre pourquoi un projet annoncé n'existe toujours pas.

---

## ◆◆◆ Réseaux électriques pilotés

*Couche : Alimenter, Apprendre et décider, Relier · Nature : système*

> **En clair.** Un réseau piloté, ou réseau intelligent, est un réseau électrique équipé de capteurs et de commandes. Il ajuste en permanence la production, les batteries et certaines consommations pour que tout reste en équilibre.

**Le réseau électrique ne stocke rien** : à chaque instant, production et consommation doivent s'équilibrer, aux pertes près. Toute la difficulté de l'électrification découle de cette contrainte.

### Comment ça fonctionne

Si la production dépasse la consommation, la fréquence du réseau monte ; si elle est inférieure, elle baisse. Un écart trop important déclenche des protections, qui déconnectent des équipements — ce qui aggrave le déséquilibre. **C'est un mécanisme d'effondrement en cascade**, et il se propage en quelques secondes, bien plus vite qu'aucune intervention humaine.

**L'inertie amortit les écarts.** Les grandes masses tournantes des alternateurs classiques stockent de l'énergie cinétique et ralentissent la variation de fréquence, laissant le temps aux régulations d'agir. **Les sources connectées par électronique de puissance ne fournissent pas naturellement cette inertie** — elles peuvent l'émuler, mais c'est une fonction à concevoir, non une propriété physique offerte.

C'est un cas net du mécanisme du volume 1 : **résoudre un problème en révèle un autre qui n'existait pas.**

**Le vélo à plusieurs.** Imaginez un tandem géant qui monte une côte à vitesse constante. Si un cycliste arrête de pédaler, la vitesse baisse un peu et les autres forcent. La lourdeur du vélo laisse une ou deux secondes pour réagir : c'est l'inertie. Un vélo très léger ralentit aussitôt. Un réseau qui remplace ses alternateurs par des panneaux solaires garde assez d'énergie, mais il devient plus nerveux. Des onduleurs bien programmés et des masses tournantes conservées à vide lui rendent une partie de cette lourdeur.

**La fréquence et la tension.** On parle beaucoup de la première, qui est la même dans tout le réseau. La seconde est locale : elle peut être trop haute dans une région et correcte dans une autre. La corriger demande des équipements placés au bon endroit. Un réseau peut donc avoir exactement assez de production et s'effondrer quand même, parce que sa tension n'est pas tenue.

**Ce que le pilotage apporte.** De la **flexibilité** : déplacer une consommation dans le temps, moduler un stockage, agréger de petits moyens dispersés pour qu'ils se comportent comme un moyen unique. C'est ce qui permet d'accueillir des sources variables sans multiplier les moyens de secours.

L'exemple le plus ancien se trouve peut-être chez vous. Le chauffe-eau qui démarre la nuit sur un signal du réseau déplace une consommation vers les heures creuses. Lorsqu'on demande au contraire à un client de réduire sa consommation pendant une pointe, on parle d'**effacement**.

### À quoi cela sert

Vous rencontrerez le sujet derrière les mots « réseau intelligent », « flexibilité », « effacement » ou « stabilité », et dans chaque débat sur la place des énergies variables.

On raccorde davantage de production variable, on évite certaines coupures en réduisant une consommation choisie, on retarde des travaux coûteux et l'on remet plus vite le courant après un incident.

### Ce qui bloque encore

**La congestion.** Le pilotage ne crée aucune capacité de transport : une production que le réseau ne peut pas évacuer reste inutilisable, quelle que soit l'intelligence de la conduite. **Confondre flexibilité et capacité est la confusion la plus coûteuse du domaine.**

S'y ajoutent l'**observabilité** des réseaux de distribution, historiquement peu instrumentés ; la **coordination** entre acteurs multiples ; et les **modèles de marché**, qui doivent rémunérer la flexibilité pour qu'elle existe.

### Conséquences et dépendances

**Sûreté et sécurité.** Le pilotage d'un réseau est un système numérique dont une défaillance produit des conséquences physiques immédiates et étendues. **C'est le cas le plus net du volume où le logiciel agit directement sur le monde**, et où les modèles de menace du système d'information ne suffisent pas : l'intégrité des commandes et la disponibilité du contrôle priment sur la confidentialité.

**De quoi ça dépend.** Il dépend de capteurs jusque dans les quartiers, de télécommunications fiables, d'automates, de prévisions météorologiques et de contrats qui rémunèrent la souplesse.

### À ne pas confondre avec

**Le comptage communicant**, qui est une brique d'observabilité et non un système de conduite.

### Où en est-on à la fin de 2026

C'est ce qui s'est passé en Espagne et au Portugal le 28 avril 2025. Le rapport final, publié en mars 2026, décrit une montée rapide de la tension suivie de déconnexions en cascade.[^f23-entsoe] Il met en cause l'insuffisance du contrôle de la tension plutôt que l'énergie renouvelable en elle-même.[^f23-pvmag] Les experts recommandent notamment que les installations raccordées par électronique participent activement à ce réglage, au lieu de se contenter d'injecter.

La leçon dépasse le réseau électrique. Une défaillance rare a révélé une fonction que les anciennes centrales assuraient sans qu'on la nomme, et que personne n'avait explicitement confiée aux nouvelles.

> ⏱ **État au 30/12/2026** — 🏭 déployé au niveau du transport, 🔬 émergent au niveau de la distribution. La coupure ibérique de 2025, expliquée par un défaut de contrôle de la tension, fait évoluer les exigences envers les installations raccordées par électronique.
>
> 🔄 **À revoir si** un grand réseau fonctionne durablement avec une part majoritaire de sources sans inertie mécanique.

**Renvois** — Couche : Alimenter, Apprendre et décider · Courant : smart grid (ch. 34) · Convergence : énergie et calcul (40).

---

## ◆◆ Électronique de puissance avancée

*Couche : Alimenter · Nature : composant*

> **En clair.** Ce sont les appareils qui transforment l'électricité pour l'adapter à chaque usage : le chargeur du téléphone, l'onduleur des panneaux solaires, le variateur d'un moteur. Ils sont partout, et personne ne les remarque.

![Station de conversion électrique entourée de pylônes, dans une plaine.](../../../../assets/frontieres-technologiques-vol-2-23-courant-continu.webp){ width="587" }

*L'arrivée d'une liaison à courant continu au Manitoba, au Canada. Le bâtiment abrite l'électronique qui transforme ce courant en courant alternatif. Crédit : J. Lindsay, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nelson_River_Bipoles_1_and_2_Terminus_at_Rosser.jpg), CC BY-SA 3.0.*

**Ces composants sont présents dans presque toutes les chaînes énergétiques**. Le volume 1 l'a établi : dans une chaîne, les rendements se multiplient. Un point gagné ici se répercute partout.

### Quatre transformations de base

| Appareil | Ce qu'il fait | Où le trouver |
|---|---|---|
| Redresseur | change l'alternatif en continu | chargeur de téléphone |
| Onduleur | change le continu en alternatif | installation solaire, voiture électrique |
| Hacheur | change la tension d'un courant continu | ordinateur, voiture |
| Variateur | change la fréquence, donc la vitesse d'un moteur | ascenseur, pompe, ventilateur |

Tous reposent sur la même astuce. On ouvre et l'on ferme un interrupteur très vite. S'il est fermé la moitié du temps, la moitié de la tension passe en moyenne. Des composants annexes lissent le résultat, comme une roue lourde lisse les coups de pédale. Les semi-conducteurs à grand gap du chapitre 19 rendent ces interrupteurs plus rapides, donc l'appareil plus petit et plus économe.

**Le ventilateur et son robinet.** Beaucoup de moteurs tournent à pleine vitesse pendant qu'un volet freine l'air en aval, comme si l'on conduisait en accélérant et en freinant à la fois. Un variateur réduit directement la vitesse. Pour un ventilateur, la puissance dépend du cube de cette vitesse : à 80 %, il ne consomme plus qu'environ la moitié. Un boîtier modeste, connu depuis des décennies, économise ainsi parfois davantage qu'une percée très médiatisée.

### À quoi cela sert

Elle se trouve dans le chargeur de votre téléphone, l'onduleur d'un toit solaire, le variateur d'un ascenseur, la chaîne de traction d'un train et les stations de conversion de lignes sous-marines.

On raccorde des sources qui ne produisent pas du courant alternatif à la bonne fréquence, on règle finement la vitesse d'un moteur, on transporte du courant continu sur de longues distances et l'on relie des réseaux qui ne sont pas synchronisés.

### Ce qui bloque encore

**La dissipation thermique**, qui borne la puissance réellement commutable dans un volume donné. **Les perturbations électromagnétiques** engendrées par la commutation rapide, qui exigent une conception soignée — le gain ne s'obtient pas en remplaçant un composant. Et **le coût** des semi-conducteurs à grand gap, qui conditionnent les meilleures performances.

### Conséquences et dépendances

**Ce que cela implique.** C'est **une technologie habilitante au sens strict** : invisible pour l'utilisateur, présente partout, et dont le progrès conditionne celui de nombreuses autres couches — véhicules, réseaux, alimentations d'installations de calcul, actionneurs.

**De quoi ça dépend.** Elle dépend des semi-conducteurs à grand gap du chapitre 19, de composants magnétiques, de condensateurs, du refroidissement et d'algorithmes de commande.

### Où en est-on à la fin de 2026

Cette vieille idée redevient stratégique, parce que l'électricité manque plus vite que les machines. Les quelque 50 millions de moteurs industriels et commerciaux américains consomment souvent beaucoup plus que nécessaire. Selon une étude de 2021, seuls 16 % des systèmes industriels et 4 % des systèmes commerciaux avaient un variateur.[^f23-vfd] Des gigawatts pourraient être libérés sans construire une centrale.

La condition de révision se rapproche aussi du côté des centres de calcul, où les alimentations en courant continu à 800 volts passent des démonstrations aux contrats, comme on l'a vu au chapitre 19.

> ⏱ **État au 30/12/2026** — 🏭 déployé, en évolution rapide sous l'effet des semi-conducteurs à grand gap. L'architecture à courant continu entre dans les centres de calcul ; le potentiel des variateurs de vitesse reste largement inexploité.
>
> 🔄 **À revoir si** les architectures à courant continu se généralisent dans les bâtiments ou les installations de calcul.

**Renvois** — Couche : Alimenter · Voir aussi : semi-conducteurs à grand gap (ch. 19), actionneurs (ch. 15).

---

## ◆◆ Microgrids et centrales virtuelles

*Couche : Alimenter, Apprendre et décider · Nature : système*

> **En clair.** Un microgrid est un petit réseau capable de vivre seul, par exemple celui d'un hôpital qui continue à fonctionner pendant une panne. Une centrale virtuelle réunit au contraire des milliers d'équipements dispersés et les commande comme une seule centrale.

### Comment ça fonctionne

Un **microgrid** rassemble production, stockage et consommation sur un périmètre restreint, et peut se séparer du réseau principal pour continuer à fonctionner. Une **centrale virtuelle** agrège des moyens dispersés — panneaux, batteries, véhicules, consommations pilotables — pour qu'ils se présentent au marché comme un moyen unique.

**Dix mille batteries ne valent pas dix mille fois une batterie.** Une entreprise annonce 10 000 foyers équipés de 5 kilowatts, soit 50 mégawatts. Au moment de l'appel, certaines batteries sont vides, d'autres réservées par leurs propriétaires, d'autres hors ligne. Si 60 % répondent, on obtient 30 mégawatts. La bonne nouvelle est que ce taux devient prévisible avec le nombre. On peut donc compter sur 30 mégawatts, à condition de ne jamais en avoir vendu 50.

### À quoi cela sert

Des hôpitaux, des bases militaires, des îles et des campus exploitent des microgrids. Une centrale virtuelle peut se cacher derrière l'application qui recharge votre voiture pendant la nuit.

On maintient des services essentiels pendant une panne, on fait participer au marché des équipements trop petits pour y accéder seuls et l'on évite certains renforcements locaux.

### Ce qui bloque encore

**La complexité de la conduite**, notamment le passage entre mode connecté et mode isolé. **Les modèles économiques**, qui dépendent entièrement des règles de marché et de tarification — ce sont des dispositifs dont la viabilité est déterminée par la réglementation. Et **la disponibilité effective** des moyens agrégés, qui appartiennent à des tiers dont l'engagement est variable.

### Conséquences et dépendances

**Sûreté et sécurité.** Des milliers d'appareils commandés à distance forment une cible unique. Une mise à jour défectueuse ou malveillante qui les arrêterait au même instant produirait le choc que l'agrégation cherche à éviter. Il faut donc échelonner les commandes, limiter ce qu'un seul acteur peut piloter et prévoir un comportement sûr en l'absence de liaison.

**De quoi ça dépend.** Ils dépendent d'onduleurs capables de former eux-mêmes un réseau, de compteurs communicants, d'un logiciel d'agrégation, de l'accord des propriétaires et de règles de marché ouvertes.

### À ne pas confondre avec

L'**autoconsommation**, qui ne suppose ni pilotage ni capacité d'îlotage.

### Où en est-on à la fin de 2026

L'agrégation atteint une taille qui compte. En Amérique du Nord, un cabinet spécialisé évalue sa capacité à 47,2 gigawatts en 2026, en hausse de près de 26 % en un an.[^f23-vpp] Ce chiffre additionne des capacités inscrites. La puissance réellement mobilisable à un instant donné est inférieure, exactement comme dans l'exemple précédent.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour l'agrégation, avec 47 gigawatts inscrits en Amérique du Nord, 🔬 émergent pour les microgrids en dehors des sites isolés ou critiques. L'écart entre puissance inscrite et puissance mobilisable reste à surveiller.
>
> 🔄 **À revoir si** les règles de marché ouvrent la participation des moyens agrégés à l'ensemble des services système dans une zone majeure.

**Renvois** — Couche : Alimenter, décider.

---

## ◆◆◆ Raccordement et files d'attente

*Couche : Alimenter · Nature : contrainte*

> **En clair.** Se raccorder, c'est brancher une installation au réseau électrique. Pour une maison, cela prend quelques semaines. Pour une usine, un parc éolien ou un centre de calcul, cela peut prendre dix ans, car des centaines de projets attendent avant vous.

**C'est le verrou dominant de la couche aujourd'hui**, et il est invisible dans toute analyse technique.

### Pourquoi cela prend si longtemps

Raccorder une installation suppose d'étudier son effet sur le réseau, de dimensionner et parfois de construire les ouvrages nécessaires — postes, lignes, transformateurs. Les demandes sont traitées dans un ordre défini, et une demande peut dépendre d'ouvrages qui dépendent eux-mêmes d'autres demandes.

Imaginez un immeuble dont l'installation électrique est ancienne. Un premier voisin veut une borne de recharge, et tout va bien. Au dixième, il faut remplacer la colonne montante. Qui la paie : le dixième ou tout le monde ? Et si le neuvième renonce, le calcul est à refaire. Un réseau national pose les mêmes questions, avec des lignes de cent kilomètres.

**Les grandeurs à connaître.** Le volume 1 les a chiffrées : les délais de raccordement pour les installations de forte puissance se comptent en années — couramment sept à dix dans plusieurs marchés d'Europe occidentale, et jusqu'à une décennie dans certains pôles. Et **une file d'attente n'est pas une capacité** : sur l'ensemble des demandes déposées aux États-Unis entre 2000 et 2019, une petite minorité avait atteint l'exploitation commerciale, l'essentiel ayant été retiré. ⏱

**Pourquoi une file se remplit de fantômes.** Déposer une demande coûtait longtemps peu d'argent. Un promoteur prudent en déposait donc cinq, dans cinq régions, en sachant qu'il construirait un seul site. Chacun fait de même. Le gestionnaire voit arriver cinq fois la demande réelle, étudie tout, prévoit des ouvrages inutiles et annonce des délais décourageants. Ces délais poussent chacun à déposer encore plus tôt. La file se nourrit de sa propre longueur.

**Trois remèdes, aucun gratuit.** On peut faire payer un dépôt et exiger la preuve d'un terrain et d'un client : on élimine les fantômes, et aussi quelques petits porteurs de projet. On peut étudier les demandes par lots plutôt qu'une à une. On peut enfin proposer un raccordement rapide mais interruptible, le client acceptant d'être limité quelques dizaines d'heures par an. Pour beaucoup d'usages, attendre un an avec cette clause vaut mieux que sept sans elle.

### À quoi cela sert

Le sujet apparaît dès qu'une usine, un parc éolien, un centre de calcul, une station de recharge ou un quartier neuf annonce son retard.

Un raccordement obtenu tôt fait exister un projet. Une procédure bien conçue permet au pays de choisir ce qui passe en premier, au lieu de laisser cette décision à l'ordre d'arrivée des dossiers.

**Ce qui bloque, en aval de la procédure.** Une réforme des files d'attente ne suffit pas, car le goulet s'est déplacé : **construction de lignes de transport**, soumise à des procédures d'autorisation et à une acceptation locale ; **capacité des postes** ; et **délais de fabrication des transformateurs de puissance**, dont les carnets de commandes se comptent en années.

### Conséquences et dépendances

**Ce que cela implique.** Une amélioration d'efficacité, une baisse de coût de production ou une percée technologique **ne changent rien au calendrier d'un projet dont le raccordement est attendu pour dans plusieurs années**. Le verrou n'est ni dans la production, ni dans le calcul, ni dans le stockage : il est dans le génie électrique et dans les procédures.

**De quoi ça dépend.** Il dépend de lignes, de postes et de transformateurs, d'usines d'équipements déjà saturées, de techniciens de haute tension, de permis et d'une concertation locale.

### À ne pas confondre avec

**La capacité de production**, qui est une autre question. Un pays peut disposer d'une production abondante et être incapable de raccorder de nouveaux consommateurs.

### Où en est-on à la fin de 2026

Les trois remèdes sont désormais essayés en vraie grandeur. En Grande-Bretagne, la réforme publiée fin 2025 a retiré plus de 300 gigawatts de la file et donné la priorité à 283 gigawatts de projets jugés viables.[^f23-neso] Un an plus tard, des opérateurs de centres de calcul renoncent pourtant à s'installer, faute de raccordement dans un délai acceptable.[^f23-lemonde] Nettoyer la file n'a pas construit les lignes.

Au Texas, le gestionnaire étudie maintenant les grands projets par lots. En décembre, 344 d'entre eux réclamaient 180 gigawatts, près du double du record de consommation de l'État, et le gestionnaire juge improbable que tout soit construit.[^f23-ercot] En France, la concertation est ouverte pour un seul centre de calcul de 1,2 gigawatt dans l'Indre.[^f23-indre]

Le matériel suit mal. Aux États-Unis, l'attente atteint quatre ans pour certains transformateurs,[^f23-transfo] et le cabinet McKinsey estime que la demande y dépasse durablement l'offre, comme en Europe.[^f23-mckinsey]

> ⏱ **État au 30/12/2026** — contrainte active et aggravée. File britannique allégée de plus de 300 GW sans que l'attente disparaisse ; 180 GW de grands projets à l'étude au Texas ; jusqu'à quatre ans de délai pour certains transformateurs. **Domaine à évolution rapide, vérification obligatoire avant réédition.**
>
> 🔄 **À revoir si** les délais moyens de raccordement pour les installations de forte puissance baissent significativement dans un marché majeur.

**Renvois** — Couche : Alimenter · Convergence : énergie et calcul (40) · Voir aussi : volume 1, chapitre 26.

---

## ◆ Récupération d'énergie

*Couche : Alimenter · Nature : capacité*

> **En clair.** On alimente un petit appareil avec ce qui traîne autour de lui : la lumière d'une lampe, la vibration d'une machine, la chaleur d'un tuyau. Il fonctionne alors sans pile et sans fil.

### Les sources disponibles

- **La lumière** : une petite cellule solaire, en extérieur ou même dans un bureau.
- **Le mouvement** : un matériau piézoélectrique produit un courant quand on le plie, comme dans un interrupteur sans pile.
- **La chaleur** : l'effet **thermoélectrique** crée une tension entre une face chaude et une face froide.
- **Les ondes radio** : une antenne récupère un peu de l'énergie émise par un lecteur. C'est ce qui alimente la puce de votre carte bancaire pendant le paiement sans contact.

**Le vrai prix d'une pile.** Une pile coûte un euro. La remplacer dans un plafond demande un technicien, une nacelle et une autorisation, soit cinquante euros. Pour dix mille capteurs changés tous les cinq ans, on dépense cent mille euros par an. Supprimer la pile vaut donc la peine même si le capteur coûte dix euros de plus.

**Vivre avec presque rien.** Un petit panneau éclairé par une lampe de bureau fournit quelques dizaines de microwatts. Envoyer un message radio en consomme mille fois plus, mais pendant quelques millisecondes seulement. On accumule donc longtemps, on parle très brièvement, puis on se rendort. Un tel capteur convient pour une température toutes les dix minutes. Il ne conviendra jamais pour une vidéo.

### À quoi cela sert

Un interrupteur mural sans pile, une montre qui se recharge à la lumière ou un capteur collé sur une canalisation chaude en sont des exemples courants.

On supprime la pile d'un capteur, donc son remplacement. Cela change l'économie d'un déploiement massif, où l'entretien coûte bien plus que l'objet.

### Ce qui bloque encore

**La puissance disponible**, très faible et intermittente, ce qui limite les usages à des dispositifs conçus pour consommer extrêmement peu et fonctionner par intermittence. Et **la variabilité de la source**, qui impose un stockage tampon et une conception tolérante aux interruptions.

### Conséquences et dépendances

**Ce que cela implique.** C'est une technologie qui ne rend service que si **le dispositif alimenté a été conçu pour elle** — on ne récupère pas de l'énergie pour un capteur existant, on conçoit un capteur autour de la récupération.

**De quoi ça dépend.** Elle dépend de circuits capables de démarrer avec très peu de courant, d'un petit stockage tampon, de radios sobres et d'une source d'énergie présente là où l'on mesure.

### À ne pas confondre avec

Le **rechargement sans fil**, qui transfère une puissance importante sur une courte distance.

### Où en est-on à la fin de 2026

L'intérêt se renouvelle avec les étiquettes connectées sans pile, que les réseaux mobiles et les bornes Wi-Fi pourraient alimenter et lire à distance, dans la logistique ou le commerce. Il faut alors parler de protection de la vie privée en même temps que d'énergie : un objet sans pile est aussi un objet que l'on n'éteint pas.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des usages établis dans le bâtiment et l'industrie.
>
> 🔄 **À revoir si** un dispositif de récupération alimente durablement un capteur communicant à débit utile sans batterie tampon significative.

**Renvois** — Convergence : intelligence distribuée (38).

---

## Où en est l'énergie à la fin de 2026

Trois mouvements se dégagent des chapitres 21 à 23, et ils se tiennent.

**La demande a changé de nature.** Pendant quinze ans, la consommation d'électricité des pays riches a peu varié. Les centres de calcul, les véhicules et l'industrie la font repartir, avec des demandes très concentrées : un seul site peut réclamer autant qu'une grande ville. On retrouve cette pression dans presque toutes les fiches, des transformateurs aux petits réacteurs, de la géothermie aux batteries de cent heures.

**Les acheteurs du numérique jouent le rôle de premiers clients.** Ils signent pour de la fusion, des batteries au fer, de la géothermie ou du nucléaire, parfois avant toute démonstration. Leur argent peut rompre la boucle décrite au volume 1, où l'absence de commandes empêche la baisse des coûts. Il oriente aussi le développement vers leurs propres besoins, et un contrat signé ne constitue pas une preuve de fonctionnement.

**Le goulet reste matériel et institutionnel.** Le prix des batteries cesse de baisser, les transformateurs manquent, les lignes prennent dix ans. Les records de laboratoire, eux, continuent. Si vous ne deviez suivre que quatre indicateurs, prenez ceux-ci : le délai de livraison d'un gros transformateur, le nombre de projets réellement mis en service après une réforme des files, la garantie en années accordée aux nouveaux panneaux et la première mesure d'électricité nette d'une machine à fusion.

| Question | Réponse à la fin de 2026 |
|---|---|
| La batterie au lithium est-elle menacée ? | Non pour la mobilité ; elle est contestée dans le stockage par le sodium et, au-delà de quelques heures, par le fer |
| La batterie solide arrive-t-elle ? | Objectifs de 2027 et 2028, aucun rendement de fabrication publié |
| Les petits réacteurs sont-ils une série ? | Non, mais un même modèle est en chantier ou autorisé dans deux pays |
| La fusion produit-elle de l'électricité ? | Non ; premières machines privées décisives attendues à partir de 2027 |
| L'hydrogène a-t-il trouvé son marché ? | Oui comme matière première, rarement comme énergie générale |
| Qu'est-ce qui retarde le plus un projet ? | Le raccordement et les équipements de réseau |

[^f23-entsoe]: ENTSO-E, [rapport final sur la coupure du 28 avril 2025](https://www.entsoe.eu/news/2026/03/20/entso-e-publishes-expert-panel-final-report-on-28-april-2025-blackout-in-spain-and-Portugal/), mars 2026.
[^f23-pvmag]: pv magazine, [les défaillances à l'origine de la coupure ibérique](https://www.pv-magazine.com/2026/03/23/entso-e-report-finds-systemic-failures-behind-2025-iberian-blackout/), mars 2026.
[^f23-vfd]: IEEE Spectrum, [les variateurs de vitesse et la puissance cachée du réseau](https://spectrum.ieee.org/variable-frequency-drives), octobre 2026.
[^f23-vpp]: pv magazine, [la capacité des centrales virtuelles nord-américaines](https://pv-magazine-usa.com/2026/12/08/behind-the-meter-virtual-power-plant-capacity-climbs-25-9-year-over-year-to-47-2-gw/), décembre 2026.
[^f23-neso]: NESO, [résultats de la réforme des raccordements](https://www.neso.energy/industry-information/connections-reform/connections-reform-results), décembre 2025.
[^f23-lemonde]: Le Monde, [le réseau électrique britannique et les centres de données](https://www.lemonde.fr/economie/article/2026/12/12/vetuste-et-surcharge-le-reseau-electrique-britannique-peine-a-alimenter-les-centres-de-donnees_6821127_3234.html), décembre 2026.
[^f23-ercot]: ActuIA, [les grands projets devant le gestionnaire du réseau texan](https://www.actuia.com/actualite/le-reseau-texan-ecarte-18-grands-projets-apres-laudit-des-centres-de-donnees/), décembre 2026.
[^f23-indre]: Next, [le projet de centre de données de l'Indre](https://next.ink/265780/google-precise-les-contours-de-son-datacenter-a-10-milliards-de-dollars-dans-lindre/), novembre 2026.
[^f23-transfo]: pv magazine, [jusqu'à quatre ans d'attente pour un transformateur](https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market-faces-severe-supply-constraints-as-lead-times-extend-to-four-years/), mai 2026.
[^f23-mckinsey]: McKinsey, [la demande de transformateurs dépasse l'offre](https://www.mckinsey.com/industries/electric-power-and-natural-gas/our-insights/the-transformer-supercycle-why-demand-is-outrunning-supply), 2026.

---
