---
title: Chapitre 27 — Collecte d'artefacts et préservation de preuves
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie V — Réponse opérationnelle
  - index.md
---

Le SOC sauvegarde ce qui va disparaître, le CERT ou l'analyste forensique analyse. Ce que l'analyste SOC doit savoir collecter : triage **KAPE** (collecte automatisée des artefacts Windows critiques — Event Logs, registre, Prefetch, Amcache, $MFT, navigateurs — en quelques minutes, par clé USB ou par le réseau), dump mémoire (DumpIt, WinPmem — si la machine est allumée et que le contenu de la RAM est critique — credentials en mémoire, processus malveillants), collecte via **Velociraptor** (hunts et collectes à distance sur le parc — VQL pour cibler les artefacts spécifiques sans intervention physique), et export de logs (les logs SIEM/proxy/firewall de la période de l'incident, archivés et hashés pour la chaîne de custody).

La chaîne de custody simplifiée : même en investigation interne, documenter qui a collecté quoi, quand, comment, et hasher (SHA-256) chaque artefact. L'affaire peut basculer en judiciaire si l'ampleur est révélée — et les preuves collectées sans rigueur au début sont inexploitables devant un tribunal. Les commandes sont aux chapitres 42 à 44 de [Réponse à incident](../../reponse-a-incident/index.md), et la méthode complète dans [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md).

La difficulté est surtout de choisir l'ordre. On commence par ce qui disparaît le plus vite :

| Quoi | Comment | Priorité |
|---|---|---|
| **Mémoire vive** | Console EDR, WinPmem, DumpIt | Avant tout arrêt, si le cas le justifie |
| **Dossier d'enquête** | Fonction de collecte de l'EDR | Le plus simple |
| **Artefacts Windows** | KAPE (clé USB ou réseau), Velociraptor | Journaux, registre, Prefetch, `$MFT` |
| **Journaux du SIEM** | Export de la période | Avant expiration de la conservation |
| **Équipements** | Copie de l'état et des journaux | Avant tout redémarrage |

**Exporter un journal Windows proprement.** C'est la collecte la plus simple, et la plus fréquente. Sur la machine, en administrateur :

```powershell
New-Item -ItemType Directory C:\Collecte
wevtutil epl Security C:\Collecte\Security.evtx
wevtutil epl System C:\Collecte\System.evtx
wevtutil epl "Microsoft-Windows-Sysmon/Operational" C:\Collecte\Sysmon.evtx
Get-FileHash C:\Collecte\*.evtx -Algorithm SHA256 | Format-List
```


Une lettre change tout ici : `epl` **copie** le journal, alors que `cl` l'**efface**. On note les empreintes dans le ticket, puis on déplace les fichiers hors de la machine, sur un support dont on garde un exemplaire que personne n'ouvrira.

Il faut aussi se souvenir que l'on n'est pas invisible. Chaque commande lancée laisse elle-même une trace, écrase un peu de mémoire et modifie des dates. On note donc l'heure de ses propres actions, faute de quoi un collègue passera une heure à enquêter sur `wevtutil`.

---
