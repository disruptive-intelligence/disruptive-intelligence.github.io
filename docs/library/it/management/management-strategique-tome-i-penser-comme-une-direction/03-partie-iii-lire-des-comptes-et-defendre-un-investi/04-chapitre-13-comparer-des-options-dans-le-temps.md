---
title: Chapitre 13 — Comparer des options dans le temps
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

## 13.1 Trois totaux qui ne disent rien

M6. Les trois options sont maintenant chiffrées. Un membre du comité additionne les lignes sur cinq ans, compare les totaux et conclut : *« La refonte rapporte 528 000 euros, le maintien amélioré 91 000. La refonte gagne. »*

Karim Lebrun secoue la tête. *« Vous additionnez des euros de cette année et des euros dans cinq ans. Et vous oubliez que l'une coûte six fois plus cher que l'autre. »*

Il a raison sur deux points. Lesquels, exactement ?

## 13.2 Ne compter que ce qui change

Premier principe : on ne compare pas des projets, on compare **des avenirs**. L'avenir où l'on fait le projet, et celui où l'on ne le fait pas. Seule la différence compte. On parle de **flux différentiels** (*incremental cash flows*).

Trois conséquences en découlent.

*Ce qui est déjà dépensé n'entre pas dans le calcul.* Les 85 k€ d'études menées l'an dernier sont perdus dans les deux avenirs. C'est un **coût irrécupérable** (*sunk cost*).

*Ce qui serait payé de toute façon non plus.* Le salaire de Sonia Weber ne change pas.

*Ce qui se dégraderait sans rien faire, si.* L'avenir sans projet n'est pas la photographie d'aujourd'hui. Si deux hôpitaux partent chaque année faute de garantie, l'option « ne rien faire » perd de l'argent. Supposer que l'existant restera stable est l'erreur la plus commune, et elle joue toujours contre le changement.

L'amortissement, enfin, n'apparaît pas : ce n'est pas un mouvement d'argent (chapitre 10).

Voici donc les flux d'HELIOMED, calculés par différence avec la poursuite de la situation actuelle. Les gains du maintien amélioré et du remplacement ont été estimés de la même manière que ceux de la refonte.

| k€ | Année 0 | An 1 | An 2 | An 3 | An 4 | An 5 | Somme |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Maintien amélioré** | −120 | −27 | +6 | +55 | +84 | +93 | **+91** |
| **Refonte ciblée** | −520 | −314 | +88 | +288 | +444 | +542 | **+528** |
| **Remplacement complet** | −1 900 | −1 130 | −232 | +228 | +482 | +638 | **−1 914** |

Détaillons un chiffre, pour que le tableau soit vérifiable. Refonte, an 3 : 568 k€ de gains (chapitre 12), moins 190 de fonctionnement, moins 90 pour équiper les dix nouveaux établissements de l'année à 9 k€ chacun. Il reste 288.

## 13.3 Un euro demain vaut moins qu'un euro aujourd'hui

Second principe. Si l'on vous propose 100 euros aujourd'hui ou 100 euros dans un an, vous les prenez aujourd'hui. L'inflation n'est pas la seule raison. Cet argent pourrait servir entre-temps, et la promesse pourrait ne pas être tenue.

Supposons que HELIOMED puisse, avec ses autres projets de risque comparable, gagner 8 % par an. Alors 100 euros placés aujourd'hui en vaudront 108 dans un an. Inversement, 108 euros dans un an *valent* 100 euros aujourd'hui. Ramener un montant futur à sa valeur présente s'appelle **actualiser** (*to discount*).

> Valeur actuelle = montant futur / (1 + taux) <sup>nombre d'années</sup>

Avec 8 %, 100 euros valent 92,6 s'ils arrivent dans un an, 79,4 dans trois ans, 68,1 dans cinq. Le **taux d'actualisation** (*discount rate*) exprime l'exigence de celui qui finance. En entreprise, il s'appuie sur ce que réclament actionnaires et banques, et se corrige selon le risque. Les pouvoirs publics utilisent des taux plus bas, parce que l'horizon et l'intérêt visés sont différents : la France évalue couramment ses investissements publics autour de 3,2 %, et le Trésor britannique a ramené le sien de 3,5 à 3 % en octobre 2026[^c13-taux].

## 13.4 La valeur actuelle nette

La **valeur actuelle nette** (VAN, *net present value*) est la somme des flux actualisés, dépenses comprises.

| Refonte ciblée | Flux (k€) | Coefficient à 8 % | Flux actualisé |
|---|---:|---:|---:|
| Année 0 | −520 | 1,0000 | −520,0 |
| An 1 | −314 | 0,9259 | −290,7 |
| An 2 | +88 | 0,8573 | +75,4 |
| An 3 | +288 | 0,7938 | +228,6 |
| An 4 | +444 | 0,7350 | +326,4 |
| An 5 | +542 | 0,6806 | +368,9 |
| **VAN** | | | **+189** |

Lecture : *la refonte rapporte tout ce que l'argent aurait rapporté ailleurs à 8 %, plus l'équivalent de 189 000 euros d'aujourd'hui.* Une VAN positive crée de la valeur. Une VAN négative signifie que l'on ferait mieux de placer l'argent dans les autres projets.

Dans un tableur, la formule est `=VAN(8%; an1:an5) + année0`. La fonction suppose que le premier montant arrive à la fin de la première année ; y inclure l'année 0 est l'erreur classique.

| | Maintien amélioré | Refonte ciblée | Remplacement complet |
|---|---:|---:|---:|
| Somme simple | +91 | +528 | −1 914 |
| **VAN à 8 %** | **+29** | **+189** | **−2 176** |
| VAN à 12 % | +6 | +65 | −2 263 |
| VAN à 3,2 % | +63 | +375 | −2 035 |
| Délai de récupération | 4,0 ans | 4,0 ans | jamais sur 5 ans |

Le **délai de récupération** (*payback period*) est le moment où le cumul redevient positif. Il est populaire parce qu'il est simple et qu'il parle de risque : plus il est long, plus il peut se passer de choses. Son défaut est d'ignorer tout ce qui vient après. Il sert de garde-fou, pas de critère unique.

Le **retour sur investissement** (*return on investment*, ROI) rapporte le gain à la mise. Ici, 528 / 680 = 78 % sur cinq ans. Il existe tant de façons de le calculer qu'un ROI sans formule ne veut rien dire. Demandez-la toujours.

## 13.5 Chercher ce qui fait basculer la décision

+189 est un résultat précis tiré de données qui ne le sont pas. L'**analyse de sensibilité** (*sensitivity analysis*) modifie les hypothèses une à une. Pour la refonte, une dégradation de 20 % donne ceci.

| Hypothèse dégradée de 20 % | VAN | Écart |
|---|---:|---:|
| Moins d'établissements gagnés | **−25** | −213 |
| Fonctionnement annuel plus cher | +37 | −152 |
| Mise en place plus chère | +55 | −134 |
| Moins de déplacements évités | +116 | −73 |
| Économie de licences plus faible | +152 | −37 |

La hiérarchie est claire. On peut se tromper de 20 % sur le coût et rester gagnant. On ne peut pas se tromper de 20 % sur les ventes.

Le **seuil de rentabilité** va plus loin : à partir de quelle valeur la VAN devient-elle nulle ? Il faut 82 % des établissements prévus, soit **25 au lieu de 30** à l'an 5. Ou bien une dérive de la mise en place de 28 %. Le premier seuil est proche, et c'est le renseignement le plus important du dossier. Un comité ne sait pas juger « +189 ». Il sait répondre à : *« Croyez-vous que nous gagnerons au moins 25 établissements ? »*

## 13.6 Ce qui n'entre pas dans le calcul

Trois choses restent dehors : les 3 000 heures, les accès maîtrisés, le délai amélioré pour tous. Il existe deux façons de les traiter.

La première leur donne un prix. Le tableau est complet et l'on peut tout additionner. Mais un prix choisi par celui qui défend le projet ne convainc que lui. En comptant les 114 k€ d'heures dès l'an 2, la VAN passerait de 189 à 538 : presque triplée par une ligne que personne ne verra dans les comptes.

La seconde les présente **à côté**, avec leur unité propre, et demande au décideur de trancher. C'est moins élégant, et plus honnête. Elle convient quand les options sont proches ou quand l'élément non chiffré est une contrainte.

La règle de bon sens est celle du *Green Book* britannique : monétiser quand une valeur est défendable, sinon quantifier, sinon décrire. Et ne jamais choisir sur un ratio unique[^c13-gb].

> **Attention à la comparaison de projets de tailles différentes.** La refonte crée plus de valeur que le maintien (189 contre 29) mais mobilise près de six fois plus d'argent. Si l'enveloppe est limitée, il faut demander ce que l'on ferait du reste. Maintien à 120 k€ **plus** autre chose à 560 k€ peut battre la refonte. C'est une question de portefeuille, traitée au chapitre 31.

```mermaid
flowchart TD
    A["Entreprise avec le projet"] --> D["Flux différentiels, année par année"]
    B["Entreprise sans le projet"] --> D
    D --> F["Retirer les dépenses déjà faites<br/>et les amortissements"]
    F --> V["Actualiser, puis additionner : VAN"]
    V --> S["Dégrader les hypothèses,<br/>une par une puis ensemble"]
    S --> T["Chercher le seuil<br/>où la décision s'inverse"]
    N["Ce qui ne se chiffre pas"] --> K["Décision"]
    T --> K
```


*La comparaison se fait avec l'entreprise sans le projet, et non avec l'entreprise d'aujourd'hui, qui changera elle aussi.*

**Là où la méthode se retourne.** L'actualisation donne peu de poids à ce qui est lointain. À 8 %, un dommage de 1 000 euros dans trente ans ne pèse que 99 euros aujourd'hui. Pour un logiciel, c'est raisonnable. Pour une pollution ou une infrastructure, cela revient à décider que les suivants comptent peu, et c'est un choix moral déguisé en coefficient. Pour Atelier Martin, à l'inverse, cinq ans sont une éternité : si l'investissement n'est pas remboursé en deux ans, la banque ne suivra pas. Et une **obligation légale** ne se décide pas à la VAN : la VAN sert alors à choisir *comment* s'y conformer.

## 13.7 Exercice : refaire le calcul

Un projet de supervision coûte 200 k€ à l'année 0. Il évite chaque année 90 k€ de sous-traitance et coûte 25 k€ par an en fonctionnement. Durée : quatre ans. Taux : 8 %.

**À produire :** la VAN, le délai de récupération, et le montant annuel de sous-traitance évitée en dessous duquel le projet cesse d'être intéressant. Puis : le chef de projet ajoute 60 k€ d'études déjà payées. Que faites-vous ?

*Aide :* la somme des coefficients de 1 à 4 ans à 8 % vaut 0,9259 + 0,8573 + 0,7938 + 0,7350 = 3,3121.

??? success "Corrigé"

    Flux annuel : 90 − 25 = 65. VAN = −200 + 65 × 3,3121 = −200 + 215,3 = **+15 k€**. Récupération : 200 / 65 = **3,1 ans**.

    Seuil : il faut un flux annuel de 200 / 3,3121 = 60,4, soit 60,4 + 25 = **85,4 k€** de sous-traitance évitée. Une erreur de 5 % sur l'estimation de 90 annule la valeur du projet.

    Les 60 k€ d'études sont irrécupérables : ils ne changent pas la décision. On les mentionne si l'on veut le bilan complet *après coup*, ou pour apprendre à mieux estimer, mais pas ici.

    La décision est ouverte. « Oui » se défend si le montant évité figure au contrat du prestataire, donc s'il est quasi certain. « Non » se défend s'il s'agit d'une estimation. « Oui, et l'on renégocie le fonctionnement » est sans doute la plus utile : passer de 25 à 20 k€ par an double la VAN (+32).

    **Erreur fréquente.** Trouver +60 k€ (4 × 65 − 200) et conclure que le projet est « largement rentable ».

## 13.8 À retenir

On compare des avenirs, avec et sans le projet, et l'on ignore les dépenses passées. Actualiser rend comparables des sommes de dates différentes. La VAN donne une valeur, et le seuil donne une question à laquelle un comité sait répondre. Ce qui se chiffre mal se montre à part. Un résultat précis à l'euro près ne prouve que la patience de celui qui l'a calculé.

**Question de transfert.** Dans le dernier dossier d'investissement que vous avez lu, quelle hypothèse faisait basculer la décision ? Le dossier le disait-il ?

**Pour continuer.** Chapitre 14 pour décider malgré l'incertitude, chapitre 61 pour la décision d'arrêt. Le classeur de calcul est décrit dans l'entrée du cursus, à la rubrique des annexes.

**Bibliographie commentée.** *Guide public :* HM Treasury, *The Green Book*, clair, gratuit, applicable au-delà du Royaume-Uni avec prudence sur les valeurs. *Guide français :* France Stratégie et la direction générale du Trésor, *Guide de l'évaluation socioéconomique des investissements publics*, 2023, plus technique. Dans une entreprise, demandez d'abord le taux et le format utilisés par la direction financière : un calcul parfait à un autre taux sera refait.

[^c13-taux]: France : CGDD, [*Estimer la valeur des services écosystémiques*](https://economie.eaufrance.fr/sites/default/files/2025-07/thema_essentiel_35_estimer_valeur_serv_ecosystemiques_cgdd_fev2025.pdf), février 2025, qui rappelle le taux de 3,2 % ; il se corrige selon le risque propre du projet, voir le [guide de 2023](https://strategie.gouv.fr/files/2025-01/fs-2023-guide-evaluation-investissements-publics-septembre.pdf). Royaume-Uni : HM Treasury, réponse à la revue du taux d'actualisation, mise à jour du 28 octobre 2026 (3 % pour les trente premières années). Ces taux portent sur des valeurs hors inflation ; le taux de 8 % d'HELIOMED est une hypothèse de l'exercice.
[^c13-gb]: HM Treasury, [*The Green Book*](https://www.gov.uk/government/publications/the-green-book-appraisal-and-evaluation-in-central-government), édition 2026.

---
