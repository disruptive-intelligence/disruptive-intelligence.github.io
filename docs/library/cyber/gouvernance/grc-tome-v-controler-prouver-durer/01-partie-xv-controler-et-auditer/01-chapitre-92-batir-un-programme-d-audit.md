---
title: Chapitre 92 — Bâtir un programme d'audit
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XV — Contrôler et auditer
  - index.md
---

« On audite tout, tous les ans. » Cette phrase rassure dans une salle de réunion. Dans les faits, elle produit trente rapports identiques, des équipes lassées et un entrepôt que personne n'a visité depuis sa construction.

## 92.1 Les trois sortes d'audit

L'audit **interne** est commandé par l'organisation pour elle-même. L'audit de **seconde partie** est mené par un client chez son fournisseur, ou l'inverse. L'audit de **tierce partie** est réalisé par un organisme indépendant, souvent pour une certification.

La norme **ISO 19011** donne les lignes directrices communes à tous les systèmes de management. Sa quatrième édition est parue en mai 2026. Elle développe les audits à distance et aborde l'usage de l'intelligence artificielle[^c92-19011]. Elle conseille, elle ne certifie pas.

## 92.2 Construire l'univers d'audit

On liste d'abord ce que l'on **pourrait** auditer : processus, sites, systèmes, fournisseurs, obligations. Puis on note chaque élément sur quatre critères.

| Élément | Enjeu | Changement récent | Dernier audit | Incidents | Priorité |
|---|:---:|:---:|:---:|:---:|---|
| Gestion des accès | 4 | 3 | 1 an | 2 | **Cette année** |
| Hébergeur | 4 | 4 | Jamais | 1 | **Cette année** |
| Entrepôt de Lille | 2 | 4 | Jamais | 0 | **Cette année** |
| Formation | 2 | 1 | 1 an | 0 | Dans 2 ans |
| Cryptographie | 3 | 1 | 2 ans | 0 | L'an prochain |

L'entrepôt n'a pas un enjeu énorme. Il n'a jamais été vu, et il vient de changer de logiciel. Le « jamais » pèse lourd dans la balance.

Sur **trois ans**, tout le périmètre d'un système certifié doit avoir été couvert. Ce qui est vital revient chaque année. On garde enfin un cinquième du temps pour l'imprévu : un incident, une plainte, une question du conseil.

## 92.3 Dimensionner

Un audit de processus demande en général deux à cinq jours, dont la moitié hors des entretiens. On compte la préparation, les vérifications, la rédaction, la restitution et le suivi. Annoncer « une journée » pour un sujet complexe, c'est annoncer que l'on ne regardera pas.

## 92.4 Choisir l'auditeur

Trois qualités comptent : l'**indépendance** envers le sujet, la **compétence** technique ou métier, et la capacité à écouter. Il est rare de les réunir chez une seule personne. On travaille à deux : un auditeur formé à la méthode, un expert qui comprend le sujet. L'expert apporte des réponses, l'auditeur pose la question naïve. Elle est souvent la meilleure.

Une petite entreprise forme trois salariés volontaires, de services différents. Deux jours de formation, un premier audit accompagné. Un comptable fait un excellent auditeur des accès. Il a l'habitude de chercher ce qui manque.

## 92.5 Le dossier de mission

Une page, envoyée au moins deux semaines avant : le but, le périmètre, les critères (c'est-à-dire la règle à laquelle on compare), les dates, les personnes à rencontrer, les documents souhaités, le mode de restitution. On appelle ensuite le responsable pour répondre à la question qu'il n'osera pas écrire : « Qu'est-ce que je risque ? »

La réponse honnête est : « Un plan d'action, avec votre accord sur les dates. Et s'il y a quelque chose de grave, vous le saurez avant tout le monde. »

## 92.6 Juger le programme

Un bon programme change des choses. Chaque année, on regarde la part des constats corrigés à temps, les constats qui reviennent, les incidents survenus sur un sujet audité peu avant, et l'avis des audités. Un audit qui n'a rien trouvé depuis trois ans dans le même domaine mérite un autre auditeur.

[^c92-19011]: ISO, [ISO 19011:2026](https://www.iso.org/standard/88984.html), mai 2026 ; sur les évolutions, [synthèse de FSNS](https://fsns.com/iso-19011/).
