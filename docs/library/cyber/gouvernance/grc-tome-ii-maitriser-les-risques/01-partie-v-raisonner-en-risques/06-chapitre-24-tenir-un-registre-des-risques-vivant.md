---
title: Chapitre 24 — Tenir un registre des risques vivant
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie V — Raisonner en risques
  - index.md
---

Il existe deux sortes de registres. Le premier est magnifique, avec 240 lignes, et se trouve dans un dossier que personne n'ouvre. Le second a 22 lignes et des ratures. On le regarde toutes les deux semaines. Un seul des deux gère des risques.

## 24.1 Une fiche par risque

Le chapitre 20 donne les colonnes. Une fiche plus complète accompagne les risques élevés. Elle tient sur une page.

| Rubrique | Exemple |
|---|---|
| **Énoncé** | En raison d'une sauvegarde unique chez l'hébergeur, une attaque contre lui pourrait nous priver de données pendant plus de 8 heures |
| **Propriétaire** | Directrice des opérations |
| **Objectif menacé** | Service aux 200 établissements |
| **Avant mesures** | Gravité 4, vraisemblance 3 : critique |
| **Mesures en place, et preuve** | Sauvegarde quotidienne ; dernier essai réussi le 4 novembre, 6 h 40 |
| **Aujourd'hui** | Gravité 4, vraisemblance 2 : élevé |
| **Mesures prévues** | Copie hors site chiffrée, 20 000 euros par an, fin mars |
| **Après** | Gravité 2, vraisemblance 2 : modéré |
| **Signal à surveiller** | Durée du dernier essai, état financier de l'hébergeur |
| **Décision** | Réduire. Comité du 12 décembre |
| **Prochaine revue** | 15 mars |

La ligne « mesures en place, et preuve » change tout. Sans preuve, on note comme si la mesure n'existait pas. Beaucoup de risques « modérés » redeviennent alors élevés, et c'est une information utile.

## 24.2 Animer la revue

Trente minutes toutes les deux semaines avec les propriétaires des risques en cours, une heure par trimestre pour l'ensemble. On ne relit pas tout. Trois questions suffisent pour chaque ligne : qu'est-ce qui a changé ? L'action avance-t-elle ? La note est-elle encore vraie ?

On laisse une trace des changements, avec la raison. « Passé de modéré à élevé le 3 mars : le fournisseur a perdu deux ingénieurs sur trois. » Dans un an, cette phrase vaudra plus que la couleur.

## 24.3 Propriétaire, et non porteur de valise

Le propriétaire d'un risque a le pouvoir d'agir dessus : un budget, des personnes, une décision. Un technicien n'est pas propriétaire de l'arrêt de la production. Il est responsable d'une action.

Quand personne ne veut d'un risque, on ne l'attribue pas au RSSI par défaut. On le monte d'un niveau. « Ce risque n'a pas de propriétaire » est une phrase que la direction générale règle en général en moins d'une minute.

## 24.4 Fermer, fusionner, ouvrir

On **ferme** un risque quand sa cause a disparu, pas quand l'action est faite. On **fusionne** ceux que règle la même décision. On **ouvre** une ligne après un incident, un projet, un changement de fournisseur, une alerte crédible ou une question d'un nouvel arrivant. Les nouveaux voient ce que les anciens ne voient plus.

Un registre sain reste à peu près de la même taille. S'il grossit sans cesse, on y range des tâches. S'il n'a pas bougé depuis un an, on l'a oublié.

## 24.5 Les risques émergents

Une petite liste à part accueille ce que l'on ne sait pas encore noter : un nouveau règlement, une technologie, une tension internationale, la migration de la cryptographie. On la relit deux fois par an et l'on se demande pour chaque ligne : « Que devrait-il se passer pour que cela devienne un vrai risque chez nous ? » La réponse donne le signal à surveiller.

## 24.6 Ce que l'auditeur y cherche

Il compare des dates. Un incident a eu lieu en juin. Le risque correspondant a-t-il bougé en juillet ? Il compare aussi avec le budget : les risques les plus hauts reçoivent-ils vraiment de l'argent ? Il regarde enfin qui signe les acceptations. Ces trois contrôles prennent vingt minutes et en disent plus que la lecture de la méthode.
