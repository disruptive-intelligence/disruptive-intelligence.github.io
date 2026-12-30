---
title: Chapitre 28 — Relier la supervision et la sécurité
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 28.1 Un écran de plus, ou le même écran

Le cloud arrive avec ses propres tableaux de bord. Si l'équipe d'exploitation doit en consulter six, elle n'en consultera aucun. On décide donc où se trouve la vue commune, et l'on y envoie l'essentiel.

Tout envoyer coûte cher et noie l'utile. On choisit : les alertes de disponibilité, le journal d'audit du plan de contrôle, les connexions, les alertes de sécurité du fournisseur, et les flux réseau des zones sensibles.

## 28.2 Le trajet des journaux

Chaque compte envoie son journal d'audit vers un stockage central, dans un compte réservé à la sécurité, avec verrouillage. De là, une copie part vers l'outil de détection de l'entreprise. Si l'un des comptes est compromis, l'intrus peut arrêter la collecte, ce qui se voit, mais il ne peut pas effacer le passé.

## 28.3 Ce que le SOC doit apprendre

Les alertes changent de nature. Un analyste habitué aux postes Windows découvre des événements comme « création d'une clé d'accès », « modification d'une politique » ou « désactivation d'un journal ». Aucun logiciel malveillant n'apparaît. Tout ressemble à de l'administration, puisque *c'en est*.

Il faut donc connaître le normal. Qui crée des accès, depuis où, à quelle heure ? Le pipeline agit-il la nuit ? Sans ces repères, chaque alerte paraît également étrange, et l'on finit par toutes les fermer. Le cours [Analyste SOC](../../../../cyber/detection/analyste-soc/index.md) développe cette méthode.

## 28.4 Traduire les anciens réflexes

| Dans une salle interne | Dans le cloud |
|---|---|
| Un poste se connecte à un contrôleur de domaine | Une identité appelle l'API |
| Création d'un compte administrateur local | Création d'une clé ou attribution d'un rôle |
| Effacement du journal Windows | Arrêt d'une collecte, réduction de la conservation |
| Copie d'une base vers une clé USB | Partage d'un instantané avec un autre compte |
| Mouvement latéral avec un outil d'administration | Endossement successif de rôles |
| Logiciel de minage sur un serveur | Création de machines dans une région inutilisée |

Cette table peut servir d'exercice d'équipe. Pour chaque ligne, on cherche dans ses propres journaux l'événement correspondant, et l'on vérifie qu'il arrive bien jusqu'à l'outil de détection. Un événement qui existe chez le fournisseur mais n'arrive pas au SOC n'existe pas.

## 28.5 Enrichir pour comprendre

Une alerte dit : « l'identité `r-7f3a` a modifié un groupe de sécurité ». L'analyste ne sait rien. La même alerte, enrichie, dit : « le pipeline du portail, équipe de Nantes, a ouvert le port 5432 de la base de production depuis Internet, hors d'un déploiement prévu ». Il sait aussitôt qui appeler.

L'enrichissement vient de l'inventaire et des étiquettes. Voilà une raison supplémentaire de les tenir : elles servent à la facture *et* à la nuit de l'incident.

## 28.6 Vérifier la chaîne

On déclenche volontairement un événement une fois par mois : la création d'une clé d'accès dans un compte de test, par exemple. On mesure le temps qui s'écoule jusqu'à l'alerte, puis jusqu'à la réaction. Une chaîne de détection qui n'est jamais éprouvée tombe en panne en silence, parce que son symptôme est *l'absence* d'alerte, que chacun prend pour une bonne nouvelle.
