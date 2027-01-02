---
title: Annexe N — Grande table de correspondance
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Annexes
  - index.md
---

Cette table rapproche 37 mesures internes et huit référentiels. Elle sert à regrouper le travail, comme l'explique le chapitre 91.

**Comment la lire.** Une case indique où le **même sujet** apparaît. Elle ne dit pas que la mesure suffit. Le niveau demandé diffère souvent : un texte veut un test par an, un autre un test par trimestre. Un tiret signifie que le sujet n'y est pas traité de façon directe, pas qu'il est inutile.

**Les colonnes.** ISO : clauses de la norme, et mesures de l'annexe A (« A. »). NIS 2 : numéro de la famille de l'article 21, dans l'ordre du chapitre 75. ReCyF : numéro de l'objectif, version 2.5, document de travail. DORA et RGPD : numéro d'article. CIS : numéro du contrôle. NIST : catégorie du CSF 2.0. PCI DSS : numéro de l'exigence principale.

HDS ne figure pas en colonne. Il s'appuie sur ISO 27001 et ajoute ses propres exigences, présentées au chapitre 86.

## Gouverner

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Politique de sécurité approuvée et revue chaque année** | 5.2 ; A.5.1 | 1 | 2 | 6, 9 | 24, 32 | — | GV.PO | 12 |
| **Direction impliquée, formée, décisions tracées** | 5.1, 9.3 ; A.5.4 | 1, 7 | 2 | 5 | 24 | — | GV.RR, GV.OV | 12 |
| **Rôles et responsabilités nommés** | 5.3 ; A.5.2 | 1, 9 | 2 | 5, 6 | 37 à 39 | — | GV.RR | 12 |
| **Analyse de risques tenue à jour** | 6.1, 8.2, 8.3 | 1 | 16 | 6, 8 | 32, 35 | — | GV.RM, ID.RA | 12 |
| **Liste des obligations applicables** | 4.2 ; A.5.31 | 1 | 2 | 6 | 24 | — | GV.OC | 12 |
| **Indicateurs et revue de l'efficacité** | 9.1 | 6 | 2 | 6, 13 | 32 | — | GV.OV, ID.IM | 12 |

## Connaître

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Inventaire des matériels, logiciels et services** | A.5.9 | 9 | 1 | 8 | 30 | 1, 2 | ID.AM | 12 |
| **Classification des informations** | A.5.12, A.5.13 | 9 | 1 | 8 | 32 | 3 | ID.AM | 3 |
| **Conservation limitée et suppression** | A.8.10 | 9 | — | 9 | 5, 17 | 3 | PR.DS | 3 |
| **Veille sur la menace** | A.5.7 | 1 | — | 13 | — | — | ID.RA | 6 |

## Protéger les accès

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Comptes nominatifs, création et retrait le jour du départ** | A.5.16, A.5.18, A.6.5 | 9 | 4, 10 | 9 | 32 | 5, 6 | PR.AA | 7, 8 |
| **Revue régulière des accès** | A.5.18 | 9 | 10 | 9 | 32 | 5, 6 | PR.AA | 7 |
| **Authentification multifacteur** | A.8.5 | 10 | 8, 10 | 9 | 32 | 6 | PR.AA | 8 |
| **Comptes d'administration séparés et postes dédiés** | A.8.2 | 9 | 11, 19 | 9 | 32 | 5, 6, 12 | PR.AA | 7, 8 |
| **Accès distants maîtrisés, prestataires compris** | A.6.7, A.8.20 | 9, 10 | 8 | 9 | 32 | 6, 12 | PR.AA, PR.IR | 8 |
| **Locaux et matériels protégés** | A.7.1 à A.7.14 | 9 | 6 | 9 | 32 | — | PR.AA | 9 |

## Protéger les systèmes

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Configurations durcies et vérifiées** | A.8.9 | 7 | 18 | 9 | 32 | 4 | PR.PS | 2 |
| **Correctifs et vulnérabilités suivis** | A.8.8 | 5 | 5 | 9, 25 | 32 | 7 | ID.RA, PR.PS | 6, 11 |
| **Protection contre les logiciels malveillants** | A.8.7 | 7 | 9 | 9, 10 | 32 | 9, 10 | DE.CM, PR.PS | 5 |
| **Cloisonnement du réseau** | A.8.22 | 7 | 7 | 9 | 32 | 12, 13 | PR.IR | 1 |
| **Chiffrement et gestion des clés** | A.8.24 | 8 | — | 9 | 32 | 3 | PR.DS | 3, 4 |
| **Sécurité dans les projets et le développement** | A.5.8, A.8.25 à A.8.29 | 5 | — | 9 | 25 | 16 | PR.PS | 6 |
| **Changements approuvés et réversibles** | 6.3 ; A.8.32 | 5 | 5 | 9 | 32 | — | PR.PS | 6 |

## Les personnes

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Sensibilisation et formation** | 7.2, 7.3 ; A.6.3 | 7 | 4 | 13 | 32, 39 | 14 | PR.AT | 12 |
| **Engagements et confidentialité** | A.6.2, A.6.6 | 9 | 4 | 30 | 28, 32 | — | GV.RR | 12 |

## Les fournisseurs

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Inventaire et classement des fournisseurs** | A.5.19, A.5.21 | 4 | 3 | 28 | 28 | 15 | GV.SC | 12 |
| **Clauses de sécurité au contrat** | A.5.20 | 4 | 3 | 30 | 28 | 15 | GV.SC | 12 |
| **Suivi, concentration et plan de sortie** | A.5.22, A.5.23 | 4 | 3 | 28, 29 | 28 | 15 | GV.SC | 12 |

## Voir et réagir

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Journaux centralisés et protégés** | A.8.15, A.8.17 | 2 | 12, 20 | 10 | 32 | 8 | PR.PS, DE.CM | 10 |
| **Surveillance et traitement des alertes** | A.8.16 | 2 | 12, 20 | 10 | 32 | 8, 13 | DE.CM, DE.AE | 10, 11 |
| **Gestion des incidents, avec retour d'expérience** | A.5.24 à A.5.28 | 2 | 12 | 17, 18 | 33 | 17 | RS.MA, RS.AN, RS.MI | 12 |
| **Notification dans les délais** | A.5.5, A.5.26 | Art. 23 | 12 | 19 | 33, 34 | 17 | RS.CO | 12 |

## Tenir et vérifier

| Mesure interne | ISO 27001 / 27002 | NIS 2, art. 21 | ReCyF 2.5 | DORA | RGPD | CIS v8.1 | NIST CSF 2.0 | PCI DSS 4.0.1 |
|---|---|---|---|---|---|---|---|---|
| **Sauvegardes isolées et restaurations testées** | A.8.13 | 3 | 13 | 12 | 32 | 11 | PR.DS, RC.RP | — |
| **Continuité, reprise et gestion de crise** | A.5.29, A.5.30 | 3 | 13, 14 | 11, 14 | 32 | 11, 17 | RC.RP, RC.CO | 12 |
| **Exercices réguliers** | A.5.30 | 3, 6 | 15 | 11, 24 | 32 | 17 | ID.IM | 12 |
| **Tests techniques et tests d'intrusion** | A.8.8, A.8.29 | 6 | 15, 17 | 24 à 27 | 32 | 18 | ID.RA, ID.IM | 11 |
| **Audit interne et actions correctives** | 9.2, 10.2 ; A.5.35 | 6 | 17 | 6 | 32 | — | ID.IM | 12 |

Pour une correspondance officielle, on part des outils publiés par les auteurs : l'outil de comparaison de l'ANSSI pour le ReCyF, les références informatives du NIST pour le CSF, les tables du CIS pour ses contrôles.

---
