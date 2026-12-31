---
title: Infrastructure IT
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
format: cours
revue: '2026-12-31'
revision: library/revision/infrastructure.md
---

*Comprendre ce qu'on attaque et ce qu'on défend*

**Cours complet — 31 chapitres • 7 parties • 7 annexes**

*Réseau • Systèmes • Cloud • Identité • Données • Virtualisation • Hardening*

---

## Fil rouge : Opération BACKBONE

> **Contexte narratif — ce fil rouge traverse les 29 premiers chapitres et se conclut aux Ch.30-31.**
>
> **Lucas Moreira**, ingénieur sécurité chez **Stratosphere** (MSSP, 80 personnes), est mandaté pour l'audit d'infrastructure et le hardening du SI de **CargoPlex** — entreprise de logistique européenne, 2 500 collaborateurs, 8 entrepôts connectés, SI hybride (datacenter on-premise Lyon sur VMware vSphere + Azure + 3 SaaS critiques), ERP SAP, WMS (Warehouse Management System) connecté aux automates d'entrepôt, 150 sous-traitants transporteurs avec accès VPN, classée entité importante NIS 2.
>
> L'infrastructure de CargoPlex s'est construite par couches sur 15 ans :
>
> **Couche legacy :** Windows Server 2012 R2 toujours en production, SQL Server sur la même VM que l'ERP, flat network sans segmentation, vCenter protégé par un mot de passe de tutoriel et accessible depuis le réseau utilisateur, LDAP anonymous bind actif, NTP avec 3 sources différentes et 7 minutes d'écart entre les serveurs, interfaces iLO des serveurs physiques accessibles depuis le LAN utilisateur avec un mot de passe trivial commun, NAS de sauvegarde joint au domaine AD.
>
> **Couche de modernisation partielle :** migration Azure commencée mais non terminée (hybrid AD via Entra Connect, Exchange Online, quelques VMs Azure), AD Connect sur un serveur non durci.
>
> **Couche récente non maîtrisée :** 3 SaaS souscrits par les métiers sans validation IT, API transporteurs en HTTP sans authentification forte avec documentation Swagger exposée publiquement, containers Docker en développement sans registry privé, pipeline GitLab CI avec secrets en clair.
>
> Lucas doit cartographier l'infrastructure, identifier les vulnérabilités architecturales, prioriser le hardening, et construire la baseline de sécurité.

---

## Sommaire

- [Partie I — Réseau, protocoles et services fondamentaux](01-partie-i-reseau-protocoles-et-services-fondamentau/index.md)
    - [Chapitre 1 — Modèle client-serveur, TCP/IP et protocoles fondamentaux](01-partie-i-reseau-protocoles-et-services-fondamentau/01-chapitre-1-modele-client-serveur-tcp-ip-et-protoco.md)
    - [Chapitre 2 — Architecture réseau d'entreprise](01-partie-i-reseau-protocoles-et-services-fondamentau/02-chapitre-2-architecture-reseau-d-entreprise.md)
    - [Chapitre 3 — Sécurité réseau : firewalls, segmentation et détection](01-partie-i-reseau-protocoles-et-services-fondamentau/03-chapitre-3-securite-reseau-firewalls-segmentation.md)
    - [Chapitre 4 — Sécurité du Wi-Fi et des accès distants](01-partie-i-reseau-protocoles-et-services-fondamentau/04-chapitre-4-securite-du-wi-fi-et-des-acces-distants.md)
    - [Chapitre 5 — Bastion, PAM et Zero Trust](01-partie-i-reseau-protocoles-et-services-fondamentau/05-chapitre-5-bastion-pam-et-zero-trust.md)
    - [Chapitre 6 — Services d'infrastructure vitaux](01-partie-i-reseau-protocoles-et-services-fondamentau/06-chapitre-6-services-d-infrastructure-vitaux.md)
- [Partie II — Systèmes, virtualisation et hardening](02-partie-ii-systemes-virtualisation-et-hardening/index.md)
    - [Chapitre 7 — Systèmes d'exploitation](02-partie-ii-systemes-virtualisation-et-hardening/01-chapitre-7-systemes-d-exploitation.md)
    - [Chapitre 8 — Virtualisation](02-partie-ii-systemes-virtualisation-et-hardening/02-chapitre-8-virtualisation.md)
    - [Chapitre 9 — Hardening : durcir les systèmes et les services](02-partie-ii-systemes-virtualisation-et-hardening/03-chapitre-9-hardening-durcir-les-systemes-et-les-se.md)
    - [Chapitre 10 — Cryptographie : les fondamentaux pour l'infrastructure](02-partie-ii-systemes-virtualisation-et-hardening/04-chapitre-10-cryptographie-les-fondamentaux-pour-l.md)
    - [Chapitre 11 — Gestion des vulnérabilités et patching](02-partie-ii-systemes-virtualisation-et-hardening/05-chapitre-11-gestion-des-vulnerabilites-et-patching.md)
- [Partie III — Données, stockage, messagerie et transferts](03-partie-iii-donnees-stockage-messagerie-et-transfer/index.md)
    - [Chapitre 12 — Bases de données relationnelles (SQL)](03-partie-iii-donnees-stockage-messagerie-et-transfer/01-chapitre-12-bases-de-donnees-relationnelles-sql.md)
    - [Chapitre 13 — Bases de données NoSQL](03-partie-iii-donnees-stockage-messagerie-et-transfer/02-chapitre-13-bases-de-donnees-nosql.md)
    - [Chapitre 14 — Stockage, sauvegardes et résilience technique](03-partie-iii-donnees-stockage-messagerie-et-transfer/03-chapitre-14-stockage-sauvegardes-et-resilience-tec.md)
    - [Chapitre 15 — Messagerie : SMTP, sécurité email et anti-phishing](03-partie-iii-donnees-stockage-messagerie-et-transfer/04-chapitre-15-messagerie-smtp-securite-email-et-anti.md)
    - [Chapitre 16 — Partage de fichiers et transfert de données](03-partie-iii-donnees-stockage-messagerie-et-transfer/05-chapitre-16-partage-de-fichiers-et-transfert-de-do.md)
- [Partie IV — Applications, web et API](04-partie-iv-applications-web-et-api/index.md)
    - [Chapitre 17 — Serveurs web, reverse proxy, WAF et CDN](04-partie-iv-applications-web-et-api/01-chapitre-17-serveurs-web-reverse-proxy-waf-et-cdn.md)
    - [Chapitre 18 — Architecture web et vulnérabilités : la vue d'ensemble](04-partie-iv-applications-web-et-api/02-chapitre-18-architecture-web-et-vulnerabilites-la.md)
    - [Chapitre 19 — APIs : REST, GraphQL et sécurité](04-partie-iv-applications-web-et-api/03-chapitre-19-apis-rest-graphql-et-securite.md)
- [Partie V — Identité et authentification](05-partie-v-identite-et-authentification/index.md)
    - [Chapitre 20 — LDAP et annuaires](05-partie-v-identite-et-authentification/01-chapitre-20-ldap-et-annuaires.md)
    - [Chapitre 21 — Active Directory comme socle d'infrastructure](05-partie-v-identite-et-authentification/02-chapitre-21-active-directory-comme-socle-d-infrast.md)
    - [Chapitre 22 — Authentification moderne : SSO, OAuth, SAML, OIDC](05-partie-v-identite-et-authentification/03-chapitre-22-authentification-moderne-sso-oauth-sam.md)
    - [Chapitre 23 — IAM cloud : Azure AD/Entra ID, AWS IAM, GCP IAM](05-partie-v-identite-et-authentification/04-chapitre-23-iam-cloud-azure-ad-entra-id-aws-iam-gc.md)
    - [Chapitre 24 — MFA, gestion des mots de passe et facteurs d'authentification](05-partie-v-identite-et-authentification/05-chapitre-24-mfa-gestion-des-mots-de-passe-et-facte.md)
- [Partie VI — Cloud, containers et architectures modernes](06-partie-vi-cloud-containers-et-architectures-modern/index.md)
    - [Chapitre 25 — Cloud : modèles, architecture et responsabilité partagée](06-partie-vi-cloud-containers-et-architectures-modern/01-chapitre-25-cloud-modeles-architecture-et-responsa.md)
    - [Chapitre 26 — Sécurité cloud : services natifs et bonnes pratiques](06-partie-vi-cloud-containers-et-architectures-modern/02-chapitre-26-securite-cloud-services-natifs-et-bonn.md)
    - [Chapitre 27 — Containers : Docker, Kubernetes et sécurité](06-partie-vi-cloud-containers-et-architectures-modern/03-chapitre-27-containers-docker-kubernetes-et-securi.md)
    - [Chapitre 28 — Architectures modernes](06-partie-vi-cloud-containers-et-architectures-modern/04-chapitre-28-architectures-modernes.md)
- [Partie VII — Opérations, monitoring et cas de synthèse](07-partie-vii-operations-monitoring-et-cas-de-synthes/index.md)
    - [Chapitre 29 — Supervision, monitoring et automatisation](07-partie-vii-operations-monitoring-et-cas-de-synthes/01-chapitre-29-supervision-monitoring-et-automatisati.md)
    - [Chapitre 30 — Cas complet : audit d'infrastructure et plan de hardening](07-partie-vii-operations-monitoring-et-cas-de-synthes/02-chapitre-30-cas-complet-audit-d-infrastructure-et.md)
    - [Chapitre 31 — Cas complet : investigation d'un incident sur une infrastructure hybride](07-partie-vii-operations-monitoring-et-cas-de-synthes/03-chapitre-31-cas-complet-investigation-d-un-inciden.md)
- [Annexes](08-annexes.md)
