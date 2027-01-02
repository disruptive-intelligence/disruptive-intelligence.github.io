---
title: Chapitre 23 — Appétence, tolérance et seuils de décision
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie V — Raisonner en risques
  - index.md
---

« Quel niveau de risque acceptez-vous ? » demande le RSSI. « Le plus bas possible », répond le directeur général. Le mois suivant, il refuse le budget. Il ne se contredit pas. On lui a posé une question à laquelle personne ne sait répondre.

## 23.1 Trois mots pour trois décisions

L'**appétence** dit quel risque l'entreprise accepte de prendre pour atteindre ses buts. La **tolérance** dit de combien on peut s'en écarter, mesuré sur un cas précis. La **capacité** est la limite au-delà de laquelle l'entreprise ne survit pas.

![Une bande colorée va de l'appétence à la rupture](../../../../assets/grc-tome-ii-maitriser-les-risques-grc-appetence.svg)

*Connaître sa limite donne un sens aux deux autres mots.*

Prenons un automobiliste. Il accepte de rouler à 130 pour arriver à l'heure : appétence. Il tolère 135 quelques instants : tolérance. À 200, sa voiture ne tient plus la route : capacité. Une entreprise dont la trésorerie couvre vingt jours d'arrêt connaît sa capacité. Peu de directions l'ont calculée.

## 23.2 Faire émerger l'appétence

On ne demande pas un niveau. On propose des **choix**.

- « Préférez-vous retarder un lancement de six semaines, ou ouvrir avec cette faiblesse connue et une surveillance renforcée ? »
- « Une panne d'une journée par an coûte 200 000 euros. L'éviter en coûte 90 000. Et une panne tous les dix ans ? »
- « Acceptez-vous qu'un fournisseur unique tienne toute la production ? À quel prix cesseriez-vous ? »

Les réponses dessinent une attitude. On la reformule par écrit, et on la fait valider. Il en sort souvent des différences utiles : très prudente pour la sécurité des patients, plus audacieuse pour un nouveau service.

## 23.3 L'écrire pour qu'elle serve

| Domaine | Énoncé trop vague | Énoncé utilisable |
|---|---|---|
| Sécurité des personnes | « Tolérance zéro » | Aucun projet n'ouvre s'il peut modifier une prescription sans double contrôle |
| Disponibilité | « Faible appétence » | Pas plus de 4 heures d'arrêt pour le service aux hôpitaux, 2 jours pour le site public |
| Données | « Nous protégeons les données » | Aucun export de dossiers de santé hors de la plateforme, sauf accord du DPO |
| Innovation | « Appétence modérée » | Un essai est permis sans données réelles, 90 jours, moins de 20 000 euros |

Un bon énoncé permet à un chef de projet de décider **seul** dans la plupart des cas. C'est son but. S'il faut quand même convoquer un comité, il est raté.

## 23.4 Qui peut accepter quoi

On complète par une règle de délégation. Elle relie le niveau de risque restant à la personne qui signe.

| Risque restant | Qui accepte | Durée au plus |
|---|---|---|
| Faible | Responsable de l'équipe | 12 mois |
| Modéré | Directeur du métier concerné | 12 mois |
| Élevé | Direction générale | 6 mois |
| Critique | Direction générale, avec information du conseil | 3 mois, et un plan |

Le RSSI ne figure nulle part dans la deuxième colonne. Il conseille, il alerte, il écrit son désaccord. Il n'accepte pas le risque d'un autre.

## 23.5 Des indicateurs qui sonnent avant

Un **indicateur clé de risque** mesure quelque chose qui bouge avant l'accident : nombre de correctifs critiques en retard, part des sauvegardes non testées, départs dans l'équipe d'exploitation, jours de trésorerie. On fixe un seuil d'alerte et un seuil d'action, avec une conséquence écrite. « Au-delà de 15 correctifs critiques en retard, on suspend les mises en production. »

La première fois que le seuil est dépassé, tout le monde regarde si la règle s'applique. Si l'on fait une exception ce jour-là sans la signer, le seuil est mort.

## 23.6 Revoir, surtout après un choc

L'appétence change. Une acquisition, une crise, un nouveau marché la déplacent. Juste après un incident, elle tombe brutalement, et l'on décide des mesures excessives. Six mois plus tard, on a oublié. On la revoit donc une fois par an, à froid, et l'on note ce qui a fait changer d'avis.
