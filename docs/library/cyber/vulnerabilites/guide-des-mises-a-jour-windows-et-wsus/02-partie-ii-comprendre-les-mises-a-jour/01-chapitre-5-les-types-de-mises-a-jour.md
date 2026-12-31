---
title: Chapitre 5 — Les types de mises à jour
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie II — Comprendre les mises à jour
  - index.md
---

> 🧱 **Les bases**
>
> - Un **paquet** est un fichier qui contient des fichiers à installer et les instructions pour le faire (Ch.8).
> - **Cumulatif** veut dire « qui contient tout ce qui précède ». Une mise à jour cumulative de novembre contient aussi les correctifs d'octobre, de septembre, etc.
> - **Remplacer** (*supersede*) : une mise à jour plus récente rend une ancienne inutile, parce qu'elle fait la même chose et plus.

## 5.1 Les deux grandes familles

| | **Mise à jour de fonctionnalités** (*feature update*) | **Mise à jour de qualité** (*quality update*) |
|---|---|---|
| Change | la **version** (24H2 → 25H2) | le **niveau de correctifs** (UBR) |
| Rythme | annuel | mensuel (+ urgences) |
| Taille / durée | quelques Ko (enablement package) à plusieurs Go (mise à niveau), 30 à 90 min | quelques centaines de Mo, 10 à 30 min |
| Contenu | fonctions nouvelles, nouvelle durée de support | sécurité + corrections |
| Classification WSUS | **Upgrades** | Security Updates, Updates, Critical Updates… |
| Gestion en entreprise | un **projet** (compatibilité applicative, pilote long, communication) | le **cycle mensuel** |

Depuis 25H2, Microsoft livre de plus en plus de nouveautés **au fil des cumulatives mensuelles** (souvent désactivées puis activées progressivement), et la version annuelle sert surtout à **renouveler la durée de support**. La frontière « fonctionnalité / qualité » est donc moins nette qu'avant : une cumulative peut modifier l'interface.

## 5.2 La cumulative mensuelle (LCU)

**LCU** (*Latest Cumulative Update*) : la mise à jour mensuelle de Windows. Elle contient **tous** les correctifs de sécurité et de qualité publiés pour cette version.

- **Une seule à installer** : celle du mois remplace toutes les précédentes. Un poste qui a six mois de retard n'a besoin que de la dernière.
- Elle fait monter l'**UBR**. La correspondance UBR ↔ KB ↔ date est publiée sur la page *Windows 11 release information* de Microsoft.
- **Titre dans WSUS et le catalogue** : `2026-12 Cumulative Update for Windows 11, version 25H2 for x64-based Systems (KB5135566)`.
- **Titre sur le poste** (Paramètres > Windows Update) : `2026-12 Security Update (KB5135566) (26200.10248)`. Microsoft a raccourci les titres de Windows Update fin 2025, sans toucher à ceux de WSUS ni du catalogue[^w5-tit]. Pour rapprocher les deux, se fier au **numéro de KB**, pas au libellé ; un filtre de script qui cherche « Cumulative Update » dans l'historique d'un poste récent ne trouve plus rien.
- Elle **inclut la SSU** (§5.4) depuis 2021 sur les systèmes récents.
- On ne la désinstalle qu'avec `DISM /Online /Remove-Package` (la partie SSU, elle, reste toujours).

**Pourquoi le modèle cumulatif ?** Jusqu'en 2016 (Windows 7 / 8.1), chaque correctif était une KB séparée : des centaines de KB par machine, des combinaisons impossibles à tester (« la machine A a les KB 1 à 40 sauf la 17 »). Le modèle cumulatif a rendu les parcs homogènes et testables, mais il a rendu le choix **binaire** : on prend **tout** le mois, ou rien. Si un correctif du mois casse une application, on ne peut pas l'écarter seul ; on suspend toute la cumulative, ou on utilise un mécanisme comme le KIR (§5.6).

> 💡 **Exemple — Lire une cumulative**
>
> `2026-07 Cumulative Update for Windows 11, version 25H2 for x64-based Systems (KB5101650)` → juillet 2026, Windows 11, version 25H2, processeurs x64. Elle a porté 24H2 et 25H2 aux builds 26100.8875 et 26200.8875.

## 5.3 Le checkpoint (Windows 11 24H2+, Server 2025)

Les cumulatives grossissaient chaque mois (elles contiennent tout depuis la sortie de la version). Pour limiter leur taille, Microsoft publie de temps en temps une cumulative **de référence**, le **checkpoint** (le premier : **KB5043080**, septembre 2024). Les cumulatives suivantes ne contiennent que **les différences depuis le dernier checkpoint**.

- Une machine doit avoir le checkpoint **avant** de prendre une cumulative plus récente.
- Avec Windows Update et WSUS, l'agent gère cet ordre **tout seul**.
- Avec le **catalogue** (installation manuelle, préparation d'images), c'est à l'administrateur d'installer les checkpoints **dans l'ordre**. Le catalogue liste alors plusieurs fichiers .msu pour une même KB.

> ⚠️ **Piège** — Installer à la main « la dernière KB » sur une image 24H2 sans son checkpoint : échec d'installation. Lire la section *How to get this update* de la page KB, qui indique les prérequis.

## 5.4 La pile de maintenance (SSU)

La **pile de maintenance** (*servicing stack*) est le « moteur » qui installe les mises à jour : le service *Windows Modules Installer* (**TrustedInstaller**) et la **CBS** (*Component-Based Servicing*, Ch.8). La **SSU** (*Servicing Stack Update*) est la mise à jour de ce moteur.

- **Logique historique** : on met à jour le moteur **avant** de lui faire installer une cumulative qui a besoin de ses nouvelles capacités. D'où la règle **« SSU d'abord, cumulative ensuite »**, et beaucoup d'échecs quand la SSU manquait.
- **Depuis 2021** (Windows 10 2004 et ultérieurs, Windows 11, Server 2022, Server 2025) : SSU et cumulative sont **combinées dans un seul paquet**. Plus d'ordre à gérer, mais :
    - la SSU ne se désinstalle **jamais** ;
    - `wusa /uninstall /kb:…` ne fonctionne plus sur ce paquet combiné : on passe par `DISM /Online /Remove-Package` avec le nom du paquet `Package_for_RollupFix…`.
- **Encore séparées** sur Windows Server 2016 (et Windows 10 1607 LTSB) : la SSU est une KB à part, déclarée comme **prérequis** de la cumulative dans WSUS. **On approuve les deux.**

```powershell
# Voir les paquets SSU et cumulatives installés
Get-WindowsPackage -Online |
    Where-Object PackageName -match 'ServicingStack|RollupFix' |
    Select-Object PackageName, InstallTime
```


## 5.5 L'enablement package (eKB)

Rappel du Ch.3 : un petit paquet qui active une version annuelle déjà « contenue » dans les cumulatives (24H2 → 25H2 → 26H2). Pour l'équipe MCS, c'est une **mise à jour de fonctionnalités** au sens de la gestion (classification *Upgrades* ou paquet spécifique, test applicatif, communication), mais avec le coût technique d'une cumulative (un redémarrage, quelques minutes).

> ⚠️ **Piège** — Une machine doit être à un **niveau minimal de cumulative** pour accepter l'enablement package. Une machine très en retard le refuse jusqu'à ce qu'elle ait pris la cumulative du mois.

## 5.6 Tous les autres types

| Type | Ce que c'est | Rythme | Dans WSUS |
|---|---|---|---|
| **.NET Framework** | Cumulative séparée pour .NET Framework 3.5 / 4.8.x, composant de Windows | mensuelle, même jour | produit Windows / Server, classification Security Updates |
| **.NET** (10, 11) | Produit distinct, installé à côté, avec son propre cycle de vie (détails ci-dessous) | mensuelle, même jour | oui : un produit **par version**, à cocher |
| **MSRT** (KB890830) | *Malicious Software Removal Tool* : exécuté une fois, cherche des familles de malwares connues, puis s'efface. Ce n'est pas un antivirus | mensuel | *Update Rollups* |
| **Defender – security intelligence** (KB2267602) | Définitions antivirus | **plusieurs fois par jour** | *Definition Updates*, approbation automatique |
| **Defender – plateforme** (KB4052623) et moteur | Le logiciel antivirus lui-même | mensuel | produit *Microsoft Defender Antivirus* |
| **Edge** | Navigateur Chromium : version majeure toutes les **2 semaines** depuis août 2026, correctifs de sécurité dès que nécessaire | chaque semaine ou presque | produit **Microsoft Edge**, classification *Updates* (Ch.22) |
| **Office 2016 en MSI** | Dernière version d'Office installée en MSI, **hors support depuis le 14 octobre 2025** | terminé | produits Office |
| **Microsoft 365 Apps, Office 2019, LTSC 2021 et 2024** | Office « Click-to-Run » : un canal de mise à jour, pas des KB | mensuel | **pas** par WSUS seul (CDN Microsoft, Intune, ConfigMgr) |
| **Serveurs applicatifs** | Exchange, SharePoint, SQL Server | mensuel ou à la demande | oui, un produit par version ; souvent des étapes manuelles après installation |
| **Pilotes** (*Drivers*) | Pilotes publiés par les constructeurs via Microsoft | continu | classification *Drivers* ; volumineuse, **dépréciée mais toujours active** (Ch.13) : en entreprise, outils du constructeur |
| **Firmware / BIOS / UEFI** | Microcode, firmware, base Secure Boot (*DB*, *DBX*) | rare | parfois via Windows Update, surtout via le constructeur |
| **Dynamic Update** | Paquets utilisés **pendant** une mise à niveau ou une installation : Setup DU, SSU, LCU, **Safe OS** | mensuel | produit « Windows 11 Dynamic Update » |
| **Safe OS / WinRE** | Mise à jour de l'environnement de récupération (WinRE). Exemple : KB5034441 (janvier 2024), échec 0x80070643 si la partition de récupération était trop petite | rare | Security Updates |
| **KIR** (*Known Issue Rollback*) | Microsoft **désactive à distance** une modification **non sécurité** qui pose problème, sans retirer la cumulative. Sur les machines gérées (WSUS), via une **GPO** fournie par Microsoft | à l'occasion | hors WSUS |
| **Hotpatch** | Correctif de sécurité appliqué **en mémoire, sans redémarrage** (détails ci-dessous) | mensuel | hors WSUS |
| **ESU** | Correctifs de sécurité payants après fin de support (Windows 10, puis Server 2016 à partir de janvier 2027) | mensuel | oui, si la licence ESU est activée sur la machine |

**Deux familles qu'on oublie dans le parc**

- **.NET moderne.** À ne pas confondre avec .NET Framework. Chaque version vit deux ou trois ans, puis s'arrête net : **.NET 8 et .NET 9 ne sont plus corrigés depuis le 10 novembre 2026**[^w5-net]. Rien ne les met à niveau vers .NET 10 ou 11 : il faut que l'éditeur de l'application le fasse. WSUS peut distribuer les correctifs de .NET, à condition de cocher le produit de la version concernée[^w5-netmu].
- **Office.** Depuis la version 2019, Office ne s'installe plus en MSI mais en « Click-to-Run » : WSUS seul ne le met pas à jour. Office 2016 et 2019 sont hors support depuis le 14 octobre 2025[^w5-off]. Microsoft publie encore des versions d'Office 2019, à sa discrétion : ce n'est pas un engagement sur lequel bâtir.

Office, les logiciels tiers, les pilotes et le firmware ont chacun leur propre circuit : le Ch.23 leur est consacré.

**Le hotpatch en bref.** Sur Windows 11 Entreprise/Éducation 24H2 et suivantes (gérées par Intune / Windows Autopatch, avec la sécurité basée sur la virtualisation, VBS, activée) et sur Windows Server 2025 (via Azure Arc, **sans supplément depuis mai 2026**[^w5-arc]), le correctif de sécurité est appliqué **directement dans le code en mémoire**, sans redémarrer. Le rythme :

- un **mois de base** (*baseline*) par trimestre — **janvier, avril, juillet, octobre** — avec une cumulative classique et un redémarrage ;
- deux mois **hotpatch** sans redémarrage entre deux bases ;
- des **bases supplémentaires imprévues** quand un correctif ne peut pas être appliqué à chaud. En 2026, c'est arrivé en **juin** (faille divulguée hors processus coordonné) et en **septembre** (composants non modifiables sans redémarrage) : **six redémarrages au lieu de quatre**[^w5-hot].

Trois limites à connaître avant de le présenter comme la solution :

- **Sécurité seulement.** Un hotpatch ne contient pas les corrections de fonctionnement ; elles arrivent au mois de base suivant.
- **Le régime se perd.** Une machine qui installe une cumulative classique en cours de trimestre sort du hotpatch jusqu'à la base suivante. C'est arrivé à des Server 2025 en octobre 2025 avec le correctif WSUS KB5070881[^w5-881].
- **Il a ses propres pannes.** En décembre 2026, des postes en hotpatch ne démarraient plus (Ch.6). Il faut donc un groupe pilote pour le hotpatch comme pour le reste.

Depuis **mai 2026**, Windows Autopatch active le hotpatch **par défaut** pour les appareils éligibles. Le hotpatch ne passe **pas** par WSUS : il ne concerne donc pas un parc géré uniquement par WSUS (Ch.25).

![Frise d’une année : bases prévues en janvier, avril, juillet et octobre, hotpatchs les autres mois, bases imprévues en dessous](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-hotpatch-calendrier.webp)

*Le principe du calendrier hotpatch. En bleu, les bases, qui redémarrent la machine ; en rouge, les hotpatchs. La ligne du bas rappelle qu’une base imprévue peut s’ajouter (les mois montrés sont un exemple). Image : Microsoft, documentation [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Les certificats Secure Boot de 2011 (expirés en 2026).** Secure Boot vérifie, au démarrage, que le chargeur de Windows est signé par une autorité de confiance stockée dans le firmware. Les certificats Microsoft d'origine **ont expiré** : *Microsoft Corporation KEK CA 2011* et *Microsoft UEFI CA 2011* en **juin 2026**, *Microsoft Windows Production PCA 2011* le **19 octobre 2026**. **Les machines continuent de démarrer** : l'expiration n'éteint rien[^w5-sb]. Les remplaçants « 2023 » sont déployés **par les mises à jour Windows** (avec une tâche planifiée et des clés de registre de suivi depuis octobre 2025), mais certains firmwares refusent la mise à jour et doivent d'abord être mis à jour par le constructeur. Un poste resté sur les seuls certificats de 2011 ne peut plus recevoir de mises à jour Secure Boot (DBX, gestionnaire de démarrage) : il démarre, mais sa protection contre les logiciels malveillants de démarrage est figée. L'indicateur à suivre dans le parc est donc « certificats 2023 présents », pas « la machine démarre ». C'est un bon exemple de mise à jour **qui touche à la fois l'OS et le firmware**.

## 5.7 Les classifications WSUS

WSUS (Ch.13) range chaque mise à jour dans une **classification**. Ce sont elles qu'on coche, et sur elles qu'on bâtit les règles d'approbation.

| Classification | Contenu typique | Usage courant |
|---|---|---|
| **Security Updates** | cumulatives, .NET, Office MSI | cycle mensuel |
| **Critical Updates** | correctifs critiques non sécurité | cycle mensuel |
| **Updates** | correctifs non sécurité, **Edge** | cycle mensuel / Edge |
| **Update Rollups** | MSRT, regroupements | cycle mensuel |
| **Definition Updates** | Defender (définitions) | **approbation automatique** |
| **Upgrades** | mises à jour de fonctionnalités (nouvelles versions) | projet dédié, **pas cochée par défaut** |
| **Drivers** | pilotes | **à éviter** (volume, dépréciation) |
| Feature Packs, Service Packs, Tools | rares aujourd'hui | au cas par cas |

> 🧵 **Fil rouge — Mardi 13 janvier 2026, 19 h 30**
>
> Premier Patch Tuesday d'Inès. Dans WSUS, après synchronisation : une cumulative par version de Windows 11 et par version de Windows Server, une SSU séparée pour Server 2016, les cumulatives .NET, le MSRT, une mise à jour Edge, des définitions Defender (déjà approuvées automatiquement). Karim lui fait remarquer qu'il n'y a **qu'une seule** cumulative par version à déployer : « Le temps où on comptait les KB est fini. On compte les *versions* et les *exceptions*. »

> 📌 **À retenir**
>
> - Deux familles : **fonctionnalités** (change la version, projet annuel) et **qualité** (change l'UBR, cycle mensuel).
> - Une seule LCU par version et par mois, qui contient tout ; la SSU y est intégrée (sauf Server 2016).
> - Checkpoint : ordre géré par WU/WSUS, à gérer soi-même en installation manuelle.
> - Hotpatch, KIR, Office récent (Click-to-Run), firmware : **hors WSUS**.
> - .NET 8 et 9, Office 2016 et 2019 : hors support ; aucune cumulative Windows ne les corrige.

[^w5-tit]: Microsoft, [Simplified Windows Update titles](https://support.microsoft.com/help/5071418) (KB5071418), 29 octobre 2025, complété le 11 novembre 2025 pour rétablir la date en tête du titre.
[^w5-net]: Microsoft, [.NET Support Policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core).
[^w5-netmu]: Microsoft, [.NET Core updates coming to Microsoft Update](https://devblogs.microsoft.com/dotnet/net-core-updates-coming-to-microsoft-update/) et [Install .NET on Windows](https://learn.microsoft.com/en-us/dotnet/core/install/windows).
[^w5-off]: Microsoft Lifecycle, [Office 2016](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-office-2016) ; Microsoft Learn, [Update history for Office 2019](https://learn.microsoft.com/en-us/officeupdates/update-history-office-2019).
[^w5-arc]: Microsoft Learn, [Enable Hotpatch for Azure Arc-enabled servers](https://learn.microsoft.com/en-us/windows-server/get-started/enable-hotpatch-azure-arc-enabled-servers).
[^w5-hot]: Microsoft, [Release notes for Hotpatch on Windows 11 Enterprise](https://support.microsoft.com/en-us/topic/release-notes-for-hotpatch-public-preview-on-windows-11-version-24h2-enterprise-clients-c117ee02-fd35-4612-8ea9-949c5d0ba6d1) : bases des 13 janvier, 14 avril, 9 juin, 14 juillet, 8 septembre et 13 octobre 2026.
[^w5-881]: Microsoft, [October 23, 2025, KB5070881 (Out-of-band)](https://support.microsoft.com/help/5070881), problèmes connus.
[^w5-sb]: Microsoft, [Windows Production CA 2011 expiration and bootloader updates](https://support.microsoft.com/help/5132953) (KB5132953), 22 octobre 2026.

---
