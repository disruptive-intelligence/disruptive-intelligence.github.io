---
title: Partie 11 — Matériel domestique, multimédia et sécurité matérielle
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Une box, une imprimante ou une caméra ne ressemblent pas à des ordinateurs. Ce sont pourtant des ordinateurs, avec un processeur, un système et une connexion. Cette partie les présente, puis explique comment on attaque et comment on protège le matériel.

## 43. Box, TV connectée, consoles, NAS, impression

### La box internet : plusieurs appareils en un

Une box réunit quatre équipements qu'une entreprise achèterait séparément. Le **modem**, ou l'ONT avec la fibre, traduit le signal de l'opérateur. Le **routeur** fait le lien entre Internet et la maison. Le **commutateur** correspond aux prises Ethernet à l'arrière. Le **point d'accès** diffuse le Wi-Fi.

Elle rend aussi plusieurs services. Le **DHCP** donne une adresse à chaque appareil. Le **NAT** permet à tous de partager la même adresse publique. Le **DNS** traduit les noms de sites en adresses. Le cours [Réseau](../../reseau/reseau/index.md) les explique en détail.

**Cas concret.** « Internet est coupé. » On remonte la chaîne au lieu de tout redémarrer au hasard. Un ordinateur branché en Ethernet fonctionne-t-il ? Si oui, le Wi-Fi est en cause, pas Internet. Si non, que disent les voyants de la box et de l'ONT ? Un voyant optique rouge désigne la ligne de l'opérateur. Si les voyants sont normaux mais que les sites ne s'ouvrent pas, il faut essayer un autre service, car la panne peut venir du DNS.

### TV connectée

La qualité d'image dépend autant du **processeur** du téléviseur que de sa dalle : c'est lui qui agrandit les images de faible définition et gère les mouvements. L'acheteur regarde rarement deux autres points. La durée des mises à jour, d'abord, est limitée, et une application finit par ne plus fonctionner sur un écran encore excellent ; un petit boîtier externe prend alors le relais. Ensuite, beaucoup de modèles pratiquent la reconnaissance automatique du contenu, ou **ACR** : ils analysent ce qui s'affiche, y compris depuis une console, pour cibler la publicité. L'option se désactive dans les réglages de confidentialité, sous des noms variables.

### Consoles de jeu

Les consoles de salon actuelles sont proches d'un PC : processeur et puce graphique d'AMD pour Sony et Microsoft, SSD NVMe, prise HDMI 2.1 pour la 4K à 120 Hz et le VRR. On les relie de préférence en Ethernet. Sur les modèles qui permettent d'ajouter un SSD, le fabricant publie des exigences précises de vitesse et de dissipation, à respecter.

### NAS

Un **NAS** centralise les fichiers de la maison ou d'une petite équipe, reçoit les sauvegardes des ordinateurs et héberge parfois une médiathèque ou des conteneurs. Le RAID y protège de la panne d'un disque. Il ne remplace toujours pas une sauvegarde, comme l'a montré le [chapitre 16](04-partie-4-serveurs-et-infrastructure-professionnell.md#16-raid-materiel-vs-logiciel-hba-backplane) : il faut une copie ailleurs.

### Imprimantes et scanners

Le **jet d'encre** excelle en photo et en couleur, mais son encre sèche quand on imprime peu, et le nettoyage des têtes en consomme beaucoup. Les modèles à réservoirs rechargeables réduisent le coût à la page. Le **laser** fixe une poudre par la chaleur. Il est rapide, net pour le texte, et supporte de rester des mois sans servir.

**Erreur fréquente.** Choisir le modèle le moins cher à l'achat. Le prix se rattrape sur les cartouches, et certaines imprimantes refusent par mise à jour celles des autres marques. Pour un usage occasionnel et surtout textuel, une petite laser monochrome coûte moins cher sur la durée. Avant d'acheter, on calcule le prix *à la page*.

## 44. Sécurité matérielle

USB malveillant, firmware, DMA, équipements exposés

Tout le matériel de ce cours présente une surface d'attaque *physique*. C'est un angle mort fréquent : on chiffre, on filtre, on surveille, et l'on oublie la prise au dos de la machine.

```mermaid
flowchart TB
  A["Accès physique ou réseau"] --> U["Port USB<br/>faux clavier, clé piégée"]
  A --> T["Thunderbolt, PCIe<br/>lecture de la mémoire"]
  A --> F["Firmware<br/>UEFI, BMC, carte réseau"]
  A --> R["Équipements en réseau<br/>box, NAS, imprimante, caméra"]
  U --> D1["Contrôle des périphériques"]
  T --> D2["IOMMU, démarrage protégé"]
  F --> D3["Mises à jour, Secure Boot, TPM"]
  R --> D4["Mots de passe, correctifs, segmentation"]
```


### USB malveillant

L'USB repose sur la confiance : c'est l'*appareil* qui annonce ce qu'il est, et l'ordinateur le croit. En 2014, des chercheurs ont montré sous le nom de **BadUSB** que l'on pouvait reprogrammer le firmware de certaines clés pour qu'elles se présentent comme un **clavier**. Une fois branchée, la fausse clé « tape » des commandes à toute vitesse. L'antivirus examine les fichiers d'une clé, mais n'a aucune raison de se méfier d'un clavier.

Des outils prêts à l'emploi existent pour les tests autorisés, comme la **Rubber Ducky**, qui a l'apparence d'une clé ordinaire. On trouve aussi des câbles de charge qui cachent un émetteur sans fil dans leur fiche. Rien ne les distingue à l'œil.

Le **juice jacking** désigne le vol de données par une borne de recharge USB publique. Les autorités alertent souvent à ce sujet, mais les cas réels documentés sont très rares. Le risque technique n'est pas imaginaire pour autant. En 2025, des chercheurs de l'université de technologie de Graz ont montré avec **ChoiceJacking** qu'un chargeur piégé pouvait valider lui-même la demande d'autorisation affichée par le téléphone[^m44-choice]. Apple et Google ont corrigé leurs systèmes. La bonne réponse est donc proportionnée : téléphone à jour et verrouillé, et de préférence son propre bloc sur une prise électrique.

**Défenses contre l'USB malveillant.** On les applique selon la sensibilité du poste :

1. Ne jamais brancher une clé ou un câble trouvé, offert ou d'origine inconnue. On le remet au service compétent, sans chercher à « voir ce qu'il contient ».
2. Restreindre les périphériques autorisés, par stratégie de groupe ou avec la solution de sécurité du poste.
3. Verrouiller la session dès que l'on s'éloigne : un faux clavier ne peut rien faire sur un écran verrouillé dont il ignore le mot de passe.
4. Utiliser un adaptateur sans fils de données, le *bloqueur de données*, si l'on doit employer une prise USB inconnue.
5. Contrôler les supports venus de l'extérieur sur un poste dédié, isolé du reste du réseau, appelé *station blanche*.

### Attaques DMA (Thunderbolt / PCIe)

Pour aller vite, un périphérique PCIe lit et écrit directement dans la mémoire, sans passer par le processeur. C'est le **DMA**, un accès direct à la mémoire. Un appareil malveillant branché sur un port Thunderbolt ou dans un emplacement interne peut donc tenter d'y lire des clés de chiffrement, ou d'y modifier le système.

La parade principale est l'**IOMMU**, nommée VT-d chez Intel et AMD-Vi chez AMD. Elle joue le rôle d'un gardien : chaque périphérique ne voit que la zone de mémoire qu'on lui a attribuée. Windows l'utilise sous le nom de **Kernel DMA Protection**, et l'on vérifie son état dans l'outil *Informations système*. Elle bloque aussi les nouveaux périphériques tant que la session est verrouillée.

Une machine verrouillée mais *allumée* reste plus vulnérable qu'une machine éteinte, parce que la clé de chiffrement se trouve dans sa mémoire. Pour un voyage ou une nuit à l'hôtel, on l'éteint complètement ou on la met en veille prolongée, avec un code PIN au démarrage.

### Sécurité du firmware

Le firmware s'exécute *sous* le système d'exploitation. Une compromission à ce niveau est rare, mais grave : l'antivirus ne la voit pas, et réinstaller Windows ne l'efface pas. En 2023, le bootkit **BlackLotus** a contourné Secure Boot sur des machines à jour, en exploitant d'anciens composants signés que l'on n'avait pas encore révoqués[^m44-lotus]. Les BMC, les cartes réseau, les SSD et les équipements de sécurité eux-mêmes sont concernés.

Les défenses reprennent le [chapitre 11](02-partie-2-composants-internes-d-un-pc.md#11-firmware-biosuefi-tpm-et-secure-boot) :

- installer les mises à jour d'UEFI, de BMC et de périphériques, au même rythme que celles du système ;
- garder Secure Boot actif et vérifier que les certificats de 2023 sont bien en place ;
- chiffrer le disque avec le TPM et, sur les portables, un code PIN ;
- protéger l'accès à l'UEFI par un mot de passe ;
- isoler les interfaces d'administration des serveurs ;
- acheter chez un fournisseur connu, et retirer les matériels que le fabricant ne met plus à jour.

### Équipements réseau souvent oubliés : box, NAS, imprimantes, caméras

Ces appareils sont des **ordinateurs à part entière**, allumés en permanence et rarement surveillés. Les attaquants l'ont compris. Le botnet **Mirai** a réuni en 2016 des centaines de milliers de caméras et de routeurs, avec une simple liste de mots de passe d'usine. En 2022, le rançongiciel **DeadBolt** a chiffré des milliers de NAS exposés sur Internet.

Pour une **box** ou un routeur, on change le mot de passe d'administration, on garde le firmware à jour et l'on désactive l'administration à distance. Un routeur que son fabricant ne met plus à jour doit être remplacé, même s'il fonctionne.

Un **NAS** ne s'expose jamais directement sur Internet. On y accède par un VPN, avec une double authentification, et l'on désactive l'ouverture automatique de ports, nommée UPnP, sur la box.

Une **imprimante** de bureau garde parfois une copie des documents sur un disque interne, et connaît le mot de passe du compte qui lui sert à envoyer les numérisations. On change son mot de passe, on limite les droits de ce compte, et l'on efface le disque avant de s'en séparer.

Les **caméras** et **objets connectés** se placent dans un réseau séparé. On vérifie avant l'achat la durée de prise en charge annoncée par le fabricant.

Les **badges** sans contact, enfin, contrôlent l'accès aux locaux. Certaines technologies anciennes n'utilisent aucune protection, ou une protection cassée depuis des années. Leur renouvellement fait partie de la sécurité informatique, puisqu'une porte ouverte donne accès à toutes les prises de ce chapitre.

> **À retenir.** Tout ce qui a un firmware et une adresse réseau est un ordinateur à sécuriser. Trois réflexes couvrent l'essentiel : changer les identifiants d'usine, mettre à jour, segmenter. Le cours [Cybersécurité du quotidien](../../../cyber/concepts/cybersecurite-du-quotidien/index.md) les met en pratique à la maison.

[^m44-choice]: F. Draschbacher et al., *ChoiceJacking: Compromising Mobile Devices through Malicious Chargers like a Decade ago*, USENIX Security 2025. https://www.usenix.org/conference/usenixsecurity25/presentation/draschbacher
[^m44-lotus]: Microsoft, *Guidance for investigating attacks using CVE-2022-21894: The BlackLotus campaign*, 11 avril 2023. https://www.microsoft.com/en-us/security/blog/2023/04/11/guidance-for-investigating-attacks-using-cve-2022-21894-the-blacklotus-campaign/
