---
title: Chapitre 46 — Lire ISO 27002 sans la réciter
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

Quatre-vingt-treize mesures, c'est beaucoup. Lues à la file, elles endorment. Rangées, elles racontent une entreprise : ses règles, ses gens, ses locaux, ses machines. Ce chapitre donne la clé de lecture, les huit suivants expliquent chaque mesure.

## 46.1 Quatre tiroirs

Depuis 2022, les mesures sont réparties en quatre thèmes, selon ce sur quoi elles agissent.

| Thème | Nombre | Question |
|---|---:|---|
| **5. Organisation** | 37 | Quelles règles, quels rôles, quels partenaires ? |
| **6. Personnes** | 8 | Qui travaille pour nous, et que savent ces personnes ? |
| **7. Lieux et matériel** | 14 | Où cela se passe-t-il, et qui peut entrer ? |
| **8. Technique** | 34 | Comment les systèmes sont-ils protégés ? |

![Barres : 37 mesures d'organisation, 34 techniques, 14 sur les lieux, 8 sur les personnes](../../../../assets/grc-tome-iii-comprendre-et-appliquer-les-normes-grc-93-mesures.svg)

*La sécurité de l'information n'est pas d'abord une affaire de machines.*

L'édition précédente en comptait 114, rangées en quatorze chapitres. Rien d'important n'a disparu. Beaucoup ont été fusionnées, et onze sont nouvelles : le renseignement sur la menace (5.7), le cloud (5.23), la préparation de l'informatique à la continuité (5.30), la surveillance des locaux (7.4), la gestion des configurations (8.9), la suppression des données (8.10), leur masquage (8.11), la prévention des fuites (8.12), la surveillance des activités (8.16), le filtrage du web (8.23) et le codage sécurisé (8.28). Cette liste vaut un diagnostic rapide. Une entreprise restée sur une vieille politique a presque toujours ses trous à ces onze endroits.

## 46.2 Les attributs, ou comment trier

Chaque mesure porte cinq étiquettes : son type (préventive, détective, corrective), les propriétés protégées (confidentialité, intégrité, disponibilité), la fonction concernée (identifier, protéger, détecter, répondre, rétablir), la capacité opérationnelle, et le domaine de sécurité.

Ces étiquettes servent à poser des questions que la liste ne montre pas. Triez vos mesures en place par type. Si 80 % sont préventives et 5 % détectives, vous avez construit une maison avec de bonnes serrures et aucune alarme. Ce déséquilibre est le plus courant.

## 46.3 Une mesure n'est pas une case

Pour chaque mesure, les chapitres suivants donnent quatre choses : **le but**, **la mise en œuvre** en deux ou trois phrases, **la preuve** qu'un auditeur attend, et **l'erreur fréquente**. Le but vient toujours en premier. C'est lui qui permet d'adapter.

Prenez la mesure sur le bureau propre. Appliquée à la lettre, elle oblige des développeurs sans aucun papier à ranger un bureau vide. Comprise par son but, empêcher qu'un visiteur lise ou emporte une information, elle conduit à verrouiller les écrans et à vider les tableaux blancs des salles de réunion. C'est la même mesure. Une seule version sert à quelque chose.

On garde aussi en tête la taille de la structure. Une société de vingt personnes n'a pas besoin d'un comité des changements. Elle a besoin qu'aucune mise en production ne se fasse sans qu'une deuxième personne ait regardé. Les deux satisfont la mesure 8.32.

## 46.4 Par où commencer

Les 93 mesures n'ont pas la même valeur au même moment. Quand on part de peu, une douzaine apporte l'essentiel de la protection : l'inventaire (5.9), les droits d'accès (5.18), les fournisseurs (5.19 et 5.20), la préparation aux incidents (5.24), la sensibilisation (6.3), les départs (6.5), les comptes à privilèges (8.2), l'authentification (8.5), les logiciels malveillants (8.7), les vulnérabilités (8.8), la sauvegarde (8.13) et les journaux (8.15).

Les autres ne sont pas décoratives. Simplement, filtrer le web avant d'avoir des sauvegardes testées revient à repeindre la porte d'une maison sans toit.
