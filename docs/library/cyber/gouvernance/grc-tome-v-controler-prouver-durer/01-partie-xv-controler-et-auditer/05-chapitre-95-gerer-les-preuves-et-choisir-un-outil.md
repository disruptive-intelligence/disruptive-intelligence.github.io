---
title: Chapitre 95 — Gérer les preuves et choisir un outil
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XV — Contrôler et auditer
  - index.md
---

Trois semaines avant l'audit, tout s'arrête. On cherche des captures, on relance, on retrouve un procès-verbal sans date. L'auditeur reçoit 600 fichiers nommés « preuve_finale(2) ». L'an prochain, on recommencera. À moins de changer de méthode.

## 95.1 Ce qui fait une bonne preuve

Cinq qualités la définissent. Elle est **pertinente** : elle démontre ce que l'on affirme. **Complète** : on voit le périmètre. **Datée**. **Attribuée** : on sait d'où elle vient et qui l'a produite. **Intacte** : on peut montrer qu'elle n'a pas été modifiée.

| Affirmation | Preuve faible | Preuve solide |
|---|---|---|
| « Les accès sont revus » | Une capture d'écran | La liste avant, la liste après, les retraits, le signataire, la date |
| « Les sauvegardes marchent » | Un voyant vert | Le procès-verbal d'une restauration, avec la durée et l'anomalie rencontrée |
| « Les gens sont formés » | La présentation | Les présences, un exercice, ce qui a changé ensuite |
| « Les correctifs sont appliqués » | Une politique | L'extraction à trois dates, avec les exceptions |

Une anomalie dans une preuve la rend souvent plus crédible. Douze mois de résultats parfaits éveillent la curiosité.

## 95.2 Le registre des preuves

Pour chaque mesure, on fixe une seule fois : la preuve attendue, la source, la fréquence, le responsable, l'endroit, la durée de conservation. Le travail quotidien **produit** alors la preuve, au lieu de la fabriquer après coup. Un ticket bien rempli en est une. Un export automatique chaque premier lundi du mois aussi.

On limite les données personnelles. Une liste d'accès n'a pas besoin des dates de naissance. Une preuve contient parfois des secrets, comme des schémas ou des failles. On la montre à l'écran plutôt que de l'envoyer.

## 95.3 Ne jamais fabriquer

On peut avoir oublié une revue en mars. On l'écrit, on la fait en mai, on la date de mai. Antidater un document transforme un écart mineur en faute grave, et détruit la confiance dans tout le reste. Un bon auditeur pardonne un retard expliqué. Il ne pardonne pas une fausse date.

## 95.4 Quand passer à un outil de GRC

Le tableur convient longtemps. Il montre ses limites quand plusieurs personnes le modifient, quand les relances prennent une journée par semaine, quand on ne sait plus quelle version fait foi, ou quand cinq référentiels se croisent.

Un outil de GRC relie les exigences, les risques, les mesures, les preuves, les actions et les audits. Il ne crée aucun de ces éléments. Une entreprise qui n'a pas de registre à jour aura, après six mois de projet, un registre vide dans un beau logiciel.

On trouve des outils libres, comme **CISO Assistant** ou **eramba**, des plateformes d'automatisation de la conformité, et de grandes suites pour les groupes. Les noms changent. Les questions à poser restent.

## 95.5 Douze questions avant d'acheter

1. Quel problème précis doit disparaître ?
2. Combien de personnes l'utiliseront vraiment chaque semaine ?
3. Un responsable métier peut-il répondre en moins de deux minutes ?
4. Peut-on relier une preuve à plusieurs exigences ?
5. Les référentiels dont nous avons besoin existent-ils, à jour, en français ?
6. Peut-on ajouter nos propres mesures ?
7. Quelles connexions fonctionnent **aujourd'hui** avec nos systèmes ?
8. Que lit-il dans nos systèmes, avec quels droits ?
9. Où sont les données, et qui y accède ?
10. Comment récupère-t-on tout, dans un format lisible ?
11. Quel est le coût sur trois ans, avec le temps de paramétrage ?
12. Peut-on l'essayer trente jours avec un seul processus réel ?

La huitième question est la moins posée. Un outil qui automatise la conformité reçoit souvent des droits de lecture sur le cloud, l'annuaire et les postes. Il devient un fournisseur critique.

## 95.6 L'illusion du vert

Certains outils promettent « 94 % conforme ISO 27001 ». Ils ont vérifié ce qu'une machine peut vérifier : un réglage, une case. Ils ne savent pas si la direction décide, si l'analyse de risques a du sens, si les gens comprennent. On garde le pourcentage pour suivre les réglages. On ne le met pas dans un rapport au conseil sans expliquer ce qu'il compte.
