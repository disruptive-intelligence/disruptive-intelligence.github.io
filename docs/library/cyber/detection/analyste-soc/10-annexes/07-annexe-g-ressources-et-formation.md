---
title: Annexe G — Ressources et formation
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

Rien ici n'est obligatoire. Une certification aide à passer le filtre d'un recrutement, un entraînement régulier aide à faire le travail ; les deux ne se remplacent pas.

## Certifications

| Certification | Organisme | Sujet | Niveau |
|--------------|-----------|-------|--------|
| **Security+** | CompTIA | Bases de la sécurité | Débutant |
| **CySA+** | CompTIA | Analyse et surveillance | Intermédiaire |
| **BTL1** | Security Blue Team | Enquête, tri, SIEM, avec épreuve pratique | Débutant à intermédiaire |
| **BTL2** | Security Blue Team | Chasse, réponse, gestion des vulnérabilités | Avancé |
| **CDSA** | Hack The Box | Analyse SOC, avec épreuve pratique | Intermédiaire |
| **SC-200** | Microsoft | Sentinel, Defender | Intermédiaire |
| **Splunk Core Certified User** | Splunk | Bases de SPL | Débutant |
| **GCIH** | GIAC | Gestion d'incident | Avancé |
| **GCIA** | GIAC | Analyse réseau | Avancé |
| **GCDA** | GIAC | Ingénierie de détection | Avancé |

Une épreuve **pratique** apprend plus qu'un questionnaire. Le niveau indiqué est approximatif, et dépend surtout de l'expérience que l'on a déjà.

## Plateformes d'entraînement

La plupart proposent une partie gratuite, suffisante pour plusieurs mois :

| Plateforme | Ce qu'on y fait |
|-----------|------|
| **[KC7](https://kc7cyber.com/)** | Enquêtes en KQL dans le navigateur : idéal pour débuter |
| **[LetsDefend](https://letsdefend.io/)** | Simulation d'une file d'alertes |
| **[TryHackMe](https://tryhackme.com/)** | Parcours guidés pour analystes SOC |
| **[CyberDefenders](https://cyberdefenders.org/)** | Enquêtes à partir de journaux et de captures |
| **[Blue Team Labs Online](https://blueteamlabs.online/)** | Défis variés de défense |
| **[Malware Traffic Analysis](https://www.malware-traffic-analysis.net/)** | Captures réseau d'infections réelles, avec corrigés |

Ce dernier site contient de vrais malwares : n'ouvrir les fichiers que dans une machine virtuelle isolée.

## Datasets d'entraînement

Ces jeux de données permettent de s'exercer dans son propre laboratoire, sans provoquer soi-même les attaques :

| Jeu | Contenu |
|---------|---------|
| **[Boss of the SOC v3](https://github.com/splunk/botsv3)** | Journaux d'un incident complet, prêts pour Splunk |
| **[EVTX-ATTACK-SAMPLES](https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES)** | Journaux Windows de vraies techniques d'attaque |
| **[Security Datasets](https://github.com/OTRF/Security-Datasets)** | Journaux de plusieurs sources, pour la chasse |
| **[Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)** | Petits tests par technique ATT&CK |
| **[SigmaHQ](https://github.com/SigmaHQ/sigma)** | Plusieurs milliers de règles communautaires |

## Blogs et sources quotidiennes

Mieux vaut deux sources lues chaque semaine que vingt abonnements jamais ouverts. Les comptes rendus d'intrusion complets sont les plus formateurs : on peut masquer la suite et essayer de deviner l'étape suivante.

| Source | Pourquoi |
|--------|---------------|
| **[CERT-FR](https://www.cert.ssi.gouv.fr/)** | Alertes et avis français |
| **[The DFIR Report](https://thedfirreport.com/)** | Intrusions complètes, analysées pas à pas |
| **[Red Canary Threat Detection Report](https://redcanary.com/threat-detection-report/)** | Techniques les plus observées dans l'année |
| **[Elastic Security Labs](https://www.elastic.co/security-labs)** | Recherche en détection, règles EQL |
| **[Detection Engineering Weekly](https://www.detectionengineering.net/)** | Actualité du detection engineering |
| **Blog SigmaHQ** | Nouvelles règles, bonnes pratiques Sigma |
| **Splunk Security Essentials** | Application Splunk : cas d'usage prêts, avec leurs requêtes SPL |
| **Dépôt GitHub de Microsoft Sentinel** | Requêtes KQL, tableaux de bord et procédures partagés |

---

> **Note de clôture**
>
> Ce cours a été conçu pour former au métier d'analyste SOC tel qu'il se pratique réellement — pas dans sa version idéalisée des supports de certification, mais dans sa réalité quotidienne : le flux d'alertes, les faux positifs, les doutes, les pivots qui mènent à des impasses, et le moment où une alerte banale se révèle être le premier signal d'une intrusion critique.
>
> L'opération FALCONWATCH, qui traverse le cours jusqu'au chapitre 37, illustre cette réalité. Karim ne reçoit pas une alerte proprement emballée qui dit « vous êtes attaqués par un groupe de rançongiciel ». Il reçoit une alerte sur un `certutil` et un `rundll32` qui pourrait être n'importe quoi, et il doit, couche après couche, requête après requête, pivot après pivot, reconstituer 48 heures d'intrusion pour comprendre que son client est à quelques heures d'un chiffrement.
>
> Le chapitre 40, la journée de travail, est peut-être le plus important du cours. Il montre que le métier est fait, en grande partie, d'alertes bénignes traitées avec rigueur, et que la qualité de ce travail-là — documentation, réglage, recommandations — est ce qui laisse le temps et l'attention nécessaires le jour où l'une d'elles est vraie.
>
> *Détecter • Investiguer • Répondre • Construire — avec rigueur et endurance.*
