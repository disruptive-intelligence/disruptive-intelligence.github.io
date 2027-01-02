---
title: Chapitre 26 — Trajectoire d'architecture et patrimoine existant
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 26.1 Quatre outils et un fossile

M6. Les services clients utilisent quatre outils. **Iris** reçoit les demandes. **Planif** organise les déplacements. **Accès+**, écrit en interne, ouvre les connexions. Et **Registre**, vieux de dix-neuf ans, contient l'historique des pompes. Registre tourne sur un système qui n'est plus maintenu. La seule personne qui le comprend part à la retraite dans vingt-deux mois.

L'éditeur du remplacement complet propose d'éteindre les quatre en une nuit. Sonia Weber ne dort plus.

Par lequel commenceriez-vous ?

## 26.2 Penser en capacités, pas en applications

Une **capacité métier** (*business capability*) est ce que l'organisation doit savoir faire, indépendamment des outils et des services : *connaître le parc installé, autoriser une connexion, planifier un déplacement.* Elle est stable. Les applications passent, la capacité reste.

Dresser la carte des capacités avant celle des systèmes évite un piège courant, qui consiste à remplacer un outil par un autre semblable sans se demander si la capacité est encore utile.

| Capacité | Portée par | État | Importance pour la promesse de 24 h |
|---|---|---|---|
| Recevoir et qualifier une demande | Iris | Correct | Moyenne |
| Planifier un déplacement | Planif | Correct | Faible |
| Autoriser une connexion | Accès+ | **Mauvais** : pas d'identité nominative pour les prestataires | **Forte** |
| Connaître le parc installé | Registre, et trois tableurs | **Fragile** | **Forte** |
| Suivre une panne de bout en bout | *Personne* | Absente | **Forte** |
| Apprendre des pannes | *Personne* | Absente | Moyenne |

Ce tableau explique pourquoi la refonte ciblée garde Iris et Planif. Leur remplacement ne servirait pas la promesse.

## 26.3 Ce que l'on appelle la dette technique

Ward Cunningham a proposé la métaphore de la **dette** au début des années 1990. Livrer vite un logiciel imparfait revient à emprunter : on gagne du temps maintenant et l'on paie des intérêts ensuite, sous forme de modifications plus lentes et plus risquées. Emprunter peut être sage, à condition de rembourser.

Le mot est devenu un fourre-tout. On l'emploie pour tout ce qui est ancien ou déplaisant. Trois distinctions le rendent utile pour une direction.

*Ancien ne veut pas dire endetté.* Un système de vingt ans, stable et compris, peut coûter très peu.

*La dette se mesure à ses intérêts.* Combien de jours prend une modification simple ? Combien d'incidents par an ? Quelles évolutions refuse-t-on à cause d'elle ?

*Une partie de la dette est humaine.* Registre fonctionne. Le risque est dans la tête d'une seule personne.

Présenter un remplacement comme « une réduction de la dette technique » n'obtient en général rien d'un comité. « *Dans vingt-deux mois, plus personne ne saura corriger le système qui contient l'historique de 6 400 pompes* » obtient une question, donc une discussion.

## 26.4 Quatre trajectoires

**Le remplacement en une fois** (*big bang*). On éteint l'ancien, on allume le nouveau. On évite la coexistence et ses interfaces provisoires. On concentre tout le risque sur une nuit, et l'on n'apprend rien avant.

**La coexistence**. Les deux systèmes tournent ensemble pendant une période. On garde un filet. On paie deux fois, on synchronise, et il faut dire à chacun lequel fait foi.

**La modernisation incrémentale**. On remplace les fonctions une à une, derrière une façade qui masque le changement aux utilisateurs. Martin Fowler l'a appelée *figuier étrangleur*, d'après une plante qui pousse autour d'un arbre et finit par le remplacer[^c26-fowler]. Le risque est réparti et chaque étape rend un service. Le danger est de s'arrêter au milieu, quand le plus visible est fait, avec deux systèmes pour toujours.

**Le maintien maîtrisé**. On garde, on isole, on documente, on forme un remplaçant. C'est une vraie décision, à condition d'en écrire la date de fin.

Le choix dépend surtout de deux questions. *Peut-on découper ?* Et *peut-on revenir en arrière ?* La migration de la banque TSB, en 2018, avait retenu une migration des données principalement en un seul événement, irréversible en pratique une fois faite. Le chapitre 38 examine ce que cela a exigé, et ce qui a manqué. À l'opposé, l'Opérateur national de paye ne prévoyait aucune livraison intermédiaire, si bien que son arrêt n'a presque rien laissé d'utilisable.

## 26.5 Les états intermédiaires sont des états

Une trajectoire se dessine souvent avec deux images : aujourd'hui et la cible. Entre les deux, une flèche. Or l'entreprise vivra *dans* la flèche pendant deux ans. Chaque **état intermédiaire** doit donc répondre aux mêmes exigences qu'un état final : il fonctionne, il est sécurisé, quelqu'un l'exploite, et **on pourrait s'y arrêter**.

```mermaid
flowchart TD
    E0["ÉTAT 0 — M6<br/>Iris, Planif, Accès+, Registre, trois tableurs"]
    E1["ÉTAT 1 — M9<br/>Accès nominatifs pour tous. Accès+ éteint<br/><i>Utile même si l'on s'arrête là</i>"]
    E2["ÉTAT 2 — M14<br/>Parc installé nettoyé, copie fiable hors de Registre<br/><i>Utile même si l'on s'arrête là</i>"]
    E3["ÉTAT 3 — M18<br/>Suivi de panne de bout en bout à Lyon et Saint-Étienne<br/>Registre en lecture seule"]
    E4["ÉTAT 4 — M22<br/>Registre archivé et éteint"]
    E5["ÉTAT 5 — après M24, à décider<br/>Nantes"]
    E0 --> E1 --> E2 --> E3 --> E4 -.-> E5
```


*Chaque état rend un service par lui-même. Le dernier est en pointillés, parce que sa décision n'est pas prise.*

L'ordre se justifie. Les accès d'abord, parce qu'ils servent dans tous les scénarios et qu'Accès+ est le plus dangereux. Les données ensuite, parce que tout en dépend et que la personne qui les connaît s'en va. Le nouvel outil en troisième seulement.

## 26.6 Les interfaces, là où tout se joue

Les systèmes tombent rarement en panne au milieu. Ils se séparent à la jointure. Pour chaque liaison entre deux systèmes, une fiche suffit : quelle donnée, dans quel sens, à quelle fréquence, **qui fait foi en cas de désaccord**, que se passe-t-il si la liaison est coupée deux heures, et qui s'en aperçoit.

La cinquième question est la plus révélatrice. À HELIOMED, la liaison entre Registre et Iris s'interrompt environ une fois par mois. Personne n'est alerté. Les techniciens travaillent alors avec un parc vieux de plusieurs jours, sans le savoir.

## 26.7 Une méthode : la fiche d'un système

Pour chaque application, une demi-page : la capacité servie, le propriétaire métier, le coût annuel complet, l'état technique et humain, les liaisons, les données qu'elle est seule à contenir, puis un verdict parmi **investir, maintenir, remplacer, éteindre**, avec une date.

On commence par **éteindre**. C'est la seule décision qui libère des moyens tout de suite. Et dans la plupart des inventaires, on trouve au moins une application dont plus personne ne se sert et que l'on paie encore.

**Là où la méthode se retourne.** Découper n'est pas toujours possible : une obligation légale peut changer à une date fixe pour tout le monde, comme un nouveau format de déclaration. La modernisation incrémentale peut aussi coûter plus cher que le remplacement, quand les interfaces provisoires dépassent le prix du système. Et chez Atelier Martin, le logiciel de gestion sera remplacé en un week-end d'août, avec les papiers de l'année dans un classeur. C'est un *big bang*, et c'est le bon choix : le volume tient dans un classeur.

## 26.8 Exercice : l'ordre d'extinction

Un hôpital a trois systèmes : **A**, l'agenda des consultations (neuf ans, stable, dix liaisons) ; **B**, un logiciel de commande de repas (quatorze ans, non maintenu, une liaison, 20 % des commandes saisies à la main) ; **C**, l'archive des images médicales (six ans, saturée dans huit mois, aucune autre copie).

Le directeur veut commencer par A, « parce que c'est celui que les patients voient ».

**À produire :** l'ordre que vous proposez, avec le critère utilisé, et un état intermédiaire utile pour chacun.

??? success "Corrigé"

    Un ordre défendable : **C, B, A**.

    *C* impose une date : dans huit mois, l'hôpital ne pourra plus enregistrer d'images. Il y a surtout une seule copie. État intermédiaire utile, à faire en premier, tout de suite : une seconde copie des données, sur un autre support. Elle protège même si la suite est annulée.

    *B* est ancien, mal servi, et presque isolé : une seule liaison. C'est un bon terrain pour roder l'équipe. État intermédiaire : isoler le système du reste du réseau.

    *A* fonctionne. Ses dix liaisons en font le changement le plus risqué. État intermédiaire : documenter les liaisons, puis offrir la prise de rendez-vous en ligne *par-dessus* l'agenda existant. Les patients verront un progrès, et le directeur aura sa réponse.

    Commencer par B pendant que l'on prépare C est recevable si la seconde copie est faite d'abord.

    **Erreur fréquente.** Classer par ancienneté.

## 26.9 À retenir

Les capacités sont stables, les applications passent. La dette technique se mesure à ses intérêts, et une partie est humaine. Une trajectoire est une suite d'états où l'on pourrait s'arrêter. Les liaisons méritent autant d'attention que les systèmes. On commence par éteindre ce qui ne sert plus.

**Question de transfert.** Quel système, chez vous, ne repose que sur une seule personne ? Quand part-elle ?

**Pour continuer.** Chapitre 38 pour la bascule, chapitre 40 pour l'extinction. [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md) développe l'analyse technique et les schémas.

**Bibliographie commentée.** *Pratique :* Fowler, sur son site, avec les limites qu'il y reconnaît. *Évaluation publique :* la Cour des comptes, 2020, p. 19-20, sur l'absence d'étapes intermédiaires. *Origine de la métaphore :* W. Cunningham, *The WyCash Portfolio Management System*, conférence OOPSLA, 1992.

[^c26-fowler]: M. Fowler, [« Strangler Fig Application »](https://martinfowler.com/bliki/StranglerFigApplication.html), publié en 2004 et révisé depuis.

---
