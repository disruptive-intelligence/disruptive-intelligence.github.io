---
title: 'Chapitre 12 — Windows forensics : registre et artefacts d''exécution'
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie IV — Analyse forensic avancée
  - index.md
---

*Ce chapitre couvre ce que la machine « sait » sur les programmes qui ont été exécutés. Le Ch.13 couvrira l'activité utilisateur et le mouvement latéral. Le Ch.14 couvrira les Event Logs. Cette séparation évite les redites : le Prefetch apparaît ici (artefact d'exécution), les traces RDP apparaissent au Ch.13 (mouvement latéral), et les Event IDs apparaissent au Ch.14 (journaux d'audit).*

## 12.1 Le registre Windows comme mine forensic

Le registre Windows est une base de données hiérarchique qui stocke la configuration du système et des applications. Pour le forensic, c'est la source la plus riche après les Event Logs.

Les **fichiers de ruche** (hive files) sont les fichiers physiques qui contiennent le registre. Leur localisation est fixe. **SAM** (`C:\Windows\System32\config\SAM`) contient les comptes locaux et leurs hashes NTLM — exploitable avec `secretsdump.py` ou RegRipper pour identifier les comptes créés par l'attaquant. **SYSTEM** (`C:\Windows\System32\config\SYSTEM`) contient la configuration matérielle, le nom de l'ordinateur, le fuseau horaire (critique pour la corrélation), les informations de boot, les services (clé `CurrentControlSet\Services`), et la clé de déchiffrement (BootKey) nécessaire pour décrypter les hashes SAM. **SOFTWARE** (`C:\Windows\System32\config\SOFTWARE`) contient les logiciels installés (clé `Microsoft\Windows\CurrentVersion\Uninstall`), les profils réseau (clé `Microsoft\Windows NT\CurrentVersion\NetworkList\Profiles` — historique des réseaux WiFi et Ethernet avec dates de connexion). **SECURITY** (`C:\Windows\System32\config\SECURITY`) contient les secrets LSA et les identifiants de domaine mis en cache. **NTUSER.DAT** (`C:\Users\<username>\NTUSER.DAT`) est la ruche spécifique à chaque utilisateur : elle contient les MRU (Most Recently Used — derniers fichiers ouverts), les ShellBags (navigation dans l'explorateur), les clés Run/RunOnce (persistence au login), les UserAssist (programmes exécutés via le GUI avec nombre d'exécutions et timestamps), et les Typed Paths (chemins saisis manuellement dans l'explorateur — y compris les chemins réseau UNC). **UsrClass.dat** (`C:\Users\<username>\AppData\Local\Microsoft\Windows\UsrClass.dat`) contient les associations de fichiers et les ShellBags supplémentaires (notamment pour les dossiers réseau et les drives réseau mappés).

**Outils de parsing :** **RegRipper** (Harlan Carvey) est l'outil classique d'extraction automatisée — il exécute des plugins prédéfinis sur chaque ruche et produit un rapport texte structuré. **Registry Explorer** (Eric Zimmerman) offre une interface graphique d'exploration interactive avec recherche, favoris, et export. **RECmd** (Eric Zimmerman, ligne de commande) permet l'exécution de batch files prédéfinies (comme `RECmd_Batch_MC.reb` qui extrait automatiquement tous les artefacts forensic connus de toutes les ruches collectées).

> **Toujours collecter les fichiers `.LOG1` et `.LOG2`** à côté de chaque ruche. Windows y écrit d'abord les modifications récentes. Une ruche copiée sans ses journaux peut ne pas montrer ce que l'attaquant a fait dans la dernière heure. Les outils Zimmerman les rejouent s'ils les trouvent.

**La date dans le registre.** Seules les **clés** portent une date de dernière écriture, pas les valeurs. Une clé `Run` modifiée hier contient peut-être cinq valeurs, dont une seule est nouvelle.

## 12.2 Artefacts d'exécution de programmes

Ces artefacts répondent à la question centrale : quels programmes ont été exécutés sur cette machine, quand, et combien de fois ?

**Prefetch** (`C:\Windows\Prefetch\`) : Windows crée un fichier `.pf` pour chaque programme exécuté, contenant le nom de l'exécutable, les 8 dernières dates/heures d'exécution (Windows 10/11), le nombre total d'exécutions, et la liste des fichiers et répertoires chargés par le programme lors des dernières exécutions. Le Prefetch est l'artefact le plus direct pour prouver qu'un programme a été **lancé** (pas qu'il a réussi, ni par qui) — même si l'exécutable a été supprimé du disque, le fichier .pf persiste. Outil de parsing : **PECmd** (Eric Zimmerman) — `PECmd.exe -f "PSEXEC.EXE-AD70946C.pf" --csv output/`. Le résultat inclut le nombre d'exécutions et les 8 dernières dates.

> **Limite :** Le Prefetch est désactivé par défaut sur Windows Server (le service SysMain n'est pas démarré). Sur les serveurs, l'Amcache et le ShimCache prennent le relais, mais ils prouvent la présence d'un fichier, pas son exécution : corroborer avec les Event Logs (4688, Sysmon), le BAM ou le SRUM.

Le Prefetch livre aussi quelques informations moins évidentes. La date de création du fichier `.pf` donne à peu près la **première** exécution, une dizaine de secondes après. Le code dans le nom dépend du chemin : deux fichiers `.pf` pour un même programme signalent donc souvent **deux emplacements**. Pour `svchost.exe`, `rundll32.exe` et quelques autres, il dépend aussi de la ligne de commande. Enfin, le dossier garde au plus 1 024 fichiers : sur un poste très utilisé, les plus anciens disparaissent.

**Amcache** (`C:\Windows\appcompat\Programs\Amcache.hve`) : ruche de registre qui recense des programmes installés ou présents sur la machine, avec leur hash SHA1 et leur chemin complet. Une entrée prouve la présence du fichier ; elle ne suffit pas à prouver son exécution.[^amcache-anssi] L'Amcache est particulièrement précieux pour deux raisons : le hash SHA1 permet d'identifier le binaire (recherche du hash sur VirusTotal ; il ne porte que sur les 30 premiers Mo du fichier)[^amcache-hash], et il fonctionne sur Windows Server (contrairement au Prefetch). Outil : **AmcacheParser** — `AmcacheParser.exe -f Amcache.hve --csv output/`.

> **Nouveau format sur Windows 11.** Les versions 26H1 et 26H2 déplacent une partie de l'inventaire vers des bases SQLite, `Inventory*.db`, dans le même dossier que `Amcache.hve`.[^fo-amcache-db] Collecter tout le dossier `C:\Windows\appcompat\`, et utiliser une version récente d'AmcacheParser. Sinon, l'analyste conclut à tort que rien n'a été installé.

**ShimCache / AppCompatCache** (stocké dans la ruche SYSTEM, clé `CurrentControlSet\Control\Session Manager\AppCompatCache`) : enregistre le chemin des programmes et la date de dernière modification du fichier (pas une date d'exécution, et pas de hash). Un programme simplement parcouru dans l'explorateur peut y figurer : sous Windows 10/11, le ShimCache prouve la présence, pas l'exécution.[^shimcache] Il est persisté au shutdown et reflète donc l'état au dernier redémarrage. Outil : **AppCompatCacheParser** — `AppCompatCacheParser.exe -f SYSTEM --csv output/`.

**BAM/DAM** (Background Activity Moderator / Desktop Activity Monitor, stockés dans la ruche SYSTEM, clés `ControlSet001\Services\bam\State\UserSettings\<SID>`) : enregistrent les programmes exécutés avec la date de dernière exécution, par utilisateur. Disponible sur Windows 10 à partir de la version 1709.[^bam] Lisible avec RegRipper ou RECmd. Les entrées anciennes sont purgées au démarrage, après une semaine environ : une absence ne prouve rien.

**SRUM** (System Resource Usage Monitor, base ESE `C:\Windows\System32\SRU\SRUDB.dat`) : enregistre la consommation de ressources (réseau, CPU, énergie) par processus et par utilisateur, sur 30 à 60 jours. Pour le forensic, la colonne de consommation réseau par processus est l'information la plus précieuse : elle révèle quel processus a transféré quel volume de données — excellent pour quantifier l'exfiltration même si le processus n'est plus actif. Outil : **SrumECmd** — `SrumECmd.exe -f SRUDB.dat -r SOFTWARE --csv output/`.

**PCA** (Program Compatibility Assistant, Windows 11 22H2 et suivants) : des fichiers texte dans `C:\Windows\appcompat\pca\`. `PcaAppLaunchDic.txt` donne le chemin et la dernière exécution en UTC ; `PcaGeneralDb0.txt` et `PcaGeneralDb1.txt` ajoutent des détails et des codes de sortie. Ne concerne que les programmes lancés depuis l'explorateur.[^fo-pca] Aucun outil spécial n'est nécessaire.

**RunMRU et TypedPaths** (dans NTUSER.DAT, sous `Software\Microsoft\Windows\CurrentVersion\Explorer\`) : les commandes tapées dans la boîte Exécuter (Win + R) et les chemins saisis dans la barre d'adresse de l'explorateur. Ils sont redevenus importants avec **ClickFix** : une fausse page de vérification demande à la victime de coller une commande.[^fo-clickfix] ClickFix laisse sa trace dans RunMRU, la variante FileFix dans TypedPaths. Les variantes qui passent par un terminal ne laissent rien dans ces deux clés : chercher alors l'historique PowerShell et les événements 4688 et 4104.

**Que prouve chaque artefact ?**

| Artefact | Présent | Exécuté | Quand | Par qui | Serveur |
|---|---|---|---|---|---|
| **Prefetch** | Oui | Oui | 8 dernières fois | Non | Non |
| **BAM** | Oui | Oui | Dernière fois | Oui | Variable |
| **PCA** | Oui | Oui | Dernière fois | Non | Non |
| **UserAssist** | Oui | Oui (interface) | Dernière fois | Oui | Oui |
| **SRUM** | Oui | Oui | À l'heure près | Oui | Récents |
| **4688, Sysmon 1** | Oui | Oui | Exact | Oui | Oui, si activé |
| **Amcache** | Oui | Non | Non | Non | Oui |
| **ShimCache** | Oui | Non | Non | Non | Oui |

> **La règle des deux sources.** Pour écrire « le programme a été exécuté » dans un rapport, s'appuyer sur au moins deux artefacts indépendants. Pour « il a été exécuté par telle personne », il faut encore prouver qui était derrière la session (voir Ch.11).

## 12.3 Artefacts de persistance dans le registre

La persistance est le mécanisme par lequel l'attaquant s'assure que son malware survit au redémarrage de la machine. Les mécanismes basés sur le registre sont détaillés ici ; les mécanismes basés sur les services, les tâches planifiées, et d'autres vecteurs sont traités au Ch.25.

Les clés **Run/RunOnce** (`HKCU\Software\Microsoft\Windows\CurrentVersion\Run` et `HKLM\...`) lancent automatiquement un programme au login de l'utilisateur ou au démarrage de la machine. C'est le mécanisme de persistance le plus basique et le plus facilement détectable. Les clés **Winlogon** (`HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon`, valeurs `Userinit` et `Shell`) sont détournées pour exécuter du code au login — plus subtil que Run. Les clés **Image File Execution Options** (IFEO, `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\<exe>`, valeur `Debugger`) permettent de rediriger l'exécution d'un programme légitime vers un programme malveillant — très subtil.

La vérification croisée avec **Autoruns** (Sysinternals) ou Velociraptor (query `Autoruns`) est la méthode la plus fiable pour inventorier tous les points de persistance actifs sur une machine.

## 12.4 Fil rouge — MUSIC BOX : les artefacts d'exécution

> **🔬 MUSIC BOX — Épisode 11**
>
> L'analyse des artefacts d'exécution de WKS-RD-047 avec les outils Eric Zimmerman révèle :
>
> **PECmd (Prefetch) :** `PSEXEC.EXE` — 3 exécutions, dernière le 6 mars 14h47 UTC. `RCLONE.EXE` — 12 exécutions, dernière le 5 mars 22h15 UTC. Le fichier ne donne que les huit dernières dates, une par soir ; le SRUM couvrira les quatre premiers jours. `CERTUTIL.EXE` — 2 exécutions à J-60 (le jour de l'infection initiale — certutil utilisé par la macro VBA pour télécharger le RAT). `MIMIKATZ.EXE` — 1 exécution à J-45 (credential dumping). Le dossier contient aussi un `SVCHOST.EXE-….pf` de trop, créé à J-60 : son code ne correspond à aucune ligne de commande normale de `svchost.exe`. C'est cohérent avec un process hollowing : le programme légitime a bien été lancé, mais sans ses paramètres habituels, puis son code a été remplacé en mémoire.
>
> **AmcacheParser :** confirme les hashes SHA1 de `psexec.exe`, `rclone.exe`, et `mimikatz.exe`. Recherche **par hash** sur VirusTotal, sans envoyer les fichiers : `mimikatz.exe` est connu. `rclone.exe` est le binaire officiel (non malveillant en soi — c'est un outil de synchronisation cloud légitime détourné).
>
> **SrumECmd :** `rclone.exe` a envoyé 183 Go sur le réseau en 12 jours. Les logs proxy en comptent 180 : l'écart de moins de 2 % s'explique par les reprises d'envoi et les en-têtes. Deux sources indépendantes donnent le même ordre de grandeur ; le rapport écrira « environ 180 Go ».

[^amcache-anssi]: ANSSI, [Analyse de l'AmCache](https://cyber.gouv.fr/nous-connaitre/publications/publications-scientifiques/analyse-de-lamcache/), Blanche Lagny, 2019.
[^amcache-hash]: Kaspersky, [analyse de l'AmCache](https://securelist.com/amcache-forensic-artifact/117622/) : le SHA-1 porte sur les 31 457 280 premiers octets.
[^shimcache]: Mandiant, [*Caching Out: The Value of Shimcache for Investigators*](https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val).
[^bam]: Velociraptor, [artefact Windows.Forensics.Bam](https://docs.velociraptor.app/artifact_references/pages/windows.forensics.bam).
[^fo-amcache-db]: Eric Zimmerman, [journal des modifications des outils](https://ericzimmerman.github.io/changelog/), AmcacheParser 2026.11.
[^fo-pca]: Andrea Fortuna, [Windows 11 PCA artifact](https://andreafortuna.org/2026/03/19/windows11-pca-artifact/), 2026.
[^fo-clickfix]: Red Canary, [Malicious copy and paste](https://redcanary.com/threat-detection-report/techniques/malicious-copy-and-paste/) ; Intel 471, [FileFix](https://intel471.com/blog/threat-hunting-case-study-filefix).

---
