---
title: Chapitre 54 — Progresser en 90 jours
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Trois mois, une heure par jour, permettent souvent de passer de « je ne sais pas par où commencer » à une première autonomie. Ce qui compte n'est pas le nombre de vidéos regardées ou de badges obtenus, mais de produire quelque chose chaque semaine : une requête, un ticket, une règle.*

## 54.1 Le programme

Le programme alterne lecture et pratique. La dernière colonne est la plus importante, car elle permet de savoir honnêtement si l'on peut passer à la suite :

| Période | But | À faire | Preuve |
|---|---|---|---|
| **Jours 1 à 15** | Lire les journaux | Ch. 2, 43, 46. Apprendre dix événements Windows | Expliquer un 4624 à voix haute |
| **Jours 16 à 30** | Savoir chercher | Ch. 42, 44. Enquêtes KC7 | Vingt requêtes à soi, commentées |
| **Jours 31 à 45** | Savoir trier | Ch. 10, 18, 40. LetsDefend, une alerte par jour | Dix tickets rédigés |
| **Jours 46 à 60** | Savoir enquêter | Ch. 13 à 17, 51 à 53. CyberDefenders | Une chronologie complète |
| **Jours 61 à 75** | Savoir détecter | Ch. 7, 48. Une règle par semaine | Trois règles testées |
| **Jours 76 à 90** | Assembler | BOTS v3 ou une intrusion du DFIR Report à refaire | Un compte rendu de deux pages |

Les plateformes citées sont détaillées en annexe. Il n'est pas grave de prendre du retard ; il est plus gênant de sauter une étape. Celui qui écrit des règles sans avoir appris à lire un journal écrira des règles qui ne détectent rien.

## 54.2 Bien utiliser un entraînement

Les plateformes d'entraînement sont excellentes, et il est facile de mal s'en servir : on bloque cinq minutes, on lit la solution, on hoche la tête, on passe au suivant. Rien ne reste. Une méthode plus lente donne de bien meilleurs résultats :

1. Chercher **sans** la solution pendant 45 minutes.
2. Noter où l'on a bloqué : donnée, outil, ou connaissance ?
3. Lire la solution, puis **refaire** sans elle.
4. Écrire trois lignes : ce que j'ignorais, la requête utile, le signe à retenir.

La deuxième étape est la plus instructive. Bloquer parce que l'on ne trouve pas la bonne donnée, parce que l'on ne maîtrise pas l'outil, ou parce que l'on ne connaît pas la technique, ce sont trois problèmes différents, qui ne se travaillent pas de la même façon.

## 54.3 Le carnet de l'analyste

Les bons analystes ont presque tous un carnet, sous une forme ou une autre. On le tient dès le premier jour, sans jamais y mettre de données internes :

- requêtes qui ont servi, avec leur explication ;
- faux positifs rencontrés, et la façon de les reconnaître ;
- processus et domaines **normaux** de son environnement ;
- erreurs commises.

La troisième rubrique prend de la valeur avec le temps. Au bout de six mois, elle contient ce qu'aucune formation ne peut enseigner : ce qui est normal **ici**. La dernière demande un peu d'honnêteté, et c'est probablement la plus utile de toutes.

## 54.4 Se situer

Cette liste ne se coche pas d'un coup. Elle sert à voir où l'on en est, et sur quoi travailler ensuite :

- [ ] Je lis un journal Windows sans documentation pour les dix événements courants.
- [ ] Je construis une requête par étapes, en regardant d'abord les champs.
- [ ] Je distingue VP, BTP, FP et indéterminé, et je le justifie.
- [ ] Je pivote d'une adresse à une machine, puis à une personne, puis à un processus.
- [ ] Je cherche toujours **qui d'autre** est touché.
- [ ] J'écris un ticket qu'un collègue peut reprendre sans m'appeler.
- [ ] Je sais ce que je **ne vois pas**.
- [ ] Je sais quand escalader, et qui appeler.
- [ ] J'ai écrit, testé et réglé une règle.

La dernière ligne sépare celui qui subit les alertes de celui qui améliore la détection. C'est aussi, bien souvent, le moment où le métier devient passionnant.

---
