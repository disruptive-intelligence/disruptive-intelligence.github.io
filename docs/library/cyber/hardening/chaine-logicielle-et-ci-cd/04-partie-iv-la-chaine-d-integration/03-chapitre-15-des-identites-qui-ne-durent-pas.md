---
title: Chapitre 15 — Des identités qui ne durent pas
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie IV — La chaîne d'intégration
  - index.md
---

## 15.1 Le problème de la clé rangée

Pendant longtemps, une chaîne qui devait déployer détenait une clé permanente du cloud, copiée dans les réglages du dépôt. Elle ne changeait jamais. Quiconque la lisait une fois pouvait s'en servir des mois plus tard, depuis n'importe où.

## 15.2 La fédération

L'**identité fédérée**, fondée sur le protocole OpenID Connect, remplace la clé par une présentation. La plateforme d'intégration délivre à chaque exécution un document signé : « je suis le workflow *déployer*, du dépôt *cadence/tournees*, sur l'étiquette *v3.2.0*, dans l'environnement *production* ». Le fournisseur de cloud, ou le registre, vérifie la signature, compare ces affirmations à ce qu'il attend, et remet un accès valable quelques minutes.

```mermaid
sequenceDiagram
    participant W as Workflow
    participant G as Plateforme d'intégration
    participant C as Cloud ou registre
    W->>G: Demande une identité
    G-->>W: Document signé, quelques minutes
    W->>C: Présente le document
    C->>C: Vérifie signature, dépôt, branche, environnement
    C-->>W: Accès temporaire et limité
```


## 15.3 Les conditions font tout

La sécurité dépend de ce que l'on vérifie. L'erreur classique consiste à accepter tout workflow du dépôt, voire de l'organisation. Voici une politique AWS correcte. Elle exige le dépôt **et** l'environnement.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "Federated": "arn:aws:iam::111122223333:oidc-provider/token.actions.githubusercontent.com"
    },
    "Action": "sts:AssumeRoleWithWebIdentity",
    "Condition": {
      "StringEquals": {
        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
        "token.actions.githubusercontent.com:sub": "repo:cadence-soins/tournees:environment:production"
      }
    }
  }]
}
```


Un astérisque mal placé dans la seconde condition, comme `repo:cadence-soins/*`, donnerait l'accès à la production à n'importe quel dépôt de l'organisation, y compris celui des essais du stagiaire.

## 15.4 Le mouvement est général

npm, PyPI et d'autres registres acceptent cette forme de publication, dite *trusted publishing*. npm prévoit de mettre fin le 28 février 2027 à la publication directe par des jetons qui contournent le second facteur.[^npm28] GitHub permet depuis décembre 2026, en préversion, à une application d'être activée par l'identité d'un workflow précis, sans clé privée rangée dans les secrets.[^app]

## 15.5 La limite

Une identité temporaire volée pendant sa durée de vie fonctionne aussi bien qu'une autre. C'est ce qui s'est produit en mai. La fédération supprime le vol à froid et n'empêche pas le vol à chaud. Il reste donc à garantir que **rien d'inconnu ne s'exécute** dans la tâche qui détient cette permission. C'est l'objet du chapitre suivant.

[^npm28]: GitHub, [*npm to end direct publishing with bypass-2FA tokens*](https://github.blog/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/), 14 décembre 2026.
[^app]: GitHub, [*GitHub Apps now trust Actions workflows as credentials*](https://github.blog/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials), 18 décembre 2026.

---
