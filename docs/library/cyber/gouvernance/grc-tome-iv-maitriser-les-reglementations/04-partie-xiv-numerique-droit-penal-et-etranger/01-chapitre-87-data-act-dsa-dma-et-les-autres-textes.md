---
title: Chapitre 87 — Data Act, DSA, DMA et les autres textes du numérique
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIV — Numérique, droit pénal et étranger
  - index.md
---

L'Union a publié tant de textes sur le numérique qu'une entreprise moyenne se croit toujours en retard sur l'un d'eux. La plupart ne la concernent pas. Encore faut-il savoir le dire en dix minutes, avec un argument.

## 87.1 Le Data Act, utile aux clients

Le **règlement sur les données** s'applique depuis le 12 septembre 2025. Il touche trois situations.

**Les objets connectés.** Celui qui utilise une machine, une voiture ou un capteur a droit aux données que son usage produit, et peut demander qu'elles soient transmises à un réparateur ou à un autre service. Le fabricant ne peut pas les garder pour lui.

**Les contrats.** Une clause imposée sans discussion, et manifestement déséquilibrée sur l'accès aux données, peut être écartée entre entreprises.

**Le cloud.** Le client peut changer de fournisseur, avec un préavis de deux mois au plus et une transition organisée. À partir du 12 janvier 2027, les **frais de changement**, sortie des données comprise, sont interdits. Un projet de simplification prévoit d'alléger certaines règles pour des contrats anciens ou des services sur mesure. Il n'était pas adopté fin 2026[^c87-data].

Pour la sécurité, il y a là une occasion. On relit les contrats, on demande la liste des données exportables, et l'on transforme enfin le plan de sortie en essai. Il y a aussi un risque : ouvrir un accès aux données d'une machine crée une nouvelle porte. On exige l'authentification, le cloisonnement entre clients et des journaux.

## 87.2 Le DSA, pour ceux qui hébergent des contenus d'autrui

Le **règlement sur les services numériques** concerne les intermédiaires : hébergeurs, forums, places de marché, réseaux sociaux. Une boutique qui vend ses propres produits n'est presque pas touchée. Une boutique qui publie des avis de clients héberge déjà des contenus de tiers.

L'hébergeur met en place un moyen simple de signaler un contenu illicite, traite les signalements, explique sa décision à la personne dont il retire le contenu, et signale aux autorités un soupçon d'infraction grave menaçant la vie. Les plateformes ont des devoirs supplémentaires, dont les petites entreprises sont en grande partie dispensées. Les très grandes plateformes évaluent leurs risques pour la société et se font auditer. En France, l'Arcom coordonne, avec la DGCCRF et la CNIL.

Le lien avec la sécurité est direct : le circuit de signalement doit savoir séparer un contenu illicite, une fuite de données, une vulnérabilité et une demande d'une autorité. Ce sont quatre urgences, quatre destinataires.

## 87.3 Le DMA, pour les très grands

Le **règlement sur les marchés numériques** vise quelques « contrôleurs d'accès » désignés par la Commission. Une entreprise ordinaire n'a pas d'obligation. Elle peut en tirer des droits, comme l'accès à ses données sur une grande plateforme ou l'installation d'applications par d'autres voies. Ce dernier point intéresse le RSSI, puisqu'il faut revoir les règles des téléphones professionnels.

## 87.4 Trois autres noms que l'on entend

Le **règlement sur la gouvernance des données** organise le partage volontaire et la réutilisation de certaines données publiques. Le **règlement sur les preuves électroniques**, applicable depuis août 2026, oblige certains prestataires à répondre vite à un juge d'un autre État (section 78.9). Le **règlement sur la cybersolidarité** aide l'Union à détecter et à gérer les grandes crises, et crée une réserve de prestataires de confiance.

## 87.5 L'arbre de tri

```mermaid
flowchart TB
    A["Que fait l'entreprise ?"] --> B["Elle fabrique un objet<br/>ou un logiciel vendu"]
    A --> C["Elle héberge<br/>des contenus de tiers"]
    A --> D["Elle utilise<br/>ou vend du cloud"]
    A --> E["Elle utilise ou vend<br/>de l'IA"]
    B --> B1["CRA, Data Act"]
    C --> C1["DSA"]
    D --> D1["Data Act,<br/>NIS 2 si elle le vend"]
    E --> E1["Règlement IA"]
```


Le RGPD s'ajoute à chaque branche dès qu'il y a des personnes. On remplit cet arbre une fois par an, avec le juriste, produit par produit. Le résultat tient sur une page. C'est cette page que l'on montre à un client inquiet.

[^c87-data]: [Règlement (UE) 2023/2854](https://eur-lex.europa.eu/eli/reg/2023/2854/oj?locale=fr), articles 23 à 31 ; sur le projet de modification, Greenberg Traurig, [EU Digital Omnibus Package Proposes Amendments to Data Act](https://www.gtlaw.com/en/insights/2026/7/eu-digital-omnibus-package-proposes-amendments-to-data-act), juillet 2026.
