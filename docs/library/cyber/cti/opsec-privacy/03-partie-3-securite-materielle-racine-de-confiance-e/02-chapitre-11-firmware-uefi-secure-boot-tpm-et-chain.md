---
title: Chapitre 11 — Firmware, UEFI, Secure Boot, TPM et chaîne de démarrage
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 3 — Sécurité matérielle, racine de confiance et isolation
  - index.md
---

## 11.1 Qu’est-ce que le firmware et pourquoi c’est critique

Le **firmware** est le code qui s’exécute avant ton système d’exploitation, et qui le charge. Il vit dans une puce de la carte mère, accessible avant tout antivirus, tout chiffrement, tout système de détection. Un firmware compromis = persistance totale, invisible, irrémédiable par réinstallation du système.

UEFI a remplacé le BIOS historique en apportant : démarrage plus rapide, prise en charge de disques > 2 To, et surtout *Secure Boot*, qui vérifie cryptographiquement chaque étape de la chaîne de démarrage.

## 11.2 Secure Boot : principe et limites

Secure Boot vérifie que chaque composant chargé (bootloader, noyau, drivers) est signé par une autorité de confiance. Ce qui n’est pas signé ne s’exécute pas. Cela bloque les rootkits qui s’injectaient au démarrage.

Mais Secure Boot a été attaqué :

- **BlackLotus** (2023) : bootkit UEFI qui contourne Secure Boot en chargeant un ancien composant de démarrage Windows, vulnérable (CVE-2022-21894) mais toujours signé.
- **LogoFAIL** (2023) : failles dans les bibliothèques qui affichent le logo du constructeur. Une image piégée exécute du code pendant le démarrage, avant que Secure Boot vérifie le système.
- **CVE-2024-7344** (2025) : une application UEFI signée par Microsoft charge du code non signé. Corrigé par révocation, à condition que la liste de révocation du PC soit à jour.

**L’échéance de 2026.** Les certificats Microsoft de **2011**, qui servent de base à Secure Boot sur presque tous les PC, ont commencé à expirer en **juin 2026**[^sb2011]. Un PC qui n’a pas reçu les certificats de 2023 démarre encore, mais ne reçoit plus les protections du démarrage. À faire :

- installer les mises à jour Windows **et** celles du firmware du constructeur ;
- vérifier l’état dans Sécurité Windows > Sécurité de l’appareil > Démarrage sécurisé ;
- sous Linux, mettre à jour `shim`, et la base de clés par `fwupd`.

Conséquence : Secure Boot est *nécessaire* mais pas *suffisant*. Sa désactivation laisse une fenêtre d’attaque ouverte ; son activation, sans mise à jour firmware, laisse aussi des fenêtres connues.

## 11.3 TPM 2.0

Le **Trusted Platform Module** est une puce dédiée au stockage de clés cryptographiques et à la mesure de l’état du système. Il est utilisé typiquement pour :

- Protéger la clé de déchiffrement du disque (BitLocker, LUKS avec systemd-cryptenroll). Les Mac n’ont pas de TPM : FileVault s’appuie sur la Secure Enclave.
- Mesurer la chaîne de démarrage (Measured Boot) et libérer ces clés *seulement* si l’état correspond à un état attendu.
- Attester à un service distant que l’appareil n’a pas été modifié.

![Module TPM enfiché sur une carte mère Asus](../../../../assets/opsec-privacy-tpm-carte-mere.webp)

*Un TPM sous forme de module enfichable. Aujourd’hui, il est le plus souvent intégré au processeur. Image : FxJ, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:TPM_Asus.jpg), domaine public.*

**Effet pratique** : avec TPM 2.0 et déverrouillage automatique du disque, ton ordinateur déverrouille tout seul s’il démarre dans un état attendu, mais si quelqu’un a modifié le firmware, le bootloader ou les paramètres TPM, le déverrouillage échoue et tu es prévenu d’une intrusion. C’est puissant — mais cela suppose que tu surveilles les échecs (souvent un échec TPM est interprété par l’utilisateur comme un bug à contourner, ce qui annule la protection).

## 11.4 Coreboot, Heads, Pureboot

Pour qui veut sortir du firmware constructeur (souvent opaque) :

- **Coreboot** : firmware open source minimaliste, supporté sur certains ThinkPad et autres modèles.
- **Heads** : firmware sécurisé basé sur Coreboot, conçu pour la sécurité physique (vérification cryptographique de tout le boot + clé GPG matérielle).
- **PureBoot** : commercial (Purism), basé sur Coreboot + Heads.

Ces options sont réservées à un public technique et acceptant une perte de fonctionnalités (suspend parfois cassé, certaines fonctions matérielles indisponibles).

## 11.5 Mises à jour firmware

Sur Linux, **fwupd** + le LVFS (Linux Vendor Firmware Service) permettent des mises à jour automatiques de firmware pour les marques compatibles (Dell, Lenovo récents, HP, Framework, certains autres). C’est l’un des chantiers les plus aboutis de Linux desktop ces dernières années.

Sur Windows, les mises à jour firmware passent par Windows Update pour les marques OEM intégrées.

Sur macOS, les mises à jour firmware sont incluses dans les mises à jour système.

Sur Android, dépend du constructeur. Pixel et iPhone reçoivent les mises à jour rapidement. Marques moyennes : variable. Marques basses : souvent rien après deux ans.

## 11.6 Limites : Intel ME, AMD PSP

Tous les CPU Intel récents intègrent un **Management Engine** (ME), tous les AMD un **Platform Security Processor** (PSP). Ce sont des sous-systèmes propriétaires qui tournent sur leur propre processeur, hors de portée du système d’exploitation, avec un accès très large à la mémoire et, selon les modèles, au réseau.

Ils sont *nécessaires* au fonctionnement (gestion d’énergie, boot, etc.) et *non désactivables* complètement par l’utilisateur. Certains laptops permettent de neutraliser partiellement Intel ME (`me_cleaner`), au prix de fonctionnalités. Pour la plupart des usages : on vit avec, en sachant que le matériel n’est pas totalement transparent.

## 11.7 *Fil rouge* — Olivier soupçonne une modification UEFI

Olivier M., dirigeant d’une PME de chiffrement, rentre d’un séjour à Pékin où son ThinkPad a passé deux heures hors de sa vue à l’hôtel. À son retour, il constate que l’écran de démarrage met deux secondes de plus à afficher. Possible coïncidence, possible LogoFAIL. Il :

1. N’utilise plus l’appareil pour quoi que ce soit de sensible, et le laisse **éteint**.
1. Compare la photo macro du boîtier interne prise avant le départ avec une nouvelle photo.
1. Ne tape **pas** son mot de passe de démarrage sur cette machine : si le démarrage est piégé, c’est exactement ce que l’attaquant attend.
1. Restaure ses documents depuis sa sauvegarde, sur un autre poste. Il ne branche pas le SSD suspect sur une machine de travail.
1. Change les mots de passe utilisés sur l’appareil depuis le voyage, et révoque ses sessions.
1. Confie l’appareil à un prestataire de réponse à incident s’il veut une réponse. Sinon, il détruit le SSD et considère le laptop comme perdu.

Le coût d’un ordinateur est inférieur à l’incertitude. La vraie leçon est en amont : pour ce type de voyage, on part avec un **appareil de prêt**, vide de données (Ch 36).

[^sb2011]: Microsoft, [Windows Secure Boot certificate expiration and CA updates](https://support.microsoft.com/en-us/topic/windows-secure-boot-certificate-expiration-and-ca-updates-7ff40d33-95dc-4c3c-8725-a9b95457578e).

-----
