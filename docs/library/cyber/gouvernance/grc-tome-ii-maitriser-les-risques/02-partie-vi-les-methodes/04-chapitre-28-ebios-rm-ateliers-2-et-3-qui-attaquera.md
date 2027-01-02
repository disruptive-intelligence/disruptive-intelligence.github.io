---
title: 'Chapitre 28 — EBIOS RM, ateliers 2 et 3 : qui attaquerait, et par où'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VI — Les méthodes
  - index.md
---

« Des pirates russes », propose quelqu'un. « Un ado », dit un autre. « Un ancien collègue fâché », murmure la régulatrice. Trois réponses, trois études différentes. L'atelier 2 sert à choisir, avec des raisons.

## 28.1 Un couple, pas un coupable

On associe une **source de risque** à un **objectif visé**. Le même attaquant, avec deux buts, forme deux couples. « Groupe de rançongiciel, obtenir de l'argent » n'appelle pas les mêmes défenses que « activiste, faire passer un message un jour de manifestation ».

Trois questions aident à noter la pertinence : quelle **motivation**, quelles **ressources**, quelle **activité** récente dans notre secteur ? Cette dernière demande un peu de veille. Quelques faits publics et datés suffisent. Une menace que l'on ne peut illustrer par aucun cas réel baisse dans la liste, sans disparaître.

| Source et objectif | Motivation | Ressources | Activité constatée | Retenu |
|---|---|---|---|---|
| Groupe criminel, extorsion | Forte | Fortes | Élevée contre les collectivités | Oui |
| Activiste, message sur les écrans | Moyenne | Moyennes | Cas connus à l'étranger | Oui |
| Ancien agent, vengeance | Variable | Faibles, mais connaissance du système | Rare | Oui |
| État, sabotage | Faible aujourd'hui | Très fortes | Contexte international | Gardé en veille |
| Voleur de matériel | Forte | Faibles | Fréquente, sur les câbles | Traité par le socle |

On en retient peu, et on les choisit **différents**. Trois criminels motivés par l'argent donnent trois fois la même étude.

## 28.2 Pièges de l'atelier 2

On a tendance à choisir l'adversaire le plus spectaculaire, celui de la presse. Puis on conclut qu'on ne peut rien faire contre lui. C'est confortable et stérile. On a aussi tendance à désigner une personne réelle. C'est dangereux. On décrit un **profil**, jamais un nom.

## 28.3 Cartographier l'écosystème

L'atelier 3 sort de l'organisation. Qui a un accès, un lien, une influence ? Pour chaque **partie prenante**, on estime quatre choses, de 1 à 4.

- **Dépendance** : avons-nous besoin d'elle ?
- **Pénétration** : jusqu'où entre-t-elle dans nos systèmes ?
- **Maturité cyber** : sait-elle se protéger ?
- **Confiance** : ses intentions et ses intérêts sont-ils alignés avec les nôtres ?

On en tire un niveau de menace :

> niveau de menace = (dépendance × pénétration) ÷ (maturité × confiance)

| Partie prenante | Dép. | Pén. | Mat. | Conf. | Niveau |
|---|:---:|:---:|:---:|:---:|:---:|
| Mainteneur de la radio, accès distant permanent | 4 | 4 | 2 | 3 | 2,7 |
| Éditeur du logiciel d'exploitation | 4 | 3 | 3 | 3 | 1,3 |
| Régie publicitaire des écrans | 1 | 3 | 1 | 2 | 1,5 |
| Société de nettoyage du poste de commande | 2 | 1 | 1 | 3 | 0,7 |

Le résultat n'a pas d'unité et ne prédit rien. Il sert à **classer** et à faire parler. Ici, il attire l'œil sur la régie publicitaire. Personne n'y avait pensé. Elle accède pourtant au serveur qui alimente les écrans, et celui-ci touche le réseau de l'exploitation.

On place ensuite les parties prenantes sur une cible, avec des zones : celles que l'on surveille, celles que l'on encadre, celles que l'on ne peut pas garder en l'état.

## 28.4 Les scénarios stratégiques

Un scénario stratégique raconte le chemin en gros, du point de vue de l'attaquant. « L'activiste entre par la régie publicitaire, atteint le serveur d'affichage et diffuse son message. » « Le groupe criminel compromet le mainteneur de la radio, utilise son accès permanent et bloque le poste de commande. »

On dessine, on ne rédige pas. Une feuille, des flèches. La gravité du scénario est celle de l'événement redouté qu'il atteint.

```mermaid
flowchart LR
    A["Activiste"] --> R["Régie<br/>publicitaire"]
    R --> E["Serveur<br/>d'affichage"]
    C["Groupe<br/>criminel"] --> M["Mainteneur<br/>de la radio"]
    M --> P["Poste de<br/>commande"]
    E -. "réseau commun" .-> P
```


La flèche en pointillé est la découverte de l'atelier. Un message sur un écran, gravité 2, pourrait mener au poste de commande, gravité 3 ou 4.

## 28.5 Agir déjà sur l'écosystème

L'atelier 3 propose des mesures sans attendre la suite : ouvrir l'accès du mainteneur sur demande seulement, séparer le serveur d'affichage, ajouter une clause et un contact d'urgence, demander une preuve de maturité. Ces mesures coûtent peu. À Valtram, la séparation du serveur prend deux jours. Elle supprime un chemin que l'on aurait mis trois semaines à étudier.
