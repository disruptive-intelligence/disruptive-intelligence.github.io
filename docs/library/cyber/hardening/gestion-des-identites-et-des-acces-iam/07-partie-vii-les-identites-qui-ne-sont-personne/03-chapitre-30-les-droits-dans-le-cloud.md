---
title: Chapitre 30 — Les droits dans le cloud
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VII — Les identités qui ne sont personne
  - index.md
---

Dans un centre de données, le réseau faisait office de limite. Dans le cloud, tout passe par une API, et chaque appel est autorisé ou refusé selon l'identité. **La gestion des droits y est la sécurité elle-même.**

## 30.1 Trois plateformes, trois logiques

Chez **AWS**, on écrit des *politiques* qui énumèrent des actions et des ressources, attachées à des *rôles* que l'on endosse temporairement. La limite naturelle est le **compte** : on en crée beaucoup, un par application et par environnement, plutôt que d'essayer de tout cloisonner dans un seul. Des politiques d'organisation fixent des interdits que même un administrateur local ne peut pas lever.

Chez **Microsoft Azure**, il existe deux systèmes de droits distincts, ce qui surprend tout le monde. Les **rôles Entra** administrent l'annuaire. Les **rôles Azure** administrent les ressources. Un passage existe entre eux, car un administrateur général peut s'octroyer les droits sur les abonnements, une bascule qui doit déclencher une alerte.

Chez **Google Cloud**, les droits s'attachent à une hiérarchie, organisation, dossier, projet, et **descendent**. Un rôle donné tout en haut s'applique partout. Les rôles historiques de propriétaire et d'éditeur sont beaucoup trop larges et ne devraient plus apparaître.

## 30.2 Les clés permanentes

La règle commune est de ne plus employer de **clé d'accès de longue durée**. AWS recommande des identifiants temporaires chaque fois que possible, propose aux développeurs une commande de connexion qui les renouvelle toutes les quinze minutes, et permet de supprimer les identifiants du compte racine dans tous les comptes membres d'une organisation.[^aws-iam] Une clé créée en 2019 pour un test, avec des droits d'administration, reste le scénario d'intrusion le plus ordinaire.

## 30.3 Accordé, utilisé, nécessaire

Dans le cloud, l'écart entre les droits accordés et les droits réellement exercés est immense. Cet écart est aussi facile à mesurer, puisque chaque appel est journalisé. Les plateformes savent proposer une politique réduite à ce qui a servi pendant quatre-vingt-dix jours. On applique ces réductions par étapes, en gardant à l'esprit les opérations annuelles : une clôture comptable ne se voit pas dans trois mois de journaux.

Certaines permissions demandent une attention particulière parce qu'elles permettent d'en obtenir d'autres : modifier une politique, transmettre un rôle à une machine, créer une clé pour un autre compte, changer le code d'une fonction qui s'exécute avec des droits élevés. Un compte apparemment modeste qui les possède est un administrateur qui s'ignore. L'attaque de Storm-2949 racontée par Microsoft a progressé exactement ainsi, de rôle en rôle, jusqu'aux coffres et aux bases, en n'utilisant que des fonctions légitimes.[^storm2949-2]

Le cours [Cloud — briques, flux et rattachement](../../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md) décrit l'architecture d'ensemble de ces environnements.

[^aws-iam]: [AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html), documentation sur les identifiants de sécurité et article sur la commande `aws login` ; [second document](https://aws.amazon.com/blogs/security/simplified-developer-access-to-aws-with-aws-login).
[^storm2949-2]: Microsoft, [« Storm-2949 turned a compromised identity into a cloud-wide breach »](https://www.microsoft.com/en-us/security/blog/2026/05/18/storm-2949-turned-compromised-identity-into-cloud-wide-breach/), 18 mai 2026.

---
