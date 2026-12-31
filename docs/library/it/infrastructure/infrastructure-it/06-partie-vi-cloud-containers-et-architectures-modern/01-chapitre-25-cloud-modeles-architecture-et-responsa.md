---
title: 'Chapitre 25 — Cloud : modèles, architecture et responsabilité partagée'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VI — Cloud, containers et architectures modernes
  - index.md
---

Les 3 modèles : **IaaS** (le provider gère hardware/réseau/virtualisation, vous gérez OS/middleware/app/données — AWS EC2, Azure VM, GCP Compute), **PaaS** (le provider gère aussi OS/middleware/runtime, vous gérez app/données — Heroku, Azure App Service), **SaaS** (le provider gère tout, vous gérez la configuration et les données — Office 365, Salesforce, Slack). Le **Shared Responsibility Model** est la source n°1 de confusion : le provider est responsable de la sécurité DU cloud (infrastructure), vous êtes responsable de la sécurité DANS le cloud (configuration, accès, données). La majorité des brèches cloud viennent de mauvaises configurations (S3 buckets publics, IAM trop permissif, security groups ouverts).

Les concepts cloud transversaux : régions et zones de disponibilité (résilience géographique), VPC/VNet (réseau virtuel isolé — votre réseau privé dans le cloud), security groups/NSG (filtrage réseau cloud — l'équivalent du firewall), stockage objet (S3/Azure Blob/GCS). L'architecture cloud type (VPC multi-tiers : subnet public → load balancer → subnet privé → application → subnet privé → base de données, NAT gateway pour le trafic sortant, bastion cloud pour l'administration).

Les **erreurs de configuration** les plus courantes : S3 bucket public (données exposées sur Internet), security group 0.0.0.0/0 sur SSH (le serveur est accessible depuis n'importe où), IAM trop permissif (AdministratorAccess pour tout le monde), logs non activés (CloudTrail/Activity Log désactivés → aucune traçabilité), et chiffrement désactivé (données au repos en clair).

![Rangées de serveurs sur des rayonnages dans un centre de données](../../../../assets/infrastructure-it-centre-donnees.webp)

*Un centre de données en Lituanie. Le cloud, c'est d'abord cela : des machines, dans un bâtiment, chez quelqu'un. Image : BalticServers.com, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

## Tracer la ligne de responsabilité service par service

La formule « le fournisseur sécurise le cloud, vous sécurisez ce que vous y mettez » se retient bien, mais reste floue. Prenons une base de données gérée. Le fournisseur remplace les disques, met à jour le moteur et fait les sauvegardes. Vous décidez qui se connecte, si la base est visible d'Internet, combien de jours les sauvegardes sont gardées et si quelqu'un peut les supprimer. Une fuite causée par un accès ouvert à tous reste donc votre affaire, même si le service est « géré ».

L'exercice se fait dans un tableau, pour chaque service important : qui corrige, qui sauvegarde, qui surveille, qui prévient en cas d'incident. Les cases vides sont les plus intéressantes. Pour un logiciel en ligne, la sauvegarde est la surprise habituelle. Le fournisseur se protège de ses propres pannes. Il ne garantit pas toujours de vous rendre un dossier supprimé par erreur il y a quatre mois.

## Une panne de région arrive aussi

Placer deux serveurs dans deux zones protège d'un incendie ou d'une panne électrique locale. Cela ne protège pas d'un problème qui touche toute une région, ni d'une erreur du service d'identité commun. Aller plus loin coûte cher, car il faut recopier les données, tester le basculement et accepter une architecture plus complexe.

La décision se prend service par service. Le portail de suivi des colis peut attendre quelques heures ; l'application qui pilote les quais ne le peut pas. Pour elle, un mode dégradé local, avec des listes imprimées et une saisie à la reprise, vaut parfois mieux qu'une seconde région. Le meilleur plan est celui que l'équipe sait réellement exécuter.

## La facture est aussi un outil de sécurité

Une hausse soudaine des dépenses peut révéler un minage de cryptomonnaie, une clé volée ou une boucle dans un programme. Une alerte de budget prend quelques minutes à créer et prévient parfois avant tout autre outil. Elle ne remplace pas la surveillance, d'autant que les chiffres arrivent avec retard. On la complète par des quotas et par l'interdiction des régions que l'on n'utilise pas.

---
