---
title: Chapitre 17 — Biologie et biotechnologies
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
> * savoir modifier un génome n'est pas savoir prédire l'effet d'une modification ;
> * produire avec le vivant change de nature en changeant d'échelle, et la purification domine souvent le coût.
>
> **À reconnaître :** ADN / ARN / protéines · séquençage · effet hors cible · variabilité biologique
>
> **Le reste se consulte.** Les mécanismes de détail, les chiffres et les variantes ne sont pas à mémoriser : ils sont là pour que vous puissiez y revenir.

C'est la famille la plus éloignée de votre terrain d'origine, et celle où le socle doit être réellement élémentaire. Le pari de ce chapitre est qu'un lecteur qui n'a jamais fait de biologie peut en sortir capable de suivre une discussion sérieuse — à condition qu'on ne cherche pas à lui enseigner la biologie.

## 17.1 Pourquoi cette famille existe

le vivant est un système d'information

Le point d'entrée le plus efficace pour un lecteur venant de l'informatique est aussi le plus juste : **une cellule stocke, copie, lit et exécute de l'information**. Les analogies avec le logiciel sont réelles ; elles ont aussi des limites qu'il faut poser d'emblée.

**La chaîne fondamentale :**

**L'ADN stocke.** Une longue molécule composée de quatre unités élémentaires dont l'enchaînement porte l'information. Elle est présente en double exemplaire complémentaire, ce qui permet la copie et la réparation — une redondance au sens du chapitre 9, avec la même fonction.

**L'ARN transporte et convertit.** Une copie de travail d'un segment d'ADN, produite à la demande, plus courte et plus éphémère.

**Les protéines exécutent.** Chaque protéine est une chaîne d'acides aminés, dont la séquence est déterminée par l'ARN. Cette chaîne se replie spontanément dans une forme tridimensionnelle, et **c'est cette forme qui détermine sa fonction**. Les protéines constituent la machinerie du vivant : elles catalysent les réactions, transportent, signalent, structurent.

**Un exemple que chacun connaît.** L'insuline est une protéine. Sa forme lui permet de s'accrocher à un récepteur placé à la surface des cellules, un peu comme une clé dans une serrure, et ce contact leur signale de faire entrer le sucre. Une seule unité changée au mauvais endroit peut déformer la clé. Le texte est presque identique, et le message ne passe plus. À l'inverse, certaines modifications bien choisies donnent une insuline qui agit plus vite ou plus longtemps. Ces variantes sont utilisées tous les jours par des millions de personnes.

**Le point décisif, et il n'a pas d'équivalent informatique.** La fonction dépend de la forme, la forme dépend de la séquence — mais la relation entre séquence et forme est extraordinairement complexe. C'est la source principale de la difficulté du domaine, et nous y revenons en 17.4.

**Où l'analogie informatique cesse de fonctionner** — application directe de la promesse du chapitre 1 :

| Analogie | Ce qu'elle capture | Où elle casse |
|---|---|---|
| ADN = code source | stockage d'information, copie | il n'y a pas de compilateur : l'exécution dépend du contexte cellulaire entier |
| Gène = fonction | unité fonctionnelle | un gène agit rarement seul ; les effets sont combinatoires |
| Édition = modification | on peut changer une séquence | le résultat n'est pas déterministe, et se manifeste sur des générations cellulaires |
| Débogage | identifier une cause | on ne peut pas arrêter le système pour l'inspecter sans le modifier |

## 17.2 Lire : le séquençage et ce qu'il a changé

**Séquencer** consiste à déterminer l'enchaînement des unités élémentaires d'un fragment d'ADN. Le principe général est le même dans toutes les techniques : fragmenter, lire des morceaux, puis reconstituer l'ordre par recouvrement — un problème d'assemblage combinatoire qui relève du calcul autant que de la chimie.

**Ce que ça a changé, et c'est un cas exemplaire pour ce cours.** Le coût du séquençage d'un génome humain s'est effondré de plusieurs ordres de grandeur en une vingtaine d'années. ⏱ Cette baisse est l'un des cas les plus nets de courbe d'apprentissage du volume — chapitre 22 — et elle a transformé le domaine : ce qui était un projet international est devenu un acte de routine.

**Le livre dans une langue à demi connue.** Imaginez une bibliothèque entière écrite dans une langue dont vous savez lire toutes les lettres et seulement une partie des mots. Vous pouvez recopier un livre sans faute, repérer les différences entre deux exemplaires et même remarquer que certains lecteurs malades possèdent tous la même coquille. Vous ne savez pas pour autant ce que raconte chaque chapitre. La génétique se trouve à peu près dans cette situation. La lecture est devenue rapide et bon marché, et l'essentiel du travail se situe maintenant dans la compréhension.

**Ce que la lecture ne donne pas.** Connaître la séquence ne dit pas ce qu'elle fait. C'est l'écart central du domaine, et il ne s'est pas réduit à la même vitesse que le coût. **Savoir lire ne signifie pas savoir comprendre** — une distinction que le chapitre 8 avait posée sous une autre forme : la mesure n'est pas l'interprétation.

## 17.3 Écrire : synthèse et édition

**Synthétiser** consiste à fabriquer chimiquement une séquence choisie. La technique est maîtrisée pour des longueurs modestes ; l'assemblage de séquences longues reste un travail délicat.

**Éditer** consiste à modifier une séquence dans une cellule vivante. Le principe des outils modernes repose sur un mécanisme naturel détourné : un élément de reconnaissance guide une machinerie moléculaire vers une position précise du génome, où elle intervient. C'est ce ciblage programmable qui a transformé le domaine — auparavant, modifier une position choisie était laborieux et peu fiable.

**Pourquoi la précision reste difficile**, en trois points qui suffisent à ce niveau :

**Les effets hors cible.** L'élément de reconnaissance peut s'apparier à des positions ressemblantes, produisant des modifications non voulues. Les détecter suppose de chercher, dans un très grand génome, des modifications rares — problème de détection de signal faible au sens du chapitre 8.

**La réparation n'est pas contrôlée.** Après intervention, la cellule répare par ses propres mécanismes, dont le résultat n'est pas entièrement prévisible. On oriente, on ne dicte pas.

**L'efficacité varie.** Toutes les cellules d'une population ne sont pas modifiées. On obtient un mélange, ce qui pose la question de la proportion suffisante — laquelle dépend entièrement de l'application.

**Pourquoi un petit pourcentage peut compter.** Un traitement modifie correctement 90 % des cellules prélevées et en laisse 10 % intactes. Est-ce bien ? Pour une maladie du sang où quelques cellules corrigées suffisent à produire ce qui manque, c'est excellent. Pour éliminer des cellules cancéreuses, laisser une cellule sur dix serait un échec. Le même outil et le même chiffre mènent donc à deux conclusions opposées. Il faut connaître la maladie avant de juger la technique.

**Formulation à retenir :** on ne modifie pas un génome comme on modifie un fichier. **On applique un procédé dont le résultat est statistique et doit être vérifié.**

## 17.4 Du gène à la fonction : pourquoi la prédiction reste dure

Trois raisons, cumulatives.

**Le repliement.** Prédire la forme tridimensionnelle d'une protéine à partir de sa séquence est un problème de très longue date. Des progrès considérables ont été obtenus, et ils sont réels. **Mais connaître la forme d'une protéine isolée ne suffit pas** : la fonction dépend aussi de ses partenaires, de sa localisation, de sa concentration et de son environnement chimique.

**La combinatoire.** Les gènes interagissent. Un caractère résulte le plus souvent de nombreuses contributions, chacune de faible effet, en interaction avec l'environnement. L'idée d'une correspondance simple entre un gène et un caractère ne vaut que pour une minorité de cas.

**Le contexte.** La même séquence ne produit pas le même effet selon le type de cellule, le stade de développement ou l'état de l'organisme.

**Conséquence pour votre lecture des annonces.** Une démonstration de modification réussie établit qu'on sait modifier. Elle n'établit pas qu'on sait **prédire l'effet** d'une modification donnée. Ces deux capacités progressent à des rythmes très différents, et la seconde est le vrai goulet.

## 17.5 Fabriquer avec le vivant

**Le principe.** Plutôt que de synthétiser chimiquement une molécule complexe, on programme un organisme pour qu'il la produise, puis on cultive cet organisme et on purifie le produit.

**Ce que cela permet.** L'accès à des molécules trop complexes pour être synthétisées chimiquement à un coût raisonnable — c'est ainsi que sont produits de nombreux médicaments.

**Les quatre difficultés, et elles sont toutes des difficultés d'échelle au sens du chapitre 31 :**

**La montée en volume n'est pas linéaire.** Le chapitre 8 l'a établi : le rapport entre surface et volume change avec la taille. Dans une grande cuve, l'oxygénation, le mélange et l'évacuation de la chaleur deviennent des problèmes qui n'existaient pas à petite échelle. **Un procédé qui fonctionne en fiole ne fonctionne pas mécaniquement en bioréacteur industriel** — c'est le cinquième écart du chapitre 11, dans sa forme la plus marquée.

**Le problème de la grande marmite.** Une cuve dix fois plus haute, large et profonde contient mille fois plus de culture, et sa paroi n'est que cent fois plus grande. Les cellules produisent mille fois plus de chaleur, qui doit sortir par une surface cent fois plus grande seulement. Il faut ajouter des serpentins, brasser davantage et injecter plus d'air. Or un brassage trop énergique abîme les cellules. Le procédé qui donnait satisfaction dans un flacon doit donc être en partie réinventé. Ce travail prend des années et n'apparaît jamais dans l'annonce de la découverte.

**La purification domine souvent le coût.** Le produit se trouve mêlé à tout le reste du contenu cellulaire. L'en extraire au degré de pureté requis représente fréquemment la part principale du coût de production.

**La variabilité biologique.** Deux cultures conduites de la même façon ne donnent pas exactement le même résultat. Le chapitre 24 a établi que la qualité est la maîtrise de la variabilité ; ici, la variabilité est intrinsèque au procédé, ce qui impose un contrôle par lot bien plus lourd que pour une pièce mécanique.

**La contamination.** Un lot contaminé est perdu. Cela impose des exigences d'asepsie qui structurent la conception des installations et leur coût.

## 17.6 Reproductibilité

Point important, et il relève directement du chapitre 6.

Un résultat biologique est plus difficile à reproduire qu'un résultat physique, pour des raisons structurelles : variabilité des organismes, sensibilité à des conditions non documentées, différences entre lots de réactifs, et effets de manipulation difficiles à formaliser.

**Les données disponibles.** Une enquête publiée par *Nature* en 2016 auprès de 1 576 chercheurs indique que plus de 70 % d'entre eux ont tenté sans succès de reproduire l'expérience d'un autre, et plus de la moitié leur propre expérience.[^g17-repro] Les taux mesurés par des programmes de réplication systématique varient fortement selon les disciplines — de l'ordre de 40 % en psychologie, nettement plus bas dans certains travaux de biologie du cancer. ⏱

**Deux nuances, et elles comptent.** D'abord, un échec de réplication n'établit pas que le résultat initial était faux : dans la même enquête, moins d'un tiers des répondants tiraient cette conclusion. Ensuite, les écarts entre disciplines sont considérables — la physique et la chimie s'en tirent nettement mieux que la biologie et la psychologie.

**Ce que cela impose à votre lecture.** L'échelon « réplication indépendante » de l'échelle des preuves du chapitre 6.1 a ici un poids particulier. Un résultat unique, même publié, y a un statut plus faible que dans d'autres domaines. La question à poser est : **cela a-t-il été reproduit ailleurs, par une autre équipe, avec un autre lot ?**

## 17.7 Le cadre

Cette famille est parmi les plus encadrées de la carte, et le cadre y est une condition de diffusion de premier ordre — chapitre 28.

**Le développement d'un traitement est long et sélectif.** Il passe par des étapes successives : études précliniques, puis essais chez l'humain conduits par phases, chacune répondant à une question différente — tolérance, puis efficacité sur un petit groupe, puis efficacité comparative sur une population large. **La majorité des candidats échoue en cours de route**, et l'attrition est concentrée aux étapes les plus coûteuses. ⏱

**L'attrition en nombres simples.** Partons de mille molécules prometteuses. Quelques dizaines donnent un candidat assez solide pour être essayé chez l'humain. Environ une sur dix de celles qui entrent en essai clinique aboutira à une autorisation. Entre la première idée et la pharmacie, il s'écoule couramment dix ans ou davantage. Un outil qui accélère la première étape fait donc gagner des mois sur un parcours de dix ans. Un outil qui améliorerait le choix du candidat, et ferait passer la réussite de une sur dix à deux sur dix, aurait un effet bien plus profond. C'est à cette seconde promesse qu'il faut demander des preuves.

**Ce que cela implique économiquement.** Le coût d'un traitement qui aboutit inclut celui de tous ceux qui ont échoué. C'est une structure de coûts entièrement dominée par le capital et le risque, au sens du chapitre 22, et elle explique des comportements de tarification que l'on ne comprend pas si l'on raisonne sur le seul coût de fabrication.

**La biosécurité.** Ce cours traite du domaine au niveau des principes, des enjeux industriels et de la gouvernance. Il ne fournit aucune information de mise en œuvre susceptible de constituer un risque, et cette limite est explicite et non négociable.

## 17.8 Ce que cela implique

**Le passage à l'échelle.** Le passage du laboratoire à la production est ici plus discontinu que dans toute autre famille : le procédé change de nature, pas seulement de taille.

**Dépendances.** Cette famille dépend de la chimie de haute pureté, de l'instrumentation, du calcul — l'assemblage de séquences et l'analyse de données sont des problèmes computationnels lourds —, et d'un cadre réglementaire dont le délai est structurel.

**Implication cyber.** Trois points, tous traités au niveau du principe : l'**intégrité des données de séquence**, qui deviennent des données critiques ; la **traçabilité des lots**, dont dépend la sécurité sanitaire ; et la **sécurité des installations automatisées**, où l'on retrouve la problématique cyber-physique du chapitre 16.

**Cas de panne.** Une variation non documentée dans un lot de réactif modifie légèrement le rendement d'une culture. Les contrôles de routine restent conformes. Le produit final présente une différence mineure, détectée plusieurs mois plus tard lors d'un contrôle approfondi. L'origine est difficile à établir rétrospectivement, car les conditions exactes n'ont pas toutes été enregistrées. **C'est la variabilité biologique rencontrant l'insuffisance de traçabilité** — et c'est un cas où la panne silencieuse du chapitre 14 prend une forme biologique.

## 🧪 Lab 8 — Du laboratoire à la production
**Objectif.** Reconnaître les cinq écarts entre un résultat de laboratoire et un procédé industriel, dans trois domaines différents.
**Durée.** 60 minutes. **Difficulté.** 2/3. **Prérequis.** Chapitres 6, 10, 11, 17.
**Contexte.** Trois annonces vous sont fournies : un matériau nouveau, un procédé de fabrication, une molécule produite biologiquement. Chacune rapporte un résultat obtenu en laboratoire.

**Travail demandé.**
(a) Situer chaque annonce sur l'échelle des preuves du chapitre 6.1.
(b) Pour chacune, identifier lequel des cinq écarts du chapitre 11.7 sera le plus difficile à franchir.
(c) Dire, pour chacune, quelle information manquante permettrait de trancher — et la formuler comme une question précise.
(d) Identifier celle des trois dont la montée en échelle change le plus la nature du procédé, et pourquoi.
(e) Estimer, en ordre de grandeur, le délai avant une production significative pour l'une d'entre elles, en justifiant par les mécanismes des chapitres 11.5 et 24.2.

**Livrable.** Un tableau et un paragraphe par annonce.

**Éléments attendus.** En (d), la réponse attendue est la production biologique — le rapport surface/volume dans une cuve change la nature du problème, chapitre 17.5 — mais une copie qui argumente pour le matériau en invoquant la qualification est également valable. En (e), tout délai inférieur à trois ans est à justifier très solidement : le chapitre 24.2 donne les ordres de grandeur.

---

🎓 **À ce stade, vous savez…** décrire la chaîne ADN-ARN-protéine et dire où l'analogie informatique cesse ; expliquer ce que le séquençage a changé et ce qu'il ne donne pas ; énoncer les trois raisons pour lesquelles l'édition reste statistique ; distinguer savoir modifier et savoir prédire l'effet ; nommer les quatre difficultés de la production biologique ; situer le poids particulier de la réplication dans ce domaine.

---

## Où en est-on à la fin de 2026

*Section datée du 30 décembre 2026. Elle reste au niveau des résultats, de l'industrie et du cadre, conformément à la section 17.7.*

**L'édition du génome se rapproche d'un traitement administré directement dans le corps.** L'agence américaine du médicament examine en priorité une thérapie contre une maladie rare qui provoque des gonflements soudains. Sa décision est attendue en mars 2027.[^g17-lonvo] Dans l'essai, 62 % des patients traités n'ont eu aucune crise pendant six mois, contre 11 % avec un placebo.[^g17-essai] Un autre traitement de la même entreprise avait vu ses essais suspendus à la suite d'un problème hépatique. L'espoir et la prudence sont donc justifiés en même temps, par deux faits distincts.

**La prédiction progresse au-delà de la forme.** Des chercheurs ont redessiné par ordinateur des enzymes capables de couper des protéines choisies.[^g17-enzymes] On passe ainsi de « quelle est la forme de cette protéine ? » à « quelle protéine accomplirait cette tâche ? ». Des modèles récents tentent aussi de prévoir comment une cellule entière réagit à un médicament.[^g17-cellule] Ce sont des progrès sur le goulet désigné par la section 17.4. Ils ne le suppriment pas.

**Le premier médicament souvent présenté comme « conçu par IA » arrive en fin de parcours.** Le zasocitinib, contre le psoriasis, est en cours d'examen aux États-Unis.[^g17-zaso] Un dirigeant de l'entreprise qui l'a découvert juge pourtant l'étiquette exagérée, parce que le calcul y a joué un rôle parmi d'autres.[^g17-etiquette] La réserve est venue de l'intérieur, ce qui lui donne du poids. Elle fournit aussi une bonne question pour les annonces suivantes : quelle étape l'IA a-t-elle réellement changée ?

**Les règles sur l'expérimentation animale bougent.** L'agence américaine veut en faire une exception d'ici trois à cinq ans, en commençant par une famille de médicaments.[^g17-animaux] Des cultures de cellules humaines organisées et des modèles de calcul doivent prendre une partie du relais. Le niveau de preuve exigé ne baisse pas. Il faut donc démontrer que ces méthodes prédisent au moins aussi bien ce qui arrivera chez un patient.

**La surveillance des commandes sensibles se renforce.** Une politique américaine de novembre impose aux recherches financées par l'État fédéral de contrôler les commandes de séquences.[^g17-nstm] Un texte européen comparable est proposé et n'est pas adopté.[^g17-europe] L'idée est la même que dans d'autres secteurs dangereux, où le fournisseur doit connaître son client et la nature de ce qu'il livre.

[^g17-lonvo]: Healio, [un examen prioritaire pour lonvo-z](https://www.healio.com/news/allergy-asthma/20260925/fda-grants-priority-review-to-lonvoguran-ziclumeran-for-hereditary-angioedema), septembre 2026.
[^g17-essai]: Singularity Hub, [la première thérapie qui modifie des gènes dans le corps](https://singularityhub.com/2026/11/24/fda-set-to-approve-first-crispr-therapy-that-edits-genes-inside-the-body/), novembre 2026.
[^g17-enzymes]: Ars Technica, [des protéines conçues par IA qui en coupent d'autres](https://arstechnica.com/science/2026/10/researchers-use-ai-to-design-proteins-that-cut-up-other-proteins/), octobre 2026.
[^g17-cellule]: The Decoder, [prédire la réaction d'une cellule](https://the-decoder.com/google-deepminds-new-ai-maps-active-human-genes-to-predict-how-drugs-and-immune-signals-alter-cell-behavior/), 2026.
[^g17-zaso]: Dermatology Times, [l'examen prioritaire du zasocitinib](https://www.dermatologytimes.com/view/fda-grants-priority-review-to-zasocitinib-for-moderate-to-severe-plaque-psoriasis), 2026.
[^g17-etiquette]: PharmaVoice, [ce que l'IA a vraiment apporté au zasocitinib](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/), 2026.
[^g17-animaux]: FDA, [le plan de réduction des essais sur les animaux](https://www.fda.gov/news-events/press-announcements/fda-announces-plan-phase-out-animal-testing-requirement-monoclonal-antibodies-and-other-drugs), avril 2025.
[^g17-nstm]: Maison-Blanche, [politique sur la vérification des commandes de séquences](https://www.whitehouse.gov/wp-content/uploads/2026/11/NSTM-6-NASS-Policy.pdf), novembre 2026.
[^g17-europe]: Global Policy Watch, [la proposition européenne sur les biotechnologies](https://www.globalpolicywatch.com/2026/09/the-proposed-eu-biotech-act-new-biosecurity-rules-for-artificial-intelligence-and-biotechnology-companies/), septembre 2026.
[^g17-repro]: Monya Baker, [une enquête auprès de 1 576 chercheurs sur la reproductibilité](https://pubmed.ncbi.nlm.nih.gov/27225100/), *Nature*, volume 533, 2016.

---
