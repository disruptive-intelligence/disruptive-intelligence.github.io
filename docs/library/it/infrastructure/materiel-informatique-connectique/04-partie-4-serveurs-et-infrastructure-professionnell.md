---
title: Partie 4 — Serveurs et infrastructure professionnelle
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

On travaille tous les jours avec des serveurs sans jamais en voir. Cette partie ouvre la porte de la salle, avec ses machines plates, ses disques extractibles et ses équipements réseau. Pour comprendre comment ces éléments s'assemblent en système, poursuivez avec le cours [Architecture des systèmes d'information](../architecture-des-systemes-d-information/index.md).

## 14. Qu'est-ce qu'un serveur ? Formats et redondance

Un serveur n'est pas un « gros PC ». C'est une machine conçue pour *rester disponible en continu*. Un PC doit être rapide quand on s'en sert ; un serveur doit ne jamais s'arrêter.

Cette différence explique tout son matériel. Il tourne jour et nuit pendant des années. Ses éléments les plus fragiles sont doublés : alimentations, ventilateurs, disques. On les remplace *à chaud*, sans éteindre la machine. Et on l'administre à distance, même quand son système est en panne, grâce à un petit ordinateur intégré que décrit le [chapitre 15](#15-composants-serveur-et-gestion-hors-bande).

### Formats

La **tour** ressemble à un PC et convient à une petite structure sans salle dédiée. Le format **rack** est plat et se visse dans une baie de 19 pouces de large. Sa hauteur se compte en **U** : 1U mesure 4,45 cm. Une baie standard offre 42U, et l'on y additionne les hauteurs pour savoir ce qui tient. Un serveur 2U accueille plus de disques qu'un 1U, et ses ventilateurs, plus grands, font moins de bruit.

Les serveurs **lames** se glissent dans un châssis commun, qui fournit l'alimentation, le refroidissement et le réseau. La densité est excellente, mais tout dépend du châssis. Une **appliance**, enfin, réunit matériel et logiciel pour une fonction précise : pare-feu, sauvegarde, stockage. On l'installe vite, et l'on dépend de son éditeur pour chaque correctif.

![Serveur d'une hauteur d'une unité, capot retiré](../../../assets/materiel-informatique-connectique-serveur.webp)

*Un serveur d'une seule unité de hauteur, capot retiré. Tout est couché à plat, et les ventilateurs poussent l'air d'avant en arrière. Image : Rodzilla, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Inside_and_Rear_of_Webserver.jpg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/deed.fr).*

Dimensionner une baie ne consiste pas seulement à compter des U. Il faut aussi vérifier la puissance électrique disponible, la chaleur à évacuer et le poids admissible au sol. Une baie remplie de serveurs de calcul pour l'intelligence artificielle dépasse largement ce qu'une salle ordinaire peut refroidir par air, d'où l'essor du refroidissement liquide.

## 15. Composants serveur et gestion hors-bande

Les processeurs de serveur, **Xeon** chez Intel et **EPYC** chez AMD, offrent beaucoup de cœurs, beaucoup de lignes PCIe et une très grande capacité de mémoire ECC. Certaines cartes mères en accueillent deux. Les processeurs **ARM** progressent, surtout chez les grands fournisseurs de cloud.

Les **alimentations redondantes** n'ont d'intérêt que si on les branche sur *deux circuits électriques distincts*. Deux blocs sur la même multiprise protègent d'une panne de bloc, pas d'un disjoncteur qui saute. La **ventilation** suit un sens unique, de l'avant vers l'arrière, et les salles organisent des allées froides et des allées chaudes. Laisser un trou dans une baie sans plaque d'obturation suffit à faire recirculer l'air chaud.

### Gestion hors-bande (out-of-band) : iDRAC / iLO / IPMI

Un serveur contient un second ordinateur, minuscule et indépendant : le **BMC**, pour *Baseboard Management Controller*. Il a son propre processeur, son propre système, sa propre adresse réseau, et reste alimenté dès que le serveur est branché. Il fonctionne donc même si la machine principale est éteinte ou plantée.

Dell appelle le sien **iDRAC**, HPE l'appelle **iLO**, Lenovo **XClarity Controller**. **IPMI** est l'ancien protocole commun, conçu à une époque peu exigeante en sécurité. **Redfish**, plus moderne, le remplace peu à peu.

Grâce à lui, on peut à distance :

- allumer, éteindre ou redémarrer le serveur ;
- voir son écran dès les premières secondes du démarrage ;
- monter une image d'installation et réinstaller le système ;
- lire l'état du matériel, des températures aux disques en panne.

**Cas concret.** Un serveur ne répond plus à trois heures du matin. L'administrateur se connecte à l'iDRAC depuis chez lui, voit l'écran figé, force un redémarrage, corrige un réglage de l'UEFI et retourne se coucher. Sans cette fonction, il aurait dû traverser la ville.

**Sécurité.** Ce pouvoir en fait une cible de choix. Qui contrôle le BMC contrôle le serveur, en dessous de son système et de son antivirus. En juin 2025, l'agence américaine CISA a ajouté pour la première fois une faille de BMC à son catalogue des vulnérabilités exploitées. Elle touchait MegaRAC, un firmware d'AMI utilisé par plusieurs marques, et permettait de contourner complètement l'authentification[^m15-ami]. On n'expose donc *jamais* un BMC sur Internet. On le place dans un réseau d'administration isolé, on change les identifiants par défaut, on désactive IPMI quand on ne s'en sert pas, et l'on suit ses mises à jour comme celles du système.

## 16. RAID matériel vs logiciel, HBA, backplane

### Les niveaux de RAID

Le **RAID** assemble plusieurs disques pour gagner en sécurité, en vitesse, ou les deux.

| Niveau | Principe | Pannes supportées | À savoir |
|---|---|---|---|
| **RAID 0** | Données réparties | Aucune | Rapide ; un disque mort et tout est perdu |
| **RAID 1** | Copie identique | 1 disque | Simple et sûr, capacité divisée par deux |
| **RAID 5** | Données et une parité, 3 disques ou plus | 1 disque | Reconstruction longue et risquée avec de gros disques |
| **RAID 6** | Double parité, 4 disques ou plus | 2 disques | Préférable au RAID 5 pour les grandes grappes |
| **RAID 10** | Miroirs répartis, 4 disques ou plus | 1 par paire | Rapide et sûr, au prix de la moitié de la capacité |

La **parité** est une information calculée à partir des données, qui permet de reconstituer un disque manquant. Si vous connaissez le total de trois nombres et deux d'entre eux, vous retrouvez le troisième ; le principe est le même.

La reconstruction est le moment délicat. Après le remplacement d'un disque, il faut relire l'intégralité des autres pour recalculer le contenu manquant. Avec des disques de 20 To, cela prend une journée ou plus. Pendant ce temps, un RAID 5 ne supporte aucune autre panne, alors que les disques restants, souvent du même âge, sont fortement sollicités.

> **À retenir : un RAID n'est pas une sauvegarde.** Il protège de la panne d'un disque. Il ne protège ni d'une suppression, ni d'un rançongiciel, ni d'une corruption, ni d'un incendie, qui touchent toute la grappe à la fois. Une vraie sauvegarde est *séparée*, *datée*, et de préférence *hors ligne ou hors site*. Le cours [Sauvegardes et reprise d'activité](../../../cyber/gouvernance/sauvegardes-et-reprise-d-activite/index.md) la détaille.

### RAID matériel vs logiciel : une distinction qui change la gestion

Dans le **RAID matériel**, une carte dédiée gère les disques et présente au système un seul volume. Elle possède souvent une mémoire protégée par une batterie, qui évite de perdre les écritures en cours lors d'une coupure. Le remplacement à chaud est bien intégré. En contrepartie, la grappe dépend du modèle de contrôleur : s'il tombe en panne, il en faut un compatible. Et le système voit mal l'état réel de chaque disque.

Dans le **RAID logiciel**, le système fait le travail, avec mdadm sous Linux, Storage Spaces sous Windows, ZFS ou Btrfs. La charge est négligeable pour un processeur actuel. La grappe se relit sur n'importe quelle machine compatible, et chaque disque reste visible. **ZFS** ajoute une somme de contrôle à chaque bloc : il détecte une corruption silencieuse, et la répare s'il dispose d'une copie saine.

Le logiciel s'est largement imposé dans les serveurs personnels et le stockage moderne. Le matériel reste fréquent dans les serveurs de marque, pour son intégration et son cache protégé.

### HBA : le composant souvent confondu avec un contrôleur RAID

Un **HBA**, ou *Host Bus Adapter*, est une carte qui relie des disques SATA ou SAS, la version professionnelle du SATA, à la machine et les présente *tels quels* au système, sans former de grappe. C'est précisément ce que demande un RAID logiciel.

**Erreur fréquente.** Installer ZFS au-dessus d'un volume déjà géré par une carte RAID. ZFS ne voit plus les disques, seulement ce que la carte veut bien lui montrer, et ses protections perdent une bonne part de leur efficacité. On utilise un HBA, ou une carte RAID basculée en mode transparent, souvent appelé mode IT.

### Backplane

Le **backplane**, ou fond de panier, est la carte située derrière les tiroirs de disques. Les disques s'y enfichent directement, et elle leur distribue l'alimentation et les données. C'est elle qui permet de changer un disque en quelques secondes, sans câble ni arrêt.

**Cas concret.** Une diode orange s'allume sur un tiroir. L'administrateur vérifie *deux fois* le numéro d'emplacement dans l'outil de gestion, fait clignoter la diode du bon disque, l'extrait et insère un disque neuf. La reconstruction démarre seule. La double vérification n'est pas un luxe : retirer le mauvais disque d'un RAID 5 déjà affaibli détruit la grappe.

## 17. Stockage en réseau : DAS, NAS, SAN

Trois sigles voisins désignent trois façons de donner du stockage à des machines.

Le **DAS**, stockage à attachement direct, est branché à une seule machine : un disque externe, ou un tiroir de disques relié à un serveur. Il est simple, mais ne se partage pas.

Le **NAS** est un boîtier posé *sur le réseau*, qui partage des **fichiers** avec les protocoles SMB ou NFS. Plusieurs utilisateurs y accèdent en même temps. On le trouve à la maison comme en entreprise.

Le **SAN** est un réseau *dédié* au stockage, en Fibre Channel ou en iSCSI, qui fournit des **blocs**. Le serveur croit disposer d'un disque local et y installe son propre système de fichiers. On l'emploie avec les grandes plateformes de virtualisation.

La différence tient en deux phrases. Un NAS dit : « voici un dossier partagé ». Un SAN dit : « voici un disque, faites-en ce que vous voulez ».

Tous proposent des **instantanés**, ou *snapshots*, qui figent l'état du stockage à un moment donné. Ils permettent de revenir une heure en arrière, mais vivent en général sur les mêmes disques, et ne remplacent donc pas une sauvegarde.

**Cas concret.** Une entreprise avait un NAS en RAID 6 « pour la sécurité ». Un rançongiciel a chiffré les fichiers partagés, et le RAID a fidèlement conservé les fichiers chiffrés. Il n'existait aucune copie hors ligne. La règle **3-2-1**, trois copies sur deux supports différents, dont une hors site, aurait suffi, complétée par une copie que personne ne peut modifier.

## 18. La baie : switch, routeur, firewall, PDU, brassage

Ouvrez une armoire réseau : vous y trouverez presque toujours les mêmes occupants.

Le **switch**, ou commutateur, relie les machines d'un même réseau local. Le **routeur** relie des réseaux différents, par exemple celui de l'entreprise et Internet. Le **pare-feu** décide de ce qui a le droit de passer, et réunit souvent les deux dernières fonctions. Le **panneau de brassage** reçoit les câbles fixes du bâtiment, que de courts cordons relient aux commutateurs ; le [chapitre 38](09-partie-9-reseau-physique-et-telecom.md#38-cablage-domestique-et-baie-de-brassage) y revient. L'**onduleur** tient l'ensemble pendant une coupure. Le **PDU**, enfin, est la multiprise professionnelle de la baie. Certains se pilotent à distance, prise par prise.

![Baie contenant des panneaux de brassage et des commutateurs reliés par des câbles](../../../assets/materiel-informatique-connectique-baie.webp)

*Dans cette baie, les panneaux de brassage reçoivent les câbles venus des bureaux, et de courts cordons les relient aux commutateurs. Image : Dsimic, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:19-inch_rackmount_Ethernet_switches_and_patch_panels.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Cette dernière fonction complète la gestion hors-bande du [chapitre 15](#15-composants-serveur-et-gestion-hors-bande). Quand un équipement est totalement figé et n'a pas de BMC, on lui coupe puis on lui rend le courant à distance. C'est l'équivalent professionnel du « débranchez et rebranchez ».

> **À retenir.** Dans une baie bien tenue, les câbles fixes ne bougent jamais. On n'intervient que sur des cordons courts, étiquetés, en façade. La propreté du câblage n'est pas une question d'esthétique : c'est elle qui décide si une panne se règle en dix minutes ou en une demi-journée.

[^m15-ami]: CISA, *CISA Adds Three Known Exploited Vulnerabilities to Catalog*, 25 juin 2025 (CVE-2024-54085). https://www.cisa.gov/news-events/alerts/2025/06/25/cisa-adds-three-known-exploited-vulnerabilities-catalog
