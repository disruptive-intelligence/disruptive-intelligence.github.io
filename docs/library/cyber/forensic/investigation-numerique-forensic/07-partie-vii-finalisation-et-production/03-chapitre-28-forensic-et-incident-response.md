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

Ce chapitre articule le forensic avec le processus détaillé dans le cours [Réponse à incident](../../../detection/reponse-a-incident/index.md). L'usage de l'EDR est traité dans [DFIR avec l'EDR](../../dfir-avec-l-edr/index.md). Le forensic s'intègre dans l'IR à trois niveaux. Il alimente d'abord les décisions de **confinement**, en disant quels systèmes isoler et quels comptes désactiver, selon l'étendue réelle de la compromission. Il sert ensuite la **détection à l'échelle du parc** : les hash, les domaines C2, les traces de persistance et surtout les comportements identifiés sont recherchés sur toutes les machines, par le SIEM et l'EDR. Il nourrit enfin le **rapport et le RETEX**, avec la timeline, le mapping ATT&CK et les causes racines.

**Deux rythmes, une seule équipe.** Le conflit est toujours le même : la production veut réinstaller, l'enquête veut garder. Il se règle par une décision écrite, machine par machine :

| Machine | Décision type | Raison |
|---|---|---|
| **Premier poste touché** | RAM, image complète, conservation du disque | Il contient le vecteur initial |
| **Contrôleurs de domaine** | RAM, triage, journaux, puis reconstruction | Preuve centrale et service vital |
| **Serveur de données visé** | Triage, image si possible | Il dit ce qui a été volé |
| **Cinquantième poste chiffré** | Triage de quelques exemplaires, puis réinstallation | Il n'apprend plus rien |

**Ce que le forensic doit fournir, et quand.** L'enquête avance à son rythme, mais les échéances réglementaires, elles, sont fixes. Il faut donc livrer des réponses partielles, en disant ce qui reste incertain :

- **24 h** : est-ce réel, est-ce en cours, quels services sont touchés ? (alerte NIS 2 pour les entités concernées)
- **72 h** : des données personnelles sont-elles concernées, combien de personnes ? (CNIL, plainte pour l'assurance[^fo-lopmi])
- **1 mois** : cause racine, étendue, mesures prises (rapport final NIS 2)
- **Avant la remise en service** : l'attaquant a-t-il encore un accès ?

En France, NIS 2 est transposée par la loi Résilience, n° 2026-1234 du 23 décembre 2026, publiée au Journal officiel du 24 décembre ; ses décrets d'application restent à venir.

[^fo-lopmi]: Légifrance, [article L. 12-10-1 du Code des assurances](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052970).

---
