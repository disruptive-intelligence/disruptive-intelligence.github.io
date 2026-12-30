---
title: Chapitre 2 — Comment un hyperviseur partage une machine
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 2.1 Le problème à résoudre

Un système d'exploitation est conçu pour régner seul sur sa machine. Il décide quel programme s'exécute, règle la mémoire et commande les périphériques. Que se passe-t-il si l'on en place deux côte à côte ? Chacun croit commander, et ils se détruisent mutuellement.

Les processeurs distinguent plusieurs niveaux de privilège, appelés **anneaux**. Le noyau du système occupe l'anneau 0, où tout est permis. Les applications occupent l'anneau 3, où presque tout doit être demandé. L'hyperviseur devait donc se placer *au-dessus* de l'anneau 0, dans un endroit qui n'existait pas.

## 2.2 Trois façons de tricher

La première solution, celle de VMware en 1999, consistait à lire le code du système invité et à réécrire à la volée les instructions dangereuses. On parle de **traduction binaire**. C'était une prouesse, et cela coûtait des performances.

La deuxième consistait à *modifier* le système invité pour qu'il coopère. Au lieu de commander le matériel, il appelle l'hyperviseur. C'est la **paravirtualisation**, popularisée par Xen en 2003. Elle est rapide, mais impossible avec un système que l'on ne peut pas modifier.

La troisième est venue des fabricants de processeurs. À partir de 2005, Intel avec **VT-x** et AMD avec **AMD-V** ont ajouté un mode spécial. L'invité s'exécute dans son propre monde, avec son anneau 0 à lui. Dès qu'il tente une opération sensible, le processeur l'interrompt et rend la main à l'hyperviseur. Cette interruption s'appelle une *sortie de VM*. Le matériel fait le travail, et l'invité n'a pas besoin d'être modifié.

Toutes les plateformes actuelles reposent sur cette troisième solution. C'est pourquoi une VM refuse de démarrer quand la virtualisation est désactivée dans l'UEFI.

La paravirtualisation n'a pas disparu pour autant. Elle a trouvé sa place pour les *périphériques*. Simuler une vraie carte réseau, avec tous ses défauts, est lent. On installe donc dans l'invité un pilote qui sait qu'il se trouve dans une VM et dialogue directement avec l'hyperviseur. Ce sont les pilotes **VirtIO** sous KVM, ou les **VMware Tools**. Une VM lente dont on a oublié les pilotes est un grand classique du dépannage.

## 2.3 Type 1 et type 2

Un hyperviseur de **type 1** s'installe directement sur le matériel. Il *est* le système de la machine. VMware ESXi, Microsoft Hyper-V, Xen et KVM appartiennent à cette famille. On les trouve en production.

Un hyperviseur de **type 2** est une application ordinaire, installée sur Windows, macOS ou Linux. VirtualBox et VMware Workstation en sont les exemples connus. On les utilise sur un poste de travail, pour un laboratoire ou pour tester un logiciel.

La frontière n'est pas toujours nette. Hyper-V semble s'installer *dans* Windows Server ; en réalité, il se glisse dessous, et le Windows visible devient une machine privilégiée appelée *partition parente*. KVM est un module du noyau Linux : il transforme Linux entier en hyperviseur. Ce n'est pas un défaut, mais cela explique une question de sécurité : la surface à protéger comprend alors tout le système hôte.

```mermaid
flowchart TB
  subgraph T1["Type 1 : production"]
    direction TB
    a1["Invités"] --> a2["Hyperviseur"] --> a3["Matériel"]
  end
  subgraph T2["Type 2 : poste de travail"]
    direction TB
    b1["Invités"] --> b2["VirtualBox, Workstation"] --> b3["Windows, macOS, Linux"] --> b4["Matériel"]
  end
```


![Fenêtre de VirtualBox listant des machines virtuelles, dont une en marche](../../../../assets/virtualisation-conteneurs-et-automatisation-vbox.webp)

*VirtualBox, un hyperviseur de type 2. À gauche, les machines virtuelles ; à droite, l'une d'elles en marche dans une simple fenêtre. Image : Paowee, logiciels d'Oracle et de Canonical, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:VirtualBox_7.1.4.png), licence GPL.*

## 2.4 Le plan de gestion

Un hyperviseur seul se pilote mal au-delà de deux ou trois hôtes. On ajoute donc un **serveur de gestion**, qui les connaît tous et offre une console unique : *vCenter* chez VMware, *System Center* ou *Windows Admin Center* chez Microsoft. Proxmox a fait un autre choix : chaque hôte du cluster offre la console de l'ensemble.

Retenez l'existence de ce plan de gestion. Il sait créer, déplacer, ouvrir la console, copier et supprimer n'importe quelle machine. Du point de vue d'un attaquant, c'est l'endroit le plus intéressant du système d'information, à égalité avec l'annuaire.

## 2.5 La virtualisation imbriquée

On peut faire tourner un hyperviseur *dans* une machine virtuelle. C'est la **virtualisation imbriquée**. Elle est lente et rarement utile en production, mais précieuse pour apprendre : le laboratoire de l'annexe A en dépend. Windows l'emploie aussi pour certaines fonctions de sécurité. *Credential Guard*, par exemple, isole les secrets d'authentification dans une petite zone protégée par l'hyperviseur.

> **À retenir.** Le processeur offre aux invités un monde à part et rend la main à l'hyperviseur dès qu'une opération est sensible. L'isolement repose donc sur le matériel, sur l'hyperviseur, et sur l'absence d'erreur dans les deux.
