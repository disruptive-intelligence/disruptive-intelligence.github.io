---
title: Chapitre 6 — MITRE ATT&CK pour le SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie II — Détection : l''art de voir les menaces'
  - index.md
---

## 6.1 ATT&CK comme ossature de la détection

MITRE ATT&CK n'est pas seulement un référentiel pour les rapports CTI — c'est l'ossature opérationnelle de la détection. Chaque règle de détection du SIEM doit être mappée à une ou plusieurs techniques ATT&CK (via les tags Sigma). Cette discipline permet de mesurer la couverture (quelles techniques sont détectées, lesquelles ne le sont pas) et de prioriser le développement.

En pratique, il rend trois services. Il permet de **nommer** une alerte de la même façon pour tout le monde, du prestataire à l'équipe interne. Il permet de **mesurer** ce que l'on sait détecter, et ce que l'on ne voit pas. Et il permet de **prioriser** les prochaines règles à écrire.

La version 20, en vigueur depuis octobre 2026, compte 15 tactiques et 227 techniques[^s6-v20]. Personne ne les couvre toutes.

**Un changement à connaître.** Depuis avril 2026, la tactique *Defense Evasion* n'existe plus. Elle est coupée en deux[^s6-v19] :

| Nouvelle tactique | Sens | Exemple |
|---|---|---|
| **Stealth** (TA0005) | Se cacher | `T1218`, `T1055` |
| **Defense Impairment** (TA0112) | Abîmer les défenses | `T1685`, désactiver un outil de sécurité |

L'effacement des journaux Windows est ainsi passé de `T1070.001` à `T1685.005`. Les rapports et les règles plus anciens utilisent encore l'ancien code.

Ce n'est pas un détail de spécialiste. Une recherche sur l'ancien code ne ramène plus les règles récentes, et un tableau de couverture construit avant ce changement affiche des cases vides là où des règles existent.

## 6.2 Les techniques prioritaires pour tout SOC

Toutes les techniques ne se valent pas. Les techniques suivantes doivent être couvertes en priorité car elles reviennent dans la plupart des intrusions, et des journaux courants suffisent à les voir.

| Tactique | Techniques | Source principale |
|---|---|---|
| **Accès initial** | `T1566` hameçonnage, `T1190` faille exposée, `T1078` compte valide | Messagerie, WAF, connexions |
| **Exécution** | `T1059.001` PowerShell, `T1059.003` cmd, `T1204` action de l'utilisateur, `T1047` WMI | Sysmon 1, 4688, 4104 |
| **Persistance** | `T1053.005` tâche planifiée, `T1543.003` service, `T1547.001` clés Run | 4698, 7045, Sysmon 13 |
| **Accès aux identifiants** | `T1003` extraction, `T1558.003` Kerberoasting, `T1110` force brute | Sysmon 10, 4769, 4625 |
| **Discrétion** | `T1218` outil Windows détourné, `T1055` injection | Sysmon 1 et 8, EDR |
| **Atteinte aux défenses** | `T1685` outil désactivé, `T1685.005` journaux effacés | EDR, 1102 |
| **Mouvement latéral** | `T1021.001` RDP, `T1021.002` partages d'administration | 4624, 7045, 5140 |
| **Commande et contrôle** | `T1071.001` web, `T1105` dépôt d'outil, `T1219` accès à distance | Proxy, DNS, Sysmon 3 |
| **Exfiltration** | `T1041` par le C2, `T1567` par un service web | Proxy, pare-feu |
| **Impact** | `T1486` chiffrement, `T1490` sauvegardes supprimées | EDR, Sysmon 1 |

Le tableau se lit dans les deux sens. De gauche à droite, il dit où chercher une technique. De droite à gauche, il montre ce que l'on perd quand une source manque : sans Sysmon ni ligne de commande, l'exécution, la persistance par le registre et une grande partie de l'impact disparaissent d'un coup.

## 6.3 Le gap analysis en pratique

Le gap analysis croise deux informations : les TTP des acteurs qui menacent l'organisation (fournies par la CTI) et la couverture de détection actuelle du SOC (quelles techniques sont couvertes par des règles). L'outil est **ATT&CK Navigator** : on colore la matrice en vert (technique couverte par au moins une règle testée), orange (technique partiellement couverte — la règle existe mais n'a pas été testée ou a un taux de FP élevé), et rouge (technique non couverte). Le résultat est un plan de développement priorisé : les techniques rouges utilisées par les acteurs pertinents sont les premières à couvrir.

Concrètement, le travail tient en une demi-journée si l'on accepte de ne pas tout traiter :

1. Prendre 20 à 30 techniques utiles, pas les 227.
2. Pour chacune, répondre à trois questions : ai-je le journal ? ai-je une règle ? l'ai-je **testée** ?
3. Colorer la matrice dans **ATT&CK Navigator** :
    - vert : règle testée ;
    - orange : règle présente, jamais testée ou trop bruyante ;
    - rouge : rien.
4. Commencer par les cases rouges que les attaquants utilisent vraiment.

![Matrice de dix-huit techniques classées en règle testée, règle non testée et aucune règle](../../../../assets/analyste-soc-couverture-attack.webp)

*Une analyse d'écart tient sur une page. Figure du cours, exemple fictif.*

**Piège** : une case verte ne veut pas dire « nous détectons cette technique ». Elle veut dire « nous détectons **au moins une façon** de la faire ».

Une règle sur le vidage de LSASS par un outil connu, par exemple, ne dit rien des dix autres façons d'obtenir les mêmes secrets.

[^s6-v20]: MITRE, [Updates — October 2026](https://attack.mitre.org/resources/updates/updates-october-2026/).
[^s6-v19]: MITRE, [Updates — April 2026](https://attack.mitre.org/resources/updates/updates-april-2026/).

---
