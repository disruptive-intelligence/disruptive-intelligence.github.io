---
title: Chapitre 20 — Le voyage d'un administrateur
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie III — Suivre les flux
  - index.md
---

## 20.1 De l'écran à la ressource

Amélie Roux, administratrice à Nantes, doit augmenter la taille d'une base. Voici son parcours dans une organisation bien réglée.

1. Elle ouvre la console et se connecte avec son compte d'entreprise, dans l'annuaire de HELIOMED.
2. L'annuaire exige une clé physique, puis vérifie que son poste est géré et à jour.
3. Il remet au fournisseur une preuve signée. Aucun mot de passe n'a circulé.
4. Amélie demande le rôle « exploitation base de données » pour une heure, en citant un numéro de demande.
5. Elle modifie la base. L'API vérifie ses droits, exécute et enregistre.
6. L'équipe de sécurité voit l'événement. Au bout d'une heure, le rôle disparaît.

## 20.2 Le même parcours, mal réglé

Dans la version de 2023, Amélie possédait un compte local dans la console, un mot de passe et des droits permanents de propriétaire. Une clé d'accès se trouvait aussi dans un fichier de son poste, « pour les scripts ». Le vol de ce fichier aurait suffi à tout perdre, sans laisser d'autre trace qu'une activité apparemment normale d'Amélie.

## 20.3 Accéder à une machine privée

Il reste parfois nécessaire d'ouvrir une session sur une machine. On ne lui donne pas d'adresse publique. On passe par un service de rebond géré, comme *Session Manager*, *Azure Bastion* ou *Identity-Aware Proxy*. L'administrateur s'authentifie auprès de la plateforme, qui ouvre un tunnel vers la machine et enregistre la session. Aucun port d'administration n'est ouvert vers Internet.

## 20.4 La délégation à un prestataire

HELIOMED confie l'exploitation de nuit à un prestataire. La mauvaise méthode consiste à créer trois comptes nommés « presta1 », « presta2 » et « presta3 » avec des droits étendus. Personne ne sait qui se connecte, ni si la personne travaille encore là-bas.

La bonne méthode utilise l'annuaire *du prestataire*. Ses employés se connectent chez lui, puis endossent un rôle limité chez HELIOMED. Le journal garde leur identité réelle. Quand l'un d'eux quitte l'entreprise, son accès disparaît sans que HELIOMED ait à le savoir. Une condition exige le second facteur, une autre limite les horaires, et une alerte signale tout usage hors contrat.

Chez AWS, on ajoute à cette relation un *identifiant externe*, valeur convenue entre les deux parties. Il évite qu'un prestataire servant plusieurs clients soit trompé et agisse chez l'un en croyant agir pour l'autre.

## 20.5 Le bris de glace

Un soir, l'annuaire est en panne. Plus personne ne peut se connecter à la console, y compris pour réparer l'annuaire. C'est pour ce soir-là qu'existent les **comptes de secours**.

On les prépare froidement : deux comptes, créés directement chez le fournisseur, protégés par deux clés physiques placées dans deux coffres. Une procédure sur papier explique comment les utiliser. Leur usage déclenche une alerte bruyante. On les essaie deux fois par an, car un compte de secours jamais essayé est, statistiquement, un compte qui ne marche pas.

## 20.6 Le poste de l'administrateur

Toutes ces précautions s'effondrent si le poste lui-même est compromis. Un logiciel espion vole les *cookies* de session et poursuit la visite à la place de l'administrateur, sans mot de passe ni second facteur.

On administre donc depuis un poste réservé, ou depuis un environnement distant dédié, sans messagerie ni navigation ordinaire. On raccourcit les sessions d'administration et, quand le fournisseur le permet, on lie le jeton à l'appareil. Un cookie volé devient alors inutilisable ailleurs.

> **À retenir.** Un accès d'administration sain est personnel, fort, temporaire et enregistré. Si l'un des quatre manque, notez lequel et pourquoi.
