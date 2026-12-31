---
title: Chapitre 37 — Quand la promesse revient tous les quinze ans
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - 'Partie IV — La méthode à l''épreuve : trajectoires closes'
  - index.md
---

*Cas développés : hydrogène pour la mobilité, réalité virtuelle. Mentions courtes : cycles antérieurs de l'IA, robotique généraliste.*

Ce chapitre est le plus utile de la partie pour votre pratique quotidienne, parce que c'est la situation que vous rencontrerez le plus souvent : une technologie dont on vous dit « cette fois, c'est différent ».

## 37.1 Le phénomène

Certaines technologies connaissent des vagues d'enthousiasme successives, séparées par des périodes d'oubli. À chaque vague, les mêmes promesses reviennent, formulées avec le vocabulaire de l'époque.

**Le piège est symétrique**, et le chapitre 6.8 l'a établi :

* traiter la nouvelle vague comme les précédentes conduit à manquer un changement de régime réel ;
* traiter chaque vague comme nouvelle conduit à répéter les erreurs.

**Le vieux projet de la commune.** Tous les dix ans, une municipalité propose une ligne de tramway. Les habitants les plus anciens sourient : ils ont déjà vu passer trois maquettes. Cette fois, pourtant, la région finance la moitié, une usine de deux mille emplois s'est installée au terminus et le stationnement est devenu impossible. Les anciens ont raison à propos du passé. Le nouveau maire a peut-être raison à propos de l'avenir. Pour les départager, on ne compte pas les échecs précédents : on dresse la liste de ce qui a changé, et l'on vérifie que ces changements portent bien sur la cause des échecs.

**La seule sortie est analytique** : identifier ce qui a réellement changé depuis la vague précédente, et ce qui n'a pas changé.

## 37.2 Hydrogène pour la mobilité — la physique n'a pas changé

Ce cas est le plus instructif du chapitre, parce que **la contrainte centrale est calculable et n'a jamais varié**.

### Le fait invariant

Le chapitre 8.2 l'a établi par une multiplication. Comparons deux chaînes énergétiques pour un même service :

```text
   Électricité → batterie → moteur                        ≈ 80 %
   Électricité → hydrogène → électricité → moteur         ≈ 30 %
```


Un facteur d'environ deux et demi sur l'électricité consommée. ⏱ *Ordres de grandeur ; le rapport est le point.*

**Ce rapport n'a pas changé depuis les années 1970.** Il découle du rendement de l'électrolyse, de la compression ou de la liquéfaction, du transport, et de la conversion inverse. Chacune de ces étapes a progressé ; aucune ne peut dépasser des bornes thermodynamiques, et leur produit reste défavorable.

**C'est un cas rare et précieux : une condition ④ dont on peut démontrer, par le chapitre 8, qu'elle ne se retournera pas par simple progrès incrémental.**

### Les vagues

Plusieurs périodes d'enthousiasme se sont succédé depuis les années 1970, chacune motivée par un contexte différent — chocs pétroliers, préoccupations d'émissions locales, puis objectifs climatiques. À chaque fois, des programmes publics, des démonstrateurs, des annonces industrielles. À chaque fois, un reflux.

**Nous ne datons pas ces vagues précisément ici**, et c'est délibéré : leur découpage varie selon les auteurs et selon les pays, et le raisonnement qui suit n'en dépend pas. Ce qui compte est qu'elles se sont succédé sur un demi-siècle **sans que la contrainte centrale ne bouge**.

**Une étude leur a donné une forme.** Des historiens des techniques ont publié en 2025 une analyse de ces cycles. Ils distinguent trois vagues d'attentes depuis les années 1970 : les deux premières sont retombées, la troisième est encore en cours. Dans la première, l'hydrogène était imaginé comme le grand vecteur d'énergie d'un monde alimenté par le nucléaire.[^g37-vagues] Leur découpage n'est pas le seul possible, et il confirme l'essentiel pour nous : la promesse est restée, tandis que la source d'énergie censée la porter changeait avec l'époque.

### Ce que la méthode dit

**Ce qui n'a pas changé :** le rendement cumulé de la chaîne, et le fait que le complément — production, transport, stockage, distribution — doit être construit intégralement, alors que le réseau électrique existe déjà. Chapitre 26 : *cette technologie peut-elle s'appuyer sur une infrastructure existante ?* La réponse est non, et c'est structurel.

**Ce qui a réellement changé :** le coût de l'électricité renouvelable, la disponibilité de l'électrolyse à plus grande échelle, et surtout **la comparaison avec l'alternative** — chapitre 23.3. Dans les années 1990, l'alternative électrique à batterie n'était pas crédible ; elle l'est devenue. Le concurrent de l'hydrogène s'est donc considérablement renforcé pendant les périodes de reflux.

**La conclusion analytique, et elle est nuancée.** Le raisonnement ci-dessus ne dit pas que l'hydrogène est sans avenir. Il dit que **la comparaison doit se faire usage par usage** : là où la densité énergétique massique prime, où la recharge rapide est déterminante, ou dans les procédés industriels qui utilisent l'hydrogène comme matière première et non comme vecteur énergétique, la conclusion peut être différente. **Le rendement défavorable disqualifie un usage général, pas tous les usages.**

**L'état du dossier à la fin de 2026.** Le monde a consommé un peu plus de 100 millions de tonnes d'hydrogène en 2025, presque entièrement pour le raffinage, les engrais et la chimie. L'hydrogène produit avec peu d'émissions a progressé de 20 % et n'atteint pas tout à fait un million de tonnes, soit moins d'un centième du total. Dans le même temps, les projets annoncés pour 2030 ont reculé, à 27 millions de tonnes, et ceux qui ont de bonnes chances d'aboutir ne représentent plus que 6 millions, contre 10 dans l'édition précédente.[^g37-iea] La demande existe donc, dans l'industrie, là où l'hydrogène est une matière. Dans les voitures particulières, où il serait un détour, elle reste marginale.

**Suivez la preuve à travers les échelons.** Projet annoncé, projet crédible, projet financé, usine en service, usine pleine : entre le premier et le dernier de ces mots, le tonnage a été divisé par plusieurs dizaines. Un discours qui additionne des annonces et un autre qui compte des usines en marche décriront deux mondes différents la même semaine. Le chapitre 6 suffit à les réconcilier.

C'est exactement le raisonnement par segments du chapitre 30.6 : la bonne question n'est jamais « cette technologie va-t-elle gagner ? » mais « sur quels segments, et pourquoi pas sur les autres ? ».

## 37.3 Réalité virtuelle — quand le verrou change de nature entre deux vagues

**Ce que ce cas ajoute :** contrairement à l'hydrogène, ici **les verrous ont réellement changé**.

**Vague ancienne.** Les verrous étaient techniques et mesurables : latence trop élevée, résolution insuffisante, encombrement, coût. Ce sont des conditions ② et ③, et elles étaient identifiables.

**Vague récente.** Ces verrous techniques ont été largement levés — latence, résolution et poids ont progressé de plusieurs ordres de grandeur. La diffusion reste pourtant limitée.

**Ce que cela signifie, et c'est le point du cas.** Quand un verrou identifié est levé et que la diffusion ne suit pas, **le verrou était ailleurs**. Ici, il se situe dans les conditions ⑤ et ⑨ : quel problème cette technologie résout-elle, pour qui, et les organisations savent-elles quoi en faire ?

**Les ventes de 2026 le confirment.** Les livraisons mondiales de casques de réalité virtuelle ont encore reculé de 5 % sur un an au troisième trimestre, les entreprises résistant mieux que le grand public. Pendant ce temps, les appareils de réalité augmentée, plus légers et portés comme des lunettes, progressaient de 72 %.[^g37-vr] Il serait hâtif d'annoncer un vainqueur, car les seconds partent de volumes modestes. L'indication est tout de même intéressante : le public semble préférer un objet qui fait moins de choses et que l'on garde sur le nez, à un objet impressionnant que l'on range dans un placard. Le verrou se trouvait bien dans l'usage.

**Où le casque est chez lui.** Un apprenti peut s'entraîner vingt fois à une manœuvre dangereuse sans danger. Un chirurgien répète une opération rare. Un architecte fait visiter à son client un bâtiment qui n'existe pas encore. Dans ces trois situations, la séance est courte, le bénéfice est mesurable et quelqu'un paie. Le casque ne remplace alors ni la télévision ni l'ordinateur ; il remplace un voyage, un simulateur coûteux ou une erreur.

**La leçon générale, et elle est importante :** un verrou technique est plus facile à identifier qu'un verrou d'usage, donc on l'identifie préférentiellement — c'est le biais du chapitre 3.5, chercher le goulet dans son domaine de compétence. Le lever révèle alors le verrou réel, qui était masqué. **C'est un déplacement de goulet au sens du chapitre 32, où le nouveau goulet n'est pas technique.**

## 37.4 Mentions courtes

**Cycles antérieurs de l'intelligence artificielle.** Le domaine a connu des périodes d'enthousiasme suivies de reflux, associées à des attentes non tenues et à des réductions de financement. Le mécanisme est analysable : des démonstrations réussies dans des conditions choisies, une extrapolation à des usages généraux, puis la rencontre avec la condition ③ — fiabilité hors laboratoire. **Le chapitre 21.6 a établi pourquoi ce mur est spécifique aux systèmes appris.**

**Et la vague actuelle de l'IA ?** Appliquons-lui la même discipline, sans verdict. Ce qui a changé est mesurable : des centaines de millions de personnes s'en servent, des entreprises paient, et les systèmes accomplissent des tâches qui étaient hors de portée il y a trois ans. Ce qui n'a pas disparu est mesurable aussi : la fiabilité hors des conditions habituelles, le coût de l'énergie et la difficulté de vérifier une réponse plausible. Les reflux précédents sont arrivés lorsque la promesse portait sur l'usage général et la preuve sur des cas choisis. La question à suivre est donc la part des usages où l'on peut se passer de relecture, plutôt que le nombre d'annonces.

**Robotique généraliste.** Promesse récurrente depuis des décennies. Le chapitre 16.6 en a donné la raison technique principale : manipuler est structurellement plus difficile que se déplacer, et cette difficulté ne se réduit pas au calcul.

## 37.5 La grille des promesses récurrentes

Six questions, applicables à toute technologie dont on vous dit « cette fois, c'est différent ».

| # | Question | Ce qu'elle teste |
|---|---|---|
| 1 | Quelle est la contrainte invariante, et a-t-elle bougé ? | condition ① ou ④ physique |
| 2 | Quel verrou a été levé depuis la vague précédente, et est-ce mesurable ? | conditions ② et ③ |
| 3 | Quel verrou nouveau apparaît une fois celui-là levé ? | chapitre 32 |
| 4 | L'alternative concurrente a-t-elle progressé pendant l'intervalle ? | chapitre 23.3 |
| 5 | Le complément nécessaire existe-t-il maintenant, ou faut-il encore le construire ? | chapitre 26 |
| 6 | Sur quels segments précisément, et pourquoi pas les autres ? | chapitre 30.6 |

**Comment lire les réponses.** Si la question 1 révèle une contrainte physique invariante défavorable, le scepticisme est fondé pour l'usage général — mais la question 6 reste ouverte. Si la question 2 révèle un verrou réellement levé et mesurable, quelque chose a changé — et la question 3 devient la plus importante.

**La grille remplie en deux minutes, sur la voiture volante.** Une contrainte physique tient-elle toujours ? Oui : rester en l'air sans avancer coûte beaucoup d'énergie, et une batterie est lourde. Quelque chose a-t-il vraiment changé ? Oui : les moteurs électriques permettent plusieurs petites hélices, plus simples et moins bruyantes. L'alternative a-t-elle bougé ? Oui, en sens inverse : la visioconférence et le vélo électrique retirent une partie des déplacements urbains. Le complément existe-t-il ? Non : ni les lieux d'atterrissage, ni le contrôle aérien à basse altitude. Sur quel segment serait-ce plausible malgré tout ? Le transport médical urgent et la desserte d'îles proches. On n'a ni enterré le projet, ni promis un ciel encombré. On sait où regarder.

**Ce que cette grille n'est pas.** Elle ne produit pas de verdict. Elle produit une **analyse conditionnelle réfutable**, ce qui est l'objectif énoncé au chapitre 1.6.

## 37.6 Pourquoi le scepticisme systématique échoue aussi

Il faut le redire ici, parce que ce chapitre entraîne au doute.

Le chapitre 1 l'a montré avec le photovoltaïque : des institutions compétentes ont sous-estimé une trajectoire pendant vingt ans. Le chapitre 6.8 en a donné le mécanisme : généralisation depuis les échecs passés, confusion entre difficile et impossible, refus du changement de régime, et confort social du doute.

**Le test, appliqué une dernière fois.** Après avoir formulé un doute sur une promesse récurrente, demandez-vous : *qu'est-ce que j'observerais si j'avais tort ?* Si votre scepticisme ne produit aucun signal observable qui le contredirait, ce n'est pas une analyse.

🎓 **À ce stade, vous savez…** identifier une contrainte invariante et la distinguer d'un verrou temporaire ; reconnaître qu'un verrou levé sans diffusion signale un verrou masqué ailleurs ; appliquer la grille des six questions ; raisonner par segments plutôt que par verdict global ; et soumettre votre propre scepticisme au test de réfutabilité.

[^g37-vagues]: Frowijn, Baneke et Kramer, [« Imagining a hydrogen economy »](https://research.tudelft.nl/en/publications/imagining-a-hydrogen-economy-from-grand-technological-utopia-to-e/), *Energy Research & Social Science*, vol. 126, 2025, article 104084.
[^g37-iea]: Agence internationale de l'énergie, [Global Hydrogen Review 2026, synthèse](https://www.iea.org/reports/global-hydrogen-review-2026/executive-summary), 2026.
[^g37-vr]: Counterpoint, [le marché mondial de la réalité virtuelle et augmentée au troisième trimestre 2026](https://counterpointresearch.com/en/reports/global-ar-vr-market-insights-and-development-trends-q3-2026), décembre 2026.

---
