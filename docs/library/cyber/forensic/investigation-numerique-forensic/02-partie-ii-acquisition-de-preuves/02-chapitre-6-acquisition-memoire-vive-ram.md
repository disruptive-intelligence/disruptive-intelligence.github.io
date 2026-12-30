---
title: Chapitre 6 — Acquisition mémoire vive (RAM)
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie II — Acquisition de preuves
  - index.md
---

## 6.1 Pourquoi le dump RAM est non négociable

La mémoire vive contient des données qui n'existent nulle part ailleurs et qui disparaissent irrémédiablement à l'extinction de la machine. Les processus en cours d'exécution (y compris les malwares fileless qui ne sont jamais écrits sur le disque), les connexions réseau actives (vers le C2, vers les machines latéralisées), les credentials en clair (selon la configuration : empreintes NTLM et clés Kerberos dans le processus LSASS, voir 17.1), les clés de chiffrement en mémoire (BitLocker, VeraCrypt, LUKS), et les commandes récemment exécutées (historique de la console, arguments des processus).

![Vue au microscope d’une puce de mémoire : quatre grands blocs réguliers entourés de circuits](../../../../assets/investigation-numerique-forensic-puce-dram.webp)

*Une puce de mémoire vive vue au microscope. Chaque bit est une charge minuscule qu’il faut rafraîchir plusieurs fois par seconde : sans courant, tout s’efface. Image : ZeptoBars, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MT4C1024-HD.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

La règle est simple : si la machine est allumée, on dumpe la RAM en premier.[^rfc-3227] Avant de l'isoler du réseau, avant de la saisir, avant de la déplacer, et surtout avant de l'éteindre. La perte de la RAM est irréversible. Deux exceptions : une destruction en cours (voir 3.1), et un parc où l'on ne peut pas tout capturer. Dans ce cas, on capture la mémoire des quelques machines qui comptent et on fait un triage sur les autres.

## 6.2 Outils d'acquisition mémoire

**DumpIt** (Comae/Magnet Forensics) : outil Windows le plus simple d'utilisation — un exécutable unique, double-clic, dump automatique de la RAM dans un fichier `.dmp` ou `.raw`. Rapide (quelques Go par minute selon le support de destination), minimal en overhead. Recommandé pour les situations d'urgence où la simplicité prime.

**WinPmem** (Velocidex) : outil Windows open source plus flexible que DumpIt. Produit un fichier raw. Plus configurable mais légèrement plus complexe d'utilisation.

**Magnet RAM Capture** : outil gratuit de Magnet Forensics avec interface graphique. Simple, fiable, mais Windows uniquement.

**LiME** (Linux Memory Extractor) : module kernel Linux pour l'acquisition mémoire. Chargé dynamiquement (`insmod lime.ko "path=/path/dump.lime format=lime"`), il capture la mémoire physique avec un impact minimal. Contrainte : le module doit être compilé pour la version **exacte** du noyau, sur une autre machine que celle analysée.

**AVML** (Microsoft, open source) : outil Linux en espace utilisateur, un seul binaire, sans module à compiler. Souvent le plus simple en urgence. Il échoue si le noyau est verrouillé (*lockdown*, fréquent avec Secure Boot).[^fo-avml]

> **Pour Linux, préparer l'analyse en même temps que la capture.** Volatility 3 a besoin d'une table de symboles correspondant au noyau. Relever la version exacte (`uname -r`) et conserver le paquet de symboles de débogage : sans eux, le dump est presque muet.

**Acquisition mémoire de VM.** C'est la situation la plus confortable : aucun outil ne tourne dans la VM, donc la mémoire n'est pas modifiée par la capture. Sous **VMware**, le snapshot ou la suspension produit un `.vmem` et un fichier `.vmsn` ou `.vmss`. Il faut **prendre les deux**, car le second contient des métadonnées dont Volatility a besoin. Sous **Hyper-V**, les versions actuelles écrivent un fichier `.vmrs` (les anciennes, `.bin` et `.vsv`), à convertir avant analyse.

**Acquisition à distance :** Velociraptor permet de déclencher un dump mémoire à distance sur n'importe quelle machine équipée de l'agent, sans intervention physique. F-Response offre une capacité similaire via un accès réseau au disque et à la mémoire de machines distantes.

## 6.3 Pagefile et hiberfil : mémoire persistante

Le **pagefile.sys** (Windows) est le fichier d'échange — quand la RAM est pleine, Windows y déplace des pages mémoire. Ces pages peuvent contenir des fragments de processus, des credentials, des URLs, et d'autres données. Le pagefile persiste sur le disque même après un reboot — c'est une source de mémoire « fossile » quand le dump RAM n'a pas été fait à temps.

Le **hiberfil.sys** (Windows) est le fichier d'hibernation : une copie compressée de la mémoire, écrite au moment de la mise en veille prolongée. Sur les ordinateurs portables, l'hibernation est fréquente, et cette source est souvent négligée. Elle a pourtant trois limites.[^fo-hiber]

La première est le **démarrage rapide**. Depuis Windows 10, un arrêt normal écrit aussi ce fichier, mais il ne contient alors que la session du noyau, sans aucun processus de l'utilisateur. La deuxième est qu'il n'existe **qu'une seule photo** : le fichier est réécrit à chaque cycle, sans historique.

La troisième est le **format**, qui change selon la version de Windows. Volatility 3 n'a pas de plugin dédié. Il faut d'abord convertir le fichier en image brute avec un outil spécialisé (Hibr2Bin de Magnet, Hibernation Recon d'Arsenal).

Sous Linux, le **swap** joue un rôle similaire au pagefile (fichier ou partition d'échange), et le suspend-to-disk écrit la RAM dans la partition swap.

## 6.4 Workflow d'arrivée sur une machine allumée

L'ordre des opérations quand l'analyste arrive sur une machine allumée et potentiellement compromise :

1. **Documenter l'état initial** : photographier l'écran (ce qui est affiché), noter l'heure système (pour calibrer les timestamps), identifier les processus visibles.
2. **Dump RAM** : exécuter DumpIt ou WinPmem depuis une clé USB. Ne pas installer d'outil sur le disque de la machine (on contaminerait la preuve). Durée : 10-20 minutes selon la quantité de RAM.
3. **Triage KAPE** (optionnel si le temps le permet) : collecte des artefacts système depuis la clé USB. Durée : 5-10 minutes.
4. **Capturer l'état réseau** : `netstat -ano` (Windows) ou `ss -tunap` (Linux). Les connexions figurent aussi dans le dump mémoire ; cette commande donne une lecture immédiate, utile si le dump se révèle illisible. Sur un serveur très volatil, la faire juste avant le dump.
5. **Isoler du réseau** : par l'EDR si possible (réversible, à distance, sans toucher à la machine), sinon en débranchant le câble ou en changeant le port de VLAN. Sur un poste chiffré, éviter toute action qui verrouille ou redémarre la session.
6. **Acquisition disque** : si nécessaire, avec write blocker.

> **Alerte :** L'exécution de DumpIt ou de KAPE modifie la mémoire de la machine (l'outil lui-même charge du code en mémoire, crée des processus, alloue des pages). C'est inévitable et documenté — l'analyste note dans le journal que le dump a modifié l'état mémoire et que les artefacts de l'outil de collecte seront visibles dans l'analyse. Ce compromis est accepté car l'alternative (ne pas dumper la RAM) est pire.

## 6.5 Fil rouge — MUSIC BOX : le dump RAM critique

> **🔬 MUSIC BOX — Épisode 6**
>
> Vendredi soir, 19h15. Claire arrive devant WKS-RD-047. L'écran affiche le bureau Windows avec plusieurs fenêtres ouvertes. Elle photographie l'écran (capture de l'état visuel), note l'heure système (19h15:23, UTC+1), et insère sa clé USB contenant DumpIt.
>
> Le dump prend 14 minutes (32 Go de RAM). Le hash SHA-256 est calculé immédiatement : `a7f3e2d8...`. Claire note dans le journal : « 19h15 — début dump RAM WKS-RD-047 avec DumpIt v2.1 depuis USB. 19h29 — fin du dump. SHA-256 : a7f3e2d8... Taille : 34 359 738 368 octets. La machine n'a pas été éteinte ni isolée du réseau avant le dump pour préserver les connexions actives. L'outil DumpIt a modifié l'état mémoire (attendu). »
>
> Ce dump sera la pièce maîtresse de l'investigation : c'est grâce à lui que l'équipe identifiera le processus svchost injecté, les connexions vers le C2 en Asie du Sud-Est, et les identifiants de 8 comptes dans la mémoire de LSASS.

[^rfc-3227]: IETF, [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), *Guidelines for Evidence Collection and Archiving*, février 2002 : collecter du plus volatil au moins volatil.
[^fo-avml]: Microsoft, [dépôt AVML](https://github.com/microsoft/avml).
[^fo-hiber]: Magnet Forensics, [Inside hiberfil.sys](https://www.magnetforensics.com/blog/when-windows-takes-a-nap-and-leaves-you-evidence-inside-hiberfil-sys/).

---
