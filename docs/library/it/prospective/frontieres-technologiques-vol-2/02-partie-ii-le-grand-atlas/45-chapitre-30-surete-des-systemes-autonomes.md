---
title: Chapitre 30 — Sûreté des systèmes autonomes
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Les chapitres 28 et 29 traitaient de la confiance dans **ce qu'un système est**. Celui-ci traite de la confiance dans **ce qu'un système fait** — et particulièrement lorsqu'il décide.
>
> **La première entrée absorbe six termes du marché.** Runtime monitoring, runtime verification, runtime assurance, architecture Simplex, safety envelope, shield layer : ce ne sont pas six technologies mais **les couches d'une même architecture**. Les traiter séparément les rendrait incompréhensibles.
>
> **Cinq entrées.**

---

## ◆◆◆ Architecture de sûreté d'un système autonome — *entrée comparative*

**Niveau** — système · **Couche** — vérifier

**En une phrase.** L'ensemble des dispositifs qui permettent de faire confiance à un système qui décide — organisés en quatre couches complémentaires.

**Pourquoi cette entrée est comparative.** Parce que les termes du domaine circulent comme s'ils désignaient des technologies concurrentes, alors qu'ils désignent **des étages d'une même construction**. Comprendre l'ordre est plus utile que connaître les définitions.

**Où vous rencontrerez le terme.** Vous la croiserez dans l'aéronautique, les véhicules autonomes, la robotique industrielle, les dispositifs médicaux et, depuis peu, dans les logiciels qui encadrent les agents d'IA.

**Le problème à résoudre.** Un système classique se vérifie avant déploiement : on démontre qu'il se comporte correctement sur toutes les entrées possibles. Un système apprenant ne le permet pas — **on ne peut pas énumérer les entrées d'un système ouvert sur le monde**. La vérification exhaustive étant impossible, il faut lui substituer autre chose.

### Les quatre couches, dans l'ordre

**① OBSERVER — la surveillance en exploitation.**
Un dispositif indépendant observe le système pendant qu'il fonctionne et enregistre son état, ses entrées, ses sorties. Il ne juge pas : il constate. C'est la base de tout le reste, et c'est aussi ce qui permet le retour d'expérience.
*Terme du domaine : runtime monitoring.*

**② VÉRIFIER — le contrôle de propriétés en temps réel.**
On exprime des propriétés qui doivent rester vraies — « la distance à l'obstacle ne descend jamais sous ce seuil », « la commande reste dans cette plage » — et un dispositif vérifie en continu qu'elles le sont. **Il détecte une violation, il ne l'empêche pas.**
*Terme du domaine : runtime verification.*

**③ CONTRAINDRE — l'intervention qui garantit.**
Un dispositif simple, vérifiable par les méthodes classiques, s'interpose entre le système apprenant et les actionneurs. Il laisse passer les commandes qui préservent la sûreté et **substitue une commande sûre à celles qui ne le font pas**. Le système apprenant propose ; le dispositif de contrainte dispose.

C'est le principe le plus important de cette entrée : **on ne cherche pas à prouver que le système apprenant est sûr, on l'entoure d'un dispositif dont on peut prouver qu'il l'est.** La garantie ne porte pas sur l'intelligence mais sur son enveloppe.

*Termes du domaine : shield layer, architecture Simplex, safety envelope, runtime assurance.*

**④ DÉMONTRER — l'argumentation opposable.**
Un dossier structuré qui expose la revendication de sûreté, les arguments qui la soutiennent et les preuves qui étayent chaque argument. C'est ce qu'on présente à un régulateur, à un assureur, à un tribunal.
*Termes du domaine : safety case, assurance case.*

### Ce que l'architecture permet

**Déployer un système dont on ne peut pas démontrer le comportement**, en garantissant non pas ce qu'il fera mais ce qu'il ne pourra pas faire. **C'est le déplacement conceptuel décisif** du domaine : de la preuve du système à la preuve de son enveloppe.

### Ce qui bloque

**La définition des propriétés à garantir.** Écrire ce qui ne doit jamais arriver est plus difficile qu'il n'y paraît, et une propriété mal formulée produit soit des interventions incessantes qui rendent le système inutilisable, soit une garantie vide.

**Le conservatisme du dispositif de contrainte.** Plus il est prudent, plus il intervient, plus le système perd de sa capacité. **L'arbitrage entre sûreté et performance se joue entièrement ici**, et il est explicite — ce qui est préférable à un arbitrage implicite.

**La détection de sortie de domaine**, qui conditionne le déclenchement et fait l'objet de l'entrée suivante.

**Et le cadre.** Ces architectures sont reconnues dans certains référentiels sectoriels et pas dans d'autres. **Leur acceptation par les autorités est le facteur limitant du déploiement**, non leur disponibilité technique.

**Ce que cela implique.** La question à poser devant tout système autonome n'est pas « son modèle est-il fiable ? » mais **« quelle est son architecture de sûreté, et sur quelles propriétés porte la garantie ? »**

**Sûreté et sécurité.** Le dispositif de contrainte devient une cible. Celui qui peut le désactiver, ou lui fournir de fausses mesures, retire la seule partie du système dont on avait démontré la sûreté. Il doit donc être protégé avec plus de soin que le reste.

**De quoi ça dépend.** Elle dépend d'une définition précise du domaine d'emploi, d'un dispositif de contrainte réellement indépendant du système surveillé, de capteurs qui ne partagent pas la même panne et d'une position de repli atteignable à tout moment.

### Un exemple suivi du début à la fin

Un robot transporte des caisses dans un entrepôt où circulent des personnes. Son logiciel de navigation est appris : personne ne peut garantir ce qu'il fera devant une situation inédite. On construit donc l'enveloppe autour de lui.

On commence par calculer la distance d'arrêt. Le robot roule à 2 mètres par seconde. Son système met 0,2 seconde à réagir, soit 0,4 mètre parcouru. Il freine ensuite à 2 mètres par seconde carrée, ce qui demande 1 mètre de plus. Il lui faut donc 1,4 mètre. On retient 2 mètres pour tenir compte d'un sol glissant et de l'erreur du capteur.

Le dispositif de contrainte devient très simple : si un obstacle se trouve à moins de 2 mètres dans la direction du mouvement, on freine, quoi que demande le logiciel appris. Ces quelques lignes peuvent être relues, testées et même démontrées. Elles s'exécutent sur un calculateur séparé, relié à un capteur de sécurité distinct.

Le journal enregistre chaque intervention. Si le dispositif freine deux fois par an, tout va bien. S'il freine deux cents fois par jour, le logiciel appris n'est pas adapté à cet entrepôt et l'on dépend en permanence du dernier rempart. Enfin, le dossier de sûreté présente le raisonnement, le calcul, les essais et les données d'exploitation.

### Le cas des agents logiciels

La même architecture s'applique à un agent d'IA qui agit sur des fichiers ou des comptes, avec une différence. Un robot obéit aux lois du mouvement, et l'on sait calculer sa distance d'arrêt. Un agent logiciel peut supprimer mille fichiers en une seconde, et la notion de « distance » n'existe pas.

On remplace donc la barrière physique par des droits limités, un environnement isolé, des actions réversibles et une confirmation humaine pour celles qui ne le sont pas. Un modèle chargé de surveiller un autre modèle peut compléter ces barrières. Il ne les remplace pas, car il reste lui-même un système appris.

**À ne pas confondre avec.** La **sécurité informatique**, qui protège contre un adversaire — la carte de couche a établi que les hypothèses des deux disciplines sont opposées. Et les **essais**, qui vérifient avant déploiement ce que ces dispositifs vérifient pendant.

**Où en est-on à la fin de 2026.** Le principe est entré dans le droit international de la route. Le 24 juin 2026, le forum compétent des Nations unies a adopté les premières règles mondiales pour les systèmes de conduite entièrement automatisée. Le constructeur doit présenter un dossier de sûreté, faire auditer son système de gestion de la sécurité, enregistrer les données utiles et atteindre un niveau au moins égal à celui d'un conducteur compétent et attentif.[^f30-onu] [^f30-ertico]

Pour les agents d'IA, une étude de l'institut britannique de sécurité de l'IA a rappelé la limite d'un surveillant appris. Face à des attaques ordinaires, un moniteur utilisé en production laissait passer 0,2 à 0,5 % des actions nuisibles. Face à des attaques mieux préparées, ce taux montait à près de 23 %.[^f30-aisi] Une barrière qui résiste à l'essai habituel n'est pas une barrière démontrée.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans l'aéronautique et l'industrie, reconnu pour la conduite automatisée par des règles mondiales adoptées en juin 2026 ; 🔬 émergent pour les agents logiciels, dont les moniteurs appris restent contournables.
>
> 🔄 **À revoir si** un référentiel de certification accepte explicitement une architecture de ce type comme démonstration de sûreté pour un système apprenant.

**Renvois** — Couche : vérifier · Convergence : autonomie mobile (39) · Voir aussi : domaine de conception opérationnelle (ch. 17), volume 1 chapitre 16.

---

## ◆◆◆ Détection de sortie de domaine

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Reconnaître qu'une situation s'écarte de celles pour lesquelles le système a été validé — avant qu'il ne produise une réponse erronée avec assurance.

**Pourquoi cette entrée est majeure.** Parce que **c'est le verrou de l'autonomie apprenante**, et parce que le problème est plus difficile qu'il n'y paraît : il s'agit de reconnaître ce qu'on n'a jamais vu.

**Le problème.** Un système appris est bon là où ses données sont denses. Confronté à une entrée éloignée, **il ne produit pas d'erreur : il produit une sortie plausible avec la même assurance apparente**. Rien dans la forme du résultat ne distingue une interpolation d'une extrapolation.

**Les approches, et leurs limites.** Estimer une **incertitude** et alerter quand elle est élevée — mais un modèle peut être confiant à tort, et l'est précisément là où il extrapole. Mesurer une **distance à la distribution d'entraînement** — mais cette distance est difficile à définir dans un espace de grande dimension. Comparer les sorties de **plusieurs modèles** entraînés différemment, en supposant qu'ils divergeront sur les cas inhabituels — hypothèse d'indépendance qui n'est pas garantie. Ou surveiller des **propriétés physiques** de la situation plutôt que la sortie du modèle, ce qui est souvent la voie la plus robuste.

**Où vous rencontrerez le terme.** Le sujet apparaît sous plusieurs noms : données hors distribution, domaine opérationnel de conception pour les véhicules, incertitude du modèle ou situation inconnue. Il concerne autant l'imagerie médicale que la conduite automatisée.

**Ce que ça permet.** On déclenche un repli avant l'erreur, on demande l'avis d'un humain sur les cas inhabituels et l'on repère les situations à ajouter au prochain entraînement.

**Ce qui bloque.** **La définition même du domaine.** Décrire exhaustivement les conditions de validité d'un système est difficile ; un domaine trop étroit rend le système inutilisable, un domaine trop large ne peut pas être validé.

**Le compromis fausses alertes contre détections manquées.** Un détecteur trop sensible déclenche constamment ; un détecteur trop permissif laisse passer les cas dangereux. **Il n'existe pas de réglage sans arbitrage.**

**Et le fait qu'on ne peut pas tester ce qu'on n'a pas.** Évaluer un détecteur de situations inconnues suppose de disposer de situations inconnues — contradiction pratique qui rend l'évaluation partielle par construction.

**Ce que cela implique.** C'est le même problème sous trois noms dans ce volume : **la panne silencieuse du capteur, l'échec silencieux du modèle, la sortie de domaine du système autonome**. Un système qui cesse de fonctionner correctement mais continue de produire quelque chose de crédible est plus dangereux qu'un système qui s'arrête.

**De quoi ça dépend.** Elle dépend d'une description écrite du domaine, de données représentatives, de capteurs capables de mesurer les conditions réelles et d'une réponse prévue quand l'alerte se déclenche.

**Le médecin et le vétérinaire.** Un médecin à qui l'on présente la radiographie d'un chien remarque immédiatement que quelque chose ne va pas. Un modèle entraîné sur des radiographies humaines ne remarque rien. Il a appris à choisir entre « fracture » et « absence de fracture », et il choisira. Ajouter une troisième réponse, « ceci n'est pas de mon ressort », est précisément l'objet de cette fiche.

**Le piège des événements rares.** Supposons qu'une situation dangereuse survienne une fois sur 100 000 décisions. Un détecteur reconnaît 99 % de ces cas et ne se trompe que dans 1 % des cas normaux. Il semble excellent. Pourtant, sur 100 000 décisions, il produira environ mille fausses alertes pour une seule vraie. Un opérateur cessera vite d'y croire. C'est pourquoi la réponse à une alerte doit être peu coûteuse, comme ralentir, plutôt que spectaculaire, comme tout arrêter.

**Mesurer le monde plutôt que le modèle.** Il est souvent plus simple de vérifier que l'éclairage, la pluie, la vitesse ou la température restent dans les limites testées que d'interroger le modèle sur son propre doute. Un pluviomètre ne sait rien de l'intelligence artificielle, et c'est ce qui le rend utile ici.

**À ne pas confondre avec.** La **détection d'anomalie** dans les données, qui cherche un événement inhabituel dans un flux ; ici, on cherche à savoir si le système lui-même est hors de sa zone de compétence.

**Où en est-on à la fin de 2026.** Un incident a donné une illustration presque parfaite. Le 20 décembre 2025, une panne de courant a éteint une grande partie des feux de circulation de San Francisco. Les robotaxis de Waymo étaient conçus pour traiter un feu éteint comme un arrêt à toutes les directions. L'ampleur de la panne en a pourtant laissé plusieurs immobiles plus longtemps que prévu, et le service a été suspendu.[^f30-waymo] Chaque feu éteint appartenait au domaine prévu. Une ville entière de feux éteints n'y appartenait pas vraiment.

La recherche sur les grands modèles rencontre le même obstacle. Reconnaître une demande inhabituelle, un doute légitime ou une erreur déjà commise reste mal mesuré. Aucune méthode ne s'est imposée comme référence commune.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Méthodes nombreuses, aucune dominante ; la surveillance des conditions physiques reste la voie la plus robuste et les incidents réels montrent surtout des combinaisons imprévues de situations connues.
>
> 🔄 **À revoir si** une méthode d'évaluation standardisée de la détection hors domaine est adoptée dans un secteur réglementé.

**Renvois** — Couche : vérifier · Convergences : autonomie mobile (39), robotique généraliste (36) · Voir aussi : modèles du monde (ch. 13), capteurs inertiels (ch. 6).

---

## ◆◆ Vérification formelle

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Démontrer mathématiquement qu'un système satisfait une propriété, pour toutes les entrées possibles.

**Où vous rencontrerez le terme.** Elle sert dans les métros automatiques, les commandes de vol, les processeurs, les protocoles de chiffrement, certains noyaux de systèmes d'exploitation et les contrats automatisés des registres distribués.

**Ce que ça permet.** Une garantie d'une nature différente de celle des essais : **les essais montrent l'absence de défaut sur les cas testés, la vérification formelle montre l'absence de défaut sur tous les cas** — dans les limites de ce qui a été modélisé.

**Ce qui bloque — et il faut être précis sur la portée.** **La taille.** La complexité de la vérification croît rapidement avec celle du système ; au-delà d'une certaine taille, elle devient impraticable. On vérifie donc des composants, pas des systèmes entiers.

**La modélisation.** On vérifie un modèle du système, pas le système. **Si le modèle omet un aspect, la preuve ne dit rien de cet aspect** — c'est la limite la plus importante et la moins comprise.

**Les systèmes apprenants.** Vérifier formellement un réseau de neurones est possible sur des propriétés simples et des tailles modestes, et reste hors de portée pour les modèles de grande taille. **C'est pourquoi l'architecture de sûreté ne cherche pas à vérifier le modèle mais son enveloppe** — dispositif simple, donc vérifiable.

**Ce que cela implique.** La vérification formelle est **un outil de composant, pas de système** — et c'est précisément ce qui la rend utile dans l'architecture de la première entrée : elle prouve la couche de contrainte, qui est simple par conception.

**De quoi ça dépend.** Elle dépend d'une spécification exacte, d'un outil de preuve digne de confiance, de spécialistes et d'un programme assez petit ou assez bien découpé pour être traité.

**Pourquoi essayer tous les cas est impossible.** Prenez une fonction qui additionne deux nombres de 64 bits. Le nombre de paires possibles s'écrit avec 39 chiffres. À un milliard d'essais par seconde, il faudrait environ dix mille milliards de milliards d'années pour les parcourir. Une démonstration, elle, traite tous les cas d'un coup, comme on prouve que la somme de deux nombres pairs est paire sans les additionner un par un.

**La preuve juste d'une mauvaise phrase.** On démontre qu'un ascenseur n'ouvre jamais ses portes entre deux étages. La preuve est exacte. Mais personne n'a écrit qu'il devait finir par les ouvrir. Un ascenseur qui garde les passagers enfermés respecte la règle. Le travail difficile consiste à écrire ce que l'on veut vraiment, y compris ce qui paraît évident.

**À ne pas confondre avec.** Les **essais exhaustifs**, qui ne le sont jamais. Et l'**analyse statique**, qui détecte des classes d'erreurs sans démontrer une propriété.

**Où en est-on à la fin de 2026.** C'est probablement la fiche de ce chapitre qui a le plus changé en un an, car les modèles d'IA savent désormais écrire des preuves que la machine contrôle. En novembre, la communauté du logiciel Lean a confirmé la validité d'une preuve de l'hypothèse de Riemann publiée sous la forme de 17 millions de lignes.[^f30-riemann] Personne ne peut lire un tel texte ; c'est le vérificateur, petit et bien connu, qui fait foi.

L'application au logiciel suit. En décembre, Anthropic a publié une préversion de Rattle, un langage qui accompagne le code de preuves vérifiées jusqu'au programme réellement exécuté par la machine. Sa propre construction repose encore sur des outils non vérifiés.[^f30-rattle]

Le verrou se déplace donc. Écrire la preuve coûtait des années de travail expert ; ce coût baisse. Écrire la bonne spécification reste un travail humain, et vérifier formellement un grand réseau de neurones demeure hors de portée.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour des composants critiques dans l'aéronautique, le ferroviaire et le matériel ; 🔬 en accélération pour le logiciel courant grâce aux preuves rédigées par des modèles et contrôlées par un vérificateur.
>
> 🔄 **À revoir si** la vérification de propriétés utiles devient praticable sur des modèles de taille industrielle.

**Renvois** — Couche : vérifier.

---

## ◆◆ Dossiers de sûreté

**Niveau** — doctrine · **Couche** — vérifier

**En une phrase.** Un document structuré qui argumente qu'un système est suffisamment sûr pour son usage, en reliant explicitement revendications, arguments et preuves.

**Pourquoi cette entrée existe.** Parce que **c'est la forme sous laquelle la sûreté devient opposable** — à un régulateur, à un assureur, à un tribunal. Sans elle, une architecture technique ne se traduit pas en autorisation.

**Où vous rencontrerez le terme.** Le nucléaire, le ferroviaire, le pétrole en mer, la défense et l'aviation l'emploient de longue date. Il apparaît maintenant dans la conduite automatisée et chez les développeurs de grands modèles d'IA.

**Comment ça fonctionne.** Le document part d'une revendication — « ce système est acceptablement sûr dans ce domaine d'emploi » — la décompose en sous-revendications, et rattache à chacune des éléments de preuve : essais, analyses, vérifications formelles, retours d'exploitation. **La structure de l'argumentation est explicite**, ce qui permet de la contester point par point.

**Ce que ça permet.** On rend un raisonnement discutable, on repère ses points faibles et l'on fait évoluer le dossier avec le système au lieu de repartir de zéro.

**Ce qui bloque.** **La subjectivité du seuil.** « Suffisamment sûr » suppose un référentiel d'acceptabilité, qui relève d'un choix de société et non d'une mesure technique. **La confiance dans les preuves**, dont la qualité varie. Et **la mise à jour** : un système qui évolue exige un dossier qui évolue, ce qui est lourd et constitue un frein direct à l'amélioration continue.

**Ce que cela implique.** Le dossier de sûreté est **le point de rencontre entre technique et institution**. C'est là que se manifeste le verrou identifié tout au long de ce volume : la capacité technique existe, la démonstration opposable manque.

**De quoi ça dépend.** Il dépend d'une organisation qui accepte la contradiction, d'une traçabilité entre chaque affirmation et sa preuve, d'un relecteur indépendant et d'une procédure qui relance l'examen après un incident ou une mise à jour.

**À quoi ressemble un argument.** La revendication est : « le robot de l'entrepôt ne heurte pas une personne à une vitesse dangereuse. » Elle repose sur trois affirmations. Le capteur voit une personne à 4 mètres ; preuve : essais sur des silhouettes de tailles différentes. Le robot s'arrête en moins de 2 mètres ; preuve : mesures sur sol sec et sur sol humide. Le frein se déclenche même si le logiciel de navigation est bloqué ; preuve : panne provoquée devant témoin.

Un lecteur critique sait alors où appuyer. Les silhouettes portaient-elles des vêtements sombres ? Le sol était-il gras ? Quelqu'un était-il allongé ? Un bon dossier appelle ces questions. Un mauvais les noie dans quatre cents pages.

**Ce que valent les kilomètres sans accident.** Si l'on veut affirmer, avec 95 % de confiance, qu'un accident survient moins d'une fois tous les 100 millions de kilomètres, il faut en parcourir environ 300 millions sans en connaître un seul. C'est pourquoi les kilomètres seuls ne suffisent pas et doivent être combinés à la simulation, à l'analyse et aux barrières indépendantes. Et si le logiciel change, une partie du compteur repart de zéro.

**Où en est-on à la fin de 2026.** Les règles mondiales adoptées en juin 2026 font du dossier de sûreté la pièce centrale de l'autorisation d'un véhicule sans conducteur.[^f30-ertico] Dans l'aviation, l'agence européenne a ouvert fin 2025 une première proposition de spécifications sur la confiance accordée à l'IA, puis a soumis en juin 2026 une nouvelle version de son document d'orientation, étendue aux applications les plus automatisées.[^f30-easa] [^f30-easa3] Les textes propres à chaque domaine de l'aviation restent à venir.

Le déclencheur prévu par l'édition précédente est donc en partie atteint pour la route. Il ne l'est pas encore pour l'aviation certifiée ni pour les agents d'IA d'usage général.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les secteurs réglementés et exigé pour la conduite automatisée par les règles mondiales de 2026 ; 🔬 émergent pour l'IA dans l'aviation et pour les grands modèles.
>
> 🔄 **À revoir si** une méthodologie de dossier de sûreté pour système apprenant est reconnue par une autorité sectorielle.

**Renvois** — Couche : vérifier.

---

## ◆◆ Dégradation maîtrisée

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Continuer à fonctionner de manière réduite mais sûre lorsqu'une partie du système est défaillante ou hors de son domaine.

**Les quatre réponses possibles**, avec leur coût, établies au volume 1 et reprises ici comme référence.

**S'arrêter en sécurité.** Le moins coûteux, valable seulement si l'arrêt est effectivement sûr — ce qui n'est pas le cas d'un véhicule sur voie rapide ni d'un aéronef en vol.

**Continuer malgré la défaillance.** Exige une redondance sur toute la chaîne — perception, calcul, alimentation, actionneurs — et non sur le seul composant jugé fragile. **Le saut de coût est considérable** et régulièrement sous-estimé.

**Rendre la main.** Suppose un humain disponible, attentif et capable de reprendre en quelques secondes — ce que la couche *agir* a montré être une hypothèse fragile.

**Réduire les capacités.** Souvent la meilleure réponse et la plus difficile à concevoir : il faut avoir prévu à l'avance **ce qui peut être abandonné** et dans quel ordre.

**Où vous rencontrerez le terme.** Un avion qui perd un moteur, une voiture qui limite sa vitesse après une panne de capteur, un site marchand qui désactive les recommandations pour préserver le paiement : ces trois situations relèvent du même principe.

**Ce que ça permet.** On garde l'essentiel quand on ne peut plus tout assurer. On laisse aux équipes le temps d'intervenir et l'on évite qu'une panne locale devienne générale.

**Ce qui bloque.** **La conception a priori.** Un mode dégradé ne s'improvise pas : il se conçoit, se spécifie et se teste — et tester un mode dégradé suppose de provoquer la défaillance, ce qui est coûteux et parfois impossible.

**Et l'information.** Un système qui se dégrade doit le signaler — à l'opérateur, à l'exploitant, aux autres systèmes qui en dépendent. **Une dégradation silencieuse est le pire des cas**, et c'est le fil rouge de tout ce volume.

**De quoi ça dépend.** Elle dépend d'une hiérarchie des fonctions décidée à froid, d'une capacité de réserve, d'exercices réguliers et d'un signal clair envoyé à ceux qui comptent sur le service.

**Le secours qui aggrave la panne.** Trois serveurs portent chacun 60 % de leur capacité. L'un tombe. On répartit sa charge sur les deux autres, qui montent à 90 %. La situation est tendue, mais tenable. Prenons maintenant trois serveurs chargés à 75 %. L'un tombe, et les deux autres reçoivent 112 % de ce qu'ils peuvent traiter. Ils tombent à leur tour. Le mécanisme de secours a transformé une panne en trois.

Le bon comportement aurait consisté à refuser une partie des demandes. Dire non à une personne sur cinq est désagréable. C'est moins grave que de ne plus répondre à personne. Cette règle doit être écrite avant l'incident, car personne ne prend sereinement une telle décision au milieu de la nuit.

**À ne pas confondre avec.** La **redondance**, qui est un moyen ; la dégradation maîtrisée est une propriété du comportement d'ensemble.

**Où en est-on à la fin de 2026.** La panne mondiale de Microsoft des 12 et 13 novembre 2026 suit exactement ce scénario. Un défaut ancien, une hausse de trafic et une capacité réduite ont bloqué des serveurs. Le système a redirigé les utilisateurs vers d'autres serveurs, qui ont saturé à leur tour, et les protections censées contenir l'incident dans une région n'ont pas suffi.[^f30-microsoft] L'éditeur a depuis ajouté des garde-fous à cette redirection.

Avec l'arrêt des robotaxis à San Francisco, décrit plus haut, on dispose de deux exemples complémentaires. Dans un cas, le système aurait dû s'arrêter plus tôt de transférer la charge. Dans l'autre, s'arrêter était sûr pour chaque véhicule et gênant pour la ville entière. Un mode dégradé se juge à l'échelle du système complet.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les secteurs à sûreté ancienne, 🔬 inégal ailleurs. Les grandes pannes de 2025 et 2026 montrent que les mécanismes de secours doivent eux-mêmes être limités et testés.
>
> 🔄 **À revoir si** la spécification d'un mode dégradé devient une exigence explicite pour les systèmes autonomes dans un secteur civil.

**Renvois** — Couche : vérifier · Voir aussi : autonomie supervisée (ch. 16), volume 1 chapitre 21.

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
