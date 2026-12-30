---
title: Chapitre 4 — Le stockage virtuel
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 4.1 Un disque dans un fichier

Le disque d'une VM est le plus souvent un gros fichier. Chaque plateforme a son format : **VMDK** chez VMware, **VHDX** chez Microsoft, **QCOW2** avec KVM. Sur certains stockages, comme Ceph, LVM ou ZFS, il s'agit d'un volume plutôt que d'un fichier, mais l'idée est la même.

L'endroit où sont rangés ces disques s'appelle une **banque de données**, ou *datastore*. Il peut s'agir des disques de l'hôte, d'un NAS, d'un SAN ou d'un stockage réparti entre plusieurs hôtes.

## 4.2 Comment l'hôte atteint le stockage

Quand les disques ne sont pas dans l'hôte, il faut un protocole pour les atteindre. Deux familles existent, et la différence explique beaucoup de comportements.

En mode **bloc**, la baie présente un disque brut, et l'hôte y pose son propre système de fichiers. **Fibre Channel** emploie un réseau séparé, avec ses commutateurs et ses cartes ; il est rapide, stable et coûteux. **iSCSI** transporte les mêmes commandes sur un réseau Ethernet ordinaire. **NVMe over Fabrics**, plus récent, est conçu pour les SSD et réduit encore la latence.

En mode **fichier**, la baie possède le système de fichiers et partage des dossiers, par **NFS** ou par **SMB**. C'est plus simple à administrer, et parfaitement convenable pour beaucoup d'usages.

Dans les deux cas, un hôte sérieux dispose de *deux chemins* indépendants vers la baie : deux cartes, deux commutateurs, deux contrôleurs. On parle de **multipath**. Le défaut classique est un second chemin en panne depuis des mois, que personne ne surveille. Tout fonctionne, jusqu'au jour où le premier tombe.

## 4.3 Alloué d'avance ou à la demande

On crée une VM avec un disque de 200 Go. Faut-il réserver ces 200 Go tout de suite ? Avec un disque **épais**, oui. Avec un disque **fin**, ou *thin*, le fichier ne contient que ce qui a été écrit, et grandit avec le temps.

Le provisionnement fin économise beaucoup de place. Il permet aussi de promettre 50 To sur un stockage de 20. Tant que personne ne réclame son dû, tout va bien. Le jour où le stockage est plein, *toutes* les VM qui s'y trouvent se figent en même temps, et parfois leurs données sont endommagées.

La surveillance de l'espace réellement libre est donc l'alerte la plus importante d'une plateforme virtualisée. On la règle à 80 %, pas à 95 %, parce qu'il faut du temps pour réagir.

Un autre détail surprend. Quand l'invité supprime un fichier, l'espace ne revient pas tout seul à l'hôte. Il faut qu'il signale les blocs libérés, par une commande appelée *TRIM* ou *UNMAP*, et que toute la chaîne la transmette.

## 4.4 L'instantané, si utile et si mal compris

Un **instantané**, ou *snapshot*, fige l'état d'une VM à un moment donné. On le prend avant une mise à jour ; si elle échoue, on revient en arrière en une minute. C'est l'un des plus grands conforts de la virtualisation.

Voici comment il fonctionne. L'hyperviseur cesse d'écrire dans le disque d'origine et ouvre un nouveau fichier, qui ne contient que les *différences*. Pour lire une donnée, il cherche d'abord dans ce fichier, puis dans l'original.

```mermaid
flowchart TB
  D["Disque d'origine<br/>figé au moment de l'instantané"] --> S1["Fichier de différences n° 1<br/>grandit à chaque écriture"]
  S1 --> S2["Fichier de différences n° 2<br/>second instantané"]
  V["La VM écrit ici"] --> S2
  S2 -.->|suppression : tout doit être fusionné| D
```


Trois conséquences en découlent. L'instantané *ne contient pas* une copie des données : si le disque d'origine est perdu, il ne sert à rien. Il *grandit* sans limite et peut remplir le stockage. Et il *ralentit* la VM, de plus en plus. Un instantané de quelques heures est un outil ; un instantané de six mois est une bombe à retardement, dont la suppression occupera le stockage pendant toute une nuit.

> **À retenir.** Un instantané n'est pas une sauvegarde. Il vit au même endroit que la machine, dépend d'elle et disparaît avec elle. On le supprime dans les trois jours.

## 4.5 Le cas particulier des bases de données et des annuaires

Un instantané pris sur une VM en marche ressemble à une coupure de courant : le disque est figé pendant que des écritures étaient en cours. La plupart des systèmes s'en remettent. Pour une base de données, on demande d'abord à l'application de vider ses tampons. Sous Windows, le service **VSS** s'en charge.

Revenir en arrière sur un *contrôleur de domaine* a longtemps été dangereux. Les autres contrôleurs croyaient avoir déjà reçu des modifications qui n'existaient plus, et l'annuaire divergeait en silence. Les versions modernes de Windows et des hyperviseurs détectent ce retour grâce à un identifiant appelé *VM-Generation ID*. Mais la règle demeure : on restaure un annuaire selon sa propre procédure, pas avec un clic sur un instantané.
