---
title: Chapitre 17 — Ce qui est enregistré, et ce qui ne l'est pas
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie V — Les journaux
  - index.md
---

## 17.1 Le tableau qui évite les mauvaises surprises

| Source | Contenu | Par défaut ? |
|---|---|---|
| **AWS CloudTrail**, gestion | Actions du plan de contrôle | Oui, 90 jours consultables ; au-delà, un enregistrement à créer |
| **AWS CloudTrail**, données | Lecture d'objets, appels de fonctions | **Non** |
| **Azure**, journal d'activité | Actions sur les ressources | Oui, 90 jours |
| **Azure**, journaux de ressources | Accès aux données, coffres, stockages | **Non**, à activer par ressource |
| **Entra ID**, connexions et audit | Authentifications, changements d'annuaire | Oui, 7 à 30 jours selon l'offre |
| **Microsoft Graph**, activité | Requêtes des applications sur l'annuaire et les données | **Non** |
| **Google**, activité d'administration | Actions du plan de contrôle | Oui, 400 jours |
| **Google**, accès aux données | Lectures | **Non**, sauf BigQuery |
| **Kubernetes**, audit | Toutes les requêtes à l'interface | Dépend du service : souvent **à activer** |
| **Flux réseau** | Adresses, ports, volumes | **Non** |

On retient la forme générale : l'administration est enregistrée, l'usage ne l'est pas, et la durée par défaut est trop courte. Une intrusion se découvre souvent après plusieurs semaines.[^logs]

## 17.2 Choisir

Tout enregistrer coûte une fortune et noie l'essentiel. On active par priorité :

1. les journaux de gestion de **tous** les comptes et de **toutes** les régions, conservés un an ;
2. les connexions et l'audit de l'annuaire ;
3. l'audit de Kubernetes, au moins au niveau des métadonnées ;
4. les accès aux données des **stockages sensibles** et du coffre de secrets ;
5. l'activité de Microsoft Graph, si l'on dépend de Microsoft 365 ;
6. les requêtes de noms, bon marché et très utiles ;
7. les flux réseau des sous-réseaux exposés.

## 17.3 Où les ranger

Les journaux partent vers un compte dédié, dont les administrateurs sont différents. Ils y sont protégés contre la suppression. L'équipe d'enquête y a un accès **déjà testé** : découvrir le jour de l'incident que l'on n'a pas le droit de lire les journaux arrive plus souvent qu'on ne le croit.

[^logs]: Documentations : [CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html), [journal d'activité Azure](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log-schema), [Microsoft Graph](https://learn.microsoft.com/en-us/graph/microsoft-graph-activity-logs-overview), [Cloud Audit Logs](https://cloud.google.com/logging/docs/audit), [audit Kubernetes](https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/). Les durées par défaut changent ; on les vérifie pour son offre.

---
