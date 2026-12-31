---
title: Chapitre 21 — Stockage électrochimique
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VII — Alimenter (couche F)
  - index.md
---

Produire de l'électricité ne suffit pas. Il faut l'avoir au bon moment. Ce chapitre présente les façons de la garder, de la batterie du téléphone au lac de montagne.

Avant de comparer deux solutions, gardez en tête six questions. Combien d'énergie par kilo ? Combien par litre ? À quelle vitesse se remplit-elle et se vide-t-elle ? Combien de cycles supporte-t-elle ? Combien coûte chaque kilowattheure stocké ? Que se passe-t-il en cas d'accident ? Une technologie qui l'emporte sur l'une de ces questions perd presque toujours sur une autre. Une annonce qui n'en cite qu'une ne vous dit rien.

---

## ◆◆◆ Lithium-ion et ses chimies

*Couche : Alimenter · Nature : composant*

> **En clair.** C'est la batterie rechargeable de votre téléphone, de votre ordinateur et des voitures électriques. Le lithium, un métal très léger, y fait l'aller-retour entre deux électrodes. Il en existe plusieurs recettes, qui n'ont ni le même prix, ni la même durée de vie, ni la même sécurité.

C'est **la référence de comparaison de tout le domaine** — toute nouvelle technologie de stockage se juge par rapport à elle — et le terme désigne une famille et non un produit.

![Châssis de voiture électrique en coupe, avec les modules de batterie sous le plancher.](../../../../assets/frontieres-technologiques-vol-2-21-batterie-voiture.webp){ width="640" }

*La première Nissan Leaf en coupe, au salon de Tokyo de 2009. La batterie occupe le plancher. Crédit : Tennen-Gas, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nissan_Leaf_012.JPG), CC BY-SA 3.0.*

### Comment ça fonctionne

Des ions lithium se déplacent d'une électrode à l'autre à travers un électrolyte, tandis que les électrons empruntent le circuit extérieur : c'est ce déplacement d'électrons qui constitue le courant utile. La charge inverse le processus.

**Les chimies diffèrent par le matériau d'électrode positive**, et cette différence commande tout le compromis. Certaines privilégient l'énergie massique, au prix d'une durée de vie moindre, d'un coût supérieur et de matériaux plus contraints. D'autres privilégient la durée de vie, la sécurité thermique et le coût, au prix d'une densité énergétique inférieure — ce qui les rend adaptées au stationnaire et aux usages où la masse importe peu.

| Recette | Ce que contient l'électrode positive | Point fort | Point faible |
|---|---|---|---|
| NMC | nickel, manganèse, cobalt | beaucoup d'énergie par kilo | coût, métaux critiques, sécurité plus délicate |
| NCA | nickel, cobalt, aluminium | beaucoup d'énergie et de puissance | mêmes défauts |
| LFP | lithium, fer, phosphate | robuste, durable, moins chère, plus sûre | plus lourde, moins à l'aise par grand froid |
| LMFP | la même, avec du manganèse | un peu plus d'énergie que la LFP | plus récente |

L'électrode négative est presque toujours en **graphite**, parfois mêlé de silicium pour stocker davantage.

### Ce qui use une batterie

**Les interfaces.** C'est aux frontières entre électrodes et électrolyte que se produit l'essentiel des dégradations. Ce n'est pas le matériau actif qui vieillit d'abord, c'est la surface.

**Le cyclage.** Chaque cycle dégrade légèrement ; la durée de vie se compte en cycles, pas en années — c'est la fatigue au sens du volume 1.

**La température.** Le froid réduit temporairement les performances ; la chaleur accélère durablement la dégradation.

**La puissance de charge.** Charger vite dégrade davantage : c'est un arbitrage direct entre confort d'usage et durée de vie, et il est rarement présenté comme tel.

**L'emballement thermique.** Une dégradation locale échauffe, l'échauffement accélère la dégradation, et la boucle peut devenir incontrôlable. **C'est pourquoi la sécurité d'un pack est un problème de conception système** — détecter, isoler, refroidir, empêcher la propagation d'une cellule à ses voisines — et non un problème de chimie seule.

**Combien de temps cela dure-t-il ?** Une batterie qui supporte 1 500 cycles dans une voiture de 400 kilomètres d'autonomie représente en théorie 600 000 kilomètres, bien plus que la vie du véhicule. Dans un stockage qui se remplit et se vide chaque jour, les mêmes 1 500 cycles ne durent que quatre ans. Voilà pourquoi les deux marchés ne choisissent pas la même chimie, et pourquoi une batterie fatiguée pour la route peut encore servir à poste fixe, dans un usage doux.

**Recharger en dix minutes, un problème de poste électrique.** Faire passer une batterie de 75 kilowattheures de 10 à 80 % demande d'y verser environ 52 kilowattheures. En dix minutes, cela exige plus de 300 kilowatts. Dix bornes occupées en même temps réclament 3 mégawatts, soit la puissance d'une petite ville la nuit. La batterie peut être prête ; l'aire d'autoroute, elle, attend son raccordement.

### À quoi cela sert

Il est dans votre téléphone, votre ordinateur, les vélos et les voitures électriques, l'outillage sans fil et, de plus en plus, dans des conteneurs installés à côté des centrales solaires et des centres de calcul.

Il rend un appareil mobile sans câble, déplace de quelques heures une production solaire, stabilise un réseau en une fraction de seconde et assure le secours d'une installation.

### Ce qui bloque encore

**Les matériaux**, pour les chimies dépendant d'éléments à approvisionnement concentré. **Le coût**, qui a fortement baissé et dont la poursuite dépend de la chimie retenue. **La recharge rapide**, limitée par la dégradation et par la puissance disponible au point de charge — le calcul du volume 1 le rappelait : recharger vite est d'abord un problème de raccordement électrique. Et **la fin de vie**, dont l'organisation conditionne l'accès futur aux matériaux.

### Conséquences et dépendances

**Ce que cela implique.** Les caractéristiques annoncées portent généralement sur la **cellule**. Un module ajoute structure, connectique et refroidissement ; un pack complet ajoute électronique de surveillance et protections. **La densité énergétique effective d'un pack est significativement inférieure à celle de ses cellules.** Comparer une densité de cellule à un besoin de véhicule est une erreur de niveau au sens du chapitre 2.

**De quoi ça dépend.** Il dépend du lithium, du graphite, parfois du nickel et du cobalt, d'usines à l'atmosphère très sèche, d'une électronique qui surveille chaque cellule et d'une filière de recyclage encore jeune.

### À ne pas confondre avec

**Les batteries solides**, traitées séparément, qui sont une évolution de cette famille et non une famille distincte. **Les supercondensateurs**, dont le compromis est opposé.

### Où en est-on à la fin de 2026

La baisse des prix s'est interrompue. En 2026, le prix moyen d'un pack a augmenté de 5 %, à 117 dollars par kilowattheure, sous l'effet de la demande de stockage et des matières premières.[^f21-bnef] La chimie sans nickel ni cobalt, dite LFP, reste la moins chère, à 88 dollars le pack. Remarquez l'écart que cette fiche signale entre cellule et pack : dans cette chimie, la cellule seule coûte 58 dollars. Un tiers du prix final se trouve donc autour d'elle.

La concentration de la production est devenue une vulnérabilité très concrète. En décembre, une intrusion informatique a conduit un seul fabricant à suspendre toutes ses usines, sur plusieurs continents.[^f21-lg]

> ⏱ **État au 30/12/2026** — 🏭 déployé, technologie dominante. Prix moyens en hausse de 5 % en 2026 après des années de baisse ; la chimie LFP domine par le coût ; production toujours concentrée géographiquement.
>
> 🔄 **À revoir si** une chimie alternative atteint simultanément le coût, la durée de vie et la densité des meilleures chimies actuelles.

**Renvois** — Couche : Alimenter · Convergences : robotique généraliste (36), autonomie mobile (39) · Voir aussi : matériaux critiques (ch. 19).

---

## ◆◆◆ Batteries solides

*Couche : Alimenter · Nature : composant*

> **En clair.** Dans une batterie classique, un liquide inflammable laisse passer les ions entre les deux électrodes. Une batterie solide remplace ce liquide par une céramique, un verre ou un polymère. On en attend plus d'autonomie et moins de risques d'incendie.

C'est **la promesse la plus annoncée du secteur énergétique** depuis une dizaine d'années — et l'écart entre les annonces et l'industrialisation en fait un cas d'école pour ce volume.

### Ce que l'on en attend

Trois gains, souvent présentés ensemble alors qu'ils ne s'obtiennent pas simultanément. **La sécurité** : un électrolyte solide n'est pas inflammable, ce qui réduit le risque d'emballement thermique. **La densité énergétique** : le solide permettrait d'utiliser une électrode négative en lithium métallique, à forte capacité. **La recharge rapide** : certains électrolytes solides tolèrent des courants élevés.

Trois familles de solides sont en concurrence. Les **sulfures** conduisent très bien les ions, mais réagissent avec l'humidité de l'air. Les **oxydes** sont stables et cassants comme de la porcelaine. Les **polymères** sont souples et faciles à produire, mais fonctionnent surtout à chaud. Certaines batteries vendues comme « solides » contiennent encore un peu de liquide : on les dit **semi-solides**.

**Deux biscuits et de la confiture.** Dans une batterie classique, le liquide joue le rôle de la confiture : il touche partout, même quand les biscuits se déforment. Retirez-la et pressez deux biscuits secs l'un contre l'autre. Ils ne se touchent qu'en quelques points. S'ils gonflent et dégonflent à chaque cycle, ces points se déplacent et s'effritent. Tout l'effort industriel consiste à garder deux solides en contact parfait pendant des années.

**Ce que vaut un rendement de fabrication.** Une ligne qui réussit 90 % de ses couches semble correcte. Si une cellule en empile vingt, la probabilité que toutes soient bonnes tombe à 12 %. Il faut dépasser 99,5 % par couche pour que neuf cellules sur dix environ soient vendables. C'est pour cela qu'une cellule de laboratoire remarquable ne dit presque rien du prix futur.

### À quoi cela sert

On les annonce surtout pour l'automobile. De petits formats existent déjà dans des capteurs, des appareils médicaux et des montres.

Si leurs promesses se réalisent ensemble, elles allégeraient les véhicules, réduiraient le risque d'incendie et supprimeraient une partie du système de refroidissement.

### Ce qui bloque encore

Le problème n'est pas de trouver un électrolyte solide conducteur : plusieurs familles existent et fonctionnent. **Le problème est l'interface.**

Un liquide épouse spontanément la surface des électrodes ; un solide ne le fait pas. Il faut donc maintenir un contact intime entre deux solides, sur une grande surface, **pendant que les électrodes changent de volume à chaque cycle**. Le contact se dégrade, la résistance augmente, la capacité chute.

S'y ajoutent la **croissance de dendrites** — des filaments métalliques qui traversent l'électrolyte et court-circuitent la cellule, phénomène que le solide devait empêcher et qu'il n'empêche pas toujours —, la **pression mécanique** que certaines conceptions exigent en fonctionnement, et surtout **la fabrication** : produire de grandes surfaces d'électrolyte solide sans défaut, à cadence industrielle, est un problème de procédé non résolu.

### Conséquences et dépendances

**Ce que cela implique.** Le verrou est **industriel et interfacial**, non fondamental. C'est une configuration où le principe est démontré depuis longtemps et où la production ne suit pas — cas fréquent au volume 1, et qui se reconnaît à un signe : les annonces portent sur des cellules de démonstration et non sur des lignes de production qualifiées.

**Le signal à surveiller n'est donc pas une performance de cellule** mais l'entrée en service d'une ligne de production en série avec un rendement publié.

**De quoi ça dépend.** Elles dépendent d'électrolytes céramiques ou sulfurés, de couches minces sans défaut, d'un moyen de maintenir une pression homogène et de lignes de production entièrement nouvelles.

### À ne pas confondre avec

Les batteries à électrolyte **semi-solide** ou gélifié, souvent présentées sous le même terme, qui conservent une phase liquide et n'ont ni les mêmes promesses ni les mêmes difficultés. **Cette confusion est fréquente et commode.**

### Où en est-on à la fin de 2026

Toyota vise toujours un premier véhicule en 2027 ou 2028,[^f21-toyota] et Samsung SDI une production de série en 2027. Ces dates restent des objectifs : aucun des deux n'a publié de rendement de fabrication, le signal que cette fiche demande de surveiller.

La confusion des mots, elle, commence à se régler. La Chine a préparé une norme qui supprime l'expression « semi-solide » et distingue les batteries liquides, hybrides et solides, avec un test mesurable. Une cellule n'est dite solide que si elle perd moins de 0,5 % de sa masse au séchage sous vide.[^f21-norme] La Commission électrotechnique internationale a accepté en août d'ouvrir des travaux mondiaux sur cette base, pour deux à trois ans.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Objectifs industriels maintenus pour 2027 et 2028 ; aucun rendement de fabrication publié ; la définition du terme fait enfin l'objet d'une norme chinoise et de travaux internationaux.
>
> 🔄 **À revoir si** une ligne de production en série publie un rendement de fabrication stable sur plusieurs mois.

**Renvois** — Couche : Alimenter · Convergence : autonomie mobile (39).

---

## ◆◆ Sodium-ion

*Couche : Alimenter · Nature : composant*

> **En clair.** C'est une batterie qui fonctionne comme celle au lithium, avec du sodium à sa place. Le sodium est l'un des deux composants du sel de cuisine. On en trouve partout, et il ne coûte presque rien. En contrepartie, la batterie est plus lourde.

C'est **une réponse à une contrainte d'approvisionnement plutôt qu'à une contrainte de performance** — configuration rare et instructive.

### Pourquoi la même idée donne un résultat différent

Le lithium et le sodium se comportent de façon voisine en chimie, ce qui permet de reprendre les mêmes usines ou presque. Mais un atome de sodium pèse plus de trois fois celui de lithium et prend davantage de place. Il se glisse mal dans le graphite. On le remplace par un **carbone dur**, un charbon au rangement désordonné. On peut aussi employer de l'aluminium à la place du cuivre pour l'un des conducteurs, ce qui abaisse encore le prix.

Le sodium est abondant, largement distribué et peu coûteux. La chimie tolère mieux le froid, supporte des charges rapides, et présente un meilleur comportement en sécurité. **Elle peut aussi être déchargée complètement pour le transport**, ce qui simplifie la logistique.

**Une assurance plutôt qu'une victoire.** En 2022, le prix du lithium a été multiplié par plusieurs fois en quelques mois. À ce moment, le sodium paraissait imbattable. Le prix est ensuite retombé, et son avantage avec lui. Il garde pourtant une valeur : tant qu'il existe, le lithium ne peut pas devenir durablement hors de prix, puisque les acheteurs changeraient de chimie. Une technologie peut être utile en restant minoritaire.

### À quoi cela sert

Vous le rencontrerez dans des deux-roues, des petites voitures, des batteries de démarrage et des conteneurs de stockage, principalement en Chine.

On stocke de l'électricité par grand froid sans chauffer autant la batterie, on se protège d'une flambée du prix du lithium et l'on transporte des cellules déchargées sans risque.

### Ce qui bloque encore

**La densité énergétique**, structurellement inférieure — le sodium est plus lourd et plus volumineux que le lithium, et cet écart est physique, non conjoncturel. **La maturité industrielle** : les chaînes sont récentes et les volumes faibles, donc le coût réel n'a pas encore bénéficié de l'apprentissage. Et **la comparaison mouvante** : la baisse continue du coût du lithium-ion déplace en permanence le seuil où le sodium devient avantageux.

### Conséquences et dépendances

**Ce que cela implique.** Cette technologie ne vise pas les applications où la masse domine. Elle vise **le stationnaire, les usages à faible autonomie et les marchés sensibles au coût et à l'approvisionnement** — et son avenir dépend autant du prix du lithium que de ses propres progrès.

**De quoi ça dépend.** Il dépend d'un carbone particulier pour l'électrode négative, de volumes suffisants pour amortir les usines et du prix de son concurrent. Une partie des lignes conçues pour le lithium peut être réutilisée.

### À ne pas confondre avec

Une technologie de remplacement du lithium-ion. Les deux sont complémentaires par leurs compromis.

### Où en est-on à la fin de 2026

Le sodium est sorti du laboratoire. Une première voiture de série équipée par CATL et Changan a été présentée en février 2026,[^f21-changan] et le même fabricant a livré son premier stockage de réseau.

Le prix dit le chemin restant. Cette offre de stockage revenait à environ 152 dollars par kilowattheure, le double de l'alternative au lithium, avec un pari assumé : récupérer la différence grâce à de meilleures performances en hiver et à une durée de vie annoncée de 15 000 cycles.[^f21-sodium] Au niveau des cellules, l'écart est moindre, 80 dollars contre 58.[^f21-bnef] La parité, promise pour la fin de 2026, n'est donc pas atteinte d'après ces données.

> ⏱ **État au 30/12/2026** — 🏭 premières productions en série, dans l'automobile et le stockage de réseau, surtout en Chine ; surcoût persistant par rapport au LFP (environ 80 dollars contre 58 par kilowattheure de cellule).
>
> 🔄 **À revoir si** le coût par kilowattheure passe durablement sous celui des chimies lithium les moins chères à volume comparable.

**Renvois** — Couche : alimenter.

---

## ◆◆ Batteries à flux

*Couche : Alimenter · Nature : composant*

> **En clair.** L'énergie est contenue dans deux liquides, rangés dans deux cuves. Des pompes les font passer de part et d'autre d'une membrane, où se produit le courant. Pour stocker davantage, il suffit de cuves plus grandes.

Elle **découple la puissance de l'énergie**. La puissance dépend de la taille de la cellule ; l'énergie dépend du volume des réservoirs. On peut donc dimensionner l'une sans toucher à l'autre — ce qu'aucune batterie conventionnelle ne permet, sa capacité et sa puissance étant liées par construction.

### Comment ça fonctionne

Dans une batterie ordinaire, la matière qui stocke l'énergie est enfermée dans la cellule. Ici, elle circule. On peut la comparer à un moteur et à son réservoir : la taille du moteur donne la puissance, celle du réservoir l'autonomie. La recette la plus répandue emploie du **vanadium** des deux côtés de la membrane. Si un peu de liquide traverse, rien ne se perd, puisque c'est le même élément. D'autres recettes utilisent du fer, du zinc ou des molécules organiques, moins chers.

**Doubler la durée sans doubler la facture.** Prenons un stockage d'un mégawatt pendant quatre heures. Avec des batteries au lithium, passer à huit heures oblige à acheter deux fois plus de batteries. Avec un système à flux, on garde les cellules, les pompes et l'électronique, et l'on ajoute des cuves et du liquide. Si le liquide représente la moitié du coût initial, la facture augmente de 50 % au lieu de 100 %. L'avantage existe seulement si l'on a réellement besoin de ces heures supplémentaires.

**Un actif qui se revend.** Le vanadium ne disparaît pas. Après vingt ans, on peut le récupérer et le revendre. Certains montages financiers le louent donc au lieu de le vendre, un peu comme l'or d'un catalyseur. Une propriété chimique devient une clause de contrat.

### À quoi cela sert

On les rencontre dans quelques grandes installations de réseau, notamment en Chine et au Japon, et sur des sites industriels qui veulent éviter tout risque d'incendie.

On dispose d'un stockage de longue durée dont le coût supplémentaire par heure reste faible, puisqu'il suffit d'agrandir un réservoir. La durée de vie est très élevée, car les liquides ne s'usent pas comme des électrodes solides, et le risque d'incendie est presque nul.

### Ce qui bloque encore

**La densité énergétique**, très faible : c'est une technologie encombrante, exclusivement stationnaire. **Le coût des matériaux actifs** pour certaines chimies. **La complexité mécanique** — pompes, membranes, circuits — qui introduit des modes de panne absents d'une batterie classique. Et **la concurrence du lithium-ion**, dont la baisse de coût a envahi une partie du marché stationnaire visé.

### Conséquences et dépendances

**Ce que cela implique.** La pertinence de cette famille se joue sur **la durée de stockage visée**. En dessous de quelques heures, le lithium-ion domine ; au-delà, le découplage devient un avantage décisif. **Le seuil se déplace avec les prix relatifs**, ce qui rend la comparaison instable.

**De quoi ça dépend.** Elles dépendent du vanadium, dont le prix varie beaucoup, de membranes sélectives, de pompes et d'un terrain assez grand pour installer des cuves.

### Où en est-on à la fin de 2026

La concurrence s'est durcie sur les deux flancs. Le lithium allonge ses durées à mesure que ses prix baissent, et les batteries au fer visent directement plusieurs jours. Les technologies de durée intermédiaire, entre huit et vingt-quatre heures, traversent une période difficile en Amérique du Nord.[^f21-moyenne] La hausse des prix du lithium en 2026 leur redonne un peu d'air, sans changer la tendance.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des installations en service et une croissance liée aux besoins de stockage longue durée.
>
> 🔄 **À revoir si** un besoin réglementaire de stockage de plusieurs heures devient obligatoire dans un marché électrique majeur.

**Renvois** — Couche : alimenter.

---

## ◆ Supercondensateurs

*Couche : Alimenter · Nature : composant*

> **En clair.** Un supercondensateur stocke très peu d'électricité, mais l'avale et la rend en quelques secondes, des centaines de milliers de fois. C'est un sprinteur, là où la batterie est un marcheur.

![Deux supercondensateurs ronds et plats posés sur du papier quadrillé.](../../../../assets/frontieres-technologiques-vol-2-21-supercondensateurs.webp){ width="640" }

*Deux petits supercondensateurs. Ils gardent très peu d'énergie et la rendent presque instantanément. Crédit : Elcap, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Polarit%C3%A4t-EDLC-P1070160.JPG), CC0.*

### Comment ça fonctionne

Frottez un ballon sur un pull et il attire les cheveux : des charges se sont posées à sa surface. Un supercondensateur fait la même chose entre deux électrodes de charbon actif, une matière si poreuse qu'un gramme offre la surface de plusieurs terrains de tennis. Les charges viennent s'y coller et en repartent. Aucune réaction chimique ne transforme la matière, d'où la rapidité et l'absence presque totale d'usure. Et comme seule la surface travaille, la quantité reste faible.

**Le freinage d'un bus.** Un bus de 15 tonnes lancé à 50 kilomètres par heure contient environ 0,4 kilowattheure d'énergie de mouvement. C'est très peu. Mais s'il s'arrête en dix secondes, il faut absorber près de 150 kilowatts. Une petite batterie refuserait cette pointe. Un supercondensateur l'accepte, puis rend l'énergie au démarrage suivant, des centaines de fois par jour. Peu d'énergie, beaucoup de puissance : l'usage se lit directement dans les chiffres.

### À quoi cela sert

Vous les trouverez dans des tramways et des bus, des grues portuaires, des éoliennes, des automates industriels et des appareils qui doivent sauvegarder leurs données lors d'une coupure.

On absorbe ou l'on délivre une forte puissance en quelques secondes, on répète l'opération des centaines de milliers de fois sans usure notable et l'on fonctionne par grand froid.

### Ce qui bloque encore

**La densité énergétique**, inférieure d'un à deux ordres de grandeur à celle d'une batterie. Ce n'est pas un défaut à corriger : c'est la conséquence du principe physique.

### Conséquences et dépendances

**Ce que cela implique.** Ce n'est pas un concurrent des batteries mais un **complément** : les deux sont souvent associés, la batterie fournissant l'énergie et le supercondensateur les pointes de puissance. **C'est l'illustration la plus nette de l'opposition entre densité d'énergie et densité de puissance** posée par la page d'ouverture de la couche.

**De quoi ça dépend.** Ils dépendent de carbones très poreux, dont un gramme déplie une surface de plusieurs centaines de mètres carrés, d'un électrolyte adapté et d'une électronique capable de suivre leur tension, qui chute à mesure qu'ils se vident.

### À ne pas confondre avec

Une batterie à charge rapide, qui reste une batterie.

### Où en est-on à la fin de 2026

Un nouveau débouché se dessine dans les centres de calcul. L'entraînement d'un modèle fait varier la consommation de milliers de processeurs en même temps, en une fraction de seconde. Un tampon rapide lisse ces à-coups avant qu'ils n'atteignent le réseau. Le composant ne change pas ; c'est la forme de la demande électrique qui vient à lui.

> ⏱ **État au 30/12/2026** — 🏭 déployé, applications établies en récupération d'énergie, en transport et en industrie.
>
> 🔄 **À revoir si** une technologie hybride atteint simultanément la puissance d'un supercondensateur et une fraction significative de l'énergie d'une batterie.

**Renvois** — Couche : alimenter.

---

## ◆◆ Stockage longue durée non électrochimique

*Couche : Alimenter · Nature : famille*

> **En clair.** Une batterie convient pour quelques heures. Pour une semaine sans vent ou pour passer l'hiver, on cherche autre chose : remonter de l'eau en altitude, chauffer des pierres, comprimer de l'air ou fabriquer un gaz.

**Le stockage électrochimique ne couvre pas les longues durées**, et la question du stockage saisonnier est distincte de celle du stockage journalier — les deux étant régulièrement confondues.

### Les grandes familles

Le **stockage hydraulique par pompage**, de loin le plus déployé, dont la limite est la disponibilité de sites. Le **stockage thermique**, qui accumule de la chaleur — sensible ou latente — pour la restituer plus tard, avec un rendement élevé si l'usage final est thermique et médiocre s'il faut repasser par l'électricité. Le **stockage mécanique** — air comprimé, gravitaire, volants d'inertie. Et le **stockage chimique**, sous forme d'hydrogène ou de molécules de synthèse, seul candidat crédible pour le saisonnier mais au rendement aller-retour faible.

| Moyen | Le principe | Durée typique | Énergie récupérée |
|---|---|---|---|
| Pompage hydraulique | on remonte l'eau d'un lac bas vers un lac haut, puis on la laisse redescendre | heures à jours | 75 à 80 % |
| Air comprimé | on comprime de l'air dans une cavité souterraine | heures à jours | 40 à 70 % |
| Chaleur | on chauffe des briques, du sable, de l'eau ou des sels fondus | heures à mois | plus de 90 % si l'on se sert de la chaleur, 40 % environ si l'on refait de l'électricité |
| Hydrogène | on casse l'eau en hydrogène, que l'on brûle ou reconvertit plus tard | semaines à saisons | 30 à 40 % |

**La grandeur qui structure tout.** **Le coût par unité d'énergie stockée**, et non par unité de puissance. Pour un stockage de longue durée, ajouter des heures doit coûter peu — ce qui favorise les technologies où le réservoir est bon marché et pénalise celles où la capacité est liée au dispositif de conversion.

**Le même réservoir, trois cents fois ou une seule fois par an.** Supposons un stockage qui coûte 100 euros par kilowattheure de capacité et dure vingt ans. Utilisé trois cents fois par an, il restitue six mille fois sa capacité, et son amortissement ajoute moins de deux centimes à chaque kilowattheure. Utilisé une fois par an, pour passer l'hiver, il n'est amorti que sur vingt restitutions : cinq euros par kilowattheure. Aucune amélioration technique raisonnable ne comble un facteur de trois cents. Il faut donc un réservoir presque gratuit, comme une caverne ou une montagne.

**La chaleur, une voie plus courte.** Une usine qui a besoin de vapeur peut chauffer des briques pendant les heures où l'électricité est abondante, puis souffler de l'air dessus pendant la nuit. On évite la conversion de retour vers l'électricité, qui aurait coûté plus de la moitié de l'énergie. La bonne question n'est donc pas « comment rendre l'électricité ? », mais « de quoi a-t-on besoin au bout ? ».

### À quoi cela sert

Les lacs de montagne reliés par des conduites en sont la forme la plus ancienne. Vous rencontrerez aussi des cuves de sel fondu, des briques chauffées, des cavernes salines et des projets de blocs que l'on soulève.

On couvre une nuit, une semaine sans vent ou une saison, on évite de gaspiller une production excédentaire et l'on fournit de la chaleur industrielle à la demande.

### Ce qui bloque encore

Pour l'hydraulique, **les sites**. Pour le thermique, **la valeur de la chaleur restituée**, qui dépend entièrement de sa température. Pour le chimique, **le rendement cumulé** — le volume 1 l'a chiffré, une chaîne électricité-molécule-électricité perd l'essentiel en route. Et pour tous, **le modèle économique** : un stockage utilisé quelques fois par an amortit mal, ce qui est la difficulté centrale du saisonnier.

### Conséquences et dépendances

**Ce que cela implique.** **Il n'y a pas une question du stockage mais plusieurs**, selon la durée visée — minutes, heures, jours, saisons. Les technologies pertinentes diffèrent complètement d'une échelle à l'autre, et une affirmation sur « le stockage » sans précision de durée n'est pas exploitable.

**De quoi ça dépend.** Il dépend de la géologie et du relief, de turbines et de compresseurs classiques, d'une demande de chaleur proche et surtout de règles de marché qui paient la disponibilité.

### À ne pas confondre avec

Le stockage de puissance, destiné à absorber des variations rapides.

### Où en est-on à la fin de 2026

Le signal de l'année vient d'une technologie électrochimique qui vise les durées de cette fiche. Form Energy fabrique des batteries au fer capables de fournir de l'électricité pendant cent heures, en faisant rouiller puis dérouiller le métal. Son premier système commercial doit être mis en service en 2027. Un projet de 30 gigawattheures doit ensuite alimenter un centre de calcul de Google.[^f21-form] L'entreprise vise 20 dollars par kilowattheure et n'a pas publié son coût actuel. Elle a promis 80 gigawattheures à ses clients pour une capacité de production de 2 par an.

La frontière tracée par cette fiche entre stockage électrochimique et longue durée devient donc moins nette.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour l'hydraulique et le thermique industriel, 🔬 émergent pour les autres familles à l'échelle réseau. Des batteries au fer de cent heures font l'objet de grands contrats, avec une première mise en service attendue en 2027.
>
> 🔄 **À revoir si** une technologie de stockage de plusieurs jours atteint un coût par kilowattheure stocké compétitif avec les moyens pilotables.

**Renvois** — Couche : Alimenter · Voir aussi : hydrogène (ch. 22), réseaux pilotés (ch. 23) · **Ce sujet est le domaine retenu pour le protocole final du chapitre 47.**

[^f21-bnef]: BloombergNEF, [enquête 2026 sur le prix des batteries](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/), décembre 2026.
[^f21-lg]: 01net, [les usines de batteries de LG à l'arrêt](https://www.01net.com/actualites/cyberattaque-chez-lg-ensemble-usines-batteries-mondiales-arret.html), décembre 2026.
[^f21-toyota]: InsideEVs, [le calendrier de Toyota pour la batterie solide](https://insideevs.com/news/819839/toyota-solid-state-ev-battery-2027-production/).
[^f21-norme]: CarNewsChina, [vers une norme mondiale des batteries solides](https://carnewschina.com/2026/09/02/china-pushes-global-solid-state-ev-standard-as-domestic-pilot-lines-scale/), septembre 2026.
[^f21-changan]: CnEVPost, [des batteries au sodium dans une voiture de série](https://cnevpost.com/2026/02/05/catl-sodium-batteries-begin-deployment-in-production-passenger-vehicles/), février 2026.
[^f21-sodium]: Notebookcheck, [le premier stockage de réseau au sodium de CATL](https://www.notebookcheck.net/CATL-ships-first-sodium-ion-grid-battery-at-twice-LFP-price-with-winter-as-the-payback-test.1485376.0.html), 2026.
[^f21-moyenne]: pv magazine, [les difficultés du stockage de moyenne durée](https://pv-magazine-usa.com/2026/04/27/medium-duration-storage-endures-woes-while-forms-long-duration-grows-and-lithium-overflows/), avril 2026.
[^f21-form]: MIT Technology Review, [Form Energy et les batteries au fer](https://www.technologyreview.com/2026/10/06/1145020/2026-climate-tech-companies-to-watch-form-energy-iron-batteries/), octobre 2026.

---
