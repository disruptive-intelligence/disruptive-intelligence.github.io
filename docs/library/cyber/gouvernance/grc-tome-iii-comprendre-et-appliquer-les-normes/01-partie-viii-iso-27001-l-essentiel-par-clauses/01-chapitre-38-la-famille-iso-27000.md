---
title: Chapitre 38 — La famille ISO 27000
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

Un client écrit à Néoforma : « Merci de confirmer votre conformité ISO 27002. » La phrase paraît banale, et pourtant elle n'a pas de réponse. Personne n'est certifié ISO 27002. Le client voulait sans doute parler d'ISO 27001. Savoir qui fait quoi dans cette famille évite de promettre une chose impossible, ou d'acheter quatre normes quand deux suffisent.

## 38.1 Ce que fabrique l'ISO, et ce qu'elle ne fait pas

L'**ISO** est une organisation internationale qui publie des normes, c'est-à-dire des documents décrivant une bonne façon de faire, adoptés par consensus entre les organismes nationaux. Pour la sécurité de l'information, elle travaille avec l'IEC, son équivalent pour l'électrotechnique. Voilà pourquoi on lit « ISO/IEC 27001 ». En France, l'**AFNOR** participe aux travaux et vend les normes.

L'ISO ne certifie personne. Elle écrit la règle, et s'arrête là. Un **organisme de certification** vient vérifier que l'entreprise la respecte. Cet organisme est lui-même surveillé par un **organisme d'accréditation**, le Cofrac en France. Un certificat sans accréditation n'a donc que la valeur de la signature qui figure en bas. Avant d'en accepter un, on cherche le logo de l'accréditeur et on vérifie que le certificat figure bien sur le site de celui qui l'a émis.

Une norme ISO est volontaire. Elle devient obligatoire dans deux cas : un contrat l'impose, ou une loi y renvoie. L'hébergement de données de santé en est l'exemple français, puisque la certification HDS s'appuie sur ISO 27001 (chapitre 86).

Enfin, ces documents sont payants et protégés. On ne recopie pas une norme dans sa politique, et on ne la diffuse pas à toute l'entreprise avec un seul exemplaire. Ce cours explique les exigences avec ses propres mots. Pour un projet de certification, il faut acheter le texte.

## 38.2 Exigence ou conseil : la distinction qui commande tout

Dans cette famille, les documents se rangent en deux groupes. Les **normes d'exigences** disent ce qu'il faut faire. Le verbe anglais est *shall*, traduit par « doit ». On peut être audité et certifié sur elles. Les **lignes directrices** disent comment on pourrait s'y prendre. Le verbe est *should*, « il convient de ». On peut s'en inspirer, jamais être certifié dessus.

ISO/IEC 27001 appartient au premier groupe, ISO/IEC 27002 au second. La première contient une annexe A, qui liste 93 mesures en une phrase chacune. La seconde consacre une à trois pages à chacune de ces mesures. L'auditeur vous juge sur la première, et votre équipe travaille avec la seconde ouverte à côté.

| Norme | Nature | À quoi elle sert |
|---|---|---|
| **27000:2026** | Vue d'ensemble | Présente la famille et ses concepts |
| **27001:2022** | **Exigences, certifiable** | Bâtir et faire vivre un système de management de la sécurité |
| **27002:2022** | Conseils | Expliquer les 93 mesures (chapitres 46 à 54) |
| **27003** | Conseils | Aider à mettre en œuvre 27001 |
| **27004** | Conseils | Mesurer l'efficacité |
| **27005:2022** | Conseils | Gérer les risques (chapitre 26) |
| **27006-1** | Exigences pour les certificateurs | Encadrer ceux qui auditent, durées d'audit comprises |
| **27007, 27008** | Conseils | Auditer le système et les mesures |
| **27017:2026, 27018:2025** | Conseils | Cloud, et données personnelles dans le cloud public |
| **27031:2025** | Conseils | Préparer l'informatique à la continuité |
| **27035** (plusieurs parties) | Conseils | Gérer les incidents |
| **27036** (plusieurs parties) | Conseils | Sécuriser les relations avec les fournisseurs |
| **27701:2025** | **Exigences, certifiable** | Management de la vie privée (chapitre 56) |

L'année compte autant que le numéro. Un certificat établi sur ISO 27001:2013 n'a plus de valeur depuis la fin de la période de transition, le 31 octobre 2025. Et une politique qui cite les « 114 mesures » a été écrite pour l'ancienne version.

## 38.3 Ce qui a changé récemment

La famille bouge plus vite qu'on ne le croit. ISO/IEC 27000 a été refondue en juillet 2026. Son titre mentionne maintenant la cybersécurité et la protection de la vie privée, et chaque norme peut désormais porter ses propres définitions au lieu de dépendre d'un glossaire unique[^c38-27000]. Cette édition ne modifie aucun certificat existant. Elle annonce surtout que 27001 et 27002 seront alignées progressivement.

ISO/IEC 27017, le guide pour le cloud, n'avait pas bougé depuis 2015 et parlait encore le langage de l'ancienne 27002. Sa deuxième édition est sortie le même mois[^c38-27017]. ISO/IEC 27701, sur la vie privée, est devenue autonome en octobre 2025.

ISO/IEC 27001 elle-même reste dans sa version de 2022, complétée en 2024 par un court amendement sur le changement climatique. Aucune nouvelle édition n'est en vigueur au 2 janvier 2027. Si un vendeur vous parle d'une « 27001:2026 », demandez-lui la référence au catalogue de l'ISO.

## 38.4 Le SMSI, une idée simple derrière un sigle

ISO 27001 ne demande pas d'être sûr. Elle demande de **gérer** sa sécurité, grâce à un système de management de la sécurité de l'information, ou **SMSI**. Le mot « système » ne désigne pas un logiciel. C'est l'ensemble des décisions, des personnes, des habitudes et des traces qui font que la sécurité ne dépend pas de la bonne volonté d'une seule personne.

Comparons deux restaurants. Dans le premier, le chef est soigneux et surveille les frigos lui-même. Dans le second, quelqu'un relève la température deux fois par jour, note le résultat, sait quoi faire si elle dépasse 4 °C, et le gérant regarde le cahier chaque mois. Le premier cuisine peut-être mieux. Le second continue de bien fonctionner quand le chef est en vacances. ISO 27001 certifie le second.

Cette idée explique aussi la limite du certificat. Il atteste que l'entreprise sait décider, vérifier et corriger. Il ne dit pas qu'elle a pris les bonnes décisions à votre goût, ni que le service que vous achetez est dans le périmètre.

## 38.5 Une ossature commune à toutes les normes de management

ISO 27001 partage sa structure avec la qualité (9001), l'environnement (14001), la continuité (22301) et l'intelligence artificielle (42001). On y retrouve les mêmes sept clauses, de 4 à 10, dans le même ordre : contexte, direction, planification, moyens, fonctionnement, évaluation, amélioration.

Cette ossature est un cadeau pour qui arrive dans une entreprise déjà certifiée sur la qualité. La gestion des documents, l'audit interne, la revue de direction et le traitement des écarts existent déjà. Il serait absurde de les réinventer sous un autre nom. Le chapitre 67 montre comment n'en avoir qu'un seul jeu.

Chez Néoforma, Marine découvre que le service qualité tient un tableau des non-conformités depuis six ans, avec un rituel mensuel qui fonctionne. Elle y ajoute une colonne « sécurité ». C'est la décision la plus rentable de son premier trimestre.

[^c38-27000]: DQS, [ISO/IEC 27000:2026 released](https://www.dqsglobal.com/en/explore/blog/iso-iec-27000-2026-released), juillet 2026 ; fiche ISO [ISO/IEC 27000:2026](https://www.iso.org/standard/27000).
[^c38-27017]: IEC, [ISO/IEC 27017:2026](https://webstore.iec.ch/en/publication/115400), 2e édition, 27 juillet 2026.
