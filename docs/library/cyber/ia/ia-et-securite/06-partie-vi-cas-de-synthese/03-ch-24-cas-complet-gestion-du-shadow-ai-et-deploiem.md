---
title: 'Ch.24 — Cas complet : gestion du shadow AI et déploiement d’une alternative interne'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VI — Cas de synthèse
  - index.md
---

## 24.1 Diagnostic

L’audit shadow AI révèle que 85 % des gestionnaires utilisent ChatGPT pour résumer des dossiers (données de santé incluses), trois managers utilisent Claude pour des notes de synthèse, le juridique utilise Perplexity avec des noms d’assurés. L’analyse de risque montre une violation potentielle du RGPD (transfert hors UE sans DPA, pas de base légale pour le sous-traitant), une violation potentielle de l’obligation HDS (données de santé hébergées hors infrastructure certifiée), et un risque réputationnel (si une fuite est médiatisée).

## 24.2 Stratégie en cinq niveaux

**Détection** (semaines 1-2) : analyse des logs proxy, enquête anonyme auprès des collaborateurs. **Alternative interne** (semaines 3-12) : accélération du déploiement de l’assistant RAG comme outil officiel couvrant les cas d’usage identifiés. **Politique** (semaine 4) : publication de la politique d’usage IA avec les interdictions explicites (jamais de données de santé, jamais de données nominatives, jamais de documents confidentiels dans un LLM cloud non contractualisé). **Contrôle technique** (semaine 6) : blocage des APIs ChatGPT, Claude, et Perplexity sur le proxy pour les postes des gestionnaires et du juridique (accès maintenu pour la DSI à des fins de veille technique). **Sensibilisation** (continue) : sessions de formation sur les risques spécifiques, démonstration de l’alternative interne, communication managériale.

## 24.3 Résultats

À 6 mois, le shadow AI passe de 85 % à 15 % (usage résiduel principalement sur des tâches sans données sensibles — rédaction de mails, recherche d’information générique). La satisfaction des gestionnaires sur l’assistant RAG interne est de 78 % (principal reproche : temps de réponse plus lent que ChatGPT, qualité de réponse parfois inférieure sur les questions complexes — compensé par la pertinence sur les données NovaSanté et l’absence de risque de fuite).

**Ce qui reste à suivre** : un outil bloqué sur le poste peut être utilisé sur le téléphone personnel, et les fonctions d’IA apparaissent dans des logiciels déjà autorisés. L’audit est refait chaque semestre, avec les consentements OAuth et les extensions de navigateur.

## 24.4 La seconde vague : les agents clandestins

Au semestre suivant, l’audit trouve autre chose. Les gestionnaires ont adopté l’outil interne, mais trois personnes du service statistique ont installé un agent de code sur leur poste, et une assistante de direction utilise une extension qui lit ses courriels pour préparer des réponses. Personne n’a cherché à contourner une règle. L’outil était gratuit, utile et installé en deux minutes.

La méthode qui avait fonctionné la première fois ne suffit plus. Bloquer un site ne sert à rien quand l’agent dialogue avec un fournisseur autorisé. L’équipe croise donc trois sources : l’inventaire des logiciels et des extensions, les applications autorisées à lire les messageries, les connexions vers les fournisseurs d’IA depuis des programmes inattendus.

Chaque cas reçoit une réponse différente. Le service statistique avait un besoin réel : il obtient un environnement isolé, avec un agent approuvé et des données pseudonymisées. L’extension de messagerie est retirée, car elle donnait à un éditeur inconnu l’accès à la boîte d’une dirigeante. Karim va le lui expliquer en personne, sans reproche, et repart avec une demande précise que l’assistant interne pourra satisfaire au printemps.

-----
