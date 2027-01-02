---
title: Chapitre 65 — COBIT et ITIL
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

la sécurité dans la gestion de l'informatique

Le RSSI parle de mesures, le directeur informatique de services, et la direction de résultats. COBIT et ITIL ne sont pas des référentiels de sécurité. Ils expliquent comment fonctionne la maison dans laquelle la sécurité doit trouver sa place.

## 65.1 COBIT, qui décide et pourquoi

**COBIT**, publié par l'ISACA, traite de la **gouvernance** de l'information et des technologies. Il sépare nettement deux activités. Gouverner, c'est évaluer les options, fixer le cap et surveiller. C'est le rôle du conseil et de la direction générale. Gérer, c'est planifier, construire, exploiter et contrôler. C'est le rôle des équipes.

Cette séparation règle des disputes interminables. Décider que l'entreprise accepte deux jours d'arrêt relève de la gouvernance. Choisir la technologie de sauvegarde relève de la gestion. Quand un comité de direction débat du modèle de pare-feu, les rôles sont inversés.

La version **COBIT 7**, lancée le 19 novembre 2026, succède à COBIT 2019. Elle simplifie la démarche de conception, met à jour les objectifs, propose trois niveaux d'évaluation et intègre des scénarios de risque liés à l'IA[^c65-cobit]. Les certifications obtenues sur la version précédente ne deviennent pas inutiles du jour au lendemain, mais une offre de formation achetée en 2027 devrait viser la nouvelle.

Une ETI n'a pas besoin de déployer COBIT. Elle peut en emprunter la question centrale : pour chaque objectif de l'entreprise, de quoi l'informatique doit-elle être capable, et qui en répond ?

## 65.2 ITIL, rendre un service qui tient

**ITIL** rassemble de bonnes pratiques de gestion des services informatiques. Ses mots sont partout : incident, problème, changement, demande, niveau de service. Sa cinquième version est parue au début de 2026[^c65-itil].

Un RSSI doit en connaître quatre, parce qu'ils ne veulent pas dire la même chose que dans son métier.

| Terme | Sens en gestion de services | Piège pour la sécurité |
|---|---|---|
| **Incident** | Un service est interrompu ou dégradé | Un vol de données silencieux n'interrompt rien ; il sera ignoré |
| **Problème** | La cause d'un ou plusieurs incidents | C'est l'équivalent de la recherche de cause racine |
| **Changement** | Toute modification d'un élément de service | Le correctif urgent doit y avoir une voie rapide |
| **Demande** | Un besoin standard, comme un accès | C'est là que se glissent les droits excessifs |

Le premier piège est le plus sérieux. Un centre de services jugé sur sa rapidité fermera le ticket en réinstallant le poste. L'utilisateur est content, la preuve est détruite. Il suffit d'une règle écrite avec l'équipe : tel signe, on n'éteint pas, on appelle la sécurité.

## 65.3 S'installer dans l'existant

La tentation est de créer ses propres circuits : un outil pour les vulnérabilités, un autre pour les exceptions, un troisième pour les risques. Les équipes reçoivent alors des demandes de partout. Mieux vaut entrer dans l'outil de tickets qu'elles regardent déjà, avec une catégorie et un délai.

L'inventaire de gestion des services, souvent appelé **CMDB**, peut servir d'inventaire des actifs, si l'on y ajoute la criticité et le propriétaire. Le comité des changements peut examiner la sécurité, si l'on lui fournit trois questions. Et le catalogue de services donne la liste des activités pour le bilan d'impact.

## 65.4 ISO 20000, la version certifiable

**ISO/IEC 20000-1** définit les exigences d'un système de management des services. Elle partage l'ossature d'ISO 27001. Un infogérant a parfois les deux, ce qui intéresse ses clients : l'une dit qu'il rend un service régulier, l'autre qu'il le protège. Aucune ne dispense de lire le contrat.

[^c65-cobit]: ISACA, [ISACA Launches Updated COBIT 7](https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-updated-cobit-7-with-enhanced-assessment-model-and-modern-digital-platform), 19 novembre 2026.
[^c65-itil]: ITSM.tools, [ITIL (Version 5) Explained](https://itsm.tools/itil-version-5-explained-key-changes-lifecycle-ai-governance/), 2026.
