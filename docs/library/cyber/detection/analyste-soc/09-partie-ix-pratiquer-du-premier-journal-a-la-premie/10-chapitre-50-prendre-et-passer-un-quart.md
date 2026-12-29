---
title: Chapitre 50 — Prendre et passer un quart
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

![Grande salle d'exploitation avec des dizaines de postes et des opérateurs au travail](../../../../assets/analyste-soc-salle-athenes.webp)

*Le centre d'exploitation des Jeux d'Athènes, en 2004. À cette échelle, seule une consigne écrite survit au changement d'équipe. Photo : Mastman49631, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:TOC-01.jpg), domaine public, recadrée.*

Un SOC qui travaille jour et nuit est une course de relais. Une enquête commencée à 21 h sera terminée par quelqu'un d'autre, qui n'a rien vu de ce qui précède. Beaucoup d'incidents mal gérés ne le sont pas par manque de compétence, mais parce qu'une information est restée dans la tête de celui qui rentrait dormir.

## 50.1 Les quinze premières minutes

L'envie d'ouvrir tout de suite la première alerte est forte. Un quart d'heure de mise en route évite pourtant de travailler à l'aveugle :

- [ ] Lire les consignes de l'équipe précédente, et poser les questions **de vive voix**.
- [ ] Vérifier les sources muettes et l'état des outils.
- [ ] Parcourir la file : critiques, puis **les plus anciennes**.
- [ ] Reprendre les tickets en attente : la réponse est-elle arrivée ?
- [ ] Noter ce qui est prévu : scan, déploiement, test d'intrusion.
- [ ] Lire les alertes du CERT-FR du jour.
- [ ] Savoir **qui est d'astreinte**, et à quel numéro.

Le cinquième point, « ce qui est prévu », fait gagner beaucoup de temps. Savoir qu'un scan de vulnérabilités démarre à 10 h transforme cinquante alertes inquiétantes en une ligne dans le carnet.

## 50.2 Pendant le quart

Pendant le quart, la discipline tient en quelques habitudes. On mène **une enquête à la fois** : en ouvrir cinq, c'est n'en finir aucune, et mélanger les adresses. Au bout de trente minutes sans avancer, on **demande un second regard**. Ce n'est pas un aveu de faiblesse ; expliquer le problème à voix haute suffit souvent à trouver ce que l'on ne voyait pas.

On écrit au fil de l'eau, comme au § 44.4. Et toute consigne reçue oralement se confirme par écrit, y compris quand elle vient d'un responsable pressé. « On m'a dit de laisser passer » n'est pas une trace.

## 50.3 Les quinze dernières minutes

Le passage de consignes est le moment où l'information se perd. Une bonne consigne permet à quelqu'un d'agir sans vous rappeler :

| À transmettre | Mauvais | Bon |
|---|---|---|
| **Cas ouvert** | « J'ai un truc sur un poste RH » | « Ticket 1482 : poste RH-14, lien cliqué, saisie non confirmée, j'attends l'appel de la personne, prévu à 14 h » |
| **Surveillance** | « Garder un œil sur l'IP » | « Alerter si un poste contacte 203.0.113.50 avant vendredi, lié au ticket 1482 » |
| **Panne** | « Le proxy bugge » | « Journaux du proxy absents depuis 11:20 UTC, réseau prévenu, donc pas de vue web » |

Dans la colonne de droite, chaque phrase contient un numéro, un fait, une attente et une échéance. Celle du milieu ne contient qu'une impression.

La panne compte autant que l'alerte : l'équipe suivante doit savoir ce qu'elle **ne voit pas**.

Un modèle de passage de consignes est en annexe E.

---
