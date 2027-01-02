---
title: Chapitre 31 — Métriques et évaluation de la performance CTI
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie VII — Programme CTI et maturité
  - index.md
---

Les métriques de performance CTI sont le mécanisme qui justifie l'investissement et guide l'amélioration continue.

**Métriques de processus :** nombre de PIR adressés (sur le total des PIR actifs), temps moyen de traitement d'un rapport (de la réception à la dissémination), taux de FP des IoC injectés dans le SIEM (sur 80 alertes, 10 fausses donnent 12,5 % ; l'objectif, par exemple moins de 5 %, se fixe localement selon ce que l'équipe peut absorber), couverture des TTP pertinentes par des détections (% des techniques ATT&CK des acteurs surveillés couvertes par des règles).

**Métriques d'impact :** incidents détectés ou prévenus grâce à la CTI (le renseignement a-t-il conduit à une détection qui n'aurait pas eu lieu sans CTI ?), gaps de détection comblés (combien de nouvelles règles déployées grâce aux recommandations CTI), temps de réponse réduit (l'IR a-t-il été plus rapide grâce au contexte CTI ?), et qualité des attributions (les attributions ont-elles été confirmées ou révisées avec le temps ?).

**Métriques de maturité :** pourcentage des détections basées sur les TTP vs les IoC (un SOC qui ne détecte que les IoC reste au bas de la Pyramid of Pain ; les deux se complètent pourtant, car un IoC frais bloque tout de suite et une règle TTP dure plus longtemps), apport propre de chaque source (qu'a-t-elle appris que les autres ne disaient pas ? Deux sources bien exploitées valent mieux que six qui se recopient), et fréquence du feedback (le feedback loop est-il formalisé et régulier, ou inexistant ?).

**Le chiffre qui rend fier et ne prouve rien.** « Nous avons injecté 1,2 million d'indicateurs cette année. » Combien ont déclenché une alerte ? Combien d'alertes étaient justes ? Si la réponse est « trois », c'est le nombre trois qu'il faut présenter, en racontant ces trois histoires. Une direction retient mieux « nous avons fermé cet accès neuf jours avant qu'il soit vendu » qu'une courbe qui monte.

**Mesurer ses prévisions.** Notez dans un tableau chaque évaluation comportant une probabilité et une échéance. Un an plus tard, comptez. Sur vingt événements jugés « probables », entre onze et seize devraient s'être produits. S'ils se sont tous réalisés, vous étiez trop prudent. S'il n'y en a que cinq, vous étiez trop alarmiste. Peu d'équipes osent cet exercice, et c'est l'un des rares qui améliore réellement le jugement.

---
