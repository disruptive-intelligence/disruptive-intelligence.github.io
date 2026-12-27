---
title: Chapitre 17 — Memory forensics
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie IV — Analyse forensic avancée
  - index.md
---

## 17.1 Workflows d'analyse concrète avec Volatility 3

Une fois le dump acquis (Ch.6), ce chapitre se concentre sur les workflows d'analyse concrets — comment l'analyste utilise les plugins en séquence pour répondre aux questions investigatives.

**Workflow 1 — Triage initial (5 minutes) :** identifier rapidement si la machine est compromise. (1) `windows.pslist` / `windows.pstree` → examiner l'arbre des processus : les processus avec des parents anormaux (svchost.exe avec explorer.exe comme parent, cmd.exe avec iexplore.exe comme parent) sont suspects. (2) `windows.netscan` → identifier les connexions réseau actives vers des destinations suspectes (IP externes non connues, ports inhabituels). (3) `windows.cmdline` → examiner les lignes de commande des processus suspects. En quelques minutes, l'analyste a ses premières pistes (IP, processus suspect). Un triage sans résultat **n'innocente pas** la machine. Comparer `windows.pslist` et `windows.psscan` : un processus présent dans le second seulement est terminé, ou caché.

**Workflow 2 — Investigation de process injection (30 minutes) :** quand un processus suspect est identifié. (1) `windows.malware.malfind` (ancien nom : `windows.malfind`) → détecter les régions mémoire avec des permissions suspectes (PAGE_EXECUTE_READWRITE — RWX — est rare pour du code légitime et typique d'injection). Attention aux faux positifs : certains programmes légitimes (JIT compilers comme .NET CLR, navigateurs web) utilisent RWX légitimement. L'analyse doit être contextuelle. (2) `windows.dlllist --pid <PID>` → lister les DLL chargées par le processus suspect — identifier les DLL inhabituelles ou non signées. (3) `windows.handles --pid <PID>` → examiner les handles ouverts (fichiers, clés de registre, mutex — un mutex nommé peut identifier une famille de malware connue). (4) `vol -f memory.raw -o output/ windows.pslist --pid <PID> --dump` → extraire le binaire du processus pour analyse malware.

**Workflow 3 — Extraction de credentials (15 minutes) :** (1) `windows.registry.hashdump` → extraire les hashes NTLM des comptes locaux depuis SAM en mémoire. (2) `windows.registry.lsadump` → extraire les secrets LSA (mots de passe de services, clés DPAPI), et `windows.registry.cachedump` → identifiants de domaine en cache. (3) Recherche de strings caractéristiques de mimikatz (`sekurlsa::logonPasswords`, `sekurlsa::wdigest`) dans le dump pour déterminer si l'attaquant a utilisé mimikatz. (4) Recherche de credentials en clair dans le processus lsass avec `vol -f memory.raw -o output/ windows.memmap --pid <lsass_pid> --dump` puis strings et grep.

> **Du clair dans LSASS n'est pas normal.** Depuis Windows 8.1, WDigest ne garde plus les mots de passe en clair par défaut. En trouver signifie que la valeur `UseLogonCredential` a été mise à 1 : un choix de configuration ancien, ou l'attaquant.[^fo-wdigest] La date de la clé de registre départage. Et si Credential Guard est actif, les empreintes elles-mêmes sont isolées dans un environnement que le dump ne contient pas.

**Workflow 4 — Analyse de rootkit (avancé) :** `windows.modules` → lister les modules kernel chargés. `windows.ssdt` → vérifier la System Service Dispatch Table pour détecter les hooks. `windows.callbacks` → lister les callbacks enregistrés (un rootkit enregistre des callbacks pour intercepter les opérations système). Sur un Windows 64 bits, la protection du noyau rend les hooks de la SSDT rares. Le scénario courant est un **pilote signé mais vulnérable**, chargé pour neutraliser l'EDR : comparer les pilotes présents à une liste de pilotes connus pour être détournés (projet LOLDrivers).

## 17.2 Pagefile et hiberfil comme mémoire fossile

Quand le dump RAM n'a pas été fait à temps (la machine a été redémarrée avant l'intervention forensic), le **pagefile.sys** et le **hiberfil.sys** sont des sources de mémoire « fossile ». Le pagefile contient des pages mémoire qui ont été déplacées vers le disque — elles peuvent contenir des fragments de processus, des credentials, des URLs, et d'autres données. Le hiberfil est un dump mémoire compressé créé lors de l'hibernation — analysable avec Volatility **après conversion** (voir 6.3).

Extraction des strings du pagefile : `strings -a pagefile.sys` pour l'ASCII **et** `strings -a -el pagefile.sys` pour l'Unicode, car chaque commande ne voit qu'un encodage ; puis recherche de patterns (URLs, IP, chemins de fichiers suspects, noms de domaine). La recherche dans le pagefile est moins structurée que l'analyse d'un dump RAM complet (pas de structure de processus), mais elle peut révéler des données critiques quand le dump RAM est indisponible. Depuis Windows 10, une partie des pages est compressée avant d'être écrite : une chaîne absente n'est pas une chaîne qui n'a jamais existé.

## 17.3 YARA rules sur les dumps mémoire

Les règles YARA permettent de scanner le dump mémoire pour détecter des patterns caractéristiques de familles de malware connues.[^yara] Le plugin `windows.vadyarascan` de Volatility exécute des règles YARA sur l'espace mémoire de chaque processus ; `yarascan` parcourt tout le dump. Le moteur lui-même a une nouvelle version, **YARA-X**, réécrite en Rust par la même équipe ; l'ancien YARA ne reçoit plus que des corrections. Les sources de règles YARA : le repository `awesome-yara` sur GitHub, les règles publiées par les éditeurs CTI (Mandiant, CrowdStrike, ESET), et les règles custom créées à partir des IoC spécifiques à l'investigation.

## 17.4 Fil rouge — MUSIC BOX : la mémoire raconte tout

> **🔬 MUSIC BOX — Épisode 15**
>
> Analyse du dump RAM de WKS-RD-047 (32 Go) avec Volatility 3.
>
> **Workflow triage :** `pstree` révèle le processus suspect : `svchost.exe` (PID 7284, PPID 3412 = explorer.exe). Un svchost légitime a toujours `services.exe` comme parent — celui-ci est enfant d'explorer.exe et n'a pas de paramètre `-k`. L'hypothèse : un process hollowing.
>
> **Workflow injection :** `malfind` détecte une section RWX dans l'espace mémoire de PID 7284 contenant du code exécutable. `windows.malware.hollowprocesses` confirme : le code en mémoire ne correspond plus au fichier `svchost.exe` du disque. `netscan` montre que PID 7284 maintient une connexion ESTABLISHED vers `103.xx.xx.xx:443` — le C2. `windows.pslist --dump` extrait le binaire du processus pour analyse malware (Ch.18).
>
> **Workflow credentials :** `hashdump` extrait les hashes NTLM des comptes locaux. La recherche dans le processus `lsass.exe` révèle des credentials en clair pour 8 comptes AD. Mimikatz ne les a pas mis là, il les a lus : la valeur `UseLogonCredential` a été passée à 1 à J-46, la veille du vol, et Credential Guard n'était pas activé. Depuis, chaque personne qui ouvrait une session sur ce poste y laissait son mot de passe. Le compte `svc-backup` (Domain Admin) est parmi eux — confirmation que le credential dumping a réussi.

[^yara]: YARA, [documentation officielle](https://yara.readthedocs.io/en/latest/).
[^fo-wdigest]: Microsoft, [KB2871997 and WDigest](https://learn.microsoft.com/es-es/archive/blogs/kfalde/kb2871997-and-wdigest-part-1) et [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/).

---
