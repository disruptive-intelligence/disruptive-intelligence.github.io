---
title: Chapitre 12 — Hyper-V, Proxmox, Nutanix et les autres
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie III — Protéger les hyperviseurs
  - index.md
---

Les principes précédents ne dépendent pas de la marque. Leur traduction, si.

## 12.1 Hyper-V

Un hôte Hyper-V est une machine Windows. Il hérite donc de tout ce qui menace Windows : les comptes du domaine, le Bureau à distance, les stratégies de groupe. Dans beaucoup de petites structures, il est membre du même domaine que les serveurs qu'il héberge, et l'on y ouvre une session avec le compte d'administration générale pour « vérifier un truc ».

La mesure la plus rentable consiste à le sortir du domaine de production. Les hôtes forment un groupe de travail, ou rejoignent un petit annuaire dédié à l'administration. On installe l'édition sans interface graphique, on ferme le Bureau à distance, et l'on administre avec l'accès PowerShell distant depuis un poste réservé. Les clichés de production et les fichiers `.vhdx` se protègent par des droits sur le stockage, que les comptes de l'hôte ne peuvent pas contourner s'ils n'y ont pas accès.

Un avantage compense ces faiblesses : l'hôte accepte un agent de détection. Ce serait une erreur de s'en priver.

## 12.2 Proxmox et KVM

L'hôte est un Linux complet, avec un interpréteur, un serveur web d'administration et souvent un unique compte `root` partagé. Trois gestes changent la donne : créer des comptes nominatifs avec un second facteur, que l'interface propose en standard, restreindre l'interface web et SSH au réseau d'administration, et appliquer les mises à jour comme sur n'importe quel serveur.

Proxmox a son propre serveur de sauvegarde. On l'installe sur une machine **séparée**, avec un compte qui a le droit d'ajouter des sauvegardes sans pouvoir en effacer. La tentation de le faire tourner comme une machine virtuelle dans la même grappe est forte. Elle annule tout.

## 12.3 Nutanix et les infrastructures convergées

Calcul, stockage et parfois sauvegarde se trouvent dans les mêmes boîtiers. La simplicité d'exploitation est réelle, et la concentration du risque aussi. Une seule console, Prism, donne accès à l'ensemble. Mandiant a vu un attaquant l'utiliser avec un compte volé pour se déplacer de système en système.[^gtig12] On y applique la même règle : fédération avec second facteur, réseau d'administration, et surtout une copie des sauvegardes **hors** du système convergé.

## 12.4 Le cloud public

Chez un hébergeur, l'hyperviseur disparaît de votre vue et la responsabilité avec lui. Le problème se déplace d'un étage. La console du fournisseur devient l'équivalent de vCenter : celui qui la contrôle peut effacer les machines, leurs disques et leurs instantanés en quelques appels. Les parades portent d'autres noms, comptes séparés pour les sauvegardes et verrous de suppression, mais le raisonnement est identique.

| | Console à protéger | Premier geste | Piège courant |
|---|---|---|---|
| **VMware** | vCenter | Détacher les hôtes du domaine | Groupe « ESX Admins » |
| **Hyper-V** | L'hôte Windows lui-même | Le sortir du domaine de production | Session ouverte avec le compte du domaine |
| **Proxmox** | Interface web | Comptes nominatifs, second facteur | Sauvegarde dans la même grappe |
| **Nutanix** | Prism | Fédération et réseau dédié | Sauvegarde sur le même système |
| **Cloud** | Console et clés d'API | Compte de sauvegarde séparé | Instantanés dans le compte attaqué |

[^gtig12]: Google Threat Intelligence Group, [étude citée au chapitre 1](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape).

---
