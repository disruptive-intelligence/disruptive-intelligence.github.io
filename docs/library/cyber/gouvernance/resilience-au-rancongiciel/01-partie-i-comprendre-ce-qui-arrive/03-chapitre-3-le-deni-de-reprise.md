---
title: Chapitre 3 — Le déni de reprise
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie I — Comprendre ce qui arrive
  - index.md
---

Pendant des années, la défense tenait en une phrase : ayez des sauvegardes. Les groupes criminels l'ont entendue aussi. Leur modèle économique repose sur l'absence d'alternative, et chaque victime qui restaure est une vente perdue. Ils se sont donc attaqués à l'alternative.

## 3.1 Une évolution logique

Mandiant a donné un nom au phénomène dans son rapport 2026 : *recovery denial*, le **déni de reprise**. Les groupes les plus actifs, notamment ceux qui utilisent Akira et Qilin, visent de façon systématique trois couches : les services d'identité, la gestion de la virtualisation et l'infrastructure de sauvegarde.[^mtrends3]

Le choix de ces trois couches n'a rien d'arbitraire. Ce sont les seules dont toutes les autres dépendent. Un serveur de paie chiffré se remplace. Sans hyperviseur, il n'a nulle part où tourner. Sans sauvegarde, il n'a rien à contenir. Sans annuaire, personne ne peut s'y connecter.

```mermaid
flowchart TB
    subgraph M["Ce que l'entreprise voit"]
        P["Paie"]
        C["Commandes"]
        F["Fichiers"]
        U["Usine"]
    end
    subgraph S["Ce que l'attaquant vise"]
        I["Identité<br/>annuaire, comptes"]
        H["Hyperviseurs<br/>console, hôtes, stockage"]
        B["Sauvegardes<br/>console, dépôts, clés"]
    end
    P --> I & H
    C --> I & H
    F --> I & H
    U --> I & H
    H --> B
    I --> B
```


## 3.2 La part croissante de la virtualisation

En 2025, l'infrastructure de virtualisation est visée dans 43 % des rançongiciels étudiés par Mandiant, contre 29 % en 2024.[^gtig3] VMware ESXi reste la première cible parce qu'il est le plus répandu. Akira a aussi chiffré des disques de machines virtuelles sous Nutanix AHV en juin 2025, après Hyper-V et ESXi.[^akira3] Changer de marque d'hyperviseur ne met donc pas à l'abri.

Des équipes ont commencé à automatiser l'opération. Dans un cas décrit par la même étude, un unique script se connecte à la console vCenter, change les mots de passe des hôtes, active leur accès distant, copie le programme, supprime les sauvegardes, éteint les machines virtuelles et lance le chiffrement.

## 3.3 L'inventivité dans le sabotage

Les sauvegardes se détruisent de bien des façons, et l'étude en donne un éventail instructif. Certains effacent les travaux depuis la console. D'autres suppriment les volumes. Un groupe est passé par la carte de gestion matérielle des serveurs, celle qui permet de les démarrer à distance même éteints. Il a monté une image Linux sur neuf nœuds d'un système de sauvegarde, les a redémarrés sur cette image et a écrasé le système en place.[^gtig3] Les données de sauvegarde étaient protégées contre l'effacement *par le logiciel*. Le logiciel n'existait plus.

Cette histoire contient une leçon que l'on retrouvera au chapitre 16. Une protection ne vaut que face à ce qui se trouve en dessous d'elle : l'immuabilité promise par une application s'arrête là où commence l'accès à la machine qui l'exécute.

## 3.4 Ce que cela change

La sauvegarde n'est plus le filet que l'on tend sous l'acrobate. Elle est devenue une cible de premier rang, qui se défend comme le contrôleur de domaine : avec ses propres comptes, son propre réseau, ses propres alertes. Le guide de l'ANSSI sur la sauvegarde le dit sans détour : l'opérateur de sauvegarde est un administrateur à hauts privilèges.[^bp100]

La question à poser à son organisation n'est donc pas « avons-nous des sauvegardes ? ». Elle se formule ainsi : **une personne qui posséderait aujourd'hui le compte d'administration du domaine pourrait-elle détruire notre dernière copie ?** Tant que la réponse est oui, la reprise dépend du bon vouloir de l'attaquant.

[^mtrends3]: Mandiant, [*M-Trends 2026*](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), mars 2026.
[^gtig3]: Google Threat Intelligence Group, [étude citée au chapitre 1](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape).
[^akira3]: CISA et partenaires, [avis AA24-109A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a).
[^bp100]: ANSSI, [*Sauvegarde des systèmes d'information : les fondamentaux*](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), ANSSI-BP-100, version 1.1, 27 novembre 2025.

---
