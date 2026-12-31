---
title: Chapitre 11 — Matière, matériaux et fabrication
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - 'Partie II — La carte : les briques du monde technologique'
  - index.md
---

> **🎯 Pour lire ce chapitre**
>
> **À retenir :**
> * on ne choisit jamais un matériau seul, mais un couple matériau-procédé ;
> * cinq écarts séparent un résultat de laboratoire d'un procédé industriel.
>
> **À reconnaître :** ductile / fragile · tolérance · procédé additif · teneur · qualification
>
> **Le reste se consulte.** Les mécanismes de détail, les chiffres et les variantes ne sont pas à mémoriser : ils sont là pour que vous puissiez y revenir.

Le chapitre 10 a montré une industrie où la matière est portée à l'extrême : pureté maximale, dimensions minimales, procédés à mille étapes. Ce chapitre généralise. Il traite de tout le reste de ce qui est fabriqué — c'est-à-dire de l'essentiel du monde physique.

## 11.1 Pourquoi cette famille existe

la propriété n'est pas dans la composition

Un matériau n'est pas seulement une composition chimique. Deux objets faits des mêmes éléments peuvent avoir des propriétés opposées selon la façon dont leurs atomes sont organisés — le carbone en est l'exemple classique, dont deux arrangements donnent l'un des matériaux les plus durs et l'un des plus tendres.

**Ce qui détermine les propriétés d'un matériau réel :**

* sa composition ;
* son **arrangement à petite échelle** — organisé, désordonné, en grains plus ou moins fins ;
* son **histoire thermique et mécanique** — comment il a été chauffé, refroidi, déformé ;
* ses **défauts**, dont le chapitre 8 a établi qu'ils gouvernent davantage que la moyenne.

**Le trombone raconte tout cela.** Pliez un trombone une fois : il se déforme et reste plié. Pliez-le au même endroit plusieurs fois de suite : le métal durcit, s'échauffe, puis casse. Sa composition n'a pas changé d'un atome. Ce sont ses défauts internes qui se sont déplacés, multipliés et accumulés. Un forgeron connaît ce phénomène depuis des siècles et sait l'effacer en chauffant la pièce. L'histoire d'un matériau est donc une partie de son identité, au même titre que sa recette.

**Conséquence pratique majeure.** Un matériau n'existe pas indépendamment de son procédé de mise en œuvre. La même composition, coulée ou forgée ou frittée ou déposée, ne donne pas le même objet. **On ne choisit jamais un matériau seul : on choisit un couple matériau-procédé.** C'est la raison pour laquelle un matériau démontré en laboratoire n'est pas un matériau industriellement disponible, et c'est le lien direct avec le chapitre 6.

## 11.2 Les grandes familles et ce qu'elles permettent

| Famille | Points forts | Points faibles | Mise en œuvre |
|---|---|---|---|
| **Métaux** | résistants, ductiles, conducteurs, réparables, recyclables | denses, sensibles à la corrosion et à la fatigue | fonderie, forge, usinage, soudage |
| **Céramiques et verres** | très durs, résistants à la chaleur et à la corrosion, isolants | fragiles — rupture brutale sans déformation préalable | frittage, cuisson, usinage difficile |
| **Polymères** | légers, moulables, isolants, bon marché | tenue thermique limitée, vieillissement, fluage | injection, extrusion |
| **Composites** | rapport résistance/masse élevé, propriétés orientables | anisotropes, difficiles à réparer, à inspecter et à recycler | drapage, infusion, cuisson en autoclave |

**Le point qui compte n'est pas cette liste, mais ce qu'elle rend visible : la ductilité.** Un métal qui atteint sa limite se déforme avant de rompre — il prévient. Une céramique ou un composite rompt brutalement, sans signe avant-coureur. Cette différence de **mode de défaillance**, au sens du chapitre 21, gouverne des choix de conception entiers : elle explique pourquoi certains domaines conservent des métaux malgré leur masse, et pourquoi l'inspection en service des composites est un sujet en soi.

> **Résout / coûte.** Le composite : *résout* le rapport résistance sur masse · *coûte* l'inspection, la réparabilité, le recyclage, et une rupture sans préavis.

## 11.3 Fabriquer : quatre familles de procédés

| Famille | Principe | Adapté à | Rendement matière |
|---|---|---|---|
| **Soustractif** | retirer de la matière | précision élevée, petites séries | faible : l'excédent devient copeau |
| **Formatif** | déformer ou mouler sans retirer | grandes séries | élevé |
| **Additif** | ajouter couche par couche | géométries complexes, petites séries | élevé mais cadence faible |
| **Assemblage** | réunir des pièces | tout objet complexe | — |

**Ce que ce tableau permet de comprendre — et il referme un cas ouvert au chapitre 1.**

Le procédé additif n'est pas « meilleur » : il occupe une niche précise, définie par le croisement de deux variables. Il gagne quand **la géométrie est complexe et la série petite** — parce qu'il n'exige aucun outillage spécifique, et que son coût unitaire dépend peu de la complexité de la pièce. Il perd dès que la série grandit, parce que sa cadence est faible et que son coût unitaire ne baisse presque pas avec le volume : il n'y a pas d'outillage à amortir, donc rien à amortir.

**Où se trouve le croisement ? Un exemple chiffré.** Une petite pièce en plastique peut être imprimée pour 12 euros l'unité, sans rien préparer. On peut aussi la mouler : le moule coûte 30 000 euros, puis chaque pièce revient à 50 centimes. Pour cent pièces, l'impression coûte 1 200 euros et le moulage 30 050. Pour dix mille pièces, l'impression coûte 120 000 euros et le moulage 35 000. Les deux courbes se croisent vers 2 600 pièces. Une imprimante deux fois plus rapide déplace ce point et ne le supprime pas. Voilà pourquoi une technique peut progresser chaque année sans jamais remplacer l'autre.

C'est exactement l'inverse du procédé formatif, dont l'outillage coûte cher mais dont le coût unitaire s'effondre en série. **La question n'est donc jamais « quel procédé est le meilleur ? » mais « à quel volume le croisement se produit-il ? »**

Le cas B du chapitre 1 se referme ici : la fabrication additive n'a pas remplacé l'usine parce qu'elle occupe une zone du plan volume-complexité où l'usine n'a jamais été bonne. Elle a parfaitement réussi dans cette zone — pièces aéronautiques à géométrie interne complexe, implants médicaux sur mesure, outillage, prototypage.

## 11.4 Tolérance, qualité, contrôle

**Une cote n'existe pas sans tolérance.** Aucune pièce ne mesure exactement la dimension indiquée sur son plan ; elle mesure cette dimension à un intervalle près. Toute la fabrication consiste à maintenir la production à l'intérieur de cet intervalle.

**Le coût croît très vite quand la tolérance se resserre.** Diviser un intervalle de tolérance par dix ne multiplie pas le coût par dix : cela change souvent de procédé, ajoute des étapes de finition, exige des machines plus stables, un environnement contrôlé en température, et une métrologie plus fine. **C'est le même profil que la fiabilité au chapitre 21 : les derniers incréments coûtent disproportionnellement plus.**

**Le contrôle porte sur la dispersion.** Le chapitre 24 l'a établi en général : un procédé maîtrisé est un procédé peu variable, pas un procédé parfait. On surveille donc la dérive et la dispersion, pas seulement la conformité de chaque pièce.

**Un exemple de tolérance héritée.** Un plan indique qu'un trou doit être percé au centième de millimètre près. L'atelier achète une machine plus précise, contrôle chaque pièce et rejette 4 % de la production. Un jour, quelqu'un demande à quoi sert ce trou. Il laisse passer un câble. Le centième de millimètre venait d'un ancien modèle, où il recevait un axe. Personne n'avait commis d'erreur, et tout le monde payait depuis six ans. Une spécification mérite donc qu'on écrive, à côté du chiffre, la raison du chiffre.

**Question à poser devant toute spécification serrée :** *cette tolérance est-elle exigée par la fonction, ou héritée d'une habitude ?* Une part significative des surcoûts industriels vient de tolérances plus serrées que nécessaire.

## 11.5 Le capital industriel et le temps

Le chapitre 22 a introduit l'économie dominée par le capital ; voici ses grandeurs concrètes.

**Une usine est un objet à long cycle.** Décider, concevoir, obtenir les autorisations, construire, installer, qualifier, monter en cadence : l'ensemble se compte en années, et davantage pour les procédés complexes ou les sites soumis à autorisation environnementale.

**L'outillage est spécifique.** Un moule, une matrice, une ligne d'assemblage sont conçus pour un produit. Changer le produit peut signifier changer l'outillage, ce qui reporte l'amortissement à zéro. C'est ce qui rend les industries de série lentes à changer de conception — une inertie que le chapitre 30 a nommée sans l'expliquer.

**Le taux d'utilisation gouverne le coût.** Une ligne à moitié chargée produit à un coût unitaire très supérieur. C'est pourquoi les industriels préfèrent souvent baisser leurs prix que réduire leur cadence, comportement qui paraît irrationnel vu de l'extérieur.

## 11.6 Ressources : de l'abondance à la disponibilité

Le chapitre 25 a établi la contrainte temporelle — plus de seize ans en moyenne entre la découverte d'un gisement et la première production. Il faut ici comprendre pourquoi.

**Abondant n'est pas disponible.** Un élément peut être abondant dans la croûte terrestre et difficile à obtenir, pour trois raisons cumulatives : il est **dispersé** plutôt que concentré en gisements exploitables ; il est **coproduit**, c'est-à-dire extrait comme sous-produit d'un autre métal, si bien que sa production dépend d'une demande qui n'est pas la sienne ; et sa **séparation** exige des procédés chimiques lourds, coûteux et souvent polluants.

**Le raffinage est le vrai goulet, pas la mine.** C'est le point que l'expression « pénurie de matières » masque presque toujours. Extraire un minerai est une chose ; le transformer en un matériau de qualité industrielle en est une autre, qui suppose des installations spécialisées, une acceptabilité environnementale et un savoir-faire accumulé. Le chapitre 25 a montré où se situe cette capacité aujourd'hui.

**La teneur baisse.** À mesure que les gisements les plus riches sont exploités, on traite des minerais moins concentrés. Il faut donc extraire, broyer et traiter davantage de roche pour la même quantité de métal — ce qui augmente l'énergie, l'eau et les déchets par tonne produite. Cette dérive est structurelle.

**La coproduction crée des situations étranges.** Le gallium s'obtient surtout en traitant le minerai d'aluminium, et le germanium en traitant celui du zinc. Si la demande de gallium double, personne n'ouvre une mine de gallium. Il faudrait produire davantage d'aluminium, dont le monde n'a peut-être pas besoin, ou équiper des usines d'aluminium existantes pour récupérer ce qu'elles jetaient. Le prix peut donc s'envoler sans que la production suive. L'économie habituelle, où un prix élevé attire de nouveaux producteurs, fonctionne ici avec un frein.

**Les trois leviers, dans l'ordre de rapidité :** réduire la quantité utilisée par unité — le plus rapide et le plus négligé ; substituer le matériau — suppose de reconcevoir ; recycler — dépend de ce qui a été déployé une à deux décennies plus tôt, comme la section 11.8 va le montrer.

## 11.7 Du laboratoire à la production : un métier différent

Cette section est le cœur du chapitre, parce qu'elle explique un écart que l'on constate partout dans ce volume.

Un matériau démontré en laboratoire l'est sur un échantillon petit, fabriqué par un expert, avec des réactifs de haute pureté, sans contrainte de coût ni de cadence, et caractérisé peu après sa fabrication.

Un matériau industriel doit être produit en tonnes, par des opérateurs, avec des réactifs de qualité commerciale, à un coût compatible avec son marché, de façon reproductible d'un lot à l'autre, et rester conforme pendant des années dans son environnement d'usage.

**Cinq écarts séparent ces deux situations, et chacun a fait échouer des matériaux prometteurs :**

* **l'échelle du procédé** — un mélange, une réaction, un refroidissement ne se comportent pas de la même façon dans un récipient de laboratoire et dans une cuve industrielle, notamment parce que le rapport entre surface et volume change, exactement comme au chapitre 8 ;
* **la pureté des intrants** — les impuretés des réactifs industriels perturbent des procédés calés sur des produits de laboratoire ;
* **la reproductibilité** — un résultat obtenu quelques fois n'est pas un procédé ;
* **la durée de vie** — le chapitre 6 l'a signalé : plusieurs familles de matériaux atteignent d'excellentes performances initiales et se dégradent trop vite pour être commercialisables ;
* **la qualification** — dans les domaines réglementés, faire accepter un nouveau matériau prend des années, et le chapitre 25 a montré que ce délai définit la criticité d'un composant.

**Conséquence pour votre lecture.** Devant une annonce de matériau nouveau, la question utile n'est pas la performance annoncée. C'est : **sur quelle quantité, pendant combien de temps, avec quelle reproductibilité entre lots ?**

## 11.8 Fin de vie

**Le recyclage est un procédé industriel, pas une intention.** Il exige de collecter, trier, séparer, purifier — et chaque étape a un rendement inférieur à 100 %.

**Ce qui détermine la recyclabilité réelle :** la facilité de séparation des matériaux, la valeur du matériau récupéré, et la présence d'éléments qui contaminent le flux. Un objet composé de matériaux intimement liés est difficile à recycler, quel que soit l'engagement de celui qui le collecte.

**Le décalage temporel est le point structurant.** Le gisement recyclable d'aujourd'hui, c'est ce qui a été produit il y a une à deux décennies. Une filière en croissance rapide **ne peut pas** être alimentée majoritairement par le recyclage : le stock disponible correspond à un déploiement bien plus petit. Le recyclage devient une source significative seulement lorsque la croissance ralentit — ce qui est arithmétique, et non une question de volonté.

**L'arithmétique en deux lignes.** Un marché croît de 20 % par an et ses produits durent dix ans. Ce qui revient aujourd'hui correspond à la production d'il y a dix ans, soit six fois moins que celle de cette année. Même avec une collecte parfaite, le recyclage couvrirait 16 % des besoins. Si la croissance ralentit à 5 % par an, la même collecte parfaite en couvre 61 %. Le recyclage n'a pas progressé entre les deux cas. C'est le marché qui a changé d'âge.

## 11.9Ce que cela implique

**Le passage à l'échelle.** Ce chapitre est celui où l'échelle transforme le plus visiblement la nature du problème : à l'unité, la question est « sait-on le faire ? » ; au million, elle devient « a-t-on la matière, l'usine, les opérateurs, l'énergie et le traitement des déchets ? ».

**Dépendances.** Cette famille dépend de l'énergie — les procédés de transformation sont parmi les plus intensifs qui soient —, de la chimie, de la métrologie, et des autorisations environnementales. Presque tout le reste du monde technologique dépend d'elle.

**Implication cyber.** Deux points : la **traçabilité et la provenance** des matériaux et composants, qui est la version physique du problème de chaîne d'approvisionnement du chapitre 9 ; et la **contrefaçon** de composants, dont la détection exige des moyens d'analyse que peu d'acheteurs possèdent.

**Cas de panne.** Un changement de fournisseur pour un composant secondaire, jugé équivalent sur sa fiche technique, introduit une différence de composition mineure. Les pièces passent tous les contrôles de réception. Après plusieurs mois en service, dans des conditions de température et d'humidité particulières, une corrosion apparaît. Le défaut est détecté chez les clients, sur une population dispersée, et son origine remonte à un changement documenté nulle part comme significatif. **Coût de la non-qualité détectée tard**, chapitre 24 — et illustration de ce que « qualifié » veut dire.

🎓 **À ce stade, vous savez…** dire pourquoi on choisit un couple matériau-procédé et non un matériau ; opposer les modes de défaillance ductile et fragile ; situer le procédé additif dans le plan volume-complexité et expliquer pourquoi il n'a pas remplacé l'usine ; expliquer pourquoi resserrer une tolérance coûte de façon non linéaire ; distinguer abondance et disponibilité, et identifier le raffinage comme goulet ; énoncer les cinq écarts entre laboratoire et production ; expliquer le décalage temporel du recyclage.

---

## Où en est-on à la fin de 2026

*Section datée du 30 décembre 2026.*

**Le raffinage confirme son rôle de goulet.** Selon l'Agence internationale de l'énergie, la Chine réalise 91 % du raffinage mondial des terres rares.[^g11-raffinage] D'autres pays ouvrent des usines, avec des coûts estimés cinq à sept fois plus élevés.[^g11-couts] Le minerai existe ailleurs, et même en quantité. Ce sont les procédés, les autorisations et des décennies d'habitude industrielle qui manquent. La distinction entre mine et raffinerie, parfois présentée comme un détail technique, explique donc une bonne partie de l'actualité.

**Les restrictions remontent vers les produits finis.** Depuis le 29 décembre 2026, la Chine soumet à licence l'exportation de certains robots, d'articulations et de mains robotiques.[^g11-robots] On ne contrôle plus seulement la matière. On contrôle ce que la matière permet de fabriquer, là où la valeur est la plus forte.

**La fabrication additive mûrit sans bruit.** Son marché a atteint 24,2 milliards de dollars en 2025, en hausse de près de 11 %.[^g11-wohlers] La partie la plus dynamique est celle des services, alors que les ventes de machines progressent peu.[^g11-services] L'industrie utilise mieux ce qu'elle possède. On est loin de l'imprimante dans chaque foyer, et tout à fait dans la zone que ce chapitre décrit : des pièces complexes, en petite série.

**Des laboratoires robotisés cherchent de nouveaux matériaux.** Des entreprises associent des modèles d'IA et des robots de chimie, avec des financements très importants.[^g11-labos] Une prudence s'impose, et elle vient des spécialistes eux-mêmes. Une annonce célèbre de matériaux « découverts » par un laboratoire autonome a été contestée : des composés présentés comme nouveaux étaient mal identifiés ou déjà connus.[^g11-doutes] Les cinq écarts de la section 11.7 restent entiers. Une machine qui essaie mille recettes par semaine accélère le premier pas, et les suivants gardent leur rythme.

**Le droit pousse à concevoir des objets démontables.** À partir de février 2027, le règlement européen impose que les batteries des appareils portables soient facilement remplaçables.[^g11-batteries] La recyclabilité dépendait surtout de la bonne volonté du fabricant. Elle devient un critère de conception, au même titre que la solidité ou le poids.

[^g11-raffinage]: S&P Global, [cinq points sur les terres rares](https://www.spglobal.com/energy/en/news-research/blog/metals/033126-rare-earths-unpacked-5-things-to-know-about-global-supply-chain-shakeup), mars 2026, d'après l'Agence internationale de l'énergie.
[^g11-couts]: Yahoo Finance, [la course aux terres rares lourdes hors de Chine](https://finance.yahoo.com/news/west-scrambles-fill-heavy-rare-081659104.html), 2026.
[^g11-robots]: The Robot Report, [la Chine contrôle ses exportations de robotique](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), décembre 2026.
[^g11-wohlers]: ASTM, [le rapport Wohlers 2026](https://www.astm.org/news/press-releases/wohlers-report-2026), 2026.
[^g11-services]: All3DP, [où se trouve la croissance de l'impression 3D](https://all3dp.com/4/the-3d-printing-market-just-hit-24-2b-but-the-growth-is-no-longer-where-you-think/), 2026.
[^g11-labos]: Nautilus, [les laboratoires autonomes et les nouveaux matériaux](https://nautil.us/self-driving-labs-will-revolutionize-how-new-materials-are-discovered-1287766), 2026.
[^g11-doutes]: Chemistry World, [des doutes sur les découvertes d'un laboratoire autonome](https://www.chemistryworld.com/news/new-analysis-raises-doubts-over-autonomous-labs-materials-discoveries/4018791.article), 2024.
[^g11-batteries]: Union européenne, [règlement 2023/1542 sur les batteries](https://eur-lex.europa.eu/eli/reg/2023/1542/oj), 2023.

---
