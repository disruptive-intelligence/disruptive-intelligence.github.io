---
title: Chapitre 35 — Métriques SOC, reporting et maturité
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VII — SOC avancé et maturité
  - index.md
---

On améliore ce que l'on mesure, dit-on souvent. On améliore surtout le **chiffre** que l'on mesure, ce qui n'est pas la même chose. Un SOC évalué sur le nombre d'alertes closes apprendra vite à en clore beaucoup. Le choix des mesures est donc une vraie décision, et chacune a un effet secondaire qu'il vaut mieux connaître.

## 35.1 Les mesures utiles

Deux délais résument le travail d'un SOC. Le **délai de détection** (MTTD, *Mean Time to Detect*) sépare l'action malveillante de sa découverte. Le **délai de réponse** (MTTR, *Mean Time to Respond*) sépare la découverte de l'arrêt de la menace. Dans FALCONWATCH, le premier est de 47 h 30, entre l'infection de samedi 08 h 12 et l'alerte de lundi 07 h 42 ; le second est de 1 h 33, jusqu'au confinement complet. La seconde valeur est bonne, la première est le vrai sujet.

D'autres mesures disent si l'équipe tient et si la détection fonctionne vraiment :

| Mesure | Ce qu'elle dit | Piège |
|---|---|---|
| **Délai de détection (MTTD)** | Temps entre l'entrée et la première alerte utile | La moyenne cache les pires cas : donner aussi la **médiane** |
| **Délai de prise en charge** | Temps avant qu'un analyste ouvre l'alerte | Pousse à « ouvrir » sans traiter |
| **Délai de confinement (MTTR)** | Temps entre l'alerte et l'arrêt de la menace | Définition variable : l'écrire |
| **Taux de faux positifs, par règle** | Quelles règles corriger | Un taux global ne sert à rien |
| **File d'attente et âge** | L'équipe suit-elle ? | Clore vite pour faire joli |
| **Sources muettes** | Que ne voit-on plus ? | Presque jamais mesuré |
| **Règles testées** | La détection marche-t-elle vraiment ? | Compter les règles sans les tester |
| **Origine de la découverte** | Trouvé par nous, ou annoncé par un tiers ? | — |

Les **sources muettes** mériteraient de figurer sur tous les tableaux de bord. Un pare-feu qui a cessé d'envoyer ses journaux il y a trois semaines ne produit aucune alerte, et tous les autres indicateurs s'améliorent.

La dernière ligne, l'**origine de la découverte**, est sans doute la plus honnête. En 2025, **52 %** des organisations suivies par Mandiant ont trouvé elles-mêmes le premier signe[^s35-mt]. Pour les autres, quelqu'un d'extérieur a prévenu.

## 35.2 Parler à la direction

Une direction ne lit pas un tableau de vingt indicateurs, et elle a raison. Trois chiffres suffisent, chacun avec sa **tendance** et la **décision** que l'on demande. « Nous ne voyons pas 40 serveurs, voici ce qu'il faudrait pour les couvrir » convainc mieux que « 12 000 alertes traitées ce mois-ci ». Le premier message décrit un risque et propose un choix. Le second prouve seulement que l'on a été occupé.

## 35.3 Les niveaux de maturité

La maturité d'un SOC se décrit souvent en quatre niveaux :

- **Niveau 1, réactif** : le SOC traite les alertes de ses outils, mais n'écrit pas ses propres détections et ne chasse pas.
- **Niveau 2, proactif** : quelqu'un écrit des règles à partir du renseignement sur la menace, et l'équipe chasse régulièrement.
- **Niveau 3, mesuré** : les détections sont testées, les écarts suivis, et les tâches répétitives automatisées.
- **Niveau 4, guidé par la menace** : le renseignement oriente toute la stratégie de détection, et la vérification est continue.

Il ne s'agit pas d'une course. Un petit SOC solide au niveau 2, qui connaît ses angles morts, protège mieux qu'une équipe qui affiche le niveau 4 sans avoir jamais rejoué une seule attaque. Le référentiel **SOC-CMM**, gratuit, aide à s'évaluer domaine par domaine plutôt que globalement.

## 35.4 Calculer sans se tromper

Les moyennes trompent, et les délais de SOC en sont l'exemple parfait. Prenons dix alertes, traitées en 5, 6, 6, 7, 8, 8, 9, 10, 12 et **480** minutes :

- **moyenne** : 55 minutes. Personne n'a vécu cela ;
- **médiane** : 8 minutes. C'est le quotidien ;
- **maximum** : 8 heures. **C'est là qu'est le problème.**

Un tableau de bord qui n'afficherait que la moyenne raconterait une histoire qui n'est arrivée à personne. Celui qui n'afficherait que la médiane cacherait la seule alerte qui compte. On présente donc les trois. Et l'on précise toujours à partir de quand le chronomètre démarre : l'attaque, l'alerte, ou son ouverture ? Deux SOC peuvent afficher le même MTTR en mesurant des choses très différentes.

[^s35-mt]: Google Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).

---
