---
title: 'Chapitre 5 — Direction et planification : définir ce qu''on cherche'
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie II — Le cycle du renseignement appliqué
  - index.md
---

## 5.1 Les PIR (Priority Intelligence Requirements)

Les PIR sont les questions stratégiques auxquelles la CTI doit répondre. Sans PIR, la CTI produit du bruit — des rapports intéressants mais non ciblés, des IoC par milliers sans priorisation, des analyses brillantes qui ne répondent à aucun besoin opérationnel. Les PIR sont la boussole qui oriente chaque étape du cycle.

Un bon PIR est spécifique (pas « que se passe-t-il dans la menace ? » mais « quels acteurs ciblent les opérateurs de distribution d'énergie en Europe, avec quelles TTP, et notre couverture de détection couvre-t-elle ces TTP ? »), mesurable (on peut évaluer si le PIR a reçu une réponse), orienté décision (la réponse au PIR doit conduire à une action — déployer des détections, ajuster la posture, informer la direction), et temporel (le PIR a une période de validité — il est réexaminé trimestriellement).

Les PIR sont co-construits avec le RSSI (qui apporte la vision stratégique et la connaissance des risques business), le SOC manager (qui apporte la connaissance des capacités de détection et des gaps), l'IR lead (qui apporte le retour d'expérience des incidents passés), et les métiers (qui apportent la connaissance des actifs critiques et des enjeux business). La CTI seule ne peut pas définir ses propres PIR — elle les définit avec ses consommateurs.

**D'une plainte à une question utile.** Un RSSI demande : « Tenez-moi au courant des rançongiciels. » C'est un sujet, pas une question. On creuse. Qu'est-ce qui vous inquiète ? « Que l'usine s'arrête. » Quelle décision devez-vous prendre bientôt ? « Je dois choisir en mars entre refaire les sauvegardes et segmenter le réseau de production. » La question apparaît alors d'elle-même : *« Au cours des douze derniers mois, lors des attaques par rançongiciel contre des industriels comparables, l'arrêt de production venait-il de la perte des sauvegardes ou de la propagation au réseau d'atelier ? »* Elle a une échéance, elle peut recevoir une réponse et cette réponse déplacera un budget.

**Combien de PIR ?** Entre trois et sept, rarement davantage. Une liste de vingt priorités n'en contient aucune. Quand un nouveau besoin arrive, demandez lequel des anciens il remplace. La discussion est désagréable et très utile : elle oblige à dire ce qui compte vraiment.

## 5.2 Des PIR aux IR et au plan de collecte

Chaque PIR se décline en **IR** (Intelligence Requirements) plus granulaires, qui eux-mêmes orientent le plan de collecte. Exemple de décomposition pour la mission MERIDIAN :

**PIR 1 :** Qui est UNC-VOLT ? → IR 1.1 : Quelles TTP caractéristiques UNC-VOLT utilise-t-il ? → IR 1.2 : Ces TTP correspondent-elles à un acteur connu ? → IR 1.3 : Quel est le sponsor présumé ? → Plan de collecte : analyse des artefacts IR, corrélation avec les bases ATT&CK, recherche dans les rapports communautaires et commerciaux.

**PIR 2 :** UNC-VOLT cible-t-il d'autres opérateurs d'énergie ? → IR 2.1 : Les IoC de l'incident EDE apparaissent-ils dans les feeds communautaires ? → IR 2.2 : Des incidents similaires ont-ils été signalés par l'ISAC énergie ? → Plan de collecte : partage d'IoC via MISP (ISAC énergie), requêtes auprès des contacts communautaires, monitoring des rapports vendor sur le secteur énergie.

**PIR 3 :** Quelle est la menace résiduelle pour EDE ? → IR 3.1 : Les mécanismes de persistance ont-ils tous été éradiqués ? → IR 3.2 : L'attaquant a-t-il d'autres points d'entrée (vulnérabilités non patchées, credentials non resetés) ? → Plan de collecte : revue des conclusions IR, audit des vulnérabilités exposées, monitoring dark web pour les credentials EDE.

**Le plan de collecte sur une ligne.** Pour chaque question, notez la source, ce que vous en attendez, la date limite et le nom de la personne qui s'en charge. Par exemple : « IR 2.2, incidents similaires dans l'énergie ; EE-ISAC ; réponse attendue de trois membres ; vendredi ; Élise. » Si une source n'est rattachée à aucune question, vous lisez pour le plaisir. Si une question n'a aucune source, vous venez de trouver une lacune, et il faut l'annoncer au commanditaire avant de rendre le rapport, pas après.

## 5.3 Fil rouge — MERIDIAN : les PIR

> **🔎 MERIDIAN — Épisode 4**
>
> Élise formule 5 PIR validés avec Thomas Kessler (RSSI d'EDE) et l'équipe Sentinelle.
>
> PIR 1 : Identité et attribution de UNC-VOLT (qui, sponsor, niveau de confiance)
> PIR 2 : Victimologie élargie (d'autres opérateurs énergie sont-ils ciblés ?)
> PIR 3 : Menace résiduelle pour EDE (l'attaquant va-t-il revenir ? par quel vecteur ?)
> PIR 4 : TTP à anticiper (quelles techniques futures utiliserait UNC-VOLT s'il revient ?)
> PIR 5 : Couverture de détection (nos détections couvrent-elles les TTP de UNC-VOLT ?)

---
