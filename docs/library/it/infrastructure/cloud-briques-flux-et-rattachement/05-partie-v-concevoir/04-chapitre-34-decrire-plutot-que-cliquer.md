---
title: Chapitre 34 — Décrire plutôt que cliquer
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie V — Concevoir
  - index.md
---

## 34.1 Le clic sans mémoire

La console est un excellent moyen d'apprendre. C'est un mauvais moyen de construire. Un clic ne laisse ni explication, ni relecture, ni possibilité de refaire à l'identique.

On décrit donc l'infrastructure dans des fichiers, avec Terraform, OpenTofu, Bicep ou CloudFormation. Le cours [Virtualisation, conteneurs et automatisation](../../../conteneurs/virtualisation-conteneurs-et-automatisation/index.md) détaille la méthode. Dans le cloud, elle passe du statut d'amélioration à celui de nécessité.

Voici, à titre de lecture, un espace de stockage correctement protégé :

```hcl
resource "aws_s3_bucket" "notices" {
  bucket = "heliomed-notices-prod"
  tags = {
    application  = "portail"
    environnement = "production"
    responsable  = "equipe-portail"
  }
}

resource "aws_s3_bucket_public_access_block" "notices" {
  bucket                  = aws_s3_bucket.notices.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "notices" {
  bucket = aws_s3_bucket.notices.id
  versioning_configuration {
    status = "Enabled"
  }
}
```


Même sans connaître ce langage, vous pouvez vérifier trois points : les étiquettes, le blocage de l'accès public et la conservation des versions. Voilà l'intérêt pour un non-développeur. *Le réglage devient lisible, donc contrôlable, avant d'exister.*

## 34.2 Contrôler avant de créer

Puisque l'infrastructure est un texte, un programme peut la relire. Des outils signalent un stockage public, une règle réseau ouverte au monde ou une base non chiffrée, *avant* le déploiement. Des règles d'organisation refusent ensuite ce qui aurait échappé au contrôle.

## 34.3 La dérive

Un collègue modifie un réglage dans la console pendant un incident. Le fichier ne correspond plus à la réalité. À la prochaine application, sa correction disparaîtra. On compare donc régulièrement le code et l'existant, et l'on adopte une règle claire : en production, on ne modifie à la main qu'en urgence, et l'on reporte la modification dans le code le lendemain.

## 34.4 Ce que voit le relecteur

Avant d'appliquer un changement, l'outil affiche un **plan** : ce qui sera créé, modifié ou détruit. Même sans écrire de code, vous pouvez relire ce plan. Trois points méritent toute votre attention.

Le mot *détruire*, surtout à côté d'une base ou d'un stockage. La mention *remplacer*, plus discrète : elle signifie que la ressource sera supprimée puis recréée, ce qui efface parfois ses données. Et le *nombre* de changements : si l'on devait modifier une règle et que le plan en annonce quarante-sept, on s'arrête et l'on cherche pourquoi.

HELIOMED a ajouté une protection simple. Les ressources qui portent des données refusent la suppression, sauf si une personne retire d'abord ce verrou, dans une modification séparée et relue.

## 34.5 Le fichier d'état

Terraform et OpenTofu gardent un **état**, qui relie le code aux ressources réelles. Ce fichier contient souvent des informations sensibles en clair. S'il est perdu, l'outil ne reconnaît plus ce qu'il a créé. S'il est modifié par deux personnes en même temps, il se corrompt.

On le conserve donc dans un stockage partagé, chiffré, avec verrou et versions, accessible aux seules personnes qui déploient. Il ne va *jamais* dans le dépôt de code.

## 34.6 Commencer sur un existant

Presque personne ne part de zéro. On ne réécrit pas quatre cents ressources en un mois. On commence par tout ce qui est *nouveau*. On importe ensuite les ressources partagées, comme le réseau et les droits, puis celles qui changent souvent. Le reste peut attendre son remplacement.

Un indicateur modeste suit le progrès : la part des modifications de production faites par le code. Passer de 10 % à 80 % en un an transforme une équipe.
