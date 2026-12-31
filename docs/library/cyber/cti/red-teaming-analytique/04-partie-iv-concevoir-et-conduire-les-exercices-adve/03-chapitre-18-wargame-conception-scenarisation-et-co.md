---
title: 'Chapitre 18 — Wargame : conception, scénarisation et conduite'
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

## Synopsis

Méthodologie complète de conception.

**Phase 1 — Cadrage :** objectif, participants, format, durée. **Phase 2 — Scénarisation en couches :** couche de fond (contexte géopolitique et sectoriel), couche initiale (situation de départ), injects scriptés, branches conditionnelles (si Blue fait X, Red fait Y). **Phase 3 — Règles du jeu :** déroulement des tours, simulation du temps, évaluation des décisions, arbitrage des résultats. **Phase 4 — Logistique :** salle, supports, rôles, observateurs, enregistrement.

**Variantes thématiques traitées dans ce chapitre :**

- Wargame de crise cyber (incident majeur, 5 phases : alerte, confinement, escalade, éradication, recovery). Les dilemmes : payer/ne pas payer, communiquer/se taire, couper/maintenir l'OT, signaler/attendre.
- Wargame géopolitique (horizon long, multi-couches : géopolitique, informationnelle, cyber, organisationnelle).
- Wargame supply chain (spécificité : le Blue ne contrôle pas les défenses des tiers, doit décider avec une opacité réaliste).

Erreurs courantes : scénario trop complexe, trop facile, Red qui joue pour « gagner » au lieu de jouer avec réalisme, wargame sans objectif clair.

## Quatre semaines avant : la préparation concrète

**La première semaine** sert à choisir une question et à obtenir l'accord du commanditaire sur les limites. Demandez-lui quelle conclusion le dérangerait le plus. Sa réponse indique souvent le véritable sujet.

**La deuxième semaine** est consacrée au terrain. On rencontre les personnes qui connaissent la réalité : combien de temps faut-il pour restaurer, qui possède les clés, quel service ne supporte pas l'arrêt ? Les délais du jeu doivent provenir de ces entretiens. Un arbitre qui les invente sera contredit au deuxième tour, et l'exercice perdra son autorité.

**La troisième semaine**, on écrit la situation initiale, les événements communs et les principales branches. Il est inutile de tout prévoir. Trois branches préparées et une bonne connaissance du sujet suffisent pour improviser les autres.

**La quatrième semaine**, on joue une fois avec quelques collègues complices. Cet essai révèle les consignes ambiguës, les documents manquants et surtout les tours trop longs. Presque tous les concepteurs doivent ensuite retirer un tiers du contenu.

## Construire un vrai dilemme

Un dilemme oppose deux bonnes raisons. « Faut-il prévenir les clients ? » n'en est pas un si tout le monde répond oui. Il le devient si l'on ajoute que la police demande vingt-quatre heures de silence pour suivre l'argent, tandis que des clients utilisent en ce moment même le service compromis. Chaque choix coûte alors quelque chose à quelqu'un.

Vérifiez la qualité d'un dilemme en le soumettant séparément à trois collègues. S'ils donnent la même réponse en une minute, il s'agit d'une question de cours.

## Le jour venu

Commencez par les règles de sécurité : les messages portent la mention « EXERCICE », aucun système réel n'est modifié, et un mot interrompt la simulation. Prévenez les services susceptibles d'entendre une conversation inquiétante. Un message d'exercice mal identifié, transféré hors du groupe, peut déclencher une véritable alerte.

Surveillez ensuite le rythme. Un silence de deux minutes peut être très utile, car quelqu'un est peut-être en train de comprendre que personne n'a l'autorité nécessaire. Résistez à l'envie de le combler. Si le groupe s'enlise réellement, faites avancer l'horloge : « Il est 17 heures, vous n'avez pas décidé, voici ce qui s'est passé. » Ne pas décider est aussi une décision, et le jeu doit le montrer.

> **🪞 MIRRORGATE — Épisode 18 :** Premier wargame d'Hélio. Scénario ransomware avec exfiltration. Tour 3 : le RSSI veut confiner. Le directeur de production refuse — livraison ESA dans 5 jours. Le DG hésite. Personne ne sait qui a l'autorité de trancher. « Ce conflit d'autorité est exactement ce qu'on cherchait. »

---
