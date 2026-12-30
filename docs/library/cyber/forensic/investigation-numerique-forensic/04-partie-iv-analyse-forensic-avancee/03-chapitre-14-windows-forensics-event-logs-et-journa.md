---
title: 'Chapitre 14 — Windows forensics : Event Logs et journaux d''audit'
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie IV — Analyse forensic avancée
  - index.md
---

*Ce chapitre est le référentiel de l'interprétation des Event Logs Windows pour le forensic. Il ne répète pas les artefacts de registre (Ch.12) ni les artefacts d'activité utilisateur (Ch.13) — il se concentre sur ce que les journaux d'audit racontent, comment les lire, et comment les corréler.*

## 14.1 Architecture des Event Logs Windows

Les Event Logs Windows sont stockés au format `.evtx` (XML binaire) dans `C:\Windows\System32\winevt\Logs\`. Chaque fichier correspond à un canal (channel) : `Security.evtx` (authentification, audit de sécurité — la source la plus importante pour le forensic), `System.evtx` (services, pilotes, erreurs système), `Application.evtx` (événements applicatifs), et de nombreux canaux spécialisés (`Microsoft-Windows-PowerShell/Operational`, `Microsoft-Windows-Sysmon/Operational`, `Microsoft-Windows-TerminalServices-RemoteConnectionManager/Operational`, etc.).

La **rotation** des Event Logs est configurée par taille maximale (par défaut : 20 Mo sur un poste, ce qui est insuffisant pour une investigation — les événements les plus anciens sont écrasés quand le fichier est plein). Sur un DC actif avec la configuration par défaut, le Security log peut tourner en quelques heures. La recommandation forensic readiness (Ch.27) est d'augmenter la taille à 1 Go minimum sur les serveurs et de centraliser les logs dans un SIEM.

La **collecte** et le **parsing** avec EvtxECmd (Eric Zimmerman) sont la méthode de référence : `EvtxECmd.exe -f Security.evtx --csv output/ --csvf security_parsed.csv`. Le résultat est un CSV structuré analysable dans Timeline Explorer, avec chaque Event ID parsé en colonnes exploitables.

Des outils complémentaires accélèrent l'analyse. **Chainsaw** (WithSecure, open source) applique des règles Sigma sur les Event Logs pour détecter automatiquement les patterns d'attaque. **Hayabusa** (open source, japonais) offre une détection similaire basée sur Sigma avec un focus sur la vitesse. Pour un premier tri, l'un des deux suffit : quelques minutes pour des centaines de fichiers. Une règle Sigma qui ne se déclenche pas ne prouve rien si l'audit correspondant n'était pas activé : `auditpol /get /category:*`, ou la ruche SECURITY, dit ce qui l'était.

## 14.2 Event IDs critiques pour le forensic — interprétation détaillée

Plutôt qu'une simple liste, chaque Event ID est expliqué avec son contexte, son contenu, son interprétation forensic, et ses faux positifs.[^evt-ms]

| Event ID | Journal | En une ligne |
|---|---|---|
| **4624** | Security | Authentification réussie (+ type de logon) |
| **4625** | Security | Échec d'authentification (+ sub-status) |
| **4648** | Security | Logon avec credentials explicites |
| **4662** | Security (DC) | Opération sur un objet AD (GUID de réplication = DCSync possible) |
| **4663, 5145** | Security | Accès à un fichier, à un partage (si audit activé) |
| **4672** | Security | Privilèges spéciaux (admin) attribués au logon |
| **4688** | Security | Création de processus (+ ligne de commande si GPO) |
| **7045 / 4697** | System / Security | Service installé |
| **4698** | Security | Tâche planifiée créée |
| **4768, 4771** | Security (DC) | Ticket initial Kerberos demandé, échec de pré-authentification |
| **4769** | Security (DC) | Ticket de service Kerberos demandé (RC4 ou volume anormal = Kerberoasting) |
| **4776** | Security (DC) | Authentification NTLM validée |
| **4720, 4728, 4732, 4756** | Security | Compte créé, ajout à un groupe |
| **5136** | Security (DC) | Objet AD modifié (si audit activé) |
| **4104** | PowerShell/Operational | Contenu d'un bloc de script |
| **1102 / 104** | Security / System | Journal Security effacé / autre journal effacé |

### 4624 — Successful Logon

```text
Security
→ 4624
→ Successful Logon
```


- Enregistre chaque authentification réussie, avec le **type de logon**.
- Types pertinents pour le forensic :
    - **Type 2** (Interactive) : session ouverte devant la machine, ou sur la console d'une VM ;
    - **Type 3** (Network) : accès à un partage réseau, authentification WMI ou PsExec ;
    - **Type 7** (Unlock) : déverrouillage de session ;
    - **Type 9** (NewCredentials) : `runas /netonly`, et **pass-the-hash** avec mimikatz ;
    - **Type 10** (RemoteInteractive) : RDP ;
    - **Type 11** (CachedInteractive) : session avec identifiants en cache, contrôleur injoignable.
- Contient :
    - le nom du compte et le domaine ;
    - l'adresse IP source (pour les logons réseau) ;
    - le processus d'authentification (NTLM vs Kerberos).

```text
4624 Type 3
+
IP inconnue
+
compte de service
+
3 h du matin
→ indicateur de mouvement latéral
```


### 4625 — Failed Logon

```text
Security
→ 4625
→ Failed Logon
```


- Enregistre les échecs d'authentification.
- Volume élevé de 4625, comptes variés, même source → **password spraying** ou **brute force**.
- Le **sub-status code** précise la raison de l'échec :
    - `0xC0000064` : compte inexistant ;
    - `0xC000006A` : mot de passe incorrect ;
    - `0xC0000234` : compte verrouillé.

### 4648 — Logon with Explicit Credentials

```text
Security
→ 4648
→ Logon with Explicit Credentials
```


- Un processus s'authentifie avec des credentials **différentes de celles de la session en cours** :
    - `runas` ;
    - PsExec avec `-u`.
- Le **pass-the-hash**, lui, se voit surtout par un 4624 de **type 9** avec le processus `seclogo` sur la machine source, et par une authentification NTLM inhabituelle sur la destination.
- Indice de **mouvement latéral** : l'événement donne le compte utilisé **et** le serveur visé. Faux positifs : tâches planifiées, administrateurs qui changent de compte.

### 4672 — Special Privileges Assigned

```text
Security
→ 4672
→ Special Privileges Assigned
```


- Attribution de privilèges sensibles lors d'un logon. Suit chaque 4624 d'un compte administrateur ou de `SYSTEM` : l'événement est très fréquent.
- Il devient intéressant pour un **compte qui ne devrait pas en avoir**, ou un compte à privilèges sur une machine inattendue. Se relie au 4624 par l'identifiant de session (`Logon ID`).

### 4688 — Process Creation

```text
Security
→ 4688
→ Process Creation
```


- Création d'un processus, avec le nom de l'exécutable.
- Ligne de commande complète **si** la journalisation est activée : GPO `Process Creation → Include command line`.
- L'Event ID le plus riche pour le forensic d'exécution : la ligne de commande révèle exactement ce que l'attaquant a tapé.
- Sans cette GPO, le 4688 est beaucoup moins informatif.

### 7045 — Service Installed

```text
System
→ 7045
→ Service Installed
```


- Installation d'un nouveau service.
- PsExec crée un service **PSEXESVC**.
- Les malwares installent souvent des services pour la persistence.
- Mérite investigation :
    - nom de service inhabituel ;
    - chemin d'exécutable dans un répertoire temporaire ;
    - service de type pilote noyau (`0x1`) déposé dans un dossier utilisateur : possible pilote vulnérable utilisé pour couper l'EDR.

### 4698 — Scheduled Task Created

```text
Security
→ 4698
→ Scheduled Task Created
```


- Création d'une tâche planifiée : mécanisme de persistence courant.
- Le contenu inclut le **XML de la tâche** : action exécutée, déclencheur, compte utilisé.

### 4769 — Kerberos Service Ticket Requested

```text
Security (DC)
→ 4769
→ Kerberos Service Ticket Requested
```


- Avec **encryption type `0x17` (RC4)** : signature du **Kerberoasting**.
- Volume élevé de 4769 RC4 depuis une seule machine → l'attaquant demande des TGS pour craquer les mots de passe des comptes de service.
- Depuis [les mises à jour d'avril 2026](https://support.microsoft.com/kb/5073381), les contrôleurs de domaine n'émettent plus de ticket RC4 par défaut. Un 4769 en RC4 devient rare, donc plus suspect (ou signe d'un compte configuré en RC4). Chercher aussi l'**AES** (`0x11`, `0x12`) : une même machine qui demande des tickets pour beaucoup de comptes de service en peu de temps.
- Détail au Ch.20 (AD forensics).

### 1102 — Security Log Cleared

```text
Security
→ 1102
→ Security Log Cleared
```


- Effacement du Security Event Log : ironiquement, l'acte de nettoyage produit lui-même un événement.

- **Dans l'autre sens** : des numéros d'enregistrement (`EventRecordID`) manquants signalent une suppression sélective.
- Indicateur d'**anti-forensics**.
- Si les logs sont centralisés dans un SIEM, les événements antérieurs au clearing sont préservés.
- L'effacement d'un **autre** journal (System, PowerShell…) laisse un événement **104** dans System.
- Un attaquant peut aussi arrêter le service de journalisation ou suspendre ses threads, sans aucun 1102. Le signe est alors un **trou** : numéros d'enregistrement qui se suivent, mais heures qui sautent.

### Sysmon Event IDs (si Sysmon est déployé)

```text
Sysmon
→ Microsoft-Windows-Sysmon/Operational
```


- **Event 1** (Process Creation) : plus détaillé que 4688 — hash du binaire, ligne de commande complète, processus parent.
- **Event 3** (Network Connection) : quel processus se connecte à quelle IP.
- **Event 7** (Image Loaded) : DLL chargées par un processus.
- **Event 10** (Process Access) : accès à LSASS.
- **Event 11** (File Create) : fichiers créés.
- **Event 22** (DNS Query) : résolutions DNS par processus.
- **Event 2** (File creation time changed) : une date de création modifiée, donc le timestomping vu en direct.
- **Event 25** (Process Tampering) : hollowing et techniques proches.

> Sysmon transforme la visibilité forensic d'une machine Windows : son déploiement est la recommandation de forensic readiness la plus impactante.

> **Sysmon est désormais dans Windows.** Depuis début 2026, Windows 11 et Windows Server 2025 le proposent comme fonctionnalité facultative, à activer. Il ne cohabite pas avec la version Sysinternals : désinstaller l'une avant d'activer l'autre.[^fo-sysmon] Sans fichier de configuration adapté, il produit peu, ou trop.

## 14.3 Corrélation des Event Logs entre machines

Reconstituer le mouvement latéral exige de corréler les Event Logs de plusieurs machines, et de lire les deux côtés. La machine source montre l'intention : des identifiants explicites utilisés vers un autre serveur, et l'outil lancé. La machine de destination montre l'effet : une ouverture de session, puis un service ou un processus créé.

| | Machine source | Machine destination |
|---|---|---|
| **Compte** | 4648, 4624 type 9 | 4624 type 3 ou 10, 4672 |
| **Outil** | Prefetch, 4688 | 7045, 4688, 5140 et 5145 |
| **Lien** | Nom du serveur visé | IP ou nom de la source |

Trois clés pour relier les lignes : l'**heure** en UTC, le **compte**, et l'**adresse source**. Sur une même machine, le `Logon ID` relie l'ouverture de session (4624), les privilèges (4672), les processus (4688) et la fermeture (4634, 4647). Il change à chaque redémarrage et n'a aucun sens d'une machine à l'autre.

## 14.4 Fil rouge — MUSIC BOX : les Event Logs racontent l'histoire

> **🔬 MUSIC BOX — Épisode 13**
>
> L'analyse des Event Logs de DC01 (parsés avec EvtxECmd + Chainsaw) révèle la séquence de la compromission AD.
>
> J-45 : série de 4769 (Kerberos TGS) avec encryption type RC4 depuis WKS-RD-047 pour 12 comptes de service — **Kerberoasting confirmé**. Le compte `svc-backup` avait un SPN et un mot de passe faible (`NovaPharma2024!`, cracké en 2h).
>
> J-30 : 4624 type 3 depuis WKS-RD-047 avec le compte `svc-backup` (domain admin) — première utilisation du compte compromis pour le mouvement latéral.
>
> J-14 : 4662 avec les GUID de réplication (`1131f6ad-...`) par le compte `svc-backup`, qui n'est pas un contrôleur de domaine. Le 4662 ne donne pas la machine d'origine : il faut reprendre son `SubjectLogonId` et retrouver le 4624 correspondant, venu de WKS-RD-047. **DCSync confirmé**. Tous les hashes NTLM du domaine sont à considérer comme compromis, y compris celui de `krbtgt`.
>
> J-1, 03h42 : **1102 — Security Log cleared** sur DC01. L'attaquant a effacé le Security Log. Mais les événements antérieurs au clearing sont préservés dans le SIEM Splunk de NovaPharma — l'anti-forensics a échoué grâce à la centralisation des logs.

[^evt-ms]: Microsoft, [événements à surveiller dans Active Directory (annexe L)](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor).
[^fo-sysmon]: Microsoft, [Sysmon intégré à Windows](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/overview).

---
