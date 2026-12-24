---
title: Ch.27 — Construire une capacité de sécurité IA dans l’organisation
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VII — Organisation, déploiement et perspectives
  - index.md
---

## 27.1 Les compétences nécessaires

La sécurité IA requiert des compétences à l’intersection de la cybersécurité et du ML/IA. Le RSSI doit comprendre les architectures IA (RAG, agents, MCP), les menaces spécifiques (prompt injection, data poisoning), et les cadres de référence (OWASP Top 10 for LLM et agentique, MITRE ATLAS) pour évaluer les risques et définir les contrôles. Le ML Engineer doit comprendre les principes de sécurité (moindre privilège, défense en profondeur, logging) pour concevoir des systèmes sûrs dès la conception. Le SOC doit être formé aux alertes spécifiques IA (injection détectée, fuite détectée, action agent bloquée) pour les traiter efficacement.

## 27.2 Formation et montée en compétence

Repères de formation fin 2026 :

- **CompTIA SecAI+** : lancée en février 2026, généraliste, pour un profil cyber qui aborde l’IA.
- **SANS SEC595** : science des données et apprentissage automatique appliqués à la cybersécurité. SANS et GIAC proposent aussi des parcours sur la sécurité des applications LLM.
- **ISACA AAISM** et **IAPP AIGP** : pilotage de la sécurité et gouvernance de l’IA.
- **ISO/IEC 42001** Lead Implementer ou Lead Auditor : système de management de l’IA.
- **Pratique** : Gandalf (Lakera, désormais Check Point), HackAPrompt, tests internes sur les systèmes de l’entreprise.

L’OWASP ne délivre pas de certification sur les LLM : ses guides sont libres. Suivre aussi le CERT-FR, l’ANSSI, la CNIL, le NIST, l’AISI britannique et les mises à jour d’ATLAS.

## 27.3 L’articulation avec les équipes existantes

La sécurité IA n’est pas une équipe séparée — elle s’intègre dans les équipes existantes. L’équipe sécurité apporte l’expertise threat model, contrôles, monitoring, incident response. L’équipe data/ML apporte l’expertise technique IA et implémente les contrôles (RBAC vectoriel, sanitization, guardrails). L’équipe développement intègre les contrôles dans les pipelines CI/CD. Le métier valide la pertinence des résultats et assume la responsabilité de l’usage.

-----
