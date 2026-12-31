---
title: Chapitre 31 — Interfaces humain-machine
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XI — Interagir (couche I)
  - index.md
---

Un seul chapitre pour toute une couche : il est long et suit un ordre simple. Il commence par ce que la machine nous montre, continue par ce qu'elle capte de nos gestes et de notre voix, puis se rapproche du système nerveux.

Les premières fiches concernent des objets que l'on achète en magasin. Les dernières concernent quelques centaines de patients. Gardez cette différence d'échelle à l'esprit.

---

## ◆◆◆ Réalité augmentée, mixte et virtuelle

*Couche : Interagir · Nature : plateforme*

> **En clair.** La **réalité virtuelle** vous coupe du monde et vous en montre un autre. La **réalité augmentée** ajoute des images par-dessus le monde réel. La **réalité mixte** fait la même chose en tenant compte des lieux : l'objet virtuel se pose sur votre vraie table et peut se cacher derrière.

### Où passent les frontières

**La réalité virtuelle** remplace entièrement la perception visuelle par une scène synthétique. L'utilisateur ne voit plus son environnement.

**La réalité augmentée** superpose des éléments à la vision du monde réel, qui reste perçu directement.

**La réalité mixte** ajoute une exigence : les éléments virtuels sont **ancrés dans la géométrie du lieu** et interagissent avec elle — un objet virtuel posé sur une table réelle y reste quand l'utilisateur se déplace. Cela suppose une compréhension tridimensionnelle de l'environnement, donc de la perception.

**Une distinction technique transversale** : l'affichage peut être **transparent** — l'utilisateur voit directement le monde à travers un guide optique, sur lequel on projette — ou **par restitution vidéo**, l'environnement étant capté par des caméras et réaffiché. La seconde est plus simple et plus polyvalente ; elle introduit une latence entre le monde et sa perception, et fait dépendre la vision de l'électronique.

Il existe deux façons d'augmenter le réel. Avec des **verres transparents**, vous voyez le monde directement et l'image s'y ajoute. Avec une **vidéo**, vous portez un casque fermé dont les caméras filment la pièce, et l'ordinateur mélange les deux avant de vous les montrer. La première méthode est naturelle et peu lumineuse. La seconde donne de belles images, au prix d'un casque plus lourd.

Trois termes circulent pour désigner un continuum, et **la frontière entre eux n'est pas technologique mais fonctionnelle** — elle porte sur le degré auquel le monde réel reste perçu.

**Pourquoi vingt millièmes de seconde comptent.** Vous tournez la tête à une vitesse modérée, 100 degrés par seconde. Si l'image suit avec 20 millisecondes de retard, elle est décalée de 2 degrés. Pour un objet virtuel posé à un mètre, cela représente 3,5 centimètres. La tasse virtuelle semble glisser sur la table à chaque mouvement. L'œil et l'oreille interne se contredisent, et certaines personnes ressentent alors une nausée. Les casques prédisent donc votre mouvement et corrigent l'image au tout dernier moment.

**Le cas qui se justifie.** Une entreprise forme des techniciens à intervenir sur un équipement qui coûte cher à immobiliser. Une session réelle mobilise la machine une journée. Une session virtuelle permet de répéter dix fois le geste, y compris l'erreur dangereuse. Le casque ne gagne pas parce qu'il est impressionnant ; il gagne parce que l'arrêt de la machine coûte plus que lui. Dans un bureau où l'on lit des messages, ce calcul n'existe pas.

### À quoi cela sert

Les usages les mieux installés sont la formation et la simulation, la maintenance assistée, la conception industrielle et la préparation d'interventions médicales. Le jeu, la vente et la réunion à distance complètent la liste.

On superpose une information au point où elle est utile, par exemple un schéma sur l'équipement à réparer. On s'entraîne à un geste sans risque ni consommable. On visualise un objet à l'échelle avant de le construire et l'on partage un espace de travail entre personnes distantes.

### Ce qui bloque encore

Les obstacles techniques de la vague précédente ont été largement levés : latence, résolution, poids et champ de vision ont progressé de plusieurs ordres de grandeur. **La diffusion n'a pourtant pas suivi** — ce qui, selon le raisonnement du volume 1, signifie que le verrou était masqué et se situe ailleurs.

**Il se situe dans l'usage.** Quel problème le dispositif résout-il, pour qui, à la place de quoi ? Dans les cas professionnels où la réponse est nette — formation à un geste coûteux, maintenance d'équipement complexe — l'adoption est réelle. Dans les usages généraux, la réponse reste faible face à un écran, qui ne demande rien à porter.

**S'y ajoutent** l'inconfort sur des durées longues, la difficulté d'usage prolongé, et le fait que ces dispositifs isolent — ce qui est un obstacle social autant qu'ergonomique.

### Conséquences et dépendances

**Ce que cela implique.** C'est **le cas de promesse récurrente le mieux documenté de cette couche** : plusieurs vagues, des verrous techniques réellement levés, et une diffusion qui n'a pas suivi. **La leçon est celle du volume 1 : quand un verrou identifié est levé et que rien ne se passe, le verrou était ailleurs.**

**Sûreté et sécurité.** Un casque cartographie la pièce, les objets et parfois les visages. Il peut aussi masquer un obstacle ou une personne. Il faut délimiter la zone d'usage, limiter la durée et savoir où partent les images du lieu.

**De quoi ça dépend.** Elles dépendent de l'affichage, d'un suivi de position précis, d'une puce sobre, d'une batterie et surtout de contenus adaptés à une tâche réelle.

### À ne pas confondre avec

L'**informatique spatiale**, terme plus récent qui désigne le cadrage plutôt que le dispositif. Et la **projection**, qui affiche sur des surfaces sans dispositif porté.

### Où en est-on à la fin de 2026

Les chiffres de 2026 confirment le déplacement du marché. Au deuxième trimestre, les casques ne représentaient plus que 15,4 % des livraisons d'appareils portés sur le visage ; les lunettes audio sans affichage en représentaient 70,3 %.[^f31-idc] Apple aurait livré environ 45 000 Vision Pro au dernier trimestre 2025, contre quelque 390 000 sur l'année 2024, selon les estimations d'IDC rapportées par The Register.[^f31-vision]

Ces nombres ne signifient pas que l'immersion est inutile. Ils montrent que le grand public a choisi l'objet le plus discret et non le plus riche. La réalité virtuelle conserve ses usages de formation et de jeu.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les usages professionnels ciblés et le jeu, 🔬 émergent pour l'usage général. Les casques reculent en part de marché au profit de lunettes plus simples.
>
> 🔄 **À revoir si** un usage quotidien non professionnel émerge et se maintient sur une base d'utilisateurs significative pendant plusieurs années.

**Renvois** — Couche : Interagir · Courant : spatial computing (ch. 34).

---

## ◆◆ Informatique spatiale

*Couche : Interagir, Percevoir, Calculer · Nature : cadrage*

> **En clair.** L'informatique spatiale remplace l'écran par la pièce elle-même. Une fenêtre flotte au-dessus du bureau, un plan se déplie sur la table, et tout reste en place quand vous vous déplacez.

### Ce que l'expression regroupe

Les dispositifs portés du chapitre, mais aussi la compréhension tridimensionnelle de l'environnement, le suivi de position, la persistance d'objets virtuels d'une session à l'autre, et le partage d'un même espace entre plusieurs utilisateurs.

L'expression est surtout employée par des fabricants de casques. C'est un **cadrage**, c'est-à-dire une façon de regrouper des techniques sous une même idée.

**Ce qu'il apporte réellement.** Il déplace l'attention **du dispositif vers la représentation partagée de l'espace** — ce qui est un cadrage utile, puisque c'est cette représentation qui rend possible la persistance et la collaboration, non le casque.

**Ce qu'il vous fait manquer.** **La question de la source de vérité géométrique.** Un objet virtuel ancré dans un lieu suppose que plusieurs dispositifs partagent la même compréhension de ce lieu, et que cette compréhension reste valide quand le lieu change. C'est le problème de cartographie du chapitre 17, transposé — et il est rarement évoqué.

**La note collée sur la machine.** Un technicien laisse une note virtuelle sur une vanne. Le lendemain, sa collègue doit la voir au même endroit. Son appareil doit reconnaître la pièce, se situer à quelques centimètres près et retrouver le point d'ancrage. Si l'on a repeint le mur ou déplacé une armoire, la note peut flotter à côté de la mauvaise vanne. Dans un atelier, cette erreur n'est pas esthétique.

**Une carte de chez vous.** Pour fonctionner, le système doit connaître la forme de votre salon ou de votre usine. Cette carte révèle les accès, les équipements et les habitudes. Elle mérite la même attention qu'un plan de bâtiment.

### À quoi cela sert

Le terme figure surtout dans le discours des fabricants de casques et dans les outils de conception, d'architecture et de jumeaux numériques.

On retrouve un objet virtuel là où on l'avait laissé, plusieurs personnes voient le même objet au même endroit, et une application peut tenir compte des murs, du mobilier et des passages.

### Conséquences et dépendances

**De quoi ça dépend.** Elle dépend d'une carte précise du lieu, d'un repère commun entre appareils, d'une mise à jour quand le mobilier bouge et d'une règle sur la conservation de cette carte.

### À ne pas confondre avec

Les dispositifs eux-mêmes, dont le cadrage n'est pas synonyme.

### Où en est-on à la fin de 2026

Le vocabulaire a perdu un peu de son élan avec les casques, mais la technique continue ailleurs. Les robots et les agents qui raisonnent sur l'espace ont besoin de la même chose : une représentation du lieu, stable et partagée. Le sujet se rapproche donc des modèles du monde du chapitre 11 et de la cartographie du chapitre 17. Il n'existe toujours pas de format d'ancrage adopté par tous les grands fabricants.

> ⏱ **État au 30/12/2026** — cadrage. Terme moins mis en avant à mesure que les casques reculent ; besoin technique intact pour la robotique, les jumeaux numériques et la collaboration sur site.
>
> 🔄 **À revoir si** un format d'ancrage spatial interopérable entre fabricants est adopté.

**Renvois** — Couche : Interagir, Percevoir, calculer.

---

## ◆◆ Affichages avancés

*Couche : Interagir · Nature : composant*

> **En clair.** Ce sont les composants qui amènent une image jusqu'à l'œil dans des lunettes ou un casque : un écran grand comme un ongle et un système optique qui conduit sa lumière.

**C'est le verrou physique de toute la première moitié du chapitre** : le confort, l'autonomie, le champ de vision et le coût des dispositifs portés sont commandés par l'affichage.

### Comment ça fonctionne

Deux sous-ensembles. Une **source d'image**, qui doit être extrêmement lumineuse pour rester visible en superposition à la lumière du jour, et minuscule. Un **système optique** qui achemine cette image jusqu'à l'œil — typiquement un guide d'onde, plaque transparente dans laquelle la lumière se propage par réflexions avant d'être extraite devant la pupille.

La source est souvent un **micro-LED** ou un **micro-OLED**, un écran de quelques millimètres qui contient plus d'un million de points. Le **guide d'onde** ressemble à un verre de lunettes ordinaire. La lumière y entre par le bord, rebondit à l'intérieur et ressort devant la pupille grâce à des motifs microscopiques.

**Le compromis qui borne tout.** **Champ de vision, luminosité, encombrement et rendement optique s'opposent deux à deux.** Élargir le champ de vision réduit la luminosité disponible ; améliorer le rendement complique la fabrication ; réduire l'encombrement limite le champ. **Aucune conception ne maximise les quatre**, et c'est la contrainte structurelle du domaine.

**Le problème du plein soleil.** Dehors, un mur blanc éclairé par le soleil est extrêmement lumineux. Pour qu'un texte reste visible par-dessus, il doit atteindre l'œil avec une luminosité de plusieurs milliers de nits, l'unité qui mesure la luminosité d'un écran. Si le guide optique ne transmet que 1 % de la lumière, une source devrait fournir cent fois plus : 300 000 nits pour en obtenir 3 000. Un téléphone très lumineux en produit quelques milliers. On comprend pourquoi l'affichage chauffe, consomme et reste souvent limité à quelques lignes de texte vert.

**Pourquoi afficher peu est un choix intelligent.** Allumer seulement les lettres d'une indication demande beaucoup moins d'énergie que remplir une image. Une flèche, un nom ou une traduction tiennent dans une petite zone. Un film, non. Les produits qui progressent sont ceux qui ont accepté cette limite.

### À quoi cela sert

On trouve ces composants dans les lunettes à affichage, les casques, les viseurs, les afficheurs tête haute des véhicules et des avions.

Ils rendent lisible une information sans détourner le regard et réduisent la taille d'un dispositif jusqu'à celle d'une monture ordinaire.

### Ce qui bloque encore

**Le rendement optique**, très faible dans les guides d'onde : une fraction seulement de la lumière produite atteint l'œil, ce qui impose des sources très puissantes et donc de la consommation et de la chaleur. **Les artefacts optiques** — irisations, images fantômes — inhérents à ces architectures. Et **le coût de fabrication**, ces composants exigeant des tolérances très fines sur des surfaces étendues.

### Conséquences et dépendances

**Ce que cela implique.** **Le progrès du domaine se mesure au rendement optique et à la luminosité par watt**, non au champ de vision annoncé. C'est la grandeur à surveiller, et elle est rarement publiée.

**De quoi ça dépend.** Ils dépendent de sources lumineuses microscopiques, de gravures très régulières sur du verre ou du carbure de silicium, d'un contrôle de la chaleur et d'un rendement de fabrication élevé.

### À ne pas confondre avec

Les **écrans** classiques, dont les contraintes n'ont rien de commun : un écran est regardé à distance, un affichage porté est traversé.

### Où en est-on à la fin de 2026

Le composant optique reste le facteur limitant. Counterpoint décrit les lunettes à affichage par guide d'onde comme un segment encore petit, freiné par le coût, la maturité et l'encombrement : les modèles sans affichage représentent 96 % des lunettes dotées d'IA livrées au premier semestre 2026.[^f31-counterpoint] La Ray-Ban Display de Meta est restée réservée au marché américain au moins jusqu'au printemps 2026, faute de volumes suffisants.[^f31-heise]

> ⏱ **État au 30/12/2026** — 🔬 émergent. Premiers produits à guide d'onde vendus, volumes limités par le coût et le rendement de fabrication ; le compromis fondamental n'est pas levé.
>
> 🔄 **À revoir si** un affichage porté atteint simultanément un large champ de vision, une luminosité utilisable en extérieur et une autonomie d'une journée.

**Renvois** — Couche : interagir.

---

## ◆◆ Suivi oculaire et gestuel

*Couche : Interagir, Percevoir · Nature : capacité*

> **En clair.** Des caméras observent vos yeux et vos mains. La machine sait alors ce que vous regardez et reconnaît un pincement de doigts, sans manette ni souris.

**C'est l'une des rares réponses au verrou de la couche** : capter une intention sans effort conscient ni dispositif tenu en main.

### Comment ça fonctionne

Le suivi oculaire éclaire l'œil en infrarouge et analyse les reflets pour estimer la direction du regard. Le suivi gestuel utilise des caméras et un modèle de la main pour estimer la position des articulations.

**Le roi Midas.** Dans la légende, tout ce que touchait le roi se changeait en or, y compris son repas. Une interface commandée par le seul regard a le même défaut : tout ce que l'on regarde se déclenche. Il faut donc un second signal, comme un pincement des doigts, pour distinguer regarder et vouloir.

**Ce que l'on économise en suivant le regard.** Prenons un champ de vision de 100 degrés de côté. On affiche en pleine résolution un carré de 20 degrés autour du regard, soit 4 % de l'image. Tout le reste est affiché avec quatre fois moins de détails dans chaque direction, donc seize fois moins de points, soit 6 %. Au total, on calcule environ 10 % des points. Le gain réel est plus faible, parce qu'il faut suivre l'œil et adoucir les transitions, mais il reste considérable.

La direction du regard révèle aussi ce qui attire votre attention, parfois avant que vous en ayez conscience. C'est une donnée très personnelle. Demandez si elle quitte l'appareil.

### À quoi cela sert

On le trouve dans les casques, les aides à la communication pour les personnes paralysées, les études de lecture, les simulateurs et les voitures qui surveillent l'attention du conducteur.

On désigne naturellement un élément en le regardant et l'on interagit sans tenir d'appareil. On allège aussi fortement le calcul en n'affichant en haute résolution que la zone regardée, car l'œil ne perçoit les détails que dans une petite région centrale.

### Ce qui bloque encore

**La désignation n'est pas la commande.** Regarder un objet ne signifie pas vouloir agir sur lui ; il faut un geste ou un signal de validation, ce qui ramène le problème initial. **La fatigue** : maintenir un geste dans le vide est épuisant sur la durée, phénomène bien documenté. **La robustesse** du suivi gestuel selon l'éclairage et les occultations. Et **la vie privée** : le regard révèle l'attention, l'intérêt et parfois l'état cognitif — c'est une donnée d'une sensibilité particulière.

### Conséquences et dépendances

**Ce que cela implique.** Ces modalités fonctionnent **en combinaison** et non isolément : regard pour désigner, geste ou voix pour confirmer. Aucune ne remplace à elle seule un dispositif de pointage.

**De quoi ça dépend.** Il dépend d'un étalonnage par utilisateur, de caméras bien placées, d'un éclairage maîtrisé et d'une politique claire sur les données de regard.

### Où en est-on à la fin de 2026

La combinaison du regard et d'un petit geste des doigts est devenue la convention des casques haut de gamme. Dans les lunettes légères, elle est plus difficile à loger, faute de place et d'énergie pour des caméras tournées vers l'œil. C'est l'une des raisons de l'intérêt porté au bracelet neuromusculaire, décrit plus loin, qui fournit la confirmation sans caméra.

> ⏱ **État au 30/12/2026** — 🏭 déployé dans les casques récents et les aides à la communication ; peu présent dans les lunettes légères, où la place et l'énergie manquent.
>
> 🔄 **À revoir si** une modalité de confirmation sans geste ni voix atteint une fiabilité utilisable.

**Renvois** — Couche : Interagir, percevoir.

---

## ◆◆ Haptique

*Couche : Interagir · Nature : capacité*

> **En clair.** L'haptique s'adresse au toucher. Elle va de la vibration d'un téléphone au gant qui vous fait sentir la résistance d'un objet virtuel.

![Personne en uniforme portant un casque de réalité virtuelle et des gants épais couverts de tuyaux.](../../../../assets/frontieres-technologiques-vol-2-31-gants-haptiques.webp){ width="640" }

*Un essai de gants haptiques sur une base américaine en 2021. De petites poches d'air appuient sur la peau pour imiter un contact. Crédit : Airman 1st Class Colin Hollowell, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Chief_Master_Sgt._Mark_Umfleet,_317th_Airlift_Wing_command_chief,_tests_HaptX_Gloves_Development_Kit_2_at_Dyess_Air_Force_Base,_Texas,_May_10,_2021.jpg), domaine public.*

**C'est le verrou de la téléopération**, et la perception du contact est ce qui manque le plus dans toute manipulation à distance — le chapitre 15 l'a établi.

### Deux familles très différentes

Le **retour tactile** stimule la peau — vibration, pression locale, texture — et il est relativement accessible. Le **retour de force** s'oppose au mouvement de l'utilisateur pour simuler la rigidité d'un objet ; il exige des actionneurs capables de produire des efforts significatifs, avec toutes les contraintes de la couche Agir.

**Pourquoi un mur virtuel paraît mou.** Vous avancez la main à 10 centimètres par seconde vers un mur simulé. Un ordinateur qui recalcule la situation 60 fois par seconde ne découvre le contact qu'après 1,7 millimètre de pénétration. Il pousse alors brusquement, vous reculez, il cesse, et le mur vibre. À 1 000 calculs par seconde, l'écart tombe à un dixième de millimètre et le mur devient crédible. L'image se contente de soixante rafraîchissements ; le toucher en demande plus de dix fois davantage.

**Sentir ce que l'on coud.** En chirurgie robotisée, le chirurgien manipule des instruments sans toucher le tissu. Pendant des années, il a appris à deviner l'effort en regardant le tissu se déformer. Redonner une sensation de force ne remplace pas l'expérience, mais ajoute une information que l'œil n'a pas.

### À quoi cela sert

La vibration d'un téléphone en est la forme la plus courante. Les manettes de jeu, les simulateurs de conduite, les gants de réalité virtuelle et les robots chirurgicaux en utilisent des formes plus élaborées.

Elle alerte sans bruit, confirme un geste, aide une personne malvoyante et permet à un opérateur distant de doser son effort.

### Ce qui bloque encore

**La bande passante de la sensation.** La peau et les récepteurs profonds perçoivent des variations très rapides ; restituer une sensation crédible exige une boucle de contrôle à haute fréquence, faute de quoi le contact paraît mou ou instable.

**La stabilité.** Un système de retour de force est une boucle fermée avec un humain dedans : mal réglée, elle oscille — et le chapitre 16 du volume 1 a montré pourquoi le délai en est l'ennemi.

**L'encombrement** : produire une force nécessite des actionneurs, donc de la masse portée sur la main ou le bras.

### Conséquences et dépendances

**Ce que cela implique.** L'haptique progresse nettement en **tactile** et reste difficile en **force**. C'est pourquoi les usages qui se déploient sont ceux où l'information de contact suffit — alerter, confirmer, texturer — et non ceux qui exigent de sentir une résistance.

**De quoi ça dépend.** Elle dépend d'actionneurs rapides, de capteurs de force au bout de l'outil, d'une liaison sans délai notable et d'une limite d'effort qui protège l'utilisateur.

### À ne pas confondre avec

La **vibration** simple, qui est une forme de retour tactile mais ne restitue ni texture ni force.

### Où en est-on à la fin de 2026

La chirurgie est l'usage le plus avancé du retour de force. La société Intuitive équipe son robot da Vinci 5 d'instruments qui restituent l'effort. Une analyse de 444 interventions du thorax montre que plus le réglage du retour de force est élevé, moins le chirurgien appuie sur les tissus.[^f31-thorax] Ces travaux mesurent bien l'effort exercé ; le bénéfice final pour les patients reste à établir par des études plus larges.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le tactile et, en chirurgie robotisée, pour le retour de force ; 🔬 émergent pour les gants et dispositifs portés à retour de force.
>
> 🔄 **À revoir si** un dispositif de retour de force porté atteint une fidélité utile dans un volume et une masse compatibles avec un usage prolongé.

**Renvois** — Couche : Interagir · Voir aussi : téléopération (ch. 15), peau électronique (ch. 7).

---

## ◆◆ Lunettes connectées

*Couche : Interagir · Nature : plateforme*

> **En clair.** Ce sont des lunettes d'apparence normale, équipées de petits haut-parleurs, d'un micro, souvent d'une caméra et parfois d'un minuscule affichage. Elles répondent à la voix et décrivent ce que vous avez devant vous.

![Lunettes de soleil noires d'apparence ordinaire, avec deux petits objectifs dans les coins.](../../../../assets/frontieres-technologiques-vol-2-31-lunettes.webp){ width="587" }

*Des lunettes Ray-Ban Stories. Les deux cercles dans les coins sont des caméras. Crédit : cavebear42, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ray-Ban_Stories.jpg), CC BY-SA 4.0.*

### Le pari de la simplicité

Ces dispositifs font **le pari inverse** : renoncer à l'affichage riche pour obtenir un objet portable toute la journée. Ce n'est pas une version simplifiée d'un casque, c'est une autre proposition.

On distingue trois niveaux. Les **lunettes audio** ne contiennent que des haut-parleurs et des micros. Les **lunettes à caméra** voient aussi ce que vous regardez et transmettent l'image à un assistant. Les **lunettes à affichage** projettent en plus un texte ou une flèche dans un coin de votre champ de vision. À chaque niveau, l'appareil devient plus utile, plus lourd et plus cher.

**Une journée ou une demi-heure.** Une branche de lunettes peut contenir une batterie d'environ 0,6 wattheure. Si l'appareil consomme un dixième de watt en veille active, il tient six heures. S'il filme, transmet et calcule à 1 watt, il s'arrête après trente-six minutes. Toute la conception découle de là : attendre presque sans rien faire, se réveiller brièvement et confier le reste au téléphone.

**Deux personnes face à la même monture.** Une personne malvoyante demande à ses lunettes de lire un menu ou de décrire un carrefour. Le bénéfice est immédiat. La personne assise en face voit une caméra braquée sur elle. Les deux points de vue sont fondés. La question n'est donc pas de savoir si l'objet est bon ou mauvais, mais où et comment il est acceptable.

### À quoi cela sert

On les voit dans la rue sous la forme de lunettes de soleil ou de vue, chez les livreurs et les techniciens, et de plus en plus comme aide pour les personnes malvoyantes ou malentendantes.

Elles captent une photo ou un son sans sortir d'appareil. Elles restituent une réponse par l'audio ou par un affichage sommaire, et donnent accès à un assistant qui voit ce que l'utilisateur voit.

### Ce qui bloque encore

**L'autonomie et la chaleur**, dans un volume qui n'autorise ni batterie significative ni dissipation. **L'acceptabilité sociale** d'un dispositif de capture porté en permanence — obstacle qui a fait échouer une vague antérieure et n'est pas résolu. Et **l'utilité marginale** face à un téléphone déjà présent.

### Conséquences et dépendances

**Ce que cela implique.** Le déplacement récent le plus significatif n'est pas l'affichage mais **l'assistant contextuel** : un dispositif qui voit et entend ce que l'utilisateur perçoit change la nature de l'interaction, indépendamment de sa capacité d'affichage. **C'est là que se joue la trajectoire, pas dans l'optique.**

**Sûreté et sécurité.** La personne filmée n'a rien accepté. Le voyant lumineux se remarque mal et peut être masqué. Avant d'autoriser ces lunettes dans un bureau, un atelier ou un cabinet, il faut décider ce qui peut être capté et où les enregistrements sont envoyés.

**De quoi ça dépend.** Elles dépendent d'un téléphone et d'un service en ligne pour les tâches lourdes, d'une batterie minuscule, d'un voyant de capture visible et de règles acceptées par l'entourage.

### À ne pas confondre avec

Les casques de réalité mixte, dont l'usage est sessionnel et non continu.

### Où en est-on à la fin de 2026

Cette famille est devenue le centre du marché. Les livraisons de lunettes dotées d'IA ont progressé de 263 % sur un an au premier semestre 2026, et Meta fournit 94 % des modèles sans affichage.[^f31-counterpoint] La dépendance à un seul fournisseur est donc très forte.

L'acceptabilité est devenue un sujet public. En mars 2026, une enquête a révélé que des sous-traitants visionnaient des scènes intimes filmées par ces lunettes. En septembre, Meta a annoncé une option pour refuser que ses vidéos servent à entraîner l'IA.[^f31-refus] L'entreprise a aussi présenté un modèle sans caméra.[^f31-sanscam] Un fabricant qui retire la caméra reconnaît ainsi que le verrou est au moins autant social que technique.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les modèles sans affichage, avec une croissance forte et un fournisseur dominant ; 🔬 émergent pour les modèles à affichage. Les usages filmés restent contestés.
>
> 🔄 **À revoir si** un dispositif porté en continu atteint une base d'utilisateurs quotidiens significative sur plusieurs années.

**Renvois** — Couche : interagir.

---

## ◆◆ Informatique portée

*Couche : Interagir, Percevoir · Nature : plateforme*

> **En clair.** Ce sont les objets électroniques que l'on garde sur soi : montre, bague, écouteurs, patch. Ils mesurent le pouls, le sommeil ou l'activité et préviennent quand quelque chose change.

**C'est la seule famille de cette couche dont la diffusion est massive et établie** — et elle démontre ce qui fonctionne : un dispositif qui ne demande aucune attention et rend un service continu.

### Comment une montre mesure-t-elle le pouls ?

Elle éclaire la peau avec une lumière verte. Le sang l'absorbe. À chaque battement, un peu plus de sang passe et un peu moins de lumière revient. Un capteur suit ces variations. La méthode s'appelle la **photopléthysmographie**. Elle fonctionne bien au repos et beaucoup moins pendant un sprint, quand la montre bouge. D'autres appareils y ajoutent des électrodes, qui relèvent l'activité électrique du cœur lorsqu'on pose un doigt dessus.

**Une bonne montre et beaucoup de fausses alertes.** Un million de personnes portent une montre qui recherche une arythmie. Parmi elles, 1 % sont réellement atteintes sans le savoir, soit 10 000. La montre en reconnaît 90 %, soit 9 000. Elle se trompe aussi chez 1 % des personnes saines, soit 9 900. Plus d'une alerte sur deux est donc fausse, avec un appareil pourtant performant. L'alerte n'est pas un diagnostic : elle invite à faire un examen plus précis.

**La tendance vaut mieux que la valeur.** Un capteur au poignet peut se tromper sur une mesure isolée et néanmoins montrer qu'un chiffre monte depuis trois semaines. Comparer une personne à elle-même est plus fiable que la comparer à une moyenne générale.

### À quoi cela sert

Ce sont les montres, les bagues, les écouteurs, les ceintures de sport et les patchs de suivi, que l'on trouve chez les sportifs, les patients chroniques et, dans certains métiers, les travailleurs isolés.

On suit des paramètres physiologiques en continu, on détecte une chute ou un rythme cardiaque anormal, on reçoit une notification discrète et l'on peut s'identifier ou payer.

### Ce qui bloque encore

**La qualité de la mesure.** Un capteur porté au poignet mesure dans des conditions défavorables — mouvement, contact variable, pigmentation, transpiration. **La dérive de mesure y est structurelle**, et c'est la limite de la couche Percevoir appliquée au corps.

**Le statut de la donnée** : entre le bien-être et le dispositif médical, la frontière réglementaire est nette et les exigences sans commune mesure. Un même capteur peut relever de l'un ou de l'autre selon ce qu'on en revendique.

**L'exploitation** : mesurer en continu produit un volume de données dont l'interprétation clinique n'est pas établie pour la plupart des paramètres.

### Conséquences et dépendances

**Ce que cela implique.** Le succès de cette famille tient à ce que **le dispositif ne demande rien à l'utilisateur** — c'est l'inverse exact de ce que demandent les casques. **C'est probablement l'enseignement le plus utile de la couche pour évaluer toute interface future.**

**Sûreté et sécurité.** Une fréquence cardiaque révèle le sommeil, le stress ou une grossesse. Un tracé de course révèle un domicile et des habitudes. Il faut vérifier qui reçoit ces données avant de généraliser un appareil dans une équipe.

**De quoi ça dépend.** Elle dépend de la qualité du contact avec la peau, d'algorithmes validés sur des populations variées, d'une batterie qui tient la nuit et d'un professionnel capable d'interpréter une alerte.

### Où en est-on à la fin de 2026

La mesure de la tension illustre les progrès et leurs limites. En novembre 2026, Google Research a publié un modèle qui repère l'hypertension avec les capteurs ordinaires d'une montre, sans brassard. Dans une étude de 196 participants, il a reconnu 65,8 % des personnes hypertendues, contre 55,3 % pour la mesure habituelle au cabinet.[^f31-tension] C'est un résultat de dépistage prometteur sur un petit groupe, pas un remplacement du tensiomètre.

La dépendance au service distant a aussi été rappelée. Fin août, une cyberattaque contre Boston Scientific a interrompu l'activation du suivi à distance de nouveaux implants cardiaques. Les implants continuaient à traiter les patients, mais les données devaient être relevées en consultation.[^f31-boston]

> ⏱ **État au 30/12/2026** — 🏭 déployé, diffusion de masse. Nouvelles fonctions de dépistage, notamment pour l'hypertension ; validation clinique et continuité des services distants restent les points à surveiller.
>
> 🔄 **À revoir si** un paramètre mesuré en continu par un dispositif grand public devient un critère de décision clinique reconnu.

**Renvois** — Couche : Interagir, percevoir.

---

## ◆◆ Interfaces neuromusculaires

*Couche : Interagir · Nature : capacité*

> **En clair.** Un bracelet capte les petits signaux électriques qui commandent vos doigts. Vous bougez à peine, et la machine comprend le geste. Il ne lit pas dans vos pensées, il lit un ordre déjà parti vers la main.

![Homme devant un écran où s'affichent des signaux électriques en rouge.](../../../../assets/frontieres-technologiques-vol-2-31-electromyographie.webp){ width="587" }

*Un enregistrement électromyographique à l'université d'Ottawa. Chaque salve correspond à la contraction d'un muscle. Crédit : D. Gordon E. Robertson, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:EMG_-_SIMI.jpg), CC BY-SA 3.0.*

**C'est la voie non invasive la plus crédible** pour capter une intention motrice — et elle contourne le verrou de la couche par un chemin inattendu.

### Comment ça fonctionne

Des électrodes placées sur la peau — au poignet, sur l'avant-bras — détectent l'activité électrique musculaire. Comme cette activité précède le mouvement, on peut détecter une intention de geste **même minime**, voire un geste seulement esquissé.

La technique porte le nom d'**électromyographie de surface**, ou EMG. Les médecins l'emploient depuis longtemps pour examiner un nerf. La nouveauté vient de l'apprentissage automatique, qui reconnaît un geste dans un signal confus, sans réglage long pour chaque personne.

**Écouter la porte plutôt que la pièce.** Le cerveau est une salle où des millions de voix parlent en même temps. Le nerf qui va vers la main est une porte par laquelle ne passent que les messages destinés aux doigts. Écouter à la porte donne beaucoup moins d'informations, mais des informations déjà triées. C'est pourquoi un simple bracelet peut faire mieux, pour commander une main, qu'un bonnet posé sur le crâne.

**Ce que le bracelet ne lit pas.** Il ne lit pas une pensée. Il détecte un ordre déjà envoyé à un muscle. Si vous imaginez un mouvement sans l'amorcer, il n'y a rien à capter. Cette limite est aussi une protection.

### À quoi cela sert

Elles se présentent sous la forme d'un bracelet associé à des lunettes, d'une commande de prothèse de main ou d'un outil de rééducation.

On commande un appareil d'un mouvement de doigt presque invisible, les mains occupées ou dans une poche. Des personnes qui ne peuvent plus bouger la main, mais dont les muscles reçoivent encore un signal, peuvent retrouver un moyen d'action.

### Ce qui bloque encore

**La variabilité entre individus et entre sessions** : la position des électrodes, l'anatomie et l'état de la peau modifient le signal, ce qui impose un étalonnage. **Le nombre de commandes distinctes**, limité. Et **la fatigue**, l'activation répétée de petits muscles étant inconfortable sur la durée.

### Conséquences et dépendances

**Ce que cela implique.** C'est une modalité **complémentaire**, adaptée à un petit nombre de commandes discrètes et discrètes — et non un remplacement d'un dispositif de pointage.

**De quoi ça dépend.** Elles dépendent d'un contact stable avec la peau, d'un modèle entraîné sur un grand nombre de personnes et d'un geste de confirmation qui évite les déclenchements involontaires.

### À ne pas confondre avec

Les **interfaces cerveau-machine**, qui captent l'activité cérébrale. Ici, on capte le signal **en aval du cerveau**, sur le trajet nerveux vers le muscle — ce qui est bien plus accessible et bien moins ambitieux.

### Où en est-on à la fin de 2026

Un produit grand public existe désormais. Le bracelet de Meta, vendu avec ses lunettes à affichage, permet d'écrire des lettres du doigt sur une surface quelconque. Cette écriture, d'abord testée sur deux messageries, a été ouverte à tous les utilisateurs au printemps 2026.[^f31-heise] La diffusion reste liée à celle des lunettes, donc faible et principalement américaine.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec un premier produit grand public vendu et l'écriture au doigt disponible ; diffusion limitée par celle des lunettes auxquelles il est associé.
>
> 🔄 **À revoir si** une interface de ce type devient une modalité d'entrée par défaut sur un dispositif grand public.

**Renvois** — Couche : interagir.

---

## ◆◆◆ Interfaces cerveau-machine

*Couche : Interagir, Percevoir · Nature : capacité*

> **En clair.** Des électrodes captent l'activité du cerveau, et un ordinateur la traduit en action : déplacer un curseur, écrire une phrase, bouger une prothèse. Ces dispositifs s'adressent aujourd'hui à des personnes lourdement handicapées.

Les résultats obtenus sont réels et spectaculaires. Ils portent encore sur un très petit nombre de personnes, et **l'écart entre le thérapeutique démontré, l'augmentation plausible et la spéculation y est le plus grand et le plus souvent effacé** de tout ce volume.

![Mains gantées branchant un connecteur sur le crâne d'un patient.](../../../../assets/frontieres-technologiques-vol-2-31-interface-cerveau.webp){ width="640" }

*Un chirurgien de l'université de Californie à San Francisco branche un dispositif expérimental. Le connecteur traverse la peau, ce qui limite l'usage au laboratoire. Crédit : Mike Cai Chen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Photograph-by-mikeCaiChen.jpg), CC0.*

### Deux grandes voies

**Les interfaces non invasives** captent l'activité électrique ou hémodynamique à travers le crâne. Sans risque chirurgical, mais **le signal est fortement atténué et brouillé** : le crâne et les tissus agissent comme un filtre. La résolution spatiale et le débit d'information restent faibles, et cette limite est physique.

**Les interfaces invasives** placent des électrodes au contact du tissu nerveux, ou à sa surface. Le signal est infiniment plus riche — on peut décoder des intentions motrices fines, et des travaux récents ont permis de restituer une parole à partir de l'activité corticale chez des personnes ayant perdu l'usage de la parole. Mais cela suppose une intervention chirurgicale.

**Trois distances, trois compromis.** On peut écouter un stade depuis la rue, depuis les tribunes ou au milieu des joueurs. Depuis la rue, on devine un but. C'est le bonnet d'électrodes. Depuis les tribunes, on suit le jeu. Ce sont les électrodes posées sur le cerveau ou sur son enveloppe, ou glissées dans un vaisseau sanguin. Au milieu des joueurs, on entend chaque parole. Ce sont les électrodes enfoncées dans le tissu. Plus on s'approche, plus le signal est riche et plus l'intervention est lourde.

**Décoder n'est pas lire les pensées.** Un système apprend à relier une activité enregistrée à une intention précise, par exemple « déplacer la main vers la gauche ». L'utilisateur s'entraîne, le modèle aussi. Il ne sait pas interpréter un souvenir ou une opinion. Les annonces qui parlent de lecture de pensée confondent un code appris à deux et un accès libre à l'esprit.

### Ce qui est démontré, et ce qui ne l'est pas

**Ce qui est démontré, précisément.** Chez un petit nombre de patients, sur des durées limitées : la commande d'un curseur ou d'un dispositif par la pensée ; la restitution partielle d'une parole ou d'un texte ; le contrôle d'une prothèse. **Ce sont des résultats cliniques réels**, et ils changent la vie des personnes concernées.

**Ce qui n'est pas démontré.** La durabilité sur des décennies ; le passage à un grand nombre de patients ; l'écriture d'information complexe vers le cerveau ; et tout usage d'augmentation chez des personnes en bonne santé.

**Traitement dans ce volume.** Principes, verrous, industrie et gouvernance. Les débats éthiques et sociaux que soulève cette famille sont légitimes et sérieux ; ce volume les signale sans les arbitrer.

### À quoi cela sert

On les rencontre dans des essais cliniques destinés à des personnes paralysées ou privées de parole, dans la recherche en neurosciences et, sous une forme beaucoup plus modeste, dans des bandeaux grand public.

Elles rendent une capacité de communiquer, d'utiliser un ordinateur ou de saisir un objet à des personnes qui l'avaient perdue.

### Ce qui bloque encore

**La durabilité de l'implant.** C'est le verrou dominant. Le tissu nerveux réagit à un corps étranger : une réponse inflammatoire et une encapsulation progressive dégradent le signal au fil des mois et des années. **Aucun dispositif n'a démontré une stabilité sur des décennies**, et c'est ce qui sépare la démonstration de l'usage courant.

**La chirurgie.** Elle limite intrinsèquement la population concernée à celle pour qui le bénéfice justifie le risque — c'est-à-dire aujourd'hui des situations de handicap sévère.

**Le décodage.** Il exige un étalonnage individuel et se dégrade dans le temps, l'activité neuronale enregistrée n'étant pas stable d'un jour à l'autre.

**Le cadre.** Essais cliniques, autorisation, responsabilité, et des questions nouvelles de protection des données neuronales que le droit traite mal.

### Conséquences et dépendances

**Ce que cela implique.** La trajectoire crédible à moyen terme est **thérapeutique**, sur des indications où le bénéfice justifie l'intervention. **L'augmentation chez des personnes en bonne santé suppose de résoudre la durabilité et de justifier un risque chirurgical pour un bénéfice non vital** — ce qui est un problème de nature différente, et non un prolongement du précédent.

**Sûreté et sécurité.** Un implant est un appareil connecté. Il faut des mises à jour signées, une commande locale en cas de coupure, un arrêt sûr et un plan si le fabricant disparaît. Le patient ne peut pas simplement changer d'appareil.

**De quoi ça dépend.** Elles dépendent d'un geste chirurgical reproductible, de matériaux tolérés par le tissu, d'un décodeur réajusté régulièrement, d'une énergie sans fil et d'une entreprise encore capable d'entretenir l'implant dans dix ans.

### À ne pas confondre avec

Les **interfaces neuromusculaires**, qui captent en aval du cerveau et sont sans commune mesure en accessibilité. Les **neuroprothèses**, qui stimulent pour restaurer une fonction et sont une famille distincte. Et les dispositifs **non invasifs grand public**, dont les capacités sont très inférieures à ce que leur nom suggère.

### Où en est-on à la fin de 2026

L'année 2026 a apporté un changement de statut. En mars, l'autorité chinoise a approuvé pour la première fois la vente d'une interface implantée. Le système de la société Neuracle s'adresse à des adultes partiellement paralysés après une lésion de la moelle épinière.[^f31-neuracle] Ses capteurs reposent sur l'enveloppe du cerveau, sans pénétrer le tissu, et commandent un gant pneumatique qui aide à saisir des objets.[^f31-neo] Le choix d'une électrode moins profonde a probablement facilité cette première autorisation.

Neuralink annonçait 21 personnes équipées au début de l'année.[^f31-neuralink21] Ses vidéos montrent un participant jouant à un jeu récent par la pensée, mais ces commandes avancées ne sont ouvertes qu'à une partie des participants et le dispositif reste expérimental, sans autorisation de vente.[^f31-gta] Paradromics a annoncé en juin sa première implantation dans un essai destiné à restaurer la communication.[^f31-paradromics]

Les difficultés sont tout aussi instructives. Synchron, qui passe par un vaisseau sanguin, a dû suspendre un essai en raison d'un problème technique sur le câble de son système.[^f31-synchron] La durabilité ne se limite donc pas au contact avec le cerveau : un fil, un connecteur ou une batterie peuvent décider de l'avenir d'un dispositif.

Le droit avance de façon dispersée. Le Chili a inscrit la protection de l'activité cérébrale dans sa Constitution dès 2021, et plusieurs États américains ont adopté des lois sur les données neuronales, avec des définitions différentes.[^f31-droit]

> ⏱ **État au 30/12/2026** — 🔬 émergent en usage thérapeutique, avec une première autorisation de vente en Chine en mars 2026 et des essais ailleurs ; 🔭 prospectif pour tout usage hors du soin. Durabilité à long terme non établie.
>
> 🔄 **À revoir si** un implant démontre une stabilité de signal sur plusieurs années chez plusieurs patients — c'est le seul signal qui déplacerait réellement la trajectoire.

**Renvois** — Couche : Interagir · Courant : NeuroTech (ch. 35).

---

## ◆◆ Neuroprothèses

*Couche : Interagir · Nature : plateforme*

> **En clair.** Une neuroprothèse envoie de petites impulsions électriques à un nerf ou au cerveau pour remplacer une fonction perdue. L'implant qui rend l'ouïe à une personne sourde en est l'exemple le plus répandu.

Elles fonctionnent **en écriture plutôt qu'en lecture**. Plusieurs sont déployées depuis des décennies, et cette antériorité est régulièrement oubliée dans les discussions sur les interfaces neuronales.

![Coupe de l'oreille montrant le processeur externe, l'implant sous la peau, l'électrode et le nerf auditif.](../../../../assets/frontieres-technologiques-vol-2-31-implant-cochleaire.webp){ width="440" }

*Un implant cochléaire (légendes en anglais : sound processor, processeur ; hearing nerve, nerf auditif). Le processeur extérieur capte le son, l'implant le transmet à une électrode enroulée dans la cochlée, et le nerf auditif porte le message au cerveau. Crédit : BruceBlaus, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Blausen_0244_CochlearImplant_01.png), CC BY 3.0.*

### Du plus établi au plus récent

**Ce qui est établi.** Des implants cochléaires restaurent une perception auditive chez des personnes sourdes depuis des décennies, avec des centaines de milliers de porteurs. La stimulation cérébrale profonde traite certains troubles moteurs. Des stimulateurs traitent des douleurs chroniques ou certaines épilepsies. **Ce sont des dispositifs médicaux courants, pas des prototypes.**

**Ce qui est émergent.** La restauration partielle de fonctions motrices ou sensorielles plus complexes — vision, toucher, mouvement — qui exige une précision de stimulation et un nombre de voies bien supérieurs.

L'implant cochléaire montre bien le principe. Un micro placé derrière l'oreille capte le son. Un petit ordinateur le découpe en bandes, des graves aux aigus. Un fil glissé dans l'oreille interne stimule le nerf auditif au bon endroit pour chaque bande. Le cerveau apprend ensuite, en quelques mois, à interpréter ces signaux inhabituels.

**Jouer du piano avec des moufles.** L'oreille interne utilise plusieurs milliers de cellules sensorielles pour distinguer les sons. Un implant cochléaire dispose d'une vingtaine d'électrodes. C'est comme jouer un morceau en appuyant sur plusieurs touches à la fois. La musique s'appauvrit, mais la parole reste souvent compréhensible, parce que le cerveau apprend à compléter. La réussite tient donc autant à l'apprentissage qu'à l'électronique.

**Pourquoi la vision est plus difficile.** L'œil transmet infiniment plus de détails que l'oreille, et l'image dépend de la position précise de chaque point stimulé. Restaurer quelques centaines de points permet de reconnaître une lettre agrandie, pas de retrouver un visage dans une foule.

### À quoi cela sert

On les rencontre en audiologie, en neurologie, dans les centres de la douleur et, depuis peu, en ophtalmologie.

Elles redonnent une audition utile, réduisent des tremblements, diminuent certaines douleurs et peuvent rendre une vision partielle à des personnes qui ne lisaient plus.

### Ce qui bloque encore

**La résolution de la stimulation** : stimuler avec une électrode active de nombreux neurones à la fois, ce qui limite la finesse de ce qu'on peut restituer. **La durabilité** de l'interface, comme pour la lecture. Et **l'énergie**, un dispositif implanté devant fonctionner des années sans intervention.

### Conséquences et dépendances

**Ce que cela implique.** L'écriture vers le système nerveux est **plus ancienne et plus déployée que la lecture** — l'inverse de ce que suggère l'attention portée au sujet. Et la difficulté croît avec la finesse de l'information à transmettre, non avec le principe.

**De quoi ça dépend.** Elles dépendent de nerfs encore vivants en aval de la lésion, d'une longue rééducation, d'un remboursement et d'un suivi pendant toute la vie du patient.

### Où en est-on à la fin de 2026

Le signal attendu par cette fiche est apparu. En juillet 2026, l'implant rétinien PRIMA a obtenu le marquage CE, qui autorise sa vente dans 30 pays européens pour une forme avancée de dégénérescence maculaire. La puce comporte 378 pixels alimentés par la lumière que projettent des lunettes spéciales. Dans l'essai, mené sur 38 patients, l'amélioration moyenne était de 25,5 lettres sur l'échelle de lecture, et 27 participants sur 32 ont déclaré lire des lettres, des chiffres ou des mots chez eux.[^f31-prima]

Il s'agit d'une vision partielle, en niveaux simplifiés, qui demande un entraînement. Il reste à former les équipes et à obtenir la prise en charge par les systèmes de santé. L'histoire du projet rappelle aussi la fragilité industrielle du secteur : la société française Pixium Vision l'avait développé, avant que Science Corporation n'en rachète les actifs en 2024.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour les indications établies ; première restauration partielle de la vision autorisée en Europe en juillet 2026, 🔬 émergent pour les fonctions plus complexes.
>
> 🔄 **À revoir si** une restauration sensorielle à haute résolution est autorisée en usage clinique courant.

**Renvois** — Couche : interagir.

---

## ◆ Interfaces vocales persistantes

*Couche : Interagir · Nature : capacité*

> **En clair.** Ce sont des appareils qui écoutent en permanence pour répondre dès qu'on leur parle, comme une enceinte de salon ou des écouteurs avec assistant.

### Comment ça fonctionne

**Écouter sans enregistrer.** Un petit circuit compare en permanence le son à un seul modèle : le mot de réveil. Tant qu'il ne le reconnaît pas, rien n'est transmis. Cette architecture est raisonnable, mais elle demande de la confiance, car l'utilisateur ne voit pas ce qui se passe. Un bouton physique qui coupe réellement le microphone rassure davantage qu'une phrase dans une politique de confidentialité.

Après le réveil, trois étapes s'enchaînent. La parole devient du texte, un modèle de langage comprend la demande, une voix de synthèse répond. Les systèmes les plus récents réunissent les trois dans un seul modèle, qui saisit aussi le ton et accepte d'être interrompu.

**Savoir se taire.** Un bon assistant persistant ne se juge pas seulement à ses réponses. Il doit reconnaître qu'on parle à quelqu'un d'autre, qu'une remarque n'appelle rien ou que le moment est mal choisi. C'est une compétence sociale, et elle est plus difficile à entraîner que la reconnaissance des mots.

### À quoi cela sert

Ce sont les enceintes domestiques, les assistants de voiture, les écouteurs et les lunettes qui attendent un mot de réveil.

On agit sans les mains et sans regarder, ce qui aide en conduisant, en cuisinant, en soignant un patient ou lorsque l'on voit mal un écran.

### Ce qui bloque encore

**L'acceptabilité d'une écoute permanente**, qui est l'obstacle principal et n'est pas technique. **Le contexte** : distinguer une instruction d'une conversation ordinaire reste imparfait. Et **l'usage en public**, parler à un dispositif restant socialement contraint.

### Conséquences et dépendances

**Ce que cela implique.** Le progrès des modèles de langage a levé la barrière de compréhension ; **le verrou restant est social**. C'est une illustration nette du raisonnement de cette couche.

**Sûreté et sécurité.** Une voix diffusée par une télévision ou un enregistrement peut donner un ordre. Une action sensible, comme un paiement ou l'ouverture d'une porte, doit donc exiger une confirmation par un autre moyen.

**De quoi ça dépend.** Elles dépendent d'une détection locale du mot de réveil, de microphones qui isolent la voix, d'un modèle capable de suivre une conversation et d'une façon visible de couper l'écoute.

### Où en est-on à la fin de 2026

Les modèles récents conversent beaucoup mieux, mais choisir le bon moment reste un problème ouvert. Une équipe menée par Google a construit un agent qui observe une personne en train de cuisiner ou de monter un meuble et ne parle que si c'est utile. Aucun des modèles essayés ne choisissait le bon moment de façon fiable sur de longues vidéos.[^f31-moment]

La disponibilité dépend aussi du droit. La nouvelle version de Siri fonctionne en Europe sur Mac et sur Vision Pro, mais restait absente de l'iPhone et de l'iPad à l'automne 2026, sur fond de désaccord entre Apple et l'Union européenne au sujet de l'ouverture aux concurrents.[^f31-siri]

> ⏱ **État au 30/12/2026** — 🏭 déployé au domicile et en voiture. Compréhension très améliorée ; intervention spontanée au bon moment encore peu fiable, et disponibilité inégale selon les régions.
>
> 🔄 **À revoir si** un dispositif d'écoute continue porté en public atteint une acceptation large.

**Renvois** — Couche : interagir.

---

## ◆◆ Augmentation humaine

*Couche : Interagir · Nature : cadrage*

> **En clair.** Il s'agit de donner à une personne en bonne santé une capacité qu'elle n'aurait pas naturellement : plus de force avec un exosquelette, plus de mémoire avec un assistant, ou, un jour peut-être, davantage avec un implant.

### Une intention plutôt qu'une technique

Elle regroupe des objets sans contrainte commune — un exosquelette, un implant, une aide cognitive — réunis par **une intention** et non par un mécanisme. C'est le test du cadrage du chapitre 2, et il échoue sur le premier critère.

**Les lunettes de vue et les jumelles.** Des lunettes ramènent une vision faible vers la vision habituelle. Des jumelles permettent de voir ce qu'aucun œil ne voit. Les premières réparent, les secondes augmentent, et pourtant personne ne s'en inquiète : on les pose quand on veut. La réversibilité explique une grande partie de notre tolérance. Un implant qui apporterait le même avantage poserait une question très différente, parce qu'on ne le pose pas sur la table en rentrant chez soi.

**Ce que le cadrage fait voir.** Une question réelle : **où passe la frontière entre restaurer et augmenter ?** Un dispositif conçu pour compenser un déficit peut, appliqué à une personne sans déficit, améliorer une capacité. Cette frontière n'est pas technique, elle est réglementaire, éthique et sociale — et elle détermine des régimes d'autorisation entièrement différents.

**Ce qu'il vous fait manquer.** **Le rapport bénéfice-risque.** Pour une restauration, le bénéfice est élevé et le risque accepté. Pour une augmentation chez une personne en bonne santé, **le bénéfice doit être considérable pour justifier un risque non nul** — et cette asymétrie est ce qui explique l'écart entre les deux trajectoires, bien plus que la difficulté technique.

**La pression du groupe.** Un outil facultatif cesse de l'être quand tous les autres l'emploient. Si un exosquelette permet de porter davantage, un employeur peut augmenter la charge au lieu de soulager le dos. Le bénéfice technique est alors réel et le bénéfice humain nul. Il faut donc décider à l'avance à quoi servira le gain.

**Traitement dans ce volume.** Les débats sur l'augmentation humaine — équité d'accès, consentement, pression sociale, définition de la norme — sont sérieux et n'appartiennent pas à ce volume, qui expose les positions sans arbitrer.

### À quoi cela sert

L'expression revient dans les programmes militaires, le sport, l'ergonomie industrielle, la prospective et la communication des entreprises de neurotechnologies.

### Conséquences et dépendances

**Ce que cela implique.** Les technologies d'augmentation qui se diffusent sont celles dont le risque est **faible, non invasif et réversible** : dispositifs portés plutôt qu'implantés. Celles qui exigent une intervention restent confinées au thérapeutique, et cela ne tient pas à leur maturité.

### À ne pas confondre avec

Les **exosquelettes**, dispositifs concrets dont l'usage principal est l'assistance à l'effort en milieu professionnel, et qui relèvent de la couche Agir.

### Où en est-on à la fin de 2026

Les produits qui avancent sont bien portés, amovibles et non médicaux. La société Hypershell a dévoilé en septembre un exosquelette de loisir qui assiste les hanches et les genoux et se range dans un sac à dos.[^f31-hypershell] Nike prévoit de commercialiser en 2028 une chaussure motorisée, présentée comme un vélo électrique pour les pieds.[^f31-nike]

Du côté des implants, aucune autorisation de 2026 ne concerne une personne en bonne santé. L'écart entre les deux trajectoires annoncé par cette fiche reste donc entier.

> ⏱ **État au 30/12/2026** — cadrage. Les dispositifs portés et réversibles arrivent chez le consommateur ; les implants restent réservés au soin.
>
> 🔄 **À revoir si** un dispositif d'augmentation non thérapeutique fait l'objet d'un cadre d'autorisation spécifique.

**Renvois** — Couche : interagir.

---

## Interagir à la fin de 2026 : ce qui a changé en un an

Trois mouvements se dégagent des douze fiches. Le premier est commercial : l'objet le plus simple a gagné. Les lunettes sans affichage, les montres et les bagues se diffusent parce qu'elles demandent peu d'efforts. Les casques, bien plus puissants, reculent en part de marché.

Le deuxième est médical. Deux dispositifs qui étaient encore des essais ont reçu une autorisation de vente : une interface cerveau-machine en Chine et un implant rétinien en Europe. Dans les deux cas, l'indication est précise, le bénéfice est mesuré et les patients n'ont pas de solution équivalente.

Le troisième est social. L'assistant comprend désormais la parole et l'image. Le débat porte donc sur le moment où il intervient, sur la personne filmée en face et sur ce que deviennent les données.

| Idée courante | Ce que montre la fin de 2026 |
|---|---|
| « Le casque remplacera l'écran » | Il recule en part de marché ; les lunettes simples progressent |
| « Les implants cérébraux arrivent pour tous » | Les autorisations concernent des patients précis, pas des personnes en bonne santé |
| « Un bracelet lit les pensées » | Il capte un ordre déjà envoyé à un muscle |
| « Une montre pose un diagnostic » | Elle dépiste et invite à faire un examen |
| « Le verrou est la compréhension de la voix » | Il est devenu le bon moment, la confiance et l'acceptation |

[^f31-idc]: IDC, [les livraisons de casques et de lunettes au deuxième trimestre 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/), septembre 2026.
[^f31-vision]: The Register, [le recul des ventes de casques en 2025](https://www.theregister.com/2026/01/02/apple_vision_pro_meta_quest_sales_drop/), janvier 2026.
[^f31-counterpoint]: Counterpoint, [les lunettes dotées d'IA au premier semestre 2026](https://counterpointresearch.com/en/insights/global-ai-glasses-shipments-surge-263-percent-yoy-with-display-less-ai-glasses), septembre 2026.
[^f31-heise]: Heise, [l'écriture au doigt ouverte à tous sur les lunettes de Meta](https://heise.de/-11296634), 2026.
[^f31-thorax]: Journal of Robotic Surgery, [retour de force et chirurgie du thorax](https://link.springer.com/article/10.1007/s11701-025-02781-9), 2025.
[^f31-refus]: Next, [refuser que ses vidéos entraînent l'IA de Meta](https://next.ink/brief-article/les-utilisateurs-de-lunettes-meta-pourront-refuser-que-leurs-videos-entrainent-lia/), septembre 2026.
[^f31-sanscam]: Le Monde, [des lunettes connectées sans caméra](https://www.lemonde.fr/pixels/article/2026/09/24/meta-annonce-une-nouvelle-paire-de-lunettes-connectees-sans-camera_6781448_4408996.html), septembre 2026.
[^f31-tension]: The Decoder, [dépister l'hypertension avec une montre ordinaire](https://the-decoder.com/googles-ai-detects-high-blood-pressure-from-a-regular-smartwatch-without-a-cuff/), novembre 2026.
[^f31-boston]: Numerama, [la cyberattaque contre Boston Scientific et les implants cardiaques](https://www.numerama.com/cyberguerre/2322405-apres-une-cyberattaque-les-nouveaux-pacemakers-de-ce-geant-de-la-sante-ne-peuvent-plus-transmettre-leurs-donnees-a-distance.html), septembre 2026.
[^f31-neuracle]: Agence Anadolu, [la Chine approuve une première interface cerveau-machine implantable](https://aa.com.tr/en/asia-pacific/china-approves-1st-implantable-brain-computer-interface-device/3863286), mars 2026.
[^f31-neo]: The Next Web, [le fonctionnement de l'implant approuvé en Chine](https://thenextweb.com/news/brain-implants-bci-china-neuralink-commercial-race), juin 2026.
[^f31-neuralink21]: The Debrief, [Neuralink annonce 21 participants](https://thedebrief.org/tech/neuralink-reaches-21-patients-as-elon-musk-continues-push-for-high-volume-brain-chip-production), février 2026.
[^f31-gta]: Numerama, [jouer par la pensée, une démonstration encore expérimentale](https://www.numerama.com/pop-culture/2380513-gta-6-tetraplegique-il-joue-sans-manette-uniquement-par-la-pensee.html), novembre 2026.
[^f31-paradromics]: Université du Michigan, [première implantation du système de Paradromics](https://www.eurekalert.org/news-releases/1132431), juin 2026.
[^f31-synchron]: BioWorld, [avancées et arrêts des interfaces cerveau-machine](https://www.bioworld.com/keywords/23746-synchron-inc), décembre 2026.
[^f31-droit]: KFF Health News, [les lois américaines sur les données cérébrales](https://kffhealthnews.org/news/article/colorado-california-montana-states-neural-data-privacy-laws-neurorights/), 2025.
[^f31-prima]: New Atlas, [l'implant rétinien PRIMA autorisé en Europe](https://newatlas.com/medical-tech/vision-restoring-retinal-implant-approval-europe/), juillet 2026.
[^f31-moment]: The Decoder, [apprendre à un assistant vidéo quand proposer son aide](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/), novembre 2026.
[^f31-siri]: Numerama, [l'absence de Siri AI sur iPhone en Europe](https://www.numerama.com/tech/2346319-sans-siri-ai-en-europe-faut-il-craindre-quapple-ne-lance-plus-ses-nouveautes-chez-nous.html), octobre 2026.
[^f31-hypershell]: Tom's Guide, [un exosquelette de loisir présenté à l'IFA 2026](https://www.tomsguide.com/wellness/fitness/hypershell-halo-ifa-2026), septembre 2026.
[^f31-nike]: NPR, [les chaussures motorisées de Nike](https://www.npr.org/2026/02/10/nx-s1-5698195/nike-amplify-bionic-sneakers), février 2026.

---
