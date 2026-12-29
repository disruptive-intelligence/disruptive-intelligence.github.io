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

*Ce chapitre est le volet pratique de l'investigation sur les machines. Là où le Ch.18 cartographie les sources, ce chapitre montre concrètement comment collecter et interpréter les artefacts pour répondre aux questions de l'investigation.*

## 19.1 Acquisition de preuves : triage vs image complète

Le **triage live** collecte les artefacts les plus informatifs d'une machine en 20 à 30 minutes, sans éteindre la machine. L'outil de référence est KAPE (Kroll Artifact Parser and Extractor) qui collecte automatiquement les Event Logs, le Prefetch, l'Amcache, le ShimCache, le registre, le SRUM, les Scheduled Tasks, les services, les fichiers récents, et d'autres artefacts configurables. Velociraptor offre une capacité similaire mais avec la possibilité de déployer la collecte à distance sur des centaines de machines simultanément — essentiel quand le périmètre de compromission est large. DFIR-ORC, l'outil libre de l'ANSSI, remplit le même rôle, et UAC fait ce travail sur Linux et macOS. Le triage est la méthode par défaut en IR.

L'**image complète** (bit-à-bit) capture l'intégralité du disque. Outils : FTK Imager (interface graphique, Windows), dd/dcfldd (ligne de commande, Linux), ou acquisition via EDR pour les environnements cloud. L'image est nécessaire quand la chaîne de custody doit être préservée pour une procédure judiciaire, quand une analyse approfondie est requise (analyse de la MFT complète, carving de fichiers supprimés, analyse du slack space), ou quand le triage n'a pas donné de résultats concluants.

L'**acquisition mémoire** capture la RAM de la machine en cours d'exécution. Outils : DumpIt (Windows, simple et rapide), WinPmem (Windows, plus flexible), ou AVML et LiME (Linux). L'acquisition mémoire doit être faite AVANT tout redémarrage — la mémoire est la source la plus volatile. Elle est indispensable pour les malwares fileless (qui n'écrivent rien sur le disque), pour l'extraction de credentials en mémoire (hashes NTLM dans le processus lsass), et pour l'analyse des connexions réseau actives.

L'ordre découle de cette volatilité : la mémoire d'abord, le triage ensuite, l'image en dernier. Pour une **machine virtuelle**, un raccourci existe : un instantané **avec la mémoire** remplace les trois en quelques minutes, sans rien installer sur le système. Le risque n'est jamais nul pour autant. Un pilote d'acquisition mémoire peut faire planter la machine ; sur un serveur critique, cela se décide avec le responsable du service, pas dans son dos.

**Chaîne de custody :** chaque acquisition est documentée : qui (nom de l'analyste), quoi (machine, artefact), quand (horodatage précis), avec quel outil (nom, version), et hash de vérification (SHA256 calculé immédiatement). Le formulaire de chaîne de custody est en Annexe C.

| | Triage à chaud | Mémoire vive | Image complète |
|---|---|---|---|
| **Durée** | 20 à 30 min | 10 à 20 min | Des heures |
| **Outils** | KAPE, Velociraptor, DFIR-ORC (ANSSI), UAC pour Linux | WinPmem, DumpIt, AVML ou LiME pour Linux | FTK Imager, `dd`, export de disque virtuel |
| **Quand** | Par défaut | Malware en mémoire, connexions actives, clés possibles | Justice, analyse profonde, triage insuffisant |
| **Risque** | Écrit un peu sur la machine | Un pilote peut faire planter la machine | Machine immobilisée |

## 19.2 Analyse mémoire

L'analyse de la mémoire vive avec **Volatility 3** (l'outil de référence open source) permet d'extraire les processus en cours d'exécution (`windows.pslist`, `windows.pstree` — identifier les processus suspects par leur arbre de parenté, leur chemin d'exécution, ou leur nom), les DLL chargées (`windows.dlllist` — identifier les DLL injectées ou suspectes), les connexions réseau actives (`windows.netscan` — les connexions vers le C2 sont directement visibles), les credentials en mémoire (hashes NTLM extraits du processus lsass — si mimikatz ou un outil similaire a été exécuté, les credentials déchiffrées peuvent encore être en mémoire), les commandes exécutées (`windows.cmdline` — les arguments passés aux processus), et le code injecté (`windows.malware.malfind` — détection de zones mémoire suspectes dans les processus, indicatrices d'injection de code).

L'analyse mémoire est indispensable quand le malware est fileless (il s'exécute uniquement en mémoire, sans écrire de fichier sur le disque), quand l'attaquant utilise le process hollowing ou le reflective DLL loading (techniques d'évasion qui injectent du code dans des processus légitimes), et pour capturer les credentials actives (les hashes NTLM dans lsass permettent de comprendre quels comptes l'attaquant a compromis).

Une détection de `malfind` n'est pas une preuve à elle seule : les navigateurs et les outils de sécurité génèrent eux aussi du code en mémoire. C'est un signal à croiser avec le parent du processus, sa ligne de commande et ses connexions.

Il faut enfin se souvenir de ce que contient ce fichier. La mémoire d'un serveur renferme des mots de passe, des clés et des données métier. Une capture se protège comme un mot de passe d'administrateur, et ne se dépose pas sur un partage « le temps de l'analyser ».

## 19.3 Artefacts système Windows — interprétation pour l'IR

Le **Prefetch** (situé dans `C:\Windows\Prefetch\`) enregistre les programmes exécutés, avec le nom du fichier, les 8 dernières dates/heures d'exécution, et le nombre total d'exécutions. En IR, le Prefetch révèle l'exécution d'outils de l'attaquant (PsExec, mimikatz, rclone, ransomware builder) même si les fichiers ont été supprimés depuis. Attention, il est **désactivé par défaut sur Windows Server** : son absence sur un serveur ne prouve rien.

L'**Amcache** (`C:\Windows\AppCompat\Programs\Amcache.hve`) et le **ShimCache** (ruche `SYSTEM`) gardent la trace de programmes passés par la machine. On lit souvent qu'ils prouvent l'exécution, mais c'est inexact. L'Amcache atteste la **présence** du fichier, avec son empreinte SHA-1, qui permet l'enrichissement CTI. Le ShimCache atteste qu'un chemin a existé, sans empreinte ni date d'exécution.

La **MFT** (Master File Table) et le **USN Journal** sont le journal du système de fichiers NTFS. Ils enregistrent la création, la modification, le renommage, et la suppression de fichiers avec horodatage. En IR, ils révèlent les fichiers créés par l'attaquant (scripts, binaires, fichiers de staging), les fichiers supprimés (l'attaquant nettoie souvent ses traces), et les mouvements de données (fichiers copiés vers un répertoire de staging avant exfiltration).

Le **registre Windows** contient des informations critiques pour l'IR : les clés `Run`/`RunOnce` (persistence via exécution automatique au démarrage), les services (persistence via création de service), les clés `UserAssist` (historique des programmes exécutés via l'interface graphique), les clés `BAM`/`DAM` (dernière exécution par utilisateur, sur quelques jours, sur Windows 10/11 et Server 2016+), et les informations réseau (profils WiFi, historique des connexions).

Le **SRUM** (System Resource Usage Monitor, `C:\Windows\System32\SRU\SRUDB.dat`) enregistre la consommation réseau par processus sur 30 à 60 jours. En IR, il révèle les processus ayant généré du trafic réseau significatif — excellent pour détecter l'exfiltration (un processus rclone ayant transféré 380 Go sera visible dans le SRUM même si le processus n'est plus en cours d'exécution).

> **Règle de prudence :** pour écrire « ce programme a été exécuté », il faut le Prefetch, un événement 4688 ou Sysmon 1, le BAM ou l'EDR. L'Amcache et le ShimCache seuls permettent d'écrire « ce fichier était présent ».

Voici ce que chaque artefact permet d'affirmer, sans aller au-delà :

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

## 19.4 Analyse malware first-pass

L'IR n'est pas du reverse engineering approfondi, mais un first-pass rapide sur le malware est essentiel pour extraire les IoC et comprendre le comportement. L'analyse statique rapide (strings — extraire les chaînes de caractères pour identifier les URLs, les IP, les clés de registre, les noms de fichiers ; imports — identifier les API Windows utilisées ; sections PE — identifier les sections suspectes ou packé) et la soumission en sandbox (ANY.RUN, Joe Sandbox, CAPE — exécution contrôlée avec observation du comportement réseau, des modifications système, et des artefacts créés) suffisent généralement pour l'IR. Le reverse engineering approfondi (décompilation, analyse du code assembleur) est délégué aux analystes malware spécialisés ou au prestataire PRIS.

L'ordre des gestes a son importance. On calcule d'abord l'empreinte et on la cherche dans les bases publiques **sans envoyer le fichier**. On regarde ensuite la signature numérique et la date de compilation, puis les chaînes lisibles. La sandbox ne vient qu'après, et elle doit être **privée** si l'échantillon peut contenir des données internes : un document piégé envoyé à un comptable contient parfois le nom de vos fournisseurs. Les indicateurs obtenus sont enfin recherchés dans tout le parc, ce qui est le véritable but de l'opération.

L'analyse d'un fichier sans bac à sable est décrite dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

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
