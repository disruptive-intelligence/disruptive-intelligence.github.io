---
title: 'Chapitre 4 — Gouvernance opérationnelle : comités, rôles et reporting'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie I — Gouvernance de la sécurité
  - index.md
---

## 4.1 Le comité de sécurité

Le comité de sécurité est l'instance de pilotage. Le RSSI l'anime. Le DSI y apporte les moyens, le DPO le regard sur les données personnelles, les représentants des métiers les besoins, et la direction l'arbitrage. Sans ce dernier membre, le comité devient une réunion d'information : on y constate les problèmes sans pouvoir les trancher. Sa fréquence est mensuelle pendant la phase de construction, puis trimestrielle quand le programme est stabilisé.

L'ordre du jour type tient en sept points :

1. revue des risques : évolutions du registre, nouveaux risques ;
2. incidents : résumé, enseignements, actions correctives ;
3. indicateurs du tableau de bord (Ch.9) ;
4. avancement du plan de traitement des risques ;
5. budget : consommé, engagé, demandé ;
6. exceptions : nouvelles, expirées, à renouveler ;
7. sujets à arbitrer.

Le septième point est la raison d'être de la réunion. On le prépare par écrit, avec une question fermée, deux options chiffrées et une recommandation. Si le comité passe quarante-cinq minutes sur les indicateurs et cinq sur les arbitrages, l'ordre est à inverser. Chaque séance produit un relevé de décisions d'une page, avec un responsable et une échéance par ligne. Ce relevé est aussi une preuve : il montre à un auditeur, à l'ANSSI ou à un juge que les risques étaient connus et que quelqu'un a décidé.

## 4.2 Le reporting au COMEX

Le reporting stratégique suit une règle d'or : pas de CVE, pas de CVSS, pas de jargon. Il tient en deux ou trois pages et comporte quatre éléments :

- **trois à cinq indicateurs clés**, avec leur tendance et l'objectif visé ;
- **les risques majeurs**, exprimés en conséquences pour l'activité : perte de chiffre d'affaires, amende, départ de clients, arrêt de service ;
- **le coût du traitement** face au coût de l'incident ;
- **les décisions demandées** : budget, arbitrage, acceptation d'un risque.

La fréquence normale est trimestrielle, avec une alerte immédiate en cas d'incident significatif. Le reporting doit rester honnête, y compris quand les nouvelles sont mauvaises. Un tableau toujours vert perd sa crédibilité au premier incident, et le RSSI avec lui. Il est plus utile de montrer un indicateur rouge accompagné d'un plan que de le retirer de la présentation.

Il est aussi utile d'expliquer ce que l'on ne sait pas. « Nous n'avons pas de visibilité sur les sites industriels » est une information stratégique. La taire revient à laisser la direction croire que tout est couvert.

## 4.3 Fil rouge — COMPLIANCE : la gouvernance installée

> **📊 COMPLIANCE — Épisode 2**
>
> Marine installe la gouvernance pendant les deux premiers mois. Elle rédige une PSSI de quinze pages, que le directeur général signe, et lance un comité de sécurité mensuel avec le DSI, le DPO nouvellement désigné, le directeur R&D et le directeur commercial. Le RACI de la sécurité est défini.
>
> Le premier reporting au COMEX tient en deux pages : trois risques rouges, douze mesures essentielles non mises en œuvre, un taux de clic de 34 % au premier test de phishing, et un hébergeur qui n'est pas certifié HDS. La direction débloque le budget de 400 K€.

## 4.4 Répartir les rôles : le RACI et ses pièges

Une matrice RACI croise les activités et les acteurs. Pour chaque activité, elle indique qui réalise (*Responsible*), qui rend des comptes et décide (*Accountable*), qui est consulté avant (*Consulted*) et qui est informé après (*Informed*). Une seule règle est absolue : **un seul A par ligne**. Deux personnes responsables en dernier ressort, c'est personne.

| Activité | Direction | RSSI | DSI | DPO | Métier | Achats |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Approuver la PSSI | A | R | C | C | C | I |
| Conduire l'analyse de risques | I | A/R | C | C | R | I |
| Accepter un risque résiduel | A | C | C | C | R | I |
| Appliquer les correctifs | I | C | A/R | I | C | — |
| Classer les données | I | C | C | C | A/R | — |
| Évaluer un fournisseur critique | I | R | C | C | C | A |
| Notifier une violation à la CNIL | A | C | C | R | I | — |
| Homologuer un système | A | R | R | C | C | I |

Trois pièges reviennent. Le RSSI apparaît en A partout, signe que l'organisation lui a délégué des décisions qui ne lui appartiennent pas, comme l'acceptation des risques. Les métiers n'apparaissent nulle part, et la sécurité reste une affaire d'informaticiens. La matrice est dessinée puis jamais relue, alors que les personnes et les équipes ont changé. On la vérifie en la confrontant à un cas réel : au dernier incident, qui a réellement décidé ?

---
