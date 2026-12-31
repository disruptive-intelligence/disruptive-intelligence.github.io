---
title: Chapitre 8 — Virtualisation
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie II — Systèmes, virtualisation et hardening
  - index.md
---

hyperviseurs, réseaux virtuels et sécurité

*La couche de virtualisation porte la quasi-totalité de l'infrastructure de beaucoup d'entreprises — si l'hyperviseur est compromis, tout le SI tombe.*

## 8.1 Les hyperviseurs

Les hyperviseurs **Type 1** (bare-metal — directement sur le hardware) : **VMware ESXi** (le plus répandu en entreprise, géré par vCenter Server), **Microsoft Hyper-V** (intégré à Windows Server, géré par SCVMM ou Windows Admin Center), **Proxmox VE** (open source, KVM + LXC, interface web), **KVM** (Kernel-based Virtual Machine — hyperviseur Linux natif, base de Proxmox et d'OpenStack). Les hyperviseurs **Type 2** (sur un OS hôte) : VirtualBox, VMware Workstation — pour le lab et le développement, pas pour la production. L'isolation entre VMs est matérielle (via le processeur — Intel VT-x/AMD-V) — plus solide qu'un container mais plus lourde en ressources.

## 8.2 L'architecture vSphere

**ESXi** est l'hyperviseur installé sur chaque serveur physique — il gère les VMs locales. **vCenter Server** est la console d'administration centralisée qui gère tous les ESXi d'un cluster — c'est le single point of control… et de compromission. Depuis vCenter, un administrateur peut créer, supprimer, migrer, snapshotter n'importe quelle VM. Si vCenter est compromis, l'attaquant contrôle l'ensemble du SI virtualisé.

## 8.3 Les réseaux virtuels

Les **vSwitches** (switches virtuels dans l'hyperviseur) connectent les VMs entre elles et avec le réseau physique. Les **port groups** définissent les VLANs virtuels. La segmentation réseau commence à l'hyperviseur : si les vSwitches sont mal configurés, des VMs de zones de sécurité différentes (DMZ et LAN, par exemple) peuvent communiquer directement via le vSwitch sans passer par le firewall. Les **distributed vSwitches** (vDS) étendent la configuration réseau sur tout le cluster vSphere.

## 8.4 Les fonctionnalités et leurs risques

Les **snapshots** capturent l'état d'une VM à un instant T : ses disques et, si on le demande, sa mémoire vive. Pratiques pour revenir en arrière après un correctif raté, ils deviennent sensibles dès qu'ils contiennent la mémoire, où se trouvent parfois des tickets Kerberos, des jetons ou des mots de passe. Les snapshots « oubliés » grossissent jusqu'à saturer le datastore — et chaque snapshot est une copie analysable par un attaquant. Les **templates** permettent le déploiement rapide de VMs pré-configurées — le risque : le template contient un compte admin local avec un mot de passe par défaut que personne ne change après clonage, ou des clés SSH pré-générées identiques sur toutes les VMs clonées. Les **datastores** sont les volumes de stockage partagés qui contiennent les fichiers des VMs (VMDK = disques virtuels, VMX = configuration). Si un attaquant accède au datastore, il peut copier, monter, et analyser n'importe quel disque virtuel.

## 8.5 Les risques majeurs

Le **vCenter exposé** avec un mot de passe faible est le scénario le plus critique : l'attaquant obtient le contrôle total de toute l'infrastructure virtualisée. vCenter n'a pas de mot de passe par défaut, puisqu'il est choisi pendant l'installation. C'est justement là que naît le problème : l'installateur tape souvent un exemple vu dans un tutoriel, et personne n'y revient. Les CVE vCenter sont régulièrement exploitées (CVE-2021-21985, CVE-2023-34048 — exploitées par des APT et des groupes ransomware). Le **mot de passe root d'ESXi** est souvent identique sur tous les hôtes, ce qui transforme la perte d'un seul en perte de tous. Le **VM escape** (sortir de la VM vers l'hyperviseur) est rare mais critique. Il a longtemps semblé théorique ; trois failles corrigées par Broadcom en mars 2025 ont montré le contraire, et l'agence américaine CISA signale depuis février 2026 que l'une d'elles, CVE-2025-22225, sert dans des campagnes de rançongiciel.[^esxi] L'**administration centralisée compromise** crée un effet domino : vCenter compromis = accès à toutes les VMs = l'équivalent d'un Domain Admin mais pour l'infrastructure physique. Et les **groupes ransomware ciblent désormais directement ESXi** (variantes Linux de LockBit, BlackBasta, Royal qui chiffrent les VMDK sur les datastores — plus rapide et plus dévastateur que de chiffrer chaque VM individuellement).

## 8.6 Le hardening de la virtualisation

Mot de passe robuste et unique sur chaque ESXi et sur vCenter. MFA sur l'accès vCenter. Patching de l'hyperviseur en priorité (les CVE ESXi/vCenter sont exploitées dans les jours suivant la publication). Réseau de management dédié (vCenter et les interfaces ESXi accessibles uniquement depuis le réseau d'administration via le bastion — jamais depuis le réseau utilisateur). Désactivation des services inutiles sur ESXi (SSH désactivé sauf maintenance, shell interactif désactivé). Logging vers le SIEM (vCenter génère des logs d'audit — connexions, opérations sur les VMs, modifications de configuration). Nettoyage des snapshots (pas de snapshot de plus de 72h en production sauf justification documentée).

## Pourquoi les rançongiciels visent l'hyperviseur

Chiffrer deux cents serveurs un par un demande du temps, et chacun possède son outil de protection. L'hyperviseur, lui, voit les disques de toutes les machines sous forme de quelques gros fichiers. Un attaquant qui le contrôle éteint les machines, chiffre ces fichiers, et tout s'arrête d'un coup. Les outils de détection installés dans les machines virtuelles ne voient rien : de leur point de vue, le serveur s'est simplement éteint.

![Châssis de serveurs lames installé dans une baie](../../../../assets/infrastructure-it-lames.webp)

*Un châssis de serveurs lames. Chaque lame est un hôte ; réunies, elles forment souvent un seul cluster de virtualisation. Image : Seeweb, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HP_BladeSystem_c7000_Enclosure.jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

Le plus frappant est que ce scénario se passe souvent de toute faille. Dans beaucoup d'entreprises, les hyperviseurs sont rattachés à l'annuaire Active Directory et un groupe nommé « administrateurs ESXi » donne tous les droits. Celui qui contrôle le domaine s'ajoute au groupe et se connecte normalement. Séparer l'administration de la virtualisation du domaine bureautique casse donc le chemin le plus court entre un poste piégé et l'arrêt complet.

## Des indices visibles avant le chiffrement

L'attaque laisse pourtant des signes. SSH, normalement éteint, est activé sur plusieurs hôtes. Quelqu'un se connecte à vCenter depuis une adresse inhabituelle, change le mot de passe root, supprime des snapshots ou arrête une série de machines sans intervention prévue. Chacun de ces gestes est ordinaire pour un administrateur. Leur suite, un dimanche à trois heures du matin, ne l'est pas.

Encore faut-il recevoir ces journaux. Ceux d'un hyperviseur sont limités et peuvent disparaître au redémarrage selon la configuration. Les envoyer en continu vers un serveur extérieur prend quelques minutes à régler. Dans le cas du chapitre 31, c'est précisément ce qui manque.

## Le changement de licence n'est pas un détail technique

Depuis le rachat de VMware par Broadcom, à la fin de 2023, les conditions commerciales ont changé et beaucoup d'entreprises étudient d'autres solutions, comme Hyper-V, Proxmox VE ou Nutanix. Migrer n'est pas seulement convertir des disques. Il faut revoir les sauvegardes, la supervision, le réseau virtuel, les habitudes de l'équipe et les procédures de secours.

Le piège est de rester entre deux mondes, avec une ancienne plateforme que l'on ne corrige plus parce qu'on va la quitter, et une nouvelle que l'on ne maîtrise pas encore. Pendant la transition, l'ancienne garde le même niveau de soin jusqu'à l'arrêt de sa dernière machine.

> **🔧 BACKBONE — Épisode 4**
>
> Lucas accède au vCenter de CargoPlex avec le mot de passe que l'installateur avait recopié d'un tutoriel et que personne n'a changé. Il constate : 12 snapshots « temporaires » dont le plus ancien date de 14 mois (2,1 To de stockage gaspillé), le réseau de management n'existe pas (vCenter accessible depuis les postes utilisateurs), 3 VMs de production sont encore sur ESXi 6.7 (fin de support), et aucun log vCenter n'est envoyé au SIEM. Il ajoute le hardening vSphere aux quick wins P0.

[^esxi]: Help Net Security, [la CISA confirme l'exploitation de CVE-2025-22225 par des groupes de rançongiciel](https://www.helpnetsecurity.com/2026/02/05/cisa-cve-2025-22225-ransomware-exploitation/), 5 février 2026.

---
