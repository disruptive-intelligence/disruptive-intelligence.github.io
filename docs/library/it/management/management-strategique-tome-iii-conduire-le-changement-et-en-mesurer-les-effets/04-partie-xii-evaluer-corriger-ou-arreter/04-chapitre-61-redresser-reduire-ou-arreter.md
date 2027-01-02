---
title: Chapitre 61 — Redresser, réduire ou arrêter
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie XII — Évaluer, corriger ou arrêter
  - index.md
---

## 61.1 Sept cent douze millions

Début 2014. Vous conseillez le gouvernement. Un programme lancé en 2007 doit remplacer toute la chaîne de paie des agents de l'État : près de trois millions de dossiers par mois, environ 1 500 éléments de paie. Voici ce que vous savez.

- Environ **346 millions d'euros** ont été engagés.
- L'équipe chargée d'examiner la suite estime à **422 millions** ce qu'il reste à faire pour raccorder les systèmes des ministères, et à environ **290 millions** les frais pour mettre le système central en service.
- Aucune livraison intermédiaire n'est utilisable.
- Un rapport de la direction interministérielle chargée du numérique propose une autre voie, plus modeste[^c61-disic].
- Des centaines de personnes y travaillent. Certaines depuis six ans.

**Que recommandez-vous ?** Notez aussi la raison pour laquelle il sera difficile de le dire.

## 61.2 L'escalade d'engagement

Une étude fondatrice de Barry Staw, en 1976, demandait à des étudiants en gestion d'allouer de l'argent à une division d'entreprise. Ceux qui se savaient personnellement responsables d'un premier choix décevant y remettaient **davantage** d'argent que les autres[^c61-staw]. Ce phénomène, l'**escalade d'engagement**, a été retrouvé dans de nombreux travaux depuis.

On peut l'expliquer de plusieurs façons : se justifier, éviter de constater une perte, croire que l'effort paiera, craindre pour sa réputation. Et l'organisation ajoute les siennes. Un arrêt fait apparaître une perte dans les comptes, alors que poursuivre la masque (chapitre 10). Le coupable est désigné le jour de l'arrêt, et personne ne l'est tant que le projet continue.

Il y a un argument contraire, qu'il faut prendre au sérieux. Persévérer est parfois juste. Beaucoup de projets réussis ont connu un mauvais moment où les prudents voulaient arrêter. Comment distinguer la ténacité de l'aveuglement ? Par une seule question : **quel fait, apparu depuis le dernier point, rend la réussite plus probable ?** Si la réponse est « nous avons déjà tant investi » ou « l'équipe est motivée », ce n'en est pas un.

## 61.3 Ce qui compte, et ce qui ne compte plus

Les 346 millions ne reviendront pas. Ils sont identiques dans toutes les options, donc ils ne départagent rien. La comparaison porte sur **l'avenir** : 712 millions de plus et un résultat incertain, ou le coût d'une autre voie, plus le coût de la sortie.

Trois nuances empêchent d'appliquer cette règle mécaniquement.

*Ce qui a été construit peut avoir une valeur pour la suite.* On la compte du bon côté.
*Arrêter coûte* : contrats à rompre, personnes à réaffecter, utilisateurs à prévenir.
*Arrêter libère* : les spécialistes vont ailleurs, et c'est souvent le gain principal.

## 61.4 Le dénouement

Le gouvernement a arrêté le programme en 2014. Selon la Cour des comptes, l'arrêt s'est traduit par une dépréciation de 140 millions au bilan de l'État. Il est resté une modernisation des référentiels et une offre de système de gestion des ressources humaines, rebaptisée RenoiRH[^c61-cdc]. Le tome I l'a noté : on peut voir dans cet arrêt un échec coûteux *et* une décision saine. Les deux phrases ne parlent pas du même moment.

Une leçon concerne la conception plus que l'arrêt. Le programme ne comportait aucun livrable intermédiaire. Il ne pouvait donc être que terminé ou perdu. **Un projet par étapes utiles est aussi un projet que l'on peut arrêter.**

## 61.5 Trois issues

Entre poursuivre tel quel et arrêter, il existe deux autres issues, que l'on oublie dans l'émotion.

**Redresser.** On garde le but, et l'on change ce qui bloque : le périmètre, l'équipe, le fournisseur, le calendrier. Exige une **cause identifiée** et un moyen d'agir sur elle.
**Réduire.** On garde ce qui sert, on abandonne le reste. Exige un morceau utile **par lui-même**.
**Arrêter.** On n'attend plus que l'avenir justifie la dépense.

Exemple chez HELIOMED. Le **diagnostic prédictif**, prolongement industriel du modèle de Nantes, a coûté 140 k€. Il en faut encore 90. Le gain prévu était de 60 k€ par an pendant trois ans. L'essai réel à M26 en laisse espérer 25 : beaucoup d'alertes arrivent trop tard pour éviter un déplacement.

| Option | À dépenser | Gains sur 3 ans, actualisés à 8 % | Valeur |
|---|---:|---:|---:|
| Poursuivre, avec les gains d'origine | 90 | 155 | *+65* |
| **Poursuivre, avec les gains observés** | 90 | 64 | **−26** |
| Réduire : garder l'alerte pour les 40 grands hôpitaux | 20 | 43 | +23 |
| Arrêter | 5 | 0 | −5 |

On réduit. Les 140 k€ n'apparaissent dans aucune ligne, et Yann Prigent a demandé pourquoi. On lui a répondu : *« Parce qu'aucune option ne nous les rend. »*

```mermaid
flowchart TD
    A["Le projet dévie"] --> B{"Le but est-il encore utile ?"}
    B -- non --> Z["Arrêter"]
    B -- oui --> C{"Connaît-on la cause,<br/>et peut-on agir dessus ?"}
    C -- oui --> D["Redresser, avec une date<br/>et un seuil d'arrêt"]
    C -- non --> E{"Un morceau est-il<br/>utile par lui-même ?"}
    E -- oui --> F["Réduire"]
    E -- non --> Z
    D --> G{"Seuil atteint<br/>à la date ?"}
    G -- non --> E
```


*Un redressement ne s'accorde qu'une fois. Après, la question devient : que garde-t-on ?*

## 61.6 La revue indépendante

Ceux qui conduisent un projet ne peuvent pas décider seuls de son arrêt, et ceux qui l'ont approuvé non plus. Une **revue indépendante** réunit deux ou trois personnes sans intérêt dans le résultat, pendant une à deux semaines. Elles rencontrent l'équipe *sans sa hiérarchie*, regardent le produit et posent la question suivante : **si ce projet n'existait pas, le lancerions-nous aujourd'hui, au prix de ce qu'il reste à dépenser ?**

Son rapport fait trois pages, avec une recommandation nette. Il est remis au décideur et à l'équipe le même jour.

La meilleure protection est antérieure : un **seuil d'arrêt** écrit au lancement (chapitre 37). Au moment difficile, on ne discute plus de savoir s'il faut arrêter. On discute de savoir s'il faut renier ce que l'on avait écrit, ce qui est bien plus embarrassant.

## 61.7 Arrêter dignement

Une méthode en six gestes.

1. **Décider** et le dire le jour même. Une fin connue et non annoncée est toxique.
2. **Prévenir d'abord** l'équipe, puis ceux qui comptaient dessus, puis les autres.
3. **Expliquer** avec les faits apparus, sans chercher un responsable. *« Nous avons appris que les alertes arrivent trop tard. »*
4. **Conserver** : le code, les données, et deux pages sur ce que l'on a appris.
5. **S'occuper des personnes** : un prochain poste, un remerciement précis.
6. **Fermer** : contrats, accès, comptes, lignes de budget.

Le message de Pierre Vasseur à l'équipe de Nantes commence ainsi : *« Vous avez démontré en huit mois que cette idée ne tenait pas sa promesse. Cela nous évite d'y consacrer trois ans. »* Il a ensuite invité l'équipe à présenter son travail au comité de direction. D'autres équipes ont vu que l'on pouvait arrêter un projet et garder son estime. C'est ce qui permettra d'arrêter le prochain à temps.

**Là où la méthode se retourne.** Un arrêt peut servir un règlement de comptes : vérifiez que le même raisonnement est appliqué aux autres projets. Un projet obligatoire ne s'arrête pas ; on en change la forme. Et dans une administration, un engagement public ou un contrat peut rendre l'arrêt plus long que la poursuite, ce qu'il faut chiffrer et non subir. Chez Atelier Martin, le logiciel du neveu a été abandonné un dimanche, autour d'un repas de famille. Le patron a payé au neveu les heures qu'il n'avait pas demandées. C'était le coût de sortie, et il l'a jugé raisonnable.

## 61.8 Exercice : le portail à 80 %

Un portail client a coûté 900 k€ sur 1 100 prévus. Il est « terminé à 80 % ». Nouvelle estimation du reste : 500 k€. Gains attendus révisés : 130 k€ par an pendant cinq ans. Une solution du marché coûterait 150 k€, puis 40 k€ par an, pour des gains de 110 k€ par an. Arrêter coûte 60 k€ de pénalités. Taux : 8 %. Le coefficient d'actualisation d'un flux annuel constant sur cinq ans est de 3,99.

**À produire :** la valeur de chaque option, la décision, et la réponse à « nous avons déjà dépensé 900 k€ ».

??? success "Corrigé"

    *Poursuivre :* 130 × 3,99 − 500 = 519 − 500 = **+19 k€**.
    *Passer à la solution du marché :* (110 − 40) × 3,99 − 150 − 60 = 279 − 210 = **+69 k€**.
    *Arrêter sans remplacement :* **−60 k€**.

    *Décision.* La solution du marché l'emporte, sous réserve. Le reste à faire est passé de 200 à 500 k€ : rien n'indique que 500 soit la bonne valeur. Avec une dérive de 20 %, la poursuite tomberait à −81 k€. L'autre option a aussi ses inconnues, à tester en quelques semaines sur un cas réel.

    *Réponse.* « C'est vrai, et nous ne les récupérerons dans aucun des cas. La question est de savoir où placer les prochains. Je propose que nous écrivions aussi ce que ces 900 nous ont appris, notamment la liste des besoins, qui servira à choisir la solution du marché. »

    Poursuivre se défend si le portail contient une fonction introuvable ailleurs et décisive pour les clients. Il faut alors le prouver, et non l'affirmer.

    **Erreur fréquente.** Dire « il ne reste que 20 % ». Il reste 500 k€.

## 61.9 À retenir

Les responsables d'un choix ont tendance à y remettre des moyens. Les dépenses passées sont égales dans toutes les options. On demande quel fait nouveau rend la réussite plus probable. Entre poursuivre et arrêter, on peut redresser une fois, ou réduire. Une revue indépendante et un seuil écrit d'avance aident à décider. La façon d'arrêter détermine si l'on saura le refaire.

**Question de transfert.** Si votre plus ancien projet de sécurité n'existait pas, le lanceriez-vous demain, au prix de ce qu'il reste à dépenser ?

**Pour continuer.** Chapitre 14 pour le biais d'optimisme, chapitre 30 pour le portefeuille, chapitre 78 pour rendre compte d'une mauvaise décision.

**Bibliographie commentée.** *Expérience fondatrice :* Staw, 1976, sur des étudiants dans une situation simulée. *Synthèse :* D. J. Sleesman et ses coauteurs, « Cleaning Up the Big Muddy », *Academy of Management Journal*, 2012, réunit les études menées depuis. *Évaluation publique :* la Cour des comptes, 2020, p. 19 et 20.

[^c61-disic]: Direction interministérielle des systèmes d'information et de communication, [rapport sur la refondation du programme SIRH et SI-Paye](https://www.vie-publique.fr/files/rapport/pdf/154000543.pdf), 9 janvier 2014.
[^c61-staw]: B. M. Staw, « Knee-Deep in the Big Muddy: A Study of Escalating Commitment to a Chosen Course of Action », *Organizational Behavior and Human Performance*, vol. 16, n° 1, 1976, p. 27-44.
[^c61-cdc]: Cour des comptes, [*La conduite des grands projets numériques de l'État*](https://www.ccomptes.fr/fr/publications/la-conduite-des-grands-projets-numeriques-de-letat), juillet 2020, p. 19-20. Les montants sont des estimations arrêtées à des dates différentes.

---
