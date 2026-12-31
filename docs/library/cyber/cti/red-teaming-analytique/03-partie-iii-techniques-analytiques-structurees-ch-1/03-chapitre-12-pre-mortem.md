---
title: Chapitre 12 — Pre-mortem
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

## Synopsis

Gary Klein, 1998. Se projeter dans un futur où le plan a échoué, et travailler à rebours. L'inverse du planning optimiste.

Protocole en 6 étapes. Pourquoi ça fonctionne : contourne la dynamique de groupe qui inhibe la critique, force la spécificité (pas « ça pourrait mal tourner » mais « ça a mal tourné parce que... »), produit directement des indicateurs d'alerte précoce.

Applications cyber : pre-mortem du plan IR, d'une migration cloud, d'un programme de sensibilisation.

## Conduire la séance

1. L'animateur présente le plan en cinq minutes. Tout le monde le connaît déjà, mais cette lecture commune évite les malentendus.
2. Il annonce l'échec comme un fait : « Nous sommes le 15 juin. Le projet est un désastre. L'entreprise a perdu son principal client. »
3. Chacun écrit seul, en silence, les raisons de cet échec, pendant cinq à dix minutes.
4. On lit une raison par personne, en tournant, jusqu'à épuisement. Personne ne commente pour l'instant.
5. Le groupe rassemble les raisons proches et choisit les trois ou quatre plus sérieuses.
6. Pour chacune, on définit une action et un signal précoce, avec un responsable.

Une heure et demie suffit. Le silence de la troisième étape est indispensable. Si l'on parle tout de suite, la première idée attire toutes les autres.

## Pourquoi le passé change la conversation

La phrase « que pourrait-il se passer ? » appelle des réponses prudentes et générales. La phrase « voici ce qui s'est passé, expliquez-le » transforme chacun en enquêteur. Critiquer le projet n'est plus un manque de loyauté, puisque l'échec est donné dans l'énoncé. Gary Klein, qui a popularisé la méthode, insiste sur cet effet social autant que sur la qualité des idées.[^klein] Les personnes qui savaient déjà quelque chose obtiennent enfin une raison acceptable de le dire.

## Exemple : une migration de messagerie

Six mois plus tard, la migration a échoué. Pourquoi ? Les réponses arrivent vite. Les imprimantes utilisaient un ancien protocole que l'on a coupé sans le savoir. La direction a exigé une exception pour un assistant, et cette exception a servi de porte à un attaquant. Les archives d'un procès n'ont pas été reprises. Le support, prévu pour vingt appels par jour, en a reçu quatre cents.

Aucune de ces réponses n'était un secret. Aucune ne figurait dans l'analyse des risques, qui contenait « résistance au changement : modérée ». Comparez toujours les deux documents : l'écart entre un pre-mortem et le registre officiel mesure ce que l'organisation sait et n'écrit pas.

Une précaution s'impose. Le pre-mortem produit volontiers des dizaines de causes. Limitez les actions à quatre. Le but est d'améliorer le plan, non de prouver qu'il fallait rester immobile.

> **🪞 MIRRORGATE — Épisode 12 :** Pre-mortem du PCA. Postulat : « Ransomware, 80 % du parc chiffré, sauvegardes incluses. 3 semaines plus tard, production pas reprise. Pourquoi ? » Les réponses convergent : sauvegardes jamais testées, PCA ne couvre pas la perte simultanée AD + messagerie, personne ne sait qui décide l'arrêt OT. Diane : « Tout ce que vous venez de dire était déjà vrai hier. Le pre-mortem vous a juste donné la permission de le formuler. »

[^klein]: G. Klein, [Performing a Project Premortem](https://hbr.org/2007/09/performing-a-project-premortem), *Harvard Business Review*, septembre 2007.

---
