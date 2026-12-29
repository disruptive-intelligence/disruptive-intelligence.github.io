---
title: 'Chapitre 19 — Investigation endpoint : collecte et analyse concrète'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

*Comment collecter et lire les artefacts pour répondre aux questions de l'enquête.*

## 19.1 Acquisition de preuves : triage vs image complète

| | Triage à chaud | Mémoire vive | Image complète |
|---|---|---|---|
| **Durée** | 20 à 30 min | 10 à 20 min | Des heures |
| **Outils** | KAPE, Velociraptor, DFIR-ORC (ANSSI), UAC pour Linux | WinPmem, DumpIt, AVML ou LiME pour Linux | FTK Imager, `dd`, export de disque virtuel |
| **Quand** | Par défaut | Malware en mémoire, connexions actives, clés possibles | Justice, analyse profonde, triage insuffisant |
| **Risque** | Écrit un peu sur la machine | Un pilote peut faire planter la machine | Machine immobilisée |

- **Ordre** : mémoire, puis triage, puis image.
- **Machine virtuelle** : un instantané **avec la mémoire** remplace les trois, en quelques minutes, sans rien installer.
- **Chaque collecte** : qui, quoi, quand, avec quelle version d'outil, quelle empreinte SHA-256. Le formulaire est en Annexe C.

## 19.2 Analyse mémoire

Ce qu'on y cherche avec **Volatility 3** :

| Question | Module |
|---|---|
| Quels processus, avec quel parent ? | `windows.pslist`, `windows.pstree` |
| Avec quelle ligne de commande ? | `windows.cmdline` |
| Quelles connexions ? | `windows.netscan` |
| Du code injecté ? | `windows.malware.malfind` |
| Quelles bibliothèques chargées ? | `windows.dlllist` |

- Une détection de `malfind` n'est **pas une preuve** : navigateurs et outils de sécurité en produisent aussi.
- Elle est surtout utile quand rien n'a été écrit sur le disque, ou quand un processus légitime sert de cachette.
- La mémoire d'un serveur contient des secrets. Le fichier se protège comme un mot de passe d'administrateur.

## 19.3 Artefacts système Windows — interprétation pour l'IR

| Artefact | Emplacement | Ce qu'il permet d'affirmer |
|---|---|---|
| **Prefetch** | `C:\Windows\Prefetch\` | Le programme a été lancé, combien de fois, huit dernières dates |
| **Amcache** | `C:\Windows\AppCompat\Programs\` | Le fichier était présent, avec son SHA-1 |
| **ShimCache** | Ruche `SYSTEM` | Le chemin a existé. Ni hash, ni date d'exécution |
| **BAM** | Ruche `SYSTEM` | Dernière exécution par utilisateur, sur quelques jours |
| **UserAssist** | `NTUSER.DAT` | Programme lancé depuis l'interface graphique |
| **MFT, USN** | Volume NTFS | Fichier créé, renommé, supprimé |
| **Run, services, tâches** | Registre, `C:\Windows\System32\Tasks\` | Persistance |
| **SRUM** | `C:\Windows\System32\SRU\SRUDB.dat` | Tel programme a envoyé tant de données |

> **Règle de prudence :** pour écrire « ce programme a été exécuté », il faut le Prefetch, un événement 4688 ou Sysmon 1, le BAM ou l'EDR. L'Amcache et le ShimCache seuls permettent d'écrire « ce fichier était présent ».

## 19.4 Analyse malware first-pass

1. Calculer l'empreinte, la chercher sans envoyer le fichier.
2. Vérifier la signature numérique et la date de compilation.
3. Extraire les chaînes lisibles : adresses, chemins, noms de tâches.
4. Exécuter dans un bac à sable **privé**, si l'échantillon peut contenir des données internes.
5. Tirer des indicateurs, les chercher dans tout le parc.

La rétro-ingénierie se confie à une personne spécialisée ou au prestataire. L'analyse sans bac à sable est décrite dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

## 19.5 Fil rouge — BLACKTIDE : le forensic sur le DC

> **🔍 BLACKTIDE — Épisode 19**
>
> Samedi 09h00-14h00. Thomas (PRIS) priorise DC01 — le contrôleur de domaine principal, le plus compromis.
>
> **Acquisition mémoire (DumpIt) :** 32 Go, 12 minutes. L'analyse Volatility révèle un processus `lsass.exe` avec des zones mémoire modifiées (malfind positif — injection de code), les secrets de 12 comptes admin dans la mémoire de lsass (empreintes et tickets), et un processus `svchost.exe` suspect avec une connexion active vers le C2 `update-srv-infra[.]xyz` sur le port 443.
>
> **Triage KAPE (DC01, DC02, DC03) :** 20 minutes par machine. Pas de Prefetch : il est désactivé par défaut sur Windows Server. L'Amcache prouve la présence de `psexec.exe`, `rclone.exe`, `bc.exe` (le binaire de chiffrement) et `mimikatz.exe`, avec leurs SHA-1. L'EDR prouve leur exécution. Le pare-feu attribue à DC01 147 Go envoyés en 7 jours, et l'EDR rattache ces flux à `rclone.exe` (une partie des 380 Go). Les Scheduled Tasks révèlent une tâche `WindowsUpdateCheck` créée à J-12, exécutant un script PowerShell obfusqué toutes les 4 heures — mécanisme de persistence.
>
> **Constat :** David, l'admin d'astreinte, a redémarré les serveurs de fichiers FS01-Lyon et FS01-Fos à 23h30 la veille (« pour stopper le chiffrement »). La mémoire de ces serveurs est perdue. L'Amcache et les journaux sont préservés (ils sont sur disque), mais les connexions réseau actives et les credentials en mémoire sont irrémédiablement perdus. Nadia documente : « Perte de preuve — RAM de FS01-Lyon et FS01-Fos — cause : redémarrage sans collecte préalable. »

---
