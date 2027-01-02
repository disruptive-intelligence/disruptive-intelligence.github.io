---
title: Chapitre 5 — Savoir d'où l'on part
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie II — Le diagnostic
  - index.md
---

## 5.1 Un diagnostic n'est pas un inventaire de défauts

Un audit peut produire deux cents constats exacts et laisser la direction sans idée de ce qu'il faut faire. Un **diagnostic** explique pourquoi ces constats existent ensemble. Le médecin qui note fièvre, toux et fatigue n'a encore rien diagnostiqué.

Chez Ardelane, les deux cents constats se ramènent à trois causes. L'informatique s'est construite par rachats successifs, et chaque site garde ses habitudes. Personne ne décide de retirer un vieux système. La surveillance s'arrête à 18 heures. Ces trois phrases orientent une stratégie. La liste des deux cents constats n'oriente qu'un tableur.

## 5.2 Quatre sources, de la moins fiable à la plus fiable

| Source | Ce qu'elle apporte | Sa faiblesse |
|---|---|---|
| **Le déclaratif** : questionnaires, entretiens | Rapide, donne le contexte | On répond ce que l'on croit, ou ce qui est attendu |
| **Le documentaire** : politiques, contrats, anciens audits | Montre ce qui était prévu | Décrit l'intention |
| **Le technique** : exports, scans, configurations | Montre l'état réel à une date | Ignore l'usage et l'importance |
| **L'épreuve** : restauration, exercice, test d'intrusion | Montre ce qui se passe vraiment | Coûteux, donc limité à quelques points |

La fiabilité augmente avec le prix. On utilise donc les deux premières sources partout, la troisième sur les systèmes importants, et la quatrième sur les trois ou quatre hypothèses dont dépend la survie de l'organisation.

## 5.3 Se situer par rapport à un cadre

Un cadre de référence évite d'oublier un pan entier du sujet. Le **NIST CSF 2.0**, publié en février 2024, classe les résultats attendus en six fonctions : gouverner, identifier, protéger, détecter, répondre, rétablir[^c5-csf]. Il convient bien à une présentation de direction, parce que chaque fonction se comprend sans explication.

Il propose une méthode simple. On décrit un **profil actuel**, c'est-à-dire ce que l'on obtient aujourd'hui pour chaque résultat, puis un **profil cible**, et l'on travaille sur l'écart. Le mot important est « résultat ». On n'écrit pas « nous avons un outil de sauvegarde », mais « nous restaurons la gestion commerciale en huit heures ».

Les organisations françaises soumises à NIS 2 utiliseront plutôt le référentiel ReCyF de l'ANSSI, décrit au chapitre 74 du cours GRC. Un seul cadre suffit. On traduit ensuite vers les autres par une table de correspondance.

## 5.4 Écrire ce que l'on ignore

Un bon diagnostic contient une colonne « nous ne savons pas ». Sofia Renard y inscrit le nombre d'accès distants ouverts par les fabricants de machines dans les ateliers. L'aveu est inconfortable. Il évite que la direction prenne une absence d'information pour une absence de problème, et il justifie une première dépense modeste : aller voir.

[^c5-csf]: NIST, [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), février 2024.

---
