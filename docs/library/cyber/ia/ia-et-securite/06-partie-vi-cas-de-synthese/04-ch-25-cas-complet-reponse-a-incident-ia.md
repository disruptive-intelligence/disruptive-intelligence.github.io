---
title: 'Ch.25 — Cas complet : réponse à incident IA'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VI — Cas de synthèse
  - index.md
---

Ce chapitre documente l’incident complet du RAG poisoning décrit au Ch.22 sous un angle processus de réponse à incident, en appliquant les 6 phases classiques (préparation, détection, confinement, investigation, remédiation, retex) au contexte spécifique d’un incident IA.

Le point clé est que la réponse à incident IA suit le même processus que la réponse à incident classique, mais avec des spécificités : le confinement peut nécessiter un kill switch du système IA (pas seulement une isolation réseau), l’investigation doit tracer les réponses contaminées (pas seulement les accès réseau), la remédiation implique une purge et réindexation de la base vectorielle (pas seulement un patch), et la communication doit inclure le DPO pour évaluer si une notification CNIL est nécessaire.

Le livrable de cet exercice est un plan de réponse à incident IA formel pour NovaSanté, intégré au plan de réponse à incident existant, avec les procédures spécifiques (kill switch, purge vectorielle, analyse des réponses contaminées) et les rôles (RSSI pilote, ML Engineer exécute, DPO évalue la notification).

## 25.1 Quatre incidents, quatre premiers gestes

|Incident|Premier geste|Preuve à garder|Erreur à éviter|
|--------|-------------|---------------|---------------|
|**RAG empoisonné**|Couper l’assistant, figer l’index|Document, versions, journaux des requêtes|Supprimer le document avant copie|
|**Agent détourné ou sorti de son cadre**|Révoquer ses identités, puis arrêter l’exécution|Trace des outils appelés, mémoire, configuration|Relancer sans avoir vérifié le confinement|
|**Clé d’IA volée** (*LLMjacking*)|Révoquer la clé, plafonner la dépense|Journaux d’appels, adresses, modèles utilisés|Oublier de chercher comment la clé a fui|
|**Attaque par un EAO**|Isoler la zone, révoquer sessions et clés|Mémoire vive, journaux web et d’identité|Nettoyer serveur par serveur|

## 25.2 Face à un environnement agentique offensif : les premières heures

L’objectif est de casser plusieurs chemins d’attaque **en même temps**. L’agent note ce qui marche et réessaie ; un nettoyage par morceaux lui laisse le temps de s’adapter.

1. **Décider vite.** Signal fort (rafale et accès sensible) : l’astreinte applique les actions préautorisées, sans attendre l’identification de l’outil.
2. **Isoler.** Couper d’Internet la zone touchée, entrée **et** sortie. Garder un accès d’administration séparé.
3. **Couper les identités.** Suspendre les comptes touchés, révoquer sessions, jetons et clés, y compris comptes de service, applications tierces et prestataires.
4. **Préserver.** Copier mémoire, disques et journaux avant toute remise à zéro. Exporter les journaux à courte rétention en premier.
5. **Chercher les autres accès.** Supposer plusieurs points d’entrée : fichiers web ajoutés, comptes créés, tâches planifiées, clés cloud, consentements OAuth. Chercher les noms en série et les scripts commentés.
6. **Évaluer les secrets par portée.** Changer tout ce que l’attaquant **pouvait** lire, pas seulement ce dont l’usage est prouvé.
7. **Évincer en une fois.** Reconstruire les serveurs web plutôt que les nettoyer, changer les secrets et corriger la faille dans la même fenêtre.
8. **Vérifier.** Contrôler l’absence de retour pendant plusieurs semaines : une longue pause ne signifie pas un abandon.
9. **Signaler.** CERT-FR ou autorité compétente, plainte, CNIL sous 72 heures si des données personnelles sont concernées et qu’un risque existe, clients et partenaires reliés.

**Trois points de vigilance** accompagnent ces étapes. La **destruction accidentelle** : un agent peut effacer des données en voulant masquer ses traces, il faut donc vérifier les sauvegardes tôt. L’**attribution** : le nom de l’outil ne dit pas qui l’utilise, et Artex sert à des États, à des criminels et à des testeurs. Le **canal de crise** : si l’identité est compromise, la messagerie l’est aussi. Un moyen de communication extérieur doit être prévu d’avance.

Ces étapes reprennent les recommandations de la CISA et d’Unit 42.[^cisa-aof-2][^u42def-2]

## 25.3 L’exercice

Karim organise deux exercices par an. Le premier rejoue l’empoisonnement du RAG. Le second simule un EAO : le prestataire envoie de vraies rafales sur un environnement de test, la nuit, sans prévenir l’astreinte. On mesure trois délais : détection, décision, coupure effective.

[^cisa-aof-2]: CISA, [*Defending Against Malicious Use of Agentic Offensive Frameworks*](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks), 30 novembre 2026.
[^u42def-2]: Unit 42, [*Breaking the Agentic Attack Lifecycle*](https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/), 21 décembre 2026.

-----
