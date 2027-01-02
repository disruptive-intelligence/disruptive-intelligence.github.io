---
title: Annexe P — Modèles pour ISO 27001 et pour l'audit
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Annexes
  - index.md
---

## Déclaration de périmètre

```text
DÉCLARATION DE PÉRIMÈTRE          Version :        Approuvée le :

Activités couvertes : [ce que l'on fait, pour qui]
Sites :               [adresses, télétravail compris ou non]
Équipes :             [services concernés]
Systèmes :            [applications, réseaux, cloud]
Interfaces :          [ce qui entre et sort, avec qui]
Fournisseurs qui comptent : [nom, rôle, certificat]

Exclu, et pourquoi :  [une raison par exclusion]
Phrase pour le certificat : « Conception, hébergement et support de ... »

Test : un client qui lit cette phrase comprend-il si son service est couvert ?
```


## Déclaration d'applicabilité : cinq lignes remplies

| Mesure | Retenue | Justification | État | Preuve |
|---|:---:|---|---|---|
| A.5.7 Renseignement sur la menace | Oui | Risque R-02 ; secteur visé | Partiel, échéance mars | Comptes rendus mensuels |
| A.7.4 Surveillance physique | Oui | Salle serveur de Nantes | En place | Journal des accès |
| A.8.13 Sauvegarde | Oui | Risque R-01 ; contrat des hôpitaux | En place, vérifié | Procès-verbal du 4 novembre |
| A.8.28 Codage sécurisé | Oui | Nous développons le produit | Partiel | Règles, revues de code |
| A.8.30 Développement externalisé | Non | Aucun développement confié à l'extérieur depuis 2025 ; à revoir si cela change | — | Liste des contrats |

Une exclusion solide dit un **fait**, pas une préférence. « Trop cher » n'en est pas une. Le classeur contient les 93 lignes vierges.

## Plan de traitement d'un risque

```text
Risque (phrase complète) :
Propriétaire :                     Niveau actuel :      Niveau visé :

Option retenue : réduire / partager / éviter / accepter
Autres options étudiées, et raison de l'abandon :

Mesure | Responsable | Coût | Échéance | Preuve d'efficacité
-------|-------------|------|----------|---------------------

Ce que ces mesures peuvent casser ou compliquer :
Ce qui restera après :
Accepté par (nom, fonction) :      Le :        Jusqu'au :
```


## Mission d'audit en une page

```text
AUDIT N° :                         Dates :
But :            [la question à laquelle on doit pouvoir répondre]
Périmètre :      [inclus / exclu]
Critères :       [règle interne, clause, article]
Auditeurs :      [noms ; lien éventuel avec le sujet]
Personnes à rencontrer :
Documents demandés avant :
Échantillons prévus : [population, nombre, façon de choisir]
Restitution orale :                Rapport :
En cas de découverte grave : prévenir [nom, numéro] immédiatement
```


## Fiche de constat

```text
CONSTAT N° :       Classement : majeur / mineur / observation / point fort
Exigence :         [référence et résumé]
Fait :             [chiffres, dates, sans adjectif]
Preuve :           [où la retrouver]
Conséquence :      [ce qui peut arriver, ou est arrivé]
Limite :           [ce que nous n'avons pas pu vérifier]
--- rempli par le service audité ---
Correction immédiate :             Faite le :
Cause :            [pourquoi le système a laissé passer cela]
Action durable :   Responsable :   Échéance :
--- rempli par l'auditeur, plus tard ---
Efficacité vérifiée le :           Comment :
```


## Revue de direction : ordre du jour

```text
1. Suites de la revue précédente                               5 min
2. Ce qui a changé : activité, menace, lois, attentes         10 min
3. Résultats : objectifs, incidents, audits, écarts           15 min
4. Risques : les cinq plus hauts, et leur évolution           15 min
5. Ce que disent les clients, les salariés, les autorités      5 min
6. Décisions demandées (écrites à l'avance, oui ou non)       25 min
7. Relecture à voix haute des décisions, noms et dates         5 min
```


## Grille d'entretien d'audit

| Étape | Question | Ce que l'on écoute |
|---|---|---|
| Raconter | « La dernière fois que c'est arrivé, comment cela s'est-il passé ? » | Un cas réel, ou une généralité |
| Montrer | « Pouvez-vous ouvrir ce dossier devant moi ? » | La facilité à trouver |
| Vérifier | « Et pour celui-ci, que j'ai choisi ? » | La différence avec l'exemple préparé |
| Creuser | « Que faites-vous quand ce n'est pas possible ? » | Le contournement habituel |
| Conclure | « Qu'aurais-je dû vous demander ? » | Le vrai sujet |

## Le classeur d'analyse d'écart

[Télécharger le classeur (Excel, 9 feuilles)](https://disruptive-intelligence.github.io/assets/grc/grc-analyse-ecart.xlsx). Il contient les 25 exigences de gestion d'ISO 27001, les 93 mesures de l'annexe A, les 20 objectifs du ReCyF, la table de l'annexe N, un registre des risques, un programme d'audit, un plan d'actions et un tableau de bord qui se calcule seul.

On ne remplit que les cellules jaunes. Commencez par la feuille « 1. Clauses 27001 » : vingt-cinq lignes, une demi-journée d'entretiens, et vous savez déjà où regarder ensuite. Il ne dira jamais que vous êtes conforme. Il dit ce que vous avez vérifié, et ce que vous n'avez pas encore regardé.

---

> **Note de clôture**
>
> La gouvernance, l'analyse des risques et la conformité permettent au RSSI de relier les choix techniques aux décisions de la direction.
>
> L'opération COMPLIANCE illustre cette ambition. Marine ne se contente pas de déployer des outils : elle construit un programme. Elle ne coche pas des cases, elle réduit des risques. La PSSI n'est pas un fichier de plus, c'est un engagement signé par le directeur général. L'analyse de risques n'est pas un exercice académique, c'est l'outil qui débloque le budget. L'homologation n'est pas un tampon, c'est la décision formelle d'accepter de vivre avec les risques résiduels.
>
> Le cours assume trois convictions. Première : la conformité sans sécurité est un leurre, car cocher les cases d'un référentiel ne protège pas. Deuxième : la sécurité sans gouvernance est fragile, car les mesures techniques se dégradent sans politique, sans budget et sans arbitrage. Troisième : le risque sans décision formelle est de la négligence, car accepter un risque est un acte de management, pas un oubli.
>
> *Gouverner • Évaluer • Se conformer • Protéger • Décider — avec rigueur et pragmatisme.*
