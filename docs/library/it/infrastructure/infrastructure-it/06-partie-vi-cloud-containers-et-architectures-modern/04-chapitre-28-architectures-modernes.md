---
title: Chapitre 28 — Architectures modernes
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VI — Cloud, containers et architectures modernes
  - index.md
---

microservices, serverless et CI/CD

Les **microservices** : l'application est découpée en N services indépendants qui communiquent via API REST, gRPC, ou message queues. Chaque service a sa propre base de données et son propre cycle de déploiement. Avantage : scalabilité, résilience, agilité. Risque : surface d'attaque multipliée — chaque microservice est un point d'entrée potentiel, la communication inter-services doit être authentifiée et chiffrée.

Les **message brokers** : RabbitMQ (queue de messages AMQP — tâches asynchrones, découplage), Apache Kafka (streaming d'événements — big data, SIEM, événements temps réel), AWS SQS/Azure Service Bus (queues managées cloud). Risque : broker sans authentification ou avec des permissions trop larges → lecture/injection de messages.

Le **serverless** (AWS Lambda, Azure Functions, GCP Cloud Functions) : le développeur écrit une fonction, le provider gère tout le reste. Risques : permissions IAM trop larges sur les fonctions, injection dans les paramètres, secrets en variables d'environnement visibles dans la console.

Le **pipeline CI/CD** (Continuous Integration/Continuous Deployment) : GitHub Actions, GitLab CI, Jenkins, ArgoCD. Le pipeline compile, teste, et déploie le code automatiquement. C'est une **cible critique** : il a accès au code source, aux secrets de déploiement, et peut exécuter du code arbitraire. Supply chain attack via CI/CD : compromettre le pipeline = compromettre l'application en production (cf. cours APT — SolarWinds, 3CX).

**Git et sécurité** : les repos Git contiennent parfois des secrets commités par erreur (clés API, mots de passe, tokens). L'historique Git conserve tout — même un secret supprimé dans un commit ultérieur est récupérable (git log, git diff). Outils de détection : truffleHog, gitleaks, git-secrets.

## Découper une application, c'est créer du réseau

Dans une application unique, un appel entre deux parties prend une fraction de microseconde et ne tombe jamais en panne. Séparez-les, et le même appel traverse un réseau. Il peut être lent, échouer, arriver deux fois ou se perdre. Chaque échange doit prévoir une durée maximale, un nombre limité de nouveaux essais et une réponse acceptable quand l'autre côté ne répond pas.

Le nouvel essai est un piège connu. Un service ralentit, tous ses clients réessaient en même temps, la charge triple et il s'effondre tout à fait. On espace donc les essais, on y ajoute un peu de hasard et l'on arrête d'appeler un service manifestement en panne. Il faut aussi que la même demande reçue deux fois ne crée pas deux commandes, ce que l'on obtient avec un identifiant unique transmis à chaque essai.

Ce travail se justifie quand des équipes différentes doivent avancer à leur rythme. Pour une petite équipe, une application unique, bien rangée à l'intérieur, reste souvent le choix le plus solide et le plus facile à sécuriser.

## La chaîne de déploiement a les clés de la maison

Chez CargoPlex, le pipeline GitLab contient le mot de passe de production en clair. Toute personne qui peut modifier son fichier peut donc afficher ce mot de passe, ou déployer ce qu'elle veut. En pratique, les droits de production ne sont pas ceux que l'on voit dans l'annuaire, mais ceux du dépôt de code.

On traite donc cette chaîne comme un système d'administration. Le code qui arrive en production a été relu par une autre personne. Les secrets de production ne sont accessibles qu'à l'étape de publication, depuis la branche protégée. Les programmes qui testent du code venu de l'extérieur tournent sur des machines séparées, sans aucun secret. Enfin, chaque déploiement laisse une trace qui relie la version en service, le changement et la personne qui l'a approuvé.

## Un secret publié est un secret perdu

Un développeur envoie une clé dans un dépôt, s'en aperçoit et la retire deux minutes plus tard. L'historique la conserve, et des robots surveillent les dépôts publics en continu. Réécrire l'historique ne sert presque à rien si la clé reste valable. L'ordre utile est de la remplacer d'abord, de chercher si elle a servi, puis de nettoyer.

On évite la prochaine fois avec un contrôle placé avant l'envoi, sur le poste du développeur, et un second sur le serveur. Le premier est rapide mais peut être ignoré. Le second ne l'est pas. Et une clé limitée à un usage, une adresse et une courte durée transforme une fuite en simple corvée.

---
