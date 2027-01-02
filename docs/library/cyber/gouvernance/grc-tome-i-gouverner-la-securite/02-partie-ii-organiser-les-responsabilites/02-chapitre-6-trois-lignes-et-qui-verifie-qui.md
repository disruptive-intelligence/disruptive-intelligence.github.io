---
title: Chapitre 6 — Trois lignes, et qui vérifie qui
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome I, Gouverner la sécurité.md
note: GRC — Tome I, Gouverner la sécurité
up:
- - GRC — Tome I, Gouverner la sécurité
  - ../index.md
- - Partie II — Organiser les responsabilités
  - index.md
---

L'équipe d'exploitation déclare que les sauvegardes fonctionnent. Le RSSI confirme, puisque l'équipe le lui a dit. L'auditeur note que le RSSI a confirmé. Trois signatures, et personne n'a regardé.

## 6.1 Le modèle, appliqué à la cybersécurité

Le modèle des **trois lignes** sépare ceux qui font, ceux qui encadrent et ceux qui vérifient en toute indépendance. Le chapitre 94 l'utilise pour les contrôles. Voyons comment on l'installe.

| | Première ligne | Deuxième ligne | Troisième ligne |
|---|---|---|---|
| **Qui** | Exploitation, développement, métiers | RSSI, DPO, gestion des risques, conformité | Audit interne |
| **Elle possède** | Le risque et la mesure | La règle et la méthode | L'opinion indépendante |
| **Elle dit** | « Voici ce que j'ai fait, et la preuve » | « Voici ce que j'ai testé moi-même » | « Voici si les deux autres travaillent vraiment » |
| **Elle ne doit pas** | Attendre qu'on la contrôle | Faire à la place | Définir la règle qu'elle auditera |

Au-dessus se trouve l'organe de direction, qui reçoit les trois messages. À côté, les auditeurs externes et les autorités.

## 6.2 Le problème du RSSI qui fait tout

Dans une entreprise moyenne, le RSSI écrit la règle, règle le pare-feu et contrôle le résultat. Il occupe deux lignes. Ce n'est pas un scandale, c'est une situation à **compenser**.

Trois solutions existent. Un collègue d'un autre service refait le contrôle une fois par trimestre, avec une fiche claire. Un prestataire vient deux jours par an. Deux entreprises voisines échangent leurs responsables pour une journée. On écrit la limite et la compensation. Un auditeur accepte une organisation modeste et lucide. Il accepte mal une indépendance inventée.

## 6.3 Les frontières qui posent problème

**Le centre de surveillance.** Il agit tous les jours : première ligne. Il dépend pourtant souvent du RSSI, qui encadre. On confie alors le contrôle de son efficacité à quelqu'un d'autre. **Les équipes de développement.** Leur champion sécurité reste en première ligne. Il ne valide pas ses propres exceptions. **L'audit interne.** Il conseille volontiers, mais il ne choisit pas l'outil. Sinon, il jugera son propre choix dans deux ans.

## 6.4 Une couverture sans trou ni triple couche

On dresse une carte simple : les dix mesures vitales en lignes, les trois lignes en colonnes, et la date du dernier contrôle dans chaque case.

| Mesure | 1re ligne | 2e ligne | 3e ligne |
|---|---|---|---|
| Sauvegarde restaurée | Mensuel | Trimestriel | 2025 |
| Comptes d'administration | Mensuel | Trimestriel | 2026 |
| Fournisseurs critiques | — | Annuel | Jamais |
| Correctifs exposés | Hebdomadaire | Mensuel | 2026 |
| Départs des salariés | — | — | 2024 |

Les trous sautent aux yeux : personne ne vérifie les départs depuis deux ans. Les excès aussi. Si trois équipes interrogent le même administrateur sur les correctifs, on coordonne.

## 6.5 Se faire confiance, avec des preuves

Le modèle échoue quand il devient une guerre de territoires. La deuxième ligne reproche, la première cache, la troisième punit. On évite ce glissement par une règle de conduite : celui qui trouve un problème en parle **d'abord** à celui qui peut le corriger, lui laisse une date, et n'écrit au-dessus que si rien ne bouge. Une faille grave fait exception, et tout le monde le sait à l'avance.
