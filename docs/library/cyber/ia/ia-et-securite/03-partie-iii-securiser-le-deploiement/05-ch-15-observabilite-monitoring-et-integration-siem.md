---
title: Ch.15 — Observabilité, monitoring et intégration SIEM
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 15.1 Logging

Chaque interaction avec le système IA doit être tracée. Le log minimal inclut le timestamp, l’identifiant de l’utilisateur, le prompt et la réponse (tronqués si la taille est prohibitive ; un simple hash ne permet aucune enquête), le modèle utilisé, les sources RAG consultées (identifiants des chunks), les actions de l’agent (si applicable), la latence, le coût (tokens consommés), et le résultat des guardrails (requête filtrée ? réponse filtrée ? raison ?).

Les logs eux-mêmes sont des données sensibles — ils contiennent en clair les questions et les réponses, qui peuvent inclure des données personnelles, des informations médicales, des données financières. Ils doivent être chiffrés at rest, avec un contrôle d’accès strict, et une durée de conservation définie (alignée avec la politique de rétention des données et les exigences RGPD).

## 15.2 Métriques opérationnelles

Les métriques de monitoring IA couvrent cinq domaines, dont aucun ne suffit seul.

La **performance** se mesure par la latence, le débit, le taux d’erreur et la disponibilité. La **qualité** demande un travail humain : erreurs relevées par échantillonnage, réponses corrigées, satisfaction des utilisateurs. La **sécurité** compte les injections détectées, les fuites bloquées et les actions d’agent refusées.

Le **coût** se suit par requête, par cas d’usage, et surtout en vitesse de dépense, qui révèle un abus bien avant la facture. L’**usage**, enfin, donne le volume par utilisateur ou groupe, les horaires et les types de demandes. C’est en le croisant avec les autres que l’on distingue un nouveau besoin d’un comportement anormal.

## 15.3 Détection d’abus

Les patterns suspects à surveiller incluent le volume anormal d’un utilisateur (extraction de données potentielle), les requêtes de type extraction (« liste tous les… », « donne-moi toutes les informations sur… », parcours méthodique d’identifiants), les tentatives de jailbreak répétées (l’utilisateur essaie différentes formulations pour contourner les guardrails), les requêtes hors périmètre (un gestionnaire de sinistres qui pose des questions sur la comptabilité ou les RH), et les patterns temporels anormaux (requêtes à 3h du matin, weekend, vacances).

## 15.4 Intégration SIEM/SOAR

Les événements du système IA doivent alimenter le SIEM existant pour permettre la corrélation avec les autres logs de sécurité. Un jailbreak détecté sur l’assistant peut être corrélé avec une connexion suspecte sur l’AD. Une injection détectée dans un ticket peut être corrélée avec l’identité du soumetteur. Un pic de requêtes peut être corrélé avec une alerte DLP sur les flux sortants.

L’intégration se fait typiquement via syslog ou via une API de collecte (Splunk HEC, Elastic API). Les alertes SIEM spécifiques à l’IA doivent être définies : jailbreak détecté, fuite de données détectée, action agent bloquée par le kill switch, modification d’un document source du RAG, échec d’authentification sur l’API du modèle.

Le monitoring des coûts mérite une attention particulière : un pic de consommation (tokens, GPU) peut être un signe d’abus (un utilisateur qui extrait massivement des données), d’attaque (DoS par prompts complexes), ou simplement d’un usage inattendu à investiguer.

## 15.5 Suivre un agent, pas seulement une conversation

Une conversation se relit, une action se reconstitue. Suivre un agent demande donc **une trace par tâche** : demande initiale, étapes, outils appelés avec leurs paramètres, résultats, validations humaines, fin. Les conventions d’OpenTelemetry pour l’IA générative donnent un vocabulaire commun.[^otel]

Chaque événement porte **deux identités**, celle de l’agent et celle de la personne qui l’a sollicité. Et les journaux sont écrits **ailleurs**, par le harnais ou la passerelle et non par l’agent, puis stockés là où il n’a aucun droit.

Les écarts qui méritent une alerte sont assez faciles à énoncer : un outil jamais utilisé, un premier accès à une ressource sensible, des refus répétés, une boucle, la lecture d’un contenu externe suivie d’un envoi, la modification d’une consigne ou d’une mémoire.

Reste une limite déjà rencontrée au ch. 1 : le raisonnement affiché aide à comprendre, il ne fait pas foi. Seuls les appels d’outils réellement exécutés prouvent ce qui s’est passé.

[^otel]: OpenTelemetry, [conventions sémantiques pour l’IA générative](https://opentelemetry.io/docs/specs/semconv/gen-ai/).

-----
