---
title: Chapitre 24 — Stress-test de la stratégie de cybersécurité
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie V — Stress-tester l'organisation (ch.23-27)
  - index.md
---

## Synopsis

Application du protocole à la stratégie cyber.

**Hypothèses stratégiques les plus fréquemment fragiles :** « notre périmètre est défini et contrôlé » (shadow IT, IoT, OT non inventorié), « nos sous-traitants appliquent nos exigences » (pas de vérification réelle), « notre plan IR fonctionne » (jamais testé), « notre sensibilisation est efficace » (mesurée en taux de complétion de e-learning, pas en résistance réelle au phishing ciblé).

Livrable type : rapport de stress-test stratégique avec hypothèses vérifiées / plausibles / fragiles, et recommandations priorisées.

## Une stratégie dit surtout ce qu'elle ne fera pas

Beaucoup de stratégies énumèrent tout : former, détecter, protéger, innover, se conformer. Un document qui choisit tout ne guide personne. La première question du stress-test est donc : « À quoi avons-nous renoncé ? » Si l'équipe ne trouve aucune réponse, elle possède un catalogue de projets et non une stratégie.

Demandez ensuite quel événement chaque axe est censé empêcher. Prenez le dernier incident réel et passez les cinq axes en revue. Lequel l'aurait arrêté ? Lequel l'aurait raccourci ? Si la réponse est « aucun » pour trois d'entre eux, l'investissement répond peut-être à une autre menace. Il faut alors la nommer.

## Quatre phrases à traduire

« **Notre périmètre est maîtrisé** » se traduit par : nous pouvons donner, en une journée, la liste des systèmes joignables depuis Internet et de leurs propriétaires. « **Nos fournisseurs respectent nos exigences** » devient : nous avons vérifié, chez les dix plus importants, un point précis au cours de l'année. « **Nos équipes sont sensibilisées** » : un message suspect est signalé en moins de dix minutes. « **Nous sommes conformes** » : nous connaissons les exigences satisfaites sur le papier et celles que nous avons réellement essayées.

La traduction oblige à choisir une observation. Elle déplaît parfois, parce qu'une phrase vague ne peut jamais être fausse.

## Tester la durée

Une stratégie s'étend sur trois ans, et le monde n'attend pas. Refaites la lecture avec trois changements plausibles : le budget diminue de 20 %, le principal fournisseur est racheté, les attaques automatisées deviennent dix fois plus rapides. Quels projets restent utiles dans tous les cas ? Ceux-là doivent commencer en premier. Quels projets n'ont de sens que si rien ne change ? Donnez-leur un point de contrôle, avec une date à laquelle on acceptera de les arrêter.

> **🪞 MIRRORGATE — Épisode 24 :** Stress-test de la stratégie 2025-2027 d'Hélio. 14 hypothèses implicites identifiées. 4 solides, 6 plausibles, 4 fragiles. La plus fragile : « notre architecture réseau empêche le pivot IT → OT ». Diane découvre 3 points de passage non documentés — dont un poste à double connexion, exactement le vecteur utilisé lors de l'incident passé. Non éliminé pendant la remédiation.

---
