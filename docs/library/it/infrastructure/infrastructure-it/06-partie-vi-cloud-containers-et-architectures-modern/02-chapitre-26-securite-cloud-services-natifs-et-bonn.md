---
title: 'Chapitre 26 — Sécurité cloud : services natifs et bonnes pratiques'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VI — Cloud, containers et architectures modernes
  - index.md
---

Les services de sécurité natifs : **AWS** (GuardDuty — détection de menaces, Security Hub — posture, Config — conformité, CloudTrail — audit API, KMS — gestion des clés, IAM Access Analyzer — permissions excessives), **Azure** (Defender for Cloud — posture et détection, Sentinel — SIEM cloud-native, Key Vault — secrets et clés, Azure Policy — conformité), **GCP** (Security Command Center — posture, Cloud KMS — clés, VPC Service Controls — périmètre de données).

Le **CSPM** (Cloud Security Posture Management) vérifie automatiquement les configurations cloud contre les benchmarks (CIS, propriétaire) — détecte les S3 publics, les security groups ouverts, les IAM excessifs, les logs désactivés. La gestion des secrets (Key Vault, KMS, Secret Manager — ne jamais stocker de secrets dans le code, les variables d'environnement en clair, ou les fichiers Terraform). L'**IaC sécurisée** : Terraform state files contiennent des secrets → backend distant chiffré obligatoire (S3 + KMS, Azure Blob + encryption) ; scanning IaC (Trivy, qui a repris les règles de tfsec, ou Checkov — détectent les erreurs de configuration avant le déploiement). Le cloud logging (CloudTrail, Azure Activity Log, GCP Cloud Audit Logs — les logs qu'il faut absolument activer et centraliser vers le SIEM).

## Commencer par la base du compte, pas par les outils

Un compte cloud neuf propose des dizaines de services de sécurité. En activer dix le premier jour crée surtout dix sources d'alertes sans lecteur. Quelques décisions simples ont plus d'effet : protéger le compte principal avec une clé physique et ne plus s'en servir, séparer la production du reste dans des comptes différents, interdire l'exposition publique du stockage à l'échelle de l'organisation, et envoyer tous les journaux d'administration dans un compte à part.

Ce dernier point mérite une explication. Si les journaux restent dans le compte attaqué, celui qui en prend le contrôle peut couper l'enregistrement ou effacer les traces. Dans un autre compte, avec d'autres administrateurs et une durée de conservation verrouillée, ils survivent à l'incident. C'est l'équivalent moderne du serveur de journaux que l'attaquant ne peut pas atteindre.

## Des garde-fous plutôt que des reproches

On peut découvrir chaque semaine un stockage public, prévenir l'équipe et recommencer. On peut aussi rendre l'erreur impossible, avec une règle placée au-dessus des comptes. La seconde méthode fait gagner du temps à tout le monde, à condition de prévoir l'exception : un site public a réellement besoin d'un stockage public, dans un compte prévu pour cela.

Pour le reste, on affiche le problème au bon endroit et au bon moment. Un développeur qui voit l'alerte dans sa demande de modification la corrige en deux minutes. La même alerte, reçue trois mois plus tard dans un tableur, demande de retrouver qui a écrit la ligne et pourquoi.

## Ce que Terraform sait, et ce qu'il révèle

Terraform compare ce que vous avez écrit avec ce qui existe. Pour cela, il garde un fichier d'état qui décrit toute l'infrastructure et contient parfois des mots de passe en clair. Ce fichier est chiffré, réservé à très peu de personnes, versionné pour pouvoir revenir en arrière, et verrouillé pour éviter que deux personnes travaillent en même temps.

Relisez toujours le plan avant de l'appliquer, en cherchant le mot « destroy ». Certains changements qui semblent anodins, comme renommer une ressource, conduisent l'outil à la supprimer puis à la recréer. Pour une machine sans données, c'est sans importance. Pour une base, c'est un incident majeur.

---
