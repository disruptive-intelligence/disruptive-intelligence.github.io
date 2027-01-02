---
title: Annexe C — Checklists réutilisables
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Annexes
  - index.md
---

## Checklist avant déploiement d’un système IA

- [ ] Threat model spécifique documenté
- [ ] Classification du système selon l’AI Act (inacceptable / haut risque / limité / minimal)
- [ ] Si données personnelles : nécessité d’une AIPD examinée avec le DPO, décision consignée, AIPD achevée si le risque est élevé
- [ ] Base légale RGPD identifiée et documentée
- [ ] RBAC vectoriel implémenté et testé (si RAG)
- [ ] Sanitization des sources activée (si RAG)
- [ ] Guardrails en entrée et sortie configurés et testés
- [ ] Red teaming IA réalisé avec rapport (Garak ou PyRIT + tests manuels adaptés aux défenses)
- [ ] Seuils de fuite/hallucination mesurés et acceptables
- [ ] Human-in-the-loop implémenté pour les actions critiques (si agent)
- [ ] Allow-list d’actions configurée (si agent)
- [ ] Kill switch testé (si agent)
- [ ] Triade évitée : pas de contenu non fiable, données sensibles et sortie externe réunis sans validation (si agent)
- [ ] Identité propre à l’agent, jetons courts, droits réels relevés et comparés au dossier (si agent)
- [ ] Journaux écrits et stockés hors de portée de l’agent (si agent)
- [ ] Serveurs MCP, compétences et connecteurs approuvés, version figée
- [ ] Aucune interface d’administration, d’inférence ou de base vectorielle accessible depuis Internet
- [ ] Plafonds de dépense, de tokens et d’étapes configurés
- [ ] Monitoring et intégration SIEM opérationnels
- [ ] DPA signé avec le fournisseur de modèle (si cloud), avec préavis en cas de changement de modèle
- [ ] Politique d’usage IA rédigée et communiquée
- [ ] Formation des utilisateurs réalisée
- [ ] Plan de réponse à incident IA formalisé
- [ ] Décision go/no-go formelle par le RSSI

## Checklist pendant l’exploitation

- [ ] Monitoring des alertes IA (injection, fuite, action bloquée) opérationnel
- [ ] Revue périodique des logs (mensuelle minimum)
- [ ] Suivi des métriques de performance et de qualité
- [ ] Suivi des coûts
- [ ] Red teaming périodique (trimestriel minimum)
- [ ] Mise à jour des guardrails et des techniques de détection
- [ ] Revue des permissions RBAC (alignement avec l’annuaire)
- [ ] Monitoring du drift (si ML classique)
- [ ] Mise à jour des dépendances (SCA)
- [ ] Suivi de la politique d’usage (taux de shadow AI résiduel)
- [ ] Agents sans propriétaire recherchés et arrêtés
- [ ] Clés d’API et consentements OAuth inutilisés révoqués, y compris chez les prestataires
- [ ] Tests rejoués après tout changement de modèle, d’outil, de droit ou de source

## Checklist face aux environnements agentiques offensifs

- [ ] Inventaire externe à jour, avec un responsable par service exposé
- [ ] Équipements industriels, administration, accès distants et bases de données retirés d’Internet ou filtrés
- [ ] Procédure de coupure d’Internet par zone, écrite et testée la nuit
- [ ] Personnes habilitées à couper joignables à toute heure, avec suppléants
- [ ] Protection provisoire possible en moins de 24 heures sur une faille critique exposée
- [ ] MFA partout où c’est exposé, résistante à l’hameçonnage pour l’administration
- [ ] Plafonds d’actions et de volume par session, compte et jeton
- [ ] Limites d’horaires et de pays là où le métier le permet
- [ ] Clés longues remplacées ou limitées par réseau et par usage
- [ ] Journaux applicatifs, cloud et d’identité centralisés, 90 jours au moins
- [ ] Alerte sur les rafales suivies de pauses, croisée avec un accès sensible
- [ ] Leurres en place : faux identifiants, compte et point d’administration factices
- [ ] Actions réversibles préautorisées pour le SOC, y compris externalisé (contrat vérifié)
- [ ] Sauvegardes immuables, administrées séparément, restauration testée
- [ ] Mode dégradé écrit pour chaque métier (PCA)

## Checklist pour un agent de code

- [ ] Agent exécuté dans un conteneur ou une machine distante, sans secret de longue durée
- [ ] Accès réseau limité aux dépôts de paquets et services nécessaires
- [ ] Jeton propre à l’agent, limité au dépôt, expirant vite
- [ ] Fichiers de configuration d’agent relus à l’ouverture d’un projet et suivis comme du code
- [ ] Extensions, compétences et serveurs MCP pris dans une liste interne
- [ ] Délai de quelques jours avant d’accepter une nouvelle version de paquet
- [ ] Dossiers de sessions de l’agent couverts par l’EDR et purgés régulièrement
- [ ] Dans la chaîne d’intégration : lecture du contenu non fiable séparée de toute étape disposant de secrets
- [ ] Fusion et publication approuvées par une personne identifiée

## Checklist pour un agent de navigateur ou de bureau

- [ ] Profil ou session dédié, sans les comptes personnels ni les accès d’administration
- [ ] Liste des sites et applications autorisés
- [ ] Validation humaine avant tout envoi, achat, publication ou suppression
- [ ] Lecture d’écran désactivée sur les postes qui traitent des données sensibles
- [ ] Mémoire consultable, effaçable, sans secret
- [ ] Réglages vérifiés après chaque mise à jour majeure du système ou du navigateur

## Checklist avant de choisir un fournisseur de modèle ou d’inférence

- [ ] Ce qui est écrit sur disque est connu, fonction par fonction (réponses, lots, entraînement, contrôle des abus)
- [ ] Hébergeur réel du modèle et sous-traitants nommés dans le contrat
- [ ] Clés limitées par modèle, réseau et montant, révocables à la source en quelques minutes
- [ ] Plafond de dépense qui coupe le service
- [ ] Version du modèle figée, avec préavis de retrait
- [ ] Notification d’incident rapide, y compris pour un sous-traitant de second rang
- [ ] Solution de repli testée si le fournisseur s’arrête

## Checklist en cas d’incident IA

- [ ] Activation du kill switch si nécessaire, puis révocation des identités de l’agent
- [ ] Confinement du composant impacté (base vectorielle, modèle, agent)
- [ ] Identification de l’incident (injection ? poisoning ? fuite ? abus ?)
- [ ] Analyse des logs pour déterminer l’étendue (quelles requêtes/réponses impactées ?)
- [ ] Copie des preuves avant purge (documents, versions, mémoire de l’agent, configuration, journaux)
- [ ] Recherche des autres accès : comptes, jetons, tâches, consentements OAuth, prestataires
- [ ] Identification des utilisateurs impactés
- [ ] Purge des données malveillantes (base vectorielle, source documentaire)
- [ ] Évaluation par le DPO (violation de données personnelles ? notification CNIL ?)
- [ ] Communication aux utilisateurs impactés
- [ ] Remédiation technique (correction des contrôles, re-indexation, mise à jour)
- [ ] Confinement vérifié avant remise en service
- [ ] Retex et mise à jour du threat model
- [ ] Rapport d’incident formel

-----
