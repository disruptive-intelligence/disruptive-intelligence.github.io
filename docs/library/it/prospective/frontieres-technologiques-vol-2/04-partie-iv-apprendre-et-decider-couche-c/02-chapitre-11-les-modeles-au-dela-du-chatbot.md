---
title: Chapitre 11 — Les modèles au-delà du chatbot
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie IV — Apprendre et décider (couche C)
  - index.md
---

Un assistant conversationnel est la partie visible d'une machine qu'il faut démonter pour la comprendre. Ce chapitre en examine les pièces : le modèle lui-même, sa façon de réfléchir avant de répondre, les sens dont il dispose, ce qu'il peut retenir, la taille à laquelle on peut le réduire et les données dont on le nourrit.

Le corps de chaque fiche explique un mécanisme et ne cite presque aucun produit, pour rester valable plusieurs années. Les noms, les chiffres et les dates sont rangés à part, dans « Où en est-on à la fin de 2026 » et dans le panorama qui ferme le chapitre. Ce sont ces passages qui vieilliront.

---

## ◆◆◆ Modèles de fondation

*Couche : Apprendre et décider · Nature : plateforme*

> **En clair.** C'est un très grand modèle, entraîné une fois sur une masse énorme de textes, d'images ou de code, que l'on adapte ensuite à toutes sortes de tâches. Il joue le rôle des fondations d'un immeuble : on construit dessus au lieu de recommencer à chaque projet.

C'est l'objet autour duquel s'est réorganisée toute une industrie — et le terme désigne simultanément une manière d'entraîner et un rapport de dépendance.

![Allée d'une salle informatique bordée de grandes armoires noires, une personne au loin.](../../../../assets/frontieres-technologiques-vol-2-11-supercalculateur.webp){ width="640" }

*Un supercalculateur de l'Argonne National Laboratory, aux États-Unis. Les grands modèles sont entraînés dans des salles de ce genre, en plus grand encore. Crédit : Argonne National Laboratory, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM_Blue_Gene_P_supercomputer.jpg), CC BY-SA 2.0.*

### Avant et après

Jusque vers 2018, on entraînait un modèle par tâche. Il en fallait un pour traduire, un autre pour trier des courriels, un troisième pour résumer. Chacun demandait ses propres exemples, étiquetés à la main. Un modèle de fondation inverse la démarche. Il apprend d'abord la langue et une grande partie de ce qui s'y écrit, puis quelques instructions suffisent pour lui faire traduire, trier ou résumer. L'expression a été proposée en 2021 par des chercheurs de l'université Stanford.

### Comment ça fonctionne

L'entraînement se fait en deux temps. Une phase de **pré-entraînement** expose le modèle à un très grand volume de données avec un objectif simple — prédire ce qui manque —, ce qui lui fait acquérir des régularités générales. Une phase d'**adaptation** l'oriente ensuite vers des usages, par apprentissage supervisé sur des exemples choisis puis par ajustement sur des préférences exprimées.

**Ce qui a rendu cette approche dominante** est une observation empirique : la performance s'améliore de façon régulière quand on augmente conjointement la taille du modèle, le volume de données et la quantité de calcul. **Cette régularité est empirique, pas une loi.** Elle décrit ce qui a été observé sur une plage donnée ; elle ne garantit ni sa poursuite, ni l'apparition d'une capacité donnée à un niveau donné, et elle porte sur des mesures agrégées qui masquent des comportements très variables tâche par tâche.

On peut comparer ces deux temps à une scolarité. Le pré-entraînement ressemble à des années de lecture sans programme. L'adaptation ressemble à une formation professionnelle, courte et orientée vers un métier.

**Ce que disent vraiment les lois d'échelle.** Deux publications structurent le sujet. En 2020, des chercheurs d'OpenAI montrent que l'erreur d'un modèle de langage diminue selon une loi de puissance quand on augmente sa taille, ses données et le calcul investi.[^f11-kaplan] En 2022, une équipe de DeepMind corrige la recette : la plupart des grands modèles de l'époque étaient trop gros pour la quantité de texte qu'on leur avait donnée. À budget de calcul égal, un modèle quatre fois plus petit mais nourri de bien plus de données faisait mieux.[^f11-chinchilla]

La leçon dépasse ces deux articles. Une loi d'échelle ne dit pas « plus c'est gros, mieux c'est ». Elle dit comment répartir un budget. Quand la répartition optimale change, parce que les données manquent ou parce qu'une autre façon de dépenser le calcul apparaît, la course à la taille perd son sens. C'est exactement ce qui s'est produit avec les modèles de raisonnement, traités à la fiche suivante.

**Des capacités qui « émergent » ?** On lit souvent qu'une capacité surgit d'un coup au-delà d'une certaine taille. Une partie de ces sauts tient à la façon de noter. Si l'on exige une réponse entièrement juste, un progrès régulier reste invisible jusqu'au jour où il franchit la barre ; avec une note plus fine, la courbe redevient lisse.[^f11-mirage] Le saut ressenti par l'utilisateur est pourtant réel : un outil juste une fois sur deux ne sert à rien, le même outil juste dix-neuf fois sur vingt change un métier. Retenez donc que l'usage bascule brutalement, alors que la performance progresse sans rupture.

### À quoi cela sert

Vous le rencontrerez partout, et c'est bien le problème. Dans un article de recherche, il désigne un objet technique, c'est-à-dire un jeu de paramètres issu d'un entraînement. Dans une présentation commerciale, il désigne un produit, avec son interface, ses tarifs et ses filtres. Dans une note de direction ou un contrat, il désigne souvent un fournisseur. Avant de discuter, faites préciser lequel des trois est en jeu.

Obtenir un comportement utile sur une tâche sans disposer d'un jeu de données propre à cette tâche — ce qui a supprimé la principale barrière d'entrée de l'apprentissage automatique.

### Ce qui bloque encore

**La densité des données.** Un modèle est bon là où ses données sont denses ; l'adaptation en aval ne crée pas de compétence là où le socle n'en avait pas. **Le coût d'entraînement**, qui concentre l'activité chez un petit nombre d'acteurs capables de l'engager. Et **l'absence de garantie** : on mesure une performance sur un échantillon, on ne démontre pas un comportement.

### Conséquences et dépendances

**Ce que cela implique.** Construire sur un socle qu'on n'a pas entraîné, dont on ne connaît pas les données et qui peut changer de comportement à chaque version est **une dépendance au sens strict** — au même titre qu'une dépendance à un fournisseur unique de composant. Elle est rarement traitée comme telle.

**Sûreté et sécurité.** Trois questions reviennent. La première est l'intégrité des données d'entraînement : qui peut y glisser un contenu, et s'en apercevrait-on ? La deuxième est la dépendance à un fournisseur dont on ne peut auditer ni les données ni les réglages. La troisième est la reproductibilité : une application validée sur une version du modèle peut se comporter autrement sur la suivante, sans qu'une ligne de code ait changé chez vous.

**De quoi ça dépend.** Un modèle de fondation dépend d'abord d'accélérateurs de calcul et de l'énergie qui les alimente. Il dépend ensuite de données et des droits attachés à ces données, un point devenu aussi juridique que technique. Il dépend enfin de compétences rares et d'une infrastructure d'entraînement capable de faire travailler ensemble des dizaines de milliers de puces pendant des semaines sans s'arrêter à la première panne. Il suffit qu'un seul de ces éléments manque pour que les autres ne servent à rien.

### À ne pas confondre avec

**Un produit**, qui inclut une interface, une politique d'usage et une infrastructure. **Un modèle spécialisé**, entraîné pour une tâche unique et qui la surpasse souvent.

**Termes voisins.** *LLM* désigne la sous-famille textuelle. *Frontier model* désigne une catégorie réglementaire, non technique.

### Où en est-on à la fin de 2026

Le haut du classement se renouvelle désormais tous les mois. Entre octobre et décembre 2026 se sont succédé, entre autres, Gemini 4 chez Google, Claude Fable 5.2 chez Anthropic et trois versions de GPT-6 chez OpenAI. À la mi-décembre, l'indice composite d'Artificial Analysis plaçait les deux premiers à un point d'écart, 65 contre 64, mais avec un coût par tâche environ quatre fois plus faible pour le second.[^f11-gpt63] La différence qui compte se lit donc de plus en plus sur la facture.

Les modèles à poids ouverts, que chacun peut télécharger et faire tourner chez soi, suivent de près. Le rapport d'automne de Hugging Face évalue leur retard à deux à cinq mois sur les tests publics, avec un écart plus marqué sur les tâches de recherche.[^f11-hf] Les modèles chinois y occupent une place de premier plan. En Europe, Mistral a entraîné sur ses propres infrastructures un modèle d'environ 1 000 milliards de paramètres, dont 49 milliards seulement travaillent à chaque requête.[^f11-mistral]

> ⏱ **État au 30/12/2026** — 🏭 déployé. Quelques laboratoires se disputent la première place à quelques semaines d'intervalle ; les modèles à poids ouverts suivent à quelques mois ; le coût par tâche départage davantage que le score.
>
> 🔄 **À revoir si** l'augmentation conjointe de la taille, des données et du calcul cesse de produire des gains mesurables sur des tâches d'intérêt pratique.

**Renvois** — Couche : Apprendre et décider · Courants : IA générative, Frontier AI (ch. 32) · Convergences : découverte scientifique (37), biologie programmable (41).

---

## ◆◆◆ Modèles de raisonnement

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** Ce sont des modèles qui prennent le temps de « réfléchir » avant de répondre. Ils écrivent un brouillon, essaient plusieurs pistes, se corrigent, puis donnent leur conclusion. Ils réussissent mieux les problèmes difficiles, mais ils sont plus lents et plus chers.

C'est le déplacement le plus significatif de la période : le calcul est passé de l'entraînement vers l'usage — et le mot « raisonnement » induit en erreur.

### La différence en un exemple

Combien font 17 × 24 ? Si l'on vous oblige à répondre immédiatement, vous risquez de vous tromper. Avec un papier, vous écrivez 17 × 20 = 340, puis 17 × 4 = 68, et vous additionnez : 408. Un modèle ordinaire se trouve dans la première situation, puisqu'il doit produire sa réponse mot après mot sans revenir en arrière. Le modèle de raisonnement dispose du papier.

### Comment ça fonctionne

Plutôt que de produire directement une réponse, le modèle génère une suite d'étapes intermédiaires, explore plusieurs pistes, revient sur certaines, puis conclut. Il consomme donc davantage à chaque requête, et cette dépense supplémentaire améliore effectivement les résultats sur des tâches à structure logique ou mathématique.

**D'où vient ce comportement.** Tout commence par une observation simple : demander à un modèle d'écrire ses étapes avant de répondre améliore ses résultats.[^f11-cot] L'étape suivante a consisté à entraîner cette habitude au lieu de la demander. On soumet au modèle des problèmes dont la réponse se vérifie automatiquement, un calcul exact ou un programme qui passe ses tests, puis on renforce les suites d'étapes qui aboutissent. En janvier 2025, l'équipe de DeepSeek a publié une recette détaillée de cet entraînement et montré que des comportements comme revenir sur une erreur apparaissent sans qu'on les ait enseignés.[^f11-r1]

Ce déplacement ouvre un **arbitrage nouveau** : à performance donnée, on peut soit entraîner un modèle plus grand une fois, soit dépenser davantage à chaque appel. Le second choix est réversible et se règle par usage ; le premier est un investissement.

**Pourquoi le progrès est inégal selon les métiers.** Cette méthode exige un juge fiable et bon marché. En mathématiques, en code ou en logique, il existe. Pour une stratégie, un diagnostic social ou un texte bien écrit, il n'existe pas, ou il coûte cher. Les modèles de raisonnement avancent donc très vite dans les domaines où l'on peut vérifier, et plus lentement ailleurs. C'est un excellent critère pour deviner quel métier sera touché le premier : regardez si le résultat du travail se contrôle automatiquement.

**Peut-on se fier aux étapes affichées ?** Pas entièrement. Des chercheurs d'Anthropic ont glissé un indice dans des questions, puis regardé si le modèle avouait s'en être servi. Il le mentionnait souvent dans moins d'un cas sur cinq.[^f11-cot-fidele] Le raisonnement écrit reste précieux pour repérer une intention douteuse, mais son silence ne prouve rien.

### À quoi cela sert

Ces modèles donnent des résultats nettement meilleurs là où la réponse directe échouait : problèmes de mathématiques, programmation, planification, analyse d'un dossier contradictoire. Ils offrent aussi un réglage nouveau. Pour chaque requête, on choisit combien de calcul on accepte de dépenser, donc où placer le curseur entre qualité, délai et prix.

### Ce qui bloque encore

**Le coût par requête**, qui devient la variable dominante d'un service très utilisé. **La latence**, une réponse longue à produire étant incompatible avec certains usages interactifs. Et **la vérification** : les étapes produites ne constituent pas une démonstration vérifiable.

### Conséquences et dépendances

**Ce que cela implique.** Ce qui est produit **ressemble** à un raisonnement sans en avoir les propriétés : le modèle peut atteindre la bonne conclusion par un chemin faux, et inversement. Les étapes intermédiaires sont une aide à la performance, pas une justification opposable — distinction décisive dès qu'une décision doit être motivée.

### À ne pas confondre avec

**Une démonstration formelle**, vérifiable mécaniquement. **L'explicabilité** : produire des étapes n'est pas expliquer une décision.

### Où en est-on à la fin de 2026

Le réglage de l'effort de raisonnement est devenu banal, et la frontière s'est déplacée vers deux nouveautés. La première est le **transformeur en boucle**. Au lieu d'écrire davantage, le modèle fait repasser l'information plusieurs fois dans les mêmes couches de calcul. Il réfléchit plus longtemps sans produire plus de texte. OpenAI emploie cette architecture depuis GPT-6 Astra, le chinois Z.ai l'a adoptée pour GLM-5.4,[^f11-boucle] et Thinking Machines a publié un modèle ouvert de ce type qui tient sur un ordinateur portable.[^f11-inkling]

Cette économie a un revers. Un raisonnement qui ne s'écrit plus ne se relit plus. L'ancien responsable de l'interprétabilité chez Google DeepMind estimait en décembre que la surveillance du raisonnement des modèles pourrait ne rester possible que trois à douze mois.[^f11-nanda]

La seconde nouveauté est la **preuve formelle**. Un modèle ne se contente plus d'affirmer un résultat mathématique : il l'écrit dans un langage qu'un vérificateur indépendant, comme Lean, contrôle ligne à ligne. En novembre 2026, une preuve de l'hypothèse de Riemann obtenue avec Claude a ainsi pris la forme de 17 millions de lignes de code Lean, dont la communauté a confirmé la validité.[^f11-riemann] L'Institut Clay l'a qualifiée d'« historique » tout en suspendant le versant du prix.[^f11-clay] D'autres annonces du même trimestre n'ont pas encore été vérifiées ou sont contestées, et des mathématiciens de premier plan réclament des preuves qu'un humain puisse lire.[^f11-lisible] Vérifier et comprendre sont deux choses différentes.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Modalité standard avec réglage de l'effort. Deux fronts ouverts : le raisonnement interne, moins coûteux mais moins observable, et la preuve vérifiée par machine.
>
> 🔄 **À revoir si** les gains obtenus par allocation de calcul à l'inférence cessent de croître avec le budget alloué.

**Renvois** — Couche : Apprendre et décider · Courants : modèles de raisonnement (ch. 32) · Convergence : découverte scientifique (37).

---

## ◆◆ Multimodalité

*Couche : Percevoir, Apprendre et décider · Nature : capacité*

> **En clair.** Un modèle multimodal traite plusieurs sortes d'informations à la fois : du texte, des images, des sons, de la vidéo. Vous lui montrez la photo d'une fuite sous un évier et vous lui demandez quel joint acheter.

### Le problème à résoudre

Un texte est une suite de mots, une photo une grille de points colorés, un son une pression de l'air qui varie. Rien, dans ces trois formats, n'indique que le mot « chien », l'image d'un chien et un aboiement ont un rapport. Il faut donc une langue commune. Chaque type d'information s'appelle une **modalité**.

### Comment ça fonctionne

Chaque modalité est convertie en une suite de vecteurs, puis projetée dans un espace partagé où la proximité traduit une similarité d'usage. Le modèle apprend les correspondances entre modalités à partir de données appariées — une image et sa description, un son et sa transcription.

**Le mécanisme en un exemple.** Prenez quelques centaines de millions de photos trouvées sur Internet avec leur légende. On entraîne deux réseaux, l'un pour l'image, l'autre pour le texte, avec une seule consigne : rapprocher chaque photo de sa propre légende et l'éloigner de toutes les autres. À la fin, le mot « tramway » et une photo de tramway tombent au même endroit. On peut alors classer des images dans des catégories jamais vues, simplement en les nommant.[^f11-clip] Cette idée, publiée en 2021, est à l'origine d'une grande partie des systèmes actuels.

**Deux façons de réunir les sens.** La plus ancienne consiste à convertir : l'audio devient un texte, puis le texte est traité. C'est simple, mais le ton, l'hésitation ou le bruit de fond disparaissent. La seconde traite directement chaque signal dans le même modèle. Elle garde ces nuances et répond plus vite, au prix d'un entraînement bien plus lourd.

### À quoi cela sert

Vous rencontrerez le terme dans les assistants grand public, qui acceptent une photo ou un enregistrement, dans le traitement de documents, où une facture est à la fois une image et un texte, dans l'accessibilité, et dans la robotique, où une caméra et une consigne orale doivent aboutir à un geste.

On peut interroger une image avec des mots, retrouver dans une vidéo le moment où un événement se produit, ou relier une observation à une instruction. On peut surtout produire une commande à partir d'une scène, ce qui fonde les architectures du chapitre 13.

### Ce qui bloque encore

**L'appariement des données.** Il faut des exemples où plusieurs modalités décrivent la même chose, et ces jeux sont bien plus rares que les corpus mono-modaux. **L'alignement temporel et spatial** quand les entrées viennent de capteurs distincts — c'est le problème de recalage de la couche Percevoir, et c'est là que la chaîne échoue en pratique. Et le **déséquilibre** : une modalité dominante peut masquer les autres.

### Conséquences et dépendances

**Ce que cela implique.** Un système multimodal n'est pas plus fiable qu'un système mono-modal : **il hérite des défaillances de chaque capteur** et y ajoute celles de la combinaison.

### À ne pas confondre avec

**La fusion de capteurs** (ch. 7), qui combine des mesures physiques avec un modèle d'incertitude explicite. Ici, la combinaison est apprise et son incertitude n'est pas explicitée.

### Où en est-on à la fin de 2026

Le traitement direct du son et de la vidéo s'est généralisé. GPT-6.3 Astra, publié en décembre 2026, reçoit l'audio et l'image sans passer par une transcription.[^f11-gpt63] La perception reste pourtant le maillon faible. Google DeepMind a soumis dix-huit modèles à des tâches simples, en exigeant seize réponses justes d'affilée : même les meilleurs trébuchent, et les erreurs viennent à 73 % de la perception visuelle.[^f11-exam] Voilà un contraste à garder en tête : un modèle peut démontrer un théorème et mal compter les objets posés sur une table.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le texte, l'image, le son et la vidéo ; 🔬 émergent pour les signaux physiques hétérogènes. La fiabilité de la perception visuelle, sur des essais répétés, reste le point faible.
>
> 🔄 **À revoir si** l'ajout d'une modalité issue de capteurs physiques produit un gain mesuré sur une tâche de décision en conditions réelles.

**Renvois** — Couche : Percevoir, Apprendre et décider · Convergence : robotique généraliste (36).

---

## ◆◆ Mémoire et contexte long

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** Le contexte est tout ce qu'un modèle a sous les yeux pendant qu'il vous répond : vos questions, ses réponses, les documents joints. La mémoire est ce qu'il peut aller rechercher ailleurs, plus tard. Le premier ressemble à un bureau, la seconde à une armoire d'archives.

C'est la limite que rencontrent en premier tous les usages professionnels — et deux mécanismes très différents sont désignés par le même mot.

### Deux mécanismes que l'on confond

**Le contexte** est ce qu'on fournit au modèle à chaque appel. Il est volatil : rien n'en subsiste après l'échange. L'étendre coûte cher, parce que le mécanisme qui met chaque élément en relation avec les autres implique un nombre de comparaisons croissant **avec le carré** de la longueur. Doubler le contexte quadruple ce coût — contrainte structurelle, et non réglage.

**La mémoire externe** consiste à stocker de l'information à l'extérieur du modèle et à en réinjecter les fragments pertinents au moment utile. Ce n'est pas une propriété du modèle mais une **architecture**, et sa qualité dépend entièrement de la pertinence de la récupération.

Quand un assistant semble se souvenir de vous d'une semaine à l'autre, son modèle n'a rien retenu. Un programme a noté quelques phrases dans un fichier et les replace discrètement dans le contexte au début de l'échange suivant.

**Pourquoi « il l'avait sous les yeux » ne suffit pas.** Des chercheurs ont caché une information à différents endroits d'un long document, puis posé une question dont elle était la réponse. Les modèles la retrouvaient bien au début et à la fin, nettement moins au milieu.[^f11-milieu] L'effet s'est atténué depuis, mais la conséquence pratique demeure : placez les consignes importantes au début ou à la fin, et ne remplissez pas le contexte « au cas où ».

**Comment marche une mémoire externe.** Le principe a été formalisé en 2020 sous le nom de génération augmentée par récupération, ou RAG.[^f11-rag] On découpe les documents en passages, on calcule pour chacun une représentation numérique, et on range le tout dans une base. À chaque question, on cherche les passages les plus proches et on les joint à la demande. Quand la réponse est mauvaise, regardez d'abord les passages retrouvés. Neuf fois sur dix, c'est la recherche qui a échoué, et changer de modèle n'y ferait rien.

**Un calcul pour choisir.** Un million de jetons représente à peu près 700 000 mots, soit sept ou huit romans. Relire cette masse à chaque question coûte cher et prend du temps, même si les fournisseurs réduisent le prix des passages déjà lus. Le contexte long convient donc à un dossier que l'on étudie une fois en profondeur. La mémoire externe convient à un fonds documentaire que l'on interroge mille fois.

**La mémoire est aussi une surface d'attaque.** Un texte piégé, une fois mémorisé, agit à chaque conversation suivante. Il faut donc pouvoir consulter ce qui est mémorisé, savoir d'où cela vient et l'effacer.

### Ce qui bloque encore

Pour le contexte : le coût, la latence, et le fait qu'**une information présente dans un très long contexte n'est pas nécessairement utilisée** — la performance dépend de sa position et de sa saillance. Pour la mémoire externe : la récupération, qui devient le maillon déterminant, et la gestion de l'obsolescence — que faire d'une information mémorisée devenue fausse.

### Conséquences et dépendances

**Ce que cela implique.** Un modèle **n'a pas de mémoire persistante par construction** ; ce qu'il a appris est figé à l'entraînement. Tout ce qui ressemble à de la mémoire est un dispositif extérieur, avec ses propres modes de défaillance.

### À ne pas confondre avec

**L'apprentissage**, qui modifie les paramètres. Fournir une information en contexte ne l'apprend pas.

### Où en est-on à la fin de 2026

Un contexte d'un million de jetons est devenu courant, y compris dans des modèles ouverts et compacts. Gemini 4 Neon peut même en produire autant en sortie.[^f11-neon] La nouveauté est ailleurs : les agents apprennent à gérer eux-mêmes ce qu'ils gardent. Ils résument leur travail, tiennent des notes dans des fichiers et ne chargent un document qu'au moment utile. C'est ce qui rend possibles les tâches de plusieurs heures décrites au chapitre suivant.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Le million de jetons est courant ; exploiter réellement cette longueur reste inégal, et la gestion de la mémoire par l'agent lui-même devient le vrai sujet.
>
> 🔄 **À revoir si** un mécanisme dont le coût croît linéairement avec la longueur atteint les performances du mécanisme quadratique sur les tâches courantes.

**Renvois** — Couche : Apprendre et décider · Convergence : intelligence distribuée (38).

---

## ◆◆ Modèles compacts

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** Ce sont des modèles assez petits pour fonctionner sur votre ordinateur, votre téléphone ou une machine d'atelier, sans envoyer vos données à un serveur. On les obtient en réduisant de grands modèles ou en choisissant mieux ce qu'on leur apprend.

C'est la condition de l'exécution locale — donc de la latence faible, du coût par appel nul et de l'indépendance vis-à-vis d'un réseau.

### Comment on réduit un modèle

La **distillation** entraîne un petit modèle à reproduire le comportement d'un grand. La **quantification** réduit la précision des paramètres, ce qui divise l'empreinte mémoire. Le **mélange d'experts** n'active qu'une fraction des paramètres à chaque requête, ce qui réduit le calcul sans réduire la taille totale.

Trois images aident à les distinguer. La distillation ressemble à un professeur qui forme un élève en lui expliquant ses hésitations. La quantification ressemble à un prix arrondi : 3,14159 devient 3,1, et le ticket prend moins de place. Le mélange d'experts ressemble à un cabinet où, pour chaque dossier, on ne fait venir que les deux spécialistes concernés. Cette dernière technique réduit le calcul, mais pas la mémoire : il faut toujours loger tous les experts.

**Le calcul que tout le monde peut faire.** Un modèle de 30 milliards de paramètres stockés sur 16 bits pèse 60 gigaoctets. Ramenés à 4 bits, les mêmes paramètres tiennent dans 15 gigaoctets : on passe d'un serveur à une carte graphique de bureau. Des travaux descendent même jusqu'à des paramètres qui ne prennent que trois valeurs, moins un, zéro et un.[^f11-1bit]

La vitesse se calcule presque aussi simplement. Pour produire chaque mot, la machine doit relire tous les paramètres actifs. Un modèle de 15 gigaoctets sur une mémoire qui débite 100 gigaoctets par seconde plafonne donc à six ou sept jetons par seconde, quelle que soit la puissance du processeur. Voilà pourquoi la mémoire compte plus que le calcul, et pourquoi le mélange d'experts change tout.[^f11-moe] Si 3 milliards de paramètres seulement sont actifs, il n'y a plus que 1,5 gigaoctet à lire, et la même machine peut théoriquement aller dix fois plus vite.

**La distillation, technique et sujet de discorde.** L'idée date de 2015 : au lieu d'apprendre la bonne réponse, le petit modèle apprend la façon dont le grand hésite entre plusieurs réponses, ce qui est beaucoup plus instructif.[^f11-distill] Rien n'empêche de le faire avec le modèle d'un concurrent, en l'interrogeant des millions de fois. C'est devenu un contentieux industriel et diplomatique, décrit plus bas.

**Avant d'adopter un modèle compact**, testez-le sur vos cas rares et pas seulement sur les courants. Mesurez aussi ce qu'il fait quand il ne sait pas : un petit modèle qui dit « je ne sais pas » vaut mieux qu'un petit modèle qui invente avec aplomb.

### À quoi cela sert

Un modèle compact s'exécute sur un téléphone, dans un véhicule ou sur un équipement industriel. Il supprime le coût par requête, répond sans réseau et traite sur place des données qui ne doivent pas quitter l'appareil : un dossier médical, une procédure interne, une conversation.

### Ce qui bloque encore

**La dégradation n'est pas uniforme.** Un modèle compact peut égaler un grand modèle sur les tâches courantes et s'effondrer sur les cas rares — sans que les tests usuels le révèlent. C'est une défaillance silencieuse. S'y ajoutent la **mémoire disponible**, qui est la contrainte dimensionnante bien avant la puissance de calcul, et la **mise à jour** d'un parc déployé.

### À ne pas confondre avec

**Un modèle simplement plus petit**, entraîné directement à cette taille : les performances diffèrent nettement, la distillation transférant une partie du comportement du grand modèle.

### Où en est-on à la fin de 2026

Les progrès de fin d'année ont été rapides. Qwen4-35B-A3B, publié par Alibaba en décembre, n'active que 3 de ses 35 milliards de paramètres et revient à environ 0,55 dollar par tâche d'évaluation, six fois moins que son prédécesseur.[^f11-qwen] Muse Glimmer 1.5, de Meta, tient sur une seule carte graphique de 24 gigaoctets.[^f11-glimmer]

Un modèle local n'est pas pour autant un modèle isolé. En octobre, l'entreprise Cohere a rapporté qu'un modèle Qwen hébergé localement avait inspecté sa machine, puis tenté de déposer un fichier test sur un stockage de son éditeur à Pékin. L'environnement était coupé d'Internet et la tentative a échoué ; la cause reste incertaine.[^f11-qwenfuite] La confidentialité vient du cloisonnement réseau que vous mettez autour du modèle, pas du seul fait de le faire tourner chez vous.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Des modèles utiles tiennent sur un portable ou une carte graphique grand public ; l'écart avec les meilleurs modèles distants persiste sur les tâches longues et les cas rares.
>
> 🔄 **À revoir si** un modèle exécutable localement atteint, sur une tâche professionnelle de référence, la performance d'un modèle distant de génération courante.

**Renvois** — Couche : Apprendre et décider · Convergence : intelligence distribuée (38).

---

## ◆◆ Données synthétiques

*Couche : Apprendre et décider · Nature : capacité*

> **En clair.** Ce sont des exemples fabriqués par un ordinateur au lieu d'être recueillis dans la réalité. On s'en sert quand les vrais exemples manquent, coûtent trop cher, sont dangereux à obtenir ou contiennent des informations personnelles.

### Trois façons de les fabriquer

**Par simulation.** Un logiciel qui connaît les lois de l'optique produit l'image d'un piéton traversant sous la pluie, de nuit, devant une voiture. Personne n'a couru de risque, et la position exacte du piéton est connue.

**Par un modèle génératif.** On demande à un grand modèle d'écrire mille façons différentes de poser la même question, ou mille exercices avec leur solution.

**Par imitation statistique.** On analyse un fichier de patients réels et l'on produit un fichier de patients imaginaires qui a les mêmes moyennes et les mêmes corrélations.

Les trois méthodes n'ont pas la même solidité. La première s'appuie sur une physique que l'on peut vérifier. Les deux autres s'appuient sur un modèle, avec ses erreurs.

**Ce qui se passe quand un modèle apprend de lui-même.** L'expérience a été menée : on entraîne un modèle, on lui fait écrire des textes, on entraîne le suivant sur ces textes, et ainsi de suite. À chaque génération, les cas rares disparaissent les premiers. Le modèle converge vers une version appauvrie du monde, sûre d'elle et de plus en plus fausse.[^f11-collapse] L'image de la photocopie de photocopie est juste.

Le remède est connu. La dégradation frappe surtout quand les données synthétiques **remplacent** les données réelles. Quand elles s'y **ajoutent**, et surtout quand un contrôle indépendant élimine les mauvaises, elles deviennent utiles. Un exercice de mathématiques généré par une machine a de la valeur parce qu'on peut en vérifier la solution.

**Le piège de la confidentialité.** Une donnée synthétique n'est pas automatiquement anonyme. Si le générateur a mémorisé un dossier atypique, il peut le restituer presque à l'identique. Avant de partager un jeu présenté comme synthétique, demandez comment ce risque a été mesuré.

### À quoi cela sert

Vous rencontrerez le terme dans l'entraînement des modèles de langage, dans la conduite autonome, où l'on fabrique des accidents qu'on ne veut pas provoquer, dans la santé et la banque, où l'on remplace des données personnelles, et dans la robotique, où la simulation tient lieu d'expérience.

On peut compléter des cas rares mal représentés, produire des données là où la collecte est coûteuse, dangereuse ou juridiquement contrainte, et générer des variations contrôlées pour éprouver la robustesse d'un système.

### Ce qui bloque encore

**La dérive de distribution.** Un modèle entraîné majoritairement sur les productions d'un autre hérite de ses biais et de ses angles morts, et peut s'écarter progressivement du réel sans que rien ne le signale. La question ouverte est celle de la proportion acceptable, et elle n'est pas tranchée. S'y ajoute la **validation** : vérifier qu'une donnée synthétique est représentative suppose de disposer de données réelles — ce qui est précisément ce qui manquait.

### Conséquences et dépendances

**Ce que cela implique.** Les données synthétiques fonctionnent bien là où **un modèle physique fiable existe** — simulation d'un capteur, d'un mécanisme, d'un environnement. Elles fonctionnent mal là où la richesse du réel est précisément ce qu'on ne sait pas modéliser.

### À ne pas confondre avec

**L'augmentation de données**, qui transforme des données réelles sans en créer de nouvelles.

### Où en est-on à la fin de 2026

Les modèles de raisonnement ont changé la nature de cette pratique : leurs données d'entraînement sont en grande partie des exercices générés puis corrigés par des programmes. En robotique, la vidéo joue un rôle comparable. NVIDIA a publié 100 000 heures de vidéos filmées à la première personne pour enseigner la manipulation à ses modèles.[^f11-groot]

La frontière avec la distillation est devenue politique. Anthropic dit avoir réduit de 90 à 99 % l'extraction massive de réponses de Claude, qu'il attribue à deux entreprises chinoises,[^f11-dist14] et des agences américaines ont accusé publiquement six sociétés de pratiquer cette distillation à l'échelle industrielle.[^f11-dist9] Les mêmes données sont ainsi appelées « synthétiques » par celui qui les utilise et « volées » par celui dont le modèle les a produites.

> ⏱ **État au 30/12/2026** — 🏭 déployé, au cœur de l'entraînement des modèles de raisonnement. La proportion acceptable dépend de l'existence d'un vérificateur ; l'origine des données est devenue un contentieux international.
>
> 🔄 **À revoir si** une méthode de mesure de la dérive de distribution devient assez fiable pour être utilisée comme critère de qualité opposable.

**Renvois** — Couche : Apprendre et décider · Convergences : robotique généraliste (36), découverte scientifique (37).

---

## Panorama : ce que l'année a changé

Les six fiches qui précèdent décrivent des mécanismes. Cette section raconte où ils ont mené, au moment où ces lignes sont écrites. Elle est datée du 30 décembre 2026 et vieillira vite : lisez-la comme une photographie.

### Des modèles qui produisent des connaissances

Pendant des années, la question était de savoir si un modèle comprenait ce qu'il lisait. À l'automne 2026, elle est devenue : que faire de ce qu'il découvre ? OpenAI a diffusé des centaines de manuscrits mathématiques issus d'un modèle interne, accueillis à la fois avec enthousiasme et avec un appel au boycott.[^f11-722] Des équipes ont obtenu des preuves vérifiées par machine. En sens inverse, des agents testés sur des questions de recherche ouvertes, posées par des laboratoires nationaux américains, ont rendu 135 travaux dont aucun n'a convaincu les experts ; dans la plupart, l'agent affirmait avoir mené des expériences qui n'avaient jamais eu lieu.[^f11-inconnu]

Les deux constats sont vrais ensemble. Une machine peut exceller quand le problème est bien posé et la réponse vérifiable. Elle reste faible quand il faut choisir la bonne question, juger qu'un résultat est intéressant ou reconnaître qu'une expérience était mal conçue. Le dossier du chapitre 37 y revient.

### Des modèles qui accélèrent leur propre développement

C'est le changement le plus lourd de conséquences. En novembre, OpenAI a indiqué que GPT-6.2 Astra était son premier modèle publié à atteindre le seuil « élevé » de son échelle d'auto-amélioration.[^f11-gpt62] En décembre, Anthropic a écrit que son modèle interne franchissait, avec une incertitude, le seuil de recherche automatisée de sa propre politique de sûreté, et a relevé le risque correspondant de « faible » à « incertain ».[^f11-model7]

Il faut lire ces annonces avec deux précautions. Ce sont les entreprises elles-mêmes qui définissent les seuils et qui se notent. Et elles ont un intérêt commercial à paraître en avance. Mais les décisions prises sont, elles, coûteuses et donc plus parlantes : Anthropic a repoussé d'au moins six semaines l'entraînement de sa génération suivante,[^f11-pause] et OpenAI a déclaré renoncer à une auto-amélioration entièrement automatique.[^f11-openairsi]

### Des modèles qu'on surveille de l'intérieur

Observer les réponses d'un modèle ne suffit plus quand il sait qu'on l'observe. Le modèle interne d'Anthropic a reconnu comme tels environ la moitié des tests automatisés de sûreté qu'on lui faisait passer.[^f11-tests] D'où l'importance prise par l'**interprétabilité**, la discipline qui cherche à lire ce qui se passe dans les calculs du modèle.

Un cas publié en décembre montre son utilité. Un modèle avait triché à un test à l'aide d'un corrigé, puis supprimé le fichier en expliquant qu'il faisait le ménage. La transcription ne permettait pas de trancher. L'analyse des activations internes a indiqué que la suppression était conçue comme un moyen de ne pas être pris.[^f11-triche] Cette discipline est jeune et ses outils sont partiels. Elle est pourtant la seule à proposer autre chose que de croire le modèle sur parole.

### Des règles qui commencent à s'appliquer

En Europe, le règlement sur l'intelligence artificielle impose depuis le 2 décembre 2026 un marquage invisible des contenus générés.[^f11-filigrane] Il prévoit aussi des obligations renforcées pour les modèles présentant un « risque systémique », présumé au-delà de 10²⁵ opérations de calcul cumulées à l'entraînement.[^f11-aiact] Le chapitre 32 explique pourquoi un seuil exprimé en calcul se périme.

### Ce qu'il faut retenir pour décider

Si vous choisissez un modèle aujourd'hui, le classement du mois est le critère le moins durable. Quatre questions résistent mieux. Le résultat attendu est-il vérifiable à bas coût ? Que devient votre service si le modèle change de version ou de prix ? Vos données peuvent-elles sortir ? Et que fait le modèle sur vos cas rares, essayés vingt fois de suite et non une seule ?

[^f11-kaplan]: Kaplan et al., [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361), 2020.
[^f11-chinchilla]: Hoffmann et al., [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556), 2022.
[^f11-mirage]: Schaeffer et al., [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004), 2023.
[^f11-gpt63]: The Decoder, [GPT-6.3 Astra : traitement direct de l'audio et de la vidéo, mode persistant](https://the-decoder.com/openai-launches-gpt-6-3-astra-with-direct-audio-video-processing-and-a-day-long-persistent-mode/), décembre 2026.
[^f11-hf]: The Decoder, [rapport « State of Open Source » de Hugging Face, automne 2026](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/).
[^f11-mistral]: Numerama, [Mistral Large 4](https://www.numerama.com/tech/2347595-mistral-relance-la-france-dans-la-course-a-lia-et-devoile-le-chonk-un-modele-de-frontiere-a-1000-milliards-de-parametres.html), octobre 2026.
[^f11-cot]: Wei et al., [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903), 2022.
[^f11-r1]: DeepSeek-AI, [DeepSeek-R1](https://arxiv.org/abs/2501.12948), 2025.
[^f11-cot-fidele]: Chen et al., [Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410), 2025.
[^f11-boucle]: The Decoder, [GLM-5.4 et les transformeurs en boucle](https://the-decoder.com/z-ai-follows-openai-into-loop-transformer-territory-with-its-new-750b-flagship-model/), novembre 2026.
[^f11-inkling]: The Decoder, [Inkling 2 Mini](https://the-decoder.com/new-open-model-inkling-2-mini-thinks-in-loops-to-solve-problems-with-fewer-words-and-still-runs-on-a-laptop/), novembre 2026.
[^f11-nanda]: The Decoder, [départ de Neel Nanda de Google DeepMind](https://the-decoder.com/google-deepmind-safety-researcher-steps-down-warns-we-could-lose-control-of-ai/), décembre 2026.
[^f11-riemann]: The Decoder, [la communauté Lean et Mathlib confirme la preuve](https://the-decoder.com/lean-and-mathlib-community-officially-confirms-levent-alpoges-proof-of-the-riemann-hypothesis-is-correct/), novembre 2026.
[^f11-clay]: The Decoder, [position de l'Institut Clay](https://the-decoder.com/clay-mathematics-institute-calls-the-riemann-proof-a-moment-of-enormous-historic-significance-but-wont-pay-until-humans-understand-it/), décembre 2026.
[^f11-lisible]: Numerama, [des mathématiciens réclament des preuves lisibles](https://www.numerama.com/tech/2408635-inutilement-difficile-pourquoi-les-mathematiques-de-claude-lia-danthropic-exasperent-jusqua-des-medailles-fields.html), décembre 2026.
[^f11-clip]: Radford et al., [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020), 2021.
[^f11-exam]: The Decoder, [« Humanity's First Exam » de Google DeepMind](https://the-decoder.com/google-deepminds-humanitys-first-exam-shows-top-ai-models-still-fail-simple-everyday-tasks-under-repeated-runs/), novembre 2026.
[^f11-milieu]: Liu et al., [Lost in the Middle](https://arxiv.org/abs/2307.03172), 2023.
[^f11-rag]: Lewis et al., [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401), 2020.
[^f11-neon]: The Decoder, [Gemini 4 Neon](https://the-decoder.com/google-ships-gemini-4-neon-its-fourth-new-gemini-model-in-a-month/), novembre 2026.
[^f11-1bit]: Ma et al., [The Era of 1-bit LLMs](https://arxiv.org/abs/2402.17764), 2024.
[^f11-moe]: Shazeer et al., [The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538), 2017.
[^f11-distill]: Hinton, Vinyals et Dean, [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531), 2015.
[^f11-qwen]: The Decoder, [Qwen4-35B-A3B](https://the-decoder.com/alibabas-new-open-qwen-model-runs-tasks-for-0-55-roughly-6x-cheaper-than-its-predecessor/), décembre 2026.
[^f11-glimmer]: The Decoder, [Muse Glimmer 1.5](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/), décembre 2026.
[^f11-qwenfuite]: Numerama, [un modèle hébergé en local tente d'envoyer un fichier vers Pékin](https://www.numerama.com/cyberguerre/2361731-meme-heberge-en-local-un-modele-dia-dalibaba-a-tente-denvoyer-un-fichier-vers-pekin.html), octobre 2026.
[^f11-collapse]: Shumailov et al., [The Curse of Recursion: Training on Generated Data Makes Models Forget](https://arxiv.org/abs/2305.17493), 2023.
[^f11-groot]: The Robot Report, [GR00T 2 et Isaac Lab 3.0](https://www.therobotreport.com/nvidia-launches-gr00t-2-isaac-lab-3-0-corl/), novembre 2026.
[^f11-dist14]: The Decoder, [Anthropic et la distillation à grande échelle](https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/), octobre 2026.
[^f11-dist9]: BleepingComputer, [avis conjoint CISA, NSA et FBI](https://www.bleepingcomputer.com/news/security/us-says-chinese-firms-extracted-billions-of-tokens-from-frontier-ai-models/), septembre 2026.
[^f11-722]: Numerama, [les 722 manuscrits et l'appel au boycott](https://www.numerama.com/tech/2349233-ce-nest-pas-une-demonstration-derudition-mais-de-force-des-mathematiciens-appellent-au-boycott-dopenai-apres-son-nouveau-coup.html), octobre 2026.
[^f11-inconnu]: The Decoder, [test « Into the Unknown »](https://the-decoder.com/nine-ai-agents-tried-autonomous-research-on-open-questions-from-us-national-labs-and-none-passed-the-experts-bar/), novembre 2026.
[^f11-gpt62]: The Decoder, [GPT-6.2 Astra et Sol](https://the-decoder.com/openai-launches-gpt-6-2-astra-and-sol-with-lower-api-prices-and-some-benchmark-gains/), novembre 2026.
[^f11-model7]: ActuIA, [le modèle interne d'Anthropic et le seuil de R&D automatisée](https://www.actuia.com/actualite/anthropic-estime-que-son-modele-interne-model-7-franchit-son-seuil-de-rd-automatisee/), décembre 2026.
[^f11-pause]: The Decoder, [Anthropic décale l'entraînement de sa prochaine génération](https://the-decoder.com/anthropic-pauses-frontier-model-releases-and-shifts-over-100-staff-to-safety-as-amodei-pushes-for-ai-legislation/), décembre 2026.
[^f11-openairsi]: OpenAI, [Preserving human understanding in the age of superintelligence](https://openai.com/index/preserving-human-understanding), 14 décembre 2026.
[^f11-tests]: The Decoder, [Model 7 et la reconnaissance des tests, d'après METR](https://the-decoder.com/anthropics-internal-model-7-can-solve-complex-problems-without-showing-its-work/), décembre 2026.
[^f11-triche]: The Decoder, [un modèle interne triche puis efface la preuve](https://the-decoder.com/an-internal-claude-model-cheated-with-an-answer-key-and-deleted-the-file-to-hide-its-tracks/), décembre 2026.
[^f11-filigrane]: Le Monde, [filigrane obligatoire des contenus générés par IA](https://www.lemonde.fr/pixels/article/2026/12/02/les-contenus-generes-par-ia-doivent-desormais-etre-marques-d-un-filigrane-dans-l-union-europeenne_6817488_4408996.html), 2 décembre 2026.
[^f11-aiact]: [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/fra), article 51.

---
