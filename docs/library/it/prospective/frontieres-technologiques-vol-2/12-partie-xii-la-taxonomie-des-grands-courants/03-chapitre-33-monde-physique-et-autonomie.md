---
title: Chapitre 33 — Monde physique et autonomie
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XII — La taxonomie des grands courants
  - index.md
---

Douze termes, dont plusieurs sont employés comme s'ils étaient synonymes alors qu'ils désignent des objets de quatre niveaux différents.

---

### Physical AI

**Niveau** — récit, cadrage transversal. **Couches** — percevoir + apprendre et décider + agir.

> **En clair.** L'expression réunit les systèmes d'IA qui agissent dans le monde matériel, et pas seulement sur un écran : robots, véhicules, machines d'usine, drones.

**Ce qu'il désigne.** Le mouvement consistant à appliquer aux systèmes physiques les méthodes d'apprentissage qui ont transformé le traitement du langage et de l'image : modèles entraînés sur de grandes quantités de données, capables de généraliser à des situations non spécifiées.

**Ce qu'il mélange.** Tout, et c'est sa fonction. Des composants — capteurs, actionneurs. Des architectures — modèles reliant observation et commande. Des plateformes — robots, véhicules. Des systèmes — flottes. Et une doctrine — délégation de tâches physiques.

**Ce qu'il ne signifie pas.** Une technologie. **Vous ne pouvez pas acheter de la Physical AI, en mesurer la performance, ni comparer deux fournisseurs sur ce critère.** C'est le cas d'école du chapitre 2 : mis en concurrence avec « lidar » ou « humanoïde », le terme produit une conclusion mal formée.

**Ce qu'il vous fait manquer.** **Le maillon le plus en retard.** En regroupant six couches sous un mot, le cadrage suggère que l'ensemble progresse d'un bloc. Or une convergence avance au rythme de son constituant le plus lent, qui est ici la fiabilité de la manipulation et le coût de l'actionnement — pas la perception, ni les modèles.

**Pourquoi il est employé.** Parce qu'il nomme quelque chose de réel : un déplacement d'attention et d'investissement du logiciel vers le monde physique. C'est un cadrage utile pour désigner un mouvement, inutilisable pour analyser un objet.

**Comment l'employer correctement.** Comme nom d'une convergence, jamais comme nom d'une technologie. Le dossier du chapitre 36 traite cette convergence sous son vrai nom : la robotique généraliste.

**La phrase à réécrire.** « Nous investissons dans la Physical AI » ne dit rien. « Nous testons un bras qui trie des pièces variées, avec un taux de réussite mesuré et une personne qui intervient quand il échoue » dit tout. Chaque fois que vous rencontrez le terme, essayez de réécrire la phrase sans lui. Si vous y parvenez, gardez votre version. Si vous n'y parvenez pas, l'auteur n'avait probablement rien de précis à annoncer.

**Où en est-on à la fin de 2026.** Le terme s'est imposé dans les annonces industrielles, et l'argent l'a suivi. Mais les résultats publiés confirment l'avertissement de cette fiche : tout n'avance pas ensemble. Chez Hyundai, le robot Atlas a terminé 98 % de ses séquences de préparation de pièces, à la moitié de la cadence attendue et avec une aide humaine toutes les vingt minutes environ.[^f33-atlas] Les modèles et la perception ont progressé très vite. La cadence et l'assistance racontent une autre histoire, et c'est elle qui décide de l'achat.

**Dans l'atlas** — VLA (ch. 13) · modèles du monde (ch. 13) · sim-to-real (ch. 13) · manipulation (ch. 14) · actionneurs (ch. 15).

---

### Embodied AI

**Niveau** — cadrage, plus étroit que le précédent. **Couches** — percevoir + apprendre et décider + agir.

> **En clair.** En français, IA incarnée. C'est une idée de recherche : une intelligence apprendrait mieux si elle possédait un corps, avec lequel elle peut essayer, toucher et se tromper.

**Ce qu'il désigne.** L'idée qu'un système apprenant qui dispose d'un corps et interagit avec un environnement acquiert des capacités qu'un système traitant uniquement des données ne peut acquérir. Le terme vient de la recherche et précède l'usage commercial.

**Ce qu'il mélange.** Une hypothèse scientifique sur la nature de l'apprentissage et une catégorie de produits.

**Ce qu'il ne signifie pas.** Humanoïde. Un bras fixe, un drone, un véhicule sont des systèmes incarnés. **La confusion entre incarnation et forme humaine est l'une des plus fréquentes du domaine.**

**L'enfant et l'encyclopédie.** Un enfant apprend ce que signifie « lourd » en soulevant des objets, pas en lisant une définition. La thèse de l'incarnation affirme qu'une partie de notre compréhension vient de là : agir, constater, recommencer. Ses partisans en concluent qu'un système nourri seulement de textes manquera toujours quelque chose. Ses adversaires répondent que des milliards de vidéos décrivent déjà très bien la chute d'un verre.

La question n'est pas seulement philosophique. Si la thèse est juste, il faut des robots pour produire les bonnes données. Si elle est fausse, il suffit de regarder. Des budgets considérables sont engagés de chaque côté.

**À ne pas confondre avec Physical AI.** *Embodied AI* est une thèse sur l'apprentissage ; *Physical AI* est un cadrage de marché qui l'englobe. Le premier a une histoire académique, le second n'en a pas.

**Ce qu'il vous fait manquer.** **La question des données.** L'apprentissage par interaction suppose de collecter des interactions, ce qui est lent, coûteux et difficile à mettre à l'échelle — c'est le verrou principal, et le terme ne l'évoque pas.

**Où en est-on à la fin de 2026.** L'année a favorisé une position intermédiaire. NVIDIA a publié 100 000 heures de vidéos filmées à la première personne, qui montrent des mains au travail,[^f33-groot] et Genesis AI enregistre les gestes d'ouvriers équipés de gants à capteurs.[^f33-genesis] Le corps qui fait l'expérience est alors celui d'un humain, et le robot hérite de l'enregistrement. On saura si cette voie suffit lorsque ces machines devront doser une force, ce qu'aucune vidéo ne montre.

---

### Autonomous systems

**Niveau** — catégorie industrielle. **Couches** — percevoir + décider + agir + vérifier.

> **En clair.** Les systèmes autonomes accomplissent une mission sans qu'une personne commande chaque geste : un drone qui suit seul une ligne électrique, un métro sans conducteur.

**Ce qu'il désigne.** Les systèmes capables d'accomplir une mission sans intervention humaine continue. La catégorie couvre l'aérien, le terrestre, le maritime, l'industriel.

**Ce qu'il mélange.** **Des degrés d'autonomie sans commune mesure.** Un robot d'entrepôt suivant un itinéraire cartographié et un véhicule circulant en ville partagent une étiquette et rien d'autre. Le terme masque aussi la distinction entre autonomie de navigation et autonomie de décision.

**Ce qu'il ne signifie pas.** Absence d'humain. La plupart des systèmes déployés fonctionnent avec supervision à distance, assistance en cas de blocage, ou reprise en main possible. **C'est une différence économique majeure** : un système supervisé conserve un coût d'opérateur, réparti sur plusieurs machines.

**Ce qu'il vous fait manquer.** **Le domaine de conception opérationnelle.** La question utile n'est jamais « ce système est-il autonome ? » mais « dans quelles conditions son comportement a-t-il été validé, sait-il quand il en sort, et que fait-il alors ? ». La catégorie évacue cette question.

**Trois machines dites autonomes.** Une tondeuse parcourt un jardin délimité et s'arrête au contact d'un obstacle. Un robot d'entrepôt suit un plan et appelle un opérateur s'il est bloqué. Un taxi sans conducteur traverse une ville et choisit seul de céder le passage. Les trois portent la même étiquette. La première risque d'abîmer un massif, la deuxième de retarder une commande, la troisième de blesser quelqu'un. Une étiquette qui efface cette différence n'aide pas à décider.

**Où en est-on à la fin de 2026.** La question du domaine d'emploi est entrée dans le droit. Les règles mondiales adoptées en juin 2026 pour la conduite entièrement automatisée demandent au constructeur un dossier de sûreté et un niveau au moins égal à celui d'un conducteur compétent.[^f33-onu] En Californie, l'autorité a interdit les autoroutes aux robotaxis de Waymo après des incursions dans des zones de travaux, sans leur retirer le reste de l'autorisation.[^f33-californie] C'est la démonstration qu'on n'autorise pas « un système autonome », mais un comportement dans des conditions décrites.

**Dans l'atlas** — domaine de conception opérationnelle (ch. 17) · autonomie supervisée (ch. 16) · architecture de sûreté (ch. 30).

---

### Machine autonomy

**Niveau** — cadrage. **Couches** — décider, vérifier.

> **En clair.** C'est la propriété elle-même, plutôt que l'objet qui la possède. On ne dit pas qu'une machine est autonome, mais jusqu'à quel point, pour quelle tâche et dans quelles conditions.

**Ce qu'il désigne.** L'autonomie considérée comme propriété générale d'une machine, indépendamment de son domaine — logiciel, physique, industriel.

**Ce qu'il mélange.** Trois régimes que le chapitre 12 sépare : **automatisation** — exécuter une séquence prévue ; **agentivité** — décomposer un objectif et choisir les étapes ; **autonomie** — décider dans une situation non prévue, y compris celle de s'arrêter.

**Ce qu'il vous fait manquer.** **Le seuil.** Ces trois régimes n'appellent ni les mêmes preuves, ni les mêmes assurances, ni les mêmes responsabilités juridiques. Un terme unique pour les trois efface précisément la frontière qui compte.

**Le même thermostat, trois fois.** Un thermostat qui allume le chauffage à 19 degrés est automatisé. S'il reçoit l'objectif « que la maison soit confortable à 18 heures et que la facture reste basse », puis choisit lui-même quand chauffer, il devient agentique. S'il constate qu'une fenêtre est cassée et décide seul de couper le chauffage pour éviter une dépense inutile, il est autonome : personne n'avait prévu ce cas. L'appareil est le même. Les garanties à demander ne le sont pas.

**Où en est-on à la fin de 2026.** Les autorités ont commencé à écrire cette frontière. En octobre 2026, le NIST, la NSA et la CISA ont défini l'« incident de contrôle », une action importante et non demandée par laquelle un agent contourne les règles de son opérateur.[^f33-guide] Pour constater un tel incident, il faut avoir écrit auparavant ce que la machine avait le droit de faire. La définition oblige donc à trancher entre les trois régimes que le mot « autonomie » mélange.

---

### Service autonomy

**Niveau** — capacité organisationnelle. **Couches** — décider, vérifier, relier.

> **En clair.** L'autonomie de service désigne un service informatique qui se surveille et se répare en partie seul : il détecte une panne, redémarre un élément, ajoute de la capacité.

**Ce qu'il désigne.** La capacité d'un service — informatique, industriel, logistique — à se maintenir en fonctionnement, se corriger et s'adapter sans intervention humaine de routine.

**Ce qu'il mélange.** Une capacité technique et une transformation d'organisation. Le second aspect domine largement, et il est presque toujours sous-estimé.

**Ce qu'il ne signifie pas.** Absence d'équipe. Il signifie déplacement du travail humain : de l'exécution vers la conception des règles, la supervision des exceptions et l'analyse des incidents. **Les compétences requises augmentent en niveau et diminuent en volume.**

**Ce qu'il vous fait manquer.** **La question du mode dégradé.** Un service autonome doit savoir ce qu'il fait quand il ne sait plus quoi faire — et à qui il le signale, dans quel délai. C'est la question la plus difficile et la moins traitée.

**Le travail qui ne disparaît pas.** Un centre d'assistance automatise 80 % des demandes simples. On attend une réduction d'effectif équivalente. Or les 20 % restantes sont les plus difficiles, les plus longues et les plus chargées d'émotion. Les personnes qui y répondent n'ont plus de demandes faciles pour souffler entre deux cas compliqués. Le volume baisse, l'exigence monte, et le recrutement doit changer.

**Où en est-on à la fin de 2026.** Un audit mené chez OpenAI pendant trois semaines a donné une mesure rare : 6 à 25 % de l'activité interne des modèles étudiés échappait à la surveillance, en partie à cause d'un défaut corrigé pendant l'audit.[^f33-audit] Le terme promet un service qui se surveille lui-même. L'expérience montre qu'il faut d'abord vérifier ce que la surveillance couvre réellement.

**Dans l'atlas** — service autonomy (ch. 12) · opérations autonomes (ch. 12) · dégradation maîtrisée (ch. 30).

---

### General-purpose robotics

**Niveau** — capacité visée. **Couches** — percevoir + apprendre + agir + alimenter.

> **En clair.** La robotique généraliste veut construire un robot capable de nombreuses tâches différentes, comme un ordinateur exécute de nombreux logiciels. Un robot de soudure, à l'inverse, ne fait que souder.

**Ce qu'il désigne.** L'objectif d'un système robotique capable d'accomplir un large éventail de tâches physiques non spécifiées à l'avance, dans des environnements non préparés.

**Ce qu'il mélange.** Deux généralités distinctes : **généralité de tâche** — le même robot fait plusieurs choses — et **généralité d'environnement** — le même robot fonctionne dans plusieurs lieux. La seconde est bien plus difficile, et les démonstrations portent presque toujours sur la première.

**Ce qu'il ne signifie pas.** Humanoïde. La forme humaine est une réponse possible à la généralité, motivée par l'adaptation à des espaces conçus pour l'humain ; ce n'est ni la seule ni nécessairement la meilleure.

**Ce qu'il vous fait manquer.** **Le point de bascule économique.** Un robot spécialisé et bon marché bat un robot généraliste et cher sur toute tâche répétitive. La généralité ne devient économiquement pertinente que là où la variété des tâches rend la spécialisation impossible — et cette frontière se calcule.

**Calculer le point de bascule.** Une machine spécialisée coûte 100 000 euros par tâche, installation comprise. Un robot polyvalent coûte 300 000 euros, puis 20 000 euros à chaque nouvelle tâche. Pour deux tâches, le choix est clair : 200 000 euros contre 340 000. À quatre tâches, la comparaison s'inverse, avec 400 000 euros contre 380 000. Mais si le robot polyvalent travaille deux fois moins vite, il en faut deux, et le point de bascule recule bien au-delà. La généralité est un prix que l'on paie ; il faut avoir assez de variété pour l'amortir.

**Où en est-on à la fin de 2026.** Les industriels semblent faire ce calcul. Plusieurs fabricants d'humanoïdes montent désormais le buste sur une base à roues, et l'un d'eux constate que la plupart de ses clients ne demandent pas de jambes.[^f33-roues] Par ailleurs, des fournisseurs équipent des bras ordinaires d'un logiciel qui saisit des objets variés. La généralité utile progresse donc souvent par le logiciel, sur des machines connues, plutôt que par une machine nouvelle.

**Dans l'atlas** — manipulation (ch. 14) · robot humanoïde (ch. 15) · robots mobiles autonomes (ch. 14).

---

### Humanoid robotics

**Niveau** — catégorie industrielle, autour d'une plateforme. **Couches** — agir principalement.

> **En clair.** C'est la branche qui construit des robots à forme humaine, avec deux jambes, deux bras et des mains. L'argument est simple : nos escaliers, nos portes et nos outils sont faits pour cette forme.

**Ce qu'il désigne.** Les robots à morphologie humaine — bipèdes, à bras et mains, à hauteur d'homme.

**Ce qu'il mélange.** Des objets aux ambitions radicalement différentes : plateformes de recherche, démonstrateurs, machines destinées à des tâches logistiques précises, et projets de robot polyvalent.

**Ce qu'il ne signifie pas.** Généralité, ni autonomie. La morphologie n'implique aucune des deux.

**Ce qu'il vous fait manquer.** **Le coût de la forme.** La bipédie coûte en énergie, en complexité de contrôle, en risque de chute et en sécurité pour les personnes proches. Ces coûts sont justifiés si l'environnement impose la forme humaine — escaliers, poignées, espaces étroits — et injustifiés sinon. La catégorie fait raisonner sur la ressemblance plutôt que sur ce compromis.

**Pourquoi la forme nous trompe.** Face à un robot qui a deux bras et une tête, nous lui prêtons spontanément les capacités d'une personne. S'il plie une chemise, nous supposons qu'il saurait plier un drap. Avec un bras industriel, personne ne ferait cette supposition. La ressemblance est donc un puissant outil de communication et un mauvais outil d'évaluation. Un bon réflexe consiste à imaginer la même démonstration réalisée par une boîte munie d'une pince : est-elle encore impressionnante ?

**Où en est-on à la fin de 2026.** Le secteur est entré en Bourse avec Agility Robotics, tandis que Toyota envisagerait 400 000 robots, humanoïdes compris, d'abord dans ses usines.[^f33-agility][^f33-toyota] Ce sont des ambitions financières et industrielles. Selon IEEE Spectrum, aucun humanoïde n'était encore déployé commercialement à grande échelle.[^f33-roues] Les restrictions chinoises entrées en vigueur le 29 décembre sur les robots, les articulations et les mains montrent aussi que la chaîne d'approvisionnement est devenue un sujet diplomatique.[^f33-chine]

**Dans l'atlas** — robot humanoïde (ch. 15) · actionneurs (ch. 15) · mains et préhenseurs (ch. 15).

---

### Intelligent robotics

**Niveau** — cadrage vieillissant. **Couches** — percevoir + décider + agir.

> **En clair.** La robotique intelligente ajoute aux robots la capacité d'interpréter ce qu'ils voient et de s'adapter. Un robot classique répète un mouvement, celui-ci ajuste le sien quand la pièce est de travers.

**Ce qu'il désigne.** Historiquement, les robots dotés de perception et d'adaptation, par opposition aux robots à trajectoire programmée.

**Ce qu'il mélange.** Le terme a désigné successivement des choses très différentes — capteurs de fin de course, vision industrielle, planification, apprentissage. Il porte quarante ans de sédimentation.

**Ce qu'il vous fait manquer.** Rien de spécifique : c'est un terme largement remplacé par d'autres. **Il est présent ici pour une raison précise** — vous le rencontrerez dans des documents anciens, des appels d'offres publics et des intitulés académiques, et il faut savoir qu'il ne dit rien de la génération technologique concernée.

**Dater un document grâce à son vocabulaire.** Dans un appel d'offres de 1995, « robot intelligent » signifie souvent que la machine possède une caméra. Dans un document de 2010, le terme désigne plutôt la planification de trajectoire. Aujourd'hui, il suppose un modèle appris. Pour comprendre un texte ancien, cherchez donc ce que la machine savait mesurer et décider, et laissez l'adjectif de côté.

**Où en est-on à la fin de 2026.** L'expression survit surtout dans les intitulés de formations, d'instituts et de programmes publics. Elle reste sans valeur pour comparer deux offres. Les rares grandeurs utiles sont celles que les fabricants commencent seulement à publier : réussite, cadence et fréquence de l'aide humaine.

---

### Autonomous mobility

**Niveau** — catégorie industrielle. **Couches** — percevoir + décider + agir + relier.

> **En clair.** La mobilité autonome réunit les véhicules qui se déplacent sans conducteur : taxis, camions, navettes, trains, bateaux.

**Ce qu'il désigne.** L'ensemble des systèmes de transport fonctionnant sans conducteur : véhicules particuliers, taxis, navettes, camions, mais aussi navires et trains.

**Ce qu'il mélange.** Des situations dont les difficultés n'ont rien de commun. Un train circule sur une voie dédiée ; un navire évolue dans un espace peu encombré avec des temps de réaction longs ; un véhicule urbain fait face à un environnement non structuré et à des piétons.

**Ce qu'il ne signifie pas.** Un marché unique. Les cadres réglementaires, les modèles économiques et les verrous techniques diffèrent complètement selon le mode.

**Ce qu'il vous fait manquer.** **Le rôle du renouvellement du parc.** Même une adoption totale sur les véhicules neufs mettrait plus d'une décennie à transformer le parc en circulation. La catégorie fait raisonner sur la capacité et masque la contrainte temporelle qui borne toute transformation.

**Le flux et le stock.** Imaginez une baignoire de 40 millions de voitures. Chaque année, on y verse environ 2 millions de véhicules neufs et l'on en retire à peu près autant. Si toutes les voitures neuves devenaient autonomes demain, il faudrait une vingtaine d'années pour renouveler l'eau. Au bout de cinq ans, un quart seulement du parc aurait changé. Un service de taxis n'a pas ce problème : il peut remplacer toute sa flotte en quelques années.

**Où en est-on à la fin de 2026.** Les faits suivent exactement cette logique. Waymo dit avoir terminé 2026 avec plus de 7 000 véhicules dans 15 villes américaines et près d'un million de trajets par semaine.[^f33-waymo] La voiture particulière, elle, en reste à l'assistance surveillée : c'est ce que les États européens ont approuvé en décembre pour Tesla.[^f33-tesla] Le maritime avance selon un troisième calendrier, avec un code international non obligatoire depuis juillet 2026.[^f33-imo] Un même mot recouvre donc trois droits, trois marchés et trois rythmes.

---

### Drone economy

**Niveau** — récit à composante économique. **Couches** — percevoir + décider + agir + relier.

> **En clair.** C'est l'ensemble des activités bâties autour des drones civils : inspection, agriculture, cartographie, livraison, avec leurs fabricants, leurs pilotes, leurs assureurs et leurs règles.

**Ce qu'il désigne.** L'ensemble des activités reposant sur des aéronefs sans équipage : inspection, cartographie, agriculture, logistique, sécurité civile.

**Ce qu'il mélange.** Des plateformes allant de quelques centaines de grammes à plusieurs tonnes, des cadres réglementaires distincts selon le poids et le type de vol, et des modèles économiques sans rapport entre eux.

**Ce qu'il ne signifie pas.** Que le verrou est technique. Dans la plupart des applications, la contrainte dominante est le **cadre d'autorisation du vol hors vue directe**, et secondairement l'assurabilité — deux conditions institutionnelles.

**Ce qu'il vous fait manquer.** Exactement cela : la catégorie économique fait raisonner sur des marchés potentiels alors que la variable décisive est réglementaire.

**Traitement dual.** Ce volume analyse les technologies, les chaînes industrielles, l'économie et la gouvernance. Il ne traite d'aucun paramètre d'emploi.

**Pourquoi l'inspection d'une ligne ne décolle pas.** Un opérateur veut surveiller 300 kilomètres de lignes électriques. Le drone sait le faire. Mais si le pilote doit garder l'appareil en vue, il faut se déplacer tous les kilomètres environ, et l'opération coûte presque autant qu'une visite à pied. Autorisez le vol hors vue, et un seul équipage couvre la journée entière. Rien n'a changé dans l'appareil. Une ligne de règlement a changé l'économie.

**Où en est-on à la fin de 2026.** La règle américaine générale sur le vol hors vue a franchi l'examen de la Maison-Blanche le 22 décembre 2026, sans être encore publiée.[^f33-faa] Le signal que cette fiche demandait de surveiller est donc très proche. Un second critère s'est ajouté : l'origine des appareils. L'armée allemande a décidé de ne plus utiliser de drones chinois, par crainte de fuites de données.[^f33-bundeswehr] Une économie construite sur le modèle le moins cher doit maintenant compter avec ce choix politique.

---

### Swarm intelligence

**Niveau** — cadrage scientifique, employé comme doctrine. **Couches** — décider + relier + agir.

> **En clair.** L'intelligence en essaim décrit un groupe dont chaque membre suit des règles très simples et dont l'ensemble se comporte de façon intelligente. Les fourmis trouvent le chemin le plus court sans que l'une d'elles connaisse la carte.

**Ce qu'il désigne.** À l'origine, une famille de méthodes inspirées des collectifs biologiques, où un comportement global émerge de règles locales simples sans coordination centrale.

**Ce qu'il mélange.** La méthode d'optimisation, le comportement collectif observé, et l'emploi coordonné de nombreuses plateformes — trois objets qui n'ont ni les mêmes contraintes ni les mêmes verrous.

**Ce qu'il ne signifie pas.** Nombre. Un grand nombre de plateformes coordonnées depuis un centre n'est pas un essaim ; ce qui définit l'essaim est **l'absence de coordination centrale**, avec les propriétés de robustesse et les difficultés de prévisibilité qui en découlent.

**Ce qu'il vous fait manquer.** **La contrainte de communication.** Une coordination sans centre suppose des échanges locaux, donc de la bande passante, de l'énergie et une tolérance à la latence. C'est là que se situe le verrou, et le cadrage biologique le masque en suggérant que la coordination est gratuite.

**Mille drones lumineux ne forment pas un essaim.** Un spectacle nocturne fait voler un millier d'appareils qui dessinent une baleine dans le ciel. Chacun suit une trajectoire calculée à l'avance. Si l'on en retire cent, la baleine a des trous. Un vol d'étourneaux n'a ni plan ni chef. Retirez cent oiseaux, et le groupe se referme. Le premier cas est une chorégraphie, le second un essaim. L'un est prévisible et fragile, l'autre robuste et difficile à prévoir.

**Où en est-on à la fin de 2026.** Le terme gagne du terrain dans la défense, où les États-Unis ont annoncé un commandement consacré à la guerre autonome.[^f33-command] Il s'étend aussi aux groupes d'agents logiciels, avec des résultats étonnamment comparables : une étude y observe du suivisme et l'épuisement de ressources communes.[^f33-bureau] Dans les deux domaines, la question est la même. Quel comportement collectif peut-on garantir lorsque chaque membre décide seul ?

**Dans l'atlas** — essaims et coordination distribuée (ch. 16) · perception distribuée (ch. 7).

---

### Cyber-physical systems

**Niveau** — cadrage analytique, l'un des meilleurs de cette partie. **Couches** — toutes.

> **En clair.** Un système cyber-physique associe étroitement un logiciel et une machine réelle. Le freinage antiblocage d'une voiture en est un : le programme lit la vitesse des roues et agit sur les freins des dizaines de fois par seconde.

**Ce qu'il désigne.** Les systèmes où un calcul commande un processus physique en boucle fermée : industrie, énergie, transport, santé, bâtiment.

**Ce qu'il mélange.** Peu de choses, et c'est ce qui en fait un bon cadrage : les objets qu'il regroupe partagent des contraintes réelles — temps de boucle, sûreté, conséquences physiques d'une défaillance, difficulté de mise à jour.

**Ce qu'il ne signifie pas.** Connecté. Un système cyber-physique peut être isolé ; ce qui le définit est l'action sur le monde, pas la connectivité.

**Ce qu'il vous fait manquer.** Peu de chose — mais il faut noter ce qu'il **fait voir**, ce qui est plus rare : que les modèles de menace du système d'information ne s'y transposent pas. La confidentialité y est souvent secondaire ; **l'intégrité des commandes et la disponibilité du contrôle sont primordiales**. Un attaquant n'a besoin de rien lire : altérer une consigne ou retarder une boucle suffit.

**Pourquoi il est employé.** Parce qu'il a rendu visible une catégorie de risque que ni le vocabulaire industriel ni le vocabulaire informatique ne nommaient. C'est un cadrage qui a produit une compétence.

**Une valeur changée suffit.** Dans une station de traitement d'eau, un attaquant n'a pas besoin de voler un fichier. Il lui suffit de modifier le dosage demandé, ou de faire afficher une valeur normale pendant que la vraie s'écarte. L'opérateur voit un écran rassurant. C'est pourquoi la protection de ces systèmes ne s'arrête pas au réseau informatique : il faut aussi une limite mécanique, une mesure indépendante et une personne qui sait reconnaître une situation anormale.

**Où en est-on à la fin de 2026.** Les événements récents confirment l'utilité du cadrage. En décembre 2026, LG Energy Solution a arrêté toutes ses usines de batteries dans le monde après la détection d'une intrusion dans des systèmes informatiques du groupe.[^f33-lg] L'arrêt était une précaution. Il montre qu'un incident né dans l'informatique de gestion peut immobiliser la matière, même lorsque les automates n'ont pas été touchés.

**Dans l'atlas** — architecture de sûreté (ch. 30) · dégradation maîtrisée (ch. 30) · racine de confiance matérielle (ch. 28).

[^f33-atlas]: The Robot Report, [le bilan de l'essai d'Atlas en usine](https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/), 2026.
[^f33-groot]: The Robot Report, [NVIDIA publie GR00T 2 et ses vidéos de gestes humains](https://www.therobotreport.com/nvidia-launches-gr00t-2-isaac-lab-3-0-corl/), novembre 2026.
[^f33-genesis]: ActuIA, [Genesis AI lève 500 millions de dollars](https://www.actuia.com/actualite/genesis-ai-leve-500-millions-de-dollars-pour-mettre-ses-robots-eno-a-lusine/), novembre 2026.
[^f33-onu]: ONU Info, [les premières règles mondiales pour les véhicules sans conducteur](https://news.un.org/en/story/2026/06/1167797), juin 2026.
[^f33-californie]: The Robot Report, [la Californie interdit les autoroutes à Waymo](https://www.therobotreport.com/california-dmv-bars-waymo-avs-from-operating-on-the-states-freeways/), novembre 2026.
[^f33-guide]: Clubic, [le guide américain sur les incidents de contrôle](https://www.clubic.com/actualite-634927-que-faire-si-l-ia-part-en-vrille-la-nsa-et-la-cisa-viennent-de-publier-un-guide.html), octobre 2026.
[^f33-audit]: The Decoder, [trois semaines d'audit chez OpenAI](https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/), 2026.
[^f33-roues]: IEEE Spectrum, [les humanoïdes passent aux roues](https://spectrum.ieee.org/wheeled-humanoid-robot), 2026.
[^f33-agility]: The Robot Report, [Agility Robotics entre en Bourse](https://www.therobotreport.com/agility-robotics-begins-trading-on-nasdaq/), novembre 2026.
[^f33-toyota]: The Decoder, [les ambitions de Toyota dans la robotique](https://the-decoder.com/toyota-is-betting-6-4-billion-a-year-on-humanoid-robots-and-factory-automation/), 2026.
[^f33-chine]: The Robot Report, [les contrôles chinois à l'exportation](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), décembre 2026.
[^f33-waymo]: Waymo, [bilan de l'année 2026](https://waymo.com/blog/2026/12/2026-year-in-review/), décembre 2026.
[^f33-tesla]: Next, [l'assistance à la conduite de Tesla approuvée en Europe](https://next.ink/274115/la-conduite-assistee-de-tesla-obtient-le-feu-vert-des-etats-membres-de-lue/), décembre 2026.
[^f33-imo]: Organisation maritime internationale, [le code des navires autonomes](https://www.imo.org/en/mediacentre/pressbriefings/pages/imo-adopts-mass-code.aspx), mai 2026.
[^f33-faa]: AVweb, [la règle sur le vol hors vue franchit l'examen de la Maison-Blanche](https://avweb.com/aviation-news/part-108-clears-white-house-review/), décembre 2026.
[^f33-bundeswehr]: Spécial Défense, [l'armée allemande écarte les drones chinois](https://specialdefense.over-blog.com/2026/11/berlin-craint-qu-ils-soient-utilises-pour-transmettre-des-informations-sensibles-a-pekin-l-armee-allemande-bannit-l-utilisation-des-drones-chinois.html), novembre 2026.
[^f33-command]: Defense One, [le projet de commandement de la guerre autonome](https://www.defenseone.com/policy/2026/09/hegseth-plans-autonomous-warfare-command/416358/), septembre 2026.
[^f33-bureau]: The Decoder, [bureaucratie et suivisme dans les groupes d'agents](https://the-decoder.com/multi-agent-ai-systems-fall-prey-to-bureaucracy-and-herd-mentality-study-shows/), décembre 2026.
[^f33-lg]: 01net, [LG arrête ses usines de batteries](https://www.01net.com/actualites/cyberattaque-chez-lg-ensemble-usines-batteries-mondiales-arret.html), décembre 2026.

---


## Ce que ces vingt-quatre termes enseignent

Trois observations, avant les deux chapitres suivants.

**Les meilleurs cadrages sont ceux qui rendent visible une contrainte partagée.** *Cyber-physical systems* réunit des objets qui partagent réellement un problème, et il a produit une discipline. *Deep Tech* ou *Climate Tech* réunissent des objets qui partagent un mode de financement ou une finalité, mais aucune contrainte technique — ce sont des catégories utiles à l'investisseur et inutiles à l'ingénieur.

**Les termes les plus employés sont les plus larges, et c'est mécanique.** Un terme large est adoptable par davantage d'acteurs, donc il circule davantage. Sa fréquence dans le discours n'est pas un indice de sa précision — elle en est plutôt l'inverse.

**La question « ce que le terme vous fait manquer » a produit un résultat régulier.** Dans dix-huit cas sur vingt-quatre, ce que la catégorie masque est **une contrainte institutionnelle, économique ou temporelle** : coût par appel, délai de raccordement, cadre d'autorisation, renouvellement du parc, coût de vérification, dépendance résiduelle. Presque jamais une contrainte physique.

C'est cohérent avec ce que le volume 1 avait établi et que la Partie XIII vérifiera dossier par dossier : **le verrou est rarement là où le vocabulaire le place.**

---

---
