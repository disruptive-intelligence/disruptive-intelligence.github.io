---
title: Chapitre 3 — Qui décide quoi
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie I — Le métier de décideur
  - index.md
---

## 3.1 Le jour où personne n'est responsable

Le 14 mai 2021, le service public de santé irlandais (HSE) est paralysé par le rançongiciel Conti. L'enquête indépendante confiée au cabinet PwC relève que l'organisation, qui emploie plus de 130 000 personnes, n'avait pas de directeur de la sécurité de l'information ni de « responsable unique » du sujet au niveau de la direction[^c3-stack].

Le plus instructif se trouve dans le rapport du contrôleur des comptes irlandais. Le risque était connu. Il figurait au registre des risques de l'organisation, revu régulièrement par le conseil d'administration. Le comité d'audit avait reçu un exposé sur la cybersécurité en février 2020, puis en mars 2021, deux mois avant l'attaque. Des audits internes de 2018 et de 2019 signalaient des serveurs obsolètes et l'absence de politique de sauvegarde achevée, et leurs recommandations avaient été acceptées[^c3-cag].

Tout le monde savait, et chacun avait fait sa part de papier. Aucune personne n'avait à la fois le mandat, l'argent et l'obligation de rendre compte du résultat.

![Façade du Dr Steevens' Hospital à Dublin](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-03-hse.webp)

*L'ancien hôpital Dr Steevens, à Dublin, siège du service de santé irlandais. Crédit : 瑞丽江的河水, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Dr._Steevens%27_Hospital_-_2025-06-28.jpg), CC BY-SA 4.0.*

## 3.2 Les quatre rôles d'une décision

Pour chaque décision importante, on nomme quatre rôles. Celui qui **propose** prépare les options. Celui qui **décide** tranche, et il est seul. Ceux qui sont **consultés** donnent un avis avant. Ceux qui sont **informés** l'apprennent après. Une matrice dite RACI formalise cette répartition ; le GRC la présente. Voici ce que Sofia Renard a fait valider.

| Décision | Propose | Décide | Consultés |
|---|---|---|---|
| Niveau de risque accepté par l'entreprise | Directrice cybersécurité | Comité de direction | Finance, juridique, production |
| Budget annuel de sécurité | Directrice cybersécurité | Direction générale | Finance, DSI |
| Couper une ligne de production pendant une attaque | Astreinte sécurité | Directeur de production, ou son suppléant nommé | DSI |
| Isoler un poste ou un compte suspect | Analyste | Analyste, sans demander | — |
| Dérogation à une règle, moins de six mois | Demandeur | Directrice cybersécurité | Propriétaire de l'application |
| Dérogation au-delà de six mois ou sur un système vital | Demandeur | Comité de direction | Directrice cybersécurité |
| Choix d'un prestataire de surveillance | Directrice cybersécurité | Direction générale | Achats, DSI, juridique |

Deux lignes méritent l'attention. L'analyste isole un poste **sans demander**, parce qu'à trois heures du matin une autorisation tardive coûte plus cher qu'un faux positif. Et la production garde la main sur ses lignes, parce qu'un arrêt mal conduit peut blesser quelqu'un.

## 3.3 À qui rattacher le responsable de la sécurité

Le **RSSI** est le responsable de la sécurité des systèmes d'information ; certaines entreprises disent directeur cybersécurité ou CISO. Son rattachement hiérarchique fait débat depuis vingt ans.

| Rattaché à | Avantage | Risque |
|---|---|---|
| La direction informatique (DSI) | Proche des équipes qui appliquent les mesures | Son chef arbitre entre délai d'un projet et sécurité, et il est juge et partie |
| La direction générale | Poids dans les arbitrages, vue d'ensemble | Peut se couper du terrain s'il n'y travaille plus |
| La direction des risques ou le secrétariat général | Langage commun avec l'audit et l'assurance | Éloigné de la technique et des moyens |
| La direction financière | Accès au budget | Sécurité vue comme un coût à réduire |

L'étude du CLUSIF de 2020, déjà ancienne, comptait 56 % de RSSI rattachés à la direction générale et 31 % à la DSI dans les entreprises interrogées[^c3-clusif]. Aucune place n'est bonne en soi. Trois droits comptent davantage que la case sur l'organigramme : **parler à la direction générale sans passer par son chef**, **faire consigner un désaccord**, **disposer d'un budget propre**. Un RSSI placé à la DSI avec ces trois droits vaut mieux qu'un directeur rattaché au sommet et que personne ne reçoit.

## 3.4 La lettre de mission

Une ligne comme « nous mettre à niveau » prépare une déception. Avant d'accepter le poste, ou dans le premier mois, on obtient une page signée : périmètre (les usines sont-elles comprises ? les filiales ?), décisions autorisées seul, moyens, personne à qui l'on rend compte et à quel rythme, et ce qui sera considéré comme une réussite dans un an.

Le moment où l'on négocie cette page est celui où l'on a le plus de poids. Six mois plus tard, la discussion portera sur les reproches.

[^c3-stack]: The Stack, [PwC HSE hack post-incident report](https://thestack.technology/pwc-hse-hack-post-incident-report/), décembre 2021.
[^c3-cag]: Comptroller and Auditor General (Irlande), [Financial impact of cyber security attack](https://www.audit.gov.ie/en/find-report/publications/2022/12-financial-impact-of-cyber-security-attack.pdf), 2022, paragraphes 12.23 à 12.26.
[^c3-clusif]: Solutions Numériques, [Le RSSI s'impose dans les organisations](https://www.solutions-numeriques.com/le-rssi-simpose-dans-les-organisations-etude-mips-2020-du-clusif/), d'après l'étude MIPS 2020 du CLUSIF.

---
