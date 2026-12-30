---
title: Chapitre 24 — CTI pour le RSSI et la direction
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie V — CTI opérationnelle : de l''intelligence à l''action'
  - index.md
---

## 24.1 Le briefing stratégique

Le RSSI et la direction ont besoin de renseignement formulé en termes de risque business, pas en termes de techniques ATT&CK. Le briefing stratégique répond aux questions : quelles menaces sont pertinentes pour notre secteur et notre géographie ? Quelle est l'évolution du risque par rapport au trimestre précédent ? Sommes-nous plus ou moins exposés que nos pairs ? Quels investissements sont prioritaires ? Le format est court (2-3 pages ou 15 minutes de présentation orale), visuel (graphiques de tendance, cartes de chaleur), et focalisé sur les implications business (perte financière potentielle, risque réglementaire, risque réputationnel).

**La même menace, dite deux fois.** *Version à éviter :* « Des affiliés RaaS exploitent T1190 sur les appliances edge puis exfiltrent via rclone avant chiffrement. » *Version utile :* « Des groupes criminels entrent par les équipements d'accès à distance, volent les données, puis bloquent l'informatique. Trois de nos concurrents ont été touchés cette année et l'un d'eux a cessé de livrer pendant onze jours. Nous avons deux équipements de ce type en retard de correction. Il faut une nuit d'arrêt pour les mettre à jour ; je vous demande de la fixer cette semaine. »

La seconde version contient une menace, une comparaison, une faiblesse et une demande. Le comité de direction peut dire oui ou non. Terminez toujours par une question à laquelle il est possible de répondre pendant la réunion.

## 24.2 L'évaluation de risque basée sur la menace (threat-informed)

L'approche classique de l'évaluation de risque (menace × vulnérabilité × impact) est souvent déconnectée de la réalité de la menace : les menaces sont listées de manière générique (« ransomware », « espionnage ») sans corrélation avec les acteurs réels qui ciblent l'organisation. La CTI enrichit l'évaluation de risque avec des menaces concrètes et contextualisées : « le cluster UNC-VOLT cible activement les opérateurs d'énergie européens avec les TTP X, Y, Z — notre exposition à ces TTP est de X % (gap analysis) — le risque est élevé et les mesures prioritaires sont A, B, C ». Renvoi vers le cours GRC pour la méthodologie d'analyse de risques.

---
