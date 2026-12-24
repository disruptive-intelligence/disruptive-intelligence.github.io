---
title: Chapitre 10 — Sécurité matérielle
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 3 — Sécurité matérielle, racine de confiance et isolation
  - index.md
---

choix, supply chain, intégrité physique

## 10.1 Modèle d’attaque physique

L’attaquant physique est radicalement plus dangereux que l’attaquant distant. S’il a accès à ton appareil, même brièvement, la plupart des défenses logicielles s’effondrent. Quatre scénarios :

- **Vol opportuniste** : sac arraché, ordinateur oublié au café. Adversaire faible, mais accès total à l’appareil éteint puis allumé.
- **Evil maid** : accès temporaire pendant ton absence (chambre d’hôtel, bureau, frontière). Adversaire compétent : modification de firmware, ajout de keylogger matériel, clonage de disque, implantation de backdoor.
- **Saisie** : douane, perquisition, arrestation. Adversaire étatique avec accès quasi illimité à l’appareil.
- **Coercition** : tu es présent et contraint de fournir codes et accès. Aucune défense technique pure n’y résiste totalement.

Le chiffrement complet (Ch 12) protège contre le vol et la saisie *si l’appareil est éteint, ou redémarré et jamais déverrouillé depuis (BFU, Before First Unlock)*. Il protège peu contre evil maid (qui agit sur l’appareil éteint mais peut pré-installer des éléments qui s’activeront après ton déverrouillage). Il ne protège pas contre coercition.

## 10.2 Choix de matériel : coprocesseurs de sécurité

Les laptops modernes intègrent souvent un coprocesseur dédié à la sécurité, qui isole les opérations cryptographiques sensibles du processeur principal :

- **Apple Silicon (série M)** : Secure Enclave intégré au SoC, gère les clés de chiffrement FileVault, Touch ID, déverrouillage. Architecture mature et auditée.
- **Microsoft Pluton** : disponible sur certains processeurs AMD Ryzen et Intel récents (à partir de 2022, généralisé en 2024-2025). Coprocesseur sécurisé directement dans le CPU.
- **Google Titan M2** sur Pixel : équivalent Secure Enclave côté Android, gère le déverrouillage, l’attestation, le stockage de clés.
- **TPM 2.0 discret** : sur la majorité des laptops Windows depuis 2021. Moins intégré qu’un coprocesseur dédié mais offre des garanties cryptographiques sérieuses (Ch 11).

**Conséquence pratique** : un Pixel récent sous GrapheneOS, un MacBook Apple Silicon ou un PC avec Pluton offrent de bien meilleures garanties matérielles qu’un ordinateur sans coprocesseur de sécurité.

**Le détail qui compte pour un téléphone** : c’est l’**élément sécurisé** qui limite le nombre d’essais de code. Sans lui, la mémoire peut être copiée puis attaquée hors ligne, et un code à 6 chiffres tombe vite. Des analyses publiées en 2026 montrent que beaucoup d’Android d’entrée de gamme à puce MediaTek sont dans ce cas, même éteints[^nessuno]. Un Pixel (Titan M2) ou un iPhone (Secure Enclave) impose au contraire des essais ralentis, sur l’appareil lui-même.

## 10.3 ThinkPad, Framework et le choix Linux

Pour ceux qui veulent du Linux durci, deux choix s’imposent :

- **ThinkPad** récents (T14, X1 Carbon, P-series) : bon support Linux, TPM 2.0, qualité industrielle, certaines références supportent Coreboot ou Heads (cf. Ch 11).
- **Framework Laptop** : modulaire, support Linux excellent, choix éthique sur la réparabilité.

Risque commun : les **mises à jour firmware** dépendent du constructeur. Sur ThinkPad, fwupd/LVFS gère bien. Sur d’autres marques, les firmwares restent obscurs et rarement mis à jour côté Linux.

## 10.4 Supply chain

L’attaquant peut intercepter ton matériel entre la commande et la livraison. Cas documentés : NSA TAO interceptait des routeurs Cisco avant livraison pour y implanter des backdoors (révélations Snowden). Pour un individu :

- Acheter directement en magasin physique limite l’interception postale.
- L’achat d’occasion expose à un matériel déjà modifié. Le cas n’est pas théorique : en 2024-2026, des familles de logiciels malveillants (BADBOX, Keenadu) ont été trouvées **préinstallées** sur des téléphones, tablettes et boîtiers TV Android de marques inconnues, vendus neufs.
- Le refurbishing professionnel certifié réduit ce risque sans l’éliminer.
- Pour les cibles à haut risque : achat en personne, dans un magasin choisi au dernier moment, paiement cash.

## 10.5 Détection d’intrusion physique

Tu ne peux pas empêcher l’evil maid si l’attaquant est compétent. Tu peux le *détecter*, ce qui change la stratégie défensive : un appareil suspecté de compromission n’est plus utilisé pour le sensible.

Techniques élémentaires :

- **Vis non standard** sur les panneaux d’accès (Torx Security, etc.).
- **Vernis à ongles pailleté** sur les vis et joints du boîtier : motif unique, photographié pour comparaison ultérieure.
- **Photo macro** de la disposition des composants internes lors de l’achat, pour comparaison.
- **Scellés** sur les ports USB inutilisés, numérotés et photographiés. Un scellé générique se remplace : c’est la photo qui fait la preuve.
- **Câble Kensington** ou solution équivalente quand l’appareil est en lieu non sûr.

Aucune de ces techniques n’arrête un attaquant gouvernemental sérieux, mais elles arrêtent l’attaquant moyen et imposent un coût supérieur au reste.

## 10.6 Mise au rebut sécurisée

Quand un appareil sort de ton circuit (revente, recyclage, panne), il emporte tes données. La référence est le **NIST SP 800-88, révision 2** (septembre 2025), qui renvoie à la norme IEEE 2883 pour la technique propre à chaque support[^nist88].

- **La meilleure préparation : chiffrer dès le premier jour.** Effacer revient alors à détruire la clé (*effacement cryptographique*), en quelques secondes. Un disque jamais chiffré n’a pas cette porte de sortie.
- **Disque mécanique (HDD)** : une réécriture complète suffit sur les disques modernes. Les secteurs réalloués par le disque y échappent, d’où l’intérêt du chiffrement préalable.
- **SSD** : la réécriture est peu fiable, car le contrôleur répartit les données dans des zones invisibles du système. Il faut une commande exécutée par le SSD lui-même :
    - NVMe : `nvme sanitize`, ou `nvme format --ses=2` pour l’effacement cryptographique ;
    - SATA : `hdparm --security-erase`, qui lance l’effacement interne. Ce n’est un effacement *cryptographique* que si le SSD chiffre tout en permanence.
- **Téléphones** : retirer le compte (iCloud, Google), puis réinitialiser. L’appareil étant chiffré, la réinitialisation détruit les clés. Retirer la carte SIM et la carte SD, et supprimer l’eSIM.
- **Appareil en panne ou secret très sensible** : destruction physique, puces comprises. Percer un SSD à côté de ses puces mémoire ne sert à rien.

## 10.7 Périphériques non fiables

USB et ports d’extension sont les vecteurs sous-estimés. BadUSB (Hak5 Rubber Ducky et clones) émule un clavier et tape des commandes à grande vitesse dès le branchement. Les câbles peuvent être piégés (O.MG cables).

Règles :

- Ne jamais brancher un périphérique USB inconnu.
- Pour une charge en public : ta propre prise murale, ou un câble ou adaptateur **charge seule**, sans fils de données. L’attaque *ChoiceJacking* (2025) a montré qu’un chargeur piégé peut valider à ta place la demande de connexion sur un téléphone non mis à jour.
- Sur mobile, bloquer l’USB quand l’écran est verrouillé (Ch 15) : c’est par là que passent les outils d’extraction.
- Sur Linux, `usbguard` bloque les périphériques USB non autorisés.
- Sur Windows, les stratégies d’installation de périphériques et les règles de Defender sur les supports amovibles jouent ce rôle.

**Les écouteurs aussi.** La faille **WhisperPair** (CVE-2025-36911, janvier 2026) permet d’appairer de force des écouteurs ou casques compatibles Google Fast Pair, sans action de leur propriétaire, puis d’écouter par leur micro ou de suivre leur position[^whisper]. Elle vise l’accessoire, même utilisé avec un iPhone.

- Mets à jour le **micrologiciel** des écouteurs avec l’application du fabricant : mettre à jour le téléphone ne suffit pas.
- Pour une réunion ou un rendez-vous sensible : pas d’écouteurs, de montre ni de lunettes connectées.

## 10.8 Webcam, micro, capteurs

**Caméra** : un cache physique est simple et efficace. Sur MacBook, Apple déconseille les caches épais, qui peuvent fendre l’écran à la fermeture ; un morceau d’adhésif fin suffit.

**Micro** : Framework propose des interrupteurs matériels pour la caméra et le micro. Sur la plupart des ThinkPad, le volet ne concerne que la caméra. Les MacBook récents coupent le micro matériellement **quand le capot est fermé**. Partout ailleurs, la désactivation est logicielle : un code malveillant privilégié peut la contourner.

**Smartphone** : les pastilles verte et orange, comme les interrupteurs globaux d’Android et de GrapheneOS, sont gérés par le système. Ils arrêtent une application trop curieuse, pas un spyware qui contrôle le système. La seule garantie contre un micro compromis, c’est que **l’appareil ne soit pas dans la pièce**.

> 🟩 **À retenir du chapitre 10**
>
> - Attaquant physique > attaquant distant. Le matériel est la racine.
> - Coprocesseurs de sécurité (Secure Enclave, Pluton, Titan M2) changent la donne.
> - Tu ne peux pas empêcher l’evil maid compétent, tu peux le détecter.
> - Disposal sécurisé : chiffrer dès le départ, puis effacement par la commande interne du SSD.
> - Le minimum réaliste pour la plupart : laptop récent avec TPM 2.0, BitLocker/FileVault/LUKS, vis vernies, vigilance sur les USB.

[^nessuno]: Osservatorio Nessuno, [Demystifying phone unlocking tools: a technical overview](https://osservatorionessuno.org/blog/2026/05/demystifying-phone-unlocking-tools-a-technical-overview/), mai 2026.
[^nist88]: NIST, [SP 800-88 Rev. 2, Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final), septembre 2025.
[^whisper]: KU Leuven, [WhisperPair](https://whisperpair.eu/), janvier 2026.

-----
