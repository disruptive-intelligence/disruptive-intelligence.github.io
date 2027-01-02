---
title: Chapitre 59 — Établir ce qui a produit le résultat
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie XII — Évaluer, corriger ou arrêter
  - index.md
---

## 59.1 Plus trente-trois points

M22. Avant la bascule, 46 % des pannes critiques étaient traitées sous 24 heures. Trois mois après, 79 %. Calyx rédige un communiqué : *« +33 points grâce à notre solution »*.

Karim Lebrun vous demande de le valider. Il ajoute : *« En face, un syndicat dit que c'est l'hiver qui a été doux. »*

Qui a raison ?

## 59.2 La question impossible

Un **effet** est la différence entre ce qui s'est passé et **ce qui se serait passé sans le changement**. Le second terme s'appelle le *contrefactuel*. Personne ne l'observera jamais. Évaluer consiste à l'approcher.

Comparer avant et après suppose que rien d'autre n'a bougé. Cherchons ce qui a bougé entre M16 et M21 : le nouvel outil ; la pré-autorisation des accès ; un stock de pièces dans chaque région, depuis M17 ; l'hiver, puis le printemps ; deux techniciens de plus. Et l'attention de tout le monde.

L'affirmation de Calyx attribue au logiciel l'ensemble de ces causes.

## 59.3 Trouver un groupe de comparaison

Une chance se présente. Le déploiement a été **échelonné**. Les régions de Norélis et de Médivia sont passées au nouveau fonctionnement à M19. Celle de Sud-Assistance, pour des raisons de contrat, seulement à M22. Pendant trois mois, elle a tout reçu (les pièces, la saison) *sauf* le nouveau fonctionnement.

| Part des pannes traitées sous 24 h | M16-M18 | M19-M21 | Évolution |
|---|---:|---:|---:|
| Norélis et Médivia (passées à M19) | 46 % | 79 % | **+33** |
| Sud-Assistance (pas encore passée) | 44 % | 55 % | **+11** |
| **Différence des évolutions** | | | **+22** |

Ce calcul s'appelle la **double différence** (*difference-in-differences*). Onze points seraient sans doute venus de toute façon. L'effet du nouveau fonctionnement serait donc d'environ **22 points**, et non 33.

*Nouveau fonctionnement*, et pas *logiciel*. La pré-autorisation et l'outil sont arrivés ensemble. Rien dans ces données ne permet de les séparer. Le communiqué de Calyx ne peut donc pas être validé, même à 22.

## 59.4 Ce que le calcul suppose

La double différence repose sur une hypothèse : sans le changement, les deux groupes auraient évolué **de la même façon**. On ne peut pas la prouver. On peut regarder si elle est plausible. Entre M13 et M18, les deux groupes avaient progressé du même pas : de 41 à 46 d'un côté, de 39 à 44 de l'autre. C'est encourageant.

On cherche aussi ce qui aurait pu différer. Médivia a recruté en M20. Sud-Assistance couvre plus de petits établissements. Il faut l'écrire.

Reste le hasard. Les régions passées au nouveau fonctionnement ont environ 135 pannes critiques par trimestre ; Sud-Assistance, 45. Avec ces effectifs, une fourchette statistique usuelle autour de 22 points va d'environ **0 à 45**. Le résultat est donc compatible avec un effet très fort, et aussi avec un effet faible.

Trois mois plus tard, Sud-Assistance passe à son tour, et sa part grimpe de 55 à 78 %. Le même effet se produit à un **autre moment**, dans un autre lieu. Cette répétition convainc davantage que le premier calcul. Un hasard ou une saison n'auraient pas attendu la date prévue.

## 59.5 Quatre façons de comparer

| Méthode | Principe | Convient quand | Faiblesse |
|---|---|---|---|
| **Groupe tiré au sort** | Le hasard décide qui commence | On peut choisir, et c'est acceptable | Rarement possible dans une organisation |
| **Déploiement échelonné** | Tous y passent, à des dates différentes | Un déploiement par étapes est de toute façon nécessaire | Demande de résister à l'envie d'accélérer |
| **Double différence** | Comparer deux évolutions | Un groupe semblable n'est pas concerné | Suppose des évolutions parallèles |
| **Série dans le temps** | Beaucoup de mesures avant et après, et l'on cherche une rupture | On dispose de longues données régulières | Un autre événement à la même date |

La deuxième ligne est une aubaine pour qui pilote un projet. On doit souvent déployer par vagues. Si l'on **tire au sort l'ordre des vagues**, on obtient presque gratuitement une évaluation de bonne qualité. Il faut y penser avant.

Quatre pièges reviennent, déjà croisés : la saison, la sélection (les volontaires d'abord), les changements simultanés, la régression vers la moyenne.

## 59.6 Attribuer, ou contribuer ?

Une première exigence veut isoler la part exacte de chaque cause. Elle convient aux essais bien contrôlés. Une seconde, plus modeste, cherche si le changement a **contribué** au résultat : le mécanisme attendu s'est-il produit, dans le bon ordre, et les autres explications sont-elles moins convaincantes ? John Mayne a formalisé cette approche sous le nom d'*analyse de contribution*[^c59-mayne].

Pour HELIOMED, on vérifie la chaîne. L'attente d'autorisation est tombée de 11 heures à 50 minutes : c'est le premier maillon, directement visible. L'attente d'un technicien compétent est passée de 9 à 6 heures. Le reste a peu bougé. Le gain se trouve là où on l'attendait. Cela renforce la conclusion, et donne un indice que le communiqué taisait : le plus gros progrès vient de la **règle d'autorisation**, qui a coûté 40 k€, et que Calyx n'a pas vendue.

```mermaid
flowchart TD
    A["Le résultat s'améliore"] --> B["Qu'est-ce qui a changé d'autre ?<br/>Dresser la liste"]
    B --> C{"Un groupe semblable<br/>n'a-t-il pas été concerné ?"}
    C -- oui --> D["Comparer les évolutions"]
    C -- non --> E{"Avons-nous une longue<br/>série de mesures ?"}
    E -- oui --> F["Chercher une rupture à la bonne date"]
    E -- non --> G["Vérifier la chaîne, maillon par maillon"]
    D --> H["Dire la taille, la fourchette,<br/>et ce qui n'est pas séparable"]
    F --> H
    G --> H
```


*Les trois chemins mènent à la même phrase prudente. Ils n'ont pas la même force.*

## 59.7 Une méthode : la phrase d'attribution

Toute évaluation finit en quelques lignes, selon un modèle.

> « Après **[le changement exact]**, **[la mesure]** est passée de … à …. Dans **[la comparaison]**, elle a évolué de … à …. Nous estimons l'effet à environ **…**, avec une fourchette de … à …. Nous ne pouvons pas séparer **…** de **…**. L'explication rivale la plus sérieuse est **…** ; elle nous paraît **…**, parce que …. »

Le syndicat avait donc en partie raison : une part de la hausse ne vient pas du projet. Calyx aussi. Et Karim a obtenu une phrase qu'il peut signer.

**Là où la méthode se retourne.** Une évaluation rigoureuse coûte. Pour une décision réversible de 5 k€, observer suffit. Une exigence de preuve peut aussi servir à bloquer : *« nous n'avons pas de groupe témoin »* est toujours vrai, et l'on n'a jamais de groupe témoin non plus pour l'immobilisme. En sécurité, les événements graves sont trop rares pour être comptés ; on évalue les maillons, comme le délai de détection lors d'un exercice. Chez Atelier Martin, il y a deux commerciaux et un seul outil. Le patron en a équipé un pendant un mois, puis l'autre. Il venait d'inventer le déploiement échelonné.

## 59.8 Exercice : la campagne miracle

Après une formation de sécurité, le nombre de clics sur de faux courriels d'hameçonnage passe de 22 % en mars à 9 % en juin. Le prestataire annonce « −59 % grâce à la formation ». Vous découvrez que le faux courriel de mars imitait un message des ressources humaines sur les primes, celui de juin une banque étrangère ; que 30 % des personnes n'ont pas encore été formées ; que leur taux est passé de 21 % à 11 %.

**À produire :** le calcul, l'explication rivale et la phrase d'attribution.

??? success "Corrigé"

    *Groupe non formé :* 21 → 11, soit **−10 points**. Le taux global, 22 → 9, contient les deux groupes. Calculons les formés (70 %) : en mars, 0,7 × x + 0,3 × 21 = 22, donc x ≈ **22,4**. En juin, 0,7 × y + 0,3 × 11 = 9, donc y ≈ **8,1**. Évolution des formés : −14,3 points. *Différence :* environ **−4 points**.

    *Explication rivale :* le courriel de juin était plus facile à repérer. Elle rend compte de l'essentiel de la baisse, puisque les non-formés ont baissé aussi. Une contamination est également possible : les formés ont parlé aux autres, ce qui ferait sous-estimer l'effet.

    *Phrase.* « Entre mars et juin, le taux de clics est passé d'environ 22 à 8 % chez les formés et de 21 à 11 % chez les autres. L'effet propre à la formation serait de l'ordre de 4 points, avec une incertitude que nous n'avons pas calculée. Les deux courriels n'étaient pas de même difficulté. »

    Une réponse qui refuse tout chiffre parce que les courriels diffèrent est trop sévère : les deux groupes ont reçu les mêmes.

    **Erreur fréquente.** Comparer 22 à 9 et ajouter « à prendre avec prudence ».

## 59.9 À retenir

Un effet se mesure contre ce qui se serait passé sans lui. La double différence retire l'évolution commune ; elle suppose que les groupes évoluaient du même pas. Un déploiement par vagues, surtout dans un ordre tiré au sort, offre une évaluation presque gratuite. On donne une fourchette, l'explication rivale et ce que l'on ne peut pas séparer.

**Question de transfert.** Quelle amélioration de sécurité vous attribuez-vous, dont une partie serait peut-être arrivée sans vous ?

**Pour continuer.** Chapitre 60 pour la répartition des bénéfices, chapitre 22 pour la référence, chapitre 66 pour évaluer des mesures de sécurité.

**Bibliographie commentée.** *Guide public :* le *Magenta Book*, révisé en mai 2026, est le meilleur point de départ gratuit en anglais[^c59-magenta]. *Manuel :* S. Cunningham, *Causal Inference: The Mixtape* (Yale University Press, 2021), disponible en ligne, pour aller plus loin. *Limite :* notre calcul d'incertitude traite chaque panne comme indépendante ; celles d'un même hôpital se ressemblent, et la vraie fourchette est sans doute plus large.

[^c59-mayne]: J. Mayne, « Contribution Analysis: Coming of Age? », *Evaluation*, vol. 18, n° 3, 2012, p. 270-280.
[^c59-magenta]: HM Treasury et Evaluation Task Force, [*The Magenta Book*](https://www.gov.uk/government/publications/the-magenta-book), édition de mai 2026, qui remplace celle de 2020.

---
