---
title: Chapitre 41 — Le contrat et la sortie
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VII — Décider et gouverner
  - index.md
---

## 41.1 Ce que l'on signe

Les grands fournisseurs proposent un contrat standard, peu négociable pour un client moyen. Il faut tout de même le lire, avec cinq questions en tête : où sont les données, qui peut y accéder, comment les récupère-t-on, que se passe-t-il si le prix change, et sous quel préavis le service peut-il être arrêté ou retiré ?

## 41.2 Trois sortes d'attachement

L'attachement **technique** vient des services propres à un fournisseur. L'attachement **aux données** vient de leur volume : déplacer deux cents téraoctets prend des semaines. L'attachement **humain** vient des compétences et des habitudes. Le dernier est le plus fort, et n'apparaît dans aucun contrat.

Vouloir les supprimer tous coûte plus cher que de les accepter. On fait un choix lucide : pour chaque service propre à un fournisseur, on note le gain obtenu et le travail nécessaire pour en sortir.

## 41.3 Ce que la loi européenne a changé

Le règlement européen sur les données, ou **Data Act**, encadre le changement de fournisseur. Le préavis ne peut dépasser deux mois, et le fournisseur doit aider au transfert. À partir du **12 janvier 2027**, il ne peut plus facturer le changement, y compris la sortie des données liée à ce départ[^c41-da].

La portée doit être bien comprise. Les pénalités de résiliation d'un engagement restent possibles, et le travail de migration reste à votre charge. Le règlement supprime le péage, il ne déplace pas les meubles.

## 41.4 Un plan de sortie en deux pages

Pour chaque application importante, on écrit : le format d'export, le volume et la durée de transfert, l'équivalent possible ailleurs, les compétences requises, le délai estimé et la date du dernier essai. On essaie *réellement* l'export une fois par an. C'est souvent à cette occasion que l'on découvre un format inutilisable.

## 41.5 Lire un engagement de service

Un engagement affiche « 99,95 % ». On cherche quatre précisions dans le texte.

*Sur quelle période ?* Un pourcentage mensuel et un pourcentage annuel n'autorisent pas la même coupure continue. *Sur quel périmètre ?* L'engagement peut exiger que vous utilisiez deux zones ; avec une seule, vous n'y avez pas droit. *Qui mesure, et comment ?* Un service très lent est parfois compté comme disponible. *Comment réclame-t-on ?* Dans beaucoup de contrats, l'avoir n'est pas automatique, et la demande doit être faite dans un délai court.

On conserve donc ses propres mesures de disponibilité. Elles servent à la réclamation et, plus encore, à la discussion de renouvellement.

## 41.6 Négocier ce qui peut l'être

Un client moyen ne changera pas les clauses générales d'un géant. Il peut souvent obtenir autre chose : une remise liée à un volume, un accompagnement à la migration, des formations, un interlocuteur nommé, un plafond d'augmentation à la reconduction ou l'alignement des dates de fin de plusieurs contrats.

Avec un éditeur de SaaS plus petit, la négociation est réelle. On y place les points qui comptent : le délai de notification d'un incident, la liste des sous-traitants et leur changement, l'aide à la sortie, le format d'export et la preuve de suppression.

## 41.7 Quand le fournisseur disparaît

Un éditeur peut être racheté, abandonner un produit ou fermer. Les conséquences dépendent de ce que l'on a prévu. Un export régulier, dans un format lisible sans l'outil, est la protection la plus simple. Pour un logiciel vital, un dépôt du code source chez un tiers peut être envisagé, avec une condition rarement vérifiée : quelqu'un saurait-il vraiment le faire fonctionner ?

[^c41-da]: Règlement (UE) 2023/2854, articles 23 à 31. https://eur-lex.europa.eu/eli/reg/2023/2854/oj ; DLA Piper, *Cloud exit under the EU Data Act*, 2026. https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/cloud-exit-under-the-eu-data-act
