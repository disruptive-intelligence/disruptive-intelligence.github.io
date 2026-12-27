---
title: 'Annexe C — Artefacts Windows : référence rapide'
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Annexes
  - index.md
---

| Artefact | Localisation | Outil de parsing | Ce qu'il révèle | Limites |
|----------|-------------|-----------------|-----------------|---------|
| MFT | `$MFT` (racine NTFS) | MFTECmd | Tous les fichiers avec timestamps $SI et $FN, détection timestomping | Volume massif (millions d'entrées) |
| $UsnJrnl | `$Extend\$UsnJrnl:$J` | MFTECmd | Modifications de fichiers (création, suppression, renommage) avec date | Taille limitée, rotation |
| Prefetch | `C:\Windows\Prefetch\` | PECmd | Programmes exécutés (8 dernières dates, nb exécutions) | Désactivé sur Windows Server |
| Amcache | `C:\Windows\appcompat\Programs\` (`Amcache.hve`, `Inventory*.db`) | AmcacheParser | Programmes présents ou installés, avec hash SHA1 | Ne prouve pas l'exécution |
| PCA | `C:\Windows\appcompat\pca\` | Éditeur de texte | Programmes lancés depuis l'explorateur, en UTC | Windows 11 22H2+ |
| ShimCache | Registre SYSTEM (AppCompatCache) | AppCompatCacheParser | Chemins de programmes avec date de modification du fichier | Ne prouve pas l'exécution, persisté au shutdown uniquement |
| BAM/DAM | Registre SYSTEM (bam\State) | RegRipper, RECmd | Dernière exécution par utilisateur | Windows 10 1709+, purge après une semaine environ |
| SRUM | `C:\Windows\System32\SRU\SRUDB.dat` | SrumECmd | Consommation réseau/CPU par processus (30-60 jours) | Base ESE, rotation |
| Registre Run | NTUSER.DAT / SOFTWARE | RegRipper, RECmd | Persistence (programmes au démarrage) | L'attaquant peut nettoyer |
| UserAssist | NTUSER.DAT | RegRipper | Programmes exécutés via GUI (compteur + timestamp) | Encodé ROT13, GUI uniquement |
| RunMRU, TypedPaths | NTUSER.DAT | RegRipper, RECmd | Commandes Win + R, chemins saisis (ClickFix, FileFix) | Vide si un terminal a été utilisé |
| Bloc-notes | `…\Microsoft.WindowsNotepad_8wekyb3d8bbwe\LocalState\TabState\` | Analyseurs dédiés | Texte non enregistré | Windows 11 |
| ShellBags | NTUSER.DAT + UsrClass.dat | SBECmd | Dossiers navigués dans l'explorateur | Pas le contenu des fichiers |
| LNK files | `\Recent\` | LECmd | Fichiers ouverts, chemins réseau, volumes USB | Limité aux fichiers ouverts via GUI |
| Jump Lists | `\Recent\AutomaticDestinations\` | JLECmd | Fichiers récents par application | Rotation selon le nb d'entrées |
| Event Logs | `C:\Windows\System32\winevt\Logs\` | EvtxECmd, Hayabusa, Chainsaw | Authentification, processus, services, PowerShell | Rotation (20 Mo par défaut sur un poste) |
| Browser (Chrome) | `\AppData\Local\Google\Chrome\User Data\Default\` | Hindsight | Historique (90 jours), cookies, downloads, passwords | Effaçable, cookies liés à l'application |
| RDP Bitmap Cache | `\AppData\Local\Microsoft\Terminal Server Client\Cache\` | bmc-tools, rdpieces | Fragments visuels de sessions RDP | Images partielles |
| Sysmon | `Microsoft-Windows-Sysmon/Operational.evtx` | EvtxECmd | Processus avec hash, connexions réseau, DLL | À activer et configurer avant l'incident |

---
