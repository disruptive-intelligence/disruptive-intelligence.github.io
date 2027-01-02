---
title: Chapitre 14 — Financer sous incertitude
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

## 14.1 Trente, ou peut-être douze

M7. Tout repose sur une hypothèse : trente établissements gagnés ou conservés en cinq ans. Vous demandez à Inès Caron d'où vient ce nombre. *« De l'expérience »*, dit-elle. Vous insistez. Elle réfléchit, puis : *« Si les hôpitaux réagissent comme je le crois, nous ferons même mieux. S'ils trouvent cela trop cher, on fera la moitié. Je dirais six chances sur dix pour le premier cas. »*

Cette phrase vaut davantage que le nombre trente. Comment s'en servir pour décider ?

## 14.2 Pourquoi nos estimations penchent du même côté

Si les erreurs d'estimation étaient dues au hasard, elles se compenseraient. Or elles penchent. Deux mécanismes y contribuent.

Le premier est psychologique. Daniel Kahneman et Amos Tversky ont décrit l'**erreur de planification** (*planning fallacy*) : pour prévoir la durée d'un projet, on imagine son déroulement, étape par étape, et l'on oublie ce qui est arrivé aux projets comparables. On adopte une **vue de l'intérieur**. Tout paraît tenir, parce que l'on ne peut pas imaginer la panne que l'on n'imagine pas.

Le second est politique. Si trois projets se disputent une enveloppe, celui qui annonce les coûts les plus bas a plus de chances de gagner. Bent Flyvbjerg parle de **représentation stratégique trompeuse** (*strategic misrepresentation*)[^c14-flyv]. Nul besoin de mensonge : il suffit d'un environnement où la prudence fait perdre.

La distinction est utile parce que les remèdes diffèrent. Contre l'illusion sincère, il faut des données. Contre l'intérêt, il faut des règles : un chiffrage relu par quelqu'un qui n'a rien à gagner, et une mémoire de ce qui avait été promis.

## 14.3 La vue de l'extérieur

La **prévision par classe de référence** (*reference class forecasting*) inverse la démarche. On ne demande pas « comment se déroulera ce projet ? » mais « comment se sont terminés les projets qui lui ressemblent ? »

1. Constituer un groupe de projets passés comparables.
2. Relever, pour chacun, le rapport entre le coût final et le coût annoncé.
3. Situer le projet dans cette distribution, et corriger.

Sonia Weber a retrouvé neuf projets menés en huit ans. Le rapport coût final / coût annoncé, trié, donne :

> 0,9 · 1,0 · 1,0 · 1,1 · **1,2** · 1,3 · 1,5 · 1,7 · 2,4

La médiane vaut 1,2. Un projet sur trois (trois sur neuf) a dépassé de 50 % ou plus. Si la refonte suit la médiane, sa mise en place coûtera 816 k€ et sa VAN tombera à 55 k€. Si elle suit l'avant-dernier, à 1,7, la VAN devient négative, à environ −280 k€, puisque le seuil est à 1,28.

Neuf projets sont peu, et l'on discutera de leur ressemblance. C'est une vraie limite : on trouvera toujours une raison de croire que le nôtre est différent. Demandez alors ce qui, *concrètement*, a changé depuis. « Nous avons un meilleur chef de projet » est un espoir. « Nous supprimons l'interface qui a fait dériver les trois derniers » est une raison.

Le *Green Book* britannique pose le même principe : corriger explicitement le **biais d'optimisme** à partir des écarts observés, et réduire la correction à mesure que les risques sont réellement traités. Le montant de la correction se *montre*. Le cacher dans chaque ligne ferait croire à une marge que chacun se hâterait de consommer.

## 14.4 Trois scénarios, et leur usage

Traduisons la phrase d'Inès. Dans le **cas favorable** (six chances sur dix), les gains sont supérieurs de 30 % aux prévisions. Dans le **cas défavorable** (quatre sur dix), ils n'en atteignent que 55 %. La moyenne pondérée redonne exactement la prévision centrale : 0,6 × 1,3 + 0,4 × 0,55 = 1.

| | Probabilité estimée | VAN de la refonte | VAN du maintien amélioré |
|---|---:|---:|---:|
| Cas favorable | 60 % | +673 | +29 |
| Cas défavorable | 40 % | **−538** | +29 |
| **Moyenne pondérée** | | **+189** | **+29** |

*Par simplicité, on suppose que le maintien amélioré rapporte la même chose dans les deux cas.*

La moyenne de 189 ne se produira jamais. On gagnera beaucoup, ou l'on perdra beaucoup. Présenter seulement la moyenne revient à cacher au comité que le pari a quatre chances sur dix de détruire un demi-million. Une entreprise qui fait vingt paris de ce type peut raisonner sur la moyenne. Celle qui n'en fait qu'un doit se demander si elle *survivrait* au mauvais cas.

Ces probabilités sont des jugements. Elles obligent à dire ce que l'on croit, permettent de comparer les avis et se vérifieront un jour. Elles ne deviennent pas des mesures parce qu'on les a multipliées.

## 14.5 Combien vaut une information ?

Voici l'idée la plus utile de cette partie. Si l'on pouvait savoir *avant d'investir* dans quel cas on se trouve, on choisirait la refonte dans le cas favorable et le maintien dans l'autre.

> Valeur avec information parfaite : 0,6 × 673 + 0,4 × 29 = **415**
> Valeur sans information : **189**
> **Valeur de l'information : 226 k€**

On ne devrait donc jamais payer plus de 226 k€ pour lever ce doute. Et l'on devrait être prêt à payer quelque chose, ce qui justifie un pilote.

Supposons un **pilote** de six mois, à 90 k€, auprès de huit hôpitaux. Il retarde la décision de six mois, ce qui réduit légèrement la valeur de tout le reste (on divise par 1,08<sup>0,5</sup> ≈ 1,039).

*S'il répondait à coup sûr :* −90 + 415 / 1,039 = **+310 k€**. Bien mieux que 189.

*S'il ne se trompait qu'une fois sur cinq ?* Un signal favorable apparaîtrait dans 56 % des cas (0,6 × 0,8 + 0,4 × 0,2), et annoncerait alors un marché vraiment favorable à 86 %. En refaisant le calcul, on trouve **+192 k€**. Autant dire la même valeur que sans pilote.

Ce second résultat surprend, et il faut s'y arrêter. Un pilote mal conçu, qui confirme ce que l'on voulait entendre une fois sur cinq, ne vaut pas son prix *en moyenne*. Il garde un avantage : la probabilité de se retrouver dans le cas à −538 tombe de 40 à 8 % (0,4 × 0,2). Pour une direction prudente, c'est une bonne raison. Mais la leçon principale est que **la qualité du pilote vaut plus cher que le pilote**. Le chapitre 37 apprend à en concevoir un qui puisse donner tort à son commanditaire.

```mermaid
flowchart TD
    D{"Décision à M7"} --> E["Engager tout de suite<br/>680 k€"]
    D --> P["Pilote : 90 k€, six mois"]
    D --> M["Maintien amélioré<br/>VAN +29"]
    E --> E1["60 % : +673"]
    E --> E2["40 % : −538"]
    P --> S{"Signal"}
    S -- "favorable" --> E3["Engager la refonte"]
    S -- "défavorable" --> M2["Se replier sur le maintien"]
```


*L'arbre de décision. Le pilote achète le droit de choisir plus tard, en sachant davantage.*

## 14.6 Le droit de ne pas continuer

Ce « droit de choisir plus tard » a une valeur propre. Par analogie avec la finance de marché, on l'appelle **option réelle** (*real option*) : on paie peu aujourd'hui pour avoir la possibilité, sans l'obligation, d'investir davantage demain. L'expression date de 1977 et de l'économiste Stewart Myers[^c14-myers]. Les mathématiques des marchés financiers s'y appliquent mal, parce qu'un projet ne se cote pas. L'intuition, elle, est précieuse. **Un investissement que l'on peut arrêter vaut plus qu'un investissement identique que l'on ne peut pas arrêter.**

Trois conditions rendent l'option réelle plutôt que décorative. La première étape doit produire une information qui change la décision. L'arrêt doit être possible, contractuellement et politiquement. Et la date et le critère doivent être écrits d'avance. Sans la troisième, le pilote devient la première tranche d'un projet déjà décidé.

Attendre a aussi un prix, le **coût du retard** (*cost of delay*). Il faut distinguer deux situations que l'on confond souvent.

*Reporter avant d'engager.* On décale coûts et gains ensemble. Six mois coûtent environ 7 k€ de VAN (189 − 189 / 1,039), à condition qu'aucun concurrent ne prenne la place.

*Prendre du retard après avoir engagé.* Les dépenses courent et les gains n'arrivent pas. Neuf mois de retard font passer la refonte de +189 à **−247 k€** dans notre horizon de cinq ans, soit une perte de **48 k€ par mois**.

Un mois d'hésitation coûte donc quarante fois moins cher avant la signature qu'après. Voilà un argument solide pour prendre le temps d'apprendre *avant*. Il se retourne si un concurrent est sur le point de signer : Inès devra dire ce que six mois lui feraient perdre, et non seulement qu'« il y a urgence ».

## 14.7 Une méthode : le premier engagement réversible

Face à une décision lourde et incertaine, répondez à six questions.

1. Quelle hypothèse fait basculer la décision ? *(Le nombre d'établissements qui acceptent de payer la garantie.)*
2. Quelle est la plus petite dépense qui nous renseignerait vraiment dessus ?
3. Quel résultat nous ferait renoncer ? L'écrire avant.
4. Que gardera-t-on si l'on s'arrête ?
5. Combien coûte l'attente, avec et sans concurrent ?
6. Qui décidera, à quelle date ?

La proposition qui en sort pour HELIOMED : **90 k€ pendant six mois**, huit hôpitaux choisis dont trois réputés difficiles, une offre au *vrai* prix avec un contrat de six mois. *Renoncement* si moins de trois sur huit signent pour une durée ferme. *Ce que l'on garde en cas d'arrêt :* l'accès distant nominatif, la simplification des validations et la mesure des délais. On remarque que ces trois éléments étaient les actions « sans regret » du chapitre 6.

**Là où la méthode se retourne.** Certaines décisions ne se découpent pas. On ne construit pas la moitié d'un pont pour voir si les gens traversent. Un remplacement de système de paie a peu de valeur tant qu'il n'est pas complet. Dans ces cas, on achète l'information autrement : simulation, visite d'une organisation qui l'a fait, revue indépendante. L'excès inverse existe aussi, celui des organisations qui enchaînent les pilotes pour ne pas trancher. Si vous ne savez pas dire ce qui vous ferait engager la suite, vous n'achetez pas une option. Vous achetez du temps.

## 14.8 Exercice : l'éditeur pressé

Un éditeur propose une plateforme à 400 k€ et une remise de 25 % « si vous signez avant la fin du mois ». Vous estimez à 50 % la probabilité qu'elle convienne. Si elle convient, le gain net actualisé est de +300 k€ (remise comprise). Sinon, la perte est de 300 k€. Un essai de deux mois coûte 20 k€ et donnerait une réponse quasi certaine, mais il fait perdre la remise, c'est-à-dire 100 k€.

**À produire :** la valeur de chaque option, la décision, et la contre-proposition que vous feriez à l'éditeur.

??? success "Corrigé"

    *Signer maintenant :* 0,5 × 300 + 0,5 × (−300) = **0**.
    *Essayer d'abord :* −20 + 0,5 × (300 − 100) + 0,5 × 0 = −20 + 100 = **+80 k€**.
    *Ne rien faire :* 0.

    L'essai l'emporte *même en perdant la remise*. À 50 % d'incertitude, l'information vaut plus que le rabais. À partir de quelle confiance *p* faudrait-il signer ? Signer vaut 600 *p* − 300 ; essayer vaut 200 *p* − 20. Les deux s'égalisent pour *p* = 0,70. Il faut donc être sûr à plus de 70 %.

    *Contre-proposition.* « Nous signons ce mois-ci au prix remisé, avec une clause de sortie sans frais au bout de deux mois. » Si l'éditeur est confiant, elle lui coûte peu. S'il refuse, son refus est une information, et elle est gratuite.

    Signer tout de suite est soutenable si une raison extérieure rend l'attente chère, comme la fin de support de l'outil actuel. Il faut la chiffrer.

    **Erreur fréquente.** Traiter les 100 k€ de remise comme une perte certaine. On ne les perd que si l'on achète, donc une fois sur deux.

## 14.9 À retenir

Nos estimations penchent, par illusion ou par intérêt. Le remède est de regarder ce qui est arrivé aux projets comparables. Une moyenne peut masquer un pari. Une information a une valeur, qui se calcule et plafonne ce que l'on paie pour l'obtenir. Un pilote peu fiable ne vaut presque rien. Un mois d'hésitation avant la signature coûte beaucoup moins qu'un mois de retard après.

**Question de transfert.** Dans votre organisation, retrouve-t-on facilement ce qui avait été *promis* au lancement d'un projet terminé ? À qui cela rendrait-il service de ne pas le retrouver ?

**Pour continuer.** Chapitre 37 sur le pilote, chapitre 31 sur la réserve. [Cyber Threat Intelligence — analyser et réduire l'incertitude](../../../../cyber/cti/cyber-threat-intelligence-analyser-et-reduire-l-incertitude/index.md) développe l'estimation des probabilités.

**Bibliographie commentée.** *Étude :* Kahneman et Tversky, 1979, pour l'erreur de planification ; Kahneman la raconte aussi dans *Système 1 / Système 2*. *Doctrine et données :* Flyvbjerg, qui a surtout étudié de grandes infrastructures ; ses données sur l'informatique sont celles du chapitre 4. *Limite :* la distinction entre illusion et calcul politique est difficile à établir dans un cas donné, et l'auteur est parfois critiqué pour son pessimisme sur les promoteurs de projets.

[^c14-flyv]: B. Flyvbjerg, « From Nobel Prize to Project Management: Getting Risks Right », *Project Management Journal*, vol. 37, n° 3, 2006, p. 5-15. Sur l'erreur de planification : D. Kahneman et A. Tversky, « Intuitive Prediction: Biases and Corrective Procedures », *TIMS Studies in Management Science*, vol. 12, 1979, p. 313-327.
[^c14-myers]: S. C. Myers, « Determinants of Corporate Borrowing », *Journal of Financial Economics*, vol. 5, n° 2, 1977, p. 147-175.

---
