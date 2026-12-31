---
title: Chapitre 19 — L'annuaire avant tout
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie V — Reconstruire l'identité
  - index.md
---

Une fois les hyperviseurs relevés et une sauvegarde retrouvée, la même question arrive toujours : par quoi commence-t-on ? La réponse est l'annuaire. Tant qu'il n'est pas rétabli **et digne de confiance**, chaque serveur que l'on restaure se raccorde soit à rien, soit à l'attaquant.

## 19.1 Ce que l'on perd avec lui

Dans une entreprise équipée en Windows, Active Directory ne se contente pas de vérifier des mots de passe. Il dit à chaque poste à quelle entreprise il appartient, distribue ses réglages, tient souvent le service de noms, garantit l'heure, protège l'accès aux fichiers et sert de référence à des dizaines d'applications.

S'il disparaît sans copie, il faut recréer chaque compte, chaque groupe, chaque droit, puis rattacher les machines une par une. Les permissions posées sur les fichiers désignent des identifiants qui n'existent plus : les documents sont là, et personne n'a le droit de les ouvrir. C'est ce scénario que Maersk a évité grâce à une coupure de courant au Ghana.

## 19.2 Détruit ou compromis

Deux situations se présentent, et on les confond sous la pression.

L'annuaire est **détruit** : les contrôleurs sont chiffrés ou effacés. On part d'une sauvegarde et on suit la procédure de restauration de forêt, au chapitre 21.

L'annuaire est **compromis** : il fonctionne, mais l'intrus en a été le maître. On garde les données et on remplace tout ce qui permet de les contrôler, avec la méthode du contrôleur pivot, au chapitre 22.

Le cas réel est presque toujours un mélange. La sauvegarde que l'on restaure date d'une période où l'attaquant était déjà là, donc elle le contient. Une restauration se termine alors par un nettoyage. Restaurer sans nettoyer redonne à l'intrus un accès qu'on venait de lui retirer.

## 19.3 La troisième voie

Reste la possibilité de créer un annuaire neuf et d'y migrer les comptes. Elle séduit, puisqu'on repart d'une feuille blanche. Elle demande des mois dans une organisation de taille moyenne : chaque application, chaque partage, chaque poste doit changer de maison.

On la réserve à trois cas. Aucune sauvegarde n'existe. L'annuaire est si ancien et si encombré que personne ne peut garantir son nettoyage. Ou bien la direction choisit délibérément le troisième scénario du chapitre 5, en acceptant sa durée. Même alors, on commence généralement par assainir l'ancien, pour faire tourner l'entreprise pendant la migration.

---
