---
title: Chapitre 21 — Écrire un risque que tout le monde comprend
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie V — Raisonner en risques
  - index.md
---

« R-017 : obsolescence OS. Impact 3, probabilité 3, note 9, orange. » La directrice industrielle lit la ligne, hoche la tête et passe à la suivante. Elle n'a rien compris, et c'est normal. On ne lui a pas dit qu'il s'agissait de l'ordinateur qui pilote sa seule ligne de conditionnement.

## 21.1 Une phrase, quatre morceaux

Un risque bien écrit raconte une petite histoire au conditionnel. Elle contient une **cause**, un **événement**, une **conséquence** pour l'activité et, si possible, un **ordre de grandeur**.

![Quatre cases : cause, événement, conséquence, ordre de grandeur](../../../../assets/grc-tome-ii-maitriser-les-risques-grc-phrase-risque.svg)

*Les quatre morceaux d'une phrase qui permet de décider.*

> Parce que le poste qui pilote la ligne 2 ne reçoit plus de correctifs (*cause*), un logiciel malveillant venu du réseau de bureau pourrait le bloquer (*événement*). Nous ne pourrions plus conditionner de sirops pendant cinq à dix jours (*conséquence*), soit environ 60 000 euros par jour (*ordre de grandeur*).

La même directrice demande aussitôt : « Et si on avait un deuxième poste prêt dans l'armoire ? » Elle vient de trouver la mesure. La phrase lui a donné de quoi penser.

## 21.2 Reconnaître ce qui n'est pas un risque

| Ce que l'on lit | Ce que c'est | Comment le transformer |
|---|---|---|
| « Absence de double authentification » | Une faiblesse | Que peut-il arriver à cause d'elle ? |
| « Hameçonnage » | Une menace | Sur qui, pour faire quoi, avec quel effet ? |
| « Non-conformité à NIS 2 » | Un constat | Quel service tomberait, et quelle sanction ? |
| « Perte de données » | Une conséquence vague | Lesquelles, combien de temps, pour qui ? |
| « Mauvaise communication entre équipes » | Un problème d'organisation | Quelle décision a déjà échoué pour cela ? |
| « Risque cyber » | Un chapitre de livre | Le découper en cinq à dix histoires |

## 21.3 Le bon niveau de détail

Trop haut : « une cyberattaque pourrait perturber nos activités ». Personne ne peut décider. Trop bas : « la bibliothèque de chiffrement du serveur 14 présente une faille ». C'est un ticket.

Le test est simple. Pouvez-vous imaginer deux décisions différentes face à cette phrase ? Si oui, le niveau est bon. Si la seule réponse possible est « évidemment, corrigez », c'est une tâche. Si la seule réponse est « que voulez-vous que j'y fasse ? », c'est trop général.

## 21.4 Faire parler ceux qui savent

Les bons risques ne sortent pas d'une liste. Ils viennent de gens qui racontent. Cinq questions ouvrent presque toujours la discussion.

- Quelle journée avez-vous eu peur de ne pas finir ?
- Si je voulais vous empêcher de travailler, par quoi devrais-je commencer ?
- De qui dépendez-vous sans jamais y penser ?
- Qu'est-ce qui tient grâce à une seule personne ?
- Quelle erreur avez-vous déjà failli commettre ?

On écoute, on note les mots exacts, on relit la phrase à voix haute. Si l'interlocuteur corrige, tant mieux. Il vient de s'approprier le risque.

## 21.5 Chiffrer sans tricher

Un ordre de grandeur suffit : des milliers, des centaines de milliers ou des millions d'euros ? Des heures, des jours ou des semaines ? On écrit d'où vient l'estimation. « Pertes d'exploitation selon le contrôle de gestion, hors pénalités » vaut mieux qu'un montant au centime près sans origine.

Quand on ne sait pas, on donne une fourchette et l'on dit ce qui la réduirait. « Entre deux et quinze jours d'arrêt. Un essai de restauration nous le dirait à deux jours près. » Cette phrase justifie l'essai mieux que n'importe quelle norme.
