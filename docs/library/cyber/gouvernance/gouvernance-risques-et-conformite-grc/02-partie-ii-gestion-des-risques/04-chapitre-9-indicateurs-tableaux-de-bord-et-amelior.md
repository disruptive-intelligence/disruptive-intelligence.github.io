---
title: Chapitre 9 — Indicateurs, tableaux de bord et amélioration continue
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie II — Gestion des risques
  - index.md
---

## 9.1 Les KPIs sécurité

Un indicateur n'a d'intérêt que s'il peut déclencher une décision. Avant d'en créer un, on se demande ce que l'on fera s'il passe au rouge. Si la réponse est « rien », on l'abandonne.

**Les indicateurs opérationnels** servent au RSSI et à l'équipe sécurité, chaque semaine :

- nombre d'incidents par niveau de gravité ;
- MTTD, le temps moyen de détection, et MTTR, le temps moyen de réponse ;
- part des correctifs appliqués dans les délais fixés par la politique ;
- vulnérabilités exploitées ou prioritaires encore ouvertes, et leur ancienneté ;
- couverture de l'EDR, rapportée au nombre réel de machines de l'inventaire ;
- alertes en attente au SOC.

**Les indicateurs de conformité** servent aux auditeurs et au suivi interne, chaque mois :

- part des mesures de la déclaration d'applicabilité effectivement en place, sur les 78 applicables chez Néoforma ;
- avancement du plan de traitement des risques ;
- non-conformités ouvertes ;
- exceptions arrivant à échéance.

**Les indicateurs humains** accompagnent la sensibilisation, en continu :

- taux de clic aux simulations de phishing, par direction et dans le temps ;
- taux de signalement des courriels suspects, aussi important que le précédent ;
- formations obligatoires suivies ;
- incidents signalés par les utilisateurs.

## 9.2 Les 3 dashboards

Le **tableau de bord opérationnel** s'adresse au RSSI et à son équipe, chaque semaine. Il contient les indicateurs détaillés, les incidents en cours, les vulnérabilités et les alertes.

Le **tableau de bord stratégique** s'adresse au COMEX, chaque trimestre. Il se limite à trois à cinq indicateurs avec leur tendance, aux risques majeurs exprimés en conséquences pour l'activité, au budget consommé et aux décisions demandées. Le jargon en est absent.

Le **tableau de bord de conformité** s'adresse aux auditeurs et aux régulateurs, avant un audit. Il présente la part de mesures en place, les écarts, l'avancement du plan et les preuves disponibles.

Les trois puisent dans les mêmes données. Quand le tableau stratégique annonce 95 % de postes protégés et le tableau opérationnel 80 %, l'écart vient en général du dénominateur : dans un cas on divise par le parc connu de l'outil, dans l'autre par l'inventaire. On écrit donc la définition exacte de chaque indicateur, sa source et son mode de calcul, et l'on ne la change pas en cours d'année.

## 9.3 Les indicateurs qui trompent

Un indicateur devient un objectif, et un objectif se contourne. Un taux de clic au phishing baisse mécaniquement si les simulations sont plus faciles à reconnaître. Un délai moyen de réponse s'améliore si l'on ferme les tickets sans les traiter. Une moyenne masque les cas extrêmes : appliquer 98 % des correctifs dans les délais est excellent, sauf si les 2 % restants sont les serveurs exposés à Internet.

Trois précautions limitent ces effets. On associe toujours deux indicateurs qui se contrôlent mutuellement, comme le taux de clic et le taux de signalement. On regarde la queue de distribution, c'est-à-dire les plus anciens, les plus exposés, les plus critiques, et pas seulement la moyenne. Et l'on vérifie de temps en temps la donnée à la source, sur un échantillon.

## 9.4 L'amélioration continue

Le cycle PDCA donne le rythme : on décide d'une amélioration, on la met en œuvre, on mesure, on corrige. Dans un SMSI, la **revue de direction** est le moment où la boucle se referme, au moins une fois par an. On y examine les résultats des audits, les incidents, l'évolution des risques, le retour des parties intéressées et l'état des actions décidées la fois précédente. On en sort avec des décisions, pas avec un compte rendu d'activité.

L'homologation connaît un équivalent. Le guide de l'ANSSI recommande une revue annuelle de l'ensemble des systèmes d'information, homologués ou non, présidée par l'autorité d'homologation ou son délégué (Ch.15). Les deux réunions peuvent être fusionnées, à condition que l'ordre du jour couvre les deux besoins.

---
