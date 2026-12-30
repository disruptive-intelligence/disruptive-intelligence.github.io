---
title: Chapitre 29 — Modèles de maturité et amélioration continue
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

## 29.1 Les cinq niveaux

Un modèle de maturité décrit la façon dont une activité est menée, pas la quantité d'outils.

| Niveau | Description | Signe reconnaissable |
|---|---|---|
| **1 — Initial** | Au cas par cas, selon les personnes | « Demandez à Paul, c'est lui qui sait » |
| **2 — Répétable** | Des pratiques existent pour les activités principales | Chaque équipe a sa manière de faire |
| **3 — Défini** | Processus documentés, appliqués partout | Un remplaçant peut prendre le relais |
| **4 — Géré** | Pilotage par des indicateurs fiables | On détecte une dérive avant l'incident |
| **5 — Optimisé** | Amélioration permanente, anticipation | Les processus évoluent d'eux-mêmes |

Un SMSI certifié ISO 27001 correspond en gros au niveau 3, puisqu'il suppose des processus définis et appliqués, avec des éléments du niveau 4 pour la mesure. La norme n'attribue toutefois aucun niveau de maturité.

Viser le niveau 5 partout n'a pas de sens. Le bon niveau est celui qui correspond au risque. Une ETI peut raisonnablement viser 3 sur l'ensemble, et 4 sur les trois domaines dont dépend sa survie.

## 29.2 Conduire une auto-évaluation

L'auto-évaluation se fait par domaine, avec les personnes concernées, et chaque note s'appuie sur une preuve. Sans preuve, on retient le niveau inférieur. On note l'existant et non le projet en cours : « nous sommes en train de déployer » vaut 1, pas 3. Faire évaluer séparément le responsable et l'équipe donne souvent deux notes différentes, et c'est cet écart qui mérite la discussion.

Le résultat se présente en trois colonnes : niveau actuel, niveau visé, écart. Les *tiers* du NIST CSF ressemblent à des niveaux de maturité, mais ils décrivent la rigueur avec laquelle l'organisation gouverne et gère son risque ; on évite de les additionner ou d'en faire une moyenne.

## 29.3 Améliorer sans s'épuiser

Le cycle PDCA prend ici sa forme concrète : des indicateurs alimentent une revue, la revue décide d'actions, les actions améliorent des mesures, et l'on mesure de nouveau. Trois sources nourrissent ce cycle mieux que les autres. Les **incidents** montrent ce qui cède réellement. Les **tests**, comme les exercices communs entre attaque et défense (*purple team*), vérifient qu'une protection fonctionne au lieu de le supposer. Les **audits** apportent un regard extérieur.

La maturité baisse aussi. Un départ, une réorganisation ou une fusion suffisent. Une évaluation annuelle sert autant à constater des progrès qu'à repérer des reculs.

---
