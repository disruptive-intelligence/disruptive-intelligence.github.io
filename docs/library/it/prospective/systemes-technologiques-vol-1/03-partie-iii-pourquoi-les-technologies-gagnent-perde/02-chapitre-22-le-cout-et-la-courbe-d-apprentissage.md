---
title: Chapitre 22 — Le coût et la courbe d'apprentissage
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - Partie III — Pourquoi les technologies gagnent, perdent ou stagnent
  - index.md
---

## 22.1 Décomposer un coût avant de le discuter

« C'est trop cher » n'est pas une analyse. La question utile est : *cher en quoi, et cette part peut-elle baisser ?*

Six postes suffisent à structurer presque n'importe quel coût industriel.

| Poste | Peut-il baisser ? | Par quel mécanisme |
|---|---|---|
| **Matière** | partiellement | substitution, réduction de quantité, recyclage — mais un plancher existe |
| **Énergie de fabrication** | oui | rendement de procédé, prix de l'énergie |
| **Main-d'œuvre** | oui | automatisation, apprentissage, délocalisation |
| **Capital amorti** | fortement | augmentation du volume sur le même outil |
| **Non-qualité** | fortement | amélioration du rendement de fabrication |
| **Frais fixes hors production** | oui | volume |

Cette décomposition a une vertu immédiate : elle vous dit **si une baisse de coût est plausible**. Un objet dont 70 % du coût est de la matière première ne baissera pas d'un facteur dix. Un objet dont 70 % du coût est du capital amorti et de la non-qualité peut baisser énormément, sans qu'aucune découverte scientifique soit nécessaire.

**Deux objets à cent euros.** Une bague contient 80 euros d'or, 15 euros de travail et 5 euros de frais. Même si l'atelier devenait parfait et gratuit, elle coûterait encore 80 euros. Une puce électronique contient 3 euros de matière, 50 euros d'amortissement d'usine et 25 euros de plaquettes jetées, le reste allant au travail et à l'énergie. Que l'usine double ses volumes et réduise ses rebuts, et le prix peut être divisé par deux. Les deux objets portent la même étiquette. Un seul des deux peut devenir bon marché, et la décomposition vous dit lequel sans que vous ayez besoin de connaître l'orfèvrerie ni l'électronique.

**Application immédiate.** Devant une promesse de baisse de coût, demandez la décomposition. Si personne ne peut la fournir, la promesse n'a pas de mécanisme, et le chapitre 7 vous a appris ce que vaut une régularité sans mécanisme.

## 22.2 Capital et coût marginal : deux économies opposées

Deux objets peuvent avoir le même coût moyen et se comporter de manière opposée.

**Économie dominée par le coût marginal.** Chaque unité supplémentaire coûte à peu près autant que la précédente. La production est flexible, le risque est faible, mais le volume n'apporte pas grand-chose. Beaucoup d'activités artisanales et de services entrent dans cette catégorie.

**Économie dominée par le capital.** L'essentiel du coût est engagé avant la première unité : usine, outillage, qualification, développement. Le coût unitaire dépend alors presque entièrement du volume sur lequel on amortit. C'est le cas des semi-conducteurs, de l'automobile, de l'aéronautique, du médicament.

Trois conséquences majeures découlent de cette seconde structure, et elles gouvernent une grande partie de ce cours.

**Le volume devient une arme.** Celui qui produit plus amortit mieux, donc vend moins cher, donc produit plus. Nous retrouverons cette boucle en 22.3.

**Le taux d'utilisation devient critique.** Une usine à moitié pleine produit à un coût unitaire très supérieur. C'est pourquoi les industries capitalistiques préfèrent souvent baisser leurs prix plutôt que réduire leur cadence.

Voici l'effet en chiffres. Une usine coûte 100 millions d'euros par an, qu'elle tourne ou non, et chaque pièce demande 10 euros de matière. À pleine capacité, soit dix millions de pièces, l'unité revient à 20 euros. À moitié pleine, elle revient à 30 euros. Le directeur préférera donc vendre à 15 euros plutôt que de fermer une ligne : il perd de l'argent sur le papier, mais chaque pièce vendue rapporte 5 euros de plus qu'elle ne coûte à produire. Si tous ses concurrents raisonnent de même, les prix s'effondrent et y restent longtemps. Les épisodes de surcapacité dans l'acier, les panneaux solaires ou les mémoires d'ordinateur ont tous cette mécanique.

**Le risque change de nature.** Il faut engager le capital avant de savoir si la demande existe. C'est la raison pour laquelle la condition ⑤ du chapitre 3 — la demande — n'est pas une préoccupation de commercial mais une condition technique de faisabilité : sans visibilité sur la demande, personne ne construit l'usine, et sans usine, le coût ne baisse jamais.

## 22.3 La loi de Wright

En 1936, l'ingénieur aéronautique Theodore Wright publie une observation faite sur la production d'avions : à chaque doublement du nombre cumulé d'unités produites, le coût unitaire baisse d'un pourcentage à peu près constant — de l'ordre de 15 % dans son cas.

Ce pourcentage s'appelle le **taux d'apprentissage**. La variable explicative n'est pas le temps, ni l'effort de recherche : c'est la **production cumulée**.

**Statut de cette relation.** Régularité empirique, au sens du chapitre 7. Ni loi physique, ni heuristique vague. Elle repose sur une base de données publique constituée à l'Institut de Santa Fe couvrant plus de cinquante technologies sur des décennies, et elle a fait l'objet de travaux statistiques sérieux, notamment ceux de Farmer et Lafond (2016) sur sa capacité prédictive. Elle décrit bien, elle prédit correctement en moyenne, et elle comporte une dispersion réelle qu'il ne faut pas masquer.

**Le cas canonique : le photovoltaïque.** Sur plus de quatre décennies, le prix des modules a baissé d'environ 20 % à chaque doublement de la capacité cumulée installée, passant de l'ordre de 100 dollars par watt au milieu des années 1970 à moins d'un dollar par watt, soit une baisse de plus de 99 %. ⏱ C'est ce mécanisme que les projections évoquées au chapitre 1 n'intégraient pas correctement : en supposant un taux d'apprentissage trop faible, on obtient mécaniquement, sur vingt ans, un écart d'un ordre de grandeur.

**Refaisons ce calcul.** Un prix de 106 dollars par watt en 1976 et de 38 cents en 2019, en monnaie constante, donnent une division par 280.[^g22-owid] Entre les deux dates, la capacité cumulée a été multipliée par près de deux millions, soit environ vingt et un doublements. Si chaque doublement retire un cinquième du prix, il en reste 0,8 multiplié vingt et une fois par lui-même, c'est-à-dire un peu moins de 1 %. L'ordre de grandeur correspond. Une régularité tient donc sur plus de quarante ans, à travers des crises, des changements de pays producteurs et plusieurs générations d'usines. Peu de relations économiques peuvent en dire autant.

**Un cas qui apprend la prudence : le lithium-ion.** Ziegler et Trancik ont réexaminé en 2021 les données de coût des batteries lithium-ion et relevé que la littérature antérieure rapportait des taux d'apprentissage allant d'environ 14 % à 30 % selon les sources, leurs propres estimations se situant autour de 20 à 27 % selon le périmètre retenu. Cette dispersion n'est pas anecdotique : appliquée sur plusieurs doublements, elle produit des projections qui diffèrent de plus d'une décennie sur la date d'atteinte d'un seuil de prix donné.

**Ce qu'il faut en retenir.** Le mécanisme est robuste ; le paramètre ne l'est pas. Annoncer « le coût suivra la loi de Wright » est une affirmation utile ; annoncer « donc le prix sera de X en 2035 » masque une incertitude qui se compte en années.

**L'écart entre deux taux, rendu visible.** Un produit coûte 100 euros. Sa production cumulée doublera cinq fois en dix ans. Avec un taux de 15 %, il coûtera 44 euros. Avec 20 %, 33 euros. Avec 27 %, 21 euros. Un taux un peu différent, que personne ne peut trancher aujourd'hui, fait plus que doubler le prix d'arrivée. Toute prévision honnête devrait donc présenter une fourchette. Quand on vous donne un seul chiffre, demandez quel taux il cache.

**La régularité vient de rencontrer un accroc.** En 2026, le prix moyen des packs de batteries a augmenté de 5 % en monnaie constante, pour atteindre 117 dollars par kilowattheure. C'est seulement la deuxième hausse annuelle depuis le début du suivi, en 2010. Le stockage stationnaire a pris 23 %, alors que les packs européens ont encore reculé de 4 %.[^g22-bnef] La production cumulée, elle, n'a jamais cessé de croître. L'apprentissage a donc continué, et les métaux, la demande et les droits de douane ont tiré le prix dans l'autre sens. Il faut distinguer le coût, qui dépend du savoir-faire, et le prix, qui dépend aussi du marché du moment. La loi de Wright décrit le premier sur de longues périodes. Elle ne garantit rien sur le second d'une année à l'autre.

**Pourquoi ça marche.** Trois mécanismes concourent, et ils se distinguent des simples économies d'échelle. L'apprentissage des opérateurs et des ingénieurs de procédé. L'amélioration incrémentale de la conception, guidée par ce qu'on observe en produisant. Et l'amélioration du rendement de fabrication — le paramètre du chapitre 10, qui à lui seul peut transformer l'économie d'un produit.

> **P5 — La production est elle-même un mécanisme d'innovation : l'expérience cumulée fait souvent baisser les coûts plus fortement que la conception seule.**

## 22.4 Où la loi de Wright ne s'applique pas

C'est la partie la plus utile de ce chapitre, parce qu'elle est la moins souvent enseignée.

La loi de Wright suppose une production répétée d'objets similaires en quantité. Elle ne s'applique pas, ou mal, dans plusieurs situations reconnaissables.

**Les objets de très grande taille produits en très petit nombre.** Une centrale, un barrage, un grand ouvrage d'art, un lanceur à l'unité : la production cumulée reste faible, les unités diffèrent, et le site impose ses contraintes. On observe alors peu d'apprentissage, voire l'inverse.

**Les coûts qui ont augmenté avec l'expérience.** Plusieurs analyses relèvent des taux d'apprentissage négatifs sur certaines filières, notamment le nucléaire civil aux États-Unis et en France. **Cette affirmation est débattue** — sa portée générale est contestée par des travaux de périmètre plus large — et le chapitre 38.1 instruit la controverse. Ce qui n'est pas contesté est plus étroit et suffit ici : **dans aucun pays, ce régime de production n'a produit l'effondrement de coût observé sur les objets manufacturés en série.** Les explications avancées se recoupent : durcissement progressif des exigences réglementaires après incidents, conception spécifique à chaque site, perte de savoir-faire entre deux vagues de construction espacées de décennies, allongement des délais qui renchérit le financement. Le chapitre 29 reviendra sur le premier de ces facteurs, et le chapitre 24 sur le troisième.

**Ce que ce contre-exemple enseigne.** L'apprentissage n'est pas une propriété du temps ni de la technologie : c'est une propriété du **régime de production**. La même filière conçue en objets modulaires produits en série et conçue en ouvrages uniques n'a pas la même trajectoire de coût. C'est pourquoi la question « peut-on modulariser ? » est, dans beaucoup de domaines, une question de coût déguisée en question d'ingénierie.

**Les objets à forte composante de matière première.** Quand la matière domine le coût, l'apprentissage bute sur le prix de la matière, qui obéit à d'autres dynamiques.

**Le pain, le gâteau de mariage et la maison.** Un boulanger qui cuit deux cents baguettes par jour en aura fait un demi-million en huit ans, et chaque geste s'est affiné. Le même artisan réalise dix gâteaux de mariage par an, tous différents : son talent progresse, son coût beaucoup moins. Quant au maçon qui a bâti quatre maisons sur quatre terrains différents, avec quatre équipes, il redécouvre chaque fois le sol, la pente et le voisinage. Ces trois personnes sont également compétentes. Elles ne travaillent pas dans le même régime de production.

**Le test pratique.** Devant une projection de baisse de coût, posez trois questions : *combien d'unités identiques seront produites ? qui les produit, de façon répétée ? et quelle part du coût est réellement soumise à l'apprentissage ?*

## 22.5 La courbe ne s'amorce pas toute seule

Voici le paradoxe central de ce chapitre, et il explique un nombre considérable d'échecs.

Le coût baisse avec le volume cumulé. Mais le volume ne vient que s'il existe des acheteurs. Et au début, le prix est prohibitif pour le marché visé. La technologie est donc **prisonnière de son propre coût** : elle a besoin de production pour devenir abordable, et d'être abordable pour être produite.

```text
   coût élevé → pas de demande → pas de volume → pas d'apprentissage → coût élevé
```


Trois sorties existent, et une seule est passive.

**La niche à haute tolérance au coût.** Un domaine où l'on paie très cher un gain marginal : spatial, défense, médical, recherche, compétition, luxe. Ces clients ne sont pas un marché final, ils sont une **rampe d'accès** : ils financent les premiers doublements. Le photovoltaïque a suivi ce chemin, ses premières applications significatives étant des sites isolés et des usages spatiaux, avant tout marché de masse.

**La demande créée par décision publique.** Norme contraignante, obligation d'achat, tarif garanti, commande publique. Le mécanisme est celui de la deuxième boucle du chapitre 3, et il est traité au chapitre 28. Il fonctionne — c'est un fait observable — et il échoue quand la demande garantie s'interrompt avant que la boucle de coût soit auto-entretenue.

**Le capital patient.** Un investisseur accepte de financer des années de production déficitaire en pariant sur l'atteinte du seuil. C'est la voie la plus risquée et la plus dépendante des conditions de financement.

**Conséquence analytique.** Devant une technologie chère, la question n'est pas « quand sera-t-elle abordable ? » mais **« quelle est sa rampe d'accès ? »**. Si aucune des trois sorties n'est identifiable, la baisse de coût n'a pas de chemin, quelle que soit la qualité de la technologie.

## 22.6 Quand la courbe s'arrête

Une courbe d'apprentissage ne descend pas indéfiniment. Trois planchers apparaissent, et savoir lequel approche est une information de grande valeur.

**Le plancher matière.** Le coût ne peut pas descendre sous celui des matériaux consommés. Quand ce plancher approche, la seule voie restante est de réduire la quantité de matière ou de la remplacer, ce qui est un problème de conception, pas de production.

**Le plancher de composition.** Quand un composant devient très bon marché, il cesse de dominer le coût du système. La baisse du prix du module photovoltaïque a ainsi déplacé le coût vers l'installation, la structure, l'onduleur, le raccordement et le foncier — postes qui suivent des dynamiques bien plus lentes. **Poursuivre la baisse du composant ne change alors presque plus le coût final.** C'est un déplacement de goulet, au sens du chapitre 32.

**Les proportions changent sans qu'on s'en aperçoive.** Une installation solaire domestique coûtait 10 000 euros, dont 6 000 de panneaux. Les panneaux ont été divisés par dix et ne pèsent plus que 600 euros. L'installation revient donc à 4 600 euros. Si le prix des panneaux est encore divisé par deux, le client économise 300 euros, soit moins de 7 %. Une journée d'installateur en moins lui en ferait gagner autant. L'innovation utile a quitté le laboratoire : elle se trouve désormais dans la fixation, le câblage, les démarches et le déplacement.

**Le plancher physique.** Certaines contraintes du chapitre 8 fixent une limite : un rendement ne dépasse pas 100 %, une quantité de matière ne descend pas sous ce qu'exige la fonction.

**Le signal à surveiller.** Quand la part du composant dans le coût système passe sous le tiers, l'attention doit se déplacer. Continuer à suivre le prix du composant devient une erreur d'analyse — vous suivez une variable qui ne commande plus rien.

## 22.7 Coût unitaire, coût total, coût système

Trois niveaux de coût, trois conclusions possibles sur le même objet.

**Le coût d'acquisition** — le prix affiché. C'est celui qui circule et le moins informatif.

**Le coût total de possession** — acquisition, énergie, maintenance, pièces, formation, immobilisation, fin de vie. Il inverse fréquemment les classements. Un objet plus cher à l'achat et moins cher à l'usage gagne dans les mains d'un acheteur qui raisonne sur dix ans, et perd face à un acheteur qui raisonne sur son budget annuel — ce qui explique pourquoi la structure de décision de l'acheteur fait partie de l'analyse technologique.

**Le coût système** — ce que l'adoption impose au reste de l'ensemble. Une source d'électricité intermittente et bon marché peut exiger du stockage, du réseau supplémentaire et des moyens de secours, dont le coût n'apparaît pas dans son prix de production. Symétriquement, une technologie plus chère mais qui supprime une infrastructure entière peut être moins coûteuse au niveau système.

**Le même calcul pour une imprimante.** La première coûte 60 euros et ses cartouches reviennent à 10 centimes par page. La seconde coûte 200 euros et sa page revient à 2 centimes. À trois mille pages, la première a coûté 360 euros et la seconde 260. À cinq cents pages, le classement est inversé. L'étiquette du magasin ne contient aucun de ces nombres. Et si la seconde exige qu'on refasse l'installation électrique du bureau, un troisième calcul commence.

**La règle :** ne jamais comparer deux technologies au même niveau de coût sans vérifier que le périmètre est identique. Les comparaisons les plus trompeuses de tout le débat technologique viennent d'un simple décalage de périmètre.

🗣 **Vocabulaire de réunion**

| Ce que vous entendez | Ce que cela signifie probablement | La question à poser |
|---|---|---|
| « Les coûts vont s'effondrer » | extrapolation, souvent sans mécanisme | quelle part du coût baisse, et par quel mécanisme ? |
| « On atteindra la parité en 20XX » | projection sensible au taux d'apprentissage retenu | quel taux avez-vous pris, et que donne-t-il à ±5 points ? |
| « C'est moins cher que l'alternative » | comparaison de coûts d'acquisition | à quel périmètre — acquisition, possession, ou système ? |
| « Il suffit d'industrialiser » | suppose la rampe d'accès résolue | qui achète les premières unités, et à quel prix ? |
| « On a des économies d'échelle » | souvent confondu avec l'apprentissage | échelle sur le même outil, ou apprentissage par production cumulée ? |

🧪 **Lab 11 — Trajectoire de coût**

**Objectif.** Évaluer la plausibilité d'une baisse de coût annoncée.
**Durée.** 75 minutes. **Difficulté.** 3/3. **Prérequis.** Chapitres 5, 11, 22.
**Contexte.** Deux technologies vous sont présentées avec une projection de coût à dix ans : l'une est un objet manufacturé produit en série, l'autre un ouvrage de grande taille construit à quelques exemplaires.
**Travail demandé.** (a) Décomposer les deux coûts selon les six postes de 22.1. (b) Dire pour chacune si la loi de Wright s'applique, et justifier par le régime de production. (c) Pour celle où elle s'applique, calculer l'effet de deux taux d'apprentissage distants de 5 points sur dix ans, et commenter l'écart obtenu. (d) Identifier la rampe d'accès de chacune, ou son absence. (e) Identifier le plancher que chacune atteindra en premier.
**Livrable.** Deux pages, calculs apparents.
**Éléments attendus.** En (c), l'écart obtenu doit surprendre : c'est le but de la question. En (b), la réponse attendue pour l'ouvrage est que la loi ne s'applique pas — mais une copie qui argumente qu'elle s'appliquerait en cas de modularisation et de série a parfaitement compris le mécanisme et vaut mieux qu'une copie qui se contente de conclure par la négative. En (d), l'absence de rampe d'accès est une conclusion valide et souvent la bonne.

🎓 **À ce stade, vous savez…**

* décomposer un coût en six postes et dire lesquels peuvent baisser, et par quel mécanisme ;
* distinguer une économie dominée par le capital d'une économie dominée par le coût marginal ;
* énoncer la loi de Wright, son statut de régularité empirique, et la sensibilité des projections au taux retenu ;
* reconnaître les régimes de production où elle ne s'applique pas, et pourquoi ;
* identifier la rampe d'accès d'une technologie chère, ou constater son absence ;
* repérer les trois planchers et savoir quand cesser de suivre le prix d'un composant ;
* refuser une comparaison de coûts dont les périmètres diffèrent.

**Ce que vous ne savez pas encore :** ce qui se passe quand le coût a baissé et que personne n'achète. C'est l'objet du chapitre 23.

---

## Où en est-on à la fin de 2026

*Section datée du 30 décembre 2026.*

**Deux courbes célèbres ont fléchi la même année.** Les batteries ont renchéri, comme on vient de le voir. Dans le solaire, la baisse du prix des modules s'est interrompue et les installations mondiales pourraient reculer en 2026, pour la première fois depuis 2018.[^g22-solaire] Le recul viendrait surtout de Chine, où la manière de rémunérer les nouvelles centrales a changé. Dans les deux cas, on trouve la même explication que dans ce chapitre : une régularité industrielle vit au milieu de décisions politiques et de marchés de matières qu'elle ne commande pas.

**Faut-il en conclure que l'apprentissage est terminé ?** Rien ne l'indique. Le monde a posé 690 gigawatts de panneaux en 2025, davantage que dans toute son histoire jusqu'à la fin des années 2010.[^g22-pvps] Une année de hausse ne suffit pas à invalider une tendance de quarante ans, pas plus qu'une année de baisse ne l'aurait prouvée. L'information utile est plus modeste : les projets dont l'équilibre supposait une baisse continue du prix sont maintenant fragiles, et ceux qui avaient prévu une marge ne le sont pas.

**Ce qu'il faut surveiller.** La part des matières dans le coût d'un pack, l'utilisation réelle des usines, et la proportion de batteries au fer, moins chères, qui a tenu les prix vers le bas dans l'automobile. Ces trois mesures annoncent la suite mieux que le prix moyen, qui mélange des produits, des pays et des clients très différents.

[^g22-owid]: Our World in Data, [les courbes d'apprentissage, avec le calcul détaillé pour le solaire](https://ourworldindata.org/learning-curve).
[^g22-bnef]: list.solar, [l'enquête 2026 de BloombergNEF sur le prix des batteries](https://list.solar/news/bnef-battery-pack-prices-2026-117-kwh/), décembre 2026.
[^g22-solaire]: pv magazine, [vers une première baisse annuelle des installations solaires depuis 2018](https://pv-magazine.com/2026/11/16/global-solar-additions-set-to-fall-for-first-time-since-2018), novembre 2026.
[^g22-pvps]: pv magazine, [690 gigawatts solaires ajoutés en 2025](https://pv-magazine-usa.com/2026/09/28/global-solar-additions-hit-690-gw-in-2025/), septembre 2026.

---
