---
title: Annexe A — Glossaire SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

Les sigles sont la première barrière du métier, et la moitié d'entre eux désignent des idées simples. Ce glossaire reprend ceux du cours, avec une définition courte.

| Terme | Définition |
|---|---|
| **ATT&CK** | Base de MITRE qui décrit les tactiques et techniques des attaquants |
| **Beaconing** | Contacts réguliers d'un malware avec son serveur, ou « battement » |
| **BEC** | *Business Email Compromise*, fraude par messagerie détournée |
| **BTP** | *Benign True Positive*, la règle a raison mais l'action est légitime |
| **C2** | *Command and Control*, serveur qui commande un malware |
| **CIM** | Modèle de noms de champs communs de Splunk |
| **CMDB** | Inventaire des équipements et des applications |
| **Confinement** | Empêcher l'attaque de s'étendre |
| **Corrélation** | Règle qui réunit plusieurs événements |
| **CVE, CWE, CVSS** | Identifiant d'une faille, famille du défaut, score de sévérité |
| **DGA** | Algorithme qui fabrique des noms de domaine en série |
| **DLL sideloading** | Programme légitime trompé pour charger une DLL malveillante |
| **ECS** | Modèle de noms de champs communs d'Elastic |
| **EDR, XDR** | Détection et réponse sur les machines, puis sur plusieurs sources |
| **EPSS** | Probabilité d'exploitation d'une faille dans les 30 jours |
| **EQL, ES\|QL** | Langages d'Elastic : suites d'événements, calculs |
| **FP, FN** | Faux positif (alerte à tort), faux négatif (menace manquée) |
| **Hunting** | Recherche de menaces qu'aucune règle n'a signalées |
| **IoC** | Indicateur de compromission : empreinte, adresse, domaine |
| **JA3, JA4** | Empreintes du logiciel client dans une connexion TLS |
| **Kerberoasting** | Demander des tickets de service pour casser les mots de passe chez soi |
| **KEV** | Catalogue de la CISA des failles réellement exploitées |
| **KQL** | *Kusto Query Language* (Microsoft) ou *Kibana Query Language* (Elastic) : deux langages différents |
| **LOLBin** | Programme légitime du système détourné par l'attaquant |
| **MDR, MSSP** | Détection et réponse sous-traitées, prestataire de sécurité managée |
| **MTTD, MTTR** | Délais moyens de détection et de réponse |
| **NDR** | Détection et réponse sur le réseau |
| **NTP** | Protocole qui met les horloges à l'heure |
| **Normalisation** | Donner le même nom au même champ, quelle que soit la source |
| **Parsing** | Découper un journal brut en champs |
| **Pivot** | Repartir d'une valeur trouvée pour chercher ailleurs |
| **Playbook** | Procédure pour un type d'incident |
| **Purple team** | Attaque et défense travaillent ensemble pour tester les détections |
| **REX** | Retour d'expérience |
| **Sigma** | Format commun de règles, converti pour chaque SIEM |
| **SIEM** | Outil qui collecte, cherche et corrèle les journaux |
| **SITREP** | Point de situation court |
| **SOAR** | Outil d'automatisation du SOC |
| **SPL** | Langage de recherche de Splunk |
| **Stacking** | Compter pour faire ressortir le rare |
| **Sysmon** | Journalisation avancée de Microsoft pour Windows |
| **TLP** | Étiquette qui dit avec qui partager une information |
| **TTP** | Tactiques, techniques et procédures de l'attaquant |
| **UAL** | Journal d'audit unifié de Microsoft 365 |
| **UEBA** | Détection d'écarts au comportement habituel |
| **VOC** | Équipe qui organise la correction des vulnérabilités |
| **VP** | Vrai positif |
| **VQL** | Langage de Velociraptor |
| **YARA** | Langage de règles pour reconnaître des fichiers |

---
