---
title: Chapitre 2 — Architecture réseau d'entreprise
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie I — Réseau, protocoles et services fondamentaux
  - index.md
---

## 2.1 Les zones réseau

L'architecture réseau d'entreprise est structurée en zones de confiance décroissante. La **DMZ** (Demilitarized Zone) est la zone tampon entre Internet et le réseau interne — elle héberge les services exposés (reverse proxy, bastion, VPN gateway, serveurs web publics). Le **LAN** (Local Area Network) héberge les serveurs applicatifs, les bases de données, l'Active Directory, le SIEM — jamais exposés directement à Internet. La **zone d'administration** est un réseau isolé réservé aux outils d'administration (bastion, supervision, SIEM). La **zone OT/IoT** héberge les systèmes industriels (automates, SCADA) — si elle existe, elle doit être physiquement ou logiquement séparée du LAN IT.

## 2.2 Les équipements réseau

Le **switch** connecte les machines dans un même réseau (couche 2) — pertinence sécurité : VLANs, port security, 802.1X. Le **routeur** connecte des réseaux différents (couche 3) — ACLs, filtrage inter-zones. Le **firewall** filtre le trafic selon des règles — point central de sécurité réseau. Le **load balancer** répartit la charge entre serveurs — TLS termination, health checks. Le **reverse proxy** est l'intermédiaire entre clients et serveurs — cache les serveurs internes. Le **WAF** filtre les requêtes HTTP malveillantes. L'**IDS/IPS** détecte et bloque les intrusions.

## 2.3 Le management plane — le réseau d'administration

*Le management plane est la couche d'administration de l'infrastructure — souvent oubliée, toujours critique.*

Chaque équipement d'infrastructure (serveurs physiques, switches, firewalls, hyperviseurs, contrôleurs de stockage) possède une interface d'administration qui fonctionne indépendamment du système d'exploitation principal. Les **iLO** (HP), **iDRAC** (Dell), et **IPMI** (standard générique) sont des contrôleurs d'administration embarqués sur les serveurs physiques — ils permettent d'allumer/éteindre le serveur, d'accéder à la console, de monter des ISO, et de modifier la configuration matérielle, même si l'OS est éteint ou crashé. Les interfaces web d'administration des switches, firewalls et hyperviseurs (vCenter) offrent un contrôle total sur l'équipement.

Le risque est majeur : si ces interfaces sont accessibles depuis le réseau utilisateur (ce qui est le cas dans beaucoup d'organisations), un attaquant qui compromet un poste utilisateur peut accéder à l'administration de toute l'infrastructure physique. Les générations anciennes d'iDRAC étaient livrées avec un mot de passe identique pour toutes les machines. Les modèles récents d'iLO et d'iDRAC reçoivent en général un mot de passe propre à chaque serveur, imprimé sur une étiquette. Le problème n'a pas disparu pour autant : beaucoup d'équipes le remplacent, à la mise en service, par un mot de passe simple et commun à tout le parc. Les CVE sur ces interfaces sont régulièrement exploitées.

La solution : un **réseau de management dédié** (management VLAN ou réseau physiquement séparé), accessible uniquement depuis le bastion d'administration. Les interfaces iLO/iDRAC/IPMI, les consoles vCenter, les interfaces d'administration des switches et firewalls ne doivent JAMAIS être accessibles depuis le réseau utilisateur.

## 2.4 L'architecture type

Le schéma type : Internet → firewall externe (+ WAF) → DMZ (reverse proxy, bastion, VPN gateway) → firewall interne → LAN (serveurs applicatifs, bases de données, AD, SIEM, mail) → postes de travail. Le réseau de management est parallèle au LAN, accessible uniquement via le bastion.

NAT (Network Address Translation) traduit les adresses IP privées en publiques — permet à plusieurs machines de partager une seule IP publique. VPN (tunnel chiffré — IPSec pour le site-to-site, OpenVPN/WireGuard pour le remote access). Proxy forward (intermédiaire pour les requêtes sortantes — filtrage URL, logging, cache).

![Baie de brassage : des panneaux de prises et des commutateurs reliés par de nombreux câbles](../../../../assets/infrastructure-it-baie-brassage.webp)

*Une baie de brassage : les câbles relient les prises des bureaux aux ports des commutateurs. Image : Dsimic, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:19-inch_rackmount_Ethernet_switches_and_patch_panels.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## Dessiner le réseau à partir des flux, pas des machines

Beaucoup de schémas montrent des boîtes et des traits, sans dire qui a besoin de parler à qui. Or c'est cette seconde information qui permet de protéger quelque chose. Prenez le logiciel de gestion d'entrepôt : il parle à sa base de données, à l'ERP, aux automates et aux terminaux des caristes. Il n'a aucune raison de parler au serveur de messagerie ni aux postes de la comptabilité. Une fois ces quatre flux écrits, la règle de filtrage est presque rédigée.

L'exercice se fait mieux à deux, avec une personne du réseau et une personne du métier. La première sait ce qui circule, la seconde sait pourquoi. Les désaccords sont précieux : un flux que personne ne sait expliquer est soit un oubli dans la documentation, soit un ancien accès à fermer, soit le début d'un incident.

## Ce que le NAT protège, et ce qu'il ne protège pas

On entend souvent que les machines internes sont protégées parce qu'elles ont des adresses privées. Le NAT rend en effet difficile une connexion directe depuis Internet vers un poste. Mais il a été conçu pour économiser des adresses, pas pour filtrer. Il ne gêne pas un programme malveillant qui appelle lui-même son serveur depuis l'intérieur, ce que font presque tous les logiciels d'attaque actuels.

IPv6 rend cette confusion dangereuse. Chaque machine peut y porter une adresse joignable depuis l'extérieur, et le filtrage redevient entièrement le travail du pare-feu. Beaucoup d'entreprises pensent ne pas utiliser IPv6 alors que Windows l'active par défaut et que des machines l'emploient déjà entre elles sur le réseau local. Un protocole présent mais ignoré n'est ni filtré ni surveillé. Il faut donc le gérer pour de bon, ou le bloquer en connaissance de cause.

## 2.5 Fil rouge — BACKBONE : le réseau CargoPlex

> **🔧 BACKBONE — Épisode 2**
>
> Lucas dessine le schéma réseau de CargoPlex : un seul firewall Fortinet entre Internet et le LAN, pas de DMZ formalisée, flat network — tous les VLANs communiquent entre eux sans restriction. Le vCenter est accessible depuis les postes utilisateurs. Les interfaces iLO des 12 serveurs physiques sont sur le même réseau avec le même compte admin/admin, choisi par le prestataire lors de l'installation. Le NAS de sauvegarde est dans le même VLAN que les postes. En cas de compromission d'un poste utilisateur, l'attaquant peut atteindre directement l'administration de l'infrastructure physique, le vCenter, les sauvegardes, et l'AD.

---
