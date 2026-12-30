---
title: Chapitre 8 — Comptes, abonnements et projets
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 8.1 La boîte qui contient tout

Avant la première machine, il y a une boîte administrative. AWS l'appelle un **compte**, Azure un **abonnement**, Google un **projet**. Cette boîte porte les ressources, les droits et la facture. Elle est surtout une *cloison*, la plus solide que le fournisseur propose : ce qui se trouve dans l'une ne voit pas, par défaut, ce qui se trouve dans l'autre.

Beaucoup d'organisations commencent avec une seule boîte. C'est commode pendant six mois. Puis la production, les essais, le stagiaire et le prestataire se côtoient au même endroit, et une erreur dans un script de test supprime une base de production.

## 8.2 Une arborescence

On crée donc plusieurs boîtes, rangées dans une hiérarchie. Les règles posées en haut s'appliquent à tout ce qui se trouve en dessous.

```mermaid
flowchart TB
  O["Organisation HELIOMED"] --> S["Socle"]
  O --> P["Production"]
  O --> N["Hors production"]
  O --> B["Bac à sable"]
  S --> S1["Journaux et sécurité"]
  S --> S2["Réseau central"]
  S --> S3["Identités et outils"]
  P --> P1["Portail client"]
  P --> P2["Données de l'usine"]
  N --> N1["Portail client, test"]
  B --> B1["Essais, budget limité<br/>effacé chaque mois"]
```


Une boîte par application et par environnement est une bonne règle de départ. Elle limite les dégâts, rend la facture lisible et facilite la suppression : quand le projet s'arrête, on ferme la boîte.

## 8.3 Des garde-fous plutôt que des consignes

Au sommet, on installe des règles que personne ne peut contourner, pas même l'administrateur d'une boîte. Elles interdisent, par exemple, de créer une ressource hors d'Europe, de désactiver les journaux d'audit ou de rendre un stockage public. AWS les nomme *Service Control Policies*, Azure *Azure Policy*, Google *Organization Policies*.

Une consigne écrite dans un document sera oubliée. Une règle qui répond « refusé » ne l'est jamais.

## 8.4 La zone d'atterrissage

L'ensemble formé par la hiérarchie, les garde-fous, les journaux centralisés, le réseau de base et les identités s'appelle une **landing zone**, ou zone d'atterrissage. C'est la piste que l'on construit avant de faire venir les avions. Les fournisseurs publient des modèles prêts à l'emploi.

HELIOMED ne l'a pas fait. En dix-huit mois, elle a compté vingt-trois abonnements, dont neuf ouverts avec la carte bancaire d'un chef de projet. Les ranger a demandé plus de travail que de construire la piste d'abord.

## 8.5 Les étiquettes

Chaque ressource peut porter des **étiquettes**, ou *tags* : application, environnement, responsable, centre de coût, sensibilité. Elles semblent anodines. Ce sont elles qui permettent, deux ans plus tard, de savoir à qui appartient ce disque à 400 euros par mois. On les rend obligatoires *dès le premier jour*, par une règle.

## 8.6 Nommer les choses

Un nom de ressource est lu des milliers de fois, souvent par quelqu'un de fatigué. Une convention simple aide tout le monde : l'application, l'environnement, la région, le type, un numéro. `portail-prod-paris-web-01` se comprend sans documentation. `test-final-v2-new` raconte une autre histoire.

Deux précautions : les noms de certains stockages sont visibles du monde entier, et l'on n'y inscrit donc rien de sensible. Et beaucoup de ressources ne peuvent pas être renommées, ce qui oblige à réfléchir avant.

## 8.7 La vie d'un compte

Un compte naît, grandit et doit mourir. On définit ces trois moments.

À la naissance, un formulaire recueille le responsable, le budget, la sensibilité et la date de fin prévue. Un automatisme crée le compte dans la bonne branche, avec ses journaux, ses garde-fous et son réseau. Cela prend dix minutes, et la voie officielle devient plus rapide que la carte bancaire.

Pendant sa vie, une revue semestrielle vérifie que le responsable est toujours là. Une ressource sans propriétaire est une ressource que personne ne corrigera.

À la fin, on exporte ce qui doit être conservé, on révoque les accès, on supprime les ressources, puis on ferme. Les fournisseurs gardent souvent un compte fermé pendant quelques semaines, ce qui laisse une chance de se raviser. On vérifie enfin que rien d'autre ne pointait vers lui. Un nom de domaine qui désigne encore un stockage supprimé peut être *repris* par un inconnu, qui publiera ses propres pages sous votre nom.

> **À retenir.** La structure des comptes est la première décision d'architecture. C'est aussi la plus pénible à corriger ensuite.
