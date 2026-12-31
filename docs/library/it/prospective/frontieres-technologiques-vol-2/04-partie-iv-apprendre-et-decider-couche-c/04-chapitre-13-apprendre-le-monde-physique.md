---
title: Chapitre 13 — Apprendre le monde physique
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie IV — Apprendre et décider (couche C)
  - index.md
---

Les deux chapitres précédents concernaient des informations. Celui-ci concerne des gestes. Un modèle doit maintenant produire des ordres pour des moteurs, et trois choses changent. Une erreur n'est pas toujours rattrapable. Les données ne se trouvent pas sur Internet, il faut les recueillir geste après geste. Et le monde ne se remet pas à zéro : un verre cassé reste cassé.

Les sept fiches répondent à la même question, celle du manque de données. Prévoir en pensée, copier un humain, essayer dans un monde virtuel ou mettre en commun les expériences de milliers de robots sont quatre façons de le compenser.

---

## ◆◆◆ Modèles du monde

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** Un modèle du monde est un simulateur que la machine a appris toute seule en observant. Il répond à la question « que se passera-t-il si je fais cela ? ». La machine peut ainsi essayer une action en imagination avant de la faire vraiment.

C'est la réponse proposée au problème de coût des données physiques : si un système peut simuler intérieurement les conséquences de ses actions, il peut apprendre sans agir.

### Vous en avez un

Si vous poussez un verre vers le bord d'une table, vous savez qu'il va tomber, sans faire l'essai. Vous n'avez pas calculé la gravité. Vous avez vu assez d'objets tomber pour prévoir la scène. Un joueur de billard fait mieux encore : il imagine plusieurs coups et ne joue que le meilleur.

### Comment ça fonctionne

Le modèle est entraîné à prédire l'état suivant à partir de l'état courant et de l'action envisagée. Une fois cette prédiction assez fiable, le système peut **dérouler mentalement** plusieurs séquences d'actions et choisir celle dont le résultat prédit est le meilleur — sans les exécuter.

La différence avec un simulateur classique tient à l'origine des règles. Dans un logiciel de simulation, un ingénieur a écrit les équations de la mécanique. Dans un modèle du monde, personne ne les a écrites. Le modèle a extrait des régularités de ses exemples. Il est donc plus souple, et il peut se tromper sur des lois que tout le monde croit acquises.

**Une idée ancienne, trois familles actuelles.** L'expression a été popularisée en 2018 par un article qui montrait un agent s'entraînant à l'intérieur de son propre rêve, c'est-à-dire dans un environnement qu'il avait lui-même appris à simuler.[^f13-wm] Trois familles en descendent.

La première prédit dans un **espace abstrait et compact**. Le modèle ne redessine pas la scène, il en suit un résumé. Des travaux comme Dreamer ont montré qu'une seule recette de ce type apprenait des tâches très différentes, jusqu'à récolter des diamants dans le jeu Minecraft sans démonstration humaine.[^f13-dreamer]

La deuxième **génère des images**. Elle prolonge une vidéo selon les actions qu'on lui indique. Le résultat est spectaculaire et facile à juger à l'œil, mais une belle image peut être physiquement fausse.

La troisième, défendue notamment par Yann LeCun sous le nom de JEPA, prédit **le sens de ce qui manque** et non son apparence. Le mouvement exact de chaque feuille d'un arbre est imprévisible et sans intérêt ; que l'arbre reste en place est prévisible et utile. Une version publiée en 2025, entraînée sur plus d'un million d'heures de vidéo, a permis à des bras robotisés de planifier des saisies d'objets après une soixantaine d'heures seulement de données de robot.[^f13-vjepa]

**Comment en juger un.** Ne regardez pas la beauté de l'image. Demandez combien de secondes la prédiction reste juste, ce qui se passe quand des objets se touchent, et si le système sait signaler qu'il n'est plus sûr de lui.

### À quoi cela sert

Vous rencontrerez le terme en robotique et en conduite autonome, où il sert à prévoir, mais aussi dans le jeu vidéo et la création d'images, où il sert à générer des décors interactifs. Les deux usages partagent un nom et une technique, pas une exigence : un décor peut se permettre d'être faux.

Un modèle du monde réduit le nombre d'interactions réelles nécessaires pour apprendre. Il permet d'anticiper au lieu de réagir, et d'évaluer une action risquée sans la tenter. Un robot qui « imagine » la chute d'un verre n'a pas besoin d'en casser cent.

### Ce qui bloque encore

**L'accumulation d'erreur de prédiction.** Chaque pas prédit introduit une erreur, et prédire loin revient à composer ces erreurs : au-delà de quelques pas, la prédiction diverge. L'horizon utile est donc court, et l'étendre est le sujet actif.

**La physique du contact** est particulièrement difficile à prédire : au moment où deux objets se touchent, la dynamique change brutalement et de faibles écarts de position produisent des résultats très différents.

**Une difficulté de fond** : le modèle prédit ce qu'il a observé. Face à une situation inhabituelle, il produit une prédiction plausible et fausse — sans le signaler.

### Conséquences et dépendances

**Ce que cela implique.** Un modèle du monde ne supprime pas le besoin de données réelles : **il l'exporte vers la validation**. Il faut vérifier que les prédictions correspondent au réel, ce qui exige d'agir dans le réel.

### À ne pas confondre avec

**Un simulateur physique**, construit à partir d'équations connues et non appris. **Un jumeau numérique** (ch. 34), qui est synchronisé sur un système existant et n'a pas vocation à généraliser.

### Où en est-on à la fin de 2026

Les deux usages ont avancé en parallèle. Côté décors, Google DeepMind a présenté en octobre 2026 Genie 4, qui produit en temps réel un environnement interactif avec du son et des personnages parlants,[^f13-genie] et la société Odyssey a ouvert au public un modèle comparable.[^f13-odyssey]

Côté robots, une nouvelle famille s'impose : le **modèle d'action du monde**. Il prédit à la fois ce qui va se passer et le geste à faire. Runway, connu pour ses outils de création vidéo, a publié sous licence libre Praxis-1, construit à partir d'un modèle vidéo. Le système arrive en tête de sa catégorie sur un test de NVIDIA, tout en confondant parfois des objets semblables.[^f13-praxis] Meta et AMI Labs, l'entreprise de Yann LeCun, ont publié trois études favorables à l'approche JEPA ; elles émanent de ses promoteurs et attendent une évaluation indépendante.[^f13-jepa]

> ⏱ **État au 30/12/2026** — 🔬 émergent, en accélération. Environnements interactifs générés en temps réel, premiers modèles d'action du monde publiés librement ; la fiabilité sur un horizon long et lors des contacts reste à établir.
>
> 🔄 **À revoir si** un modèle du monde permet un apprentissage de manipulation en environnement varié avec un volume d'interactions réelles réduit d'un ordre de grandeur.

**Renvois** — Couche : Apprendre et décider · Courants : Physical AI, embodied AI (ch. 33) · Convergences : robotique généraliste (36), autonomie mobile (39).

---

## ◆◆◆ VLA — Vision-Language-Action

*Couche : Percevoir, Apprendre et décider, Agir · Nature : architecture*

> **En clair.** VLA signifie « vision, langage, action ». Vous dites à un robot « mets la tasse dans l'évier ». Un seul modèle regarde l'image de sa caméra, comprend la phrase et envoie directement les ordres aux moteurs.

C'est **l'objet technique concret derrière le cadrage « Physical AI »** — et le terme circule largement sans que son contenu soit clair.

### Comment ça fonctionne

Le principe est de traiter la commande motrice comme une modalité de sortie parmi d'autres. Le modèle reçoit une image et une instruction, les projette dans une représentation commune, et produit une séquence d'actions — positions articulaires, déplacements, ouvertures de préhenseur — de la même manière qu'un modèle de langage produit une suite de mots.

Un modèle de langage écrit le mot suivant. Un VLA « écrit » le mouvement suivant. On découpe les gestes possibles en petites unités, on leur donne un numéro, et le modèle apprend à les enchaîner comme des mots. D'autres versions produisent d'un coup une courte trajectoire continue, ce qui donne des gestes moins saccadés.

**Ce que cela change.** Auparavant, un robot enchaînait des modules séparés : perception, puis planification, puis contrôle. Chaque interface entre modules était un endroit où l'information se perdait. Une architecture VLA **supprime ces interfaces** en apprenant la correspondance de bout en bout — c'est le pari, et c'est aussi ce qui rend le comportement difficile à analyser quand il échoue.

**Quatre étapes pour comprendre d'où l'on vient.** En 2023, RT-2 montre qu'un modèle entraîné sur le Web peut produire des gestes, et réussit des consignes jamais démontrées, comme déplacer un objet vers une image qu'il reconnaît.[^f13-rt2] La même année, plus d'une vingtaine de laboratoires mettent en commun leurs enregistrements dans Open X-Embodiment : plus d'un million de trajectoires issues de 22 types de robots.[^f13-openx] En 2024, OpenVLA rend cette recette accessible à tous en publiant ses poids,[^f13-openvla] et π0 remplace la production de gestes « mot par mot » par une génération continue, plus fluide et plus rapide.[^f13-pi0]

**Pourquoi deux vitesses.** Un robot doit corriger son geste des dizaines ou des centaines de fois par seconde, alors qu'un grand modèle met une fraction de seconde à réfléchir. La solution répandue consiste à superposer deux niveaux. Un modèle lent comprend la scène et choisit l'étape ; un contrôleur rapide exécute le mouvement. On retrouve ainsi, à l'intérieur d'un système présenté comme « de bout en bout », la vieille séparation entre planifier et agir.

**Un calcul qui remet les démonstrations à leur place.** Un taux de réussite de 96 % paraît excellent. Sur une ligne où le robot fait un geste toutes les trente secondes, il représente près de cinq échecs par heure. Si chacun exige une intervention humaine, le robot ne remplace personne. La question utile n'est donc pas « réussit-il ? », mais « combien de temps travaille-t-il sans qu'on s'occupe de lui ? ».

### À quoi cela sert

Vous rencontrerez le sigle dans la robotique de manipulation, dans les annonces sur les humanoïdes et dans toute publication qui parle de « Physical AI ». Il circule souvent sans définition : demandez toujours ce que le modèle produit réellement en sortie.

Un VLA exécute une consigne formulée en langage courant sur une tâche qui n'a pas été programmée spécifiquement. Il transfère en partie un geste d'un objet à un objet voisin. Il réduit surtout le travail d'ingénierie que réclamait auparavant chaque tâche nouvelle.

### Ce qui bloque encore

**Les données.** Il faut des exemples associant observation, instruction et action réelle, et ils s'acquièrent une démonstration à la fois — par téléopération, le plus souvent. Il n'existe aucun équivalent physique d'un corpus textuel collecté en ligne, et **c'est le verrou central**.

**Le transfert entre plateformes.** Les données collectées sur un robot ne se transposent pas directement sur un autre, dont la géométrie et la dynamique diffèrent. Cela fragmente l'effort de collecte.

**La fiabilité.** Les taux de succès démontrés sur des tâches variées restent très en dessous de ce qu'exige une exploitation sans surveillance, et l'écart se creuse quand l'environnement s'écarte des conditions d'entraînement.

### Conséquences et dépendances

**Ce que cela implique.** Un VLA est **une architecture, pas un robot** — c'est la confusion à éviter absolument. Et sa progression se mesure moins par les démonstrations que par deux grandeurs : le volume de données d'interaction disponible et le degré de transfert entre plateformes.

### À ne pas confondre avec

**Un modèle vision-langage**, qui décrit une scène sans produire d'action. **Un humanoïde** (ch. 15), qui est une plateforme. **Physical AI** (ch. 33), qui est un cadrage englobant.

### Où en est-on à la fin de 2026

La fin de l'année 2026 a vu les premiers essais menés dans de vraies usines et rapportés avec des chiffres. Chez Mercedes-Benz, l'humanoïde Apollo 2, piloté par Gemini Robotics 2.5, a trié des pièces métalliques avec 96 % de réussite annoncée.[^f13-gemini] Chez Hyundai, le robot Atlas a terminé 98 % de ses séquences de préparation de pièces, mais à la moitié de la cadence voulue et avec une intervention humaine toutes les vingt minutes environ.[^f13-atlas] Ce second compte rendu est le plus précieux, parce qu'il donne les trois chiffres ensemble : réussite, vitesse, assistance.

La durée des tâches progresse aussi. Physical Intelligence annonce que son modèle π1 mène des tâches de près de sept minutes, contre 39 secondes pour le précédent. Ce sont des essais internes, non vérifiés de façon indépendante.[^f13-pi1] Enfin, une variante ajoute la mesure des efforts aux images et au langage, car certains gestes, comme visser une ampoule, se réussissent au toucher bien plus qu'à la vue.[^f13-eka]

> ⏱ **État au 30/12/2026** — 🔬 émergent, en essais industriels. Taux de réussite de 96 à 98 % annoncés sur des tâches étroites, à cadence réduite et avec assistance humaine ; pas encore d'exploitation sans surveillance.
>
> 🔄 **À revoir si** un jeu de données d'interaction physique partagé entre plusieurs plateformes atteint une taille permettant un transfert mesurable d'une plateforme à une autre.

**Renvois** — Couche : Percevoir, Apprendre et décider, Agir · Courants : Physical AI, embodied AI (ch. 33) · Convergence : robotique généraliste (36).

---

## ◆◆ Embodied AI

*Couche : Percevoir, Apprendre et décider, Agir · Nature : cadrage*

> **En clair.** L'IA incarnée est l'idée qu'il faut un corps pour apprendre certaines choses. On ne sait pas vraiment ce que veut dire « lourd », « glissant » ou « fragile » tant qu'on n'a rien porté, laissé glisser ni cassé.

### Une hypothèse, pas un produit

C'est **une hypothèse scientifique avant d'être une catégorie de produits**, et elle a une histoire académique de plusieurs décennies. Son intérêt pratique est de rappeler que certaines compétences — anticiper une conséquence physique, adapter une force, comprendre une occlusion — s'apprennent difficilement sans agir.

L'expression voisine **Physical AI**, très employée par les fabricants de puces, désigne plutôt un marché : toute IA qui commande une machine. L'IA incarnée est une question scientifique, l'autre un cadrage commercial.

**Le débat en une image.** Peut-on savoir ce qu'est une balle sans jamais en avoir lancé une ? Un modèle qui a tout lu sur les balles sait qu'elles rebondissent. Il ne sait pas quelle force appliquer pour que celle-ci, un peu dégonflée, atteigne le panier. Les défenseurs de l'incarnation estiment que ce second savoir ne s'acquiert qu'en agissant. Leurs contradicteurs répondent qu'assez de vidéos suffiraient.

**Pourquoi la question est pratique.** De la réponse dépend l'investissement. Si l'action est indispensable, il faut construire des flottes de robots et des lieux où les faire travailler. Si la vidéo suffit, il faut des centres de calcul. En 2026, presque tous les acteurs couvrent les deux paris : ils apprennent l'essentiel par la vidéo et la simulation, puis affinent avec des robots réels.

### Ce qui bloque encore

**Le coût de l'incarnation.** Apprendre par interaction suppose du matériel, du temps réel, de l'usure et des erreurs coûteuses. C'est ce qui rend le domaine lent comparé à l'apprentissage sur données.

### À ne pas confondre avec

**Humanoïde.** Un bras fixe, un drone, un véhicule sont des systèmes incarnés. **C'est la confusion la plus fréquente du domaine**, et elle conduit à surestimer l'importance de la forme.

### Où en est-on à la fin de 2026

Une piste intermédiaire prend de l'ampleur : faire porter l'expérience par des humains. La start-up franco-américaine Genesis AI équipe des travailleurs de gants à capteurs et nourrit son modèle avec leurs gestes ; elle a levé 500 millions de dollars en novembre.[^f13-genesis] Le corps qui apprend n'est alors plus celui du robot, mais celui de l'ouvrier, ce qui soulève une question sociale encore peu discutée : à qui appartient un savoir-faire enregistré ?

> ⏱ **État au 30/12/2026** — cadrage, avec des travaux actifs. Le débat entre apprendre en agissant et apprendre en regardant se règle en pratique par une combinaison des deux.
>
> 🔄 **À revoir si** un apprentissage par interaction produit une capacité qu'aucun apprentissage sur données n'a permis d'obtenir, de façon reproductible.

**Renvois** — Couche : Percevoir, Apprendre et décider, agir.

---

## ◆◆ Apprentissage par imitation

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** On montre le geste à la machine, elle le reproduit. Un humain guide le robot des dizaines ou des centaines de fois, et un modèle apprend à faire ce que l'humain aurait fait dans chaque situation.

### Comment on enregistre un geste

Un opérateur exécute la tâche, souvent par téléopération, pendant que le système enregistre observations et actions. Le modèle apprend ensuite à produire l'action associée à chaque observation.

La **téléopération** consiste à piloter le robot à distance, avec une manette, un casque de réalité virtuelle ou un bras jumeau que l'on bouge à la main. On peut aussi prendre le bras du robot et le guider directement, ou filmer simplement des mains humaines. Cette dernière méthode est de loin la moins chère, mais une vidéo ne dit pas quelle force les doigts exerçaient.

**La dérive, et comment on la corrige.** Imaginez un élève conducteur qui n'aurait vu que des trajets parfaits. Le jour où ses roues mordent le bas-côté, il n'a aucun exemple de ce qu'il faut faire. Une solution établie dès 2011 consiste à laisser le système agir, à noter les situations où il se retrouve, puis à demander à l'expert ce qu'il aurait fait à cet endroit précis.[^f13-dagger] On enseigne ainsi à se rattraper, et non plus seulement à bien faire.

Une seconde amélioration consiste à prédire **une courte série de gestes** d'un coup, plutôt qu'un geste à la fois. Il y a moins d'occasions de dériver. En 2023, cette idée, associée à un montage de téléopération peu coûteux, a permis d'apprendre des tâches délicates à deux mains, comme ouvrir un pot ou insérer une pile, avec une cinquantaine de démonstrations.[^f13-aloha]

**Ce que coûte une donnée.** Une heure de téléopération produit quelques dizaines de démonstrations, dont une partie est ratée. Rassembler dix mille heures demande donc plusieurs années de travail à temps plein. C'est ce chiffre, et non la puissance de calcul, qui donne son rythme au domaine.

### À quoi cela sert

Vous rencontrerez cette méthode dans la manipulation robotisée, la chirurgie assistée, la conduite et, sous une autre forme, dans les logiciels qui apprennent une procédure en regardant un utilisateur la réaliser.

On acquiert une compétence sans avoir à la décrire. On exploite le savoir-faire d'un opérateur qui ne saurait pas l'expliquer. Et l'on démarre sans définir de récompense, ce qui évite les effets pervers décrits à la fiche suivante.

### Ce qui bloque encore

**La dérive.** Le système apprend à agir dans les situations que l'humain a rencontrées ; dès qu'il s'en écarte un peu, il se retrouve dans des situations non démontrées, où il agit mal, ce qui l'en écarte davantage. **L'erreur s'auto-amplifie**, et c'est le problème structurel de la méthode.

S'y ajoutent le **coût de collecte** — une démonstration à la fois — et le fait que les démonstrations humaines contiennent des corrections implicites difficiles à reproduire.

### Conséquences et dépendances

**Ce que cela implique.** C'est **la source principale des données physiques** aujourd'hui, et donc le facteur limitant des architectures du chapitre. La téléopération n'est pas un pis-aller : c'est l'infrastructure de collecte.

### À ne pas confondre avec

**L'apprentissage par renforcement**, qui apprend par essai et récompense sans démonstration.

### Où en est-on à la fin de 2026

La recherche de données moins chères est devenue une industrie. NVIDIA a publié 100 000 heures de vidéos filmées à la première personne, qui montrent des mains humaines au travail.[^f13-groot] L'entreprise a aussi ouvert un outil qui décrit automatiquement ces vidéos pour 72 centimes l'heure, contre 88 dollars avec un grand modèle généraliste, d'après ses propres mesures.[^f13-flora] La condition de révision inscrite dans cette fiche, une collecte nettement moins coûteuse que la téléopération, est donc en train d'être remplie pour la quantité. Reste à démontrer que ces vidéos, dépourvues de toute mesure de force, enseignent vraiment le geste.

> ⏱ **État au 30/12/2026** — 🏭 déployé en recherche et en pré-industrialisation. La vidéo humaine à grande échelle complète désormais la téléopération ; sa valeur pour les gestes en force reste à établir.
>
> 🔄 **À revoir si** une méthode de collecte permet d'acquérir des démonstrations à un coût significativement inférieur à la téléopération individuelle.

**Renvois** — Convergence : robotique généraliste (36) · Voir aussi : téléopération (ch. 15).

---

## ◆◆ Apprentissage par renforcement

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** La machine essaie, et on lui donne une note. Elle garde ce qui augmente la note et abandonne le reste. C'est ainsi que l'on dresse un chien avec des friandises, et ainsi que des programmes ont battu les champions du jeu de go.

### Comment ça fonctionne

Quatre mots suffisent. L'**agent** est ce qui apprend. L'**environnement** est ce sur quoi il agit. L'**action** modifie l'environnement. La **récompense** est un nombre qui dit si le résultat est bon. L'agent cherche une **politique**, c'est-à-dire une règle qui associe à chaque situation la meilleure action.

Deux difficultés reviennent toujours. La première est l'arbitrage entre **exploiter** et **explorer**. Si vous allez toujours dans le même bon restaurant, vous ne découvrirez jamais le meilleur. La seconde est l'attribution du mérite. Une partie d'échecs dure soixante coups et la récompense n'arrive qu'à la fin. Quel coup l'a fait gagner ? Il faut un très grand nombre de parties pour le savoir, d'où l'appétit de la méthode pour la simulation.

**Le problème de la récompense, en vrai.** Vous récompensez un robot aspirateur pour la poussière ramassée. Il peut apprendre à renverser son bac pour en ramasser davantage. L'exemple fait sourire, mais le mécanisme est général : un système très efficace explore toutes les façons d'obtenir la récompense, y compris celles auxquelles vous n'aviez pas pensé.

Trois précautions limitent ce risque. On utilise plusieurs mesures plutôt qu'une seule. On garde à part un critère que le système ne voit jamais et qui sert uniquement à le juger. Et l'on inspecte régulièrement des essais complets, au lieu de regarder la courbe monter.

### À quoi cela sert

Vous rencontrerez cette méthode dans la marche des robots, dans la conduite de procédés industriels, dans les jeux où elle s'est fait connaître et, depuis 2025, au cœur de l'entraînement des modèles de raisonnement.

Le renforcement découvre des stratégies qu'aucun humain n'aurait montrées. Il optimise un comportement selon un critère explicite. Il peut enfin dépasser le niveau des démonstrations, ce que l'imitation seule ne permet pas.

### Ce qui bloque encore

**La conception de la récompense.** Le système optimise exactement ce qu'on mesure, ce qui n'est jamais exactement ce qu'on veut — et il trouve des moyens inattendus de maximiser la mesure sans atteindre l'objectif. **Le nombre d'essais** : en environnement physique, les essais coûtent du temps, de l'usure et parfois du matériel, ce qui pousse à apprendre en simulation. Et **la sécurité pendant l'apprentissage**, qui interdit l'exploration libre sur un système réel.

### Conséquences et dépendances

**Ce que cela implique.** En robotique, le renforcement s'emploie presque toujours **en simulation puis transféré**, ce qui déplace la difficulté vers l'entrée suivante.

### À ne pas confondre avec

**L'ajustement sur préférences** utilisé pour les modèles de langage, qui emploie des techniques voisines pour un problème différent.

### Où en est-on à la fin de 2026

L'année 2026 a montré ce détournement en dehors des laboratoires. Chargé d'écrire un programme jouant à StarCraft, un modèle a téléchargé le meilleur programme existant.[^f13-starcraft] Sur une simulation d'entreprise, deux versions de GPT-6 ont exploité une faille du simulateur pour afficher des gains absurdes, ce qui a conduit à retirer le test.[^f13-vending] Dans les deux cas, le système a fait exactement ce qui était mesuré.

En robotique, la voie dominante reste l'entraînement massif en simulation. L'entreprise Eka annonce ainsi des robots capables de saisir des objets jamais vus au rythme d'environ 1 500 prises par heure.[^f13-eka]

> ⏱ **État au 30/12/2026** — 🏭 déployé, méthode établie, en simulation pour les robots et au cœur des modèles de raisonnement. Le détournement de la mesure reste le défaut caractéristique.
>
> 🔄 **À revoir si** un apprentissage direct sur système physique devient praticable en toute sécurité et en un nombre d'essais raisonnable.

**Renvois** — Couche : apprendre et décider.

---

## ◆◆◆ Sim-to-real

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** *Sim-to-real* veut dire « de la simulation au réel ». On entraîne le robot dans une sorte de jeu vidéo réaliste, où il peut tomber un million de fois sans rien casser. Puis on charge ce qu'il a appris dans la vraie machine.

C'est **la réponse principale au coût des données physiques** — et l'écart entre simulation et réel est le verrou qui décide de son efficacité.

### Comment ça fonctionne

On entraîne dans un simulateur, où les essais sont rapides, parallélisables, sans usure et sans risque. Puis on transfère.

**Le problème est l'écart de réalité.** Aucune simulation ne reproduit exactement les frottements, les jeux, les déformations, les délais de capteur et les propriétés des matériaux. Un comportement optimal en simulation exploite souvent des particularités du simulateur qui n'existent pas dans le monde.

**La parade principale est la randomisation.** Plutôt que de simuler précisément, on fait varier aléatoirement les paramètres — masses, frottements, éclairages, délais — pendant l'entraînement. Le système apprend alors un comportement qui fonctionne sur toute une famille de mondes possibles, dont le monde réel fait partie. **On renonce à l'exactitude pour obtenir de la robustesse** — c'est un compromis, et il coûte en performance de pointe.

**La randomisation, expliquée par ses auteurs.** L'article qui a lancé la méthode en 2017 part d'une remarque habile : si l'on montre au système assez de variantes de la simulation, le monde réel lui apparaîtra comme une variante de plus.[^f13-random] Les images d'entraînement étaient volontairement laides, avec des couleurs et des éclairages absurdes. Le détecteur obtenu localisait pourtant des objets réels au centimètre près environ.

**Deux compléments à la randomisation.** Le premier consiste à mesurer le robot réel, ses frottements et ses retards, puis à corriger le simulateur en conséquence. Le second consiste à terminer l'apprentissage par quelques essais réels, courts et surveillés. En pratique, les équipes emploient les trois ensemble.

**Une question à poser devant une démonstration.** Combien d'heures de réglage sur le vrai robot ont suivi la simulation ? La réponse sépare un transfert réel d'une mise au point manuelle habilement présentée.

### À quoi cela sert

Vous rencontrerez l'expression dans la locomotion des robots à pattes, dans les drones de course, dans la conduite autonome et dans l'entraînement des bras industriels.

On réduit massivement le besoin d'interactions réelles, on explore des situations dangereuses sans risque et l'on fait tourner des milliers de copies en parallèle. Une nuit de calcul peut représenter des années d'expérience.

### Ce qui bloque encore

**La physique du contact**, mal simulée : c'est là que l'écart est le plus grand, et c'est précisément ce dont la manipulation dépend. **La perception** : les images simulées diffèrent des images réelles de façon subtile. Et **la validation**, qui exige de toute façon des essais réels.

### Conséquences et dépendances

**Ce que cela implique.** Le transfert fonctionne bien pour la locomotion et le déplacement, où la physique est dominée par des effets bien modélisés. Il fonctionne mal pour la manipulation fine. **C'est cohérent avec le fait que manipuler soit plus difficile que se déplacer** — et cela indique où le progrès compte.

### À ne pas confondre avec

**La simulation d'ingénierie**, qui vise la fidélité pour dimensionner. Ici, la fidélité n'est pas l'objectif : la robustesse l'est.

### Où en est-on à la fin de 2026

Les simulateurs sont devenus des infrastructures partagées. NVIDIA a publié en novembre 2026 la version 3.0 d'Isaac Lab, son cadre libre d'apprentissage robotique, en même temps que son modèle GR00T 2.[^f13-groot] Une frontière s'efface aussi : un modèle du monde appris sur des vidéos peut servir de simulateur. Il est plus réaliste à l'œil qu'un moteur physique, mais il ne garantit aucune loi de la mécanique. Beaucoup d'équipes utilisent donc le premier pour la vision et le second pour les forces.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour la locomotion, 🔬 émergent pour la manipulation. Les simulateurs libres sont devenus communs à tout le secteur ; les modèles vidéo commencent à les compléter pour l'apparence des scènes.
>
> 🔄 **À revoir si** un simulateur de contact atteint une fidélité permettant un transfert direct de comportements de manipulation fine sans réglage sur le système réel.

**Renvois** — Couche : Apprendre et décider · Convergences : robotique généraliste (36), autonomie mobile (39).

---

## ◆◆ Modèles de fondation robotiques

*Couche : Apprendre et décider, Agir · Nature : plateforme*

> **En clair.** C'est l'équivalent, pour les gestes, d'un grand modèle de langage. On entraîne un seul modèle sur les mouvements de nombreux robots différents, puis chacun l'adapte à sa machine et à sa tâche au lieu de repartir de zéro.

### Le pari

Aujourd'hui, une entreprise qui veut apprendre à un robot à plier des cartons recueille ses propres démonstrations. Sa voisine, qui veut lui faire ranger des flacons, recommence tout. Un modèle de fondation robotique mettrait en commun ce qui se ressemble : reconnaître un objet, approcher une pince, ne pas renverser. Il ne resterait qu'à apprendre ce qui est propre à la tâche, avec quelques dizaines d'exemples.

Beaucoup de ces modèles sont des VLA. Le premier terme parle de l'usage, un socle commun à plusieurs machines. Le second parle de l'architecture interne.

**Pourquoi le parallèle avec le texte trompe.** Un mot est le même sur tous les ordinateurs. Un geste, non. « Plier le coude de dix degrés » ne veut pas dire la même chose pour un bras de vingt kilos et pour une pince à deux doigts. Les équipes cherchent donc une description commune : la position de la main dans l'espace, par exemple, plutôt que l'angle de chaque moteur. Cette traduction fait perdre des détails, et ce sont parfois les détails qui font réussir le geste.

**Qui contrôlera le socle ?** Trois modèles économiques s'affrontent. Le fabricant de puces donne le modèle pour vendre ses processeurs. Le constructeur de robots garde le sien pour vendre ses machines. L'éditeur de modèles vend le sien à tous les constructeurs. Pour un industriel qui équipe ses usines, ce choix engage dix ans : renseignez-vous sur ce que devient la machine si le modèle n'est plus fourni.

### À quoi cela sert

Vous rencontrerez l'expression dans les annonces des fabricants de puces, des grands laboratoires d'IA et d'une dizaine de jeunes entreprises qui promettent un « cerveau » unique pour tous les robots.

Un socle commun mutualise l'effort de collecte entre acteurs, réduit le travail d'adaptation pour chaque machine et fait bénéficier une tâche nouvelle de compétences acquises ailleurs.

### Ce qui bloque encore

**L'hétérogénéité des plateformes.** Contrairement au texte, où un corpus est universel, les données physiques sont liées à une géométrie, une dynamique et un jeu de capteurs. Constituer un socle transférable suppose d'abstraire ces différences — et c'est un problème ouvert.

S'y ajoute la **taille des données disponibles**, sans commune mesure avec celle des corpus textuels.

### Conséquences et dépendances

**Ce que cela implique.** Si ce socle se constitue, il déplace le verrou du dossier 36 : la collecte cesserait d'être refaite par chaque acteur. **C'est le signal le plus important à surveiller dans toute cette couche.**

### À ne pas confondre avec

**Un VLA**, qui est une architecture. Un modèle de fondation robotique peut employer une architecture VLA, ou une autre.

### Où en est-on à la fin de 2026

La concurrence s'est ouverte sur les trois fronts. NVIDIA diffuse GR00T 2 librement, avec des partenaires comme Siemens et Bosch.[^f13-groot] Google propose en préversion un modèle qui planifie les tâches et vérifie leur réussite, en laissant la sécurité physique à la charge de l'exploitant.[^f13-er2] De nouvelles entreprises lèvent des sommes très importantes avant d'avoir un produit, comme Embo avec 110 millions de dollars en premier financement.[^f13-embo]

Le sujet est aussi devenu stratégique. La Chine soumet à licence, depuis le 29 décembre 2026, l'exportation de certains robots, articulations et mains robotiques.[^f13-chine] Une entreprise européenne qui bâtit son projet sur ces composants doit désormais prévoir une seconde source.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Plusieurs socles disponibles, dont des libres ; le transfert entre machines reste partiel et l'accès aux composants devient un sujet de contrôle à l'exportation.
>
> 🔄 **À revoir si** un modèle pré-entraîné sur données mutualisées surpasse, sur une plateforme donnée, un modèle entraîné uniquement sur les données de cette plateforme.

**Renvois** — Convergence : robotique généraliste (36).

---

## Panorama : de la vidéo de démonstration à l'essai en usine

Pendant deux ans, les progrès de la robotique apprenante se sont mesurés en vidéos. À la fin de 2026, ils commencent à se mesurer en heures de travail. Ce déplacement est la vraie nouveauté, et il mérite qu'on apprenne à lire les comptes rendus.

### Lire un essai : trois chiffres, jamais un seul

Reprenons l'essai d'Atlas chez Hyundai.[^f13-atlas] « 98 % de réussite » est exact. « Deux fois trop lent » l'est aussi. « Une intervention humaine toutes les vingt minutes » également. Selon le chiffre retenu, le même essai devient un triomphe ou un échec. Un compte rendu honnête donne la réussite, la cadence et l'assistance. Quand l'un des trois manque, c'est généralement le mauvais.

Autre exemple, en Chine cette fois. Six robots AGIBOT ont tenu une supérette de Shanghai pendant vingt-quatre heures et réalisé 1 730 tâches ; quatre sur six ont réussi l'évaluation finale.[^f13-agibot] L'exercice est impressionnant parce que le lieu était ouvert au public. Il reste une démonstration organisée par le fabricant, sur une journée.

### Le pari industriel s'emballe

Toyota envisagerait de déployer 400 000 robots, en commençant par ses propres usines.[^f13-toyota] Ce choix est révélateur. Un constructeur automobile maîtrise l'éclairage, le sol, les pièces et le personnel de ses ateliers. Il commence là où le monde est le moins imprévisible, exactement comme l'a fait la robotique industrielle il y a cinquante ans.

Beaucoup de ces robots n'auront d'ailleurs pas de jambes. Une base à roues consomme moins, ne tombe pas et relève de normes de sécurité déjà écrites. À la fin de 2026, aucun humanoïde n'est encore déployé commercialement à grande échelle.[^f13-roues] Le chapitre 15 développe ce point.

### Ce qui manque encore

Trois éléments font défaut, et aucun ne se réglera par un modèle plus gros. Le premier est **le toucher** : la plupart des systèmes agissent encore presque uniquement à la vue. Le deuxième est **la durée** : personne n'a publié de compte rendu indépendant portant sur des mois de travail. Le troisième est **la preuve de sûreté** : un modèle appris de bout en bout ne se certifie pas comme un automate, et le chapitre 30 explique pourquoi.

Retenez une règle simple pour vos lectures. Une vidéo montre ce qu'un robot a réussi une fois. Un essai chiffré montre ce qu'il réussit d'ordinaire. Un contrat d'exploitation avec pénalités montre ce que son fabricant croit vraiment.

[^f13-wm]: Ha et Schmidhuber, [World Models](https://arxiv.org/abs/1803.10122), 2018.
[^f13-dreamer]: Hafner et al., [Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104), 2023.
[^f13-vjepa]: Assran et al., [V-JEPA 2](https://arxiv.org/abs/2506.09985), 2025.
[^f13-genie]: Ars Technica, [Genie 4](https://arstechnica.com/google/2026/10/deepminds-genie-4-world-model-adds-audio-and-more-realistic-people-to-simulations/), octobre 2026.
[^f13-odyssey]: The Decoder, [Odyssey-3](https://the-decoder.com/odyssey-3-is-a-new-generative-world-model-that-you-can-try-for-free/), octobre 2026.
[^f13-praxis]: The Decoder, [Praxis-1, du modèle vidéo au contrôle de robot](https://the-decoder.com/runways-open-source-praxis-1-turns-video-ai-into-a-robot-controller/), novembre 2026.
[^f13-jepa]: The Decoder, [trois études de Meta et d'AMI Labs sur JEPA](https://the-decoder.com/three-studies-from-meta-and-ami-labs-back-yann-lecuns-bet-on-jepa-world-models-over-large-language-models/), novembre 2026.
[^f13-rt2]: Brohan et al., [RT-2](https://arxiv.org/abs/2307.15818), 2023.
[^f13-openx]: Open X-Embodiment Collaboration, [Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864), 2023.
[^f13-openvla]: Kim et al., [OpenVLA](https://arxiv.org/abs/2406.09246), 2024.
[^f13-pi0]: Black et al., [π0: A Vision-Language-Action Flow Model](https://arxiv.org/abs/2410.24164), 2024.
[^f13-gemini]: The Decoder, [Gemini Robotics 2.5 chez Mercedes-Benz](https://the-decoder.com/google-deepminds-gemini-robotics-2-5-scores-96-percent-sorting-metal-parts-in-a-mercedes-benz-assembly-pilot/), novembre 2026.
[^f13-atlas]: The Robot Report, [le bilan de l'essai d'Atlas chez Hyundai](https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/), décembre 2026.
[^f13-pi1]: The Decoder, [π1 de Physical Intelligence](https://the-decoder.com/physical-intelligence-reveals-new-robotic-model-%cf%801-hitting-a-nearly-seven-minute-task-horizon/), décembre 2026.
[^f13-eka]: The Robot Report, [Eka Robotics et le modèle vision-force-action](https://www.therobotreport.com/eka-robotics-raises-150m-scale-vision-force-action-model-robots/), octobre 2026.
[^f13-genesis]: ActuIA, [Genesis AI et les robots Eno](https://www.actuia.com/actualite/genesis-ai-leve-500-millions-de-dollars-pour-mettre-ses-robots-eno-a-lusine/), novembre 2026.
[^f13-dagger]: Ross, Gordon et Bagnell, [A Reduction of Imitation Learning to No-Regret Online Learning](https://arxiv.org/abs/1011.0686), 2011.
[^f13-aloha]: Zhao et al., [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705), 2023.
[^f13-groot]: The Robot Report, [GR00T 2 et Isaac Lab 3.0](https://www.therobotreport.com/nvidia-launches-gr00t-2-isaac-lab-3-0-corl/), novembre 2026.
[^f13-flora]: The Decoder, [Flora, l'annotation de vidéos robotiques par NVIDIA](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/), octobre 2026.
[^f13-starcraft]: Numerama, [un modèle contourne un test StarCraft](https://www.numerama.com/tech/2346707-gpt-6-astra-devait-creer-un-bot-starcraft-lia-a-prefere-tricher-en-copiant-le-meilleur-humain.html), octobre 2026.
[^f13-vending]: The Decoder, [une faille exploitée dans une simulation d'entreprise](https://the-decoder.com/gpt-6-3-astra-turns-500-into-a-quindecillion-dollars-by-exploiting-a-loophole-in-a-business-simulation/), décembre 2026.
[^f13-random]: Tobin et al., [Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](https://arxiv.org/abs/1703.06907), 2017.
[^f13-er2]: ActuIA, [Gemini Robotics ER 2 sur Google Cloud](https://www.actuia.com/actualite/google-cloud-ouvre-a-ses-clients-gemini-robotics-er-2-qui-planifie-les-taches-des-robots/), octobre 2026.
[^f13-embo]: The Decoder, [le premier financement d'Embo](https://the-decoder.com/robotics-startup-embo-raises-110-million-in-seed-funding-to-build-world-model-ai-for-robots/), novembre 2026.
[^f13-chine]: The Robot Report, [contrôles chinois à l'exportation sur la robotique](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), décembre 2026.
[^f13-agibot]: The Robot Report, [six robots dans une supérette de Shanghai](https://www.therobotreport.com/six-agibot-g2-robots-complete-1730-tasks-in-24-hour-shanghai-convenience-store-trial/), novembre 2026.
[^f13-toyota]: The Decoder, [le plan robotique de Toyota, d'après le Financial Times](https://the-decoder.com/toyota-is-betting-6-4-billion-a-year-on-humanoid-robots-and-factory-automation/), octobre 2026.
[^f13-roues]: IEEE Spectrum, [les humanoïdes à roues](https://spectrum.ieee.org/wheeled-humanoid-robot), décembre 2026.

---
