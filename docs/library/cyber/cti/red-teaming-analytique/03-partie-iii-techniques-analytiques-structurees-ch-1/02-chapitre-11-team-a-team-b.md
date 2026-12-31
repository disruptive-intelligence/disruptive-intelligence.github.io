---
title: Chapitre 11 — Team A / Team B
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

## Synopsis

Protocole complet. Variantes : hypothèse imposée vs. libre. Applications : évaluation de la posture, attribution d'un incident, choix stratégique. Le cas historique Team B (1976) — succès (biais révélés), excès (sur-estimation idéologique), leçons.

## Le déroulement

Deux équipes reçoivent la même question et, autant que possible, les mêmes données. Elles travaillent séparément. Chacune produit une analyse écrite, puis la présente. Une troisième personne, ou un petit jury, interroge les deux et rédige la synthèse. Le débat oral dure rarement plus de deux heures. L'essentiel s'est joué pendant l'écriture séparée, car aucune des deux équipes n'a pu s'aligner sur l'autre.

La variante dépend du but. Avec une **hypothèse imposée**, on demande à l'équipe B de défendre une thèse précise : « L'attaquant est encore présent. » On cherche alors la meilleure version d'une idée négligée. Avec une **hypothèse libre**, on laisse chaque équipe conclure seule. Si elles parviennent au même résultat par deux chemins différents, la confiance augmente. Si elles divergent, le désaccord indique l'information qui manque.

## 1976 : une réussite de méthode, un résultat discutable

En 1976, la CIA accepte qu'un groupe d'experts extérieurs réexamine son évaluation des forces soviétiques, jugée trop prudente. Cette équipe B dispose des mêmes informations et parvient à des conclusions beaucoup plus alarmantes. Elle signale à juste titre que les analystes projettent parfois leur propre logique sur l'adversaire. Plusieurs de ses affirmations se sont pourtant révélées excessives, comme des historiens l'ont montré après la guerre froide.[^teamb]

Le défaut se trouvait dans la composition de l'équipe : ses membres partageaient tous déjà la conclusion attendue. Une équipe B choisie pour son opinion n'est plus un test, c'est un second lobby. Mélangez donc les convictions à l'intérieur de *chaque* équipe, et choisissez un arbitre qui n'a pas demandé l'exercice pour obtenir une réponse précise.

## Utiliser le désaccord

La synthèse ne coupe pas la poire en deux. Elle répond à trois questions. Sur quels faits les équipes sont-elles d'accord ? Quel point précis explique leur divergence ? Quelle vérification les départagerait ? Il arrive souvent que tout un débat stratégique repose sur une donnée que l'on peut obtenir en deux jours, comme le nombre réel de comptes de prestataires actifs. Deux analyses brillantes conduisent alors à une tâche très simple, et c'est une excellente nouvelle.

> **🪞 MIRRORGATE — Épisode 11 :** Team A vs. Team B sur OTIS Maintenance. Team A (RSSI) : « Risque géré. » Team B (Thomas) : « VPN permanent, postes non monitorés, 3 techniciens avec droits AD excessifs. » Le DG : « Depuis quand a-t-on ces informations ? » — « Depuis toujours. Personne ne les avait rassemblées. »

[^teamb]: Wikipédia (en), [Team B](https://en.wikipedia.org/wiki/Team_B).

---
