---
title: Chapitre 34 — Quand le coût s'effondre par la production
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - 'Partie IV — La méthode à l''épreuve : trajectoires closes'
  - index.md
---

*Cas développés : photovoltaïque, LED, lithium-ion, séquençage génétique.*

Ce chapitre teste le mécanisme du chapitre 22 : la loi de Wright, l'amorçage par une niche, et les planchers.

## 34.1 Le mécanisme commun

Les quatre cas partagent une structure : un objet manufacturé, produit en série croissante, dont le coût unitaire décroît régulièrement avec la production cumulée. Ils partagent aussi une conséquence : **des baisses de coût de plus de deux ordres de grandeur en quelques décennies**, sans qu'aucune découverte scientifique unique en soit responsable.

C'est le point contre-intuitif. Le récit spontané attribuerait ces effondrements à une percée. Le mécanisme réel est **cumulatif et industriel** : apprentissage des opérateurs, amélioration incrémentale de la conception, et surtout progression du rendement de fabrication du chapitre 10.

**Pourquoi cent petits gains l'emportent sur une percée.** Une usine améliore un procédé de 3 % : personne n'en parle. Elle recommence chaque trimestre pendant dix ans. Au bout de quarante améliorations de ce type, le coût a été divisé par plus de trois. Aucune d'elles n'aurait mérité un article. Une découverte spectaculaire qui diviserait le coût par deux ferait la une, et rapporterait moins. Notre attention est attirée par la seconde, alors que les prix obéissent surtout à la première.

## 34.2 Photovoltaïque — le cas canonique

### Étape 1 — Ce qu'on savait à T0

Le principe physique est établi depuis le XIXᵉ siècle ; les premières cellules utilisables datent des années 1950. Dans les années 1970, la technologie fonctionne parfaitement et coûte de l'ordre de cent dollars par watt. ⏱ Aucun marché de masse n'est envisageable à ce prix.

### Étape 2 — Les verrous visibles à T0

En termes du chapitre 3 : condition ① acquise, ② acquise, ③ acquise — les cellules fonctionnent durablement. **Le verrou est entièrement en ④, le coût**, et secondairement en ⑤, la demande.

Un analyste de l'époque disposant de notre méthode aurait donc posé la bonne question : *existe-t-il un mécanisme de baisse, et une rampe d'accès ?*

### Étape 3 — Ce que prévoyaient les acteurs

Le chapitre 1 l'a documenté : les projections institutionnelles ont sous-estimé la croissance et la baisse de coût pendant deux décennies, y compris dans leurs scénarios les plus volontaristes.

### Étape 4 — Ce qui s'est produit

Le prix des modules a suivi une courbe d'apprentissage d'environ 20 % par doublement de la capacité cumulée, sur plus de quatre décennies, passant de l'ordre de 100 $/W à moins de 1 $/W — plus de 99 % de baisse. ⏱

**La rampe d'accès a existé, et elle a changé trois fois** :

* d'abord les applications spatiales et les sites isolés, où l'absence d'alternative justifiait n'importe quel prix — la niche à haute tolérance au coût du chapitre 22.5 ;
* puis les politiques de soutien — tarifs garantis, obligations d'achat — qui ont créé une demande solvable là où il n'y en avait pas : la boucle institutionnelle du chapitre 3.3 ;
* enfin l'autonomie de la boucle, quand le coût est descendu sous le seuil de compétitivité sur certains marchés.

**Le volume, vu depuis 2026.** Le monde disposait d'environ 2 960 gigawatts installés à la fin de 2025, dont 690 ajoutés dans l'année. La suite illustre une limite déjà signalée : 2026 pourrait connaître le premier recul annuel des installations depuis 2018, et les prix des modules ont cessé de baisser.[^g34-solaire] La première rampe d'accès était spatiale, la deuxième politique. Le premier trébuchement à grande échelle est politique lui aussi, puisqu'il tient surtout à un changement de règles en Chine.

### Étape 5 — Ce qui était prévisible avec la méthode

**Le mécanisme, oui.** Un objet manufacturé, produit en série, avec un rendement de fabrication améliorable et une part matière modeste : les trois critères du chapitre 22.4 sont réunis. Un analyste appliquant la loi de Wright aurait anticipé une baisse substantielle.

**L'existence de rampes d'accès, oui.** Les niches spatiale et isolée étaient identifiables dès l'origine.

### Étape 6 — Ce qui ne l'était probablement pas

**Le taux exact.** Le chapitre 22.3 l'a montré sur le lithium-ion : quelques points d'écart sur le taux d'apprentissage produisent, sur vingt ans, un ordre de grandeur de différence. Prévoir « le coût baissera fortement » était possible ; prévoir « il sera divisé par cent d'ici telle date » ne l'était pas.

**L'ampleur des politiques de soutien.** Elles relèvent de décisions politiques, non déductibles de l'analyse technique.

**Le déplacement du goulet.** Une fois le module devenu bon marché, le coût s'est reporté sur l'installation, la structure, l'onduleur, le raccordement et le foncier — le plancher de composition du chapitre 22.6. Ce déplacement était logiquement prévisible ; son ampleur ne l'était pas.

**Ce qu'aurait écrit un bon analyste de 1976.** « Cette technologie est aujourd'hui plusieurs centaines de fois trop chère pour le réseau. Elle peut baisser, car on la fabrique en série et sa matière principale est abondante. Elle dispose d'une clientèle, celle des satellites et des sites isolés, qui paiera les premiers doublements. Je surveille le prix à chaque doublement de la production. Si ce prix cesse de baisser alors que la production augmente, j'abandonne l'hypothèse. » Cette note tient en cinq phrases. Elle ne contient aucune date, et elle serait restée juste pendant quarante ans.

**Conclusion honnête du cas :** la méthode aurait permis d'identifier la **direction** et le **mécanisme**, pas le calendrier ni l'amplitude.

## 34.3 LED — le même mécanisme, un verrou différent

**Ce qui distingue ce cas.** Contrairement au photovoltaïque, le verrou initial n'était pas le coût mais la **capacité technique** : il manquait longtemps une couleur pour produire de la lumière blanche. Condition ① et ② non acquises pour l'usage visé.

**Ce que cela enseigne.** Une fois ce verrou levé, la trajectoire a rejoint celle du chapitre 22 : production croissante, apprentissage, effondrement du coût par unité de flux lumineux. **Le même mécanisme s'applique, mais seulement après que le verrou précédent a sauté.**

C'est une leçon générale : les conditions ne se substituent pas. Un mécanisme de baisse de coût ne compense jamais une condition ① non satisfaite.

**Le verrou de la couleur.** On savait fabriquer des diodes rouges, puis vertes, depuis longtemps. Elles suffisaient pour un voyant ou un afficheur. Pour éclairer une pièce, il fallait du bleu, que l'on transforme en partie en jaune afin d'obtenir du blanc. Des laboratoires s'y sont heurtés pendant une vingtaine d'années, parce que le cristal nécessaire se formait mal. Tant que ce bleu manquait, produire dix fois plus de diodes rouges n'aurait jamais éclairé une cuisine. Lorsqu'il est arrivé, dans les années 1990, toute l'expérience accumulée dans la fabrication des diodes est devenue utile d'un coup.

**Un second enseignement, sur la substitution.** Le remplacement des sources d'éclairage antérieures ne s'est pas fait au rythme de la baisse du prix, mais à celui du **renouvellement du parc** — chapitre 30 — accéléré dans certains pays par des mesures réglementaires, qui sont un instrument du chapitre 28.4.

## 34.4 Lithium-ion — la dispersion du paramètre

Ce cas est retenu pour une raison précise : il **oblige à la prudence sur le paramètre**, là où le photovoltaïque incite à la confiance sur le mécanisme.

**Ce qui s'est produit.** Baisse de coût considérable sur trois décennies, amorcée par l'électronique portable — une rampe d'accès qui n'avait rien à voir avec l'usage qui allait dominer plus tard.

**Le point méthodologique.** Le chapitre 22.3 l'a établi : les taux d'apprentissage rapportés dans la littérature varient d'environ 14 % à 30 % selon les périmètres et les sources. Appliquée sur plusieurs doublements, cette dispersion produit des projections différant de plus d'une décennie sur la date d'atteinte d'un seuil.

**Ce que cela impose.** Une projection de coût doit toujours être présentée avec sa sensibilité au taux retenu. Une projection à taux unique donne une fausse impression de précision — c'est exactement l'analyse non réfutable du chapitre 1.6, sous une forme quantitative.

**La courbe a connu un accroc en 2026.** Le prix moyen des packs a augmenté de 5 % en monnaie constante, à 117 dollars par kilowattheure, soit la deuxième hausse seulement en seize ans de suivi. Le stockage pour les réseaux a pris 23 %.[^g34-bnef] Un analyste qui aurait retenu un taux unique et prolongé la droite se trouve en défaut dès la première année. Celui qui avait présenté une fourchette, en notant que la matière représente une part croissante du coût, peut garder son analyse et en corriger un paramètre. La différence entre les deux ne tient pas au talent. Elle tient à la façon d'écrire la prévision.

**L'enseignement supplémentaire.** La rampe d'accès n'était pas le marché final. Personne, dans les années 1990, ne développait ces batteries pour l'automobile. **Une technologie mûrit souvent dans un marché qui n'est pas celui où elle comptera** — ce que le chapitre 23.5 a rencontré sous une autre forme.

## 34.5 Séquençage génétique — quand la baisse dépasse le mécanisme

Ce cas est retenu parce qu'il **résiste partiellement à l'explication par la seule loi de Wright**.

**Ce qui s'est produit.** Le coût du séquençage d'un génome humain s'est effondré de plusieurs ordres de grandeur en une vingtaine d'années — une baisse plus rapide, sur cette période, que celle observée dans la microélectronique. ⏱

**Ce que devient cette baisse à la fin de 2026.** Un fabricant annonce désormais 60 dollars par génome humain lu avec une couverture usuelle, contre une centaine auparavant sur ses machines.[^g34-genome] Lisons cette annonce avec le chapitre 6. Le prix concerne une machine de très grande capacité, donc un laboratoire qui la remplit. Le communiqué ne dit pas précisément ce que le montant comprend ; il faut supposer qu'il s'agit surtout des produits consommés. Restent la préparation de l'échantillon, l'appareil, le personnel, le stockage des données et surtout l'interprétation par un spécialiste. L'institut américain qui suit ces coûts depuis des années prévient d'ailleurs que chacun calcule les siens à sa façon.[^g34-nhgri] La baisse est spectaculaire, et le nombre exact ne signifie pas grand-chose sans son périmètre.

**Pourquoi la loi de Wright ne suffit pas.** Le chapitre 22 attribue la baisse à l'accumulation d'expérience sur un procédé donné. Ici, une part importante de la baisse vient de **changements de méthode** : des générations de techniques successives, reposant sur des principes différents, ont remplacé les précédentes. Ce n'est pas de l'apprentissage cumulatif sur un procédé, c'est une succession de ruptures de procédé.

**Ce que cela ajoute à la méthode.** Le chapitre 22.1 le disait sans le démontrer : les coûts peuvent baisser par apprentissage **ou** par changement de conception ou de procédé. Ce cas le démontre. **La formulation P5 reste correcte — la production est un mécanisme d'innovation — mais elle n'est pas le seul mécanisme**, et une projection fondée uniquement sur la production cumulée peut sous-estimer une baisse tout autant que la surestimer.

**Le décalage central du cas, et il est instructif.** Le coût de la lecture s'est effondré ; la capacité d'interprétation, non. Le chapitre 17.4 l'a établi : savoir lire n'est pas savoir comprendre. **Deux capacités liées dans le même domaine ont progressé à des rythmes très différents** — ce qui est un cas de goulet déplacé au sens du chapitre 32, à l'intérieur d'une même discipline.

**L'addition d'un examen réel.** Imaginons un hôpital où la lecture coûtait 1 000 euros et l'analyse 500. La lecture tombe à 100 euros. Le total passe de 1 500 à 600 euros : c'est une vraie victoire. Si la lecture tombe encore à 50 euros, le total ne descend qu'à 550. Désormais, le temps du généticien décide de tout. Investir dans une lecture encore moins chère n'a presque plus d'effet, tandis qu'un outil fiable d'aide à l'interprétation pourrait diviser la facture par deux. On retrouve le plancher de composition du chapitre 22, à l'intérieur d'un laboratoire.

## 34.6 Ce que ces quatre cas établissent, et ce qu'ils n'établissent pas

**Établi :**

* Le mécanisme d'apprentissage par production existe et produit des effets de plusieurs ordres de grandeur.
* Il exige une rampe d'accès, et celle-ci est identifiable à l'avance.
* Il ne s'amorce pas seul.
* La rampe d'accès n'est souvent pas le marché final.

**Non établi :**

* Que ce mécanisme s'applique à toute technologie — le chapitre 22.4 a listé les régimes où il ne s'applique pas, et le chapitre 36 en montrera.
* Que le taux soit prévisible.
* Que la baisse du composant se traduise en baisse du système : le plancher de composition intervient.

🎓 **À ce stade, vous savez…** instruire une trajectoire de coût selon la discipline à T0 ; distinguer ce que la méthode aurait vu de ce qu'elle n'aurait pas vu ; reconnaître qu'un mécanisme de coût ne compense pas une condition antérieure non satisfaite ; identifier une rampe d'accès distincte du marché final ; et savoir qu'une baisse de coût peut venir d'un changement de procédé plutôt que de l'apprentissage.

[^g34-solaire]: pv magazine, [690 gigawatts ajoutés en 2025](https://pv-magazine-usa.com/2026/09/28/global-solar-additions-hit-690-gw-in-2025/) et [vers une première baisse annuelle depuis 2018](https://pv-magazine.com/2026/11/16/global-solar-additions-set-to-fall-for-first-time-since-2018), 2026.
[^g34-bnef]: list.solar, [l'enquête 2026 de BloombergNEF sur le prix des batteries](https://list.solar/news/bnef-battery-pack-prices-2026-117-kwh/), décembre 2026.
[^g34-genome]: CLP Magazine, [un génome annoncé à 60 dollars](https://clpmag.com/diagnostic-technologies/molecular-diagnostics/ultima-genomics-launches-paired-end-sequencing-solaris-20-max-60-dollar-genome/), octobre 2026. Prix annoncé par le fabricant.
[^g34-nhgri]: National Human Genome Research Institute, [le coût du séquençage d'un génome humain](https://www.genome.gov/about-genomics/fact-sheets/Sequencing-Human-Genome-cost).

---
