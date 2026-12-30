---
title: Annexe B — Correspondances entre fournisseurs
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Annexes
  - index.md
---

| Notion | AWS | Azure | Google Cloud |
|---|---|---|---|
| Boîte de base | Compte | Abonnement | Projet |
| Hiérarchie | Organizations | Groupes d'administration | Organisation, dossiers |
| Garde-fous | Service Control Policies | Azure Policy | Organization Policies |
| Identités | IAM, IAM Identity Center | Entra ID, RBAC | Cloud Identity, IAM |
| Identité d'une machine | Rôle | Identité managée | Compte de service |
| Réseau virtuel | VPC | VNet | VPC |
| Filtre par ressource | Security Group | Network Security Group | Règles de pare-feu |
| Réseau central | Transit Gateway | Virtual WAN, hub VNet | Network Connectivity Center |
| Liaison dédiée | Direct Connect | ExpressRoute | Cloud Interconnect |
| Accès privé à un service | PrivateLink | Private Link | Private Service Connect |
| Machine virtuelle | EC2 | Virtual Machines | Compute Engine |
| Kubernetes géré | EKS | AKS | GKE |
| Conteneur simple | Fargate | Container Apps | Cloud Run |
| Fonction | Lambda | Functions | Cloud Run functions |
| Stockage objet | S3 | Blob Storage | Cloud Storage |
| Base relationnelle gérée | RDS, Aurora | Azure SQL, PostgreSQL géré | Cloud SQL, AlloyDB |
| Base clé-valeur ou document | DynamoDB | Cosmos DB | Firestore, Bigtable |
| Entrepôt de données | Redshift | Fabric, Synapse | BigQuery |
| File, diffusion | SQS, SNS | Service Bus, Event Grid | Pub/Sub |
| Clés | KMS | Key Vault | Cloud KMS |
| Secrets | Secrets Manager | Key Vault | Secret Manager |
| Diffusion et entrée | CloudFront, WAF | Front Door, WAF | Cloud CDN, Cloud Armor |
| Journal d'audit | CloudTrail | Journal d'activité | Cloud Audit Logs |
| Métriques et journaux | CloudWatch | Azure Monitor | Cloud Monitoring, Logging |
| Posture de sécurité | Security Hub | Defender for Cloud | Security Command Center |
| Infrastructure en code | CloudFormation | Bicep | Terraform, Infrastructure Manager |

Les offres européennes fondées sur OpenStack emploient souvent d'autres noms : *Nova* pour les machines, *Neutron* pour le réseau, *Cinder* pour les disques, *Swift* pour les objets, *Keystone* pour les identités.
