---
title: Chapitre 36 — La robotique généraliste
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIII — Les grandes convergences
  - index.md
---

Un robot de soudure sait faire un geste, très bien, toute sa vie. Un robot généraliste saurait vider un lave-vaisselle le matin et ranger des colis l'après-midi, sans qu'un ingénieur le reprogramme. Ce dossier cherche ce qui manque pour y parvenir. La réponse tient moins à l'intelligence de la machine qu'au nombre de fois où elle laisse tomber quelque chose.

## ① La capacité recherchée

**Formulation courante, et pourquoi elle ne convient pas.** « Un robot capable de tout faire » n'est pas une capacité analysable : elle n'a pas de seuil, pas de mesure, pas de condition de vérification.

**Formulation retenue.**

> **Manipuler des objets variés, dans des environnements non préparés, sans reprogrammation pour chaque tâche — au point que le seuil de variété au-delà duquel la spécialisation cesse d'être rentable se déplace significativement.**

**Ce que cette formulation change.** Elle rend la question économique et mesurable. Un robot spécialisé et bon marché bat un robot généraliste et cher sur toute tâche répétitive : **la généralité ne devient pertinente que là où la variété rend la spécialisation impossible.** Cette frontière existe aujourd'hui, elle est calculable, et la question est de savoir de combien elle se déplacera.

**Ce que le dossier ne traite pas.** La forme des machines. La question « humanoïde ou morphologie spécialisée » est un moyen, pas la capacité — et la monographie du chapitre 15 traite déjà la plateforme. **Ce dossier considère toutes les morphologies** : bras fixe, robot mobile manipulateur, humanoïde, combinaison de plateformes.

**Le récit associé.** C'est ce que le marché appelle *Physical AI* ou *general-purpose robotics*. Les fiches des chapitres 33 le situent ; ce dossier l'analyse.

---

## ② Les briques nécessaires

| Couche | Ce que la convergence en attend | Entrées d'atlas |
|---|---|---|
| **Percevoir** | perception en contact, estimation de pose incertaine | peau électronique et tactile (7) · fusion de capteurs (7) · lidar (6) · caméras événementielles (6) |
| **Apprendre** | correspondance observation-commande, origine des données | VLA (13) · modèles du monde (13) · apprentissage par imitation (13) · sim-to-real (13) · modèles de fondation robotiques (13) |
| **Agir** | ce qui limite le geste, ce qui s'use | manipulation et préhension (14) · actionneurs (15) · mains et préhenseurs (15) · téléopération (15) |
| **Alimenter** | boucle masse-énergie, autonomie réelle | lithium-ion (21) |
| **Vérifier** | comportement quand le geste rate | dégradation maîtrisée (30) · détection de sortie de domaine (30) |

**Seize entrées mobilisées**, réparties sur cinq couches. Seuls les dossiers 38 et 39 en demandent davantage.

**Observation immédiate, et elle est contre-intuitive.** La couche Apprendre et décider fournit cinq entrées, la couche Agir quatre. **La convergence dite « robotique » dépend plus fortement de l'apprentissage que de la mécanique** — ce qui n'apparaît dans aucun des récits qui la désignent.

---

## ③ Ce qui empêche encore

Quatre verrous, hiérarchisés.

**Premier — la fiabilité de la manipulation en contact.** Une démonstration montre une saisie réussie ; une exploitation exige un taux d'échec assez faible pour que le traitement des échecs coûte moins que le gain. **L'écart se compte en ordres de grandeur**, et il n'est pas visible dans une vidéo. Le chapitre 14 en a donné les quatre causes : le contact change brutalement la dynamique, il faut contrôler des forces et non des positions, les objets diffèrent alors qu'ils se ressemblent, et certaines erreurs sont irréversibles.

**Un calcul pour sentir la différence.** Prenons un robot qui effectue 600 gestes par heure, et supposons que chaque échec demande deux minutes d'intervention humaine. À 90 % de réussite, il rate 60 gestes par heure, soit 120 minutes d'aide : il faut deux personnes pour s'occuper d'une seule machine. À 99 %, il rate 6 gestes, soit 12 minutes d'aide, et une personne peut suivre cinq robots. À 99,9 %, l'aide tombe à un peu plus d'une minute par heure, et la même personne peut en suivre cinquante. Les trois machines feraient exactement la même impression dans une vidéo de trente secondes. Économiquement, la première coûte plus cher que le travail manuel et la troisième transforme l'atelier.

**Deuxième — les données d'interaction physique.** L'apprentissage de tâches variées exige des exemples associant observation, instruction et action réelle. Ils s'acquièrent **une démonstration à la fois**, généralement par téléopération. Il n'existe aucun équivalent physique d'un corpus textuel collecté en ligne, et les données recueillies sur une plateforme ne se transposent pas directement sur une autre.

**L'ordre de grandeur, là encore, parle de lui-même.** Un opérateur qui guide un robot à distance produit peut-être une démonstration utile par minute, soit 400 par jour en comptant les pauses et les remises en place. Il faut donc une année de travail à une dizaine de personnes pour approcher le million d'exemples. À titre de comparaison, un million de phrases se télécharge en quelques secondes. C'est cette différence de coût, bien plus que la qualité des algorithmes, qui explique le retard des robots sur les assistants textuels.

**Troisième — le coût de l'actionnement et de la maintenance.** Les actionneurs dominent le coût d'une machine multi-articulée, et leur baisse dépend de la série. La maintenance croît avec le nombre d'articulations sollicitées, et le jeu qui apparaît avec l'usure rend la machine imprécise **sans que ses capteurs le voient**.

**Quatrième — l'énergie embarquée.** La boucle masse-énergie borne l'autonomie : ajouter de la batterie ajoute de la masse qu'il faut déplacer. Le gain est moins que proportionnel, et il existe un point au-delà duquel ajouter n'apporte plus rien.

---

## ④ Le maillon le plus en retard

**Deux candidats sérieux, et il faut trancher.**

**La fiabilité domine ; la donnée la conditionne.**

Voici l'argument. Si les données étaient abondantes et partagées, la fiabilité progresserait — c'est le pari des architectures du chapitre 13. Mais si la fiabilité atteignait le seuil d'exploitation sans surveillance, le déploiement s'engagerait, et **le déploiement produirait des données**. Les deux se conditionnent mutuellement.

**Ce qui départage : l'ordre d'observabilité.** On peut mesurer un taux de succès ; on ne peut pas mesurer directement « la disponibilité des données ». Et surtout, **c'est la fiabilité qui décide de l'engagement économique** : un exploitant n'accepte pas une machine à 90 % de succès, quelle que soit la quantité de données ayant servi à l'entraîner.

**Conclusion du dossier.** Le maillon le plus en retard est **la fiabilité de la manipulation en environnement varié**, et le facteur qui la conditionne est **la disponibilité de données d'interaction mutualisées**.

**Position par rapport à la thèse du volume.** Le maillon en retard se situe **dans la couche éponyme** — *agir* — avec un conditionnement par *apprendre*. **La thèse est ici partiellement contredite**, et c'était prévu : quand la couche éponyme est celle où se joue le contact physique, le verrou peut y rester.

---

**Ce que l'on oublie souvent : la vitesse.** Un taux de réussite se lit toujours avec une cadence. Un robot qui réussit 98 % de ses gestes en travaillant deux fois moins vite que prévu doit être acheté en deux exemplaires pour tenir le même poste. Le coût d'achat double, la surface occupée aussi, et l'entretien porte sur deux machines. Une fiabilité obtenue par la lenteur n'est donc pas fausse, mais elle déplace le problème vers le capital. Les trois grandeurs à demander ensemble sont la réussite, la cadence et la fréquence de l'aide humaine.

## ⑤ Quel mur domine

**Deux murs, parmi les cinq du volume 1.**

**Le rendement de production**, au sens du taux de succès. Un robot dont le geste échoue une fois sur cent produit, à l'échelle d'une ligne, un flux d'incidents dont le traitement dépasse le gain. **C'est la même arithmétique que le rendement de fabrication au chapitre 8** : la pénalité n'est pas proportionnelle, elle est inverse.

**La défaillance silencieuse**, sous trois formes. Un préhenseur usé continue de saisir, moins bien, sans le signaler. Une articulation avec du jeu positionne mal alors que ses capteurs disent le contraire. Et un modèle hors distribution produit une commande plausible et fausse.

**Ni la dissipation ni le coût du déplacement des données ne dominent** — ce qui écarte deux hypothèses fréquentes.

---

## ⑥ Ce qui est en train de changer

**Les architectures.** Le passage de chaînes modulaires — perception, puis planification, puis contrôle — à des architectures apprenant la correspondance de bout en bout supprime les interfaces où l'information se perdait. C'est un déplacement réel et récent.

**La collecte.** Des efforts de mutualisation de données d'interaction entre laboratoires et industriels sont engagés. **C'est le développement le plus significatif du domaine**, et il porte sur ce que le dossier identifie comme le facteur conditionnant.

**Le transfert depuis la simulation.** Il fonctionne bien pour la locomotion, où la physique est dominée par des effets bien modélisés. Il fonctionne mal pour la manipulation fine, où le contact est mal simulé. **Cet écart indique exactement où le progrès compte.**

**Le coût des plateformes**, en baisse, notamment sur les architectures d'actionnement à réduction faible.

**La provenance des exemples.** Les gestes ne sont plus seulement enregistrés par des robots téléopérés. Ils le sont aussi par des personnes, filmées à hauteur des yeux ou équipées de gants à capteurs. Cette voie multiplie la quantité disponible et supprime le robot de la phase de collecte. Elle laisse une question ouverte : la main humaine et la pince du robot n'ont ni la même forme ni les mêmes sensations, et rien ne garantit que la leçon de l'une serve entièrement à l'autre.

**Ce qui n'a pas changé.** La densité de puissance des actionneurs. Le compromis entre couple, vitesse et précision. Le jeu qui apparaît avec l'usure. Et l'écart entre démonstration et fiabilité exploitable.

---

## ⑦ Ce que la convergence débloquerait

**Le déplacement du seuil de variété.** Aujourd'hui, automatiser une tâche physique suppose une série suffisante pour amortir l'intégration — préhenseur spécifique, adaptation du poste, programmation. Si une machine peut exécuter des tâches variées sans réintégration, **le seuil de série rentable baisse**, et des segments aujourd'hui manuels deviennent accessibles.

**Les usages qui deviendraient possibles**, par ordre de proximité. La manutention en environnement non préparé — chargement, transfert, préparation de commandes variées. L'assemblage en petite série. L'inspection et la maintenance en milieu encombré. Les services à faible valeur unitaire mais forte variété.

**Ce qui resterait hors de portée.** Les tâches exigeant une dextérité fine soutenue, celles où l'erreur est inacceptable, et celles où une machine spécialisée reste moins chère — c'est-à-dire toute production de masse répétitive.

**L'échelle.** Le déploiement serait borné par le nombre de techniciens formés bien avant par la capacité de production — mécanisme établi au volume 1.

---

## ⑧ Le verrou suivant

**La maintenance et les compétences de terrain.**

Si la fiabilité franchit le seuil, le goulet devient l'exploitation d'une flotte : pièces de rechange, interventions, étalonnages, mises à jour, diagnostic. **Le nombre de personnes capables d'entretenir ces machines borne le déploiement**, et former un technicien qualifié se compte en années.

**Une conséquence économique, souvent omise.** Le coût total de possession d'une flotte robotique est dominé par la maintenance et non par l'acquisition. **Un exploitant qui raisonne sur le prix d'achat se trompe de poste.**

**Et un verrou de second ordre.** Si les machines deviennent nombreuses et partagent des modèles appris, une défaillance de modèle affecte simultanément toute la flotte — c'est une défaillance de mode commun, et elle n'existe pas avec des machines programmées individuellement.

---

## ⑨ La chronologie conditionnelle

```text
① si des données d'interaction physique mutualisées atteignent une taille
   permettant un transfert mesurable entre plateformes différentes
        → alors la fiabilité en environnement varié devient le maillon limitant

② si la fiabilité franchit le seuil d'exploitation sans surveillance continue
   sur une famille de tâches
        → alors le coût de l'actionnement et de la maintenance devient limitant

③ si ce coût baisse par la série et si les compétences de maintenance
   se constituent
        → la généralité s'étend aux environnements à variété moyenne

④ si le coût ne baisse pas ou si les compétences manquent
        → la généralité reste confinée aux environnements à forte variété
          et forte valeur, où le coût est absorbable
```


**Lecture.** L'étape ④ n'est pas un échec : c'est une trajectoire, et c'est celle qui décrit l'état actuel. Une convergence qui reste confinée à un segment de valeur n'a pas échoué — elle a trouvé son domaine.

---

## ⑩ Signaux et réfutation

**Signaux de progression, par ordre d'informativité.**

**Un jeu de données d'interaction partagé** dont la taille et la diversité de plateformes sont publiées, et dont on démontre le transfert.

**Des données d'exploitation publiées par un tiers** : taux d'intervention humaine, disponibilité, coût de maintenance sur une flotte en production pendant plusieurs mois. **C'est le signal le plus difficile à obtenir et le plus décisif.**

**Une baisse du coût des actionneurs à couple élevé**, observable sur les catalogues.

**Une offre d'assurance** couvrant l'exploitation de machines de manipulation en environnement partagé.

**Signaux qui ne sont pas informatifs.** Une démonstration, quelle que soit son impressionnante variété. Une annonce de production en série, qui est un objectif. Un nombre de plateformes livrées, qui ne dit rien de leur usage.

**Ce qui réfuterait l'analyse.**

**Le taux de succès plafonne** malgré l'augmentation des données mutualisées — ce qui indiquerait que la donnée n'était pas le facteur conditionnant.

**Le coût de maintenance par unité ne baisse pas** avec la taille de la flotte, ce qui invaliderait l'étape ③.

**Les déploiements annoncés se révèlent être des environnements structurés déguisés** — objets présentés en position connue, scène préparée. Ce serait le signe que le seuil de variété n'a pas bougé.

**Et une réfutation de la formulation elle-même** : si des machines spécialisées et bon marché captaient les segments visés avant que la généralité n'arrive, la question deviendrait sans objet. **C'est une trajectoire possible et elle n'est pas dans les récits.**

---

## Le dossier relu à la fin de 2026

Ce dossier a été écrit pour rester vrai sans date. Il est néanmoins utile de regarder, quelques mois plus tard, lesquels de ses signaux se sont manifestés.

**Le signal décisif commence à apparaître.** Le dossier demandait des données d'exploitation : réussite, interventions, disponibilité. Boston Dynamics et Hyundai ont publié un premier bilan de ce type. En une semaine d'essai, Atlas a mené à terme 98 % de ses séquences de préparation de pièces, à la moitié de la cadence attendue et avec une aide humaine toutes les vingt minutes environ.[^f36-atlas] Reprenons le calcul de la section ③ avec ces chiffres. Trois interventions par heure de deux minutes chacune représentent six minutes, soit au mieux dix robots suivis par une personne. Comme la cadence est divisée par deux, ces dix robots tiennent cinq postes. Le calcul est favorable sur le papier, à condition que les interventions ne tombent pas en même temps et que la machine tienne des mois. La durée de deux minutes est notre hypothèse ; l'entreprise ne la donne pas. Une semaine d'essai reste par ailleurs bien loin de « plusieurs mois en production », et la publication vient du constructeur.

**La mutualisation des données s'est accélérée.** NVIDIA a mis à disposition 100 000 heures de vidéos de gestes humains, avec les outils qui permettent de s'en servir.[^f36-groot] Un logiciel publié ensuite décrit automatiquement ces vidéos pour moins d'un dollar l'heure, d'après l'entreprise.[^f36-flora] La condition ① de la chronologie se rapproche donc pour la quantité. Elle exige aussi un transfert mesuré entre machines différentes, et cette démonstration publique manque encore.

**Un essai dans un vrai commerce rappelle l'échelle.** À Shanghai, six robots ont accompli 1 730 tâches en vingt-quatre heures dans une supérette.[^f36-agibot] Cela représente une tâche toutes les cinq minutes par robot. C'est un résultat réel, obtenu hors d'un laboratoire. C'est aussi un rythme très inférieur à celui d'un employé, ce qui situe correctement l'étape ④ : les premiers emplois se trouvent là où la présence continue compte plus que la vitesse.

**La concurrence de la spécialisation se confirme.** La dernière réfutation envisagée par le dossier était qu'une machine plus simple prenne le marché avant l'arrivée de la généralité. Plusieurs fabricants d'humanoïdes choisissent déjà une base à roues,[^f36-roues] et des bras industriels ordinaires reçoivent un logiciel capable de saisir des objets variés. La généralité semble donc arriver par morceaux, dans le logiciel et la main, avant d'arriver par la machine entière.

**Un élément n'était pas dans le dossier : la géographie des composants.** La Chine soumet à autorisation, depuis le 29 décembre 2026, l'exportation de certains robots, articulations et mains robotiques.[^f36-chine] Le troisième verrou, celui des actionneurs, n'est plus seulement une question de coût et de série. Il dépend aussi d'une décision politique, qui peut intervenir plus vite qu'une usine ne se construit.

[^f36-atlas]: The Robot Report, [le bilan de l'essai d'Atlas en usine](https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/), 2026.
[^f36-groot]: The Robot Report, [NVIDIA publie GR00T 2 et ses vidéos de gestes humains](https://www.therobotreport.com/nvidia-launches-gr00t-2-isaac-lab-3-0-corl/), novembre 2026.
[^f36-flora]: The Decoder, [un outil libre pour décrire les vidéos de robots](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/), 2026.
[^f36-agibot]: The Robot Report, [six robots dans une supérette de Shanghai](https://www.therobotreport.com/six-agibot-g2-robots-complete-1730-tasks-in-24-hour-shanghai-convenience-store-trial/), 2026.
[^f36-roues]: IEEE Spectrum, [les humanoïdes passent aux roues](https://spectrum.ieee.org/wheeled-humanoid-robot), 2026.
[^f36-chine]: The Robot Report, [les contrôles chinois à l'exportation](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), décembre 2026.

---
