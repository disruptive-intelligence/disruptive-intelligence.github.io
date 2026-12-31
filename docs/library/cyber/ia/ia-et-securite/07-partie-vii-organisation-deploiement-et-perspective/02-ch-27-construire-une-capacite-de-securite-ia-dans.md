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

**Personne ne réunit toutes ces compétences, et ce n’est pas nécessaire.** Un binôme fonctionne très bien : quelqu’un qui sait construire le système, quelqu’un qui sait l’attaquer. La compétence la plus rare n’est d’ailleurs pas technique. C’est la capacité à dire clairement à un métier ce que le système peut faire de pire, puis à trouver avec lui une façon de travailler qui l’évite.

Pour un analyste qui débute sur le sujet, un ordre d’apprentissage raisonnable commence par l’usage : construire soi-même un petit assistant documentaire, le brancher sur un outil, puis réussir à le tromper. Ces trois exercices enseignent plus que beaucoup de lectures, parce qu’ils font toucher du doigt l’absence de frontière entre instruction et donnée. La théorie des attaques et les référentiels viennent ensuite, et trouvent immédiatement leur place.

## 27.2 Formation et montée en compétence

L’offre de formation s’est étoffée en 2026, et le bon choix dépend du point de départ. Pour un profil cyber qui aborde l’IA, **CompTIA SecAI+**, lancée en février 2026, est généraliste. Pour un profil technique, **SANS SEC595** traite la science des données et l’apprentissage automatique appliqués à la cybersécurité ; SANS et GIAC proposent aussi des parcours sur la sécurité des applications LLM.

Pour le pilotage, **ISACA AAISM** et **IAPP AIGP** couvrent la sécurité et la gouvernance de l’IA. **ISO/IEC 42001** Lead Implementer ou Lead Auditor s’adresse à ceux qui montent ou auditent un système de management de l’IA. La **pratique**, enfin, ne coûte presque rien : Gandalf (Lakera, désormais Check Point), HackAPrompt, et les tests internes sur les systèmes de l’entreprise.

L’OWASP ne délivre pas de certification sur les LLM : ses guides sont libres. Suivre aussi le CERT-FR, l’ANSSI, la CNIL, le NIST, l’AISI britannique et les mises à jour d’ATLAS.

## 27.3 L’articulation avec les équipes existantes

La sécurité IA n’est pas une équipe séparée — elle s’intègre dans les équipes existantes. L’équipe sécurité apporte l’expertise threat model, contrôles, monitoring, incident response. L’équipe data/ML apporte l’expertise technique IA et implémente les contrôles (RBAC vectoriel, sanitization, guardrails). L’équipe développement intègre les contrôles dans les pipelines CI/CD. Le métier valide la pertinence des résultats et assume la responsabilité de l’usage.

**Une petite structure peut commencer avec une demi-journée par semaine.** Une personne tient l’inventaire, relit les nouveaux projets avec la checklist de l’annexe C, suit les alertes publiées et anime un canal où chacun peut poser une question. Le reste s’achète ou se mutualise. Ce qui compte est que cette personne soit connue, et qu’elle réponde vite.

**Et l’on surveille le sujet sans s’y noyer.** L’actualité de l’IA produit chaque semaine plus d’annonces que personne ne peut en absorber, et la plupart ne changent rien aux décisions à prendre. Trois rendez-vous suffisent à la majorité des équipes : les avis du CERT-FR et de l’ANSSI chaque jour, une synthèse hebdomadaire, une relecture semestrielle des référentiels. Devant une nouvelle attaque, on se pose toujours les trois mêmes questions : est-ce que nous utilisons cela, est-ce que nos droits limitent l’effet, est-ce que nous le verrions ?

-----
