---
title: Annexe E — Templates SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

Ces modèles se copient et s'adaptent. Leur intérêt n'est pas la mise en page, mais les rubriques que l'on aurait tendance à oublier sous pression : ce qui n'a pas été vérifié, ce que l'on ne sait pas, et à qui revient la suite.

## Template ticket d'incident

```text
TICKET n° [numéro] — [TITRE COURT]
Sévérité : [critique / haute / moyenne / basse]
Statut : [ouvert / en cours / escaladé / clos]
Verdict : [VP / BTP / FP / indéterminé]

RÉSUMÉ (2 lignes)
[quoi — qui — quand]

CONTEXTE
  Règle : [nom, technique ATT&CK]
  Machine : [nom, rôle, importance]
  Utilisateur : [nom, service, niveau de droits]

FAITS (heures UTC)
  [heure — source — événement — requête utilisée]

ANALYSE
  Hypothèses testées : [retenue, écartées]
  Ce qui confirme / ce qui contredit : [données]
  Non vérifié : [ce qui manque]

ACTIONS MENÉES
  [action — heure — résultat vérifié]

RESTE À FAIRE
  [action — responsable — délai]

ANALYSTE : [nom]    DATE : [date]
```


## Template SITREP d'escalade

```text
POINT DE SITUATION — [ORGANISATION] — [SÉVÉRITÉ]
Heure : [UTC]    Analyste : [nom]    Point n° [x]

QUOI     : [2 phrases]
QUAND    : [dates clés]
QUI      : [comptes et machines]
FAIT     : [actions menées]
À FAIRE  : [actions demandées, et à qui]
INCONNU  : [ce que l'on ne sait pas encore]

Prochain point : [heure]
```


## Modèle de passage de consignes

```text
CONSIGNES — quart [horaire] du [date]

EN COURS   : [ticket — où j'en suis — prochaine étape]
À SURVEILLER : [machine, compte, adresse — pourquoi — jusqu'à quand]
PANNES     : [source muette, outil dégradé — depuis quand]
PRÉVU      : [scan, déploiement, test d'intrusion — horaires, adresses]
ATTENTE    : [réponse de qui, sur quoi]
CONTACTS   : [astreinte du jour]
```


---
