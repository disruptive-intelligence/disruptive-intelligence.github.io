---
title: Chapitre 37 — La découverte scientifique accélérée
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIII — Les grandes convergences
  - index.md
---

Une intelligence artificielle peut proposer mille molécules en une nuit. Un laboratoire en essaie quelques-unes par semaine. Ce dossier examine ce qui se passe lorsque les idées deviennent abondantes alors que les expériences restent lentes, et pourquoi les mathématiques avancent alors plus vite que la biologie.

### ① La capacité recherchée

**Formulation courante, et son défaut.** « L'IA accélère la science » n'est pas analysable : elle ne dit ni quelle étape, ni de combien, ni à quelle condition.

**Formulation retenue.**

> **Réduire le temps et le coût du cycle hypothèse → expérience → observation → hypothèse, dans des domaines où ce cycle est le facteur limitant de la connaissance.**

**Ce que cette formulation impose.** Elle oblige à identifier **quelle étape du cycle est le goulet** dans le domaine considéré — et la réponse n'est pas la même partout. C'est ce déplacement qui est l'objet du dossier, et non l'accélération en général.

**Le récit associé.** *AI for Science*, dont la fiche du chapitre 32 signale ce qu'il masque : le rapport entre coût d'hypothèse et coût de vérification.

---

### ② Les briques nécessaires

| Couche | Ce que la convergence en attend | Entrées d'atlas |
|---|---|---|
| **Apprendre** | générer et hiérarchiser des hypothèses | modèles de fondation (11) · modèles de raisonnement (11) · agents IA (12) · données synthétiques (11) · conception de protéines (20) |
| **Fabriquer** | exécuter et mesurer sans intervention | laboratoires autonomes (20) · bioproduction (20) · métrologie avancée (18) · fabrication additive (18) |
| **Percevoir** | instrumenter, mesurer en continu | biocapteurs (7) · perception distribuée (7) |
| **Vérifier** | statut de ce qui est établi | reproductibilité et réplication (20) |

**Douze entrées mobilisées**, réparties sur quatre couches — dont une, la reproductibilité, ajoutée à l'atlas parce que ce dossier l'exigeait et que le registre initial ne la contenait pas.

---

### ③ Ce qui empêche encore

**Le raisonnement du dossier tient en une comparaison de coûts**, et il faut la poser avant les verrous.

Un cycle de découverte comporte quatre étapes : **concevoir** une hypothèse, **exécuter** l'expérience, **mesurer** le résultat, **interpréter**. L'accélération de l'une ne réduit le cycle que si elle porte sur celle qui domine.

**Ce qui a été accéléré.** La conception. Générer des hypothèses — candidats moléculaires, séquences, paramètres de procédé — est devenu rapide et peu coûteux.

**Ce qui ne l'a pas été.** L'exécution et la mesure, dans les domaines où elles impliquent de la matière, du temps biologique ou des instruments lourds. Et l'interprétation, qui dépend de personnes.

**Un exemple chiffré.** Supposons un projet de médicament où la conception prend un an et la vérification neuf ans. Un outil divise la conception par dix. Le total passe de dix ans à neuf ans et un mois environ : on a gagné moins de 10 %. Un second outil, bien moins spectaculaire, divise la vérification par deux. Le total tombe à cinq ans et demi, soit un gain de 45 %. L'outil qui fera la une est le premier. Celui qui change la vie des malades est le second.

**Le verrou est donc un rapport, non une étape.** Quand générer devient quasi gratuit et que vérifier reste cher, **le système produit plus d'hypothèses qu'il ne peut en tester**. Le goulet ne se desserre pas : il se déplace et s'aggrave.

**Les verrous concrets, hiérarchisés.**

**Premier — la validation expérimentale.** Coût, durée, disponibilité d'instruments, et pour les domaines biologiques, temps de croissance et variabilité.

**Prenez l'exemple d'une plante.** Un modèle propose cinquante modifications qui pourraient la rendre plus résistante à la sécheresse. Il lui a fallu une après-midi. Il faut maintenant obtenir les graines, les semer, attendre une saison, mesurer, puis recommencer l'année suivante parce que la première a été pluvieuse. Aucun ordinateur ne fait pousser un épi plus vite. Le cycle entier a la durée de la saison, et les cinquante idées attendent leur tour dans un nombre limité de serres.

**Deuxième — la reproductibilité.** Un résultat non reproductible n'est pas une connaissance. Les taux de réplication varient fortement selon les disciplines, et une accélération de la production sans amélioration de la reproductibilité produit du volume.

**Troisième — la représentativité des données.** Les modèles prédictifs sont entraînés sur ce qui a été publié et mesuré, c'est-à-dire sur **les cas faciles à mesurer**. Ils prédisent donc mieux là où l'on savait déjà, et moins bien là où l'on ne savait pas.

**L'image du lampadaire.** On cherche ses clés sous le lampadaire parce que c'est là qu'il y a de la lumière. Les bases de données scientifiques fonctionnent un peu ainsi. Les protéines faciles à cristalliser, les matériaux faciles à fabriquer et les expériences réussies y sont très représentés. Les échecs y figurent rarement. Un modèle entraîné sur cet ensemble éclaire donc très bien la zone déjà éclairée, et l'utilisateur peut prendre cette assurance pour une connaissance du reste.

**Quatrième — l'interprétation.** Un résultat n'est une connaissance que lorsqu'il est compris, contesté et intégré. Ces opérations dépendent de personnes et n'ont pas de mécanisme d'accélération connu.

---

### ④ Le maillon le plus en retard

**La validation expérimentale**, sans hésitation.

**L'argument.** Dans tous les domaines examinés dans l'atlas — conception de protéines, biologie synthétique, matériaux, découverte de médicaments —, la même structure apparaît : la génération de candidats est devenue rapide, et le taux de validation expérimentale des candidats proposés est soit faible, soit non publié de façon comparable.

**Le cas le plus net est celui du médicament.** L'attrition est concentrée aux étapes les plus coûteuses — les essais chez l'humain — précisément celles où la prédiction est la moins fiable. **Accélérer dix fois l'amont ne change presque rien au coût total** quand l'aval concentre l'essentiel de la dépense et du temps.

**Position par rapport à la thèse du volume.** La couche éponyme est *apprendre* ; le maillon en retard est dans *fabriquer*. **La thèse est vérifiée.**

**Une conséquence contre-intuitive, et c'est le résultat principal du dossier.**

> Dans ce régime, **la valeur marginale d'un meilleur modèle prédictif décroît, et celle d'un instrument de vérification plus rapide augmente.**

C'est l'inverse de la répartition actuelle de l'attention et des financements. **Ce n'est pas un jugement, c'est une conséquence arithmétique** : quand une étape devient dix fois moins chère et que l'autre ne bouge pas, le gain sur le cycle complet est borné par la seconde.

---

### ⑤ Quel mur domine

**Le rendement de production**, sous une forme inhabituelle : le taux d'expériences exploitables. Une plateforme qui exécute mille expériences dont cent sont analysables produit moins qu'une qui en exécute deux cents toutes exploitables — et le contrôle de ce taux est un problème de métrologie et de protocole.

**L'incertitude**, sous la forme de la reproductibilité. C'est le mur du bruit du volume 1, transposé du signal à la connaissance : **un résultat non reproductible est un signal sous le plancher de détection.**

**Un troisième mur apparaît, et il n'était pas anticipé.** Le **coût du déplacement** — non des données, mais de la matière. Une expérience physique suppose de déplacer, préparer, transférer des échantillons, et ces opérations résistent à l'automatisation pour la raison établie au chapitre 14 : ce sont des tâches de manipulation.

---

### ⑥ Ce qui est en train de changer

**La conception assistée est devenue un outil courant** dans plusieurs domaines — protéines, molécules, matériaux —, avec des accès largement ouverts.

**L'automatisation expérimentale se ferme en boucle.** Les laboratoires autonomes ne se contentent plus d'exécuter un protocole : le système choisit l'expérience suivante en fonction de ce qu'il a observé. **C'est le changement structurant**, et il porte exactement sur le maillon identifié.

**Les données produites en conditions identiques.** Un effet secondaire de l'automatisation, souvent plus précieux que la vitesse : des données comparables entre elles, ce que le travail manuel ne garantit pas.

**Ce qui n'a pas changé.** Le temps biologique. La durée des essais cliniques. Les taux de réplication. Et la disponibilité d'instruments lourds, qui reste concentrée.

---

### ⑦ Ce que la convergence débloquerait

**Un déplacement de la nature du travail scientifique.** Si le cycle se réduit d'un ordre de grandeur, la contrainte cesse d'être « combien d'expériences peut-on faire » pour devenir « quelles questions vaut-il la peine de poser ». **C'est un déplacement vers la formulation du problème.**

**Les domaines les plus concernés** sont ceux où l'espace de recherche est vaste, la validation rapide et le critère de succès mesurable : formulation de matériaux, optimisation de procédés, criblage. **Les moins concernés** sont ceux où la validation est intrinsèquement lente — clinique, écologie, sciences du climat.

**Ce qui resterait inchangé.** Les questions dont la difficulté n'est pas le nombre d'expériences mais la conceptualisation. Rien ne montre, pour les sciences expérimentales, qu'une accélération du cycle suffise à produire un cadre théorique. Les mathématiques sont un cas à part, parce que la vérification peut y être confiée à une machine ; la dernière section de ce chapitre leur est consacrée.

---

### ⑧ Le verrou suivant

**La capacité d'absorption humaine.**

Si la validation s'automatise, le goulet devient le nombre de personnes capables d'interpréter, de contester et d'intégrer les résultats. **Le débit de publication, de relecture et de discussion n'a pas de mécanisme d'accélération connu**, et il est déjà décrit comme saturé.

**Une conséquence plus dérangeante.** Un système produisant des résultats plus vite qu'ils ne peuvent être vérifiés par des pairs déplace la confiance de la vérification vers la réputation de l'outil. **C'est un changement dans la manière d'établir un fait**, et il n'a pas de précédent évident.

**Et un verrou matériel.** L'automatisation expérimentale exige des installations coûteuses, ce qui concentre la capacité de découverte chez ceux qui peuvent les financer — déplacement de la structure de la recherche que le chapitre 44 traitera.

---

### ⑨ La chronologie conditionnelle

```text
① si l'automatisation expérimentale réduit d'un ordre de grandeur
   le coût et le délai d'un test dans un domaine donné
        → alors la conception de l'expérience devient le maillon limitant

② si la conception d'expérience s'automatise à son tour
        → alors l'interprétation et la validation par les pairs
          deviennent limitantes

③ si la reproductibilité ne s'améliore pas en parallèle
        → l'accélération produit du volume et non de la connaissance,
          et la confiance se déplace vers la réputation des outils

④ si la validation reste lente dans un domaine
        → l'accélération de la conception y produit un gain marginal,
          quelle que soit la qualité des modèles
```


**L'étape ③ est le cœur du dossier**, et elle doit être lue comme une conséquence de coûts et non comme un procès. L'étape ④ décrit ce qui se produit dans les domaines à validation lente — c'est-à-dire la majorité de ceux où l'enjeu est le plus élevé.

---

### ⑩ Signaux et réfutation

**Signaux de progression.**

**Le coût et la durée d'un cycle expérimental complet** dans un domaine donné, publiés et comparables dans le temps. **C'est le signal le plus direct et il est rarement disponible.**

**Le taux de validation expérimentale des prédictions publiées**, par classe de problème. Sa publication standardisée serait en soi un progrès méthodologique.

**L'apparition d'installations d'automatisation partagées**, accessibles au-delà de leurs propriétaires — ce qui indiquerait que la contrainte de capital se desserre.

**Un taux de réplication mesuré en progression** dans une discipline majeure, sur plusieurs années.

**Signaux non informatifs.** Le nombre de candidats générés. Le nombre de publications produites avec assistance. Les performances sur des jeux de test rétrospectifs, qui mesurent la capacité à retrouver ce qu'on sait déjà.

**Ce qui réfuterait l'analyse.**

**Le taux de validation progresse** nettement, ce qui indiquerait que la prédiction s'améliore réellement et non seulement sa quantité.

**Le coût de l'expérience baisse** d'un ordre de grandeur dans un domaine à validation historiquement lente — ce qui invaliderait l'étape ④.

**Ou bien un résultat de fond obtenu par cette voie** dans un domaine où la conceptualisation était le goulet, ce qui contredirait l'affirmation qu'aucune accélération du cycle ne produit un cadre théorique. **C'est la réfutation la plus intéressante, et elle est observable.**

---

### Le dossier relu à la fin de 2026

Aucun dossier de cette partie n'a reçu autant de faits nouveaux en si peu de temps, et ces faits viennent d'un domaine que le texte n'examinait pas : les mathématiques.

**Un laboratoire idéal pour tester l'analyse.** En mathématiques, il n'y a ni culture à faire pousser ni échantillon à déplacer. Mieux, un logiciel comme Lean peut contrôler une démonstration ligne par ligne, à condition qu'elle soit écrite dans son langage. La vérification, qui est le goulet dans tout ce chapitre, y devient presque gratuite. Si l'analyse est juste, le domaine doit alors s'emballer, puis buter sur le verrou suivant, la compréhension humaine.

**C'est ce qui s'est produit.** En octobre, Google DeepMind a publié dans *Science* un système qui a résolu neuf problèmes ouverts posés par Paul Erdős, en laissant Lean vérifier chaque tentative et guider la suivante.[^f37-erdos] Le même mois, OpenAI a mis en ligne d'un coup plusieurs centaines de manuscrits produits par un modèle interne, ce qui a poussé des mathématiciens à appeler au boycott : aucun lecteur ne peut absorber un tel volume.[^f37-boycott] En novembre, un mathématicien d'Anthropic a publié avec l'aide de Claude une preuve de l'hypothèse de Riemann, longue de 17 millions de lignes, et la communauté de Lean en a confirmé la validité.[^f37-lean] L'Institut Clay a salué un moment historique, puis refusé de verser son prix pour l'instant. Son argument tient en une phrase : les mathématiciens doivent aussi **comprendre** la preuve.[^f37-clay]

**Ce que cela confirme, et ce que cela corrige.** Le verrou suivant annoncé à la section ⑧, la capacité d'absorption humaine, est apparu dès que la vérification est devenue bon marché. Sur ce point, le dossier est renforcé. La troisième réfutation proposée à la section ⑩, un résultat de fond obtenu par cette voie, doit en revanche être prise au sérieux. Une grande question a été réglée de cette façon. Il faut attendre que des humains l'aient lue pour savoir si la preuve contient aussi des idées nouvelles, réutilisables ailleurs, ou seulement une réponse.

**La vérification automatique a elle-même une limite.** Une preuve sur la théorie de Yang-Mills, produite par un modèle d'OpenAI, a été acceptée par la machine. Le comité de physiciens chargé de l'examiner a constaté que l'énoncé formalisé au départ était trop faible pour établir le résultat annoncé. Il a dû écrire ses propres tests, que la soumission a passés, puis a tout publié avec la mention « non évalué ».[^f37-yang] Le logiciel garantit que la démonstration prouve l'énoncé. Il ne garantit pas que l'énoncé dit bien ce que l'on croit. Cette dernière relecture reste humaine.

**Dans les sciences de la matière et du vivant, l'ancien verrou tient bon.** Des installations où des modèles proposent et exécutent des expériences attirent beaucoup d'argent.[^f37-nautilus] En décembre, Anthropic a publié 270 hypothèses biologiques produites par ses agents, en finançant des chercheurs pour les tester.[^f37-hypotheses] Le geste illustre mieux que n'importe quel raisonnement la thèse du chapitre : les hypothèses sont offertes, et c'est leur vérification que l'on paie. Le médicament le plus avancé parmi ceux que l'on présente comme conçus par IA a mis plusieurs années à parcourir ses essais, comme tous les autres.[^f37-pharmavoice]

**Une question de méthode pour les années à venir.** Devant une annonce de découverte par IA, demandez de quel type de vérification le domaine dispose. Elle peut être automatique, comme une preuve formelle ou un programme que l'on exécute. Elle peut être rapide, comme une réaction que l'on refait en une journée. Elle peut enfin être lente, comme un essai clinique ou une observation du climat. Cette seule réponse prédit mieux la vitesse des progrès que la puissance du modèle.

[^f37-erdos]: The Decoder, [AlphaProof Nexus et les problèmes d'Erdős](https://the-decoder.com/google-deepminds-alphaproof-nexus-solved-dozens-of-open-math-problems-and-actually-got-peer-reviewed/), octobre 2026.
[^f37-boycott]: Numerama, [des mathématiciens appellent au boycott d'OpenAI](https://www.numerama.com/tech/2349233-ce-nest-pas-une-demonstration-derudition-mais-de-force-des-mathematiciens-appellent-au-boycott-dopenai-apres-son-nouveau-coup.html), octobre 2026.
[^f37-lean]: The Decoder, [la communauté de Lean confirme la preuve de l'hypothèse de Riemann](https://the-decoder.com/lean-and-mathlib-community-officially-confirms-levent-alpoges-proof-of-the-riemann-hypothesis-is-correct/), novembre 2026.
[^f37-clay]: The Decoder, [la position de l'Institut Clay](https://the-decoder.com/clay-mathematics-institute-calls-the-riemann-proof-a-moment-of-enormous-historic-significance-but-wont-pay-until-humans-understand-it/), décembre 2026.
[^f37-yang]: Numerama, [une preuve valide pour la machine, trop faible pour les physiciens](https://www.numerama.com/tech/2394483-preuve-dopenai-sur-yang-mills-valide-pour-la-machine-mais-trop-faible-pour-les-physiciens.html), décembre 2026.
[^f37-nautilus]: Nautilus, [les laboratoires qui se pilotent seuls](https://nautil.us/self-driving-labs-will-revolutionize-how-new-materials-are-discovered-1287766), 2026.
[^f37-hypotheses]: The Decoder, [des centaines d'hypothèses biologiques produites par IA](https://the-decoder.com/anthropic-publishes-hundreds-of-ai-generated-biology-hypotheses/), décembre 2026.
[^f37-pharmavoice]: PharmaVoice, [le rôle réel de l'IA dans le zasocitinib](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/), 2026.

---


## Bilan intermédiaire des deux premiers dossiers

### Sur la thèse du volume

| Dossier | Couche éponyme | Maillon en retard | Thèse |
|---|---|---|---|
| 36 — Robotique généraliste | Agir | fiabilité de la manipulation (agir), conditionnée par les données (apprendre) | **partiellement contredite** |
| 37 — Découverte scientifique | Apprendre et décider | validation expérimentale (fabriquer) | **vérifiée** |

### Deux observations communes aux deux dossiers

**Un. Dans les deux cas, le verrou est un rapport et non une étape.** Pour la robotique, le rapport entre taux de succès et coût de traitement des échecs. Pour la découverte, le rapport entre coût de génération et coût de validation. **Ce n'est pas la performance d'un composant qui bloque, c'est un déséquilibre entre deux étapes.**

C'est une observation que ni l'atlas ni la taxonomie ne pouvaient produire, et qui justifie l'existence de cette partie.

**Deux. Dans les deux cas, le signal le plus décisif est le moins disponible.** Données d'exploitation publiées par un tiers pour la robotique ; coût et durée d'un cycle expérimental pour la découverte. **Les grandeurs qui trancheraient l'analyse ne sont pas publiées**, et c'est en soi une information sur la maturité des deux domaines.

---

---
