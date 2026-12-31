---
title: Chapitre 29 — L'identité des charges de travail
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VII — Les identités qui ne sont personne
  - index.md
---

Donner un mot de passe à un programme est un contresens. Un programme peut faire bien mieux qu'un humain : prouver ce qu'il est par **l'endroit où il s'exécute**.

## 29.1 Faire attester par la plateforme

Une machine virtuelle, un conteneur ou une tâche de déploiement tourne sur une plateforme qui sait exactement ce qu'elle a lancé. Elle peut donc signer une attestation : « ceci est la tâche de déploiement du dépôt *facturation*, branche principale ». Le service visé vérifie la signature et délivre un accès de quelques minutes. Aucun secret n'a été stocké, donc aucun ne peut fuiter.

Ce mécanisme, appelé **fédération d'identité de charge de travail**, est disponible chez tous les grands fournisseurs. Le cas le plus rentable est la chaîne de déploiement. Les clés d'accès au cloud enregistrées dans un outil d'intégration continue sont permanentes et puissantes, et elles ont servi à de nombreuses attaques de la chaîne logicielle. Les remplacer par une fédération demande une journée par projet.

La précaution essentielle porte sur la **condition**. Une règle qui accepte « n'importe quel dépôt de l'organisation » laisse un projet de démonstration déployer en production. On désigne le dépôt, la branche et l'environnement.

```json
{
  "Effect": "Allow",
  "Principal": { "Federated": "arn:aws:iam::111122223333:oidc-provider/token.actions.githubusercontent.com" },
  "Action": "sts:AssumeRoleWithWebIdentity",
  "Condition": {
    "StringEquals": {
      "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
      "token.actions.githubusercontent.com:sub": "repo:exemple-org/facturation:environment:production"
    }
  }
}
```


## 29.2 SPIFFE, un passeport pour services

Dans une architecture de microservices, des centaines de composants se parlent. **SPIFFE** est un standard ouvert qui attribue à chacun une identité vérifiable, sous la forme d'un nom du type `spiffe://exemple.fr/facturation/api`, et d'un certificat de très courte durée renouvelé automatiquement.[^spiffe] Le logiciel SPIRE en est la réalisation de référence, et beaucoup de maillages de services s'appuient dessus. Deux composants vérifient mutuellement leur passeport avant d'échanger. Le réseau cesse d'être une preuve d'appartenance.

## 29.3 Par où commencer

Ces techniques impressionnent, et il est inutile de tout transformer. On les applique à ce que l'on construit de neuf, puis aux flux qui portent les droits les plus élevés. Une vieille application interne avec un compte de service géré, restreint et surveillé, est dans une situation tout à fait acceptable.

[^spiffe]: [Projet SPIFFE](https://spiffe.io/docs/latest/spiffe-about/overview/), documentation.

---
