---
title: 'Chapitre 30 — Cas complet : audit d''infrastructure et plan de hardening'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VII — Opérations, monitoring et cas de synthèse
  - index.md
---

Synthèse du fil rouge BACKBONE — l'audit complet de CargoPlex avec les livrables concrets d'un audit professionnel.

**Phase 1 — Cartographie :** inventaire des assets (187 serveurs dont 23 physiques et 164 VMs, 1 800 postes, 47 services exposés sur Internet, 3 SaaS non référencés), cartographie réseau (schéma annoté — flat network, pas de DMZ, vCenter et iLO accessibles depuis le LAN), inventaire des versions (8 serveurs Windows 2012 R2, 5 Ubuntu 18.04, ESXi 6.7 sur 3 hôtes), et cartographie des flux (API transporteurs en HTTP, FTP actif, LDAP anonymous bind).

**Phase 2 — Évaluation :** scan de vulnérabilités Nessus authentifié (347 vulnérabilités — 23 critiques, 67 élevées, 124 moyennes, 133 faibles — les critiques sont concentrées sur les serveurs legacy et le vCenter), audit de configuration CIS Benchmarks (score moyen 38 % — les écarts majeurs : SMBv1 actif, LLMNR actif, NTP désynchronisé, mots de passe triviaux sur iLO et vCenter, pas de Sysmon, pas d'audit policy avancée), et pentest interne (mouvement latéral de l'accueil au DC en 4 heures : scan réseau → découverte du mot de passe commun des iLO → accès console serveur → credentials en mémoire → pass-the-hash → Domain Admin).

**Phase 3 — Matrice des écarts et priorisation :** matrice domaine × contrôle × état actuel × état cible × écart × priorité × effort × responsable.

**Phase 4 — Plan de hardening :**

**Quick wins 30 jours (P0)** : changer le mot de passe vCenter et tous les iLO/iDRAC (J1), déployer MFA sur tous les accès admin — VPN, RDP, vCenter, Azure (J7), désactiver SMBv1 et LLMNR/NBT-NS (J3), corriger les 23 vulnérabilités critiques (J14), synchroniser NTP sur une source unique (J2), sauvegardes hors domaine + test de restauration immédiat (J14), et désactiver LDAP anonymous bind (J3).

**Chantiers 3 mois (P1)** : segmentation réseau — créer les VLANs (admin, serveurs, utilisateurs, OT, guest) et les règles de filtrage inter-zones. Déployer le bastion Teleport (administration uniquement via le bastion). Créer le réseau de management dédié (vCenter, iLO, switches, firewalls — accessible uniquement depuis le bastion). Configurer DKIM + DMARC. Migrer l'API transporteurs en HTTPS + authentification individuelle par transporteur. Authentifier Redis. Sécuriser le pipeline GitLab CI (secrets dans le vault, pas en clair). Déployer Sysmon sur tous les serveurs Windows.

**Chantiers 6 mois (P2)** : migration des serveurs Windows Server 2012 R2 et Ubuntu 18.04. Hardening AD (tiering model, LAPS, Credential Guard, désactivation NTLM progressive). Déployer 802.1X sur les ports réseau des entrepôts. CSPM Azure (Defender for Cloud). Sauvegardes immuables (WORM). Renouvellement de l'AC interne et correction des templates AD CS vulnérables. Durcissement d'AD Connect (Tier 0, EDR, monitoring).

**Risques résiduels acceptés** : 2 serveurs Windows 2012 R2 supportant le WMS ne peuvent pas être migrés avant 12 mois (dépendance éditeur) — compensatoire : segmentation dédiée + monitoring renforcé + pas d'accès Internet. 1 protocole FTP maintenu temporairement pour 3 transporteurs qui ne supportent pas SFTP — compensatoire : VLAN isolé + logging complet + migration planifiée à 6 mois.

## Présenter l'audit à ceux qui décident

Lucas a 347 vulnérabilités et un score de 38 %. Devant la direction, ces chiffres ne veulent rien dire. Il commence donc par raconter les quatre heures du test d'intrusion : une prise réseau à l'accueil, un mot de passe trivial sur une interface oubliée, puis le contrôle complet du système. Il ajoute une seule phrase : dans cette situation, les entrepôts s'arrêtent, et la sauvegarde s'arrête avec eux.

Il présente ensuite trois décisions, avec leur coût et ce qu'elles changent. Séparer l'administration coupe le chemin utilisé pendant le test. Mettre les sauvegardes à l'abri permet de repartir. Remplacer les vieux serveurs évite que le problème revienne. La direction n'a pas besoin de connaître SMBv1. Elle a besoin de comprendre ce qu'elle achète, ce qu'elle reporte, et ce qui peut arriver entre-temps.

## Pourquoi cet ordre

Le plan ne suit pas la note de gravité. Le changement des mots de passe des interfaces d'administration vient le premier jour parce qu'il coûte une heure et casse le chemin exact du test. Le test de restauration arrive très tôt, avant les grands travaux, car toute modification importante demande de pouvoir revenir en arrière. La segmentation prend trois mois parce qu'il faut observer les flux avant de les couper.

Certains éléments peuvent aussi être avancés s'ils sont peu coûteux. Rendre une copie de sauvegarde impossible à effacer est prévu à six mois dans sa version complète, mais une première copie, dans un stockage séparé avec un verrou de conservation, peut exister dès la deuxième semaine. Un bon plan livre une protection imparfaite rapidement, puis l'améliore.

## Vérifier que le chemin est coupé

Trois mois plus tard, Lucas ne demande pas si les tâches sont terminées. Il refait le test depuis la même prise de l'accueil. L'interface d'administration n'est plus joignable, et l'essai apparaît dans les journaux en moins d'une minute. Il cherche alors un autre chemin, et en trouve un, plus long, par un compte de service trop puissant. Ce n'est pas un échec. L'attaquant doit maintenant faire plus de bruit, pendant plus de temps, et le plan suivant est déjà écrit.

---
