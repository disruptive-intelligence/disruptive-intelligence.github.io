---
title: Chapitre 30 — Sûreté des systèmes autonomes
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie X — Vérifier (couche H)
  - index.md
---

Les deux chapitres précédents établissaient ce qu'une machine **est**. Celui-ci s'intéresse à ce qu'elle **fait**, en particulier quand elle décide seule.

La difficulté vient des systèmes appris. On ne peut pas relire leurs règles, puisqu'ils n'en ont pas sous une forme lisible. Les ingénieurs ont donc renversé le problème. Plutôt que de prouver que la machine se comportera toujours bien, ils construisent autour d'elle un dispositif qui l'empêche de mal faire, un détecteur qui signale quand elle est perdue, une preuve qui porte sur les pièces simples, un dossier qui justifie l'ensemble et un plan pour les jours de panne. Les cinq fiches suivent cet ordre.

---

## ◆◆◆ Architecture de sûreté d'un système autonome — *entrée comparative*

*Couche : Vérifier · Nature : système*

> **En clair.** C'est l'ensemble des protections que l'on place autour d'une machine qui décide seule, pour qu'une mauvaise décision ne devienne pas un accident. Le principe : on ne fait pas confiance au cerveau, on fait confiance à la barrière.

### Le problème, avec deux machines

Un ascenseur obéit à quelques règles écrites. Un ingénieur peut les relire, imaginer tous les cas et démontrer que la porte ne s'ouvre jamais entre deux étages.

Une voiture autonome reconnaît les piétons grâce à un modèle qui contient des millions de nombres réglés automatiquement. Aucun ingénieur ne peut les relire. Et la liste des scènes possibles est infinie. On ne peut donc ni démontrer, ni tout essayer.

La solution adoptée partout ressemble à celle des voitures d'auto-école. L'élève conduit, et il conduit parfois mal. À côté de lui, le moniteur dispose de ses propres pédales. Il ne corrige pas chaque hésitation. Il freine quand la situation devient dangereuse. La sécurité du trajet repose sur le moniteur et sur son frein, pas sur le talent de l'élève.

### Six noms pour une même construction

Les termes du domaine circulent comme s'ils désignaient des technologies concurrentes, alors qu'ils désignent **des étages d'une même construction**. Comprendre l'ordre est plus utile que connaître les définitions.

Voici ces étages, du plus simple au plus formel.

**① Observer.** Un module enregistre en permanence ce que perçoit, décide et fait le système. Il ne juge pas. C'est la boîte noire de l'avion, utile à l'enquête et à l'amélioration. *Terme du domaine : runtime monitoring, surveillance en exploitation.*

**② Vérifier.** On écrit des règles qui doivent rester vraies : « la distance à l'obstacle reste supérieure à deux mètres », « la vitesse reste sous 30 km/h ». Un programme les contrôle plusieurs fois par seconde. Il détecte une violation, sans l'empêcher. *Terme du domaine : runtime verification.*

**③ Contraindre.** Un dispositif simple se place entre le cerveau et les moteurs. Il laisse passer les ordres acceptables et remplace les autres par un ordre sûr. Le système appris propose, le dispositif dispose. *Termes du domaine : shield layer (couche bouclier), safety envelope (enveloppe de sûreté), runtime assurance, et architecture Simplex, du nom d'un schéma où un contrôleur simple reprend la main sur un contrôleur performant.*

**④ Démontrer.** Un dossier rassemble les affirmations, les arguments et les preuves, à destination de l'autorité, de l'assureur ou du juge. *Termes du domaine : safety case, assurance case.*

L'étage décisif est le troisième. **On ne cherche pas à prouver que le système appris est sûr. On l'entoure d'un dispositif assez simple pour que l'on puisse prouver qu'il l'est.** On ne sait pas ce que fera la machine, mais on sait ce qu'elle ne pourra pas faire.

### Un exemple suivi du début à la fin

Un robot transporte des caisses dans un entrepôt où circulent des personnes. Son logiciel de navigation est appris : personne ne peut garantir ce qu'il fera devant une situation inédite. On construit donc l'enveloppe autour de lui.

On commence par calculer la distance d'arrêt. Le robot roule à 2 mètres par seconde. Son système met 0,2 seconde à réagir, soit 0,4 mètre parcouru. Il freine ensuite à 2 mètres par seconde carrée, ce qui demande 1 mètre de plus. Il lui faut donc 1,4 mètre. On retient 2 mètres pour tenir compte d'un sol glissant et de l'erreur du capteur.

Le dispositif de contrainte devient très simple : si un obstacle se trouve à moins de 2 mètres dans la direction du mouvement, on freine, quoi que demande le logiciel appris. Ces quelques lignes peuvent être relues, testées et même démontrées. Elles s'exécutent sur un calculateur séparé, relié à un capteur de sécurité distinct.

Le journal enregistre chaque intervention. Si le dispositif freine deux fois par an, tout va bien. S'il freine deux cents fois par jour, le logiciel appris n'est pas adapté à cet entrepôt et l'on dépend en permanence du dernier rempart. Enfin, le dossier de sûreté présente le raisonnement, le calcul, les essais et les données d'exploitation.

### Le cas des agents logiciels

La même architecture s'applique à un agent d'IA qui agit sur des fichiers ou des comptes, avec une différence. Un robot obéit aux lois du mouvement, et l'on sait calculer sa distance d'arrêt. Un agent logiciel peut supprimer mille fichiers en une seconde, et la notion de « distance » n'existe pas.

On remplace donc la barrière physique par des droits limités, un environnement isolé, des actions réversibles et une confirmation humaine pour celles qui ne le sont pas. Un modèle chargé de surveiller un autre modèle peut compléter ces barrières. Il ne les remplace pas, car il reste lui-même un système appris.

### À quoi cela sert

Vous la croiserez dans l'aéronautique, les véhicules autonomes, la robotique industrielle, les dispositifs médicaux et, depuis peu, dans les logiciels qui encadrent les agents d'IA.

**Déployer un système dont on ne peut pas démontrer le comportement**, en garantissant non pas ce qu'il fera mais ce qu'il ne pourra pas faire. **C'est le déplacement conceptuel décisif** du domaine : de la preuve du système à la preuve de son enveloppe.

### Ce qui bloque encore

**Écrire ce qui ne doit jamais arriver.** « Ne heurter personne » paraît évident. Mais faut-il freiner devant un sac en papier ? Que faire si le freinage provoque une collision par l'arrière ? Une règle mal formulée produit des arrêts incessants ou une garantie creuse.

**Le conservatisme du dispositif de contrainte.** Plus il est prudent, plus il intervient, plus le système perd de sa capacité. **L'arbitrage entre sûreté et performance se joue entièrement ici**, et il est explicite — ce qui est préférable à un arbitrage implicite.

**La détection de sortie de domaine**, qui conditionne le déclenchement et fait l'objet de l'entrée suivante.

**L'indépendance réelle.** Si le frein de secours utilise la même caméra que le pilote, un rayon de soleil aveugle les deux en même temps. Il faut des capteurs, des calculateurs et parfois des équipes de développement distincts.

**Le cadre.** Ces architectures sont reconnues dans certains référentiels sectoriels et pas dans d'autres. **Leur acceptation par les autorités est le facteur limitant du déploiement**, non leur disponibilité technique.

### Conséquences et dépendances

**Ce que cela implique.** La question à poser devant tout système autonome n'est pas « son modèle est-il fiable ? » mais **« quelle est son architecture de sûreté, et sur quelles propriétés porte la garantie ? »**

**Sûreté et sécurité.** Le dispositif de contrainte devient une cible. Celui qui peut le désactiver, ou lui fournir de fausses mesures, retire la seule partie du système dont on avait démontré la sûreté. Il doit donc être protégé avec plus de soin que le reste.

**De quoi ça dépend.** Elle dépend d'une définition précise du domaine d'emploi, d'un dispositif de contrainte réellement indépendant du système surveillé, de capteurs qui ne partagent pas la même panne et d'une position de repli atteignable à tout moment.

### À ne pas confondre avec

La **sécurité informatique**, qui protège contre un adversaire — la page d'ouverture de la couche a établi que les hypothèses des deux disciplines sont opposées. Et les **essais**, qui vérifient avant déploiement ce que ces dispositifs vérifient pendant.

### Où en est-on à la fin de 2026

Le principe est entré dans le droit international de la route. Le 24 juin 2026, le forum compétent des Nations unies a adopté les premières règles mondiales pour les systèmes de conduite entièrement automatisée. Le constructeur doit présenter un dossier de sûreté, faire auditer son système de gestion de la sécurité, enregistrer les données utiles et atteindre un niveau au moins égal à celui d'un conducteur compétent et attentif.[^f30-onu] [^f30-ertico]

Pour les agents d'IA, une étude de l'institut britannique de sécurité de l'IA a rappelé la limite d'un surveillant appris. Face à des attaques ordinaires, un moniteur utilisé en production laissait passer 0,2 à 0,5 % des actions nuisibles. Face à des attaques mieux préparées, ce taux montait à près de 23 %.[^f30-aisi] Une barrière qui résiste à l'essai habituel n'est pas une barrière démontrée.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans l'aéronautique et l'industrie, reconnu pour la conduite automatisée par des règles mondiales adoptées en juin 2026 ; 🔬 émergent pour les agents logiciels, dont les moniteurs appris restent contournables.
>
> 🔄 **À revoir si** un référentiel de certification accepte explicitement une architecture de ce type comme démonstration de sûreté pour un système apprenant.

**Renvois** — Couche : Vérifier · Convergence : autonomie mobile (39) · Voir aussi : domaine de conception opérationnelle (ch. 17), volume 1 chapitre 16.

---

## ◆◆◆ Détection de sortie de domaine

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est la capacité d'une machine à reconnaître qu'elle se trouve dans une situation pour laquelle elle n'a pas été préparée, et à le dire avant de répondre n'importe quoi.

### Ce que veut dire « domaine »

Un modèle apprend sur des exemples. L'ensemble des situations que couvrent ces exemples forme son **domaine** : des routes sèches, en journée, dans des villes américaines, par exemple. À l'intérieur, il est bon. En dehors, il n'a aucune raison de l'être.

La difficulté est qu'il ne s'arrête pas à la frontière. Un système appris est bon là où ses données sont denses. Confronté à une entrée éloignée, **il ne produit pas d'erreur : il produit une sortie plausible avec la même assurance apparente**. Rien dans la forme du résultat ne distingue une interpolation d'une extrapolation.

**Le médecin et le vétérinaire.** Un médecin à qui l'on présente la radiographie d'un chien remarque immédiatement que quelque chose ne va pas. Un modèle entraîné sur des radiographies humaines ne remarque rien. Il a appris à choisir entre « fracture » et « absence de fracture », et il choisira. Ajouter une troisième réponse, « ceci n'est pas de mon ressort », est précisément l'objet de cette fiche.

On parle de données **hors distribution** (*out-of-distribution*, OOD) pour désigner ce qui se trouve à l'extérieur. Un cas particulier est la **dérive** : le monde change lentement, et des situations autrefois courantes disparaissent au profit d'autres. Un modèle de détection de fraude entraîné avant une nouvelle forme d'escroquerie sort de son domaine sans que personne n'ait bougé.

### Quatre façons de s'en apercevoir

**Demander au modèle s'il est sûr de lui.** La plupart des modèles donnent un pourcentage de confiance. Mais ce pourcentage est justement peu fiable hors du domaine : un modèle peut être certain à 99 % et avoir tort.

**Mesurer la distance aux exemples connus.** On regarde si la nouvelle image ressemble à celles de l'entraînement. Reste à définir « ressembler ». Deux photos d'une même rue, l'une de jour et l'autre de nuit, diffèrent sur presque tous leurs pixels.

**Interroger plusieurs modèles.** On entraîne cinq modèles différemment. S'ils sont d'accord, on est rassuré. S'ils divergent, on se méfie. La méthode échoue quand ils partagent la même lacune.

**Surveiller le monde plutôt que le modèle.** Il est souvent plus simple de vérifier que l'éclairage, la pluie, la vitesse ou la température restent dans les limites testées que d'interroger le modèle sur son propre doute. Un pluviomètre ne sait rien de l'intelligence artificielle, et c'est ce qui le rend utile ici.

### À quoi cela sert

Le sujet apparaît sous plusieurs noms : données hors distribution, domaine opérationnel de conception pour les véhicules, incertitude du modèle ou situation inconnue. Il concerne autant l'imagerie médicale que la conduite automatisée.

On déclenche un repli avant l'erreur, on demande l'avis d'un humain sur les cas inhabituels et l'on repère les situations à ajouter au prochain entraînement.

### Ce qui bloque encore

**Décrire le domaine.** « Par beau temps » ne suffit pas. Quelle intensité de pluie ? Quelle hauteur de soleil ? Un domaine trop étroit rend la machine inutilisable. Un domaine trop large ne peut pas être validé.

**Le compromis fausses alertes contre détections manquées.** Un détecteur trop sensible déclenche constamment ; un détecteur trop permissif laisse passer les cas dangereux. **Il n'existe pas de réglage sans arbitrage.**

**Le piège des événements rares.** Supposons qu'une situation dangereuse survienne une fois sur 100 000 décisions. Un détecteur reconnaît 99 % de ces cas et ne se trompe que dans 1 % des cas normaux. Il semble excellent. Pourtant, sur 100 000 décisions, il produira environ mille fausses alertes pour une seule vraie. Un opérateur cessera vite d'y croire. C'est pourquoi la réponse à une alerte doit être peu coûteuse, comme ralentir, plutôt que spectaculaire, comme tout arrêter.

**Le fait qu'on ne peut pas tester ce qu'on n'a pas.** Évaluer un détecteur de situations inconnues suppose de disposer de situations inconnues — contradiction pratique qui rend l'évaluation partielle par construction.

### Conséquences et dépendances

**Ce que cela implique.** C'est le même problème sous trois noms dans ce volume : **la panne silencieuse du capteur, l'échec silencieux du modèle, la sortie de domaine du système autonome**. Un système qui cesse de fonctionner correctement mais continue de produire quelque chose de crédible est plus dangereux qu'un système qui s'arrête.

**De quoi ça dépend.** Elle dépend d'une description écrite du domaine, de données représentatives, de capteurs capables de mesurer les conditions réelles et d'une réponse prévue quand l'alerte se déclenche.

### À ne pas confondre avec

La **détection d'anomalie** dans les données, qui cherche un événement inhabituel dans un flux ; ici, on cherche à savoir si le système lui-même est hors de sa zone de compétence.

### Où en est-on à la fin de 2026

Un incident a donné une illustration presque parfaite. Le 20 décembre 2025, une panne de courant a éteint une grande partie des feux de circulation de San Francisco. Les robotaxis de Waymo étaient conçus pour traiter un feu éteint comme un arrêt à toutes les directions. L'ampleur de la panne en a pourtant laissé plusieurs immobiles plus longtemps que prévu, et le service a été suspendu.[^f30-waymo] Chaque feu éteint appartenait au domaine prévu. Une ville entière de feux éteints n'y appartenait pas vraiment.

La recherche sur les grands modèles rencontre le même obstacle. Reconnaître une demande inhabituelle, un doute légitime ou une erreur déjà commise reste mal mesuré. Aucune méthode ne s'est imposée comme référence commune.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Méthodes nombreuses, aucune dominante ; la surveillance des conditions physiques reste la voie la plus robuste et les incidents réels montrent surtout des combinaisons imprévues de situations connues.
>
> 🔄 **À revoir si** une méthode d'évaluation standardisée de la détection hors domaine est adoptée dans un secteur réglementé.

**Renvois** — Couche : Vérifier · Convergences : autonomie mobile (39), robotique généraliste (36) · Voir aussi : modèles du monde (ch. 13), capteurs inertiels (ch. 6).

---

## ◆◆ Vérification formelle

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est une démonstration mathématique qu'un programme respecte une règle dans tous les cas possibles. Un test dit « je n'ai pas trouvé d'erreur ». Une vérification formelle dit « il ne peut pas y avoir cette erreur ».

### La différence entre essayer et démontrer

Prenez une fonction qui additionne deux nombres de 64 bits. Le nombre de paires possibles s'écrit avec 39 chiffres. À un milliard d'essais par seconde, il faudrait environ dix mille milliards de milliards d'années pour les parcourir. Une démonstration, elle, traite tous les cas d'un coup, comme on prouve que la somme de deux nombres pairs est paire sans les additionner un par un.

Pour y parvenir, il faut trois éléments. Une **spécification** écrit la règle dans un langage sans ambiguïté : « à tout instant, si la cabine est entre deux étages, la porte est fermée ». Un **modèle** décrit le programme ou la machine sous une forme mathématique. Un **outil** construit ou contrôle le raisonnement qui relie les deux.

### Les trois grandes familles d'outils

**L'exploration de modèle** (*model checking*) parcourt automatiquement tous les états possibles d'un système, à condition qu'ils soient en nombre raisonnable. Si une règle est violée, l'outil donne le scénario exact qui mène à l'erreur. C'est très apprécié pour les protocoles et les circuits.

**Les démonstrateurs automatiques** traduisent la question en une immense formule logique et cherchent si elle peut être fausse. Ils sont intégrés à des outils de développement et de fabrication de puces.

**Les assistants de preuve**, comme Coq (devenu Rocq), Isabelle ou Lean, laissent une personne ou une IA écrire la démonstration, puis contrôlent chaque étape. Le contrôleur est un petit programme, relu depuis des années. Même si la preuve fait des millions de lignes, il suffit de lui faire confiance à lui.

### Des réussites réelles

La ligne 14 du métro parisien, ouverte en 1998 sans conducteur, a été développée avec une méthode formelle appelée B. CompCert est un compilateur C dont on a démontré qu'il traduit fidèlement. seL4 est un petit noyau de système d'exploitation entièrement prouvé. Les fabricants de processeurs vérifient leurs unités de calcul de cette façon depuis qu'une erreur de division a coûté près d'un demi-milliard de dollars à Intel en 1994.

### À quoi cela sert

Elle sert dans les métros automatiques, les commandes de vol, les processeurs, les protocoles de chiffrement, certains noyaux de systèmes d'exploitation et les contrats automatisés des registres distribués.

Une garantie d'une nature différente de celle des essais : **les essais montrent l'absence de défaut sur les cas testés, la vérification formelle montre l'absence de défaut sur tous les cas** — dans les limites de ce qui a été modélisé.

### Ce qui bloque encore

**La taille.** Le nombre d'états explose quand le système grandit. Dix interrupteurs donnent 1 024 combinaisons, trente en donnent plus d'un milliard. On vérifie donc des composants plutôt que des systèmes complets.

**La modélisation.** On vérifie un modèle du système, pas le système. **Si le modèle omet un aspect, la preuve ne dit rien de cet aspect** — c'est la limite la plus importante et la moins comprise. Une preuve sur un frein peut supposer que le capteur fonctionne. S'il est couvert de boue, la preuve reste juste et ne sert à rien.

**La preuve juste d'une mauvaise phrase.** On démontre qu'un ascenseur n'ouvre jamais ses portes entre deux étages. La preuve est exacte. Mais personne n'a écrit qu'il devait finir par les ouvrir. Un ascenseur qui garde les passagers enfermés respecte la règle. Le travail difficile consiste à écrire ce que l'on veut vraiment, y compris ce qui paraît évident.

**Les systèmes apprenants.** Vérifier formellement un réseau de neurones est possible sur des propriétés simples et des tailles modestes, et reste hors de portée pour les modèles de grande taille. **C'est pourquoi l'architecture de sûreté ne cherche pas à vérifier le modèle mais son enveloppe** — dispositif simple, donc vérifiable.

### Conséquences et dépendances

**Ce que cela implique.** La vérification formelle est **un outil de composant, pas de système** — et c'est précisément ce qui la rend utile dans l'architecture de la première entrée : elle prouve la couche de contrainte, qui est simple par conception.

**De quoi ça dépend.** Elle dépend d'une spécification exacte, d'un outil de preuve digne de confiance, de spécialistes et d'un programme assez petit ou assez bien découpé pour être traité.

### À ne pas confondre avec

Les **essais exhaustifs**, qui ne le sont jamais. Et l'**analyse statique**, qui détecte des classes d'erreurs sans démontrer une propriété.

### Où en est-on à la fin de 2026

C'est probablement la fiche de ce chapitre qui a le plus changé en un an, car les modèles d'IA savent désormais écrire des preuves que la machine contrôle. En novembre, la communauté du logiciel Lean a confirmé la validité d'une preuve de l'hypothèse de Riemann publiée sous la forme de 17 millions de lignes.[^f30-riemann] Personne ne peut lire un tel texte ; c'est le vérificateur, petit et bien connu, qui fait foi.

L'application au logiciel suit. En décembre, Anthropic a publié une préversion de Rattle, un langage qui accompagne le code de preuves vérifiées jusqu'au programme réellement exécuté par la machine. Sa propre construction repose encore sur des outils non vérifiés.[^f30-rattle]

Le verrou se déplace donc. Écrire la preuve coûtait des années de travail expert ; ce coût baisse. Écrire la bonne spécification reste un travail humain, et vérifier formellement un grand réseau de neurones demeure hors de portée.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour des composants critiques dans l'aéronautique, le ferroviaire et le matériel ; 🔬 en accélération pour le logiciel courant grâce aux preuves rédigées par des modèles et contrôlées par un vérificateur.
>
> 🔄 **À revoir si** la vérification de propriétés utiles devient praticable sur des modèles de taille industrielle.

**Renvois** — Couche : vérifier.

---

## ◆◆ Dossiers de sûreté

*Couche : Vérifier · Nature : doctrine*

> **En clair.** C'est un document qui défend, preuves à l'appui, l'affirmation « ce système est assez sûr pour cet usage ». Il est construit pour qu'un lecteur sceptique puisse attaquer chaque étape du raisonnement.

### D'où vient l'idée

En 1988, la plateforme pétrolière Piper Alpha a explosé en mer du Nord et tué 167 personnes. L'installation respectait beaucoup de règles prises une par une. Personne n'avait démontré que l'ensemble tenait. L'enquête publique a conduit à changer de logique au Royaume-Uni : l'exploitant ne doit plus seulement cocher des exigences, il doit démontrer lui-même que ses risques sont maîtrisés.

La différence est importante. Une liste de contrôle demande : « y a-t-il un extincteur ? » Un dossier de sûreté demande : « qu'est-ce qui pourrait provoquer un incendie ici, et pourquoi pensez-vous que vous y survivriez ? »

### Comment il est construit

Le dossier ressemble à un arbre. Au sommet se trouve la **revendication** générale. Elle se divise en affirmations plus précises. Chaque affirmation repose sur un **argument**, qui explique pourquoi les éléments en dessous suffisent, et sur des **preuves** : essais, calculs, vérifications formelles, incidents passés. On y ajoute le **contexte**, c'est-à-dire les conditions dans lesquelles tout cela est valable. Une notation graphique, la GSN (*Goal Structuring Notation*), permet de le dessiner.

La revendication est : « le robot de l'entrepôt ne heurte pas une personne à une vitesse dangereuse. » Elle repose sur trois affirmations. Le capteur voit une personne à 4 mètres ; preuve : essais sur des silhouettes de tailles différentes. Le robot s'arrête en moins de 2 mètres ; preuve : mesures sur sol sec et sur sol humide. Le frein se déclenche même si le logiciel de navigation est bloqué ; preuve : panne provoquée devant témoin.

Un lecteur critique sait alors où appuyer. Les silhouettes portaient-elles des vêtements sombres ? Le sol était-il gras ? Quelqu'un était-il allongé ? Un bon dossier appelle ces questions. Un mauvais les noie dans quatre cents pages.

### À quoi cela sert

Le nucléaire, le ferroviaire, le pétrole en mer, la défense et l'aviation l'emploient de longue date. Il apparaît maintenant dans la conduite automatisée et chez les développeurs de grands modèles d'IA.

On rend un raisonnement discutable, on repère ses points faibles et l'on fait évoluer le dossier avec le système au lieu de repartir de zéro.

**C'est la forme sous laquelle la sûreté devient opposable** — à un régulateur, à un assureur, à un tribunal. Sans elle, une architecture technique ne se traduit pas en autorisation.

### Ce qui bloque encore

**Où placer le seuil ?** « Assez sûr » ne se mesure pas. Faut-il qu'un véhicule autonome fasse aussi bien qu'un conducteur moyen, qu'un bon conducteur, ou dix fois mieux ? C'est un choix de société, que la technique éclaire sans pouvoir le trancher.

**Ce que valent les kilomètres sans accident.** Si l'on veut affirmer, avec 95 % de confiance, qu'un accident survient moins d'une fois tous les 100 millions de kilomètres, il faut en parcourir environ 300 millions sans en connaître un seul. C'est pourquoi les kilomètres seuls ne suffisent pas et doivent être combinés à la simulation, à l'analyse et aux barrières indépendantes. Et si le logiciel change, une partie du compteur repart de zéro.

**La tentation de plaider.** Celui qui écrit le dossier a intérêt à ce qu'il soit accepté. Sans relecteur indépendant et compétent, le document devient une brochure.

**La mise à jour.** Chaque modification du système remet en cause une partie des preuves. Un logiciel mis à jour toutes les deux semaines et un dossier de quatre cents pages vont mal ensemble.

### Conséquences et dépendances

**Ce que cela implique.** Le dossier de sûreté est **le point de rencontre entre technique et institution**. C'est là que se manifeste le verrou identifié tout au long de ce volume : la capacité technique existe, la démonstration opposable manque.

**De quoi ça dépend.** Il dépend d'une organisation qui accepte la contradiction, d'une traçabilité entre chaque affirmation et sa preuve, d'un relecteur indépendant et d'une procédure qui relance l'examen après un incident ou une mise à jour.

### Où en est-on à la fin de 2026

Les règles mondiales adoptées en juin 2026 font du dossier de sûreté la pièce centrale de l'autorisation d'un véhicule sans conducteur.[^f30-ertico] Dans l'aviation, l'agence européenne a ouvert fin 2025 une première proposition de spécifications sur la confiance accordée à l'IA, puis a soumis en juin 2026 une nouvelle version de son document d'orientation, étendue aux applications les plus automatisées.[^f30-easa] [^f30-easa3] Les textes propres à chaque domaine de l'aviation restent à venir.

Le déclencheur prévu par l'édition précédente est donc en partie atteint pour la route. Il ne l'est pas encore pour l'aviation certifiée ni pour les agents d'IA d'usage général.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les secteurs réglementés et exigé pour la conduite automatisée par les règles mondiales de 2026 ; 🔬 émergent pour l'IA dans l'aviation et pour les grands modèles.
>
> 🔄 **À revoir si** une méthodologie de dossier de sûreté pour système apprenant est reconnue par une autorité sectorielle.

**Renvois** — Couche : vérifier.

---

## ◆◆ Dégradation maîtrisée

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est la façon prévue à l'avance de continuer en mode réduit quand quelque chose tombe en panne, au lieu de s'arrêter brutalement ou de continuer comme si de rien n'était.

### L'idée

Un escalator en panne devient un escalier. Il transporte moins bien, mais il transporte encore. Un ascenseur en panne devient une boîte. Les deux appareils peuvent tomber en panne aussi souvent l'un que l'autre ; la conséquence n'a rien à voir. La dégradation maîtrisée consiste à concevoir des escalators.

Un avion qui perd un moteur, une voiture qui limite sa vitesse après une panne de capteur, un site marchand qui désactive les recommandations pour préserver le paiement : ces trois situations relèvent du même principe.

### Quatre réponses possibles à une panne

**S'arrêter en sécurité.** C'est la réponse la moins chère : une machine-outil coupe son moteur. Elle suppose que l'arrêt soit lui-même sûr. Il ne l'est pas pour un avion en vol, ni pour une voiture sur la voie rapide d'une autoroute.

**Continuer malgré la panne.** Il faut alors tout doubler ou tripler : capteurs, calculateurs, alimentation, moteurs. Un avion de ligne fonctionne ainsi. Doubler seulement la pièce jugée fragile ne sert à rien si une autre lâche.

**Rendre la main à un humain.** Il faut qu'il soit présent, attentif et capable de comprendre la situation en quelques secondes. Une personne qui n'a rien fait depuis une heure ne l'est pas.

**Réduire les ambitions.** Rouler moins vite, augmenter les distances, renoncer aux fonctions secondaires. C'est souvent la meilleure réponse et la plus difficile à concevoir, parce qu'il faut avoir décidé à froid ce que l'on abandonne et dans quel ordre.

Les ingénieurs utilisent deux expressions proches. *Fail-safe* signifie que la panne conduit à un état sûr, comme un feu ferroviaire qui passe au rouge. *Fail-operational* signifie que la fonction continue malgré la panne.

### À quoi cela sert

On garde l'essentiel quand on ne peut plus tout assurer. On laisse aux équipes le temps d'intervenir et l'on évite qu'une panne locale devienne générale.

**Le secours qui aggrave la panne.** Trois serveurs portent chacun 60 % de leur capacité. L'un tombe. On répartit sa charge sur les deux autres, qui montent à 90 %. La situation est tendue, mais tenable. Prenons maintenant trois serveurs chargés à 75 %. L'un tombe, et les deux autres reçoivent 112 % de ce qu'ils peuvent traiter. Ils tombent à leur tour. Le mécanisme de secours a transformé une panne en trois.

Le bon comportement aurait consisté à refuser une partie des demandes. Dire non à une personne sur cinq est désagréable. C'est moins grave que de ne plus répondre à personne. Cette règle doit être écrite avant l'incident, car personne ne prend sereinement une telle décision au milieu de la nuit.

### Ce qui bloque encore

**Il faut provoquer la panne pour l'essayer.** Un mode dégradé jamais testé ne fonctionnera pas le jour venu. Or débrancher un serveur en production ou un capteur sur une route réelle demande du courage et de la préparation. Certaines entreprises du numérique le font volontairement et régulièrement ; on parle d'ingénierie du chaos.

**L'information.** Un système qui se dégrade doit le signaler — à l'opérateur, à l'exploitant, aux autres systèmes qui en dépendent. **Une dégradation silencieuse est le pire des cas**, et c'est le fil rouge de tout ce volume.

### Conséquences et dépendances

**De quoi ça dépend.** Elle dépend d'une hiérarchie des fonctions décidée à froid, d'une capacité de réserve, d'exercices réguliers et d'un signal clair envoyé à ceux qui comptent sur le service.

### À ne pas confondre avec

La **redondance**, qui est un moyen ; la dégradation maîtrisée est une propriété du comportement d'ensemble.

### Où en est-on à la fin de 2026

La panne mondiale de Microsoft des 12 et 13 novembre 2026 suit exactement ce scénario. Un défaut ancien, une hausse de trafic et une capacité réduite ont bloqué des serveurs. Le système a redirigé les utilisateurs vers d'autres serveurs, qui ont saturé à leur tour, et les protections censées contenir l'incident dans une région n'ont pas suffi.[^f30-microsoft] L'éditeur a depuis ajouté des garde-fous à cette redirection.

Avec l'arrêt des robotaxis à San Francisco, décrit plus haut, on dispose de deux exemples complémentaires. Dans un cas, le système aurait dû s'arrêter plus tôt de transférer la charge. Dans l'autre, s'arrêter était sûr pour chaque véhicule et gênant pour la ville entière. Un mode dégradé se juge à l'échelle du système complet.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les secteurs à sûreté ancienne, 🔬 inégal ailleurs. Les grandes pannes de 2025 et 2026 montrent que les mécanismes de secours doivent eux-mêmes être limités et testés.
>
> 🔄 **À revoir si** la spécification d'un mode dégradé devient une exigence explicite pour les systèmes autonomes dans un secteur civil.

**Renvois** — Couche : Vérifier · Voir aussi : autonomie supervisée (ch. 16), volume 1 chapitre 21.

[^f30-onu]: ONU Info, [les premières règles mondiales pour les véhicules sans conducteur](https://news.un.org/en/story/2026/06/1167797), juin 2026.
[^f30-ertico]: ERTICO, [le dossier de sûreté au centre des règles adoptées par la CEE-ONU](https://ertico.com/unece-adopts-first-ever-global-rules-allowing-fully-autonomous-vehicles), juin 2026.
[^f30-aisi]: The Decoder, [les limites des essais de surveillance des agents](https://the-decoder.com/new-study-casts-doubt-on-how-ai-companies-test-the-safety-systems-meant-to-keep-their-agents-in-check/), novembre 2026.
[^f30-waymo]: TechCrunch, [les robotaxis immobilisés par la panne de San Francisco](https://techcrunch.com/2025/12/21/waymo-suspends-service-in-san-francisco-as-robotaxis-stall-during-blackout/), décembre 2025.
[^f30-riemann]: The Decoder, [la communauté Lean confirme la preuve de l'hypothèse de Riemann](https://the-decoder.com/lean-and-mathlib-community-officially-confirms-levent-alpoges-proof-of-the-riemann-hypothesis-is-correct/), novembre 2026.
[^f30-rattle]: The Decoder, [Rattle, un langage vérifié jusqu'au code machine](https://the-decoder.com/anthropic-built-rattle-a-rust-inspired-language-that-formally-verifies-code-down-to-machine-level/), décembre 2026.
[^f30-easa]: AESA, [première proposition réglementaire sur l'IA dans l'aviation](https://www.easa.europa.eu/newsroom-and-events/news/easas-first-regulatory-proposal-artificial-intelligence-aviation-now-open), novembre 2025.
[^f30-easa3]: AESA, [nouvelle version du document d'orientation sur l'IA](https://www.easa.europa.eu/newsroom-and-events/news/easa-releases-latest-issue-its-concept-paper-artificial-intelligence-comment), juin 2026.
[^f30-microsoft]: BleepingComputer, [les causes de la panne mondiale de Microsoft 365](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage/), novembre 2026.

---
