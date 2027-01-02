---
title: Chapitre 16 — Formuler une hypothèse stratégique réfutable
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie IV — Traduire la stratégie en engagements
  - index.md
---

## 16.1 Une stratégie qui ne peut pas se tromper

M8. Pierre Vasseur a présenté la stratégie aux cadres. Une responsable de production lui a demandé : *« Comment saurons-nous que ce n'était pas la bonne ? »* Il a répondu : *« Nous suivrons les résultats de près. »*

La phrase ne répond pas. Si les ventes montent, on dira que la stratégie fonctionne. Si elles baissent, que le marché est difficile et qu'il faut persévérer. Dans les deux cas, rien ne pourra lui donner tort.

Comment la formuler autrement ?

## 16.2 Emprunter une exigence aux sciences

Pour le philosophe Karl Popper, un énoncé est scientifique s'il est **réfutable** : il interdit quelque chose, et l'on peut dire quelle observation le contredirait. « Il pleuvra ou il ne pleuvra pas » n'interdit rien.

Une stratégie n'est pas une loi scientifique. On ne peut pas la tester en laboratoire, et elle agit sur le monde qu'elle décrit. Mais elle repose sur des hypothèses, et celles-ci peuvent être rendues réfutables. Il y a deux raisons d'en prendre la peine. La première est que l'on découvre souvent, en l'écrivant, que les membres de la direction ne croient pas à la même. La seconde est que l'on préserve la possibilité de changer d'avis sans que ce soit un aveu de faute.

## 16.3 La chaîne qui relie un euro à un effet

L'évaluation des politiques publiques a mis au point un outil que les entreprises utilisent peu, la **théorie du changement** (*theory of change*), ou modèle logique. Il relie cinq étages.

```mermaid
flowchart TD
    M["Moyens<br/>90 k€, deux experts, huit hôpitaux"] --> A["Réalisations<br/>accès distant ouvert, validation en 15 minutes"]
    A --> P["Changements de pratique<br/>les techniciens diagnostiquent à distance AVANT de se déplacer"]
    P --> R["Résultats<br/>95 % des pannes critiques résolues en moins de 24 h"]
    R --> I["Impact<br/>des hôpitaux signent et restent"]
    H1["Hypothèse : l'hôpital autorise la connexion"] -.-> A
    H2["Hypothèse : la panne est visible à distance"] -.-> P
    H3["Hypothèse : les cas extrêmes tiennent eux aussi en 24 h"] -.-> R
    H4["Hypothèse : le délai pèse dans le choix du fournisseur"] -.-> I
```


*Les flèches pleines sont le plan. Les flèches en pointillés sont ce qu'il faut croire pour que le plan fonctionne.*

Les tableaux de bord montrent en général le premier étage (le budget consommé) et le deuxième (le nombre de modules livrés). L'étage du milieu, **le changement de pratique**, est presque toujours absent. C'est pourtant là que les projets numériques se jouent : un outil livré qui ne change rien aux gestes ne produira aucun résultat, quelle que soit sa qualité.

La lecture se fait dans les deux sens. De haut en bas : *si nous faisons cela, alors…* De bas en haut : *pour que des hôpitaux signent, que faut-il exactement ?* La seconde révèle les maillons manquants. Ici, elle fait apparaître que les hôpitaux signent rarement sur l'avis d'un technicien. La signature vient d'un acheteur, qui juge un règlement de consultation. Il manque un étage : *le délai garanti est écrit dans une forme que l'acheteur peut comparer*.

## 16.4 Trouver l'hypothèse fragile

Une stratégie repose sur dix ou vingt hypothèses. On ne peut pas toutes les suivre. On les classe selon deux questions : *si elle est fausse, la stratégie s'écroule-t-elle ?* et *qu'est-ce qui nous permet d'y croire ?*

| Hypothèse | Si elle est fausse | Ce que l'on sait | Priorité |
|---|---|---|---|
| Les hôpitaux acceptent une connexion distante | Tout s'arrête | Six oui sur huit interrogés | Moyenne |
| La panne se diagnostique à distance | Le délai ne tient pas | 31 cas sur 50 dans les relevés | **Haute** |
| Le délai pèse dans le choix | Aucun retour financier | Deux appels d'offres sur trois ; avis d'Inès | **Haute** |
| Les prestataires acceptent le nouveau contrat | Surcoût | Rien | Moyenne |
| La réglementation ne change pas le périmètre | Retard d'un an | Avis d'Hélène Fabre | À surveiller |

Les deux lignes prioritaires sont graves *et* mal étayées. C'est là que doit aller l'effort d'information, et non vers ce que l'on sait déjà mesurer.

Une technique aide à les débusquer. Le psychologue Gary Klein l'a appelée **autopsie préalable** (*premortem*)[^c16-klein]. On réunit l'équipe et on lui dit : *« Nous sommes dans dix-huit mois. Le projet est un désastre. Écrivez pourquoi. »* La consigne change ce qu'il est permis de dire. Le sceptique passait pour négatif ; le voilà bon élève. Chez HELIOMED, l'exercice a donné une phrase que personne n'avait prononcée en réunion : *« Nous avons garanti 24 heures, et les hôpitaux appellent le vendredi soir. »*

## 16.5 L'événement qui fait changer de cap

Une hypothèse réfutable a quatre éléments : ce que l'on croit, ce que l'on devrait observer si c'est vrai, à quelle date, et ce que l'on fera sinon.

> *Nous croyons que* les hôpitaux sans atelier paieront pour une disponibilité garantie.
> *Si c'est vrai, nous observerons que* au moins trois des huit hôpitaux pilotes signent pour une durée ferme, au prix normal,
> *avant* M13.
> *Sinon, nous* retirons l'offre, appliquons le maintien amélioré et rouvrons la question de la stratégie « Autonomie ».

Le quatrième élément est le plus difficile à obtenir. Il doit être décidé maintenant, quand personne n'a encore d'année de travail à défendre.

Deux pièges guettent. *Le seuil trop bas* : « au moins un hôpital » serait atteint par politesse. *Le mauvais signal* : « huit hôpitaux se disent intéressés ». Dire que l'on est intéressé ne coûte rien. Un engagement utile est **coûteux** pour celui qui le prend, qu'il s'agisse d'argent, de temps ou de réputation.

## 16.6 Persévérer ou changer ? Deux lectures

Supposons que deux hôpitaux signent, et non trois. Certains diront qu'une règle est une règle : si l'on négocie le seuil après coup, il n'a servi à rien. D'autres diront que l'on a appris des choses depuis : le quatrième a refusé à cause d'un gel budgétaire, pas de l'offre.

Les deux ont raison, et la solution est procédurale. Le seuil n'oblige pas à arrêter ; **il oblige à redécider**. Ceux qui veulent continuer doivent apporter une *nouvelle* hypothèse, avec un nouveau seuil et une nouvelle date, devant la personne qui peut dire non. La continuation cesse d'être automatique. On peut le faire une fois. À la deuxième, c'est que l'hypothèse ne sert qu'à durer.

**Là où la méthode se retourne.** Elle demande un climat où l'on peut se tromper sans être puni. Dans une organisation où un seuil manqué coûte une promotion, les seuils seront bas, les hypothèses vagues, et l'autopsie préalable produira des causes inoffensives. Commencez alors par une hypothèse de la *direction* elle-même, réfutée publiquement. Dans le secteur public, l'élu qui a annoncé une mesure peut difficilement écrire ce qui la ferait abandonner. On parle plutôt de *clause de revoyure*, une date à laquelle la loi ou le règlement impose un réexamen. Et chez Atelier Martin, une phrase au dos d'un devis suffit : *« Si en juin je n'ai pas vendu dix portes, je revends la machine. »*

## 16.7 Exercice : réécrire une stratégie de sécurité

Voici un extrait réel dans son esprit, fictif dans ses termes : *« Nous renforcerons la culture de sécurité par un programme de sensibilisation ambitieux, afin de réduire le risque d'hameçonnage. Indicateur : taux de participation aux modules en ligne. »*

**À produire :** la chaîne en cinq étages, l'étage où l'indicateur est placé, l'hypothèse la plus fragile, et une version réfutable.

??? success "Corrigé"

    *Chaîne.* Moyens : budget, plateforme. Réalisations : modules suivis. Changement de pratique : **les salariés signalent un message suspect en quelques minutes**. Résultat : l'équipe de sécurité bloque la campagne avant qu'un compte soit utilisé. Impact : moins d'incidents, ou des incidents moins coûteux.

    L'indicateur est au deuxième étage. 100 % de participation est compatible avec zéro changement.

    *Hypothèse fragile.* Que suivre un module modifie le comportement des mois plus tard, sous pression, devant un message bien fait. C'est loin d'être acquis. Une autre, moins visible : que l'équipe de sécurité soit capable de traiter les signalements supplémentaires.

    *Version réfutable.* « Nous croyons que signaler est plus facile à obtenir que ne jamais cliquer. Si c'est vrai, lors des trois prochains messages réellement malveillants, le premier signalement arrivera en moins de dix minutes dans au moins deux cas. À vérifier dans six mois. Sinon, nous réduisons les modules et investissons dans un bouton de signalement et dans une authentification résistante à l'hameçonnage. »

    Une version fondée sur le nombre de clics lors de tests est recevable, avec une réserve : la difficulté du message fait varier le taux plus que la sensibilisation.

    **Erreur fréquente.** Remplacer « taux de participation » par « taux de satisfaction ».

## 16.8 À retenir

Une stratégie utile peut avoir tort, et dit comment on le saura. La chaîne qui relie les moyens à l'impact passe par un changement de pratique que les tableaux de bord oublient. On suit de près les hypothèses graves et mal étayées. Un seuil manqué oblige à redécider, devant quelqu'un qui peut dire non.

**Question de transfert.** Quelle observation vous ferait abandonner la principale mesure de sécurité que vous défendez aujourd'hui ? Si vous n'en trouvez pas, à quoi tient votre conviction ?

**Pour continuer.** Chapitre 37 pour les seuils d'un pilote, chapitre 59 pour la preuve d'un effet, chapitre 61 pour l'arrêt. [Red teaming analytique](../../../../cyber/cti/red-teaming-analytique/index.md) détaille l'autopsie préalable et d'autres techniques de contradiction.

**Bibliographie commentée.** *Philosophie des sciences :* Popper, *La Logique de la découverte scientifique* ; l'usage que nous en faisons est une analogie. *Article de praticien :* Klein, 2007, deux pages. *Guide public :* le [*Magenta Book*](https://www.gov.uk/government/publications/the-magenta-book) du Trésor britannique consacre une large place à la théorie du changement.

[^c16-klein]: G. Klein, « Performing a Project Premortem », *Harvard Business Review*, septembre 2007.

---
