---
title: Chapitre 14 — Représenter des liens vérifiés
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie III — Environnement et relations
  - index.md
---

Un schéma de relations impressionne. Des ronds, des traits, un visage au centre : le lecteur croit comprendre, et parfois il croit voir un réseau criminel. Le dessin possède une force que le texte n'a pas. Il faut donc le soumettre à des règles plus strictes que le texte.

## 14.1 La fiche avant le trait

Aucun trait n'apparaît sans une ligne dans un tableau. Chaque lien possède sept attributs.

| Attribut | Exemple |
|---|---|
| Départ | Alexandre Martin |
| Arrivée | Cobaltine Conseil |
| Nature | Droit à un complément de prix |
| Période | 14 février 2025 – 30 juin 2028 |
| Source | DOC-011 |
| Statut | Vérifié |
| Pertinence | Question 3 du mandat |

Si l'une des trois dernières cases reste vide, on ne trace pas le trait. Cette règle supprime d'un coup les « amis d'amis », les photographies communes et les contacts de réseaux.

## 14.2 Un vocabulaire fermé

Les mots « lié à », « proche de » et « en relation avec » sont interdits sur un schéma. On choisit un verbe dans une liste courte : *est salarié de*, *préside*, *détient x % de*, *reçoit un paiement de*, *a signé un contrat avec*, *répond à une consultation de*. Un verbe précis oblige à savoir ce que l'on dit.

## 14.3 Le schéma du dossier

```mermaid
flowchart TB
    M["Alexandre Martin"]
    C["Cobaltine Conseil"]
    E["Estuaire Capteurs"]
    F["Fennel Maintenance"]
    O["Orvane Défense"]
    M -->|"reçoit un complément de prix<br/>2025-2028, DOC-011"| C
    M -->|"détient 8 %<br/>DOC-010"| E
    M -.->|"conjoint salarié, déclaré<br/>DOC-010"| F
    C -->|"cotraitante d'un marché<br/>2025-2028, DOC-012"| O
    F -->|"répond à une consultation<br/>décision en avril, achats"| O
    M ==>|"poste envisagé<br/>1er avril 2026"| O
```


Trois styles de trait suffisent. Le trait plein signale un lien vérifié par une pièce. Le trait pointillé signale une déclaration que l'on n'a pas cherché à vérifier. Le trait épais montre la situation que l'on évalue. Le conjoint n'est pas représenté par un rond : ce n'est pas un personnage du dossier.

Le schéma fait apparaître deux **boucles** : Martin, Cobaltine, Orvane ; Martin, Fennel, Orvane. Une boucle signifie qu'une décision prise d'un côté peut revenir vers la personne. C'est exactement la définition d'un conflit d'intérêts. Estuaire ne forme pas de boucle. Le dessin résume donc en un coup d'œil ce que le chapitre 8 avait démontré pas à pas.

## 14.4 Les illusions du dessin

**La personne au centre.** Quand on enquête sur quelqu'un, on le place au milieu et tous les traits arrivent à lui. Il paraît central. Il l'est uniquement parce que l'on a commencé par lui. Le même schéma dessiné autour d'Orvane raconterait une autre histoire.

**La longueur des traits.** Un logiciel rapproche ou éloigne des ronds pour des raisons d'espace. Le lecteur y voit une proximité.

**Le temps écrasé.** Un lien de 2017 et un lien de 2026 côte à côte suggèrent une simultanéité. On inscrit les dates sur les traits, ou l'on fait deux schémas : « situation en 2023 » et « situation au 1er avril 2026 ».

**L'accumulation.** Au-delà de douze éléments, plus personne ne lit. Le lecteur retient une impression de complexité, qu'il traduit par « c'est louche ». On découpe.

**Les visages.** Une photographie ajoute de l'émotion et aucune information. On n'en met pas.

## 14.5 Les outils

Une feuille de papier et un tableur suffisent à un dossier ordinaire. Mermaid, utilisé pour les schémas de ce cours, présente un avantage : le dessin est un texte, donc on peut le relire, le comparer et y retrouver les références. Des logiciels d'analyse de liens rendent service lorsque l'on étudie des dizaines de **sociétés**. Leurs fonctions d'enrichissement automatique, qui vont chercher des comptes ou des proches à partir d'un nom, restent désactivées. Elles dépasseraient le mandat en un clic. Le cours [Cartographie des écosystèmes cybercriminels](../../../cti/cartographie-des-ecosystemes-cybercriminels/index.md) reprend la construction du graphe dans son chapitre 26.

## 14.6 Pas à pas : du tableau au dessin

On part toujours du tableau des liens. On supprime les lignes sans source ou sans rapport avec le mandat. On compte ce qui reste : au-delà de douze liens, on prévoit deux schémas. On choisit la question à laquelle le dessin doit répondre et on l'écrit au-dessus. « Quelles décisions d'Orvane peuvent avoir un effet financier sur M. Martin ? » est une question. « Réseau de M. Martin » n'en est pas une.

On place ensuite les organisations, puis la personne. On trace les liens dans l'ordre des dates. On relit le schéma à quelqu'un qui ne connaît pas le dossier et on lui demande ce qu'il comprend. S'il répond « il a l'air d'avoir beaucoup de relations », le dessin a échoué. S'il répond « il ne doit pas s'occuper de Cobaltine ni de Fennel », il a réussi.

## 14.7 Exercice

**Mission.** Un collègue vous remet ces six lignes pour un schéma consacré à Inès Barrault, candidate à un poste d'acheteuse. Corrigez-les, puis dites lesquelles vous traceriez.

1. Inès Barrault — *liée à* — Colvert Emballages (registre, gérante de 2018 à 2022).
2. Inès Barrault — *amie de* — directeur de Colvert (photographie d'un salon).
3. Colvert Emballages — *fournit* — notre entreprise (service des achats, depuis 2023).
4. Inès Barrault — *détient des parts de* — Colvert (statuts de 2018).
5. Colvert Emballages — *même adresse que* — Barrault Immobilier (registre).
6. Barrault Immobilier — *famille ?* — Inès Barrault.

**Corrigé.** La première devient « a été gérante de, 2018-2022 » ; tracée, avec ses dates. La deuxième disparaît. La troisième est tracée. La quatrième mérite l'attention : des statuts de 2018 ne prouvent pas une détention en 2026. On écrit « détenait des parts en 2018, situation actuelle à vérifier » et l'on demande à la candidate. Tant que la réponse manque, le trait n'est pas dessiné comme un lien actuel. La cinquième et la sixième disparaissent. Un nom identique et une adresse ne démontrent rien, et aucune question du mandat ne porte sur la famille.

**Évaluation.** Avec les seules lignes 1 et 3, il n'y a pas de boucle : la fonction a cessé avant la relation. Si les parts existent encore, la boucle se ferme et le conflit devient réel. Une seule question, posée à la bonne personne, vaut donc mieux que les cinq autres lignes.
