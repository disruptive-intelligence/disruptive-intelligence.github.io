---
title: Chapitre 12 — Chiffrement complet du disque
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 3 — Sécurité matérielle, racine de confiance et isolation
  - index.md
---

## 12.1 Pourquoi le chiffrement de session ne suffit pas

Un mot de passe utilisateur sans chiffrement disque est un théâtre. Quiconque démonte le disque accède aux fichiers via un autre système. Le chiffrement complet du disque (Full Disk Encryption, FDE) rend les données illisibles sans la clé de déchiffrement.

## 12.2 LUKS / dm-crypt sous Linux

**LUKS** (Linux Unified Key Setup) est la norme Linux. AES-XTS 256 bits par défaut, multiples slots de clés, possibilité d’utiliser TPM via `systemd-cryptenroll` pour déverrouillage automatique. Configuration typique : volume chiffré contenant un volume LVM, avec partition racine et home.

LUKS2 (2018+) apporte Argon2id pour la dérivation de clé — résistance aux attaques par force brute matérielle.

**Déni plausible** : LUKS ne le propose pas nativement. VeraCrypt (hérité de TrueCrypt) propose des volumes cachés, mais leur efficacité dépend du modèle d’adversaire. Si l’adversaire sait que VeraCrypt est installé, l’existence d’un volume caché est probable, ce qui peut tourner contre toi.

## 12.3 BitLocker

BitLocker chiffre les volumes Windows en AES-XTS 128 ou 256 bits, avec l’aide du TPM. Trois modes :

- **TPM seul** (par défaut, y compris pour le « chiffrement de l’appareil » de Windows 11 Famille) : déverrouillage automatique au démarrage. C’est le mode que les attaques visent.
- **TPM + PIN** : un code à taper avant le démarrage de Windows. Bien plus solide. Réservé aux éditions Pro et Entreprise, à activer par stratégie de groupe.
- **Clé de démarrage** sur USB : plus rare.

**Pourquoi le PIN n’est plus une option pour un profil exposé.** En mode TPM seul, la machine se déverrouille d’elle-même ; il suffit de la détourner ensuite. Trois exemples :

- **bitpixie** (CVE-2023-21563) : on fait démarrer un ancien composant Windows vulnérable et on récupère la clé en mémoire, sans ouvrir la machine. La méthode reste praticable tant que le firmware accepte les certificats de 2011 ;
- **YellowKey** (CVE-2026-45585) : contournement par l’environnement de récupération de Windows, corrigé le 9 juin 2026 ;
- **écoute du bus du TPM** (12.7).

Le TPM + PIN bloque ces trois voies[^elcom].

**La clé de récupération, l’autre porte.** Avec un compte Microsoft, elle est envoyée dans le cloud de Microsoft, qui la remet sur demande judiciaire. C’est documenté : le FBI a obtenu ainsi les clés de trois ordinateurs dans une affaire à Guam, et Microsoft dit recevoir une vingtaine de demandes de ce type par an[^bitfbi]. Pour s’en protéger :

1. vérifier sur `account.microsoft.com/devices/recoverykey` si une clé y figure ;
1. l’enregistrer hors ligne, sur papier ;
1. **renouveler** la clé : supprimer la copie en ligne ne suffit pas, l’ancienne a pu être conservée ;
1. sur un PC professionnel, savoir que l’entreprise la détient (Entra ID ou Active Directory).

## 12.4 FileVault

FileVault chiffre le volume de données de macOS. Sur Apple Silicon et sur les Mac à puce T2, le disque est **toujours** chiffré par la Secure Enclave ; activer FileVault ajoute ton mot de passe à la protection de la clé. Sans FileVault, le Mac déchiffre tout seul au démarrage. Aucune extraction de clé sur Apple Silicon n’a été publiée à ce jour ; la solidité dépend donc de ton mot de passe de session.

**Récupération** : depuis macOS 26, la clé de récupération est rangée dans l’application Mots de passe, donc dans le trousseau iCloud chiffré de bout en bout[^fvkey]. L’ancien dépôt de la clé auprès d’Apple a été supprimé avec macOS 26.4. Garde aussi une copie papier : si tu perds tous tes appareils Apple, le trousseau ne t’aidera pas.

## 12.5 Pre-Boot Authentication vs auto-déverrouillage TPM

**Pre-Boot Authentication (PBA)** : tu tapes le mot de passe au démarrage, avant que l’OS charge. Plus sécurisé, moins ergonomique.

**Auto-déverrouillage TPM** : le TPM libère la clé si l’état du système est conforme. Plus ergonomique. Le compromis : qui vole la machine peut la démarrer jusqu’à l’écran de connexion, clé déjà chargée en mémoire, et attaquer à partir de là. Copier le disque seul ne sert à rien : la clé reste liée à cette puce TPM.

Profil journaliste/HVT : mot de passe ou PIN avant démarrage (LUKS avec phrase de passe, BitLocker TPM + PIN, FileVault). Profil quotidien : TPM + PIN si l’édition de Windows le permet.

## 12.6 Conteneurs chiffrés

Au-dessus du chiffrement disque, des outils pour conteneurs individuels :

- **VeraCrypt** : conteneurs portables, support multi-OS, volumes cachés.
- **Cryptomator** : focalisé cloud (chiffre des dossiers destinés à Dropbox, Google Drive, etc.).
- **gocryptfs** : montage chiffré transparent sous Linux. **EncFS**, son ancêtre, a des faiblesses connues et n’est plus développé : à remplacer.
- **Zed!** (Prim’X) : usage spécifique francophone (justice, AAI, secteur public) ; conteneurs auto-extractibles chiffrés ; certifié et qualifié par l’ANSSI selon les versions (vérifier la version sur cyber.gouv.fr) ; pratique pour transmettre un dossier sensible à un correspondant non technique.

## 12.7 Attaques connues contre FDE

- **Cold boot attack** : la RAM conserve les données quelques secondes après extinction. Refroidie avec une bombe d’air comprimé retournée ou de l’azote liquide, elle les garde plusieurs minutes. Démontrée par des chercheurs depuis 2008 ; la mémoire soudée et le chiffrement mémoire des processeurs récents la compliquent. Défense : éteindre complètement un appareil qui n’est pas utilisé, ou utiliser la mise en veille prolongée (hibernation) avec BitLocker + PIN.
- **DMA via Thunderbolt / FireWire (historique)** : attaque par accès direct mémoire via port physique. Thunderbolt expose un canal DMA qui, mal configuré, permet à un périphérique connecté de lire la RAM. Démontrée sur FireWire dès les années 2000, puis par *Thunderspy* (2020) sur Thunderbolt 1 à 3. Mitigations : Intel a introduit Kernel DMA Protection sur les machines modernes ; macOS et Windows ont des modes d’autorisation des périphériques Thunderbolt. Défense additionnelle : désactiver Thunderbolt si non nécessaire, ou configurer IOMMU. Sur Linux, vérifier que IOMMU est actif (`dmesg | grep -i iommu`).
- **Sleep mode** : sur certains OS et configurations, le sleep maintient les clés de chiffrement disque en RAM pour permettre une reprise rapide. Saisir un laptop en sleep est donc proche de le saisir en AFU. La protection ne tient pleinement que sur appareil **éteint complètement**. Sur les Mac **Intel**, `pmset -a destroyfvkeyonstandby 1` détruit la clé FileVault au passage en veille profonde ; sur Apple Silicon, la Secure Enclave gère les clés et ce réglage n’a plus d’objet : éteindre reste la seule consigne claire. Sur Linux avec LUKS, `cryptsetup luksSuspend` purge la clé pendant le sleep. Sur Windows, BitLocker en mode TPM seul est vulnérable au démarrage sans intervention ; activer BitLocker avec PIN renforce.
- **Écoute du bus du TPM** : démontrée par plusieurs équipes depuis 2019, jusqu’à une extraction en moins d’une minute avec un matériel à dix dollars (2024). Certains TPM discrets (puce séparée sur la carte mère) exposent les communications avec le CPU sur un bus LPC ou SPI qui peut être sniffé physiquement par un attaquant disposant du matériel. La clé BitLocker (en mode TPM seul) peut alors être extraite. Les TPM intégrés au processeur (fTPM, Pluton) n’exposent pas ce bus. **Conséquence** : sur laptop Windows avec TPM 2.0 discret, BitLocker + PIN est meilleur que BitLocker TPM-only.
- **Côté SSD** : certains SSD revendiquent un chiffrement matériel transparent (self-encrypting drives, SED). Plusieurs travaux (Meijer & van Gastel, 2018) ont démontré que des implémentations SED commerciales étaient gravement défaillantes. Conclusion pratique : ne pas se reposer sur le chiffrement matériel SSD seul ; utiliser BitLocker / FileVault / LUKS par-dessus.

## 12.8 BFU vs AFU

**BFU (Before First Unlock)** : l’appareil a été redémarré et n’a pas encore été déverrouillé. La plupart des données utilisateur sont chiffrées avec une clé non encore dérivée. C’est l’état le plus sécurisé.

**AFU (After First Unlock)** : l’appareil a été déverrouillé au moins une fois depuis le démarrage. Beaucoup de clés sont en mémoire ou dans le keychain. Dans cet état, l’écran verrouillé n’est plus qu’une interface : une faille du système, souvent exploitée par le port USB, donne accès aux données sans connaître le code. C’est le terrain des outils forensiques (Cellebrite, GrayKey).

![Boîtier Cellebrite UFED avec écran et menu d’extraction](../../../../assets/opsec-privacy-ufed-extraction.webp)

*Un boîtier d’extraction Cellebrite UFED (photo de 2013). Ce qu’il obtient dépend beaucoup de l’état du téléphone : éteint, ou déjà déverrouillé une fois. Image : jon crel, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ufed_mobile_phone_imaging_device_%288661348282%29.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

**Conséquence opérationnelle critique** : avant une frontière, une manifestation ou une situation à risque de saisie, *éteindre complètement* l’appareil, pas seulement le verrouiller.

- **iPhone** : maintenir le bouton latéral et un bouton de volume, puis glisser pour éteindre. Le même geste, **sans** aller jusqu’à l’extinction, désactive déjà Face ID et exige le code : utile en une seconde dans la poche.
- **Android** : bouton marche + volume haut, puis Éteindre. L’option **Verrouillage total** (*Lockdown*) du même menu coupe la biométrie et masque les notifications, mais l’appareil **reste en AFU**. Ce n’est pas un substitut à l’extinction.

**Le redémarrage automatique, filet de sécurité.** Un appareil saisi allumé finit par repasser seul en BFU s’il n’est pas déverrouillé :

| Système | Délai d’inactivité avant redémarrage |
|---|---|
| iOS 18.1 et plus | Environ 72 heures |
| Android (services Google Play à jour) | 3 jours |
| GrapheneOS | 18 heures par défaut, réglable de 10 minutes à 72 heures |

Ce filet a des trous : selon la presse, le fabricant de GrayKey vend depuis 2026 une fonction qui maintient un iPhone saisi en AFU au-delà des 72 heures[^preserve]. Compte sur l’extinction que **tu** fais, pas sur le minuteur.

## 12.9 Quand le chiffrement ne sert à rien

Si l’appareil est saisi *allumé et déverrouillé*, le chiffrement disque est sans effet : les clés sont actives, les fichiers sont en clair pour le système. C’est pourquoi la coercition (saisie avec personne consciente, déverrouillage par biométrie sans consentement actif) est si efficace, et pourquoi les juridictions divergent fortement sur l’admissibilité de l’usage forcé de biométrie (cf. Ch 37).

[^elcom]: ElcomSoft, [A decade of BitLocker vulnerabilities](https://blog.elcomsoft.com/2026/05/a-decade-of-bitlocker-vulnerabilities-whats-patched-whats-not-and-what-still-works/), mai 2026 (article antérieur au correctif de YellowKey).
[^bitfbi]: TechRepublic, [Microsoft shared BitLocker keys with FBI](https://www.techrepublic.com/article/news-microsoft-bitlocker-keys-fbi-privacy/), janvier 2026.
[^fvkey]: Apple, [Clé de récupération FileVault dans Mots de passe](https://support.apple.com/guide/passwords/mchl307c4fa9/mac) ; Six Colors, [FileVault keys can’t be escrowed in iCloud anymore](https://sixcolors.com/post/2026/05/filevault-keys-cant-be-escrowed-in-icloud-anymore/), mai 2026.
[^preserve]: 9to5Mac, [GrayKey maker can reportedly bypass the iPhone’s inactivity reboot](https://9to5mac.com/2026/10/01/graykey-maker-can-reportedly-bypass-the-iphones-inactivity-reboot-security-feature/), 1er octobre 2026 ; GrapheneOS, [auto reboot](https://grapheneos.org/features#auto-reboot).

-----
