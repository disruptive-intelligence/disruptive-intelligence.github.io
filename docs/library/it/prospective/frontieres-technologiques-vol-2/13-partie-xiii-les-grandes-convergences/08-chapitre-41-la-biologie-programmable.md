---
title: Chapitre 41 — La biologie programmable
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIII — Les grandes convergences
  - index.md
---

On sait lire l'ADN, l'écrire et le corriger. On sait aussi concevoir une protéine sur un ordinateur. L'idée d'un vivant que l'on programme comme un logiciel paraît donc à portée de main. Ce dossier explique ce qui résiste : une cellule n'est pas un ordinateur, et produire des tonnes d'une molécule est un métier de cuves et de procédés.

> **Périmètre de traitement.** Ce dossier traite mécanismes, verrous industriels, économie et gouvernance. Il ne décrit **aucun protocole, aucune méthode expérimentale, aucun paramètre de mise en œuvre** — y compris lorsque cette information est publiquement accessible. Cette règle s'applique phrase par phrase et sans exception.

---

## ① La capacité recherchée

**Formulation courante, et son défaut.** « Programmer le vivant » emprunte au logiciel une métaphore qui ne tient pas : il n'y a ni compilateur, ni exécution déterministe, ni possibilité d'arrêter le système pour l'inspecter sans le modifier.

**Formulation retenue.**

> **Concevoir une fonction biologique plutôt que la découvrir, puis la produire de manière reproductible et à une échelle qui la rend économiquement utile.**

**Les trois clauses sont indissociables**, et c'est le sujet du dossier. Concevoir sans produire donne des candidats qu'on ne sait pas fabriquer. Produire sans reproductibilité donne des lots dont aucun ne certifie le suivant. **La capacité n'existe que lorsque les trois tiennent ensemble.**

**Le récit associé.** *Biologie synthétique*, *BioTech*, et une part de *AI for Science*. Les fiches des chapitres 32 et 35 les situent.

---

## ② Les briques nécessaires

| Couche | Ce que la convergence en attend | Entrées d'atlas |
|---|---|---|
| **Apprendre** | prédire une fonction à partir d'une séquence | conception de protéines (20) · modèles de fondation (11) · découverte de médicaments assistée (20) |
| **Fabriquer** | écrire, assembler, produire, purifier | édition génomique (20) · biologie synthétique (20) · bioproduction (20) · laboratoires autonomes (20) · thérapies géniques et cellulaires (20) · organoïdes (20) |
| **Percevoir** | mesurer le vivant en continu | biocapteurs (7) |
| **Vérifier** | statut de ce qui est établi, et cadre | reproductibilité (20) · biosécurité (20) |

**Douze entrées, dont dix dans un seul chapitre d'atlas** — c'est la dépendance la plus concentrée des six dossiers, et cette concentration est en elle-même un résultat.

---

## ③ Ce qui empêche encore

**Premier — la montée en échelle de la production.** Le rapport entre surface et volume change avec la taille : dans une grande cuve, l'oxygénation, le mélange et l'évacuation de la chaleur deviennent des problèmes qui n'existaient pas en fiole. **Un procédé qui fonctionne au laboratoire ne fonctionne pas mécaniquement en bioréacteur industriel** — et la purification, qui suit, domine souvent le coût.

**Pourquoi la taille change tout.** Prenez un cube d'un centimètre de côté. Il a un volume de 1 et une surface de 6. Agrandissez-le dix fois dans chaque dimension : son volume est multiplié par mille, sa surface par cent seulement. Chaque unité de volume dispose donc de dix fois moins de surface pour perdre sa chaleur. Une petite fiole refroidit toute seule. Une grande cuve doit être refroidie activement, sinon elle se réchauffe de l'intérieur. Le brassage pose un problème semblable, puisqu'il faut apporter de l'oxygène partout sans malmener des cellules fragiles. On ne passe donc pas d'une échelle à l'autre en recopiant une recette.

**Deuxième — la relation entre séquence et fonction.** Prédire la forme d'une protéine à partir de sa séquence a connu des progrès considérables. **Prédire sa fonction n'a pas suivi**, parce que celle-ci dépend aussi de ses partenaires, de sa localisation, de sa concentration et de son environnement chimique. Les trois problèmes sont régulièrement présentés comme un seul succès.

**L'exemple de la clé.** Connaître la forme exacte d'une clé ne dit pas quelle porte elle ouvre, ni s'il existe une serrure à cet endroit, ni ce qui se trouve derrière. On sait aujourd'hui dessiner la clé avec une précision remarquable. Il reste à savoir ce qu'elle fait dans la maison, avec toutes les autres clés et toutes les autres portes. C'est cette question que l'expérience tranche encore.

**Troisième — la composabilité.** Le pari de l'ingénierie appliqué au vivant suppose qu'un élément caractérisé isolément se comporte de la même façon une fois assemblé. **Il ne le fait pas** : les composants partagent les ressources de la cellule, interagissent avec son métabolisme, et l'hôte tend à éliminer une modification coûteuse par sélection sur les générations.

**Une cellule n'est pas une boîte de briques.** Quand on ajoute une fonction à un programme, le reste du programme n'essaie pas de la supprimer. Une cellule, elle, dépense de l'énergie pour chaque tâche qu'on lui impose. Celles qui perdent la modification grandissent un peu plus vite que les autres. Après de nombreuses divisions, elles deviennent majoritaires et la production s'éteint sans qu'aucune erreur n'ait été commise. L'ingénieur doit donc composer avec un matériau qui évolue.

**Quatrième — la variabilité et la reproductibilité.** Deux cultures conduites identiquement ne donnent pas exactement le même résultat. Cela impose un contrôle par lot bien plus lourd que pour une pièce mécanique, et cela rend la réplication d'un résultat plus difficile que dans les sciences physiques.

**Cinquième — le délai réglementaire**, dans le thérapeutique, où l'attrition est concentrée aux étapes les plus coûteuses.

---

## ④ Le maillon le plus en retard

**La capacité de bioproduction qualifiée.**

**L'argument.** Les quatre autres verrous se traitent, lentement mais réellement : la prédiction progresse, la composabilité s'améliore par la standardisation, la reproductibilité par les pratiques, le cadre par l'accumulation de précédents. **Le cinquième ne se traite pas par la recherche** : produire à l'échelle industrielle exige des installations, du capital lourd, des délais de construction en années, et **une qualification réglementaire par site et par produit**.

**Ce qui le prouve.** Si la conception s'accélère sans que cette capacité croisse, **on produit des candidats qu'on ne sait pas fabriquer**. C'est déjà observable dans le thérapeutique, où des produits autorisés rencontrent des contraintes de capacité de production.

**Un second candidat sérieux, et il faut le nommer.** Le **délai réglementaire** dans le thérapeutique. Il est plus long que la construction d'une usine, et il ne se raccourcit pas par l'investissement. **Je retiens la production comme maillon dominant** parce qu'elle borne l'ensemble du domaine — y compris les usages non thérapeutiques, qui échappent au cadre clinique — mais l'argument inverse est défendable pour le seul thérapeutique.

**Position par rapport à la thèse du volume.** La couche éponyme est *fabriquer* ; le maillon en retard y est aussi. **La thèse est partiellement contredite**, et c'était prévu au squelette : quand la couche éponyme est celle où se joue la fabrication, le verrou peut y rester.

---

**Ce que signifie « qualifié ».** Deux usines peuvent posséder la même cuve. Dans la première, chaque procédure a été écrite, chaque personne formée, chaque nettoyage prouvé et chaque lot archivé ; une autorité est venue le vérifier. Dans la seconde, rien de cela n'existe. La première peut fournir un hôpital, la seconde non. La capacité ne se mesure donc pas en litres installés, mais en litres que quelqu'un accepte de garantir. C'est pour cette raison qu'on ne l'obtient pas en quelques mois, même avec beaucoup d'argent.

## ⑤ Quel mur domine

**Le rendement de production**, au sens du rendement de lot — et il est ici plus sévère qu'ailleurs, puisque la variabilité biologique le rend intrinsèquement instable.

**L'incertitude**, sous la forme de la reproductibilité. **C'est le seul dossier des six où ce mur est structurel et non conjoncturel** : la variabilité du vivant ne se réduit pas par un meilleur procédé, elle se maîtrise par du contrôle.

---

## ⑥ Ce qui est en train de changer

**La conception assistée est devenue un outil courant**, accessible largement, ce qui a considérablement abaissé la barrière d'entrée sur la partie amont.

**L'automatisation expérimentale se ferme en boucle**, ce qui attaque le délai des cycles conception-construction-test — historiquement compté en semaines.

**Les modèles économiques du thérapeutique évoluent** sous la pression des produits administrés une fois, potentiellement curatifs, dont le financement ne s'insère pas dans les mécanismes conçus pour des traitements chroniques.

**Ce qui n'a pas changé.** Le temps biologique. La variabilité. Les délais d'essais cliniques. Le rapport entre surface et volume dans une cuve. Et la durée de construction d'une installation qualifiée.

---

## ⑦ Ce que la convergence débloquerait

**Dans le thérapeutique.** Des traitements pour des maladies aujourd'hui sans réponse, avec une trajectoire d'extension des maladies rares vers des indications plus fréquentes — ce qui suppose précisément un changement d'échelle de production.

**Hors du thérapeutique**, et c'est la partie la moins discutée. Production de molécules complexes pour la chimie, l'alimentation, les matériaux ; substitution de procédés énergivores par des voies biologiques ; capteurs biologiques déployés.

**Ce qui resterait hors de portée.** Les fonctions dont la prédiction dépend d'un organisme entier plutôt que d'une molécule isolée. Et tout ce qui suppose une modification héritable, qui relève de restrictions très larges et d'un débat qui n'est pas technique.

---

## ⑧ Le verrou suivant

**La disponibilité de capacité de production qualifiée devient elle-même une infrastructure rare** — capital lourd, délai long, qualification par site et par produit.

Si cette capacité croît, le goulet suivant est **la validation clinique** pour le thérapeutique, et **l'acceptabilité** pour les usages agricoles et alimentaires, où les cadres réglementaires divergent fortement entre juridictions et où le débat n'est pas technique.

**Et un verrou de troisième ordre.** La concentration de la capacité de production chez un petit nombre d'acteurs et de pays fait de la bioproduction un enjeu de dépendance au sens du chapitre 45 — mécanisme identique à celui des matériaux critiques.

---

## ⑨ La chronologie conditionnelle

```text
① si la prédiction de fonction atteint une fiabilité permettant
   de réduire significativement le criblage expérimental
        → alors la validation expérimentale devient limitante

② si les laboratoires autonomes réduisent le coût et le délai
   de cette validation
        → alors la montée en échelle de production devient limitante

③ si la capacité de bioproduction qualifiée ne croît pas
        → la conception accélérée produit des candidats
          qu'on ne sait pas fabriquer

④ si la capacité croît
        → alors la validation clinique et l'acceptabilité deviennent
          les limitants, selon les usages
```


**L'étape ③ décrit une situation déjà partiellement observable**, et c'est ce qui distingue ce dossier des cinq autres : sa chronologie n'est pas entièrement prospective.

---

## ⑩ Signaux, non-signaux, réfutation

**Signaux informatifs.** Le **taux de validation expérimentale** des conceptions publiées, par classe de problème — sa publication standardisée serait en soi un progrès. Le **coût par gramme** de production biologique pour une classe de produits. Le **nombre de sites de production qualifiés** et leur capacité. Le **délai moyen d'autorisation** par catégorie de produit.

**Signaux non informatifs.** Le nombre de séquences conçues. Les performances sur des jeux de test rétrospectifs — qui mesurent la capacité à retrouver ce qu'on sait déjà. Les levées de fonds. Le nombre de publications.

**Ce qui réfuterait l'analyse.** Le coût de production biologique baisse significativement par l'expérience, ce qui indiquerait un apprentissage industriel là où le dossier n'en attend pas. Ou bien un procédé de purification générique réduit le coût de cette étape sur une classe large de produits — ce qui déplacerait le maillon. Ou encore : la capacité de production croît et le goulet ne se déplace pas vers la validation, ce qui invaliderait l'étape ④.

---

## Le dossier relu à la fin de 2026

**Le maillon désigné se mesure désormais.** Dans l'enquête annuelle du cabinet BioPlan, 49 % des entreprises interrogées disent avoir du mal à trouver un sous-traitant disponible pour la production en cellules de mammifères. Elles étaient 41,3 % en 2025 et 39 % en 2024. La difficulté monte à près de 56 % pour les thérapies géniques et cellulaires.[^f41-bioplan] Il s'agit d'une enquête d'opinion auprès de professionnels. Une hausse de dix points en deux ans va cependant dans le sens exact de l'étape ③ : on conçoit plus vite que l'on ne sait produire.

**L'amont s'est encore élargi.** OpenAI affirme que des modèles généralistes savent maintenant proposer des protéines, avec des liaisons confirmées en laboratoire sur cinq cibles.[^f41-openai] D'autres équipes ont conçu par calcul des enzymes qui coupent des protéines choisies, ce qui touche à la fonction et pas seulement à la forme.[^f41-proteases] Le deuxième verrou cède donc par endroits. Ces résultats restent obtenus sur des cibles limitées, et la validation se fait toujours au laboratoire.

**Une voie de contournement mérite l'attention.** Certaines thérapies cherchent à modifier les cellules directement dans le corps du patient, au lieu de les prélever, de les cultiver puis de les réinjecter. Si cette approche réussit, elle supprimera une partie de l'étape de production au lieu de l'accélérer. Une décision américaine sur une première édition génomique de ce type est attendue le 10 mars 2027.[^f41-lonvo] C'est un cas intéressant pour la méthode de ce volume : un goulet peut être élargi, ou bien évité.

**Les règles s'adaptent à la répétition.** L'agence américaine du médicament a proposé un cadre qui évaluerait une plateforme plutôt que chaque variante, pour des traitements destinés à quelques patients.[^f41-plateforme] Le délai réglementaire, second candidat de la section ④, pourrait ainsi raccourcir pour certaines maladies très rares. Rien n'indique qu'il en ira de même pour les traitements courants.

**L'argument de souveraineté remplace celui du prix.** Aux États-Unis, le Pentagone finance une installation de 20 000 litres destinée à produire par voie microbienne des composés jugés essentiels.[^f41-biosphere] Cet acheteur accepte de payer plus cher pour ne pas dépendre d'un fournisseur lointain. C'est précisément le troisième verrou annoncé, la dépendance, qui devient une raison d'investir.

**L'encadrement avance au même moment.** L'Europe discute d'un contrôle obligatoire des commandes de séquences,[^f41-biotech] et les États-Unis l'imposent depuis novembre aux recherches financées par l'État fédéral.[^f41-nstm] Le chapitre 20 explique ce que ces règles vérifient et pourquoi elles s'appliquent aux fournisseurs plutôt qu'aux idées.

[^f41-bioplan]: Contract Pharma, [la tension persistante sur les capacités de production](https://www.contractpharma.com/the-cdmo-capacity-crunch-persists/), août 2026.
[^f41-openai]: OpenAI, [la conception de protéines par des modèles généralistes](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities), 2026.
[^f41-proteases]: Ars Technica, [des protéines conçues pour en couper d'autres](https://arstechnica.com/science/2026/10/researchers-use-ai-to-design-proteins-that-cut-up-other-proteins/), octobre 2026.
[^f41-lonvo]: Healio, [l'examen prioritaire du traitement d'Intellia](https://www.healio.com/news/allergy-asthma/20260925/fda-grants-priority-review-to-lonvoguran-ziclumeran-for-hereditary-angioedema), septembre 2026.
[^f41-plateforme]: Hôpital pour enfants de Philadelphie, [un nouveau cadre pour les traitements personnalisés](https://www.chop.edu/news/new-fda-plausible-mechanism-framework-spurs-development-personalized-vivo-prime-editing), 2026.
[^f41-biosphere]: Breaking Defense, [le contrat de production de Biosphere](https://breakingdefense.com/2026/10/startup-biosphere-wins-pentagon-contract-to-scale-up-production-of-key-chemicals/), octobre 2026.
[^f41-biotech]: Global Policy Watch, [la proposition européenne sur les biotechnologies](https://www.globalpolicywatch.com/2026/09/the-proposed-eu-biotech-act-new-biosecurity-rules-for-artificial-intelligence-and-biotechnology-companies/), septembre 2026.
[^f41-nstm]: Maison-Blanche, [la politique nationale sur la synthèse d'acides nucléiques](https://www.whitehouse.gov/wp-content/uploads/2026/11/NSTM-6-NASS-Policy.pdf), novembre 2026.

---
