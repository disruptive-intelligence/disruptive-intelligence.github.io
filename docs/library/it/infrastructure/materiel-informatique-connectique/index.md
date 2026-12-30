---
title: Matériel informatique & connectique
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
format: cours
revue: '2026-12-30'
---

*Composants • Serveurs • Écrans • Connectique • Réseau physique • Énergie • Sécurité matérielle • Diagnostic*

**Cours complet, du niveau débutant au niveau intermédiaire** — 47 chapitres, 12 parties, 11 pannes traitées, 7 fiches réflexes, 5 exercices. *À jour au 30 décembre 2026.*

---

## Table des matières

- [Comment lire ce cours](#comment-lire-ce-cours)
- **Partie 1 — Fondations physiques**
    - [1. Électricité, signal et énergie](01-partie-1-fondations-physiques.md#1-electricite-signal-et-energie)
    - [2. Connecteur, câble, protocole : la distinction fondatrice](01-partie-1-fondations-physiques.md#2-connecteur-cable-protocole-la-distinction-fondatrice)
- **Partie 2 — Composants internes d'un PC**
    - [3. Vue d'ensemble et chaîne de démarrage](02-partie-2-composants-internes-d-un-pc.md#3-vue-densemble-et-chaine-de-demarrage)
    - [4. Le processeur (CPU) : socket, cœurs, architecture](02-partie-2-composants-internes-d-un-pc.md#4-le-processeur-cpu-socket-curs-architecture)
    - [5. Carte mère : chipset, VRM, lignes PCIe](02-partie-2-composants-internes-d-un-pc.md#5-carte-mere-chipset-vrm-lignes-pcie)
    - [6. PCIe en profondeur : lignes, versions, partage](02-partie-2-composants-internes-d-un-pc.md#6-pcie-en-profondeur-lignes-versions-partage)
    - [7. La mémoire vive (RAM)](02-partie-2-composants-internes-d-un-pc.md#7-la-memoire-vive-ram)
    - [8. Le stockage (HDD, SSD SATA, NVMe, M.2)](02-partie-2-composants-internes-d-un-pc.md#8-le-stockage-hdd-ssd-sata-nvme-m2)
    - [9. La carte graphique (GPU)](02-partie-2-composants-internes-d-un-pc.md#9-la-carte-graphique-gpu)
    - [10. Alimentation, refroidissement et boîtier](02-partie-2-composants-internes-d-un-pc.md#10-alimentation-refroidissement-et-boitier)
    - [11. Firmware, BIOS/UEFI, TPM et Secure Boot](02-partie-2-composants-internes-d-un-pc.md#11-firmware-biosuefi-tpm-et-secure-boot)
- **Partie 3 — Portables, mini-PC et stations de travail**
    - [12. PC portables et mini-PC](03-partie-3-portables-mini-pc-et-stations-de-travail.md#12-pc-portables-et-mini-pc)
    - [13. Stations de travail](03-partie-3-portables-mini-pc-et-stations-de-travail.md#13-stations-de-travail)
- **Partie 4 — Serveurs et infrastructure professionnelle**
    - [14. Qu'est-ce qu'un serveur ? Formats et redondance](04-partie-4-serveurs-et-infrastructure-professionnell.md#14-quest-ce-quun-serveur-formats-et-redondance)
    - [15. Composants serveur et gestion hors-bande](04-partie-4-serveurs-et-infrastructure-professionnell.md#15-composants-serveur-et-gestion-hors-bande)
    - [16. RAID matériel vs logiciel, HBA, backplane](04-partie-4-serveurs-et-infrastructure-professionnell.md#16-raid-materiel-vs-logiciel-hba-backplane)
    - [17. Stockage en réseau : DAS, NAS, SAN](04-partie-4-serveurs-et-infrastructure-professionnell.md#17-stockage-en-reseau-das-nas-san)
    - [18. La baie : switch, routeur, firewall, PDU, brassage](04-partie-4-serveurs-et-infrastructure-professionnell.md#18-la-baie-switch-routeur-firewall-pdu-brassage)
- **Partie 5 — Écrans et affichage**
    - [19. Comprendre un écran : résolution, densité, dalle](05-partie-5-ecrans-et-affichage.md#19-comprendre-un-ecran-resolution-densite-dalle)
    - [20. Fréquence, fluidité, VRR et latence](05-partie-5-ecrans-et-affichage.md#20-frequence-fluidite-vrr-et-latence)
    - [21. HDR, couleurs et calibration](05-partie-5-ecrans-et-affichage.md#21-hdr-couleurs-et-calibration)
    - [22. TV vs écran PC](05-partie-5-ecrans-et-affichage.md#22-tv-vs-ecran-pc)
- **Partie 6 — Connectiques vidéo**
    - [23. VGA et DVI (l'héritage analogique)](06-partie-6-connectiques-video.md#23-vga-et-dvi-lheritage-analogique)
    - [24. HDMI (jusqu'à 2.2 / Ultra96)](06-partie-6-connectiques-video.md#24-hdmi-jusqua-22-ultra96)
    - [25. DisplayPort](06-partie-6-connectiques-video.md#25-displayport)
    - [26. Vidéo sur USB-C et choix d'une connectique vidéo](06-partie-6-connectiques-video.md#26-video-sur-usb-c-et-choix-dune-connectique-video)
- **Partie 7 — USB, Thunderbolt et périphériques**
    - [27. Comprendre l'USB : connecteurs et standards](07-partie-7-usb-thunderbolt-et-peripheriques.md#27-comprendre-lusb-connecteurs-et-standards)
    - [28. USB-C, USB4 et USB Power Delivery](07-partie-7-usb-thunderbolt-et-peripheriques.md#28-usb-c-usb4-et-usb-power-delivery)
    - [29. Thunderbolt (jusqu'à Thunderbolt 5)](07-partie-7-usb-thunderbolt-et-peripheriques.md#29-thunderbolt-jusqua-thunderbolt-5)
    - [30. Périphériques, hubs et docks](07-partie-7-usb-thunderbolt-et-peripheriques.md#30-peripheriques-hubs-et-docks)
- **Partie 8 — Audio**
    - [31. Jack, audio numérique et DAC](08-partie-8-audio.md#31-jack-audio-numerique-et-dac)
    - [32. XLR, alimentation fantôme et audio pro](08-partie-8-audio.md#32-xlr-alimentation-fantome-et-audio-pro)
    - [33. Bluetooth et audio du salon](08-partie-8-audio.md#33-bluetooth-et-audio-du-salon)
- **Partie 9 — Réseau physique et télécom**
    - [34. RJ45, Ethernet et catégories de câbles](09-partie-9-reseau-physique-et-telecom.md#34-rj45-ethernet-et-categories-de-cables)
    - [35. PoE en détail](09-partie-9-reseau-physique-et-telecom.md#35-poe-en-detail)
    - [36. Fibre optique, SFP/SFP+ et téléphonie](09-partie-9-reseau-physique-et-telecom.md#36-fibre-optique-sfpsfp-et-telephonie)
    - [37. Wi-Fi (jusqu'à Wi-Fi 7) et protocoles sans fil](09-partie-9-reseau-physique-et-telecom.md#37-wi-fi-jusqua-wi-fi-7-et-protocoles-sans-fil)
    - [38. Câblage domestique et baie de brassage](09-partie-9-reseau-physique-et-telecom.md#38-cablage-domestique-et-baie-de-brassage)
- **Partie 10 — Énergie : chargeurs, batteries, protection**
    - [39. Chargeurs, charge rapide et charge sans fil](10-partie-10-energie-chargeurs-batteries-protection.md#39-chargeurs-charge-rapide-et-charge-sans-fil)
    - [40. Batteries lithium-ion](10-partie-10-energie-chargeurs-batteries-protection.md#40-batteries-lithium-ion)
    - [41. Charge des véhicules électriques](10-partie-10-energie-chargeurs-batteries-protection.md#41-charge-des-vehicules-electriques)
    - [42. Onduleurs et protection électrique](10-partie-10-energie-chargeurs-batteries-protection.md#42-onduleurs-et-protection-electrique)
- **Partie 11 — Matériel domestique, multimédia et sécurité matérielle**
    - [43. Box, TV connectée, consoles, NAS, impression](11-partie-11-materiel-domestique-multimedia-et-securi.md#43-box-tv-connectee-consoles-nas-impression)
    - [44. Sécurité matérielle : USB malveillant, firmware, DMA, équipements exposés](11-partie-11-materiel-domestique-multimedia-et-securi.md#44-securite-materielle)
- **Partie 12 — Choisir et diagnostiquer**
    - [45. Lire une fiche technique (PC, écran, câble)](12-partie-12-choisir-et-diagnostiquer/index.md#45-lire-une-fiche-technique-pc-ecran-cable)
    - [46. Choisir selon l'usage](12-partie-12-choisir-et-diagnostiquer/index.md#46-choisir-selon-lusage)
    - [47. Manuel de diagnostic matériel](12-partie-12-choisir-et-diagnostiquer/index.md#47-manuel-de-diagnostic-materiel)
    - [Conclusion : la culture matérielle en deux idées](12-partie-12-choisir-et-diagnostiquer/index.md#conclusion-la-culture-materielle-en-deux-idees)
- **Annexes**
    - [Annexe A — Sources et standards à surveiller](12-partie-12-choisir-et-diagnostiquer/01-annexes.md#annexe-a-sources-et-standards-a-surveiller)
    - [Annexe B — Fiches réflexes](12-partie-12-choisir-et-diagnostiquer/01-annexes.md#annexe-b-fiches-reflexes)
    - [Annexe C — Cinq mini-labs de diagnostic (optionnels)](12-partie-12-choisir-et-diagnostiquer/01-annexes.md#annexe-c-cinq-mini-labs-de-diagnostic-optionnels)

---

## Comment lire ce cours

Le matériel se comprend mal quand on l'apprend par listes de sigles. Ce cours part d'une autre idée : chaque composant répond à un besoin, chaque prise a une histoire, et la plupart des pannes s'expliquent par deux ou trois principes simples.

Il s'adresse à une personne qui débute, et l'emmène jusqu'à un niveau intermédiaire solide. À la fin, vous devez pouvoir lire une fiche technique sans vous faire piéger, choisir un matériel adapté, diagnostiquer une panne avec méthode et tenir une conversation crédible avec un technicien, un administrateur système ou un analyste en cybersécurité.

La plupart des chapitres suivent trois temps. *Comprendre* d'abord : comment cela fonctionne réellement, au-delà du nom. *Choisir* ensuite : ce qu'une fiche technique dit, et ce qu'elle tait. *Diagnostiquer* enfin : pourquoi cela ne marche pas, et comment le prouver. S'y ajoute un quatrième regard, présent dans tout le cours, celui de la sécurité. Un port, une puce ou un boîtier sont aussi des portes d'entrée.

Vous trouverez dans le texte des **erreurs fréquentes**, qui signalent les pièges classiques, et des **cas concrets**, tirés du support, de l'administration système ou de la cybersécurité.

Deux idées structurent l'ensemble :

> **(1) Connecteur, câble et protocole sont trois choses distinctes.**
>
> **(2) La performance réelle d'une chaîne est toujours celle de son maillon le plus faible.**

Elles expliquent à elles seules une grande partie des incompréhensions, de l'écran 144 Hz bloqué à 60 Hz jusqu'au chargeur de 240 W qui ne charge qu'à 60 W. Le cours y reviendra sans cesse.

## Sommaire

- [Partie 1 — Fondations physiques](01-partie-1-fondations-physiques.md)
- [Partie 2 — Composants internes d'un PC](02-partie-2-composants-internes-d-un-pc.md)
- [Partie 3 — Portables, mini-PC et stations de travail](03-partie-3-portables-mini-pc-et-stations-de-travail.md)
- [Partie 4 — Serveurs et infrastructure professionnelle](04-partie-4-serveurs-et-infrastructure-professionnell.md)
- [Partie 5 — Écrans et affichage](05-partie-5-ecrans-et-affichage.md)
- [Partie 6 — Connectiques vidéo](06-partie-6-connectiques-video.md)
- [Partie 7 — USB, Thunderbolt et périphériques](07-partie-7-usb-thunderbolt-et-peripheriques.md)
- [Partie 8 — Audio](08-partie-8-audio.md)
- [Partie 9 — Réseau physique et télécom](09-partie-9-reseau-physique-et-telecom.md)
- [Partie 10 — Énergie : chargeurs, batteries, protection](10-partie-10-energie-chargeurs-batteries-protection.md)
- [Partie 11 — Matériel domestique, multimédia et sécurité matérielle](11-partie-11-materiel-domestique-multimedia-et-securi.md)
- [Partie 12 — Choisir et diagnostiquer](12-partie-12-choisir-et-diagnostiquer/index.md)
    - [Annexes](12-partie-12-choisir-et-diagnostiquer/01-annexes.md)
