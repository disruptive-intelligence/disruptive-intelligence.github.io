---
title: Chapitre 12 — Les mises à niveau de version
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie III — Ce qui se passe dans la machine
  - index.md
---

préparer, déployer, dépanner

> 🧱 **Les bases**
>
> - Une **mise à niveau** change la version de Windows (23H2 → 25H2). Une mise à jour cumulative corrige la version en place.
> - Une **ISO** est un fichier image qui contient le support d'installation complet de Windows.
> - Le **TPM** est une puce de sécurité qui garde des clés de chiffrement. Windows 11 exige sa version 2.0.

Une cumulative se déploie tous les mois avec une méthode rodée. Une mise à niveau revient une fois par an, touche davantage de choses et échoue plus souvent. Elle se traite comme un **petit projet**, avec un inventaire, un pilote long et une date de fin imposée par le cycle de vie (Ch.4).

## 12.1 Deux opérations très différentes sous le même nom

Tout dépend du **socle** de départ et d'arrivée (Ch.3). Entre deux versions du même socle, le code est déjà présent sur la machine : un **enablement package** l'active, en un redémarrage, comme une mise à jour ordinaire. Entre deux socles différents, Windows se réinstalle par-dessus lui-même, en conservant applications, réglages et fichiers.

| Passage | Nature | Durée d'indisponibilité | Risque |
|---|---|---|---|
| 24H2 ou 25H2 → **26H2** | enablement package | un redémarrage | faible |
| 23H2 → 25H2 ou 26H2 | mise à niveau complète | 30 à 90 minutes selon le matériel | moyen |
| Windows 10 → Windows 11 | mise à niveau complète, exigences matérielles | 30 à 90 minutes | moyen à élevé |
| 26H1 → 26H2 | **impossible** | sans objet | attendre la version suivante |

Un parc entretenu, déjà sur le dernier socle, ne voit donc presque pas passer la version annuelle. Un parc qui a sauté deux ans paie toute la différence d'un coup. C'est l'argument le plus simple en faveur d'une montée de version chaque année.

## 12.2 Vérifier qu'une machine peut passer à Windows 11

Les exigences de Windows 11 sont matérielles et n'ont pas bougé sur le fond[^w12-req] : un processeur 64 bits de la liste prise en charge (au moins 1 GHz et deux cœurs), 4 Go de mémoire, 64 Go de disque, un firmware **UEFI** compatible Secure Boot, un **TPM 2.0** et une carte graphique DirectX 12. En pratique, les deux obstacles sont le processeur, trop ancien, et le TPM, souvent présent mais **désactivé dans le firmware**. Le premier impose de remplacer la machine, le second se règle en deux minutes par poste… à condition de le savoir avant.

```powershell
# Les quatre points à relever sur un poste
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled
(Get-CimInstance -Namespace root\cimv2\Security\MicrosoftTpm -ClassName Win32_Tpm).SpecVersion   # doit commencer par 2.0
Confirm-SecureBootUEFI                                         # True, False, ou erreur si BIOS ancien
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores
Get-PSDrive C | Select-Object @{n='LibreGo';e={[math]::Round($_.Free/1GB)}}
```


Pour une **machine virtuelle**, il faut une VM de **génération 2** avec TPM virtuel et Secure Boot. Une VM de génération 1 ne se convertit pas : elle se recrée.

> ⚠️ **Piège — Contourner les exigences**
>
> Des réglages de registre circulent pour installer Windows 11 sur un matériel non compatible. L'installation réussit, puis Microsoft ne garantit ni les mises à jour ni le support. En entreprise, c'est échanger une obsolescence visible contre une obsolescence cachée.

## 12.3 Préparer : applications, pilotes, espace

La technique est rarement la cause d'un report ; les applications le sont presque toujours. La préparation consiste à répondre à quatre questions.

**Quelles applications sont critiques, et qui le confirme ?** Partir de l'inventaire logiciel, retenir celles dont l'arrêt bloque un métier, et désigner pour chacune une personne qui fera le test. Un éditeur qui répond « compatible Windows 11 » n'a pas forcément testé la version visée.

**Quels pilotes et logiciels de sécurité ?** VPN, antivirus, chiffrement, contrôle des périphériques : tout ce qui s'insère bas dans le système échoue en premier. Ils se mettent à jour **avant** la mise à niveau. À partir de 26H2, Windows ne fait plus confiance par défaut aux anciens pilotes à **signature croisée** : il observe d'abord la machine, puis bloque[^w12-26h2]. Un vieux lecteur de cartes ou une imprimante spécialisée peut s'arrêter pour cette raison, quelques semaines après la mise à niveau.

**Y a-t-il assez de place ?** Compter au moins 25 Go libres. C'est la première cause d'échec sur les portables de petite capacité.

**Que dit Microsoft ?** *Windows release health* publie, pour chaque version, les incompatibilités confirmées et les **blocages de protection** en cours. Une machine gérée par WSUS n'en bénéficie pas automatiquement[^w12-safe] : la liste est donc à lire soi-même. Sur une machine qui se met à jour depuis le cloud, le blocage se lit dans le registre :

```powershell
# GStatus : 2 = pas de blocage ; 0 = blocage en cours
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Appraiser\GWX' -ErrorAction SilentlyContinue |
    Select-Object GStatus
```


On peut aussi demander à Windows de se tester sans rien installer, depuis le support de la version visée. Le code de retour `0xC1900210` signifie « aucun problème trouvé » ; `0xC1900208`, « une application ou un pilote bloque » ; `0xC1900200`, « matériel non compatible ».

```cmd
:: Analyse seule, sans mise à niveau (E: = ISO montée)
E:\setup.exe /Auto Upgrade /Quiet /NoReboot /DynamicUpdate Disable /Compat ScanOnly /EULA Accept
```


## 12.4 Choisir le mode de déploiement

| Moyen | Quand | À savoir |
|---|---|---|
| **WSUS**, classification *Upgrades* | parc sur site, petite équipe | l'activer **le temps du projet** ; vérifier les types MIME et l'espace disque (Ch.8) ; pas de blocages de protection |
| **Stratégie de version cible** (*Select the target feature update version*) | postes reliés à Windows Update | fixe la version voulue ; elle empêche aussi un passage non prévu à la suivante |
| **Intune / Autopatch** | postes gérés dans le cloud | anneaux, rapports et blocages intégrés (Ch.26) |
| **ISO et script**, ou ConfigMgr | mise à niveau pilotée, sites lents | `setup.exe /auto upgrade` ; l'ISO de l'année doit être à jour des derniers correctifs |
| **Remplacement ou remasterisation** | matériel ancien, postes très hétérogènes | souvent plus fiable que la réparation d'un vieux système |

Deux détails sur la **version cible**. Elle s'écrit dans deux champs, le **produit** (« Windows 11 ») et la **version** (« 25H2 ») : oublier le produit laisse un poste Windows 10 sur Windows 10. Et ce n'est pas un gel définitif : si l'on ne modifie pas la valeur, l'appareil est mis à niveau automatiquement **60 jours après la fin de service** de sa version[^w12-gpo].

> ⚠️ **Piège — *Upgrades* dans une règle automatique**
>
> Une règle d'approbation automatique qui inclut la classification *Upgrades* peut faire passer des Windows 10 à Windows 11 en une nuit. Microsoft le signale explicitement[^w12-appr]. Les mises à niveau s'approuvent **à la main**, groupe par groupe.

## 12.5 Dérouler par vagues

Le principe des anneaux reste le même, avec des durées plus longues. Un déroulé type sur un parc de quelques milliers de postes :

| Semaine | Étape | Condition pour continuer |
|---|---|---|
| S1-S2 | équipe informatique (1 %) | aucun blocage de l'outillage d'administration |
| S3-S5 | pilote métier (5 %), au moins un poste **par application critique** et **par modèle** | applications validées par écrit |
| S6-S7 | première vague (20 %) | moins de 3 % d'échecs, causes identifiées |
| S8-S11 | reste du parc, par site | support en capacité d'absorber |
| S12-S14 | traînards et exceptions | dérogation ou remplacement pour chaque poste restant |

Compter **trois à quatre mois** entre la première machine et la dernière. En remontant depuis la date de fin de service, on obtient la date de départ : pour une échéance au 12 octobre, le pilote commence au plus tard début juin.

## 12.6 Revenir en arrière

Après la mise à niveau, l'ancien Windows reste **10 jours** dans `C:\Windows.old`. Pendant ce délai, *Paramètres > Système > Récupération > Revenir en arrière* restaure l'ancienne version. Il se prolonge **avant** son expiration, ce qui vaut la peine pendant le pilote :

```cmd
:: Porter le délai de retour à 30 jours, puis vérifier
DISM /Online /Set-OSUninstallWindow /Value:30
DISM /Online /Get-OSUninstallWindow
```


Le nettoyage de disque et certains outils d'optimisation suppriment `Windows.old` plus tôt : les suspendre pendant le projet. Pour un enablement package, il suffit de désinstaller ce petit paquet, et la machine revient à la version précédente du même socle.

## 12.7 Diagnostiquer un échec avec SetupDiag

Le code d'échec d'une mise à niveau a deux parties, par exemple `0xC1900101 - 0x30018`. La première donne la famille d'erreur, la seconde la **phase** et l'opération en cours. `0xC1900101` désigne presque toujours un **pilote**.

**SetupDiag** lit les journaux à notre place et compare l'échec à une liste de causes connues. Il est lancé automatiquement par l'installation quand elle échoue[^w12-diag] ; il suffit donc souvent d'aller lire son résultat :

```powershell
# Résultat du dernier échec
Get-ItemProperty 'HKLM:\SYSTEM\Setup\SetupDiag\Results' -ErrorAction SilentlyContinue | Format-List *
Get-Content "$env:windir\Logs\SetupDiag\SetupDiagResults.xml" -ErrorAction SilentlyContinue

# Le relancer à la main sur des journaux copiés d'une autre machine
.\SetupDiag.exe /Output:C:\Temp\resultat.log /LogsPath:D:\Panther
```


S'il ne reconnaît rien, ouvrir `setuperr.log`, plus court que `setupact.log`, dans `C:\$WINDOWS.~BT\Sources\Panther` ou, après un retour en arrière, dans `…\Rollback`. **La dernière erreur du fichier est généralement celle qui compte.**

| Code | Signification courante | Première action |
|---|---|---|
| `0xC1900101` | pilote | mettre à jour ou retirer pilotes et périphériques ; débrancher le superflu |
| `0xC1900200` | matériel non compatible | relire les exigences |
| `0xC1900208` | application ou pilote bloquant | SetupDiag nomme l'élément |
| `0x80070070` | espace disque | libérer 25 Go |
| `0x800F0922` | partition système trop petite, ou VPN actif | agrandir la partition ; couper le VPN |
| `0x8007042B` | processus de migration interrompu | profil corrompu, antivirus ; compte local inutilisé |

## 12.8 Et les serveurs ?

Un serveur ne suit pas la version annuelle des postes : il passe d'une génération à l'autre (2016, 2019, 2022, 2025). Deux chemins existent[^w12-srv].

La **mise à niveau sur place** réinstalle le système par-dessus l'ancien. Vers **Server 2025**, elle est possible directement depuis **2012 R2** et les versions suivantes ; vers 2022, depuis 2016 et 2019 seulement. Elle conserve l'édition, exige une nouvelle licence, et ne permet pas de passer d'une installation *Core* à une installation avec interface, ni de changer de langue.

La **migration** installe un serveur neuf à côté, y déplace le rôle, puis éteint l'ancien. Plus longue, elle est souvent préférée : le nouveau serveur est propre, l'ancien reste disponible en cas de problème, et l'on n'emporte pas dix ans de réglages oubliés.

Pour un **contrôleur de domaine**, la règle d'usage est d'ajouter un nouveau contrôleur, de laisser la réplication se faire, de transférer les rôles, puis de retirer l'ancien. Pour un **cluster**, la mise à niveau progressive change les nœuds un par un, d'une seule version à la fois. Quant au serveur **WSUS**, sa migration a droit à sa propre section (Ch.18).

> 🧵 **Fil rouge — Septembre à novembre 2026**
>
> Pour remonter les postes 23H2 avant le 10 novembre, Inès part de la date de fin et compte à rebours. Elle lance le test de compatibilité sur 200 postes dès la première semaine de septembre : 171 répondent `0xC1900210`, 17 manquent d'espace, 12 sont bloqués par un ancien client VPN. Les deux causes se traitent avant de commencer. Elle choisit de viser directement 26H2, sortie à l'automne, pour ne pas refaire l'exercice l'année suivante. Au 2 novembre, il reste 140 postes. Sur les 100 compatibles, la dernière semaine donne 6 échecs, dont 4 en `0xC1900101` : la même station d'accueil, un pilote réseau de 2021. Les 40 de Lille attendent l'éditeur.

> 📌 **À retenir**
>
> - Même socle : enablement package, un redémarrage. Socle différent : mise à niveau complète, à traiter en projet.
> - Compter trois à quatre mois et partir de la date de fin de service.
> - *Upgrades* ne s'approuve jamais par une règle automatique.
> - Version cible : renseigner le produit **et** la version, et la tenir à jour.
> - Échec : SetupDiag d'abord ; `0xC1900101` = pilote.
> - Serveurs : migration côte à côte de préférence ; Server 2025 accepte la mise à niveau directe depuis 2012 R2.

[^w12-req]: Microsoft Learn, [Windows 11 requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).
[^w12-26h2]: Microsoft Learn, [What's new in Windows 11, version 26H2](https://learn.microsoft.com/en-us/windows/whats-new/whats-new-windows-11-version-26h2).
[^w12-safe]: Microsoft Learn, [Safeguard holds](https://learn.microsoft.com/en-us/windows/deployment/update/safeguard-holds).
[^w12-gpo]: Microsoft Learn, [Use Group Policy to configure Windows Update client policies](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wufb-group-policy), section *I want to stay on a specific version*.
[^w12-appr]: Microsoft Learn, [Approve and deploy updates in WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/3-approve-and-deploy-updates-in-wsus).
[^w12-diag]: Microsoft Learn, [SetupDiag](https://learn.microsoft.com/en-us/windows/deployment/upgrade/setupdiag).
[^w12-srv]: Microsoft Learn, [Plan your Windows Server upgrade](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-overview).

---
