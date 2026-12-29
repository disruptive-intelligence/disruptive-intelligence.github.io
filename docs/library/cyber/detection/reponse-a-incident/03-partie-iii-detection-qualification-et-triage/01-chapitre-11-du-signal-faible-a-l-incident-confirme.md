---
title: Chapitre 11 — Du signal faible à l'incident confirmé
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 11.1 Sources de détection et leurs biais

| Source | Ce qu'elle voit | Ce qu'elle rate |
|---|---|---|
| **EDR** | Processus, fichiers et connexions des machines équipées | Équipements réseau, hyperviseurs, machines sans agent, cloud |
| **SIEM** | Ce qu'on lui envoie | Tout le reste |
| **Sonde réseau (NDR)** | Flux, volumes, rythmes | Contenu chiffré, flux internes non captés |
| **Antivirus** | Fichiers connus | Outils légitimes détournés |
| **Utilisateur** | L'étrange, parfois avant les outils | Il hésite à signaler |
| **Extérieur** (CERT-FR, partenaire, attaquant) | Ce qui est déjà sorti | L'alerte arrive tard |

Aucune source ne suffit. On croise au minimum **machine, réseau, identité et cloud**.

## 11.2 Le temps de séjour (dwell time)

- C'est la durée entre l'entrée de l'attaquant et sa détection. Elle fixe la période à fouiller.
- Médiane mondiale en 2025 : **14 jours**. Elle atteint **122 jours** pour l'espionnage[^c11-mt].
- L'accès initial est souvent revendu : Mandiant mesure un passage de relais quasi immédiat entre celui qui entre et celui qui exploite. Une petite alerte ancienne peut donc être l'entrée d'un gros incident.

> **Bonne pratique :** ne jamais limiter la recherche à la semaine de l'alerte. Remonter au moins à la dernière date où l'on est sûr que tout allait bien.

## 11.3 Les signaux faibles pré-incident

- compte de service qui se connecte la nuit ou depuis un poste ;
- rafale de demandes Kerberos ou d'échecs d'authentification ;
- stratégie de groupe modifiée sans ticket ;
- exécution depuis `Temp`, `Downloads`, `ProgramData` ou `Users\Public` ;
- requêtes DNS vers des noms étranges ou très récents ;
- transferts sortants modestes, mais réguliers ;
- exclusion antivirus ajoutée, agent qui se tait ;
- outil d'accès distant installé hors du catalogue.

Un signal seul est du bruit. **Deux signaux sur la même machine ou le même compte** méritent une enquête.

## 11.4 Fil rouge — BLACKTIDE : les signaux manqués

> **🔍 BLACKTIDE — Épisode 11**
>
> L'investigation post-incident révélera que 3 alertes avaient été générées et classées faux positifs ou basse priorité. À J-30 : alerte sur un script PowerShell encodé, remontée par le contrôle de sécurité du VPN d'Arvantis lors d'une connexion du poste du DRH de GestPaie. L'alerte a été classée « PUA — faux positif probable » par le SOC N1. En réalité, c'était l'infostealer Lumma, actif depuis cinq jours. À J-21 : pic anormal de requêtes Kerberos TGS (Event ID 4769) avec encryption type RC4 (0x17) sur DC01 — signature classique de Kerberoasting. L'alerte SIEM a été classée « activité suspecte — priorité basse » parce que le volume ne dépassait pas le seuil d'alerte automatique. À J-15 : seconde alerte antivirus, cette fois sur DC01, pour un script PowerShell obfusqué dans `C:\Windows\Temp\`. Classée faux positif parce que « les admins utilisent parfois PowerShell sur les DC ».
>
> Trois occasions manquées de détecter l'intrusion 2 à 4 semaines plus tôt — quand le confinement aurait été beaucoup plus simple.

[^c11-mt]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.

---
