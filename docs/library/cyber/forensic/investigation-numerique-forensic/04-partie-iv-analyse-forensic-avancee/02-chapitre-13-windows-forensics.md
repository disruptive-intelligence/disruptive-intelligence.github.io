---
title: Chapitre 13 — Windows forensics
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie IV — Analyse forensic avancée
  - index.md
---

activité utilisateur, navigateur et mouvement latéral

*Ce chapitre couvre ce que l'utilisateur (ou l'attaquant se faisant passer pour l'utilisateur) a fait sur la machine : quels fichiers ont été accédés, quels dossiers ont été navigués, quels sites ont été visités, et comment l'attaquant s'est déplacé vers d'autres machines.*

## 13.1 Artefacts d'activité utilisateur

**ShellBags** (stockés dans NTUSER.DAT et UsrClass.dat) : enregistrent chaque dossier navigué dans l'explorateur Windows, avec les dates d'accès et les préférences d'affichage — même si le dossier a été supprimé depuis, la trace persiste dans les ShellBags. Pour le forensic, ils révèlent les répertoires explorés par l'attaquant (partages réseau, dossiers sensibles, lecteurs USB). Outil : **SBECmd** — `SBECmd.exe -d "C:\Users\JMallet" --csv output/`.

**LNK files** (raccourcis, `.lnk`, dans `C:\Users\<user>\AppData\Roaming\Microsoft\Windows\Recent\`) : créés automatiquement quand un fichier est ouvert. Chaque fichier .lnk contient le chemin complet du fichier cible (y compris les chemins réseau UNC — `\\SRV-RD-01\projets\`), le volume d'origine (nom du volume, numéro de série — identifie les clés USB), les timestamps MAC du fichier cible, et la taille du fichier. Outil : **LECmd** — `LECmd.exe -d "C:\Users\JMallet\AppData\Roaming\Microsoft\Windows\Recent" --csv output/`.

**Jump Lists** (dans `C:\Users\<user>\AppData\Roaming\Microsoft\Windows\Recent\AutomaticDestinations\`) : listes de fichiers récemment ouverts par application. Chaque application a son propre fichier Jump List, identifié par un AppID. Les Jump Lists contiennent les mêmes informations que les LNK files mais organisées par application. Outil : **JLECmd** — `JLECmd.exe -d "AutomaticDestinations" --csv output/`.

**UserAssist** (dans NTUSER.DAT, clé `Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist`) : enregistre les programmes exécutés via l'interface graphique (GUI) avec un compteur d'exécutions et le dernier timestamp. Les données sont encodées en ROT13 (obfuscation triviale, pas du chiffrement).

**Artefacts récents de Windows 11 :**

| Artefact | Emplacement | Ce qu'il apporte |
|---|---|---|
| **Onglets du Bloc-notes** | `%LOCALAPPDATA%\Packages\Microsoft.WindowsNotepad_8wekyb3d8bbwe\LocalState\TabState\` | Le texte d'onglets jamais enregistrés |
| **Index de recherche** | `C:\ProgramData\Microsoft\Search\Data\Applications\Windows\` | Noms, dates et parfois extraits de fichiers supprimés. Base SQLite (`Windows.db`) et non plus ESE |
| **Recall** (PC Copilot+) | Base `ukg.db`, chiffrée | Captures d'écran indexées. Désactivé par défaut en entreprise |
| **Chronologie** (`ActivitiesCache.db`) | Profil utilisateur | Résiduel : utile surtout sur Windows 10 |

L'analyse de Kaspersky détaille ces formats.[^fo-win11-user]

## 13.2 Browser forensics

Les navigateurs web sont une source d'évidence massive et souvent sous-exploitée. Chrome, Firefox, et Edge stockent leurs données dans des bases SQLite accessibles dans le profil utilisateur.

**Chrome** (`C:\Users\<user>\AppData\Local\Google\Chrome\User Data\Default\`) : `History` (historique de navigation et de téléchargements), `Network\Cookies` (cookies de session — révèlent les services cloud ouverts depuis ce profil), `Login Data` (credentials enregistrés — chiffrés avec DPAPI), `Web Data` (formulaires auto-remplies), `Preferences` (extensions installées — certaines extensions peuvent être malveillantes), `Favicons` (icônes des sites visités — preuve de visite même si l'historique a été effacé). Outil de parsing : **Hindsight** (open source) — `hindsight.py -i "C:\Users\JMallet\AppData\Local\Google\Chrome\User Data\Default" -o output/`.

**Firefox** (`C:\Users\<user>\AppData\Roaming\Mozilla\Firefox\Profiles\<profile>\`) : `places.sqlite` (historique et favoris), `cookies.sqlite`, `formhistory.sqlite`, `logins.json` + `key4.db` (credentials). **Edge** (Chromium-based) utilise la même structure que Chrome mais dans un chemin différent.

L'historique de navigation peut révéler la préparation de l'attaque (l'attaquant a recherché des informations sur l'infrastructure de NovaPharma depuis le poste compromis), l'accès à des services de transfert de fichiers (mega.nz, transfer.sh), ou la consultation de forums underground.

**Les limites** de ces artefacts doivent apparaître dans l'analyse. Chrome ne garde l'historique que **90 jours**, Firefox plus longtemps, selon la taille. Depuis 2024, Chrome lie aussi le chiffrement des cookies à l'application elle-même (*App-Bound Encryption*) : la clé DPAPI de l'utilisateur ne suffit plus hors ligne.

Un profil synchronisé contient des visites faites **sur un autre appareil**. On vérifie donc l'origine avant de dire « l'utilisateur a consulté ce site depuis ce poste ». La navigation privée, elle, laisse peu de traces dans le profil ; il faut chercher dans la mémoire, le cache DNS, le proxy et l'EDR.

Les **extensions** méritent un examen à part : une extension malveillante lit les pages et les cookies sans aucun exécutable sur le disque.

## 13.3 Artefacts de mouvement latéral

Le mouvement latéral est la progression de l'attaquant d'un système à un autre au sein du réseau. Chaque technique de mouvement latéral laisse des artefacts spécifiques — tant sur la machine source que sur la machine destination.

**PsExec** : sur la machine destination, PsExec crée un service temporaire `PSEXESVC` (visible dans les Event Logs : Event ID 7045 — installation de service). Le binaire `PSEXESVC.exe` est copié dans `C:\Windows\` (visible dans la MFT et potentiellement dans le Prefetch). L'Event Log Security montre une authentification réseau (4624 type 3) suivie d'un accès au partage ADMIN$ (Event ID 5140). Sur la machine source, le Prefetch de `PSEXEC.EXE` confirme l'exécution avec le timestamp.

Depuis PsExec 2.30, un fichier `PSEXEC-<machine source>-<code>.key` est aussi créé dans `C:\Windows\` : il donne directement le nom de la machine d'où vient l'attaque. Le nom du service peut être changé (option `-r`), et des outils comme Impacket utilisent un nom aléatoire : chercher le **schéma** (4624 type 3, ADMIN$, 7045), pas le nom.

**RDP** : les connexions RDP laissent des traces riches. Sur la machine destination : Event IDs 21/22/25 dans le canal `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` (ouverture de session, démarrage du shell, reconnexion), Event ID 1149 dans `Microsoft-Windows-TerminalServices-RemoteConnectionManager/Operational` (connexion réseau RDP reçue), et Event ID 4624 type 10 (logon RDP) dans Security. Avec l'authentification au niveau du réseau (NLA), un 4624 **type 3** précède le type 10 ; une reconnexion à une session existante donne un **type 7**. L'événement 1149 signifie que la connexion réseau a abouti, pas qu'une session s'est ouverte. Sur la machine source : les clés registre `HKCU\Software\Microsoft\Terminal Server Client\Default` et `…\Servers` (avec le nom de compte utilisé) et les fichiers `.rdp` dans le profil listent les connexions RDP récentes, et le **RDP Bitmap Cache** (`C:\Users\<user>\AppData\Local\Microsoft\Terminal Server Client\Cache\`) contient des fragments visuels de la session RDP — potentiellement des captures d'écran de ce que l'attaquant a vu. L'outil **bmc-tools** ou **rdpieces** peut reconstituer des images à partir du cache bitmap.

**WMI** (Windows Management Instrumentation) : l'exécution de commandes à distance via WMI est plus discrète que PsExec. Les traces : Event ID 4688 (création de processus) avec `wmiprvse.exe` comme parent sur la machine destination, et les logs WMI dans `Microsoft-Windows-WMI-Activity/Operational`.

**WinRM / PowerShell Remoting** : sur la destination, `wsmprovhost.exe` comme parent, 4624 type 3, événements 91 et 168 dans `Microsoft-Windows-WinRM/Operational`, et le contenu des scripts en 4104. Sur la source, l'événement 6 du même journal.

**Outils d'administration à distance** (AnyDesk, TeamViewer, ScreenConnect…) : très utilisés par les attaquants, car signés et souvent autorisés. Leurs propres journaux texte, dans `C:\ProgramData\` ou le profil, donnent les identifiants et adresses distants.

**SMB / Accès aux partages réseau** : Event IDs 5140 (accès à un partage) et 5145 (vérification d'accès à un fichier/dossier partagé — plus granulaire, nécessite l'activation de l'audit des partages). Ces événements sont essentiels pour tracer quels fichiers l'attaquant a accédé sur les serveurs de fichiers.

**Artefacts USB** : les connexions USB sont tracées dans le registre (SYSTEM\CurrentControlSet\Enum\USBSTOR), dans les logs PnP (Event ID 20001, 20003), et dans `C:\Windows\inf\setupapi.dev.log`. Ces artefacts identifient le type de périphérique, son numéro de série, les dates de première et dernière connexion — essentiels dans les investigations d'insider threat.

## 13.4 Fil rouge — MUSIC BOX : mouvement latéral détecté

> **🔬 MUSIC BOX — Épisode 12**
>
> L'analyse des artefacts de mouvement latéral de WKS-RD-047 révèle les connexions vers d'autres machines.
>
> **LNK files (LECmd) :** 15 fichiers .lnk pointent vers des chemins réseau `\\SRV-RD-01\projets\molecule-np427\` — l'attaquant a navigué dans les fichiers de recherche depuis le poste compromis.
>
> **RDP et SSH :** la clé `Terminal Server Client\Servers` du profil compromis montre une connexion vers `DC01` (le contrôleur de domaine). Vers `SRV-RD-01` (serveur Linux), l'attaquant est passé par SSH avec PuTTY, dont le Prefetch confirme l'exécution.
>
> **PsExec :** le Prefetch confirme l'exécution de PsExec sur WKS-RD-047. Les Event Logs de DC01 (collectés au Ch.8) montrent la création du service PSEXESVC (Event ID 7045) à J-14. Le même jour a lieu le DCSync. Les deux faits sont voisins mais distincts : un DCSync se lance **à distance**, depuis le poste, sans rien exécuter sur le contrôleur. PsExec a servi à autre chose, sans doute à préparer l'effacement du journal.

[^fo-win11-user]: Kaspersky, [What makes Windows 11 interesting from a digital forensics perspective](https://securelist.com/forensic-artifacts-in-windows-11/117680/), 2025.

---
