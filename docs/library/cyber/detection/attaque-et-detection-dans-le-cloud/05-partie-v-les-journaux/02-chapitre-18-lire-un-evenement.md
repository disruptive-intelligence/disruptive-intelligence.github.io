---
title: Chapitre 18 — Lire un événement
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie V — Les journaux
  - index.md
---

## 18.1 Anatomie d'un appel AWS

```json
{
  "eventTime": "2026-11-03T02:17:20Z",
  "eventSource": "iam.amazonaws.com",
  "eventName": "AttachUserPolicy",
  "awsRegion": "us-east-1",
  "sourceIPAddress": "203.0.113.77",
  "userAgent": "aws-cli/2.31.0",
  "userIdentity": {
    "type": "AssumedRole",
    "arn": "arn:aws:sts::111122223333:assumed-role/deploiement/ci-4821",
    "sessionContext": {
      "sessionIssuer": { "arn": "arn:aws:iam::111122223333:role/deploiement" },
      "attributes": { "creationDate": "2026-11-03T02:13:55Z", "mfaAuthenticated": "false" }
    }
  },
  "requestParameters": {
    "userName": "support2",
    "policyArn": "arn:aws:iam::aws:policy/AdministratorAccess"
  },
  "responseElements": null
}
```


On le lit en six questions. **Qui ?** Une session du rôle `deploiement`, ouverte sous le nom `ci-4821`. **Avec quoi ?** Un accès temporaire. **Quoi ?** L'ajout d'une politique à un utilisateur. **Sur quoi ?** L'utilisateur `support2`, avec les droits d'administrateur. **D'où ?** Une adresse, et un outil annoncé, tous deux falsifiables ou empruntables. **Résultat ?** Aucune erreur, donc réussi.

Le champ le plus précieux est le **contexte de session**. Il permet de remonter d'une session à celle qui l'a créée. Une enquête dans le cloud consiste en grande partie à suivre cette chaîne : telle clé a obtenu telle session, qui a endossé tel rôle, qui a créé tel utilisateur.

## 18.2 Les refus parlent

Un appel refusé est aussi instructif qu'un appel réussi. Une identité légitime fait toujours les mêmes choses et essuie peu de refus. Un intrus tâtonne. Une rafale de refus sur des services variés, par une identité habituellement discrète, est un excellent indice, et il arrive **tôt**.

## 18.3 Ce que l'adresse ne dit pas

Une adresse source peut être celle d'un service du fournisseur, qui agit pour quelqu'un. L'outil annoncé est un texte libre. On s'en sert pour comparer avec les habitudes, et jamais comme preuve à lui seul. Crimson Collective a eu la courtoisie de laisser « TruffleHog » dans ce champ. D'autres n'auront pas cette distraction.

---
