---
title: Chapitre 4 — Environnement technique et outils fondamentaux
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 4.1 Le lab forensic

Un laboratoire forensic est un environnement contrôlé dédié à l'analyse des preuves numériques. Son objectif est double : protéger l'intégrité des preuves et fournir les outils nécessaires à l'analyse.

Le **matériel** comprend des write blockers matériels (ponts OpenText Tableau, CRU WiebeTech — qui empêchent physiquement toute écriture sur le support source, indépendamment du logiciel ; **le modèle dépend de l'interface** : un pont SATA/IDE ne lit pas un SSD NVMe, il faut un pont PCIe avec l'adaptateur M.2 ou U.2), des duplicateurs forensic (Logicube Falcon Neo, Atola TaskForce — pour les acquisitions rapides avec hashing intégré), et des stations d'analyse puissantes (minimum 64 Go de RAM pour l'analyse mémoire avec Volatility, stockage rapide NVMe pour les images disque qui font souvent plusieurs centaines de Go, processeurs multi-cœurs pour le traitement de Super Timelines qui peuvent contenir des millions d'événements).

Le **réseau du lab** est isolé du réseau de production (on ne connecte jamais un support potentiellement compromis au réseau d'entreprise). Le stockage des preuves est sécurisé : coffre physique fermé à clé (ou salle avec contrôle d'accès et vidéosurveillance pour les investigations judiciaires), registre d'accès documentant chaque entrée/sortie de support.

![Boîtier noir à écran tactile, relié par un câble rouge à un disque dur posé sur le dessus](../../../../assets/investigation-numerique-forensic-duplicateur.webp)

*Un duplicateur autonome : il lit le disque source en écriture bloquée, écrit l’image et calcule les empreintes, sans ordinateur. Image : The wub, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Forensic_disk_imager.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 4.2 Distributions forensic

Plusieurs distributions Linux pré-configurées facilitent le travail forensic. **SIFT Workstation** (SANS Investigative Forensic Toolkit), maintenue par le SANS Institute, est la référence pédagogique et professionnelle — basée sur Ubuntu, elle contient Autopsy, Volatility, Plaso, RegRipper, les outils Eric Zimmerman (via Wine ou natifs), et des centaines d'outils spécialisés. **Tsurugi Linux** est une distribution très complète d'origine japonaise/italienne. **CSI Linux** est orientée investigation et OSINT. **Kali Linux**, connue pour le pentest, inclut un méta-paquet forensic (`kali-tools-forensics`). **REMnux** est spécialisée dans l'analyse de malware.

Le choix de la distribution est moins important que la maîtrise des outils qu'elle contient. Un analyste expert avec un Ubuntu nu et les bons outils installés sera plus efficace qu'un débutant avec la distribution la plus complète.

## 4.3 Outils open source vs commerciaux

Les outils forensic se répartissent en deux catégories. Les **outils open source** (Autopsy/The Sleuth Kit pour le disk forensics, Volatility 3 pour le memory forensics, Wireshark/Zeek pour le network forensics, Plaso pour la Super Timeline, RegRipper pour le registre Windows) sont gratuits, auditables (leur code source est vérifiable — argument important pour le contradictoire), et largement utilisés tant par les forces de l'ordre que par les cabinets privés. Les **outils commerciaux** (EnCase d'OpenText, FTK d'Exterro, X-Ways Forensics, Magnet AXIOM, Cellebrite UFED pour le mobile) offrent des interfaces intégrées, un support commercial, et sont parfois requis ou préférés par certaines juridictions ou certains clients institutionnels.

En 2026, les outils libres couvrent l'essentiel d'une enquête. **Autopsy** 4.23 (mai 2026) reste la plateforme graphique libre de référence pour le disque. **Volatility 3** joue ce rôle pour la mémoire. Il a atteint la parité avec Volatility 2 en mai 2025 ; Volatility 2 est abandonné et son dépôt archivé.[^fo-vol] Un tutoriel qui utilise `--profile` est donc périmé.

Autour d'eux, **Plaso**, **Timesketch**, **Hayabusa** et **Velociraptor** publient plusieurs versions par an. **MemProcFS** mérite aussi d'être connu : il présente un dump mémoire comme un dossier que l'on parcourt, ce qui est pratique pour un premier regard. Les outils d'Eric Zimmerman, enfin, ont transformé le forensic Windows en fournissant gratuitement des analyseurs spécialisés de qualité professionnelle (4.4).

> **Tester avant de faire confiance.** Un analyseur peut ignorer un format nouveau sans afficher d'erreur. Pour une conclusion qui compte, vérifier avec un second outil ou à la main dans la donnée brute. Le programme CFTT du NIST publie des tests d'outils, utiles à citer dans un rapport.

## 4.4 La suite Eric Zimmerman — l'outillage Windows forensics de référence

Eric Zimmerman est un ancien agent du FBI devenu formateur SANS, qui a développé une suite d'outils de parsing forensic pour Windows, devenus la référence de facto. Ces outils parsent les artefacts Windows bruts et produisent des résultats structurés (CSV) exploitables dans Timeline Explorer ou un tableur.

**MFTECmd** parse la $MFT (Master File Table) NTFS et produit une timeline de tous les fichiers avec leurs timestamps $SI et $FN — indispensable pour détecter le timestomping. **PECmd** parse le Prefetch — historique d'exécution des programmes avec dates, nombre d'exécutions, et fichiers chargés. **LECmd** parse les fichiers LNK (raccourcis) — révèlent les fichiers récemment ouverts, les chemins réseau accédés, les volumes USB connectés. **SBECmd** (ShellBags Explorer) parse les ShellBags du registre — historique complet de la navigation dans l'explorateur de fichiers. **JLECmd** parse les Jump Lists — fichiers récemment ouverts par application. **EvtxECmd** parse les Event Logs Windows (format evtx) en CSV structuré — beaucoup plus rapide et flexible que l'Event Viewer natif. **RECmd** parse le registre Windows en ligne de commande avec des batch files prédéfinies. **AmcacheParser** parse l'Amcache — programmes présents ou installés, avec hash SHA1. **AppCompatCacheParser** parse le ShimCache — chemins de programmes avec la date de modification du fichier. **SrumECmd** parse la base SRUM — consommation réseau et CPU par processus. **Timeline Explorer** est l'interface de visualisation qui permet de filtrer, trier, et analyser les CSV produits par tous les outils ci-dessus.

Ces outils sont gratuits, sur le site d'Eric Zimmerman[^fo-ez], et pré-installés dans SIFT Workstation.

Deux points pratiques évitent des erreurs. Ces outils tournent sur **.NET 10** depuis 2026. Ceux en ligne de commande fonctionnent aussi sous Linux et macOS avec `dotnet`, tandis que les interfaces graphiques restent sous Windows.

La **mise à jour** se fait avec `Get-ZimmermanTools`, qui télécharge l'ensemble. Il faut la lancer avant chaque enquête sur un Windows récent : la version 26H2 a changé le format de l'Amcache (voir 12.2), et un ancien AmcacheParser n'y voit presque rien. Pour la même raison, le rapport mentionne le nom et la version exacte de chaque outil utilisé.

## 4.5 Hashing et vérification d'intégrité

Le hashing est le mécanisme fondamental de vérification d'intégrité en forensic. Un hash est une empreinte numérique de taille fixe calculée à partir de l'intégralité des données : si un seul bit change, le hash change complètement. **MD5** (128 bits) est rapide mais vulnérable aux collisions : on sait depuis 2004 fabriquer deux fichiers différents qui ont le même hash.[^md5-2004] Une altération **accidentelle** reste détectée ; une substitution **volontaire** ne l'est pas. MD5 seul ne suffit donc plus. **SHA-256** (256 bits) est plus robuste et considéré comme sûr. SHA-256 seul suffit aujourd'hui. La pratique du **double hashing** (MD5 + SHA-256) reste courante : MD5 sert surtout à comparer avec d'anciennes bases d'empreintes.

Les outils standards sont `md5sum` et `sha256sum` (Linux), `Get-FileHash` (PowerShell), et `hashdeep` (multi-hash, récursif — utile pour hasher des répertoires entiers). Chaque acquisition doit être accompagnée de ses hash, notés dans le journal d'investigation et le formulaire de chaîne de custody.

## 4.6 Outils d'acquisition et formats d'images

L'acquisition bit-à-bit d'un disque se fait avec des outils spécifiques. La commande **dd** (Linux) est l'outil historique : `dd if=/dev/sdX of=/path/image.raw bs=4M status=progress` — simple, universel, mais sans hashing intégré ni barre de progression utile. **dc3dd** (développé par le centre cyber du ministère américain de la Défense) ajoute le hashing intégré, le logging, et la gestion des erreurs. **FTK Imager** (gratuit, Windows) est l'outil le plus utilisé en entreprise : interface graphique, hashing automatique, format E01, preview du contenu avant acquisition. Une ancienne version en ligne de commande existe pour Linux. **ewfacquire** (Linux, libre) produit aussi de l'E01. **Guymager** (Linux, open source) offre une acquisition multi-threadée rapide avec interface graphique.

Les formats d'images : le format **raw** (dd) est une copie exacte, secteur par secteur — simple mais volumineux (taille = taille du disque source) et sans métadonnées intégrées. Le format **E01** (EnCase/Expert Witness Format) compresse les données (réduction de 30-50 % typiquement), intègre les métadonnées (hash, notes, informations de case), et permet la segmentation en fichiers multiples — c'est le format le plus utilisé en forensic. Le format **AFF4** (Advanced Forensic Format 4) est un format ouvert moderne, conteneurisé, qui supporte le stockage de multiples types d'évidences dans un seul conteneur.

## 4.7 Outils de triage rapide

Les outils de triage collectent rapidement les artefacts les plus pertinents sans image complète du disque. **KAPE** (Kroll Artifact Parser and Extractor) utilise des targets (définitions de quels fichiers/artefacts collecter) et des modules (parsers pour analyser les artefacts collectés). Usage gratuit en interne, licence payante pour une mission facturée à un tiers. La commande `kape.exe --tsource C: --tdest E:\Output --target KapeTriage` collecte en quelques minutes les Event Logs, le registre, le Prefetch, l'Amcache, le ShimCache, la $MFT, le SRUM, les historiques navigateur, et d'autres artefacts clés. **Velociraptor** (open source, inspiré de GRR de Google et d'OSQuery, aujourd'hui porté par Rapid7)[^velociraptor] est un agent déployable sur tout un parc : il permet de lancer des collectes et des hunts à distance sur des centaines de machines simultanément via des requêtes VQL (Velociraptor Query Language). **DFIR-ORC** (développé par l'ANSSI)[^dfir-orc] est un outil de collecte français, conçu pour être exécuté sur de très grands parcs Windows sans installation (version 10.4 en décembre 2026). **UAC** (Unix-like Artifacts Collector) fait le même travail sur Linux, macOS, ESXi et les NAS : un script, sans dépendance, qui respecte l'ordre de volatilité.[^fo-uac]

> **Ces outils servent aussi aux attaquants.** En août 2025, le groupe Storm-2603 a installé une ancienne version de Velociraptor chez ses victimes pour garder un accès, avant de déployer les rançongiciels Warlock, LockBit et Babuk.[^fo-velo-abus] Deux réflexes : tenir la liste des serveurs Velociraptor légitimes et alerter sur tout autre client ; en enquête, ne pas écarter un outil parce qu'il est « de la maison ».

## 4.8 Environnement d'analyse

L'analyse se fait toujours sur une machine dédiée, jamais sur la machine source. L'environnement standard est une VM isolée du réseau, avec des snapshots pour pouvoir revenir en arrière si une manipulation corrompt l'état de l'analyse. Les images forensic sont montées en lecture seule dans la VM (sous Linux : `mount -o ro,loop,noexec image.raw /mnt/evidence` ; sur ext4, ajouter `noload`, sinon le montage rejoue le journal et modifie l'image). Arsenal Image Mounter (Windows) permet de monter des images E01 comme des disques virtuels accessibles en lecture seule. La configuration de l'environnement (version des outils, options utilisées, paramètres de montage) est documentée pour la reproductibilité.

## 4.9 Fil rouge — MUSIC BOX : le lab et l'acquisition initiale

> **🔬 MUSIC BOX — Épisode 4**
>
> Vendredi soir, 19h00. L'équipe met en place le dispositif d'investigation. Claire utilise sa station forensic portable (laptop avec 64 Go de RAM, 4 To NVMe, SIFT Workstation en VM, un pont en écriture bloquée SATA et un pont PCIe pour les SSD NVMe).
>
> **Acquisition mémoire (priorité absolue) :** DumpIt est exécuté sur WKS-RD-047 (machine allumée, session utilisateur active). Dump RAM : 32 Go, 14 minutes. Hash SHA-256 calculé immédiatement : `a7f3e2...`. Documenté dans le journal d'investigation et le formulaire de chaîne de custody.
>
> **Triage KAPE :** lancé sur WKS-RD-047 en parallèle du dump. Target : KapeTriage. Résultat : tous les artefacts Windows critiques collectés en 8 minutes. Hash calculé sur l'archive.
>
> **Acquisition disque prévue samedi matin** avec l'experte et le commissaire de justice — image E01 via FTK Imager.
>
> **Serveur R&D Linux (SRV-RD-01) :** la machine est en production et ne peut pas être éteinte (les expériences en cours seraient perdues). Décision : collecte à chaud avec UAC — état du système d'abord (processus, connexions), puis logs (`/var/log/`), historique bash, crontab, authorized_keys SSH et fichiers récemment modifiés. Image disque reportée à un arrêt de maintenance planifié (dans 5 jours).
>
> Choix du format : E01 pour l'image disque (compression, métadonnées intégrées, compatibilité Autopsy). Raw pour le dump mémoire (compatibilité Volatility 3).

[^md5-2004]: X. Wang et al., [*Collisions for Hash Functions MD4, MD5, HAVAL-128 and RIPEMD*](https://eprint.iacr.org/2004/199), 2004.
[^velociraptor]: Velociraptor, [histoire du projet](https://docs.velociraptor.app/docs/overview/history/).
[^dfir-orc]: ANSSI, [dépôt DFIR-ORC](https://github.com/DFIR-ORC/dfir-orc).
[^fo-vol]: Volatility Foundation, [annonce de la version de parité](https://volatilityfoundation.org/announcing-the-official-parity-release-of-volatility-3/), mai 2025.
[^fo-ez]: [Outils d'Eric Zimmerman](https://ericzimmerman.github.io/) et [journal des modifications](https://ericzimmerman.github.io/changelog/).
[^fo-uac]: [Dépôt UAC](https://github.com/tclahr/uac).
[^fo-velo-abus]: Cisco Talos, [Velociraptor leveraged in ransomware attacks](https://blog.talosintelligence.com/velociraptor-leveraged-in-ransomware-attacks/), octobre 2025.

---
