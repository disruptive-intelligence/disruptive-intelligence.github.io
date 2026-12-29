---
title: Chapitre 43 — Lire un journal brut, ligne par ligne
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Le SIEM découpe les journaux pour vous, leur donne de jolis noms de colonnes et cache le reste. Savoir lire l'original permet de comprendre ce qu'il montre, et de voir ce qu'il a perdu en route.*

## 43.1 Une connexion Windows (4624)

Sur une machine Windows, les journaux se lisent dans l'**Observateur d'événements** :

![Observateur d'événements Windows : arborescence des journaux à gauche, liste des événements au centre](../../../../assets/analyste-soc-observateur-evenements.webp)

*L'Observateur d'événements. À gauche, « Journaux Windows » contient Security et System ; Sysmon et PowerShell sont sous « Journaux des applications et des services ». L'onglet *Détails* donne le XML. Capture : RedomeID, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Berkas_Log_Windows.png), CC BY-SA 4.0, recadrée.*

Derrière la présentation, chaque événement est un petit document structuré. Voici l'essentiel d'une connexion réussie :

```xml
<EventID>4624</EventID>
<TimeCreated SystemTime="2026-11-16T07:26:18.114Z"/>
<Computer>SRV-FIC</Computer>
<Data Name="SubjectUserName">SRV-FIC$</Data>
<Data Name="TargetUserName">mainten</Data>
<Data Name="TargetLogonId">0x8f21c4</Data>
<Data Name="LogonType">10</Data>
<Data Name="AuthenticationPackageName">Negotiate</Data>
<Data Name="WorkstationName">SRV-FIC</Data>
<Data Name="IpAddress">198.51.100.45</Data>
```


Chaque champ répond à une question, à condition de ne pas les lire dans le désordre :

| Champ | Lecture |
|---|---|
| `SystemTime` | Le `Z` final veut dire UTC : 08:26 à Paris en hiver |
| `Computer` | La machine qui **reçoit** la connexion |
| `Subject…` | Celui qui **demande** : souvent le système |
| `Target…` | Le compte qui **se connecte** : c'est lui qui compte |
| `LogonType` 10 | Bureau à distance |
| `TargetLogonId` | Le fil à suivre dans les autres événements |
| `IpAddress` | D'où il vient |

**L'erreur classique** : confondre `Subject` et `Target`. Le premier est souvent le compte de la machine elle-même, qui a simplement demandé au système d'ouvrir la session. Le second est la personne, ou l'attaquant. Un débutant qui lit la première ligne conclut que « SRV-FIC$ s'est connecté », et passe à côté de `mainten`.

Lu correctement, cet événement dit : à 08 h 26, heure de Paris, le compte `mainten` a ouvert une session de Bureau à distance sur SRV-FIC, depuis l'adresse `198.51.100.45`. Une phrase complète, avec un sujet, un verbe et une heure : c'est ce que l'on cherche à obtenir de chaque ligne.

## 43.2 Un processus Sysmon (1)

Le même exercice, avec un processus. Que raconte cet événement ?

```text
UtcTime: 2026-11-16 07:20:44.518
ProcessGuid: {5f3c9a1e-1b2c-6a11-0a00-000000001f00}
Image: C:\Windows\System32\net.exe
CommandLine: net user mainten P****** /add
User: AUTORITE NT\Système
IntegrityLevel: System
Hashes: SHA256=…
ParentImage: C:\Windows\System32\cmd.exe
ParentCommandLine: cmd.exe
```


**Quoi** : la création d'un compte nommé `mainten`. **Qui** : le compte système, donc avec tous les droits. C'est déjà étrange, car un administrateur humain utiliserait son propre compte. **D'où** : un `cmd.exe`, ce qui n'explique rien. Il faut donc remonter **son** parent, et recommencer jusqu'à trouver un programme dont la présence a un sens. Dans l'exercice du chapitre 51, cette remontée mène à PsExec.

On remarque enfin le mot de passe, masqué ici par des astérisques. Dans un vrai journal, il serait écrit en toutes lettres. C'est une bonne raison de protéger l'accès au SIEM.

## 43.3 Une requête web

Un serveur web écrit une ligne par requête. Elle est dense, mais toujours dans le même ordre :

```text
203.0.113.77 - - [16/Nov/2026:21:14:52 +0100] "POST /fichiers/logo.php HTTP/1.1" 200 54 "-" "python-requests/2.32"
```


| Morceau | Lecture |
|---|---|
| `203.0.113.77` | Client, ou proxy devant le serveur |
| `+0100` | Heure locale : 20:14:52 UTC |
| `POST /fichiers/logo.php` | Des données envoyées à un **programme** dans un dossier de fichiers déposés |
| `200` | Le serveur a répondu normalement |
| `54` | Taille de la réponse |
| `"-"` | Aucune page d'origine |
| `python-requests` | Un script, pas un navigateur |

Rassemblés, ces éléments forment une histoire peu rassurante : un script envoie des données à un programme PHP, rangé dans un dossier qui ne devrait contenir que des images et des documents, et le serveur répond normalement. Le chapitre 52 raconte la suite.

## 43.4 Un pare-feu

Une ligne de pare-feu dit peu de choses, mais elle les dit sans détour :

```text
date=2026-11-16 time=06:40:12 action=accept srcip=198.51.100.45 dstip=203.0.113.200 dstport=443 sentbyte=12884901888 rcvdbyte=1048576 duration=5400
```


`accept` signifie que la connexion a été **autorisée** ; ce mot est souvent lu trop vite, comme s'il voulait dire « vérifiée ». `sentbyte` donne 12 Go **envoyés**, et `rcvdbyte` 1 Mo reçu. Le déséquilibre est l'information principale : une navigation ordinaire reçoit beaucoup et envoie peu, alors qu'ici c'est l'inverse. Quelqu'un a envoyé des données.

Il manque pourtant une chose : le **fuseau horaire**. La ligne annonce 06 h 40 sans dire de quel pays. On le cherche dans la configuration de l'équipement, on ne le devine pas.

## 43.5 Une connexion Entra ID

Dans le cloud, les champs sont plus nombreux et plus trompeurs. Voici une connexion réussie, dont tous les indicateurs sembleraient au vert dans un tableau de bord :

| Champ | Valeur | Lecture |
|---|---|---|
| `ResultType` | `0` | Réussie |
| `AuthenticationRequirement` | `multiFactorAuthentication` | MFA exigée |
| `AuthenticationDetails` | `Previously satisfied` | MFA **non redemandée** : un jeton l'attestait déjà |
| `DeviceDetail` | vide | Appareil inconnu |
| `IPAddress` | jamais vue | À comparer aux 30 derniers jours |

Le deuxième champ dit que la MFA était exigée, et le troisième qu'elle n'a **pas** été redemandée, parce qu'un jeton l'attestait déjà. Pris séparément, chacun est banal. Ensemble, un jeton existant, un appareil inconnu et une adresse nouvelle forment les trois signes d'une session volée.

## 43.6 Exercice immédiat, sur votre propre PC

Il n'est pas nécessaire d'attendre le laboratoire pour commencer. Les commandes suivantes ne font que **lire** les journaux de votre propre ordinateur. La première liste les services installés récemment :

```powershell
Get-WinEvent -FilterHashtable @{LogName='System'; Id=7045; StartTime=(Get-Date).AddDays(-30)} |
    Select-Object TimeCreated,
        @{n='Service';e={$_.Properties[0].Value}},
        @{n='Programme';e={$_.Properties[1].Value}}
```


La plupart des noms vous diront quelque chose : pilotes, navigateur, antivirus. Pour chacun de ceux que vous ne reconnaissez pas, cherchez le programme indiqué dans la seconde colonne. C'est, en miniature, le travail d'un analyste.

Cette commande lit les valeurs par leur position, ce qui devient vite pénible. La petite fonction suivante les affiche toutes **par leur nom** :

```powershell
function ConvertFrom-Evenement {
    param([Parameter(ValueFromPipeline)]$Evenement)
    process {
        $ligne = [ordered]@{ Heure = $Evenement.TimeCreated; Id = $Evenement.Id }
        ([xml]$Evenement.ToXml()).Event.EventData.Data |
            ForEach-Object { if ($_.Name) { $ligne[$_.Name] = $_.'#text' } }
        [pscustomobject]$ligne
    }
}
Get-WinEvent -FilterHashtable @{LogName='System'; Id=7045} -MaxEvents 5 | ConvertFrom-Evenement
```


Dans un PowerShell **administrateur**, on peut ensuite essayer le journal Security, et regrouper les connexions par type et par compte :

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} -MaxEvents 200 |
    ConvertFrom-Evenement |
    Group-Object LogonType, TargetUserName |
    Sort-Object Count -Descending |
    Select-Object Count, Name
```


Le résultat surprend presque toujours. Le compte système et le type 5 dominent très largement, et votre propre connexion est perdue au milieu. Voilà pourquoi un SIEM sans filtre est illisible, et pourquoi connaître la normale est un préalable à tout le reste.

---
