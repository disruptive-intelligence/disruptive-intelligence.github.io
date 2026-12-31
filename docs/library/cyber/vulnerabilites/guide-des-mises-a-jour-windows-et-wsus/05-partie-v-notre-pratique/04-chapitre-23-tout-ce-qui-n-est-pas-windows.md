---
title: Chapitre 23 — Tout ce qui n'est pas Windows
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie V — Notre pratique
  - index.md
---

Office, .NET, logiciels tiers, pilotes, firmware

> 🧱 **Les bases**
>
> - Un **logiciel tiers** est un programme qui ne vient pas de Microsoft : lecteur PDF, navigateur, client VPN, outil métier.
> - Un **pilote** (*driver*) fait le lien entre Windows et un matériel. Il s'exécute au plus près du noyau : un défaut peut arrêter la machine.
> - Un **firmware** est le logiciel intégré à un matériel (carte mère, disque, carte réseau). L'**UEFI** est celui de la carte mère.

Un parc dont toutes les cumulatives sont installées peut rester très vulnérable. Une grande partie de ce qui s'exécute sur un poste n'est pas livrée par Windows Update, et WSUS n'en dit rien : pour lui, ces logiciels n'existent pas. Le chapitre fait le tour de ces angles morts et propose, pour chacun, un canal et un responsable.

## 23.1 La carte des canaux

| Composant | Canal de mise à jour | WSUS seul ? |
|---|---|---|
| Windows, .NET Framework, Defender, Edge | Microsoft Update | oui |
| .NET moderne (10, 11) | Microsoft Update, ou l'éditeur de l'application | oui, un produit par version |
| Microsoft 365 Apps, Office LTSC | CDN Office, Intune, ConfigMgr | **non** |
| Applications du Microsoft Store | Store, Intune | **non** |
| Logiciels tiers | outil dédié, winget, éditeur | **non** |
| Pilotes et firmware | outils du constructeur, Autopatch | déconseillé |
| Certificats Secure Boot | cumulative + tâche planifiée + firmware | en partie |

Une ligne sans responsable dans ce tableau est une ligne que personne ne met à jour. C'est l'exercice le plus rentable d'une première semaine : le recopier, ajouter une colonne « qui », et regarder les cases vides.

## 23.2 Microsoft 365 Apps : des canaux, pas des KB

Office moderne se met à jour en bloc, depuis un serveur de Microsoft, selon le **canal** choisi[^w23-m365].

| Canal | Nouveautés | Sécurité | Pour qui |
|---|---|---|---|
| **Current Channel** | dès qu'elles sont prêtes | 2e mardi, et plus | petites structures, équipe informatique |
| **Monthly Enterprise Channel** | une fois par mois, le 2e mardi | 2e mardi | **le choix courant en entreprise** |
| **Semi-Annual Enterprise Channel** | janvier et juillet | 2e mardi | appareils sans utilisateur, tâches automatisées |

Le canal semestriel a longtemps été le choix prudent. Microsoft le réserve maintenant aux appareils non interactifs et l'aligne progressivement sur le canal mensuel depuis juillet 2026. Chaque version n'est prise en charge que quelques mois : un poste figé sur une version d'Office **cesse de recevoir les correctifs de sécurité**, sans message.

Le mécanisme ressemble à celui de Windows : une GPO (*Microsoft Office 2016 (Machine) > Mises à jour*) ou Intune fixe le canal, une **échéance** et, au besoin, une version cible. Une différence compte : la mise à jour s'applique quand les applications sont **fermées**. Un utilisateur qui laisse Outlook ouvert du lundi au vendredi retarde la sienne jusqu'à l'échéance.

```powershell
# Version installée, canal et dernière source de mise à jour
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Office\ClickToRun\Configuration' |
    Select-Object VersionToReport, UpdateChannel, CDNBaseUrl, Platform

# Déclencher une vérification
& "$env:ProgramFiles\Common Files\microsoft shared\ClickToRun\OfficeC2RClient.exe" /update user
```


## 23.3 .NET : deux familles, deux inventaires

Le **.NET Framework** (4.8.1 pour le dernier) est un composant de Windows ; sa cumulative mensuelle passe par WSUS. Le **.NET moderne** s'installe à côté, en plusieurs versions qui cohabitent, et s'arrête net à la fin de support. Les deux ne se voient pas au même endroit :

```powershell
# .NET Framework 4.x : 533320 ou plus = 4.8.1
(Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full').Release

# .NET moderne : une ligne par version installée
dotnet --list-runtimes
Get-ChildItem 'C:\Program Files\dotnet\shared' -Directory -ErrorAction SilentlyContinue | Get-ChildItem -Directory | Select-Object FullName
```


La seconde liste montre souvent des versions que plus aucune application n'utilise. Avant de les supprimer, demander à l'éditeur ; après, la surface d'attaque et le bruit des scanners diminuent d'autant. Attention aussi aux applications **autonomes** (*self-contained*), qui embarquent leur propre copie de .NET dans leur dossier : aucune mise à jour du système ne les atteint.

## 23.4 Les logiciels tiers

Ils ont trois particularités : chacun a son rythme, chacun a son installateur, et beaucoup sont arrivés sur les postes sans que personne ne l'ait décidé. La démarche part donc de l'**inventaire**, pas de l'outil.

```powershell
# Logiciels installés sur une machine (32 et 64 bits)
$cles = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*',
        'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*'
Get-ItemProperty $cles -ErrorAction SilentlyContinue | Where-Object DisplayName |
    Sort-Object DisplayName | Select-Object DisplayName, DisplayVersion, Publisher
```


Éviter `Win32_Product`, souvent cité pour cet usage : son interrogation déclenche une **vérification de chaque logiciel installé**, lente, qui peut en reconfigurer certains.

Une fois la liste obtenue, trois décisions la réduisent. **Supprimer** ce qui ne sert pas : c'est la mise à jour la moins chère. **Standardiser** : un seul lecteur PDF, un seul outil d'archives. **Classer** le reste par exposition, car un navigateur, un lecteur de documents ou un client VPN sont attaqués, une calculatrice l'est rarement.

Pour distribuer, les choix courants :

| Moyen | Convient à | Limites |
|---|---|---|
| mise à jour **automatique** de l'éditeur | navigateurs, outils peu critiques | pas de pilote, pas de rapport central |
| **winget** en script | parc de taille modeste, équipe à l'aise avec PowerShell | pas de rapport natif, dépôt public à encadrer |
| **Intune**, ConfigMgr | parc déjà géré ainsi | empaqueter chaque logiciel, ou acheter un catalogue |
| produit spécialisé de gestion de correctifs tiers | parc important et varié | coût, et un agent très privilégié de plus |
| **publication dans WSUS** | ConfigMgr, réseaux isolés | certificat de signature à protéger (Ch.19) |

**winget** est le gestionnaire de paquets de Windows. Il compare ce qui est installé à un dépôt et met à niveau[^w23-winget] :

```powershell
winget upgrade                                        # ce qui a une mise à jour disponible
winget upgrade --id 'Editeur.Produit' --exact --silent --accept-package-agreements --accept-source-agreements
winget pin add --id 'Editeur.Produit'                 # exclure un logiciel des mises à niveau groupées
winget export -o C:\Temp\logiciels.json               # photographie d'un poste
```


`winget upgrade --all` est tentant et rarement une bonne idée en entreprise : il met à niveau **tout**, y compris le logiciel métier que l'éditeur demande de garder en version précédente. Une liste explicite d'identifiants autorisés donne le même confort sans la surprise.

> ⚠️ **Piège — L'installation « par utilisateur »**
>
> Beaucoup de logiciels s'installent sans droits d'administrateur, dans le profil de l'utilisateur (`%LOCALAPPDATA%`). Ils échappent à l'inventaire de la machine, aux outils de déploiement et parfois au scanner. Sur un poste partagé par cinq personnes, il peut exister cinq versions du même navigateur. Chercher aussi sous `HKCU`, et préférer partout l'installation « pour la machine ».

## 23.5 Les pilotes

Un pilote se met à jour pour trois raisons : une faille, un défaut constaté, ou une mise à niveau de Windows. « Parce qu'il existe une version plus récente » n'en est pas une. Contrairement à une cumulative, le gain est souvent nul, et le risque est un écran bleu.

En entreprise, la source est le **constructeur**, dont l'outil (Dell Command Update, HP Image Assistant, Lenovo System Update et leurs équivalents) connaît le modèle exact et sait produire un rapport. Les pilotes suivent les mêmes anneaux que le reste, avec une exigence de plus : le pilote doit contenir **chaque modèle** du parc.

```powershell
# Pilotes tiers installés, du plus ancien au plus récent
Get-CimInstance Win32_PnPSignedDriver | Where-Object { $_.DriverProviderName -and $_.DriverProviderName -notmatch 'Microsoft' } |
    Sort-Object DriverDate | Select-Object DeviceName, DriverProviderName, DriverVersion, DriverDate -First 20
```


Les pilotes ont aussi un rôle dans les attaques : un attaquant déjà administrateur peut charger un pilote signé mais **vulnérable** pour désactiver les protections (BYOVD). Microsoft publie une liste de blocage, active par défaut sur Windows 11 et mise à jour avec Windows. S'assurer qu'elle n'a pas été désactivée fait partie du sujet.

## 23.6 Le firmware

La mise à jour de l'UEFI corrige des failles invisibles depuis Windows et conditionne parfois les autres : les certificats Secure Boot, par exemple. Elle a deux particularités. Elle **ne se désinstalle pas** toujours, et une coupure de courant pendant l'écriture peut rendre la machine inutilisable. D'où quelques règles strictes :

- alimentation secteur obligatoire pour les portables ;
- **BitLocker suspendu** pour le redémarrage concerné, clé de récupération vérifiée (Ch.11) ;
- un modèle à la fois, cinq machines d'abord, puis une semaine d'attente ;
- mot de passe du firmware connu, s'il en existe un, sinon la mise à jour échoue en silence.

Pour les serveurs, le firmware se traite pendant une fenêtre dédiée, distincte de celle des mises à jour Windows. Deux changements le même soir font deux suspects le lendemain matin.

## 23.7 Étude de cas : les certificats Secure Boot de 2023

Le Ch.5 explique pourquoi Microsoft remplace les certificats de 2011. Voici comment suivre l'opération dans un parc : c'est un excellent exercice, car il mêle Windows, le registre, les journaux, le firmware et le constructeur.

Tout passe par une **tâche planifiée**, *Secure-Boot-Update*, qui s'exécute au démarrage puis toutes les douze heures. Elle procède par étapes : ajouter les nouvelles autorités dans la base de confiance du firmware, renouveler la clé d'échange, puis installer le gestionnaire de démarrage signé avec le nouveau certificat[^w23-sbreg]. Certaines étapes demandent un redémarrage.

L'avancement se lit à un endroit :

```powershell
Confirm-SecureBootUEFI            # True : Secure Boot est actif ; sinon le sujet ne s'applique pas
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\SecureBoot\Servicing' |
    Select-Object UEFICA2023Status, UEFICA2023Error

# Les événements correspondants
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-TPM-WMI'; Id=1795,1801,1808} -MaxEvents 5 -ErrorAction SilentlyContinue |
    Select-Object TimeCreated, Id, LevelDisplayName
```


| Ce qu'on lit | Sens | Action |
|---|---|---|
| `Updated`, événement **1808** | terminé | aucune |
| `InProgress` | en cours | redémarrer, attendre douze heures |
| `NotStarted`, événement **1801** | certificats disponibles, pas encore appliqués | voir ci-dessous |
| événement **1795** | le **firmware** a refusé | mise à jour UEFI du constructeur, puis nouvel essai |

Microsoft applique les certificats de lui-même sur les modèles pour lesquels il dispose de données suffisantes. Sur les autres, l'administrateur peut **demander** l'opération, après un essai sur quelques machines de chaque modèle :

```powershell
# Demander l'ensemble des étapes, puis lancer la tâche sans attendre
Set-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\SecureBoot' -Name AvailableUpdates -Value 0x5944 -Type DWord
Start-ScheduledTask -TaskPath '\Microsoft\Windows\PI\' -TaskName 'Secure-Boot-Update'
```


La valeur se modifie au fil des étapes ; un redémarrage puis un nouveau passage de la tâche terminent le travail. L'ordre prudent est : **firmware du constructeur d'abord, clé BitLocker vérifiée, un modèle à la fois**.

> 💡 **Exemple — Un tableau par modèle, pas par machine**
>
> Sur 3 400 postes, une liste de noms n'aide pas. Regroupée par modèle, elle dit tout : « modèle A, 1 200 sur 1 210 terminés ; modèle B, 0 sur 85, tous en 1795 ». Le modèle B a besoin d'un nouveau firmware, et c'est un seul ticket chez le constructeur.

> 🧵 **Fil rouge — Lundi 7 septembre 2026**
>
> Inès a rempli la carte des canaux avec Karim, et deux cases « qui » sont restées vides : les logiciels tiers et le firmware. L'inventaire donne 412 logiciels différents, dont sept lecteurs PDF et une visionneuse abandonnée par son éditeur en 2019, présente sur 600 postes parce qu'elle était dans l'image d'origine. Elle ne propose pas d'acheter un outil tout de suite. Elle propose de **supprimer** : en deux mois, la liste descend à 190. Pour Secure Boot, le tableau par modèle isole 85 postes en événement 1795. Le constructeur avait publié le firmware en avril. Personne n'était chargé de regarder.

> 📌 **À retenir**
>
> - Dresser la carte des canaux et nommer un responsable par ligne.
> - Microsoft 365 Apps : canal mensuel entreprise et échéance ; hors WSUS.
> - Logiciels tiers : supprimer, standardiser, puis distribuer.
> - Pilotes : mettre à jour pour une raison, par modèle, depuis le constructeur.
> - Firmware : secteur, BitLocker suspendu, un modèle à la fois.
> - Secure Boot : `UEFICA2023Status` = `Updated` ; un événement 1795 renvoie au constructeur.

[^w23-m365]: Microsoft Learn, [Overview of update channels for Microsoft 365 Apps](https://learn.microsoft.com/en-us/microsoft-365-apps/updates/overview-update-channels).
[^w23-winget]: Microsoft Learn, [winget upgrade](https://learn.microsoft.com/en-us/windows/package-manager/winget/upgrade).
[^w23-sbreg]: Microsoft, [KB5062713](https://support.microsoft.com/help/5062713) (vue d'ensemble), [KB5068202](https://support.microsoft.com/help/5068202) (clés de registre) et [KB5016061](https://support.microsoft.com/help/5016061) (événements).

---
