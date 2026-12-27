---
title: Chapitre 28 — Forensic et incident response
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VII — Finalisation et production
  - index.md
---

intégration opérationnelle

Ce chapitre articule le forensic avec le processus détaillé dans le cours [Réponse à incident](../../../detection/reponse-a-incident/index.md). L'usage de l'EDR est traité dans [DFIR avec l'EDR](../../dfir-avec-l-edr/index.md). Le forensic s'intègre dans l'IR à trois niveaux :

- **Confinement** : il dit quels systèmes isoler et quels comptes désactiver, selon l'étendue réelle.
- **Détection à l'échelle du parc** : il produit les IoC et surtout les comportements à rechercher partout.
- **Rapport et RETEX** : timeline, mapping ATT&CK et causes racines.

**Deux rythmes, une seule équipe.** Le conflit est toujours le même : la production veut réinstaller, l'enquête veut garder. Il se règle par une décision écrite, machine par machine :

| Machine | Décision type | Raison |
|---|---|---|
| **Premier poste touché** | RAM, image complète, conservation du disque | Il contient le vecteur initial |
| **Contrôleurs de domaine** | RAM, triage, journaux, puis reconstruction | Preuve centrale et service vital |
| **Serveur de données visé** | Triage, image si possible | Il dit ce qui a été volé |
| **Cinquantième poste chiffré** | Triage de quelques exemplaires, puis réinstallation | Il n'apprend plus rien |

**Ce que le forensic doit fournir, et quand :**

- **24 h** : est-ce réel, est-ce en cours, quels services sont touchés ? (alerte NIS 2 pour les entités concernées)
- **72 h** : des données personnelles sont-elles concernées, combien de personnes ? (CNIL, plainte pour l'assurance[^fo-lopmi])
- **1 mois** : cause racine, étendue, mesures prises (rapport final NIS 2)
- **Avant la remise en service** : l'attaquant a-t-il encore un accès ?

En France, la loi Résilience, qui transpose NIS 2, a été adoptée par le Parlement le 15 décembre 2026 ; ses décrets d'application restent à venir.

[^fo-lopmi]: Légifrance, [article L. 12-10-1 du Code des assurances](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052970).

---
