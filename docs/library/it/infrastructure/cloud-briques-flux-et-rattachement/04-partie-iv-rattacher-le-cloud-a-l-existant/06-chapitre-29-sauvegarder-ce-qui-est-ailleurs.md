---
title: Chapitre 29 — Sauvegarder ce qui est ailleurs
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 29.1 L'illusion la plus coûteuse

« C'est dans le cloud, donc c'est sauvegardé. » Cette phrase a coûté des entreprises. Le fournisseur conserve plusieurs copies contre la panne de *ses* disques. Si vous supprimez, si un programme écrase, si un attaquant efface, toutes les copies obéissent aussitôt.

## 29.2 Une histoire qui finit bien

En mai 2024, une plateforme d'UniSuper, un fonds de retraite australien, a disparu chez Google Cloud. Un an plus tôt, un opérateur du fournisseur avait laissé un champ vide dans un outil interne. Le système avait alors attribué à cette plateforme une durée de vie d'un an, sans que personne le sache. Le jour venu, il l'a supprimée, et personne n'a reçu d'avertissement[^c29-uni].

La plateforme était répartie sur deux zones. Cela n'a servi à rien, puisque l'ordre de suppression les concernait toutes les deux. Ce qui a sauvé le fonds, ce sont des sauvegardes rangées *en dehors* de cette plateforme, dont une partie gérée par un logiciel tiers. Le retour complet a tout de même demandé des jours de travail sans interruption, et les adhérents ont été privés d'accès pendant plus d'une semaine.

L'enseignement est précis. La redondance protège d'une panne. Elle ne protège pas d'un *ordre*, qu'il vienne d'un attaquant, d'un collègue ou du fournisseur.

## 29.3 Une sauvegarde qui résiste

Une copie sérieuse réunit quatre qualités. Elle est **séparée** : un autre compte, avec d'autres administrateurs. Elle est **verrouillée** : personne ne peut la supprimer avant la date prévue. Elle est **testée** : on restaure, on mesure le temps, on ouvre l'application. Et pour l'essentiel, elle est **hors du fournisseur**.

Les clés de chiffrement méritent une attention à part. Une sauvegarde intacte dont la clé a disparu avec le compte principal n'est qu'une suite de chiffres.

## 29.4 Et les SaaS

La messagerie, les documents partagés et la relation client ont des corbeilles et des durées de conservation. Ce ne sont pas des sauvegardes. On vérifie ce que l'éditeur sait restaurer, dans quel délai et avec quelle précision. Pour les données vitales, on ajoute une sauvegarde tierce ou un export régulier.

## 29.5 La règle et sa traduction

On connaît la règle ancienne : trois copies, sur deux supports, dont une ailleurs. On y ajoute aujourd'hui une copie impossible à modifier et un essai de restauration sans erreur. Dans le cloud, elle se traduit ainsi.

| Élément de la règle | Traduction |
|---|---|
| Plusieurs copies | La donnée active, une copie dans la région, une autre ailleurs |
| Supports différents | Service *différent* : une base exportée vers un stockage d'objets |
| Ailleurs | Autre région, autre compte et, pour l'essentiel, autre fournisseur |
| Non modifiable | Verrouillage avec durée minimale |
| Vérifiée | Restauration mesurée, dans un compte vide |

## 29.6 Ce que l'on oublie de sauvegarder

Les données sont copiées. Le jour de la reconstruction, il manque pourtant *tout le reste* : les politiques de droits, les règles du pare-feu, la zone DNS, la configuration du service d'identité, les clés, les images, les réglages des SaaS, la liste des tâches planifiées.

Le code d'infrastructure couvre une grande partie de ces éléments, à une condition : que le dépôt soit lui-même copié ailleurs. HELIOMED conservait son code chez le même éditeur que son annuaire. Le jour où l'annuaire tombait, personne ne pouvait plus se connecter pour lire la procédure de réparation de l'annuaire.

## 29.7 Restaurer dans le bon ordre

Quand tout est tombé, l'ordre compte autant que les copies. Les identités viennent en premier, car sans elles personne ne travaille. Viennent ensuite le réseau et les noms, puis les clés, les bases, les applications et enfin les échanges avec l'extérieur.

On écrit cet ordre, avec les dépendances, sur une page imprimée. On y inscrit aussi le numéro de contrat et le téléphone du support, car le portail d'assistance peut demander... une connexion par l'annuaire.

[^c29-uni]: Google Cloud, *Sharing details on a recent incident impacting one of our customers*, mai 2024. https://cloud.google.com/blog/products/infrastructure/details-of-google-cloud-gcve-incident/
