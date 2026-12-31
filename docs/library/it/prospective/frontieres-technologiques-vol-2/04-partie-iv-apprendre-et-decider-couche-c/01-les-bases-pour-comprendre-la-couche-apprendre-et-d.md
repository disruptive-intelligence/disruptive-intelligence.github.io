---
title: Les bases pour comprendre la couche Apprendre et décider
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie IV — Apprendre et décider (couche C)
  - index.md
---

Cette page part de zéro. Elle explique ce qu'est un modèle, comment il apprend et comment un programme qui prédit des mots finit par tenir une conversation. Vous pourrez y revenir chaque fois qu'un terme vous arrête.

## Qu'est-ce qu'un modèle ?

**Un modèle est une formule qui contient des réglages.** Commençons par le plus petit exemple possible. Vous voulez estimer le prix d'un appartement. Vous écrivez : prix = surface × *a* + *b*. Les nombres *a* et *b* sont les réglages, que l'on appelle des **paramètres**. Vous regardez des ventes passées et vous choisissez les valeurs de *a* et de *b* qui collent le mieux. Vous venez d'entraîner un modèle à deux paramètres.

Un grand modèle de langage repose sur la même idée. Il a seulement des dizaines ou des centaines de milliards de paramètres, et sa formule prend en entrée un texte au lieu d'une surface.

## Qu'est-ce qu'un réseau de neurones ?

C'est la forme de formule la plus employée aujourd'hui. Un **neurone artificiel** est un petit calcul : il reçoit plusieurs nombres, multiplie chacun par un coefficient, additionne le tout, puis laisse passer ou atténue le résultat. Des milliers de neurones forment une **couche**, et l'on empile des dizaines de couches. La sortie de l'une devient l'entrée de la suivante.

Sur une image, les premières couches réagissent à des choses simples, comme un bord ou une tache de couleur. Les suivantes combinent ces indices en un œil, une oreille, puis un visage. Personne n'a programmé cette répartition. Elle apparaît pendant l'entraînement. Quand le réseau comporte beaucoup de couches, on parle d'**apprentissage profond** (*deep learning*).

La ressemblance avec le cerveau s'arrête à une inspiration lointaine. Un neurone artificiel est une multiplication suivie d'une addition.

## Comment un modèle apprend-il ?

**Il se trompe, on mesure l'erreur, on corrige un peu, et on recommence.** Au départ, tous les paramètres sont tirés au hasard et le modèle répond n'importe quoi. On lui montre un exemple dont on connaît la réponse. On calcule l'écart entre les deux. Une méthode mathématique, la **rétropropagation**, indique alors pour chaque paramètre s'il faut l'augmenter ou le diminuer légèrement pour réduire cet écart. On répète l'opération des milliards de fois.

On peut se représenter un randonneur dans le brouillard qui cherche le fond d'une vallée. Il ne voit pas le paysage, mais il sent la pente sous ses pieds. Il fait un petit pas vers le bas, puis un autre. Cette descente s'appelle la **descente de gradient**.

Trois grandes façons d'apprendre reviennent dans les fiches.

| Façon d'apprendre | Ce que l'on donne à la machine | Exemple |
|---|---|---|
| Supervisée | des exemples avec leur réponse | des photos accompagnées du mot « chat » ou « chien » |
| Autosupervisée | des données brutes, dont on cache une partie à deviner | un texte dont il faut trouver le mot suivant |
| Par renforcement | une récompense quand le résultat est bon | un robot qui gagne des points s'il avance sans tomber |

## Entraîner et utiliser sont deux choses différentes

**L'entraînement** règle les paramètres. Il a lieu une fois, dure des semaines et coûte très cher. **L'inférence** est l'utilisation du modèle terminé : vous posez une question, il répond. Ses paramètres ne changent plus. C'est pourquoi un modèle n'apprend rien de votre conversation, sauf si son éditeur s'en sert plus tard pour préparer une nouvelle version.

Cette séparation explique aussi pourquoi un modèle ignore l'actualité récente. Sa connaissance s'arrête à la date de ses données. Pour aller plus loin, il doit consulter une source extérieure.

## Comment un programme qui devine des mots peut-il répondre à une question ?

Un **grand modèle de langage** (*large language model*, LLM) est entraîné à une tâche étonnamment simple : deviner la suite d'un texte. On lui montre « La capitale de la France est » et il doit prévoir « Paris ».

Pour bien deviner, il faut finir par capter beaucoup de choses. Terminer une phrase de grammaire exige de connaître la grammaire. Terminer un problème de calcul exige d'approcher le calcul. Terminer un roman policier par le nom du coupable demande d'avoir suivi l'histoire. La tâche est simple, mais ce qu'elle oblige à apprendre ne l'est pas.

Le texte n'est pas découpé en mots mais en morceaux, les **jetons** (*tokens*). « Anticonstitutionnellement » en occupe plusieurs. Un jeton vaut en moyenne les trois quarts d'un mot en anglais, un peu moins en français. Les prix et les limites de longueur s'expriment dans cette unité.

Le modèle produit un jeton, l'ajoute au texte, relit l'ensemble et produit le suivant. Il ne connaît pas d'avance la fin de sa phrase. Il lui arrive donc d'inventer un fait avec une parfaite aisance : une suite plausible n'est pas forcément une suite vraie. On appelle cela une **hallucination**.

## Qu'est-ce qu'un transformeur ?

**C'est l'architecture de presque tous les grands modèles actuels**, présentée par des chercheurs de Google en 2017. Son idée centrale porte le nom d'**attention**.

Lisez cette phrase : « Le trophée ne rentre pas dans la valise parce qu'il est trop grand. » Qui est trop grand ? Vous avez relié « il » à « trophée » sans y penser. L'attention donne ce pouvoir au modèle. Pour chaque mot, il calcule à quel point tous les autres sont utiles à sa compréhension.

La méthode est puissante et gourmande. Avec dix mots, il y a cent paires à examiner. Avec mille mots, il y en a un million. Doubler la longueur du texte multiplie ce travail par quatre. Vous retrouverez cette contrainte dans la fiche sur le contexte long.

## Comment une machine représente-t-elle le sens ?

Un ordinateur ne manipule que des nombres. On transforme donc chaque mot, chaque image ou chaque son en une longue liste de nombres, appelée **vecteur** ou **plongement** (*embedding*). On peut l'imaginer comme une adresse sur une carte à plusieurs centaines de dimensions.

L'entraînement range cette carte. Les mots employés dans des contextes voisins se retrouvent proches : « médecin » n'est pas loin de « infirmière », et tous deux sont loin de « tournevis ». Chercher des documents qui parlent du même sujet revient alors à chercher les adresses les plus proches, même s'ils n'emploient pas les mêmes mots.

## D'un modèle brut à un assistant

Un modèle qui sort de son premier entraînement complète des textes, mais ne sait pas converser. Si vous lui demandez « Comment faire une tarte ? », il peut répondre par une autre question, comme dans un forum. Une seconde phase le transforme en assistant. On lui montre des dialogues bien menés, puis on compare plusieurs de ses réponses pour lui apprendre lesquelles sont préférées. C'est l'**ajustement**, ou **post-entraînement**. On y place aussi les refus et les règles de prudence.

Cette couche de comportement est plus mince que ce qu'elle recouvre. Elle oriente le modèle, elle ne réécrit pas ce qu'il a appris. C'est l'une des raisons pour lesquelles on parvient encore à contourner des interdictions.

## Pourquoi un bon modèle échoue-t-il parfois ?

**Le surapprentissage.** Un élève qui apprend le corrigé par cœur réussit le même exercice et échoue au suivant. Un modèle trop collé à ses exemples fait de même. On vérifie donc sa qualité sur des données qu'il n'a jamais vues.

**La sortie de distribution.** Un modèle entraîné sur des radiographies d'un hôpital peut se dégrader dans un autre, parce que l'appareil et les patients diffèrent. L'ensemble des situations rencontrées à l'entraînement s'appelle sa **distribution**. En dehors, plus rien n'est garanti.

**La contamination.** Si les questions du test figuraient sur Internet, le modèle a pu les lire pendant son entraînement. Sa note mesure alors sa mémoire et non sa compétence.

## Les mots que l'on emploie souvent de travers

- **IA** est le nom du domaine entier. L'**apprentissage automatique** en est une partie, l'**apprentissage profond** une partie de cette partie, et les **modèles de langage** un cas particulier.
- **Un modèle** n'est pas **un produit**. Un assistant grand public ajoute au modèle une interface, une mémoire, une recherche en ligne et des filtres.
- **Un modèle ouvert** est un modèle dont on peut télécharger les paramètres. Cela ne signifie pas que ses données d'entraînement sont publiques, ni que sa licence autorise tout.
- **L'IA générative** produit du contenu : texte, image, son, code. Une IA qui détecte une fraude ou classe une image ne l'est pas.

---
