---
title: Chapitre 3 — Lire une alerte
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie I — Comprendre l'alerte
  - index.md
---

## Les dix champs à relever

Avant toute recherche, recopier ces dix informations dans le ticket. Elles suffisent à trancher la majorité des alertes.

| # | Champ | Pourquoi |
|---|---|---|
| 1 | **Date et heure** (avec fuseau) | C'est le T0 de l'enquête. Consoles souvent en UTC, utilisateur en heure locale. |
| 2 | **Machine** | Poste, serveur, contrôleur de domaine : la gravité change. |
| 3 | **Utilisateur** | Standard, administrateur, compte de service. |
| 4 | **Nom de la détection** | Famille, type, mécanisme. |
| 5 | **Module** qui a détecté | Fichier, comportement, réseau, script. |
| 6 | **Chemin complet** du fichier | Indique souvent l'origine à lui seul. |
| 7 | **Hash SHA-256** | L'identifiant qui sert à toutes les recherches. |
| 8 | **Processus à l'origine** et ligne de commande | Qui a écrit ou lancé le fichier. |
| 9 | **Action** prise par l'outil | Bloqué, quarantaine, laissé, échec. |
| 10 | **Première apparition** et nombre de machines | Isolé ou répandu, ancien ou récent. |

![Alerte fictive annotée : l'heure, la machine, l'utilisateur, le nom de détection, le chemin, le processus parent et l'action sont numérotés et commentés](../../../../assets/traiter-les-alertes-de-securite-au-quotidien-anatomie-alerte.webp)

*Anatomie d'une alerte (console et données fictives). Figure : Disruptive Intelligence.*

## Ce que raconte le chemin

| Chemin | Origine probable |
|---|---|
| `C:\Users\<nom>\Downloads\` | Téléchargement par le navigateur |
| `…\AppData\Local\Microsoft\Windows\INetCache\Content.Outlook\` | Pièce jointe ouverte depuis Outlook |
| `…\AppData\Local\Temp\` | Archive ouverte, installateur, ou étape d'une attaque |
| `…\AppData\Local\Google\Chrome\User Data\…\Cache\` | Simple visite d'une page web |
| `E:\`, `F:\` | Clé USB, disque externe, image ISO montée |
| `C:\Users\Public\`, `C:\ProgramData\` | Dossiers accessibles à tous, appréciés des attaquants |
| `\\serveur\partage\` | Partage réseau : l'origine est sur une autre machine |
| `C:\System Volume Information\` | Ancien point de restauration, fichier inactif |
| `C:\Windows\System32\` | Outil système détourné, ou intrusion déjà avancée |

## Lire un nom de détection

Microsoft suit la convention CARO : `Type:Plateforme/Famille.Variante!suffixe`.[^c3-caro] Les autres éditeurs ont leurs propres formes, mais les mêmes mots reviennent.

```text
Trojan:Win32/Exemple.AB!MTB
  │      │       │    │  └─ suffixe : mécanisme de détection
  │      │       │    └──── variante
  │      │       └───────── famille
  │      └───────────────── plateforme : Win32, MSIL (.NET), O97M (Office), JS, HTML…
  └──────────────────────── type
```


| Mot dans le nom | Ce qu'il faut craindre | Réflexe |
|---|---|---|
| **Trojan**, Downloader, Dropper | Un maillon qui en amène un autre | Chercher la suite de la chaîne |
| **PWS**, Stealer, Spy | Vol de mots de passe et de cookies | Chapitre 27, penser aux comptes |
| **Backdoor**, RAT | Prise de contrôle à distance | Isoler, chapitre 23 |
| **Ransom** | Chiffrement | Chapitre 29, tout de suite |
| **HackTool** | Outil offensif, crack ou outil d'administrateur | Qui, pourquoi, avec quel accord |
| **PUA**, PUP, Adware | Logiciel indésirable | Chapitre 24 |
| **Phish**, HTML | Page de vol d'identifiants | Chapitre 32 |
| **Behavior** | Un programme agissait | Il y a eu exécution |
| **Gen**, Heur, ML, Susp | Détection générique ou par ressemblance | Le doute est permis : vérifier le fichier |

Le nom donne une piste, jamais une preuve. Un même fichier peut porter dix noms chez dix éditeurs.

## Lire l'action, puis réagir

Le vocabulaire change d'un produit à l'autre. Ce qui compte : **le fichier est-il encore là, a-t-il tourné ?**

| Action affichée | Traduction | Que faire |
|---|---|---|
| Quarantaine, supprimé, nettoyé, *Cleaned by deletion* | Le fichier est neutralisé | Chercher l'origine et vérifier l'absence d'exécution |
| Bloqué, *Access denied* | L'accès a été refusé, le fichier peut **rester sur le disque** | Vérifier sa présence, le supprimer |
| *Left alone*, *No action*, autorisé, journalisé | **Rien n'a été fait** | Traiter comme une menace active |
| Échec, redémarrage requis | Nettoyage incomplet | Redémarrer, relancer une analyse, contrôler |
| Détecté seulement (EDR) | L'EDR observe, il n'a pas bloqué | Reconstituer ce qui s'est passé |

Dans le journal de Microsoft Defender, l'événement **1116** signale la détection et le **1117** l'action. Une action `Allow` ou `No action` dans un 1117 ne remédie à rien. Les événements **1118** et **1119** signalent un échec.[^c3-mdav] Symantec distingue de la même façon *Left alone* et *Access denied* des vraies suppressions.[^c3-sep]

```powershell
# Détections et actions de Microsoft Defender sur les 30 derniers jours
Get-WinEvent -FilterHashtable @{
  LogName   = 'Microsoft-Windows-Windows Defender/Operational'
  Id        = 1116,1117,1118,1119
  StartTime = (Get-Date).AddDays(-30)
} | Select-Object TimeCreated, Id, Message | Format-List
```


Journal : `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Windows Defender%4Operational.evtx`

[^c3-caro]: Microsoft, [How Microsoft names malware](https://learn.microsoft.com/en-us/defender-xdr/malware-naming)
[^c3-mdav]: Microsoft, [Review event logs and error codes to troubleshoot issues with Microsoft Defender Antivirus](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
[^c3-sep]: Broadcom, [Action field values for Endpoint Protection](https://knowledge.broadcom.com/external/article/151266/action-field-values-for-endpoint-protect.html)
