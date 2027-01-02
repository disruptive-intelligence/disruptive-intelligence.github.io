---
title: 'Chapitre 57 — ISO 42001 et EN 18286 : l''intelligence artificielle'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Deux documents au numéro proche circulent dans les appels d'offres, et on les confond déjà. L'un organise l'entreprise. L'autre a été écrit pour aider à respecter la loi européenne.

## 57.1 ISO 42001, gérer l'IA comme on gère la sécurité

ISO/IEC 42001, publiée en décembre 2023, est la première norme certifiable sur le management de l'intelligence artificielle. Elle a été reprise comme norme européenne en mars 2026 sous le nom EN ISO/IEC 42001:2026, sans changement des exigences techniques[^c57-lrqa].

Elle s'adresse à toute organisation qui développe, fournit ou utilise des systèmes d'IA. Sa structure est celle d'ISO 27001, avec une annexe de mesures : politique, rôles, ressources, évaluation des effets, cycle de vie, données, information des personnes, usage, relations avec les tiers.

Sa vraie nouveauté est l'**évaluation d'impact du système d'IA**. Une analyse de risques classique demande : que pouvons-nous perdre ? Ici, on demande aussi : que peut-il arriver aux personnes et à la société ? Un outil de tri des candidatures qui fonctionne parfaitement pour l'entreprise peut écarter, sans raison, des femmes revenues d'un congé parental. Le risque ne figure pas dans le tableau de l'informatique. Il existe pourtant.

## 57.2 EN 18286, la norme écrite pour le règlement européen

Le règlement européen sur l'IA récompense un type précis de document : les **normes harmonisées**. Quand la référence d'une telle norme est publiée au Journal officiel de l'Union, celui qui la respecte bénéficie d'une **présomption de conformité** pour les exigences couvertes. C'est à l'autorité de démontrer le contraire.

ISO 42001 n'a pas été commandée dans ce but, et elle ne donne pas cette présomption. EN 18286, publiée en juillet 2026, traite du système de management de la qualité que l'article 17 impose aux **fournisseurs** de systèmes à haut risque[^c57-sgs]. Au moment de la source consultée, elle n'avait pas encore été citée au Journal officiel. Aucune norme ne donnait donc la présomption à cette date. Il faut vérifier ce point avant de l'écrire dans une offre.

## 57.3 Laquelle pour qui ?

| Situation | Ce qui aide le plus |
|---|---|
| On utilise des assistants du marché | Une politique, un inventaire, des règles sur les données (chapitre 34). Aucune norme à certifier |
| On intègre de l'IA dans un produit vendu à des entreprises | ISO 42001, pour rassurer et s'organiser |
| On fournit un système à haut risque en Europe | EN 18286, le règlement lui-même, puis ISO 42001 en complément |
| On est déjà certifié ISO 27001 | Étendre le système existant plutôt qu'en créer un second |

Néoforma ajoute à sa plateforme un module qui suggère un degré d'urgence pour les messages des patients. Un tel module peut relever de la réglementation des dispositifs médicaux, donc potentiellement du haut risque. Marine n'achète pas de certificat. Elle demande d'abord une qualification juridique écrite. Tout le reste en dépend.

## 57.4 Les preuves qui comptent vraiment

Qu'on certifie ou non, cinq documents rendent une organisation crédible : l'inventaire des systèmes d'IA avec leur usage, l'évaluation d'impact des plus sensibles, l'origine et les limites des données, les essais réalisés avec leurs résultats par population, et la trace des décisions humaines. Le dernier est le plus souvent absent. On affirme que « l'humain garde la main » sans pouvoir citer une seule fois où il a dit non.

[^c57-lrqa]: LRQA, [What ISO 42001 does, and does not get you under the EU AI Act](https://www.lrqa.com/en-gb/insights/articles/what-iso-42001-does-and-does-not-get-you-under-the-eu-ai-act/), 2026.
[^c57-sgs]: SGS, [EN 18286 has been published](https://www.sgs.com/en/news/2026/07/en-18286-a-new-european-standard-for-ai-quality-management-and-eu-ai-act-readiness-has-been-published), 22 juillet 2026.
