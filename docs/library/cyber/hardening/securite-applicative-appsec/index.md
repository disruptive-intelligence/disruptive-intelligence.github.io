---
title: Sécurité applicative (AppSec)
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
format: cours
revue: '2026-12-31'
revision: library/revision/hardening.md
---

*Comprendre • Attaquer • Défendre • Détecter*

**Cours complet — 32 chapitres • 7 parties • 7 annexes**

*OWASP Top 10 (2025) • API Security • Supply Chain • LLM Security • DevSecOps • Détection • Programme AppSec*

---

## Fil rouge : SecureHealth

> **Contexte narratif — ce fil rouge traverse tout le cours et se conclut au Ch.29.**
>
> **SecureHealth**, startup healthtech française, 40 développeurs, 5 squads. Stack : Python/Django + React + API REST + PostgreSQL + AWS. Plateforme de suivi patient avec données de santé (hébergement HDS). L'équipe n'a jamais eu de référent sécurité. Un pentest externe vient de tomber : **14 vulnérabilités dont 3 critiques** — injection SQL sur la recherche de patients, IDOR sur les dossiers patients (accès au dossier de n'importe qui en changeant l'ID), clé API Stripe en dur dans le repo GitHub public.
>
> Le CTO réalise que « on s'en occupe après la v2 » n'est plus tenable. Le cours suit la transformation de l'équipe sur 12 mois : de la correction d'urgence au programme AppSec mature, en passant par la mise en place du pipeline DevSecOps, l'intégration d'un assistant médical AI, la migration vers Kubernetes, et la gestion d'un incident supply chain.

---

## Introduction

Ce cours enseigne la sécurité applicative comme une discipline complète — du code à la production, de l'attaque à la défense, de la vulnérabilité individuelle au programme d'entreprise.

L'AppSec ne s'arrête pas au secure coding. Elle couvre quatre dimensions indissociables : la **prévention** (threat modeling, secure coding, code review — empêcher les vulnérabilités de naître), la **vérification** (SAST, DAST, SCA, pentest — détecter les vulnérabilités avant l'attaquant), la **détection** (logging applicatif, monitoring, alerting, intégration SOC — voir les attaques en cours sur l'application en production), et la **gouvernance** (programme AppSec, métriques, Security Champions, formation continue — pérenniser la sécurité dans l'organisation). Les Parties I à V couvrent la prévention et la vérification. La Partie VI couvre la détection et la réponse. La Partie VII couvre la gouvernance et la synthèse.

---

## Sommaire

- [Partie I — Fondations](01-partie-i-fondations/index.md)
    - [Chapitre 1 — Pourquoi la sécurité applicative](01-partie-i-fondations/01-chapitre-1-pourquoi-la-securite-applicative.md)
    - [Chapitre 2 — Architecture web et surface d'attaque](01-partie-i-fondations/02-chapitre-2-architecture-web-et-surface-d-attaque.md)
    - [Chapitre 3 — Le modèle de sécurité du navigateur](01-partie-i-fondations/03-chapitre-3-le-modele-de-securite-du-navigateur.md)
    - [Chapitre 4 — OWASP Top 10 (2025), API Top 10, ASVS et Top 10 LLM](01-partie-i-fondations/04-chapitre-4-owasp-top-10-2025-api-top-10-asvs-et-to.md)
    - [Chapitre 5 — Modélisation des menaces (Threat Modeling)](01-partie-i-fondations/05-chapitre-5-modelisation-des-menaces-threat-modelin.md)
- [Partie II — Vulnérabilités web en profondeur](02-partie-ii-vulnerabilites-web-en-profondeur/index.md)
    - [Chapitre 6 — Injection (SQL, NoSQL, OS, LDAP, templates)](02-partie-ii-vulnerabilites-web-en-profondeur/01-chapitre-6-injection-sql-nosql-os-ldap-templates.md)
    - [Chapitre 7 — Broken Access Control, IDOR et logique métier](02-partie-ii-vulnerabilites-web-en-profondeur/02-chapitre-7-broken-access-control-idor-et-logique-m.md)
    - [Chapitre 8 — Cross-Site Scripting (XSS)](02-partie-ii-vulnerabilites-web-en-profondeur/03-chapitre-8-cross-site-scripting-xss.md)
    - [Chapitre 9 — Cryptographic Failures](02-partie-ii-vulnerabilites-web-en-profondeur/04-chapitre-9-cryptographic-failures.md)
    - [Chapitre 10 — CSRF, clickjacking et attaques côté client](02-partie-ii-vulnerabilites-web-en-profondeur/05-chapitre-10-csrf-clickjacking-et-attaques-cote-cli.md)
    - [Chapitre 11 — Server-Side Request Forgery (SSRF)](02-partie-ii-vulnerabilites-web-en-profondeur/06-chapitre-11-server-side-request-forgery-ssrf.md)
    - [Chapitre 12 — File Upload, désérialisation et race conditions techniques](02-partie-ii-vulnerabilites-web-en-profondeur/07-chapitre-12-file-upload-deserialisation-et-race-co.md)
- [Partie III — Authentification et API](03-partie-iii-authentification-et-api/index.md)
    - [Chapitre 13 — Authentification, sessions et identité moderne](03-partie-iii-authentification-et-api/01-chapitre-13-authentification-sessions-et-identite.md)
    - [Chapitre 14 — Sécurité des APIs](03-partie-iii-authentification-et-api/02-chapitre-14-securite-des-apis.md)
    - [Chapitre 15 — Security Misconfiguration et composants vulnérables](03-partie-iii-authentification-et-api/03-chapitre-15-security-misconfiguration-et-composant.md)
- [Partie IV — Supply chain, IA et sécurité cloud-native](04-partie-iv-supply-chain-ia-et-securite-cloud-native/index.md)
    - [Chapitre 16 — Supply chain security](04-partie-iv-supply-chain-ia-et-securite-cloud-native/01-chapitre-16-supply-chain-security.md)
    - [Chapitre 17 — Sécurité des applications intégrant de l'IA/LLM](04-partie-iv-supply-chain-ia-et-securite-cloud-native/02-chapitre-17-securite-des-applications-integrant-de.md)
    - [Chapitre 18 — Quand l'environnement d'exécution crée la vulnérabilité](04-partie-iv-supply-chain-ia-et-securite-cloud-native/03-chapitre-18-quand-l-environnement-d-execution-cree.md)
    - [Chapitre 19 — Principes de développement sécurisé](04-partie-iv-supply-chain-ia-et-securite-cloud-native/04-chapitre-19-principes-de-developpement-securise.md)
- [Partie V — Tests, CI/CD et pipeline DevSecOps](05-partie-v-tests-ci-cd-et-pipeline-devsecops.md)
- [Partie VI — Protection runtime et détection](06-partie-vi-protection-runtime-et-detection.md)
- [Partie VII — Programme appsec et cas de synthèse](07-partie-vii-programme-appsec-et-cas-de-synthese.md)
- [Annexes](08-annexes.md)
