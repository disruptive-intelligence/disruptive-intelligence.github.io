---
title: Chapitre 17 — Observer
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 17.1 Trois sortes de traces

Les **métriques** sont des nombres dans le temps : charge, erreurs, latence. Elles disent *que* quelque chose ne va pas. Les **journaux** sont des lignes d'événements. Ils disent *ce qui* s'est passé. Les **traces** suivent une requête à travers plusieurs services. Elles disent *où* le temps s'est perdu.

*CloudWatch*, *Azure Monitor* et *Cloud Monitoring* rassemblent tout cela, avec une facturation au volume qu'il faut surveiller. Il arrive que les journaux coûtent plus cher que l'application qu'ils observent.

## 17.2 Le journal d'audit

Un journal mérite un traitement à part : celui du plan de contrôle. *CloudTrail* chez AWS, le *journal d'activité* chez Azure, *Cloud Audit Logs* chez Google. Il contient chaque appel de gestion, avec l'identité, l'heure et l'adresse d'origine.

Sans lui, aucune enquête n'est possible. On l'active partout, dans *toutes* les régions, on l'envoie vers un compte séparé où les administrateurs ordinaires ne peuvent rien effacer, et on le conserve au moins un an.

Un point surprend souvent. Les accès *aux données*, comme la lecture d'un objet, ne sont généralement pas enregistrés par défaut, à cause de leur volume. On les active au moins pour les espaces sensibles. Sinon, après une fuite, on saura que la porte était ouverte, sans savoir qui est entré ni ce qu'il a emporté.

## 17.3 Ce que contient une ligne d'audit

Voici, simplifiée, une ligne du journal d'AWS. Elle mérite d'être lue lentement une fois dans sa vie.

```json
{
  "eventTime": "2026-11-14T02:17:41Z",
  "eventName": "CreateAccessKey",
  "eventSource": "iam.amazonaws.com",
  "awsRegion": "us-east-1",
  "sourceIPAddress": "203.0.113.45",
  "userAgent": "aws-cli/2.15.0",
  "userIdentity": { "type": "IAMUser", "userName": "sauvegarde" },
  "requestParameters": { "userName": "admin-paie" }
}
```


*Quand* : une nuit de samedi, à 2 h 17 en temps universel. *Quoi* : la création d'une clé d'accès. *Par qui* : un compte technique nommé « sauvegarde ». *Pour qui* : un autre compte, « admin-paie ». *D'où* : une adresse extérieure, avec l'outil en ligne de commande.

Aucun élément n'est anormal en soi. Ensemble, ils racontent une prise de contrôle : un compte de sauvegarde n'a aucune raison de fabriquer des clés pour un administrateur. Un bon analyste apprend à poser cette question de *vraisemblance* bien plus qu'à reconnaître des signatures.

## 17.4 Alerter sans épuiser

Une alerte utile remplit trois conditions : quelqu'un doit agir, il sait quoi faire, et l'attente aggraverait la situation. Tout le reste va dans un tableau de bord.

On préfère les symptômes aux causes. « Les clients reçoivent des erreurs depuis cinq minutes » mérite un réveil. « Le processeur est à 90 % » ne le mérite pas, car ce peut être un signe de bonne utilisation. On relit enfin les alertes chaque mois : celles qui n'ont provoqué aucune action trois fois de suite sont corrigées ou supprimées.

## 17.5 Combien de temps conserver

La durée se décide par usage. Quelques jours pour les traces détaillées. Un à trois mois pour les journaux d'application. Un an au moins pour l'audit et les connexions, puisque des intrusions se découvrent des mois après. Au-delà, on garde ce que la loi ou le contrat impose, dans un stockage froid et verrouillé.

On n'oublie pas que des journaux contiennent des données personnelles, et parfois des secrets imprimés par une application maladroite. Ils méritent des droits d'accès, eux aussi.

> **À retenir.** Un journal qui n'existe pas ne se rattrape pas. C'est la première chose à vérifier dans un environnement que l'on découvre.
