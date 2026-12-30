---
title: Chapitre 38 — Détecter et répondre
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VI — Sécuriser
  - index.md
---

## 38.1 Les événements qui comptent

Une dizaine d'événements méritent une alerte dans presque toute organisation :

- une connexion du compte racine ou d'un compte de secours ;
- la création d'un utilisateur, d'une clé d'accès ou d'un secret d'application ;
- la modification d'une politique de droits, ou l'attribution d'un rôle d'administration ;
- l'ajout d'une fédération d'identité ou d'un domaine de confiance ;
- l'arrêt ou la réduction d'un journal ;
- l'ouverture d'un stockage ou d'un port au monde entier ;
- la suppression de sauvegardes, d'instantanés ou de clés de chiffrement ;
- la création de ressources dans une région inhabituelle ;
- un volume de lecture anormal sur un stockage sensible ;
- le partage d'une image ou d'un instantané avec un compte inconnu.

## 38.2 Les premières minutes

Une clé a fui. Le réflexe est de la supprimer. C'est nécessaire, et insuffisant.

1. **Désactiver** la clé plutôt que de la supprimer, pour conserver son historique.
2. **Révoquer les sessions** déjà ouvertes : un jeton temporaire survit à la clé qui l'a produit.
3. **Lire le journal** : qu'a fait cette identité, dans *toutes* les régions, depuis la date probable de la fuite ?
4. **Chercher ce qu'elle a créé** : clés, comptes, rôles, fonctions, machines, règles.
5. **Protéger** les sauvegardes et les clés de chiffrement.
6. **Conserver les preuves** : instantanés des disques, export des journaux vers un lieu sûr.
7. **Reconstruire** plutôt que nettoyer.

L'ordre des deux premières étapes compte. Beaucoup d'équipes ont coupé la clé et laissé l'intrus travailler douze heures avec un jeton encore valable.

## 38.3 Enquêter sans salle des machines

On ne saisit pas un disque chez un fournisseur. On en prend un **instantané**, que l'on attache à une machine d'analyse, dans un compte isolé. La mémoire d'une machine arrêtée est perdue, et celle d'un conteneur ou d'une fonction disparaît en quelques minutes. Les journaux deviennent la preuve principale, d'où l'insistance du [chapitre 17](../02-partie-ii-les-briques/10-chapitre-17-observer.md).

On prépare trois éléments avant l'incident : un compte d'enquête prêt à l'emploi, un rôle de lecture sur tous les comptes et le moyen de joindre le support du fournisseur en urgence, avec le numéro de contrat. Les cours [Réponse à incident](../../../../cyber/detection/reponse-a-incident/index.md) et [Threat hunting avec l'EDR](../../../../cyber/detection/threat-hunting-avec-l-edr/index.md) traitent la conduite générale.

## 38.4 Préparer trois fiches

Le stress réduit la mémoire. On rédige donc à l'avance trois fiches d'une page, avec les commandes exactes de *votre* environnement et le nom des personnes qui peuvent décider.

**Identité compromise.** Comment désactiver, comment fermer les sessions, comment lister ce que cette identité a créé, qui peut autoriser la coupure d'un compte de service en production.

**Ressource exposée.** Comment fermer l'accès, comment savoir depuis quand il était ouvert, où se trouvent les journaux d'accès, comment déterminer si quelqu'un est venu.

**Dépense anormale.** Comment identifier la région et le service, comment arrêter les ressources sans les supprimer, comment joindre le fournisseur, qui accorde parfois un geste en cas de fraude rapidement signalée.

## 38.5 Mesurer l'étendue d'une fuite

Un stockage a été public pendant onze jours. La question de la direction est simple : « quelqu'un a-t-il pris les données ? » Trois réponses sont possibles.

*Non, et nous le prouvons* : les journaux d'accès étaient actifs, et ne montrent que des visites connues. *Oui, voici lesquelles.* Ou bien : *nous ne savons pas*, parce que ces journaux n'étaient pas activés. Dans ce dernier cas, on doit raisonner comme si la copie avait eu lieu, avec les conséquences réglementaires que cela entraîne.

La différence entre la première et la troisième réponse se joue des mois plus tôt, avec un réglage à quelques euros.

## 38.6 Le délai de notification

Une violation de données personnelles se notifie à la CNIL dans les soixante-douze heures après en avoir pris connaissance, si elle présente un risque pour les personnes. D'autres textes prévoient un premier signalement plus rapide. Le fournisseur, comme sous-traitant, doit prévenir son client dans les meilleurs délais.

On lit donc *à l'avance* ce que le contrat prévoit : par quel canal, vers quelle adresse, et qui la consulte le week-end. Des notifications importantes sont restées trois semaines dans la boîte aux lettres d'une personne partie à la retraite.
