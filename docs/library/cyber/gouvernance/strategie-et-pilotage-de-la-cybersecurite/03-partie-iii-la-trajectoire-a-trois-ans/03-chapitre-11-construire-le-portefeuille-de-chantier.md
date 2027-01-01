---
title: Chapitre 11 — Construire le portefeuille de chantiers
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie III — La trajectoire à trois ans
  - index.md
---

## 11.1 Une fiche par chantier

Un **portefeuille** est l'ensemble des chantiers que l'on mène, regardés côte à côte pour décider lesquels commencer, ralentir ou arrêter. Chaque chantier tient sur une fiche.

| Rubrique | Exemple : isoler les sauvegardes |
|---|---|
| Risque réduit | Arrêt général (scénario 1) |
| Résultat attendu | Une copie que personne, administrateur compris, ne peut effacer pendant 30 jours |
| Responsable | Responsable de l'exploitation, nommément |
| Coût | 120 K€ en année 1, 60 K€ par an ensuite |
| Temps demandé aux autres | 35 jours d'exploitation, 2 jours par site |
| Dépend de | Inventaire des systèmes vitaux |
| Terminé quand | La restauration complète d'un site a réussi, sans utiliser l'annuaire habituel |

La dernière ligne est la plus importante. « Terminé » se définit avant de commencer, par un fait que l'on peut constater. Sans cela, un chantier reste à 90 % pendant deux ans.

## 11.2 Classer sans fausse précision

On peut noter chaque chantier de 1 à 10 sur douze critères et obtenir un classement au dixième près. Le résultat donne une impression de rigueur, et chacun ajuste ses notes pour obtenir l'ordre qu'il avait en tête.

Trois questions suffisent le plus souvent. Combien ce chantier réduit-il le risque des trois scénarios : beaucoup, un peu, presque pas ? Combien demande-t-il de travail aux autres services ? D'autres chantiers l'attendent-ils ? On place les fiches sur un mur, en présence des personnes concernées, et l'on discute les désaccords. La discussion est le véritable produit de l'exercice.

## 11.3 Équilibrer

Un portefeuille sain mélange quatre sortes de chantiers.

- **Les vitaux**, sans lesquels l'organisation peut disparaître.
- **Les obligatoires**, imposés par la loi, un contrat ou un assureur, avec une date.
- **Les libérateurs**, qui font gagner du temps à tout le monde, comme la création automatique des comptes.
- **Les explorations**, petites et limitées dans le temps, pour apprendre avant d'engager davantage.

Les obligatoires ont tendance à dévorer les autres, parce qu'ils ont une date et un contrôleur. On surveille leur part. Si elle dépasse la moitié du temps disponible, l'autorité ou le client pilote la sécurité à la place de l'entreprise.

## 11.4 Limiter ce qui est en cours

Un chantier commencé et non fini coûte sans protéger. L'effet se calcule. Prenons quatre chantiers de trois mois chacun, pour une même équipe. Menés l'un après l'autre, ils se terminent aux mois 3, 6, 9 et 12. Menés tous ensemble, ils se terminent tous vers le mois 12, sans compter le temps perdu à passer de l'un à l'autre. Dans le premier cas, trois protections existent déjà au neuvième mois. Dans le second, aucune.

Ardelane s'est fixé une règle : pas plus de trois chantiers de sécurité en même temps par équipe sollicitée. Pour en ouvrir un quatrième, on en termine ou on en abandonne un.

---
