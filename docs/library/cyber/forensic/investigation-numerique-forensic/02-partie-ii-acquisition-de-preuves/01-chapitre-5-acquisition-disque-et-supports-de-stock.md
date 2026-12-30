---
title: Chapitre 5 — Acquisition disque et supports de stockage
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie II — Acquisition de preuves
  - index.md
---

## 5.1 Principes fondamentaux

L'acquisition disque produit une copie bit-à-bit du support de stockage : chaque secteur est copié, y compris les espaces non alloués (où se trouvent les fichiers supprimés), le slack space (espace résiduel en fin de cluster), et, sur les disques ATA, les zones cachées (HPA, DCO). Ce n'est pas une simple copie de fichiers — c'est un clone exact du support au niveau des secteurs.

Le **write blocker** est le garant de l'intégrité. Un write blocker matériel (gamme OpenText Tableau, CRU WiebeTech) est un dispositif physique interposé entre le support source et la station d'acquisition qui empêche électriquement toute écriture sur le support. Un write blocker logiciel (sous Linux : règles udev ; un simple `mount -o ro` ne protège pas complètement, car certains systèmes de fichiers rejouent leur journal au montage) empêche les écritures au niveau du système d'exploitation. Le write blocker matériel est préféré en contexte judiciaire car il est physiquement vérifiable et indépendant du logiciel. Sans write blocker, le simple fait de connecter un disque à Windows modifie des métadonnées (timestamps d'accès, journaux du système de fichiers) — ce qui peut compromettre l'intégrité de la preuve.

La **vérification d'intégrité par double hash** (MD5 + SHA-256) est obligatoire. Le hash est calculé sur le support source avant l'acquisition, sur l'image produite immédiatement après l'acquisition, et éventuellement sur le support source après l'acquisition (pour vérifier que l'acquisition n'a rien modifié — ce qui serait le cas si le write blocker avait défailli). Si les hash correspondent, la copie est identique au support à cet instant.

![Petit boîtier noir relié à un disque dur par des câbles de données et d’alimentation](../../../../assets/investigation-numerique-forensic-pont-ecriture-bloquee.webp)

*Un bloqueur en écriture portable, entre le disque et la station d’analyse. Il laisse passer les lectures et refuse toute écriture. Image : ErrantX, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portable_forensic_tableau.JPG), domaine public.*

## 5.2 Acquisition physique vs logique

L'**acquisition physique** copie l'intégralité du support au niveau des secteurs — c'est la méthode privilégiée car elle capture tout, y compris les données supprimées et les zones cachées. Commande type sous Linux avec dc3dd :

```
dc3dd if=/dev/sdX hof=/path/image.dd hash=md5 hash=sha256 log=/path/acquisition.log
```


L'**acquisition logique** copie uniquement les fichiers visibles par le système de fichiers. Plus rapide et moins volumineuse, mais elle ne capture ni les fichiers supprimés, ni le slack space, ni les zones non allouées. L'acquisition logique est utilisée quand l'acquisition physique est impossible (VM en production accessible uniquement par réseau, volume chiffré qu'on ne peut pas déchiffrer hors ligne) ou quand le triage rapide suffit (combinée avec KAPE pour une collecte ciblée des artefacts).

## 5.3 HDD : le support le plus favorable

Les disques durs magnétiques (HDD) sont les plus favorables au forensic. Les données supprimées restent physiquement présentes sur le plateau magnétique tant que les secteurs n'ont pas été réécrits par de nouvelles données — ce qui peut prendre des mois ou des années dans les zones peu utilisées du disque. La récupération de fichiers supprimés sur HDD est souvent possible et productive.

![Disque dur ouvert : plateaux brillants empilés et bras de lecture](../../../../assets/investigation-numerique-forensic-disque-dur-ouvert.webp)

*L’intérieur d’un disque dur. Tant que la tête n’a pas réécrit une zone du plateau, l’ancienne donnée y reste lisible. Image : Eric Gaba, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Seagate_ST33232A_hard_disk_inner_view.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

Les zones cachées du disque — **HPA** (Host Protected Area) et **DCO** (Device Configuration Overlay) — sont des zones que le BIOS et le système d'exploitation ne voient pas normalement, mais qui peuvent contenir des données dissimulées. L'outil `hdparm` (Linux) détecte leur présence (`hdparm -N /dev/sdX` affiche la taille réelle vs la taille visible) et permet de les rendre accessibles pour l'acquisition. Les outils forensic commerciaux (EnCase, X-Ways) gèrent cette détection automatiquement.

> **HPA et DCO ne concernent que les disques ATA (SATA, IDE).** Un SSD NVMe a une autre notion : les *namespaces*, des portions du disque présentées comme des disques séparés. Vérifier combien il en existe avant de conclure que tout a été copié.

## 5.4 SSD : les défis du forensic moderne

Les SSD ont fondamentalement changé le forensic. Trois mécanismes posent problème.

![Barrette de circuit imprimé verte portant quatre grosses puces noires](../../../../assets/investigation-numerique-forensic-ssd-nvme.webp)

*Un SSD NVMe au format M.2. Les puces du bas stockent les données ; celle du haut, le contrôleur, décide seule où les écrire et quand les effacer. L’enquêteur ne parle qu’à elle. Image : User5515, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:1TB_2280_NVME_SSD.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

Le **TRIM** est une commande que le système d'exploitation envoie au SSD pour indiquer que des secteurs ne sont plus utilisés — le contrôleur du SSD peut alors effacer physiquement ces secteurs pour optimiser les performances d'écriture futures. Conséquence : les fichiers supprimés sur un SSD avec TRIM actif (c'est le cas par défaut sur tous les OS modernes depuis Windows 7, macOS 10.6, et Linux avec les filesystems récents) sont souvent irrécupérables, contrairement aux HDD. Le TRIM peut s'exécuter en quelques secondes après la suppression d'un fichier.

Le **garbage collection** est un processus interne au contrôleur SSD qui réorganise et nettoie les blocs de données de manière autonome — même sans commande du système d'exploitation. Le SSD peut effacer des données « supprimées » de sa propre initiative, à n'importe quel moment, y compris quand le disque est connecté via un write blocker (le write blocker empêche les écritures venant du système, mais pas les opérations internes du contrôleur).

Le **wear leveling** distribue les écritures sur toutes les cellules NAND pour équilibrer l'usure, ce qui signifie que les données ne sont pas nécessairement stockées à l'emplacement attendu au niveau des secteurs logiques.

**Ce que voit l'analyste après un TRIM.** La plupart des SSD actuels renvoient des **zéros** pour un secteur libéré, même si les cellules contiennent encore la donnée pendant un moment. Le pont en écriture n'y change rien : la lecture normale ne donne plus accès au contenu.[^fo-trim]

**En pratique**, l'acquisition doit être faite le plus vite possible, car le nettoyage interne continue dès que le disque est sous tension. Il ne faut jamais promettre de récupérer un fichier supprimé sur un SSD : c'est souvent impossible.

La donnée peut toutefois exister **ailleurs** : copies de volume (VSS), sauvegardes, corbeille, cloud, fichiers temporaires, mémoire vive. Et si le contenu est perdu, la **trace** reste souvent, puisque $MFT, $UsnJrnl et journaux prouvent que le fichier a existé.

Un dernier point surprend devant un tribunal. Deux acquisitions successives d'un même SSD peuvent donner deux empreintes différentes, à cause de ce nettoyage. L'expliquer dans le procès-verbal évite une contestation.

## 5.5 Stockage chiffré

Le chiffrement est un défi majeur. BitLocker (Windows), FileVault (macOS), LUKS (Linux) et VeraCrypt chiffrent le contenu du disque — sans la clé, l'image acquise est un bloc de données inexploitable. Stratégies de récupération :

Si la machine est **allumée et le volume déverrouillé**, la clé de chiffrement est en mémoire — d'où l'importance absolue du dump RAM avant toute extinction (Ch.6). Le dump mémoire peut livrer la clé de volume BitLocker, VeraCrypt ou LUKS avec un outil spécialisé. Pour FileVault, cela ne vaut que pour d'anciens Mac Intel : depuis les puces T2 et Apple Silicon, la clé reste dans l'enclave sécurisée.

La **recovery key** BitLocker est souvent stockée dans Active Directory ou Entra ID, dans le compte Microsoft de l'utilisateur, ou sur un support physique (papier, clé USB). La recovery key FileVault est stockable dans le compte Apple (iCloud) ou par un administrateur MDM. Les clés LUKS n'ont pas de recovery centralisé — si la passphrase est perdue et que la RAM n'a pas été dumpée, les données sont inaccessibles.

Le **TPM** (Trusted Platform Module) protège la clé BitLocker sur les machines modernes, mais il la libère automatiquement au boot normal — une acquisition à chaud (machine allumée avec le volume déverrouillé) contourne cette protection.

**Le chiffrement est devenu la règle.** Depuis Windows 11 24H2, une installation neuve active le chiffrement de l'appareil sur la plupart des PC, parfois sans que l'utilisateur le sache. Il faut donc demander la clé de récupération **avant** d'éteindre. La méthode la plus sûre reste administrative : on la récupère dans l'annuaire, et l'on vérifie qu'elle correspond à l'identifiant affiché par le volume.

**Le TPM seul n'est pas infranchissable.** Plusieurs contournements ont été publiés, dont YellowKey en mai 2026 (CVE-2026-45585), qui passe par l'environnement de récupération de Windows.[^fo-yellowkey] C'est une information de défense avant tout : un code PIN au démarrage protège les postes sensibles.

## 5.6 RAID, NAS et serveurs virtualisés

Les serveurs utilisent généralement des configurations RAID. Deux approches : acquisition disque par disque (acquérir individuellement chaque disque du RAID, puis reconstruire le volume logique avec X-Ways, Autopsy, ou `mdadm` — méthode la plus sûre car elle préserve les données brutes de chaque disque) ou acquisition du volume logique via le contrôleur (capture directe du volume RAID reconstruit — plus rapide, mais perte des données résiduelles au niveau physique).

Les **NAS** et serveurs de fichiers en production posent la question de l'acquisition à chaud. Un NAS ne peut pas toujours être éteint et retiré du rack (impact sur la production). L'acquisition à chaud — via le réseau (FTK Imager en mode réseau, ou `dd` via SSH) ou via un snapshot — est souvent le seul choix, mais elle est moins « propre » qu'une acquisition physique avec write blocker car le système de fichiers peut évoluer pendant la copie.

Les **machines virtuelles** sont un cas favorable : le fichier VMDK (VMware), VHDX (Hyper-V) ou QCOW2 (KVM/QEMU) **est** le disque.

**Suspendre** la VM écrit sa mémoire sur le disque et fige tout. C'est souvent le meilleur choix si le service peut s'arrêter. Sinon, on **prend un snapshot avec la mémoire**, puis on copie le disque de base **et** toute la chaîne de fichiers différentiels : oublier un fichier delta rend l'image incomplète. Un snapshot sans mémoire donne un disque dans l'état d'une coupure de courant. Il est exploitable, mais des écritures en attente peuvent manquer.

Les fichiers se hashent **après** la copie. On note aussi l'heure de l'hyperviseur, qui peut différer de celle de la VM.

## 5.7 Fil rouge — MUSIC BOX : l'acquisition disque

> **🔬 MUSIC BOX — Épisode 5**
>
> Samedi 9h00. Élise Fournier et le commissaire de justice sont sur site. L'acquisition formelle commence.
>
> **WKS-RD-047** (SSD NVMe 512 Go, Windows 11, BitLocker activé) : la machine est encore allumée (le dump RAM a été fait la veille — la clé BitLocker est en mémoire). Trois étapes, dans cet ordre :
>
> 1. La **clé de récupération BitLocker** est extraite de l'annuaire et son identifiant comparé à celui du volume.
> 2. **Acquisition à chaud du volume déchiffré** avec FTK Imager depuis un disque externe, pour ne rien perdre si la clé ne fonctionnait pas.
> 3. Arrêt du poste, extraction du SSD, **image physique** par le pont PCIe en écriture bloquée. Format E01, segments de 4 Go, 45 minutes. L'image est chiffrée ; elle s'ouvre avec la clé de l'étape 1.
>
> SHA-256 calculés et vérifiés, numéros de série relevés, constat dressé, formulaire de chaîne de custody signé.
>
> **SRV-RD-01** (serveur Linux Ubuntu 22.04, RAID 5 × 4 disques de 2 To) : le serveur est en production, les expériences en cours ne peuvent pas être interrompues. Décision : collecte logique avec UAC, puis archive des répertoires `/home/`, `/var/log/`, `/tmp/` et `/opt/research/` envoyée vers le stockage de preuves. Image physique des quatre disques reportée à l'arrêt de maintenance (J+5). Hash calculé sur chaque archive. Le risque est écrit : pendant cinq jours, le serveur continue d'écrire et peut recouvrir des fichiers supprimés.

[^fo-trim]: Elcomsoft, [What TRIM, DRAT, and DZAT Really Mean for SSD Forensics](https://blog.elcomsoft.com/2025/06/what-trim-drat-and-dzat-really-mean-for-ssd-forensics/), 2025.
[^fo-yellowkey]: Eclypsium, [YellowKey: BitLocker bypass via Windows Recovery Environment](https://eclypsium.com/blog/yellowkey-bitlocker-bypass-windows-recovery-environment/) ; Elcomsoft, [A Decade of BitLocker Vulnerabilities](https://blog.elcomsoft.com/2026/05/a-decade-of-bitlocker-vulnerabilities-whats-patched-whats-not-and-what-still-works/), mai 2026.

---
