---
title: Chapitre 29 — EBIOS RM, ateliers 4 et 5
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VI — Les méthodes
  - index.md
---

du chemin technique à la décision

L'équipe technique attendait ce moment. Elle arrive avec quarante techniques d'attaque et un schéma qui couvre le mur. Le but n'est pourtant pas de montrer tout ce qui est possible. Il est de savoir où couper.

## 29.1 Construire un graphe utile

On reprend chaque chemin stratégique et on le détaille en quatre phases : **connaître** la cible, **rentrer**, **trouver** ce que l'on cherche, **exploiter**. Chaque action élémentaire s'appuie sur une technique connue et sur un bien support réel, nommé.

On se limite aux actions dont dépend la suite. Un graphe de dix boîtes se discute. Un graphe de cinquante s'admire.

## 29.2 Trois façons d'évaluer la vraisemblance

La fiche officielle propose trois méthodes[^c29-fiche].

![Deux chemins d'attaque notés étape par étape, minimum de 3 et de 2](../../../../assets/grc-tome-ii-maitriser-les-risques-grc-vraisemblance.svg)

*Le minimum dans une suite, le maximum entre les chemins.*

**Expresse.** On juge directement l'ensemble, avec ses raisons. Cela suffit pour une première étude. **Standard.** On note la probabilité de succès de chaque action, puis on combine. **Avancée.** On ajoute la difficulté technique pour l'attaquant. Elle aide à raisonner en découragement : à partir de quand passera-t-il son chemin ?

La méthode standard repose sur deux règles faciles à comprendre. **Dans une suite d'actions**, le chemin vaut ce que vaut son maillon le plus difficile : on prend le **minimum**. **Entre plusieurs chemins**, l'attaquant choisit le plus facile : on prend le **maximum**.

| Étape | Chemin A : mainteneur | Chemin B : courriel piégé |
|---|:---:|:---:|
| Connaître | 4 | 4 |
| Rentrer | 3 | 3 |
| Trouver | 3 | 2 |
| Exploiter | 3 | 3 |
| **Le chemin (minimum)** | **3** | **2** |

Le scénario vaut donc 3, le maximum des deux. Conséquence pratique : améliorer la protection contre les courriels ne change **rien** au résultat tant que l'accès du mainteneur reste ouvert. Voilà ce que le calcul apporte. Il évite de payer pour renforcer un maillon déjà solide.

## 29.3 Confronter à la réalité

Un scénario est une hypothèse. On la vérifie quand on peut : un essai limité, une lecture des journaux, une question au prestataire. À Valtram, on découvre que le compte du mainteneur s'est connecté onze fois en un mois, dont trois la nuit. Le prestataire ne sait pas expliquer deux connexions. On ferme l'accès le jour même. L'étude s'est transformée en enquête.

## 29.4 L'atelier 5, la synthèse

On place les scénarios dans une grille : gravité en vertical, vraisemblance en horizontal. Puis on décide, scénario par scénario, avec des mots : inacceptable, tolérable sous contrôle, acceptable.

Le plan rassemble les mesures issues du socle, de l'écosystème et des scénarios. Chacune a un responsable, une date, un coût, une difficulté et un effet attendu. On les classe en trois vagues, et l'on recalcule ce qui reste **après chaque vague**, pas seulement à la fin.

| Vague | Mesures | Effet |
|---|---|---|
| **Ce mois-ci** | Accès distant sur demande, serveur d'affichage isolé | Chemin A de 3 à 1 ; l'activiste n'atteint plus l'exploitation |
| **Six mois** | Badge rapide sur les postes, sauvegarde testée, procédure radio de secours | Reprise possible en deux heures |
| **Dix-huit mois** | Remplacement du système qui ne se corrige plus | Le chemin B tombe à son tour |

## 29.5 Ce que l'on remet à la direction

Cinq pages : ce que l'on protège, qui pourrait nous viser, les trois histoires qui comptent, ce que nous proposons, ce que nous vous demandons d'accepter. Le reste va en annexe.

La directrice de Valtram lit, puis demande : « Pourquoi cet accès était-il ouvert ? » Personne ne sait. C'est souvent la meilleure question d'une étude. Elle mène au-delà du système, vers la façon dont on décide.

## 29.6 Faire vivre l'étude

Deux rythmes coexistent. Un **cycle stratégique**, tous les trois ans ou après un grand changement, reprend tout. Un **cycle opérationnel**, chaque année ou après un incident, relit les scénarios techniques et l'état des mesures. Une étude jamais relue se trompe avec beaucoup d'assurance.

[^c29-fiche]: ANSSI, [fiche méthode « Évaluer la vraisemblance des scénarios opérationnels »](https://messervices.cyber.gouv.fr/documents-guides/Fiche_methode-Evaluer_la_vraisemblance_des_scenarios_operationnels-atelier_4.pdf), atelier 4.
