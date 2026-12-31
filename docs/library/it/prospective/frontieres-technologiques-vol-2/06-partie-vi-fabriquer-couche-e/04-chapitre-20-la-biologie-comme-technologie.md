---
title: Chapitre 20 — La biologie comme technologie
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie VI — Fabriquer (couche E)
  - index.md
---

Depuis des millénaires, l'humanité fait travailler des microbes pour obtenir du pain, du vin ou du fromage. Ce chapitre raconte la suite de cette histoire : on ne se contente plus de choisir la bonne levure, on écrit une partie de son programme.

Le vivant ajoute une difficulté que ne connaît aucune autre matière. **Il varie.** Deux cultures conduites de la même manière ne donnent pas exactement le même résultat.

Le chapitre explique des mécanismes, des obstacles industriels, une économie et des règles. **Il ne décrit aucun protocole, aucune méthode expérimentale et aucun paramètre de mise en œuvre**, même lorsque ces informations sont publiques.

---

## ◆◆◆ Édition génomique

*Couche : Fabriquer · Nature : capacité*

> **En clair.** C'est l'art de modifier l'ADN d'une cellule vivante à un endroit précis, comme on corrige un mot dans un très long texte. L'outil le plus connu s'appelle CRISPR.

C'est la capacité qui a transformé la biologie d'une science d'observation en une discipline d'intervention — et le vocabulaire du domaine mélange des techniques dont la précision et les risques diffèrent nettement.

![Modèle en trois dimensions d'une protéine rouge et orange entourant un brin violet.](../../../../assets/frontieres-technologiques-vol-2-20-cas9.webp){ width="528" }

*La protéine Cas9. En violet, le guide qui reconnaît la séquence d'ADN à couper. Crédit : d'après Nishimasu et autres, structure 4OO8, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Streptococcus_pyogenes_Cas9-DNA-RNA_complex_PDB_4OO8.png), CC0.*

### Le principe

Toutes les techniques modernes reposent sur un mécanisme en deux temps : un **élément de reconnaissance** programmable guide une machinerie moléculaire vers une position précise du génome, où elle intervient. C'est ce ciblage programmable qui a tout changé — auparavant, modifier une position choisie était laborieux et peu fiable.

CRISPR vient des bactéries. Elles gardent en mémoire des morceaux de l'ADN des virus qui les ont attaquées et s'en servent pour reconnaître l'ennemi et le couper. Emmanuelle Charpentier et Jennifer Doudna ont montré en 2012 que l'on pouvait choisir soi-même le morceau à reconnaître. Elles ont reçu le prix Nobel de chimie en 2020.

### Trois générations d'outils

La **coupure et réparation** intervient en coupant les deux brins d'ADN. La cellule répare ensuite par ses propres mécanismes, dont le résultat n'est pas entièrement prévisible : on oriente, on ne dicte pas. Efficace pour désactiver un gène, imprécis pour en corriger un.

L'**édition de base** modifie chimiquement une unité de l'ADN sans couper les deux brins. Plus précis, mais limité à certains types de changements.

L'**édition amorcée** permet des modifications plus variées en apportant avec l'outil une matrice de ce qu'il faut écrire. Plus polyvalent, plus complexe, et d'efficacité variable selon les contextes.

On peut comparer la première à des ciseaux, la deuxième à une gomme et un crayon qui changent une seule lettre, la troisième à une fonction « rechercher et remplacer ».

**Chercher une erreur dans trois milliards de lettres.** Le génome humain compte environ trois milliards de lettres. L'outil reconnaît une suite d'une vingtaine d'entre elles, ce qui suffit en théorie à désigner un seul endroit. Mais il tolère parfois une ou deux différences, et les endroits ressemblants existent. Si une erreur survient dans une cellule sur dix mille, il faut lire énormément de cellules pour la voir. Ne pas avoir trouvé d'effet hors cible ne signifie donc pas qu'il n'y en a pas : cela dépend de la profondeur de la recherche.

**Pourquoi le foie vient en premier.** Le sang y passe entièrement, et les particules utilisées pour transporter l'outil s'y accumulent naturellement. Les maladies dont l'origine se trouve dans le foie sont donc traitées d'abord, quelle que soit leur importance relative. Le calendrier de cette médecine suit l'anatomie et la logistique, bien avant les priorités de santé publique.

### À quoi cela sert

La médecine en parle le plus, mais l'agriculture, la recherche fondamentale, l'industrie des enzymes et le diagnostic l'utilisent quotidiennement.

On corrige, on désactive ou l'on introduit une séquence. On construit ainsi des modèles pour comprendre une maladie, on améliore des organismes producteurs et l'on développe des traitements pour des maladies génétiques bien caractérisées.

### Ce qui bloque encore

**Les effets hors cible.** L'élément de reconnaissance peut s'apparier à des positions ressemblantes ailleurs dans le génome, produisant des modifications non voulues. **Les détecter suppose de chercher des événements rares dans un très grand génome** — c'est un problème de détection de signal faible, au sens de la couche Percevoir, et les méthodes de détection progressent moins vite que les méthodes d'édition.

**L'efficacité partielle.** Toutes les cellules d'une population ne sont pas modifiées. On obtient un mélange, et la proportion suffisante dépend entièrement de l'application.

**L'acheminement.** Amener l'outil dans les bonnes cellules d'un organisme vivant est souvent plus difficile que l'édition elle-même. **C'est le verrou dominant du thérapeutique**, et il est traité à l'entrée « thérapies géniques ».

**Le cadre.** Les régimes juridiques diffèrent fortement selon les juridictions et selon qu'il s'agit de cellules somatiques ou de la lignée germinale — cette dernière faisant l'objet de restrictions ou d'interdictions très larges.

### Conséquences et dépendances

**Ce que cela implique.** **On ne modifie pas un génome comme on modifie un fichier.** On applique un procédé dont le résultat est statistique et doit être vérifié — ce qui déplace le coût vers la validation, thème récurrent de ce chapitre.

**Sûreté et sécurité.** Le chapitre traite la biosécurité comme condition de diffusion, à l'entrée dédiée. Aucune information de mise en œuvre ne figure ici.

**De quoi ça dépend.** Elle dépend de la connaissance du gène visé, d'un moyen d'acheminer l'outil dans les bonnes cellules, de méthodes de séquençage pour vérifier le résultat et d'un suivi des patients sur de nombreuses années.

### À ne pas confondre avec

**La thérapie génique**, qui est une application clinique et dont la difficulté principale est l'acheminement. **La transgénèse** classique, qui insère une séquence sans ciblage précis. **Le séquençage**, qui lit sans modifier.

### Où en est-on à la fin de 2026

L'édition pratiquée directement dans le corps approche de sa première autorisation. L'agence américaine examine en priorité le traitement lonvo-z d'Intellia contre l'angio-œdème héréditaire, avec une décision attendue le 10 mars 2027.[^f20-lonvo] Dans l'essai de phase 3, 62 % des patients traités n'ont eu aucune crise pendant six mois, contre 11 % avec le placebo.[^f20-singularity] La prudence demeure : un autre traitement de la même entreprise a vu ses essais suspendus après un signal hépatique.

Une seconde évolution pourrait compter davantage. La même agence a proposé un cadre pour des traitements conçus pour quelques patients, voire un seul, en autorisant une **plateforme** plutôt que chaque variante.[^f20-chop] C'est une réponse institutionnelle à un problème que la technique ne pouvait pas résoudre seule.

> ⏱ **État au 30/12/2026** — 🏭 déployé en recherche et en agriculture selon les juridictions ; 🔬 émergent en thérapeutique. Premier traitement d'édition directe dans le corps en examen prioritaire aux États-Unis, avec une décision attendue en mars 2027.
>
> 🔄 **À revoir si** une méthode de détection exhaustive des effets hors cible devient assez rapide et fiable pour être appliquée en routine.

**Renvois** — Couche : Fabriquer · Courant : BioTech (ch. 35) · Convergence : biologie programmable (41).

---

## ◆◆◆ Biologie synthétique

*Couche : Fabriquer · Nature : famille*

> **En clair.** La biologie synthétique veut traiter le vivant comme un ingénieur traite l'électronique : prendre des pièces dont on connaît la fonction, les assembler et obtenir une cellule qui fait ce que l'on a prévu.

C'est **le programme intellectuel qui donne son nom à la convergence du dossier 41** : passer de la découverte de fonctions biologiques à leur conception.

### Un exemple

On prend une levure de boulanger. On lui ajoute les instructions qui, chez une plante, fabriquent une substance utile. Nourrie de sucre, la levure produit alors cette substance. L'artémisinine, un médicament contre le paludisme que l'on extrayait d'une plante, a été obtenue de cette manière.

### Comment ça fonctionne

L'ambition est de traiter des séquences génétiques comme des composants : des éléments qui déclenchent l'expression d'un gène, des séquences codant une fonction, des circuits qui combinent ces éléments pour produire un comportement — par exemple qu'une cellule produise une molécule uniquement en présence d'un signal donné.

Le travail se fait sur un **châssis** : un organisme hôte, souvent simplifié, dans lequel on introduit le circuit conçu.

**Ce qui distingue cette approche.** Elle vise la **réutilisabilité** : un élément caractérisé une fois devrait fonctionner de la même manière dans un autre assemblage. C'est le pari de l'ingénierie appliqué au vivant.

**Des briques qui se parlent.** Un ingénieur électricien peut brancher une lampe sans modifier l'interrupteur. En biologie, ajouter une lampe fait baisser la tension de toute la maison, parce que tous les appareils puisent dans la même réserve d'énergie et de matière. C'est ce que signifie l'absence de composabilité. Un circuit conçu séparément doit donc être réajusté dans chaque hôte, et ce réajustement occupe l'essentiel du temps.

**L'évolution travaille contre vous.** Une cellule modifiée produit votre molécule, et cela la fatigue. Une cellule qui perd la modification grandit plus vite. Au bout de quelques dizaines de générations, ce sont les paresseuses qui peuplent la cuve. Aucun autre domaine de l'ingénierie ne doit composer avec des pièces qui ont intérêt à ne pas faire leur travail.

### À quoi cela sert

Elle se cache dans des arômes, des enzymes de lessive, de l'insuline, des protéines alimentaires, des matériaux et des tests de diagnostic.

On produit des molécules complexes par voie biologique, on construit des cellules capables de signaler la présence d'une substance et l'on conçoit des organismes utiles à la chimie, à l'alimentation ou aux matériaux.

### Ce qui bloque encore

**La composabilité n'est pas acquise.** Un élément caractérisé isolément se comporte différemment une fois assemblé, parce que les composants partagent les ressources de la cellule et interagissent avec son métabolisme. **Le tout n'est pas la somme des parties**, et c'est la difficulté structurelle du domaine.

S'y ajoutent **la charge métabolique** — un circuit ajouté détourne des ressources et ralentit l'hôte, qui tend à éliminer la modification par sélection naturelle sur les générations —, la **variabilité** entre cellules d'une même population, et le **délai** des cycles de conception-construction-test, qui se comptent en semaines.

### Conséquences et dépendances

**Ce que cela implique.** L'automatisation des cycles expérimentaux — entrée « laboratoires autonomes » — attaque directement le dernier point. **C'est ce qui relie ce domaine à la convergence 41 : le verrou est la vitesse de la boucle, pas la capacité de conception.**

**De quoi ça dépend.** Elle dépend de la synthèse d'ADN, dont le prix a beaucoup baissé, d'organismes hôtes bien connus, de moyens de mesure rapides et de cuves pour changer d'échelle.

### À ne pas confondre avec

**L'édition génomique**, qui modifie un organisme existant ; ici, on construit une fonction. **La biologie de synthèse au sens de créer la vie**, qui n'est pas le sujet et détourne l'attention des enjeux réels.

### Où en est-on à la fin de 2026

La filière se relève d'une période difficile, où plusieurs entreprises très valorisées ont constaté que leurs molécules coûtaient plus cher que celles du pétrole. Les acheteurs publics lui offrent une nouvelle porte d'entrée. Le Pentagone finance ainsi une installation de 20 000 litres pour produire par voie microbienne des composés chimiques jugés essentiels.[^f20-biosphere] L'argument n'est plus le prix ni l'écologie, mais la sécurité d'approvisionnement.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des segments 🏭 déployés en production de molécules. L'argument de la souveraineté remplace en partie celui du coût ; la composabilité reste ouverte.
>
> 🔄 **À revoir si** un ensemble d'éléments génétiques démontre un comportement prévisible et reproductible dans des châssis différents.

**Renvois** — Couche : Fabriquer · Convergence : biologie programmable (41).

---

## ◆◆◆ Conception de protéines

*Couche : Apprendre et décider, Fabriquer · Nature : capacité*

> **En clair.** Une protéine est une petite machine du vivant dont la forme décide de l'action. On sait désormais en dessiner de nouvelles par ordinateur, qui n'ont jamais existé dans la nature, pour qu'elles s'accrochent à une cible ou accélèrent une réaction.

C'est **la convergence entre apprentissage automatique et biologie la plus avancée**, et elle illustre un déplacement de goulet particulièrement net.

### Trois problèmes que l'on confond

**Prédire la forme à partir de la séquence.** Étant donné une séquence d'acides aminés, quelle structure tridimensionnelle adopte-t-elle ? Ce problème, ouvert pendant des décennies, a connu des progrès considérables.

**Concevoir une séquence pour une forme voulue** — le problème inverse. Il s'est révélé plus abordable que prévu.

**Concevoir pour une fonction.** Le plus difficile, et celui qui compte. **Connaître la forme d'une protéine ne suffit pas à connaître sa fonction** : celle-ci dépend aussi de ses partenaires, de sa localisation, de sa concentration et de son environnement chimique.

La prédiction de forme a été transformée par AlphaFold, de Google DeepMind. Le prix Nobel de chimie 2024 a récompensé à la fois ces travaux et ceux de David Baker sur la conception de protéines nouvelles.

**Le serrurier et la porte.** Prédire la forme d'une protéine revient à dessiner une clé à partir de sa recette. Concevoir une clé pour une serrure donnée est déjà plus difficile. Mais ouvrir la porte suppose aussi que la clé supporte l'humidité, qu'elle ne s'accroche pas à toutes les autres serrures de l'immeuble et qu'on sache la fabriquer par milliers. Les succès annoncés concernent en général les deux premières étapes. Un médicament exige toutes les autres.

**Un entonnoir en chiffres.** Supposons mille candidats conçus par ordinateur en une journée. Cent se produisent correctement. Vingt se lient à la cible. Trois le font assez fort. Un seul reste stable et sans danger apparent. Doubler le nombre de candidats de départ coûte presque rien. Doubler la capacité de test coûte un laboratoire.

### À quoi cela sert

Vous rencontrerez le sujet dans la recherche de médicaments, les enzymes industrielles, les vaccins, le diagnostic et les annonces des laboratoires d'IA.

On conçoit une molécule qui se lie à une cible choisie, une enzyme qui accélère une réaction voulue, une protéine assez stable pour un usage industriel ou un vaccin fondé sur une structure dessinée.

### Ce qui bloque encore

**La validation expérimentale.** Générer des candidats est devenu rapide et peu coûteux ; les tester reste lent et cher. **Le goulet s'est déplacé de la conception vers la vérification** — et il s'est aggravé, puisqu'on produit désormais plus de candidats qu'on ne peut en tester.

S'y ajoutent la **fonction contre la forme**, déjà évoquée ; le fait que les données d'entraînement sont **biaisées vers les protéines faciles à cristalliser**, donc pas représentatives ; et la difficulté de prédire le comportement dans un organisme entier plutôt qu'en tube.

### Conséquences et dépendances

**Ce que cela implique.** Le résultat contre-intuitif du dossier 37 s'applique directement : **la valeur marginale d'un meilleur modèle de conception décroît, celle d'un moyen de validation plus rapide augmente.** C'est l'inverse de la répartition actuelle de l'attention.

**De quoi ça dépend.** Elle dépend de grandes bases de structures connues, de modèles d'IA, de la synthèse d'ADN et de laboratoires capables de tester vite des centaines de candidats.

### À ne pas confondre avec

**La prédiction de structure**, qui est un problème résolu à un degré utile, alors que la conception fonctionnelle ne l'est pas. Les deux sont régulièrement présentés comme un seul succès.

### Où en est-on à la fin de 2026

Les annonces se sont succédé cet automne. Des chercheurs ont redessiné par IA des enzymes capables de couper des protéines choisies,[^f20-proteases] ce qui touche à la fonction et pas seulement à la forme. OpenAI affirme que ses modèles généralistes conçoivent des protéines par simple raisonnement, avec des liaisons confirmées en laboratoire sur cinq cibles.[^f20-openai] Google DeepMind propose de son côté un marquage discret des séquences conçues par IA, afin d'en retrouver l'origine.[^f20-synthid]

Si des modèles ordinaires acquièrent cette capacité, elle se diffuse à tous leurs utilisateurs. C'est une bonne nouvelle pour les petits laboratoires et une raison de plus de prendre au sérieux la fiche consacrée à la biosécurité.

> ⏱ **État au 30/12/2026** — 🔬 émergent, en diffusion rapide, désormais accessible à des modèles généralistes selon leurs éditeurs. Premières fonctions enzymatiques complexes conçues ; aucun taux de validation publié de façon standardisée.
>
> 🔄 **À revoir si** le taux de validation expérimentale des protéines conçues devient publié de façon standardisée, ce qui permettrait de mesurer le progrès réel.

**Renvois** — Couche : Apprendre et décider, Fabriquer · Convergences : biologie programmable (41), découverte scientifique (37).

---

## ◆◆ Thérapies géniques et cellulaires

*Couche : Fabriquer · Nature : famille*

> **En clair.** Un médicament ordinaire se prend tous les jours. Ces traitements cherchent à corriger la cause une fois pour toutes, en apportant un gène qui manque ou en donnant au malade des cellules modifiées.

### Deux approches

La **thérapie génique** apporte une séquence corrective aux cellules du patient, généralement à l'aide d'un vecteur viral modifié. La **thérapie cellulaire** prélève des cellules, les modifie hors du corps, les multiplie et les réinjecte.

Un **vecteur viral** est un virus que l'on a vidé de ce qui rend malade pour n'en garder que la capacité d'entrer dans une cellule. Il sert de facteur. Les cellules **CAR-T** sont l'exemple le plus connu de la seconde approche : on prélève des globules blancs du malade, on leur apprend à reconnaître son cancer, on les multiplie et on les lui rend.

**Le problème du paiement unique.** Un traitement classique coûte 50 000 euros par an pendant quarante ans, soit deux millions au total. Un traitement génique coûte deux millions en une fois. La somme est identique, le budget de l'année ne l'est pas. S'ajoute une incertitude : l'effet durera-t-il vingt ans ? Des systèmes de santé négocient donc un paiement échelonné, qui s'interrompt si le bénéfice disparaît. Il faut alors suivre chaque patient pendant des années, ce qui est une tâche administrative autant que médicale.

### À quoi cela sert

Vous rencontrerez le sujet dans certains cancers du sang, dans des maladies rares de l'enfant, en ophtalmologie et dans les débats sur le prix des médicaments.

On traite des maladies génétiques jusque-là sans recours, on obtient parfois une rémission durable après une seule administration et l'on agit sur des mécanismes hors de portée des molécules classiques.

### Ce qui bloque encore

**L'acheminement.** Amener la séquence dans les bonnes cellules, en quantité suffisante, sans toucher les autres, est le problème central. Les vecteurs ont des capacités limitées, une immunogénicité, et un ciblage tissulaire imparfait.

**La production.** Ce sont des produits vivants ou biologiques, fabriqués par lot, souvent personnalisés — **chaque patient peut correspondre à un lot**. L'économie n'a rien de commun avec celle d'un médicament de synthèse, et le coût unitaire ne baisse pas par la série de la même manière.

**Le remboursement.** Un traitement administré une fois, potentiellement curatif, avec un coût très élevé et un bénéfice étalé sur des décennies, ne s'insère pas dans les mécanismes de financement conçus pour des traitements chroniques. **C'est une difficulté institutionnelle, et elle conditionne l'accès autant que la technique.**

### Conséquences et dépendances

**Ce que cela implique.** C'est un domaine où **la capacité technique est démontrée et où la diffusion est bornée par la production et le financement** — configuration que le volume 1 a rencontrée à plusieurs reprises.

**De quoi ça dépend.** Ces traitements exigent des vecteurs, des salles de production très propres, une logistique au froid, des hôpitaux formés et un payeur capable d'étaler une dépense.

### À ne pas confondre avec

**L'édition génomique**, qui est l'outil ; ici, il s'agit de son application clinique, avec ses propres verrous.

### Où en est-on à la fin de 2026

La tendance la plus importante consiste à modifier les cellules immunitaires directement dans le corps, sans les prélever ni les cultiver. Si elle se confirme, elle transformerait un acte artisanal en un médicament livré en flacon, et le deuxième verrou de cette fiche, la production, s'allégerait fortement. Les essais sont précoces, et les premières maladies auto-immunes visées font partie de ces affections plus fréquentes que surveille la condition de révision.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des produits autorisés sur un nombre restreint d'indications. Les approches directes dans le corps pourraient lever le verrou de production ; essais précoces dans des maladies plus fréquentes.
>
> 🔄 **À revoir si** une thérapie de ce type est autorisée pour une maladie fréquente, ce qui imposerait un changement d'échelle de production et de modèle de financement.

**Renvois** — Couche : fabriquer.

---

## ◆◆ Organoïdes et organes sur puce

*Couche : Fabriquer, Percevoir · Nature : famille*

> **En clair.** Ce sont de minuscules imitations d'organes, faites de cellules humaines vivantes. On les utilise pour observer une maladie ou tester un médicament sans passer par une personne ou un animal.

### Deux objets différents

Un **organoïde** est un agrégat de cellules qui s'auto-organise en une structure ressemblant à un organe miniature. Un **organe sur puce** est un dispositif microfluidique où des cellules sont cultivées dans un environnement contrôlé reproduisant des contraintes physiologiques — écoulement, pression, interfaces entre tissus.

L'organoïde se construit tout seul et ressemble à un petit morceau d'intestin ou de cerveau, de la taille d'une lentille. L'organe sur puce est construit par un ingénieur. Un poumon sur puce, par exemple, étire doucement ses cellules au rythme d'une respiration. Le premier est plus fidèle, le second plus régulier.

**Ce qu'un organe isolé ne dit pas.** Un médicament avalé traverse l'intestin, est transformé par le foie, circule et sort par les reins. Une puce qui reproduit le foie montre s'il est abîmé. Elle ne montre pas que le foie fabrique un dérivé toxique pour le cœur. On relie donc plusieurs puces entre elles, ce qui multiplie les réglages. Le bon usage consiste à poser une question précise à un modèle simple, plutôt qu'à chercher un corps humain miniature.

### À quoi cela sert

Les laboratoires de cancérologie, de toxicologie et de recherche pharmaceutique les utilisent, de même que certains projets de cosmétique.

On teste une molécule sur du tissu humain, on étudie une maladie sur les cellules du patient et l'on réduit le recours à des animaux dont les réactions diffèrent des nôtres.

### Ce qui bloque encore

**La reproductibilité.** Deux organoïdes issus du même protocole diffèrent : c'est la variabilité intrinsèque du vivant, amplifiée par l'auto-organisation. **La maturité** : les structures obtenues correspondent souvent à un stade de développement précoce. **L'absence de système** : un organe isolé ne reproduit ni la circulation, ni le système immunitaire, ni les interactions entre organes. Et **la standardisation**, sans laquelle les résultats ne sont pas comparables entre laboratoires.

### Conséquences et dépendances

**Ce que cela implique.** Ces modèles complètent l'expérimentation animale plutôt qu'ils ne la remplacent — et leur adoption réglementaire, qui progresse, est le facteur déterminant de leur diffusion.

**De quoi ça dépend.** Ils dépendent de cellules souches bien contrôlées, de matrices de culture constantes d'un lot à l'autre, de microfluidique et de méthodes d'analyse d'images.

### À ne pas confondre avec

**La culture cellulaire classique**, en deux dimensions, dont le comportement diffère nettement.

### Où en est-on à la fin de 2026

Le cadre réglementaire bouge plus vite que la technique. L'agence américaine du médicament veut faire des études animales une exception d'ici trois à cinq ans, en commençant par les anticorps.[^f20-fda] Elle a publié en mars 2026 un projet de recommandations sur les méthodes alternatives,[^f20-raps] puis proposé d'actualiser le vocabulaire de ses règlements. Cela n'abaisse pas le niveau de preuve exigé. L'enjeu est maintenant de fournir des méthodes validées en nombre suffisant.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Usage établi en recherche ; objectif officiel américain de rendre l'étude animale exceptionnelle, avec des recommandations encore à l'état de projet.
>
> 🔄 **À revoir si** un dossier d'autorisation de médicament est accepté avec des données issues majoritairement de ces modèles en substitution d'études animales.

**Renvois** — Couche : Fabriquer, percevoir.

---

## ◆◆◆ Bioproduction

*Couche : Fabriquer · Nature : procédé*

> **En clair.** On cultive des cellules ou des microbes dans de grandes cuves, et ils fabriquent la molécule que l'on veut. C'est le principe d'une brasserie. À la place de la bière, on obtient de l'insuline, un vaccin ou une enzyme de lessive.

![Schéma d'une cuve fermée avec agitateur, arrivées, sortie et double paroi.](../../../../assets/frontieres-technologiques-vol-2-20-bioreacteur.webp){ width="424" }

*Le principe d'un bioréacteur : une cuve agitée, nourrie, aérée et maintenue à température constante, où les cellules travaillent. Les légendes d'origine sont en anglais. Crédit : Yassine Mrabet, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bioreactor_principle.svg), CC BY-SA 3.0.*

**C'est là que se joue l'industrialisation** de tout ce chapitre. Concevoir une fonction biologique est une chose ; en produire des tonnes en est une autre, et c'est le verrou du dossier 41.

### Comment ça fonctionne

Un organisme modifié produit la molécule voulue. On le cultive dans un bioréacteur en contrôlant température, oxygénation, nutriments et pH. Puis on **récolte et on purifie** — le produit se trouvant mêlé à l'ensemble du contenu cellulaire.

La cuve s'appelle un **bioréacteur**, ou un **fermenteur** quand on y cultive des microbes. Une bactérie se multiplie vite et supporte beaucoup de choses, mais ne sait pas fabriquer les molécules les plus compliquées. Une cellule de mammifère en est capable, à condition d'être nourrie et protégée avec beaucoup de soin.

**De la bouteille à la cuve.** Multipliez par dix toutes les dimensions d'un récipient. Son volume est multiplié par mille, et sa surface par cent seulement. Or c'est par la surface que la chaleur s'échappe. Une culture qui tiédit à peine dans un flacon peut donc surchauffer dans une cuve de dix mille litres. On la refroidit avec des serpentins, on brasse davantage, et le brassage abîme les cellules. Aucun de ces problèmes n'était visible au laboratoire.

**Où part l'argent.** On obtient quelques grammes de produit par litre de bouillon. Il faut le séparer de l'eau, des débris, des autres protéines et des virus éventuels, avec un contrôle à chaque étape. Si l'on conserve 90 % du produit à chacune des cinq étapes, il en reste moins de 60 % à la fin. Améliorer la purification rapporte alors autant qu'améliorer l'organisme.

### À quoi cela sert

L'insuline, les vaccins, les anticorps, la présure des fromages, la vitamine B12 et l'acide citrique des boissons sortent tous de cuves biologiques.

On fabrique des molécules trop complexes pour la chimie, à température modérée et à partir de matières simples, avec des procédés qui se répètent pendant des décennies.

### Ce qui bloque encore

**La montée en volume n'est pas linéaire.** Le rapport entre surface et volume change avec la taille : dans une grande cuve, l'oxygénation, le mélange et l'évacuation de la chaleur deviennent des problèmes qui n'existaient pas en fiole. **Un procédé qui fonctionne au laboratoire ne fonctionne pas mécaniquement en bioréacteur industriel** — c'est le cinquième écart de la couche, dans sa forme la plus marquée.

**La purification domine souvent le coût.** Extraire le produit au degré de pureté requis représente fréquemment la part principale de la dépense, et davantage encore pour un usage thérapeutique.

**La variabilité biologique.** Deux cultures conduites identiquement ne donnent pas exactement le même résultat, ce qui impose un contrôle par lot bien plus lourd que pour une pièce mécanique.

**La contamination.** Un lot contaminé est perdu. Cela impose des exigences d'asepsie qui structurent la conception des installations et leur coût.

### Conséquences et dépendances

**Ce que cela implique.** La capacité de bioproduction qualifiée est **une infrastructure rare** : capital lourd, délai de construction en années, qualification réglementaire par site et par produit. **Si la conception s'accélère sans que cette capacité croisse, on produira des candidats qu'on ne saura pas fabriquer** — c'est la chronologie conditionnelle du dossier 41.

**De quoi ça dépend.** Elle dépend de grandes cuves, de résines de purification coûteuses, d'eau très pure, de sucre, d'électricité et de personnel expérimenté, une ressource aussi rare que les cuves.

### À ne pas confondre avec

**La chimie de synthèse**, dont l'économie et les contraintes sont différentes — reproductibilité supérieure, montée en échelle mieux maîtrisée, mais accès limité aux molécules complexes.

### Où en est-on à la fin de 2026

La souveraineté sanitaire et la rivalité entre grandes puissances orientent les investissements, avec des capacités construites plus près des marchés. Hors de la santé, la fermentation dite de précision cherche ses premiers produits rentables, d'abord dans des ingrédients à forte valeur. La capacité qualifiée reste le facteur limitant, et rien n'indique qu'elle rattrape la vitesse de conception.

> ⏱ **État au 30/12/2026** — 🏭 déployé, filière mature pour les produits établis. Capacité qualifiée identifiée comme facteur limitant pour les produits nouveaux ; fermentation de précision en croissance hors du thérapeutique.
>
> 🔄 **À revoir si** un procédé de purification générique réduit significativement le coût de cette étape sur une classe large de produits.

**Renvois** — Couche : Fabriquer · Convergence : biologie programmable (41).

---

## ◆ Bio-impression

*Couche : Fabriquer · Nature : procédé*

> **En clair.** C'est une imprimante 3D qui dépose des cellules vivantes au lieu de plastique. On espère fabriquer un jour des tissus ou des organes. Pour l'instant, on fabrique surtout de fins échantillons pour des tests.

### Comment ça fonctionne

Les cellules sont mélangées à un gel qui les nourrit et les protège, la **bioencre**. L'imprimante la dépose selon un plan. Le tissu passe ensuite plusieurs jours ou semaines dans un incubateur, où les cellules s'installent, se relient et mûrissent. L'impression n'est que le début : on dépose des habitants, il faut encore qu'ils construisent une ville.

**La règle du cheveu.** Une cellule doit se trouver à moins de deux cents micromètres environ d'un vaisseau, soit l'épaisseur de deux ou trois cheveux. La cornée, mince et sans vaisseaux, respecte cette règle d'elle-même. Un foie, non : il lui faut un réseau d'une finesse qu'aucune imprimante ne dépose encore à cette échelle et à cette vitesse, avant que les cellules ne meurent. Le classement des progrès à venir se lit donc dans l'épaisseur des tissus.

### À quoi cela sert

La cosmétique et la pharmacie s'en servent pour fabriquer des échantillons de peau. La recherche travaille sur la cornée, le cartilage et la vessie.

On dispose de tissus de test reproductibles, et l'on peut espérer, pour des tissus fins ou peu vascularisés, des greffons adaptés au patient.

### Ce qui bloque encore

**La vascularisation.** Un tissu épais a besoin d'un réseau qui apporte nutriments et oxygène ; sans lui, les cellules situées au-delà de quelques centaines de micromètres de la surface meurent. **C'est la limite structurelle du domaine**, et elle explique pourquoi les réalisations concernent des tissus fins ou des modèles d'étude plutôt que des organes.

S'y ajoutent la survie cellulaire pendant le dépôt, la maturation du tissu après impression, et un cadre réglementaire pour un produit qui n'est ni un dispositif ni un médicament classique.

### Conséquences et dépendances

**Ce que cela implique.** Les usages réels sont **les modèles de test** — tissus pour évaluer une molécule — plutôt que la greffe. L'écart entre les deux est considérable et souvent effacé dans la présentation.

### Où en est-on à la fin de 2026

Les financements publics américains visent désormais explicitement des organes complets, avec des programmes pluriannuels. Les résultats publiés portent sur des tissus fins ou des fragments implantés chez l'animal. Aucun organe plein imprimé n'a été greffé durablement.

> ⏱ **État au 30/12/2026** — 🔭 prospectif pour la greffe d'organes, 🔬 émergent pour les modèles de test et les tissus fins.
>
> 🔄 **À revoir si** un tissu vascularisé épais survit et fonctionne dans un organisme sur une durée significative.

**Renvois** — Couche : fabriquer.

---

## ◆◆◆ Laboratoires autonomes

*Couche : Fabriquer, Percevoir, Apprendre et décider · Nature : système*

> **En clair.** C'est un laboratoire où un robot réalise les expériences et où un programme choisit la suivante d'après les résultats. Il peut travailler toute la nuit. Les chercheurs fixent l'objectif et examinent ce qui sort.

Elle attaque le goulet identifié dans ce chapitre et dans tout le dossier 37 : **la vitesse de la boucle expérimentale**.

### Comment ça fonctionne

Une plateforme robotisée exécute les manipulations, des instruments mesurent les résultats, et un système de décision choisit l'expérience suivante en fonction de ce qui a été observé. La boucle **hypothèse → expérience → mesure → hypothèse** tourne sans intervention, jour et nuit.

**Le point qui compte** n'est pas la robotique — les automates de laboratoire existent depuis longtemps — mais **la fermeture de la boucle** : c'est le système qui décide quoi tester ensuite, ce qui change la nature de l'exploration.

Le choix de l'expérience suivante est la partie intéressante. Imaginez que vous cherchiez la meilleure recette de gâteau parmi dix mille combinaisons. Vous n'allez pas toutes les cuire. Après quelques essais, vous devinez les régions prometteuses et vous y retournez, sans oublier d'explorer de temps en temps une zone inconnue. La méthode mathématique la plus courante pour le faire s'appelle l'**optimisation bayésienne**.

**Calculer le vrai gain.** Une expérience prend dix heures : une de préparation, une d'analyse et huit de cuisson. Un robot supprime les deux heures humaines. L'expérience dure toujours huit heures. On gagne pourtant beaucoup si le four contient cinquante échantillons au lieu d'un, et s'il tourne la nuit. Le bénéfice vient donc du parallélisme et de la continuité, rarement de la vitesse de chaque geste.

**Le bon réflexe face à une découverte annoncée.** En 2023, un laboratoire automatisé a annoncé des dizaines de nouveaux matériaux. D'autres chercheurs ont ensuite contesté l'identification de plusieurs d'entre eux, en estimant qu'il s'agissait de composés connus ou mal caractérisés.[^f20-alab] L'automate avait bien travaillé. La vérification finale, elle, demandait un regard expert. La question « quelle étape reste manuelle ? » s'accompagne donc d'une autre : « qui a contrôlé le résultat ? ».

### À quoi cela sert

Vous en trouverez en chimie, en science des matériaux, dans la recherche de batteries et, plus lentement, en biologie. Les universités, les laboratoires publics et de jeunes entreprises très financées s'y côtoient.

On explore des domaines trop vastes pour le travail manuel, on raccourcit le délai entre une idée et sa vérification et l'on obtient des données produites dans les mêmes conditions, donc comparables, y compris pour les échecs.

### Ce qui bloque encore

**La manipulation physique.** Pipeter, transférer, peser, ouvrir un flacon — ce sont des tâches de manipulation, avec la difficulté établie au chapitre 14. **La diversité des protocoles** : une plateforme est configurée pour une famille d'expériences et ne se reconfigure pas trivialement. **Le coût d'installation**, qui limite l'accès à quelques acteurs. Et **la mesure** : automatiser l'exécution ne sert à rien si la caractérisation reste lente et manuelle.

### Conséquences et dépendances

**Ce que cela implique.** L'automatisation déplace le goulet **vers ce qui n'est pas automatisé**. Si l'exécution s'accélère et que la caractérisation reste lente, le gain est faible. **La question à poser devant tout laboratoire autonome est : quelle étape reste manuelle ?**

**De quoi ça dépend.** Ils dépendent de robots de manipulation, d'instruments pilotables, de formats de données communs, d'un logiciel de décision et de techniciens capables de remettre la plateforme en route un dimanche.

### À ne pas confondre avec

**L'automatisation de laboratoire** classique, qui exécute un protocole défini sans décider de la suite. La différence est la boucle fermée, et elle est décisive.

**Termes voisins.** *Self-driving labs* désigne exactement la même chose — deux noms pour un objet, et il n'y a pas lieu d'en distinguer deux familles.

### Où en est-on à la fin de 2026

L'argent arrive en grande quantité. Periodic Labs et Lila Sciences construisent des installations où des modèles d'IA proposent et exécutent des expériences,[^f20-nautilus] et OpenAI a racheté une société de recherche pharmaceutique pour s'implanter dans ce domaine.[^f20-orchestra] Les générateurs d'hypothèses vont plus vite encore : Anthropic a publié en décembre 270 hypothèses biologiques produites par ses agents, en finançant des chercheurs pour les tester.[^f20-conjectures]

Ce dernier geste résume l'état du domaine. Produire des idées ne coûte presque plus rien, et l'on paie désormais pour qu'elles soient vérifiées.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des investissements très importants. Les hypothèses générées par IA dépassent largement la capacité d'essai ; les réductions de coût d'un cycle complet restent peu documentées.
>
> 🔄 **À revoir si** une plateforme de ce type réduit d'un ordre de grandeur le coût d'un cycle expérimental complet dans un domaine à validation lente.

**Renvois** — Couche : Fabriquer, Apprendre et décider · Convergences : découverte scientifique (37), biologie programmable (41).

---

## ◆◆ Découverte de médicaments assistée

*Couche : Apprendre et décider, Fabriquer · Nature : capacité*

> **En clair.** On utilise l'IA pour prédire quelles molécules ont une chance de devenir un médicament. On en fabrique et on en teste alors beaucoup moins. L'IA choisit les candidats, elle ne remplace pas les essais sur des patients.

### Le parcours d'un médicament

1. **Trouver la cible**, c'est-à-dire la protéine dont le mauvais fonctionnement provoque la maladie.
2. **Trouver une molécule** qui agit sur elle, parmi des millions.
3. **L'améliorer** pour qu'elle soit efficace, absorbée par le corps et peu toxique.
4. **La tester** sur des cellules, puis des animaux.
5. **L'essayer chez l'humain** en trois phases : la sécurité sur quelques dizaines de volontaires, l'efficacité sur quelques centaines, la confirmation sur des milliers.

L'ensemble dure dix à quinze ans. L'IA aide surtout aux trois premières étapes.

**Accélérer les premières étapes ne change donc pas grand-chose au coût total.** Les phases précliniques représentent une fraction modeste de la dépense et du temps ; le goulet est en clinique, et il est irréductible pour des raisons de recrutement de patients, de durée d'observation et de cadre réglementaire.

**Où gagner vraiment.** Sur dix candidats qui entrent en essai chez l'humain, un seul environ arrive au marché. Accélérer la recherche de deux ans fait gagner deux ans. Faire passer le succès d'un sur dix à deux sur dix divise par deux le nombre d'essais à financer pour un médicament approuvé. La seconde amélioration vaut bien davantage. C'est donc elle qu'il faut chercher dans les bilans, et elle demande des années pour être démontrée.

### À quoi cela sert

Presque tous les grands laboratoires l'utilisent. Vous rencontrerez aussi l'expression « médicament conçu par IA », dont le sens varie beaucoup d'une annonce à l'autre.

On réduit le nombre de molécules à fabriquer et à tester, on explore des espaces chimiques plus vastes, on prédit certaines propriétés avant la synthèse et l'on réemploie des molécules connues pour d'autres maladies.

### Ce qui bloque encore

**L'attrition clinique.** La majorité des candidats échoue en développement, et l'échec est concentré aux étapes les plus coûteuses — précisément celles où la prédiction est la moins fiable, parce qu'elles portent sur l'efficacité et la sécurité chez l'humain.

### Conséquences et dépendances

**Ce que cela implique.** C'est le cas le plus net du volume où **améliorer l'étape amont d'un processus ne déplace pas son goulet**. Une accélération de dix fois en amont produit un gain marginal si l'aval représente l'essentiel du coût — application directe du raisonnement du volume 1.

**De quoi ça dépend.** Elle dépend de la qualité des données biologiques, de laboratoires d'essai, de spécialistes de chimie médicinale et surtout de la compréhension de la maladie elle-même.

### À ne pas confondre avec

**La conception de protéines**, qui est un problème de conception moléculaire ; ici, il s'agit d'un processus de développement complet, dont la partie moléculaire est minoritaire en coût.

### Où en est-on à la fin de 2026

Un cas concret est arrivé en bout de course. Le zasocitinib, contre le psoriasis, a réussi ses essais de phase 3 et fait l'objet d'un examen prioritaire aux États-Unis.[^f20-zaso] On le présente souvent comme le premier médicament conçu par IA. Un dirigeant de l'entreprise qui l'a trouvé juge l'étiquette exagérée : la molécule date de 2020, et le calcul y a joué un rôle parmi d'autres.[^f20-pharmavoice] Un autre candidat, le rentosertib, issu plus directement d'une IA générative, commence sa phase 3.

De nouveaux modèles, comme CellGemma et AlphaGenome 2, prédisent la réaction d'une cellule ou l'effet d'une variation d'ADN.[^f20-cellgemma][^f20-alphagenome] Ils s'attaquent à la bonne question, celle de la biologie de la maladie, et leur apport clinique reste à démontrer.

> ⏱ **État au 30/12/2026** — 🏭 déployé en phase amont. Un premier candidat largement associé au calcul est en fin d'examen aux États-Unis ; effet sur le taux de succès global toujours non établi.
>
> 🔄 **À revoir si** des candidats issus de ces méthodes montrent un taux de succès clinique supérieur à la référence historique sur un nombre significatif de programmes.

**Renvois** — Couche : Apprendre et décider, fabriquer.

---

## ◆◆ Reproductibilité et réplication

*Couche : Fabriquer, Vérifier · Nature : contrainte méthodologique*

> **En clair.** Si une autre équipe refait l'expérience, obtient-elle la même chose ? Quand la réponse est non, le résultat n'est pas forcément faux, mais on ne peut pas encore bâtir dessus.

### Deux notions à distinguer

La **reproductibilité** — obtenir le même résultat avec les mêmes données et le même protocole. La **réplication** — obtenir le même résultat par une expérience indépendante. La seconde est bien plus exigeante et bien plus rare.

En cuisine, la première consiste à relire la recette et à vérifier que les quantités donnent bien le total annoncé. La seconde consiste à refaire le plat dans une autre cuisine.

**Ce que les données montrent.** Une enquête publiée en 2016 auprès d'un large échantillon de chercheurs indiquait que plus de sept sur dix avaient échoué à reproduire l'expérience d'un autre, et plus de la moitié la leur. Les programmes de réplication systématique conduits depuis donnent des ordres de grandeur convergents et médiocres : **environ un tiers à deux tiers de résultats répliqués selon les domaines et les critères** — le programme de réplication en psychologie publié en 2015 se situe au bas de cette fourchette, l'économie expérimentale et la science sociale expérimentale nettement plus haut, la biologie du cancer entre les deux. ⏱

**Trois nuances qui comptent, et elles pèsent plus que les taux.** Un échec de réplication **n'établit pas que le résultat initial était faux** — il peut résulter d'une différence de conditions non documentée, ou d'une puissance statistique insuffisante de la réplication elle-même, ce que plusieurs analyses postérieures ont montré. **Les taux ne sont pas comparables entre eux** : ils dépendent du critère retenu — significativité de même signe, taille d'effet dans l'intervalle de confiance, jugement d'ensemble — et changer de critère déplace un même corpus de plusieurs dizaines de points. Et **les disciplines les mieux classées ne sont pas nécessairement les plus rigoureuses** : elles étudient souvent des systèmes moins variables, ce qui est une propriété de l'objet avant d'être une propriété de la méthode.

**Ce qu'on peut affirmer sans excès.** Que le problème est réel, transversal et mesuré ; qu'il touche des domaines réputés durs autant que les sciences humaines ; et qu'**aucun classement fin des disciplines par taux de réplication n'est solide**, parce que les protocoles de mesure ne sont pas les mêmes.

**Ce qui explique la difficulté en biologie.** La variabilité intrinsèque du vivant ; la sensibilité à des conditions non documentées — lignée cellulaire, lot de réactif, opérateur ; l'absence de description exhaustive des protocoles ; et des incitations qui favorisent la publication de résultats positifs et nouveaux plutôt que la vérification.

**Comment naît un faux résultat sans tricheur.** Vingt équipes testent chacune une idée fausse, avec un seuil d'erreur de 5 %. En moyenne, l'une d'elles obtient par hasard un résultat positif. Elle le publie, de bonne foi. Les dix-neuf autres rangent leurs notes dans un tiroir. Le lecteur ne voit que la réussite. La parade est connue : annoncer à l'avance ce que l'on va mesurer, publier les échecs et répéter.

### À quoi cela sert

Le sujet sort des laboratoires dès qu'une décision s'appuie sur une étude : autorisation d'un médicament, politique publique, investissement, achat d'un logiciel « validé scientifiquement ».

Un résultat répliqué permet de construire dessus. Il évite de financer pendant dix ans une piste fondée sur un hasard statistique.

### Conséquences et dépendances

**Ce que cela implique.** L'échelon « réplication indépendante » de l'échelle des preuves a ici **un poids particulier**. Un résultat unique, même publié, y a un statut plus faible qu'ailleurs. La question à poser est : **cela a-t-il été reproduit par une autre équipe, avec un autre lot ?**

Et pour la convergence 37 : **une accélération de la production de résultats qui ne s'accompagne pas d'une amélioration de la reproductibilité produit du volume, non de la connaissance.**

### À ne pas confondre avec

**La fraude**, qui est marginale ; l'essentiel du problème relève de la variabilité, de la documentation incomplète et des incitations.

### Où en est-on à la fin de 2026

L'IA change l'échelle du problème dans les deux sens. Elle permet de refaire en quelques heures l'analyse d'un article à partir de ses données, ce qui rend les vérifications bien plus accessibles. Elle permet aussi de produire des articles plausibles en quantité. La valeur se déplace donc vers les données d'origine, les échantillons et la description exacte des conditions, que personne ne peut inventer après coup.

> ⏱ **État au 30/12/2026** — contrainte active. Vérifications informatiques facilitées par l'IA, volume de publications en hausse ; aucun effet global établi sur les taux de réplication.
>
> 🔄 **À revoir si** un taux de réplication mesuré progresse significativement dans une discipline majeure sur une période de plusieurs années.

**Renvois** — Couche : Fabriquer, Vérifier · Convergences : découverte scientifique (37), biologie programmable (41) · Voir aussi : chapitre 4.

---

## ◆◆ Biosécurité

*Couche : Vérifier · Nature : contrainte et gouvernance*

> **En clair.** Ce sont les règles et les contrôles qui évitent qu'un organisme dangereux s'échappe d'un laboratoire, ou que des connaissances en biologie servent à nuire.

### Trois registres

La **sécurité biologique en laboratoire** : niveaux de confinement, procédures, formation, protection des personnels et de l'environnement. La **sûreté biologique** au sens de la prévention des usages malveillants : contrôle d'accès aux agents et aux équipements, vérification des commandes de séquences, contrôles à l'exportation. Et la **gouvernance** : cadres nationaux et internationaux, normes professionnelles, mécanismes d'évaluation des recherches à risque.

**Ce qui rend le sujet difficile.** **La double nature de l'information.** Une même connaissance peut servir à protéger et à nuire, et elle se diffuse par publication scientifique — dont l'ouverture est par ailleurs un principe. Les mécanismes d'évaluation existent et sont diversement appliqués selon les pays et les institutions.

**La diffusion des capacités.** Les outils de synthèse et d'édition sont devenus accessibles et peu coûteux, ce qui déplace la question du contrôle des équipements vers celui des intrants et des services.

**L'asymétrie des rythmes.** Les capacités progressent plus vite que les cadres, ce qui est le mécanisme général du volume 1 appliqué ici.

**Contrôler là où tout le monde passe.** On ne peut pas surveiller chaque paillasse. En revanche, presque tous les laboratoires commandent leur ADN à un nombre limité de fournisseurs. Vérifier l'identité du client et la nature de la commande à cet endroit protège beaucoup, avec peu de contraintes pour la majorité. C'est le même raisonnement que celui des banques face au blanchiment, avec les mêmes limites : il faut que tous les fournisseurs jouent le jeu, sans quoi la demande suspecte va chez le moins exigeant.

**C'est une condition de diffusion au même titre que le coût ou la réglementation**, et non un supplément moral. Une capacité dont la gouvernance n'est pas établie ne se déploie pas — ou se déploie dans un contexte d'incertitude qui décourage l'investissement.

**Traitement dans ce volume.** Principes, enjeux industriels et gouvernance uniquement. **Aucune information de mise en œuvre, aucun agent, aucune méthode, aucun paramètre.** Cette règle n'admet aucune exception, y compris pour des informations publiquement accessibles.

### À quoi cela sert

Le terme apparaît dans les laboratoires, chez les fournisseurs d'ADN synthétique, dans les politiques de santé et, depuis peu, dans les rapports d'évaluation des modèles d'IA.

Un cadre clair permet de financer, d'assurer et de commercer. Il donne aussi aux chercheurs une réponse simple à la question « ai-je le droit de publier ceci ? ».

### Conséquences et dépendances

**Ce que cela implique.** Toute analyse de trajectoire dans ce domaine doit inclure la gouvernance comme variable, au même titre que le coût ou la capacité de production. **Un durcissement du cadre est un facteur de trajectoire aussi déterminant qu'une percée technique** — le volume 1 l'a établi sur d'autres filières.

### À ne pas confondre avec

**La bioéthique**, qui traite de l'acceptabilité morale des usages — question légitime, distincte, et que ce volume n'arbitre pas.

### Où en est-on à la fin de 2026

La vérification des commandes devient une obligation légale en construction. En Europe, la proposition de règlement sur les biotechnologies rendrait obligatoires la connaissance du client et le contrôle des séquences,[^f20-biotech] et une étude de RAND conclut qu'une obligation européenne aurait l'effet le plus large.[^f20-rand] Le texte n'est pas adopté. Aux États-Unis, une politique nationale publiée en novembre 2026 l'impose aux recherches financées par l'État fédéral.[^f20-nstm]

L'autre front est celui des modèles d'IA. L'institut français d'évaluation a consacré ses premiers travaux publics aux risques nucléaires, radiologiques, biologiques et chimiques.[^f20-inesia] La condition de révision de cette fiche se rapproche donc par deux chemins à la fois.

> ⏱ **État au 30/12/2026** — contrainte active. Vérification des commandes imposée aux États-Unis pour la recherche financée par l'État, proposée comme obligation générale en Europe ; évaluation des modèles d'IA sur ces risques désormais publique en France.
>
> 🔄 **À revoir si** un mécanisme de vérification devient une pratique standard chez la majorité des fournisseurs de synthèse.

**Renvois** — Couche : Vérifier · Convergence : biologie programmable (41).

[^f20-lonvo]: Healio, [l'examen prioritaire de lonvo-z](https://www.healio.com/news/allergy-asthma/20260925/fda-grants-priority-review-to-lonvoguran-ziclumeran-for-hereditary-angioedema), septembre 2026.
[^f20-singularity]: Singularity Hub, [vers une première thérapie CRISPR administrée dans le corps](https://singularityhub.com/2026/11/24/fda-set-to-approve-first-crispr-therapy-that-edits-genes-inside-the-body/), novembre 2026.
[^f20-chop]: Children's Hospital of Philadelphia, [le nouveau cadre pour des traitements personnalisés](https://www.chop.edu/news/new-fda-plausible-mechanism-framework-spurs-development-personalized-vivo-prime-editing), 2026.
[^f20-biosphere]: Breaking Defense, [le contrat de Biosphere](https://breakingdefense.com/2026/10/startup-biosphere-wins-pentagon-contract-to-scale-up-production-of-key-chemicals/), octobre 2026.
[^f20-proteases]: Ars Technica, [des enzymes conçues par IA pour couper des protéines](https://arstechnica.com/science/2026/10/researchers-use-ai-to-design-proteins-that-cut-up-other-proteins/), octobre 2026.
[^f20-openai]: OpenAI, [la conception de protéines par les modèles GPT-6](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities), novembre 2026.
[^f20-synthid]: Google DeepMind, [SynthID Bio](https://deepmind.google/blog/introducing-synthid-bio/), octobre 2026.
[^f20-fda]: FDA, [plan de réduction des essais sur l'animal](https://www.fda.gov/news-events/press-announcements/fda-announces-plan-phase-out-animal-testing-requirement-monoclonal-antibodies-and-other-drugs), avril 2025.
[^f20-raps]: RAPS, [le projet de recommandations sur les méthodes alternatives](https://www.raps.org/news-and-articles/news-articles/2026/3/fda-drafts-guidance-on-animal-testing-alternatives), mars 2026.
[^f20-alab]: Chemistry World, [les découvertes contestées d'un laboratoire autonome](https://www.chemistryworld.com/news/new-analysis-raises-doubts-over-autonomous-labs-materials-discoveries/4018791.article), janvier 2024.
[^f20-nautilus]: Nautilus, [les laboratoires autonomes et la découverte de matériaux](https://nautil.us/self-driving-labs-will-revolutionize-how-new-materials-are-discovered-1287766), 2026.
[^f20-orchestra]: OpenAI, [l'acquisition d'Orchestra Bio](https://openai.com/index/openai-to-acquire-orchestra-bio), octobre 2026.
[^f20-conjectures]: The Decoder, [les hypothèses biologiques publiées par Anthropic](https://the-decoder.com/anthropic-publishes-hundreds-of-ai-generated-biology-hypotheses/), décembre 2026.
[^f20-zaso]: Dermatology Times, [l'examen prioritaire du zasocitinib](https://www.dermatologytimes.com/view/fda-grants-priority-review-to-zasocitinib-for-moderate-to-severe-plaque-psoriasis), septembre 2026.
[^f20-pharmavoice]: PharmaVoice, [le rôle réel de l'IA dans le zasocitinib](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/), 2026.
[^f20-cellgemma]: The Decoder, [CellGemma](https://the-decoder.com/google-deepminds-new-ai-maps-active-human-genes-to-predict-how-drugs-and-immune-signals-alter-cell-behavior/), décembre 2026.
[^f20-alphagenome]: Google DeepMind, [AlphaGenome 2](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/), novembre 2026.
[^f20-biotech]: Global Policy Watch, [les règles de biosécurité du projet européen](https://www.globalpolicywatch.com/2026/09/the-proposed-eu-biotech-act-new-biosecurity-rules-for-artificial-intelligence-and-biotechnology-companies/), septembre 2026.
[^f20-rand]: RAND, [coûts et bénéfices de la vérification des séquences en Europe](https://www.rand.org/pubs/research_reports/RRA4805-1.html), mars 2026.
[^f20-nstm]: Maison-Blanche, [politique nationale de contrôle de la synthèse d'acides nucléiques](https://www.whitehouse.gov/wp-content/uploads/2026/11/NSTM-6-NASS-Policy.pdf), novembre 2026.
[^f20-inesia]: Le Monde, [les premiers travaux d'évaluation de l'INESIA](https://www.lemonde.fr/pixels/article/2026/12/09/face-aux-dangers-de-l-ia-la-france-renforce-sa-capacite-d-evaluation-des-nouveaux-modeles_6819824_4408996.html), décembre 2026.

---
