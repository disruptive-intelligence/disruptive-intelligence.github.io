---
title: 'Chapitre 8 — Préparation technique : outillage et télémétrie'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 8.1 Les outils qui doivent être en place AVANT l'incident

- **EDR** : sur tous les postes et serveurs. Chaque machine oubliée est une cachette. C'est à la fois le premier témoin et le premier moyen d'isoler.
- **SIEM ou puits de journaux** : une copie centralisée, hors de portée d'un administrateur de domaine compromis.
- **NDR ou sonde réseau** : utile là où l'EDR ne va pas (équipements, vieux serveurs, industriel).
- **Trousse de collecte** : prête, testée, sur support physique (chapitre 43).

**Les sources à collecter en priorité :**

| Source | Ce qu'elle permet de retrouver |
|---|---|
| Journaux Windows Security, System, PowerShell, tâches planifiées, bureau à distance | Connexions, services, scripts, mouvements |
| Sysmon, s'il est déployé | Processus avec hash et ligne de commande |
| Contrôleurs de domaine | Kerberos, réplication, groupes, stratégies |
| VPN et équipements de bordure | L'entrée |
| Proxy, DNS, pare-feu | Serveur de commande, exfiltration |
| Entra ID et Microsoft 365 | Connexions cloud, règles de messagerie, applications |
| Hyperviseurs et sauvegardes | Suppressions, exports, connexions d'administration |
| Consoles EDR, antivirus, télédéploiement | Exclusions ajoutées, déploiements malveillants |

## 8.2 Rétention des logs

La durée de conservation fixe la profondeur de l'enquête.

- La présence médiane d'un attaquant avant détection était de **14 jours** en 2025, contre 11 en 2024. Pour l'espionnage, elle dépasse **quatre mois**[^c8-mt].
- **Objectif raisonnable** : 6 mois consultables tout de suite, 12 mois en archive. Davantage pour les environnements sensibles.
- **La limite cachée est locale** : un journal Windows trop petit s'écrase en quelques heures sur un contrôleur de domaine. Vérifier sa taille :

```powershell
Get-WinEvent -ListLog Security, System, 'Microsoft-Windows-PowerShell/Operational' |
  Select-Object LogName, @{n='TailleMaxMo';e={$_.MaximumSizeInBytes/1MB}}, RecordCount, LogMode
# Date du plus ancien événement encore présent
(Get-WinEvent -LogName Security -Oldest -MaxEvents 1).TimeCreated
```


- **Microsoft 365** : l'audit unifié est conservé 180 jours par défaut, un an pour certaines activités avec une licence E5[^c8-ual]. À exporter avant l'échéance, pas après.

## 8.3 Horodatage, sauvegardes, isolation et accès d'urgence

**Horodatage**

- Toutes les machines à la même heure (NTP), et la main courante dans un seul fuseau. L'UTC évite les erreurs.

**Sauvegardes**

- Une copie **hors ligne ou immuable**.
- Un serveur de sauvegarde **hors du domaine** Active Directory, avec ses propres comptes et la MFA.
- Une restauration testée, chronométrée.
- L'attaquant les vise en premier : sans sauvegarde, la victime paie plus souvent.

![Pile de cartouches de sauvegarde LTO dans leurs boîtiers en plastique](../../../../assets/reponse-a-incident-cartouches-lto.webp)

*Une bande rangée sur une étagère ne peut pas être chiffrée à distance. Photo : [Hannes Grobe](https://commons.wikimedia.org/w/index.php?curid=22033197), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

**Isolation**

- VLAN de quarantaine et règles de pare-feu prêtes à activer.
- Isolation EDR testée sur un poste et sur un serveur.
- Procédure « couper Internet » écrite, avec le nom des personnes qui peuvent la lancer.

**Accès d'urgence**

- Comptes « bris de glace » pour le domaine, le cloud, l'hyperviseur et les équipements réseau. Mots de passe sous scellé, alerte à chaque usage.
- Accès console aux équipements, au cas où le réseau d'administration est coupé.
- Deux ou trois postes de secours **hors domaine**, à jour, avec une connexion mobile.

## 8.4 Fil rouge — BLACKTIDE : forces et faiblesses techniques

> **🔍 BLACKTIDE — Épisode 8**
>
> **Forces :** EDR CrowdStrike Falcon déployé sur 92 % du parc (les 3 DC compromis sont couverts — c'est ce qui a permis la détection). SIEM Splunk avec 9 mois de rétention (suffisant pour remonter au patient zéro à J-35). Horodatage NTP synchronisé sur tout le parc. Logs pare-feu conservés 12 mois.
>
> **Faiblesses :** 8 % du parc sans EDR (postes legacy, serveurs OT, équipements réseau — autant d'angles morts). Pas de NDR (la visibilité réseau est limitée aux logs proxy et pare-feu). Microsoft 365 en licence E3 (rétention UAL de 180 jours — suffisant pour cet incident, mais pas pour un espionnage long terme). Sauvegardes quotidiennes sur NAS réseau, sur le même VLAN que les serveurs de fichiers (elles seront partiellement chiffrées par le ransomware). Sauvegardes hebdomadaires sur bandes offline (intactes — seule sauvegarde exploitable, mais avec 6 jours de perte de données). Comptes break glass : inexistants. PowerShell script block logging : non activé sur tous les postes (activé uniquement sur les serveurs — lacune sur les postes de travail).

[^c8-mt]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.
[^c8-ual]: Microsoft, [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

---
