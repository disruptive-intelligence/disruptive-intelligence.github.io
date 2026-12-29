---
title: Chapitre 39 — Métriques, maturité et programme IR durable
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VIII — Post-incident, maturité et capitalisation
  - index.md
---

## 39.1 Métriques de performance IR

| Mesure | De | À | BLACKTIDE |
|---|---|---|---|
| **MTTD** (détecter) | Compromission initiale | Détection | 35 jours |
| **MTTC** (contenir) | Détection | Confinement effectif | 3 h 13 |
| **MTTR** (rétablir) | Confinement | Reprise complète | 12 jours |

- Sur un seul incident, ce sont des durées, pas des moyennes. Elles ne deviennent des indicateurs qu'avec plusieurs incidents.
- Préférer la **médiane** à la moyenne : un seul cas long fausse tout.
- Une durée de détection qui augmente peut être une bonne nouvelle, si l'on trouve enfin des intrusions anciennes.

**À suivre chaque trimestre :**

- part du parc couverte par l'EDR et par les journaux ;
- durée réelle d'une restauration ;
- délai entre l'appel d'astreinte et la première réponse ;
- actions de RETEX closes dans les temps ;
- exercices réalisés.

## 39.2 Modèle de maturité IR

| Niveau | Signes |
|---|---|
| **1 — Improvisation** | Ni plan, ni contrat, ni rôles |
| **2 — Défini** | Plan et contrat existent, jamais testés. Arvantis avant l'incident |
| **3 — Outillé** | EDR partout, journaux centralisés, playbooks testés |
| **4 — Proactif** | Recherche de menaces, exercices avec la direction, mesures suivies. Objectif d'Arvantis à 18 mois |
| **5 — Intégré** | Chaque incident améliore détection, architecture et contrats, sans relance |

Se situer honnêtement : le niveau d'une organisation est celui de son **point le plus faible**.

## 39.3 Construire un programme IR durable

**Les 90 premiers jours, avec peu de moyens :**

| Période | À faire |
|---|---|
| **Jours 1 à 30** | Annuaire de crise imprimé, contrat ou contact de prestataire, vérification des sauvegardes hors ligne |
| **Jours 31 à 60** | Plan de 15 pages, comptes de secours, trousse de collecte testée, taille des journaux corrigée |
| **Jours 61 à 90** | Deux playbooks (rançongiciel, compte compromis), exercice sur table, trois corrections |

**Ensuite, chaque année :** deux exercices, une restauration complète, une revue des contrats, une formation, un budget reconduit.

---
