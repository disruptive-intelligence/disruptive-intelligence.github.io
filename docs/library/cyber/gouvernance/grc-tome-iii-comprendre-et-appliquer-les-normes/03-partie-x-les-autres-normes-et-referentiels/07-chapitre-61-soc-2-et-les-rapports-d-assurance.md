---
title: Chapitre 61 — SOC 2 et les rapports d'assurance
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

« Nous sommes certifiés SOC 2. » La phrase figure sur des milliers de sites. Elle est inexacte. SOC 2 n'est pas un certificat, c'est un **rapport** rédigé par un auditeur indépendant, qui donne une opinion. La différence change tout, car un rapport se lit.

## 61.1 Trois familles de rapports

Les rapports **SOC** viennent de l'AICPA, l'organisation des experts-comptables américains.

- **SOC 1** porte sur les contrôles qui influencent les comptes des clients. Un prestataire de paie en fournit un. Son équivalent international est la norme **ISAE 3402**.
- **SOC 2** porte sur la sécurité et, au choix, la disponibilité, l'intégrité des traitements, la confidentialité et la vie privée. Seule la sécurité est obligatoire.
- **SOC 3** est un résumé public du SOC 2. Il rassure, et n'apprend presque rien.

Deux **types** existent. Le type 1 décrit les contrôles et juge leur conception à une date donnée. Le type 2 vérifie en plus qu'ils ont fonctionné pendant une période, en général de six à douze mois. Un type 1 dit « la serrure est bien choisie ». Un type 2 dit « nous avons vérifié pendant un an qu'elle était fermée ».

## 61.2 Lire un rapport en vingt minutes

Un SOC 2 fait souvent plus de cent pages. Sept endroits suffisent.

1. **L'opinion de l'auditeur.** Sans réserve, avec réserve, ou défavorable ? Une réserve n'est pas éliminatoire, mais elle se comprend.
2. **La période.** Un rapport qui s'arrête en mars laisse neuf mois sans preuve en décembre. On demande une lettre complémentaire, appelée *bridge letter*. Elle est signée par le fournisseur, pas par l'auditeur.
3. **Le périmètre.** Le produit que vous achetez y figure-t-il, avec la bonne région ?
4. **Les critères retenus.** Si la disponibilité n'y est pas, le rapport ne dit rien des pannes.
5. **Les exceptions.** Le tableau des tests montre les écarts et la réponse de la direction. C'est la section la plus instructive.
6. **Les contrôles attendus du client.** Le fournisseur y écrit ce qu'il suppose que vous faites. Si vous ne le faites pas, la protection s'effondre.
7. **Les sous-traitants.** Sont-ils inclus dans l'examen, ou simplement mentionnés ? Dans le second cas, il faut demander leur propre rapport.

Le sixième point est le plus négligé. Un rapport irréprochable peut exiger que le client active la double authentification et revoie ses accès. Personne chez le client ne l'a lu.

## 61.3 Une révision à suivre

Les critères utilisés datent de 2017, avec des points d'attention mis à jour en 2022. L'AICPA a ouvert à l'automne 2026 une consultation sur une refonte, ouverte jusqu'au 15 janvier 2027. Le projet réduit le nombre de critères communs, ajoute des attentes sur la résilience et l'élimination des données, et fait entrer les risques liés à l'IA. Il s'appliquerait aux rapports émis après le 31 décembre 2027[^c61-rev]. Ce n'est qu'un projet. On évite de modifier ses contrats avant la version finale.

## 61.4 SOC 2 ou ISO 27001 ?

| | ISO 27001 | SOC 2 type 2 |
|---|---|---|
| **Nature** | Certificat | Rapport d'opinion |
| **Ce qui est jugé** | Un système de management | Des contrôles décrits par l'entreprise |
| **Ce que voit le client** | Une page, et la déclaration d'applicabilité si on la demande | Un rapport détaillé, sous accord de confidentialité |
| **Marché** | Europe, international | Amérique du Nord surtout |
| **Validité** | Trois ans avec surveillances | La période examinée |

Un éditeur français qui vend aux États-Unis finira souvent par avoir les deux. Il gagne à rédiger un seul jeu de contrôles, et à planifier les audits pour recueillir les preuves une seule fois.

[^c61-rev]: Schellman, [SOC 2 Is Getting an Update](https://www.schellman.com/blog/soc-2-is-getting-an-update-what-the-revised-trust-services-criteria-mean-for-your-organization), 6 novembre 2026 ; A-LIGN, [Proposed SOC 2 Trust Services Criteria Updates](https://www.a-lign.com/articles/proposed-soc-2-trust-services-criteria-updates-what-you-need-to-know).
