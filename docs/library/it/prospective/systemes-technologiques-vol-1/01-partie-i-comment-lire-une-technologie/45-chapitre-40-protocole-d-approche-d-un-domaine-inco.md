---
title: Chapitre 40 — Protocole d'approche d'un domaine inconnu
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - Partie I — Comment lire une technologie
  - index.md
---

Vous avez appliqué la méthode à des cas préparés, dans un ordre choisi, avec les instruments désignés à chaque étape. Ce chapitre supprime ces aides.

Il fournit un **protocole en onze étapes**, applicable à n'importe quel domaine technologique, puis le déroule intégralement sur un sujet dont ce volume n'a jamais parlé.

C'est le vrai examen de ce cours. Si vous savez faire cela, la carte de la Partie II devient secondaire — vous pouvez en construire une pour n'importe quel domaine.

---

## 40.1 Le protocole

🖼 **SCHÉMA — Le protocole en onze étapes.** Trois blocs se suivent : on établit l'objet, puis la trajectoire, puis les limites de sa propre analyse.

```mermaid
flowchart TB
  A["<b>Établir l'objet</b><br/>1. Quel objet ? (ch. 2)<br/>2. Quel mécanisme ? (ch. 8)<br/>3. Quels ordres de grandeur ? (ch. 5)<br/>4. Quelles contraintes ? (ch. 20)<br/>5. Quelle preuve ? (ch. 6)"]
  B["<b>Établir la trajectoire</b><br/>6. Quelle condition bloque ? (ch. 3)<br/>7. Et à grande échelle ? (ch. 31)<br/>8. Quel écosystème ? (ch. 26)<br/>9. Quelles alternatives ? (ch. 23, 27)"]
  C["<b>Délimiter l'analyse</b><br/>10. Ce que j'ignore (ch. 4)<br/>11. Ce qui me ferait réviser (ch. 4)"]
  A --> B
  B --> C
  C -.->|au réexamen| A
```




| Étape | Question | Instrument |
|---|---|---|
| 1 | De quel objet parle-t-on ? | échelle d'abstraction (ch. 2) |
| 2 | Quel est le mécanisme minimal suffisant ? | ch. 8 et familles pertinentes |
| 3 | Quels sont les ordres de grandeur ? | ch. 5 |
| 4 | Quelles contraintes dominent ? | les cinq murs (ch. 20.2) |
| 5 | Quelle preuve existe, et de quel échelon ? | ch. 6 |
| 6 | Quelle condition bloque aujourd'hui ? | neuf conditions (ch. 3) |
| 7 | Que change le passage à l'échelle ? | ch. 31 |
| 8 | Quel écosystème est nécessaire ? | ch. 26 |
| 9 | Quelles sont les alternatives en place ? | ch. 23, ch. 27 |
| 10 | Que sais-je, qu'est-ce que j'ignore ? | ch. 4.5 |
| 11 | Qu'est-ce qui me ferait réviser ? | ch. 4.4 |

**Trois règles d'usage.**

**L'ordre compte.** Les étapes 1 à 5 établissent de quoi on parle ; 6 à 9 établissent ce qui gouverne la trajectoire ; 10 et 11 délimitent votre analyse. Sauter les premières pour aller directement à la sixième produit une réponse dans le domaine que vous connaissez déjà — le biais du chapitre 3.5.

**Toutes les étapes n'ont pas le même poids selon les cas.** Certaines se règlent en une phrase. Le travail consiste à identifier celles qui décident.

**Les étapes 10 et 11 ne sont pas facultatives.** Une analyse sans elles n'est pas une analyse — chapitre 1.6.

## 40.2 Trois niveaux d'effort

Le protocole se décline selon le temps disponible.

| Niveau | Durée | Étapes | Produit |
|---|---|---|---|
| **Rapide** | 15 minutes | 1, 3, 6, 11 | savoir si le sujet mérite du temps |
| **Standard** | une demi-journée | toutes, sommairement | une note d'une page défendable |
| **Approfondi** | plusieurs jours | toutes, avec recherche documentaire | un dossier avec sources et chronologie conditionnelle |

**Le niveau rapide, en conditions réelles.** On vous transmet un article intitulé « Une peinture qui refroidit les bâtiments sans électricité ». Étape 1 : c'est un matériau, donc une brique, et la capacité promise est de réduire la chaleur absorbée par un toit. Étape 3 : le soleil apporte jusqu'à mille watts par mètre carré, et une surface très blanche peut en renvoyer la plus grande partie ; l'ordre de grandeur est donc plausible. Étape 6 : la peinture se salit, et l'effet dépend de l'entretien ; en hiver, elle prive aussi le bâtiment d'un peu de chaleur. Étape 11 : des mesures sur trois étés, sur un vrai toit, avec la poussière. En un quart d'heure, vous savez que l'idée est physiquement solide, que le mot « refroidit » demande une vérification et que la bonne question porte sur la troisième année.

**Le niveau rapide est le plus utilisé et le plus sous-estimé.** Quatre questions suffisent à écarter la majorité du bruit technologique : de quel objet parle-t-on, quels ordres de grandeur, quelle condition bloque, et qu'est-ce qui me ferait changer d'avis.

---

## 40.3 Déroulé complet : le dessalement de l'eau de mer

Aucun chapitre de ce volume n'a traité ce sujet. Vous n'avez que le protocole.

### Étape 1 — De quel objet parle-t-on ?

**Le dessalement** est un ensemble de procédés visant à produire de l'eau douce à partir d'eau salée.

Application de l'échelle d'abstraction :

* la **membrane** est une brique ; la pompe haute pression, le dispositif de récupération d'énergie également ;
* **produire de l'eau douce à partir d'eau de mer** est une capacité ;
* une **usine de dessalement** est une plateforme ;
* un **système d'approvisionnement en eau** incluant captage, traitement, stockage, distribution et rejet est un système ;
* « **sécurité hydrique** » est un récit — un cadrage qui recouvre le dessalement, la réutilisation des eaux usées, la réduction des fuites, la sobriété et le transfert.

**Ce que cette étape produit déjà.** Le dessalement n'est pas en concurrence avec « rien » : il est en concurrence avec les autres réponses du même cadrage. L'étape 9 y reviendra, et c'est déjà une orientation d'analyse.

**Sous-distinction utile.** Deux grandes familles de procédés coexistent : les procédés **thermiques**, qui évaporent puis condensent, et les procédés **membranaires**, qui forcent l'eau à traverser une membrane sous pression. Cette distinction relève du niveau brique et déterminera la suite.

**Une phrase pour contrôler cette première étape.** Essayez de finir : « Il s'agit d'un moyen de ___, qui remplacerait ___ pour ___. » Ici : « Il s'agit d'un moyen de produire de l'eau douce, qui remplacerait ou compléterait les nappes et les rivières pour une ville côtière. » Si vous ne parvenez pas à remplir le deuxième blanc, l'étape 9 sera difficile. S'il vous est impossible de remplir le troisième, vous avez probablement affaire à un récit.

### Étape 2 — Le mécanisme minimal suffisant

**Le problème physique.** Séparer le sel de l'eau n'est pas gratuit : l'eau salée est un mélange, et séparer un mélange demande du travail. C'est une conséquence directe du chapitre 8.1 — un système désordonné ne s'ordonne pas spontanément.

**Le procédé thermique.** On chauffe pour évaporer, on condense la vapeur. La consommation est dominée par la chaleur nécessaire à l'évaporation, ce qui est considérable. Le chapitre 8.1 nous dit aussitôt quelque chose d'utile : **cela suppose une source de chaleur, et une chaleur de basse valeur peut suffire** — donc ce procédé a du sens là où de la chaleur résiduelle est disponible, et peu ailleurs.

**Le procédé membranaire.** L'eau de mer exerce contre une membrane semi-perméable une pression osmotique naturelle qui s'oppose au passage de l'eau pure. En appliquant une pression supérieure, on force l'eau à traverser en laissant le sel derrière. C'est l'osmose inverse.

**Ce que le chapitre 8 permet immédiatement de déduire :**

* il existe un **minimum thermodynamique** de travail, indépassable, quel que soit le progrès technique ;
* ce minimum **augmente avec la salinité** de l'eau traitée ;
* et il augmente avec le **taux de récupération** — plus on extrait d'eau douce d'un volume donné, plus le résidu se concentre, plus la pression nécessaire monte.

Ce dernier point est important et il n'est pas évident. Il signifie qu'**il existe un arbitrage entre la quantité d'eau extraite et l'énergie dépensée par mètre cube** : chercher à extraire davantage coûte plus, par unité produite.

### Étape 3 — Les ordres de grandeur

C'est ici que l'analyse devient tranchante.

| Grandeur | Valeur | Statut |
|---|---|---|
| Minimum thermodynamique, eau de mer standard, récupération 50 % | environ 1,06 kWh/m³ | 🧱 loi physique |
| Minimum « idéal » réaliste, pertes de pompe et de récupération incluses | environ 1,5 à 1,6 kWh/m³ | 🧱 |
| Osmose inverse moderne, boucle membranaire seule | environ 2 à 2,5 kWh/m³ | ⏱ |
| Usine complète, prétraitement et post-traitement inclus | environ 3 à 4,5 kWh/m³ | ⏱ |
| Record démontré sur unité de démonstration (2 500 m³/jour, 2025) | 1,794 kWh/m³ sur la boucle | ⏱ |
| Traitement conventionnel d'eau de surface, à titre de comparaison | environ 0,4 à 0,5 kWh/m³ | ⏱ |

**Trois conclusions immédiates.**

**Le procédé fonctionne déjà près de sa limite physique.** L'écart entre le minimum thermodynamique et la boucle membranaire moderne est d'un facteur deux environ, et la pression appliquée dans les installations récentes n'excède que de 10 à 20 % la pression osmotique du concentrat. **Il n'y a pas de facteur dix à gagner.** C'est une information décisive, obtenue en trois lignes.

**L'écart entre la boucle et l'usine complète est considérable.** Le procédé membranaire lui-même ne représente qu'une partie de la consommation ; le reste vient du prétraitement, du post-traitement et du pompage. **Le progrès sur la membrane ne se traduit donc pas proportionnellement au niveau du système** — c'est exactement le plancher de composition du chapitre 22.6.

**Le dessalement reste bien plus coûteux en énergie que le traitement d'une eau douce disponible** — un facteur de l'ordre de six à dix. Cela ne le disqualifie pas ; cela indique qu'il n'a de sens que là où l'alternative n'existe pas ou est plus chère.

**Application du chapitre 6.** Le record cité est obtenu sur une unité de démonstration de 2 500 m³/jour, sur la boucle membranaire, dans des conditions données — température, salinité, taux de récupération de 40 %. C'est une démonstration réelle et vérifiée, à un échelon précis de l'échelle des preuves. **Ce n'est pas la consommation d'une usine complète, et une unité de démonstration n'est pas une installation de grande capacité.** Le chiffre est vrai et il ne dit pas ce qu'on lui fait dire.

**Ordre de grandeur à l'échelle d'un système.** Une ville d'un million d'habitants consommant de l'ordre de 150 litres par personne et par jour a besoin d'environ 150 000 m³/jour. À 3,5 kWh/m³, cela représente environ 525 MWh par jour, soit une puissance moyenne d'environ 22 MW en continu. **Ce n'est pas négligeable et ce n'est pas prohibitif** — c'est l'ordre de grandeur d'une installation industrielle, pas d'une centrale nationale. Un calcul de cinq lignes vient de calibrer tout le débat.

**L'ordre de grandeur, vérifié sur une usine réelle.** À Dubaï, le site de Hassyan doit produire 180 millions de gallons impériaux par jour, soit environ 820 000 mètres cubes. Sa première phase était réalisée à 90 % au début de 2026, et son achèvement est attendu au premier trimestre 2027.[^g40-hassyan] Appliquons notre règle, avec 3 à 3,5 kilowattheures par mètre cube : il lui faudra de 100 à 120 mégawatts en permanence, soit la consommation d'un grand centre de données. Le prix convenu en 2023 était de 0,365 dollar par mètre cube.[^g40-tarif] À trois kilowattheures par mètre cube, une électricité à quatre cents le kilowattheure représenterait déjà un tiers de ce prix. Notre conclusion de l'étape 6 se devine donc avant même d'y arriver : celui qui dispose d'une électricité bon marché produit une eau bon marché.

### Étape 4 — Les contraintes dominantes

Application des cinq murs du chapitre 20.2 :

**Incertitude et bruit** — peu déterminant ici.

**Coût du déplacement** — déterminant. L'eau est lourde et l'usine est nécessairement sur la côte. Transporter l'eau vers l'intérieur des terres et en altitude coûte de l'énergie, parfois davantage que la production elle-même. **Le dessalement est une technologie géographiquement contrainte.**

**Rendement de production** — déterminant sous une forme spécifique : le **colmatage** des membranes. Toute membrane traitant de l'eau de mer accumule des dépôts organiques, biologiques et minéraux. Cela impose un prétraitement, des nettoyages, et un remplacement périodique des membranes. **C'est une durée de vie qui se compte en cycles et en heures de fonctionnement**, au sens du chapitre 8.3.

**Dissipation** — indirect : la consommation électrique est le principal poste de coût d'exploitation.

**Défaillance silencieuse** — présente. Une membrane partiellement dégradée laisse passer davantage de sel sans que le débit s'effondre : la production continue, la qualité baisse. **Sans mesure de conductivité en continu, rien ne l'indique.** Prévu par le chapitre 14.8.

**Une contrainte que les cinq murs ne couvrent pas :** le rejet du concentrat. L'usine produit de l'eau douce et un résidu salin plus concentré, chaud et chargé de réactifs de prétraitement. Son rejet en mer a des effets locaux. **C'est une externalité au sens du chapitre 31.4, et elle croît proportionnellement à la production.**

### Étape 5 — La preuve disponible

Application du chapitre 6.1. Le dessalement se situe très haut sur l'échelle des preuves : des installations de très grande capacité fonctionnent depuis des décennies, dans plusieurs pays, avec des données d'exploitation publiées, des clients payants et une industrie constituée.

**Ce n'est pas une technologie émergente.** C'est une technologie industrielle mature. Les conditions ① à ③ sont acquises sans réserve, et la condition ⑥ également.

**Ce que cela change à l'analyse :** les questions pertinentes ne portent pas sur la faisabilité mais sur le coût, la géographie, l'énergie et l'environnement. **Cette conclusion inverse l'intuition** qu'on pourrait avoir d'un sujet peu familier.

### Étape 6 — La condition bloquante

Parcours des neuf conditions :

| Condition | État |
|---|---|
| ① Principe | acquis |
| ② Démonstration | acquise |
| ③ Fiabilité | acquise |
| ④ Coût | **c'est ici** — dominé par l'énergie et le capital |
| ⑤ Demande | forte là où l'alternative manque, faible ailleurs |
| ⑥ Industrialisation | acquise |
| ⑦ Infrastructure | **variable** — raccordement électrique, réseau de distribution, exutoire |
| ⑧ Cadre | **contraignant** — autorisations environnementales, rejet du concentrat, prise d'eau |
| ⑨ Doctrine | acquise |

**La condition bloquante dominante est ④, et elle est doublement contrainte** : par un minimum thermodynamique dont on est proche, et par le coût de l'énergie et du capital.

**Conséquence analytique majeure.** Puisque le procédé fonctionne près de sa limite physique, **la baisse du coût du dessalement dépend davantage du coût de l'électricité que du progrès des membranes.** C'est un déplacement de goulet au sens du chapitre 32 : le verrou n'est plus dans la technologie de séparation, il est dans le système énergétique.

Cette conclusion est utilisable immédiatement : elle dit **quoi surveiller**.

**Ce que l'on aurait conclu en sautant les étapes.** Quelqu'un qui commence par l'étape 6 dira sans doute : « Il faut de meilleures membranes. » C'est la réponse d'un ingénieur, elle est naturelle, et le calcul de l'étape 3 la contredit : la membrane travaille déjà près de sa limite. Un financeur convaincu par cette réponse consacrerait dix ans à gagner quelques pour cent, alors qu'un contrat d'électricité en obtiendrait autant en une signature. L'ordre des étapes n'est pas une manie. Il protège contre la première idée.

### Étape 7 — Le passage à l'échelle

Application du chapitre 31.6.

**Ce qui devient rare :** l'énergie — calculée à l'étape 3 ; le foncier côtier ; et la capacité de raccordement électrique, avec les délais du chapitre 26.4.

**Ce qui devient impossible :** le rejet dilué. À petite échelle, le concentrat se disperse. À grande échelle, sur une côte peu brassée ou une mer fermée, la salinité locale augmente durablement. **Le passage à l'échelle change la nature du problème environnemental**, exactement comme l'annonçait P9.

**Ce qui apparaît :** la logistique des membranes usagées, la dépendance à des réactifs de prétraitement, et une dépendance politique — une population dont l'eau potable dépend d'installations électriques côtières.

**Ce qui se retourne :** un effet rebond possible au sens du chapitre 31.5. Une eau rendue disponible peut augmenter la demande — irrigation, industrie, urbanisation — au lieu de résoudre une pénurie. La question du chapitre 31.5 s'applique : *la demande est-elle saturée ?* Pour l'eau, dans les régions concernées, elle ne l'est généralement pas.

### Étape 8 — L'écosystème nécessaire

Application du chapitre 26. Compléments requis :

* **une source d'électricité fiable et abordable**, avec un raccordement dimensionné ;
* **un réseau de distribution** vers les usages, avec le coût de pompage évoqué à l'étape 4 ;
* **un exutoire** acceptable pour le concentrat ;
* **une filière de maintenance** : remplacement de membranes, approvisionnement en réactifs, compétences d'exploitation ;
* **un cadre d'autorisation** environnementale.

**Aucun de ces compléments n'est technologique**, et aucun n'appartient à l'exploitant de l'usine. Le chapitre 26.5 le prédisait.

### Étape 9 — Les alternatives en place

C'est l'étape que l'étape 1 avait annoncée, et elle est décisive.

Le dessalement ne se compare pas à l'absence d'eau. Il se compare à :

* **la réduction des fuites** dans les réseaux existants — souvent l'option la moins chère par mètre cube récupéré ;
* **la réutilisation des eaux usées traitées**, dont l'énergie nécessaire est inférieure car le point de départ est moins salé ;
* **le transfert** depuis une ressource distante, dont le coût est un coût de pompage et de génie civil ;
* **la gestion de la demande** — tarification, allocation, changement d'usage agricole.

**Le raisonnement du chapitre 23.2 s'applique intégralement :** l'acheteur compare au coût de l'alternative, augmenté du coût de bascule. **Le dessalement gagne là où les alternatives sont épuisées ou plus chères**, ce qui explique sa concentration géographique — régions côtières arides, îles, zones à forte densité sans ressource douce.

**Une ville, quatre options.** Un réseau perd 30 % de son eau dans des fuites. La ville distribue 100 000 mètres cubes par jour et songe à une usine de 20 000. Or réduire les pertes de 30 à 15 % rendrait déjà 15 000 mètres cubes, avec une énergie presque nulle et des travaux répartis dans toutes les rues. Voilà pourquoi l'usine est souvent choisie : elle se visite, elle s'inaugure et un seul chantier suffit. Les fuites réparées ne se voient pas. L'analyse doit donner les deux coûts par mètre cube, puis laisser au maire le soin de choisir en connaissance de cause.

**Point de méthode.** Une analyse qui aurait comparé le dessalement à « rien » aurait conclu à une technologie miraculeuse. La comparaison à l'alternative réelle donne une conclusion différente et juste : **une technologie mature, chère, géographiquement située, en concurrence avec des options souvent moins coûteuses.**

### Étape 10 — Ce que je sais, ce que j'ignore

**Ce que j'ai établi :**

* le procédé dominant fonctionne près de sa limite physique — pas de facteur dix ;
* le coût est dominé par l'énergie et le capital ;
* la baisse future dépend davantage du coût de l'électricité que du progrès membranaire ;
* la technologie est mature, la condition bloquante est ④, secondairement ⑦ et ⑧ ;
* le concentrat est une externalité qui croît avec l'échelle et devient limitante en milieu confiné ;
* l'analyse doit se faire par comparaison aux alternatives, non dans l'absolu.

**Ce que je n'ai pas établi :**

* le coût réel au mètre cube, qui dépend du site, du coût local de l'électricité, du capital et du taux d'utilisation ;
* la répartition entre les deux familles de procédés selon les contextes ;
* les effets locaux réels du rejet, qui dépendent de l'hydrodynamique du site ;
* l'état exact des technologies membranaires émergentes ;
* les cadres réglementaires applicables selon les juridictions.

**Ce que je ne saurai probablement jamais par cette méthode :** si telle région précise construira telle usine à telle date. Le chapitre 39.5 l'a établi : la méthode ne produit pas de calendrier.

### Étape 11 — Ce qui me ferait réviser

| Observation qui invaliderait | Ce qu'elle remettrait en cause |
|---|---|
| Consommation d'usine complète durablement sous 2 kWh/m³ | l'affirmation « proche de la limite » : cela signifierait que le prétraitement et le post-traitement ont été résolus |
| Procédé de séparation à minimum thermodynamique inférieur | la contrainte physique elle-même |
| Valorisation économique du concentrat | l'externalité deviendrait une ressource, changeant le bilan |
| Effondrement du coût de l'électricité locale | la condition bloquante ④ se desserrerait |
| Coût de la réutilisation des eaux usées passant sous celui du dessalement | l'analyse par alternatives basculerait |

**Point de réexamen proposé :** trois ans, ou immédiatement si l'un de ces signaux apparaît.

---

### La même analyse, en une page

Un protocole n'a d'utilité que si son résultat peut se lire vite. Voici la note que ce travail permet d'écrire.

> **Dessalement de l'eau de mer : note du 30 décembre 2026.**
>
> **Objet.** Une technologie industrielle éprouvée, qui produit de l'eau potable sur les côtes. Elle complète les ressources existantes et se compare d'abord aux fuites évitées et à la réutilisation des eaux usées.
>
> **Contrainte dominante.** Une usine complète consomme 3 à 4,5 kilowattheures par mètre cube. La physique interdit de descendre sous un peu plus d'un kilowattheure. Aucun gain majeur n'est à attendre du procédé.
>
> **Ce qui décide du coût.** Le prix de l'électricité, celui du capital et le taux d'utilisation. Suivre ces trois nombres est plus utile que suivre les annonces de nouvelles membranes.
>
> **Ce qui peut bloquer.** Le rejet de saumure dans une mer fermée, l'autorisation environnementale et le raccordement électrique.
>
> **Recommandation.** Chiffrer d'abord la réduction des fuites et la réutilisation. Si elles ne suffisent pas, étudier un site, en commençant par l'électricité et le rejet.
>
> **Ce que nous ignorons.** Le coût local réel et l'effet du rejet sur ce littoral.
>
> **Réexamen.** Dans trois ans, ou plus tôt si le prix local de l'électricité baisse nettement.

Tout y est : l'objet, la contrainte, la décision, l'ignorance et le rendez-vous. La note ne mentionne pas l'osmose, parce que le lecteur n'en a pas besoin pour décider. Vous la gardez en annexe, au cas où il demanderait d'où viennent les nombres.

## 40.4 Ce que ce déroulé démontre

Trois choses.

**La méthode fonctionne sur un domaine inconnu.** Les conclusions obtenues sont substantielles, défendables, et n'exigeaient aucune connaissance préalable du sujet — seulement le protocole et quelques recherches ciblées à l'étape 3.

**Les étapes décisives n'étaient pas les techniques.** L'étape 3 (ordres de grandeur) et l'étape 9 (alternatives) ont produit l'essentiel de l'analyse. L'étape 2 a suffi en quelques paragraphes. **C'est le résultat du chapitre 39.2, vérifié une fois de plus.**

**L'analyse est réfutable.** L'étape 11 nomme cinq observations qui la remettraient en cause. C'est ce qui la distingue d'une opinion documentée.

🎓 **À ce stade, vous savez…** dérouler un protocole en onze étapes sur un domaine inconnu ; calibrer votre effort selon trois niveaux ; identifier les étapes qui décident ; et produire une analyse dont vous pouvez énoncer les conditions de révision.

[^g40-hassyan]: Bureau des médias du gouvernement de Dubaï, [l'avancement de la première phase de Hassyan](https://www.mediaoffice.ae/en/news/2026/january/02-01/saeed-al-tayer-inspects-progress-on-the-first-phase), janvier 2026.
[^g40-tarif]: Gulf Business, [ACWA Power retenu pour l'usine de Hassyan](https://gulfbusiness.com/en/2023/dubai/dewa-selects-acwa-power-for-dubai-water-project), août 2023.

---
