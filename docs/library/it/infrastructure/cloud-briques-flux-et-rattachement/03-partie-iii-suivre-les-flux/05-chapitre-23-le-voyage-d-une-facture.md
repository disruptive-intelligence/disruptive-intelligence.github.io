---
title: Chapitre 23 — Le voyage d'une facture
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie III — Suivre les flux
  - index.md
---

## 23.1 Ce qui se paie

Trois compteurs tournent. Le **temps** : une machine allumée, même inutile. La **quantité** : des gigaoctets conservés, des requêtes, des exécutions. Et le **transfert** : les données qui sortent.

Ce dernier surprend toujours. Faire *entrer* des données est généralement gratuit. Les faire *sortir* vers Internet se paie. Les faire passer d'une région à l'autre aussi, et souvent d'une zone à l'autre. Une architecture bavarde, où deux services installés dans des zones différentes échangent sans cesse, produit une facture invisible sur les schémas.

## 23.2 Un exemple raisonné

HELIOMED a reçu un jour une facture de réseau quatre fois plus élevée que prévu. Les machines privées téléchargeaient chaque nuit des centaines de gigaoctets depuis un stockage situé... dans la même région. Le trafic passait par la passerelle NAT, facturée au volume. Un point d'accès privé, configuré en dix minutes, a supprimé cette dépense.

La leçon dépasse l'anecdote. Dans le cloud, *le chemin d'un flux a un prix*. Un schéma d'architecture est aussi un schéma de coûts.

## 23.3 Trois réflexes

- Une alerte de budget sur chaque compte, dès le premier jour. Elle prévient ; elle ne coupe rien.
- Une étiquette de responsable sur chaque ressource.
- Une revue mensuelle des dix lignes les plus chères, avec les équipes concernées.

## 23.4 Estimer avant de construire

Les fournisseurs proposent des calculateurs. Le résultat dépend surtout des hypothèses, que l'on écrit donc à côté du chiffre. Pour une application web, cinq valeurs suffisent à obtenir un ordre de grandeur : le nombre d'heures de fonctionnement, la taille des machines, le volume conservé, le volume qui sort et le nombre de requêtes.

Une méthode honnête présente trois scénarios, faible, attendu et fort, et cherche *ce qui domine*. Dans l'un, ce sera la base. Dans l'autre, le transfert. Connaître le poste dominant vaut mieux qu'un total précis au centime, car c'est lui que l'architecture peut changer.

## 23.5 Trois surprises classiques

**Les journaux.** Une application passée en mode détaillé pour une journée y reste six mois. Le volume facturé dépasse celui des machines.

**Les environnements oubliés.** Un essai de plateforme de données, lancé pour une démonstration, tourne encore au printemps suivant.

**La copie entre régions.** Quelqu'un active une réplication « par sécurité » sur un stockage de journaux. Chaque ligne est désormais stockée deux fois et transportée une fois.

Aucune de ces surprises n'est technique. Elles ont en commun l'absence de propriétaire et de date de fin.

## 23.6 Relier la dépense à une valeur

Une facture qui augmente n'est pas forcément une mauvaise nouvelle. Si le nombre de commandes a doublé et que la dépense a progressé de 30 %, l'architecture fonctionne bien. On suit donc un coût *par unité utile* : par commande, par dossier traité, par élève, par consultation. Cet indicateur parle à une direction, alors que « le prix de la mémoire » ne dit rien à personne.

> **À retenir.** Savoir raconter un flux de bout en bout, avec ses identités, ses traces et son prix, vaut mieux que connaître par cœur deux cents noms de services.
