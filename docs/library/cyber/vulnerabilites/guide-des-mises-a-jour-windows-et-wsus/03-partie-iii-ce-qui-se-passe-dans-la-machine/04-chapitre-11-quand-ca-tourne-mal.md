---
title: Chapitre 11 — Quand ça tourne mal
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie III — Ce qui se passe dans la machine
  - index.md
---

dépannage approfondi et récupération

> 🧱 **Les bases**
>
> - **WinRE** (*Windows Recovery Environment*) est un petit Windows de secours, sur une partition séparée, qui démarre quand le système principal ne le peut plus.
> - **BitLocker** chiffre le disque. Pour intervenir dessus depuis WinRE, il faut la **clé de récupération**, un nombre de 48 chiffres.
> - Un **écran bleu** (BSOD) est un arrêt volontaire de Windows devant une erreur qu'il ne peut pas rattraper.

Le chapitre précédent traite des échecs ordinaires : la mise à jour ne s'installe pas, la machine continue de fonctionner. Celui-ci couvre les cas plus rares et plus stressants, où c'est la machine elle-même qui est touchée. La règle change alors : on ne cherche plus d'abord la cause, on **rétablit le service**, en gardant de quoi comprendre ensuite.

## 11.1 Trois situations, trois réflexes

| Situation | Ce qu'on fait d'abord | Ce qu'on évite |
|---|---|---|
| **L'installation échoue**, Windows fonctionne | lire l'événement 20, puis `CBS.log` (Ch.10) | supprimer des dossiers au hasard |
| **Windows fonctionne mal** depuis la mise à jour | vérifier les *Known issues* et le KIR, puis envisager la désinstallation | désinstaller sur tout le parc avant d'avoir confirmé la cause |
| **Windows ne démarre plus** | WinRE, désinstallation hors ligne | réinstaller avant d'avoir essayé les étapes légères |

Dans les trois cas, une question domine : **est-ce une machine, ou plusieurs ?** Une machine isolée est un incident de support. Trois machines du même modèle le même matin sont un problème de parc, et la première action est de **suspendre le déploiement** (retirer l'approbation) avant même de comprendre.

> ⚠️ **Piège — « C'est la mise à jour »**
>
> Après chaque Patch Tuesday, tout ce qui tombe en panne est attribué à la mise à jour. Souvent, le coupable est le **redémarrage** : un service mal configuré, un disque fatigué ou un réglage modifié il y a deux mois ne se révèlent qu'à ce moment-là. Le test est simple : une machine identique, **redémarrée sans la mise à jour**, a-t-elle le même problème ?

## 11.2 Vérifier qu'une mise à jour est bien en cause

Avant de désinstaller, réunir trois indices. Le premier est la **chronologie** : l'historique donne l'heure d'installation, le journal *Système* l'heure du premier symptôme.

```powershell
# Les dernières installations, avec leur résultat
$s = (New-Object -ComObject Microsoft.Update.Session).CreateUpdateSearcher()
$s.QueryHistory(0, 15) | Select-Object Date, Title,
    @{n='Resultat'; e={ @{1='en cours';2='réussie';3='partielle';4='échec';5='annulée'}[[int]$_.ResultCode] }},
    @{n='Code';     e={ '0x{0:X8}' -f $_.HResult }} | Format-Table -AutoSize

# Les erreurs graves depuis le dernier démarrage
$boot = (Get-CimInstance Win32_OperatingSystem).LastBootUpTime
Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2; StartTime=$boot} |
    Group-Object ProviderName, Id | Sort-Object Count -Descending | Select-Object Count, Name -First 15
```


Le deuxième est la **documentation** : la page de la KB et *Windows release health* listent les problèmes confirmés. Le troisième est la **reproduction** : le défaut apparaît sur une autre machine après installation, et disparaît après désinstallation. Avec ces trois éléments, on peut parler de régression. Sans eux, on a une hypothèse.

Pour un défaut isolé d'application, l'**observateur de fiabilité** (`perfmon /rel`) est un bon point de départ : il montre jour par jour les installations et les plantages sur la même ligne de temps.

## 11.3 Désinstaller une cumulative

Trois chemins mènent au même résultat, du plus simple au plus technique. L'interface : *Paramètres > Windows Update > Historique des mises à jour > Désinstaller des mises à jour*. La ligne de commande : DISM, qui a besoin du nom exact du paquet. À l'échelle du parc : l'approbation **pour suppression** dans WSUS, quand la mise à jour la prend en charge.

```powershell
# Trouver la dernière cumulative installée, puis la retirer
$lcu = Get-WindowsPackage -Online |
    Where-Object { $_.PackageName -match 'RollupFix' -and $_.PackageState -eq 'Installed' } |
    Sort-Object InstallTime | Select-Object -Last 1
$lcu.PackageName
Remove-WindowsPackage -Online -PackageName $lcu.PackageName -NoRestart
```


`wusa /uninstall` ne fonctionne pas avec les cumulatives actuelles : elles contiennent la pile de maintenance (SSU), qui n'est pas désinstallable, et l'outil refuse l'ensemble. C'est pourquoi on passe par DISM ou `Remove-WindowsPackage` sur le seul paquet *RollupFix*[^w11-lcu].

Une désinstallation **rouvre toutes les failles** corrigées par cette cumulative, puisqu'elle revient au niveau du mois précédent. Elle s'accompagne donc d'une dérogation datée (Ch.20), et il faut empêcher la réinstallation : sans changement d'approbation, le poste reprendra la même mise à jour à la recherche suivante.

> 💡 **Exemple — Quand la désinstallation est refusée**
>
> **0x800f0825** : le paquet ne peut pas être désinstallé, parce qu'il est permanent ou que le magasin a été nettoyé avec `/ResetBase`. Il ne reste alors que la correction par une version suivante, le KIR s'il existe, ou la restauration.

## 11.4 La machine ne démarre plus : WinRE

Après deux démarrages ratés de suite, Windows ouvre de lui-même l'environnement de récupération[^w11-winre]. On peut aussi y entrer volontairement (**Maj** maintenue en cliquant sur *Redémarrer*, ou `reagentc /boottore` suivi d'un redémarrage), ou démarrer sur une clé d'installation.

![Écran bleu Choisir une option de WinRE : Continuer, Utiliser un périphérique, Dépannage, Éteindre](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-winre-options.webp)

*L'écran d'accueil de WinRE, ici sur un serveur ; il est presque identique sur un poste. Tout ce qui suit se trouve sous « Dépannage » (*Troubleshoot*). Image : Microsoft, documentation [Windows Server 2012 R2 startup failure](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/windows-server-2012r2-boot-failure-platform-update), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Le chemin à suivre va du plus léger au plus lourd :

1. **Réparation du démarrage** : *Dépannage > Options avancées > Outil de redémarrage système*. Sans risque, à essayer une fois.
2. **Désinstaller la dernière mise à jour de qualité** : *Options avancées > Désinstaller des mises à jour*. C'est l'option la plus utile après un Patch Tuesday, et la plus ignorée.
3. **Mode sans échec** : *Paramètres de démarrage*, puis 4 ou 5. Si Windows démarre ainsi, la cause est probablement un pilote ou un logiciel tiers.
4. **Invite de commandes**, pour intervenir à la main sur le Windows éteint.

Depuis l'invite, le système n'est plus « en ligne » : on désigne son disque avec `/Image`. La lettre peut différer de celle d'habitude, d'où la première commande.

```cmd
:: Quelle lettre porte Windows ici ?
bcdedit | find "osdevice"

:: Le disque est-il chiffré ? Le déverrouiller avec la clé de récupération
manage-bde -status
manage-bde -unlock C: -RecoveryPassword <48 chiffres>

:: Annuler les opérations de maintenance restées en suspens
DISM /Image:C:\ /Cleanup-Image /RevertPendingActions

:: Lister les paquets, puis retirer la dernière cumulative
DISM /Image:C:\ /Get-Packages /Format:Table
DISM /Image:C:\ /Remove-Package /PackageName:<Package_for_RollupFix~…>

:: Vérifier le disque et les fichiers système
chkdsk C: /f
sfc /scannow /offbootdir=C:\ /offwindir=C:\Windows
```


`/RevertPendingActions` s'adresse à un cas précis : la machine boucle sur « Annulation des modifications » ou reste bloquée pendant la configuration des mises à jour. La commande ne s'emploie que **hors ligne**, et sur un système qui ne démarre plus.

Une boucle n'en est pas toujours une. Une cumulative peut afficher longtemps « Traitement en cours, 30 % » sur un disque lent. Tant que le disque travaille, attendre : **couper l'alimentation pendant cette phase est la première cause de magasin corrompu**.

## 11.5 La clé BitLocker, avant d'en avoir besoin

Sur un poste chiffré, rien de ce qui précède n'est possible sans la clé de récupération. Elle est aussi demandée au démarrage après certains changements de firmware ou de Secure Boot, donc parfois à cause d'une mise à jour. Où la trouver :

- dans **Active Directory**, onglet *Récupération BitLocker* de l'objet ordinateur, si la stratégie de sauvegarde était en place **avant** le chiffrement ;
- dans **Entra ID** ou **Intune**, sur la fiche de l'appareil ;
- pour un poste personnel, dans le compte Microsoft de son propriétaire.

```powershell
# La clé de ce poste est-elle bien sauvegardée ? Relever l'identifiant, puis le comparer à l'annuaire
(Get-BitLockerVolume C:).KeyProtector | Where-Object KeyProtectorType -eq 'RecoveryPassword' | Select-Object KeyProtectorId

# Avant une mise à jour de firmware : suspendre la protection pour un redémarrage
Suspend-BitLocker -MountPoint C: -RebootCount 1
```


Suspendre ne déchiffre pas le disque : la protection se réactive d'elle-même après le redémarrage[^w11-bitl].

> ✅ **Bonne pratique — Contrôler dix clés par trimestre**
>
> Tirer dix postes au hasard et vérifier que leur clé se trouve dans l'annuaire. Découvrir que la sauvegarde ne marchait pas se fait mieux un mardi calme que le matin où quarante portables demandent leur clé.

## 11.6 Les retours en arrière plus larges

Quand désinstaller ne suffit pas, Windows 11 propose plusieurs niveaux de récupération. Microsoft les a complétés en 2026, et l'éventail est aujourd'hui le suivant[^w11-rec] :

| Moyen | Ce qu'il fait | Ce qu'on perd | Disponibilité |
|---|---|---|---|
| **Réinstaller la version actuelle** (*Résoudre les problèmes à l'aide de Windows Update*) | réinstalle Windows par-dessus lui-même | rien : applications, fichiers et réglages conservés | Windows 11 ; peut être bloqué par les stratégies d'entreprise |
| **Point-in-time restore** | revient à un point enregistré automatiquement | tout ce qui a changé depuis, fichiers locaux compris | Windows 11 25H2 et suivants ; un point toutes les 24 h, gardé 72 h |
| **Réinitialiser ce PC** | réinstalle Windows | les applications ; les fichiers selon l'option choisie | partout |
| **Reconstruction par le cloud** (*cloud rebuild*) | télécharge et réinstalle tout | tout | en préversion au moment de l'écriture |
| **Remasterisation** | réapplique l'image de l'entreprise | tout le contenu local | partout ; souvent le plus rapide pour un poste standard |

Le bon choix dépend moins de la technique que du temps. Si le poste ne contient rien d'unique (documents sur le réseau ou dans OneDrive), **le remplacer en trente minutes vaut mieux que le réparer en quatre heures**. Fixer une limite dans la procédure (« après 45 minutes, on remasterise ») évite l'acharnement.

Pour un **serveur**, la logique est inverse : il est unique. La récupération passe par la restauration de la sauvegarde ou de l'instantané pris juste avant l'intervention, d'où l'importance de vérifier qu'il existe **avant** d'installer. Exception de taille : on ne restaure pas un **contrôleur de domaine** comme une machine ordinaire. Tant qu'il en reste un sain, il est souvent plus sûr de le reconstruire et de laisser la réplication faire son travail.

## 11.7 La panne massive : *Quick Machine Recovery*

En juillet 2024, un fichier défectueux d'un éditeur de sécurité a rendu impossible le démarrage de millions de PC, qu'il a fallu réparer **un par un, à la main**. Microsoft en a tiré une fonction, *Quick Machine Recovery* : une machine qui échoue plusieurs fois à démarrer passe dans WinRE, se connecte au réseau, demande à Windows Update s'il existe une correction pour cette panne et l'applique[^w11-qmr].

Trois points à connaître :

- elle est **activée par défaut** sur les éditions Famille et les Pro non gérées, mais **désactivée** sur les éditions Entreprise et Éducation, sur les Pro jointes à un domaine et sur Server 2025. En entreprise, il faut donc décider de l'activer ;
- elle a besoin d'un **réseau depuis WinRE** : filaire, ou Wi-Fi protégé par un simple mot de passe. Un Wi-Fi d'entreprise par certificat ne convient pas ;
- elle ne corrige que ce que Microsoft a publié pour une panne étendue. Ce n'est pas un outil de réparation général.

```cmd
:: WinRE est-il actif, et sur quelle partition ?
reagentc /info
:: Configuration actuelle de Quick Machine Recovery
reagentc /getrecoverysettings
```


Le premier résultat compte même sans cette fonction : un poste dont WinRE est **désactivé** n'a aucun filet de sécurité. L'indicateur se collecte à distance et devrait figurer dans l'inventaire.

## 11.8 Codes d'erreur complémentaires

Ces codes complètent ceux du Ch.10. Ils sont moins fréquents, mais chacun oriente vers une cause précise[^w11-err].

| Code | Ce qui se passe | Piste |
|---|---|---|
| `0x80070005` | accès refusé | droits sur un fichier ou une clé ; chercher l'heure exacte dans `CBS.log` ; antivirus |
| `0x80070020` | fichier utilisé par un autre programme | antivirus, sauvegarde ; redémarrage propre |
| `0x80070422` | service désactivé | remettre `wuauserv` en démarrage manuel ; chercher **qui** l'a désactivé |
| `0x80070570` | fichier corrompu ou illisible | disque, puis `RestoreHealth` |
| `0x80070BC9` | un redémarrage précédent n'est pas terminé | redémarrer, puis réessayer |
| `0x80200053` | un équipement filtre les téléchargements partiels | pare-feu ou proxy qui bloque les requêtes « par plage » (*range*) |
| `0x80242006` | métadonnées invalides | réinitialiser `SoftwareDistribution` |
| `0x80242014` | la fin d'installation est encore en cours | attendre, ou redémarrer |
| `0x80240020` | une session utilisateur est nécessaire | personne n'était connecté au moment prévu |
| `0x800f0821` / `0x800f0920` | la maintenance a dépassé son délai | machine trop lente : augmenter processeur et mémoire de la VM le temps de l'installation |
| `0x800f0825` | désinstallation impossible | voir plus haut |
| `0x800f0831` | une mise à jour précédente manque au magasin | réinstaller la KB que nomme `CBS.log`, puis réessayer |
| `0x80D02002` | aucun progrès du téléchargement | Delivery Optimization, pare-feu, proxy |

`0x800f0831` mérite un mot, car il a une résolution élégante. Windows a besoin de fichiers laissés par une cumulative **antérieure**, et ils manquent. `CBS.log` nomme le paquet fautif : télécharger cette KB dans le catalogue, l'installer, puis relancer la mise à jour du mois suffit le plus souvent.

## 11.9 Garder de quoi comprendre

Avant de remasteriser une machine représentative d'un problème étendu, copier les éléments qui disparaîtront avec elle :

```powershell
$dest = "C:\Temp\diag-$env:COMPUTERNAME-$(Get-Date -Format yyyyMMdd-HHmm)"
New-Item $dest -ItemType Directory | Out-Null
Get-WindowsUpdateLog -LogPath "$dest\WindowsUpdate.log"
Copy-Item C:\Windows\Logs\CBS, C:\Windows\Logs\DISM -Destination $dest -Recurse -ErrorAction SilentlyContinue
wevtutil epl System "$dest\System.evtx"
Get-WindowsPackage -Online | Export-Csv "$dest\paquets.csv" -NoTypeInformation
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' | Out-File "$dest\version.txt"
Compress-Archive $dest "$dest.zip"
```


Depuis WinRE, copier au minimum `C:\Windows\Logs\CBS`, `C:\Windows\System32\winevt\Logs\System.evtx` et, pour une mise à niveau, `C:\$WINDOWS.~BT\Sources\Panther` sur une clé USB. Ces fichiers seront aussi ce que demandera le support Microsoft si un dossier est ouvert.

> 🧵 **Fil rouge — Jeudi 21 mai 2026**
>
> 8 h 40, quatre portables du même modèle affichent l'écran bleu *INACCESSIBLE_BOOT_DEVICE* au siège. Ils sont tous dans le groupe pilote, qui a reçu la cumulative la veille au soir. Inès retire l'approbation avant d'ouvrir le premier capot, prévient le support, puis entre dans WinRE. La clé BitLocker est demandée ; elle est dans l'annuaire pour trois postes sur quatre. *Désinstaller la dernière mise à jour de qualité* : dix minutes, le poste redémarre. Le quatrième est remasterisé. L'après-midi, la comparaison avec un modèle sain montre un pilote de stockage vieux de trois ans. Mis à jour, le poste accepte la cumulative. Le déploiement reprend le vendredi, cette version du pilote devenant un prérequis. Karim retient deux choses : le groupe pilote contenait bien ce modèle, et une clé sur quatre manquait à l'annuaire.

> 📌 **À retenir**
>
> - Plusieurs machines touchées : suspendre d'abord, comprendre ensuite.
> - Une machine identique redémarrée sans la mise à jour départage redémarrage et correctif.
> - WinRE > *Désinstaller la dernière mise à jour de qualité* règle la plupart des démarrages cassés.
> - Pas de clé BitLocker, pas de récupération : contrôler la sauvegarde des clés et l'état de WinRE.
> - Poste : fixer une limite de temps puis remasteriser. Serveur : instantané ou sauvegarde vérifiés avant.

[^w11-lcu]: Microsoft Learn, [Servicing stack updates](https://learn.microsoft.com/en-us/windows/deployment/update/servicing-stack-updates) ; la procédure figure aussi dans chaque page de KB, section *If you want to remove the LCU*.
[^w11-winre]: Microsoft Learn, [Windows Recovery Environment (Windows RE)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-recovery-environment--windows-re--technical-reference).
[^w11-bitl]: Microsoft Learn, [BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview).
[^w11-rec]: Microsoft, [Windows device recovery in 2026: a guide for IT pros](https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-device-recovery-in-2026-a-guide-for-it-pros/4541207), août 2026.
[^w11-qmr]: Microsoft Learn, [Quick machine recovery](https://learn.microsoft.com/en-us/windows/configuration/quick-machine-recovery/).
[^w11-err]: Microsoft Learn, [Common Windows Update errors](https://learn.microsoft.com/en-us/troubleshoot/windows-client/installing-updates-features-roles/common-windows-update-errors).

---
