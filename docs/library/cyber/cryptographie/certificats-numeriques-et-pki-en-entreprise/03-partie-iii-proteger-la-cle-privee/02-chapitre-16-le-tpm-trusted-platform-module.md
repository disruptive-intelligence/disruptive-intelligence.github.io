---
title: Chapitre 16 — Le TPM (Trusted Platform Module)
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

## Un coffre-fort intégré au PC

Le **TPM** (module de plateforme de confiance) est un composant cryptographique sécurisé intégré à l'ordinateur. Il peut être :

- **discret** : une puce dédiée sur la carte mère ;
- **intégré** à un autre composant ;
- **firmware** : implémenté dans l'environnement sécurisé du processeur (Intel PTT, AMD fTPM) ;
- **virtuel** : fourni par l'hyperviseur à une machine virtuelle (vTPM).

![Puce TPM Infineon soudée sur la carte mère d’un ordinateur portable](../../../../assets/certificats-numeriques-et-pki-en-entreprise-tpm-infineon.webp)

*Un TPM discret : une puce Infineon soudée sur la carte mère d’un portable Lenovo. Image : Raimond Spekking, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lenovo_N20_Chrome_-_motherboard_-_Infineon_SLB9655TT12-49890.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

La version actuelle est **TPM 2.0**, exigée par Windows 11.

Le TPM permet de générer, protéger et utiliser des clés cryptographiques. Imagine un coffre-fort intégré dans le PC : tu peux demander au coffre d'effectuer une opération cryptographique **sans qu'il te remette jamais la clé**. La clé privée est utilisée à l'intérieur de la frontière de sécurité du TPM ; l'application reçoit seulement le résultat (la signature, le déchiffrement).

Le TPM résiste aussi aux attaques par force brute sur le PIN : après plusieurs essais erronés, il se verrouille temporairement (protection *anti-hammering*). C'est pourquoi un PIN court Windows Hello reste sûr, alors qu'un mot de passe court ne l'est pas.

## À quoi sert le TPM

- **BitLocker** : la clé de chiffrement du disque n'est libérée que si la séquence de démarrage n'a pas été modifiée.
- **Windows Hello for Business** : protège la clé d'authentification de l'utilisateur (chapitre 37).
- **Certificats** machine ou utilisateur dont la clé est générée et protégée dans le TPM.
- **Démarrage mesuré** (*Measured Boot*) et **attestation** : le TPM enregistre les empreintes de chaque composant de démarrage dans ses registres (PCR) ; un service distant peut vérifier que le poste a démarré dans un état sain.
- **Credential Guard** et protection des secrets de session.

## Que signifie « certificat TPM » ?

Cette expression est souvent un raccourci, qui recouvre deux choses différentes :

1. un certificat utilisateur ou machine **dont la clé privée est protégée par le TPM** (le cas le plus courant) ;
2. un certificat destiné à **attester l'identité ou les propriétés du TPM lui-même**.

| Terme | Rôle |
|---|---|
| EK — Endorsement Key | Clé d'endossement, unique, gravée dans le TPM par le fabricant : l'identité du TPM |
| EKCert | Certificat du fabricant relatif à cette clé d'endossement, qui prouve que le TPM est authentique |
| AK — Attestation Key | Clé utilisée pour signer des opérations d'attestation (l'EK n'est pas utilisée directement, pour la vie privée) |
| SRK — Storage Root Key | Clé racine de stockage, qui protège les autres clés du TPM |
| Clé applicative TPM | Clé protégée par le TPM pour un usage métier (certificat VPN, Windows Hello…) |
| Key Attestation | Preuve permettant à l'AC de vérifier que la clé d'une demande de certificat est bien protégée par un TPM de confiance |

L'**attestation de clé** est une fonction d'AD CS : un modèle de certificat peut exiger que la clé ait été générée dans un TPM, et refuser une demande provenant d'une clé logicielle. Sans elle, l'AC fait simplement confiance au poste qui affirme utiliser son TPM.

## Les certificats à clé TPM qu'on rencontre en entreprise

| Certificat | Titulaire | Comment la clé arrive dans le TPM |
|---|---|---|
| Certificat machine (802.1X, VPN machine) | Le poste | Le modèle AD CS ou le profil Intune impose le fournisseur *Microsoft Platform Crypto Provider* |
| Certificat utilisateur VPN ou Wi-Fi | L'utilisateur, sur ce poste | Profil SCEP Intune ou auto-enrollment, avec le même fournisseur |
| Windows Hello for Business (modèle à certificat) | L'utilisateur, sur ce poste | La clé Hello est créée dans le TPM, puis l'AC certifie sa clé publique (chapitre 37) |
| Carte à puce virtuelle | L'utilisateur, sur ce poste | Le TPM se présente comme une carte à puce, protégée par un PIN (chapitre 38) |
| Certificat de confidentialité « sur puce TPM » | L'utilisateur, sur ce poste | Famille dédiée dans certaines IGC, avec son propre OID de politique (annexe C) |

Point commun : le certificat est **lié au poste**. Un utilisateur qui change d'ordinateur obtient de nouveaux certificats ; seul un certificat sur carte ou sur token le suit.

## Les limites à connaître

- Si tu changes d'ordinateur ou de carte mère, les clés non migrables protégées par l'ancien TPM ne peuvent pas être transférées : il faut générer de nouvelles clés et obtenir de nouveaux certificats.
- **Effacer le TPM** (`Clear TPM`) détruit toutes les clés qu'il protège : BitLocker passera en récupération, Windows Hello devra être reconfiguré, les certificats à clé TPM deviendront inutilisables.
- Le TPM protège la clé contre la **copie**, pas contre l'**usage** par un logiciel malveillant qui s'exécute dans la session de l'utilisateur.
- **Tous les TPM ne savent pas tout faire.** RSA 2048 est universel ; P-384 et RSA 3072 dépendent du modèle et du firmware ; RSA 4096 est presque toujours absent. Avant de durcir un modèle de certificat, il faut tester sur chaque génération de PC. Si le choix est entre une clé RSA 2048 **dans** le TPM et une clé P-384 **logicielle**, la première reste en général préférable.[^hicks-ee-2]

**Le matériel aussi a des failles.** « La clé ne sort pas de la puce » est vrai par conception, pas par magie :

| Cas | Ce qui a cassé | Leçon |
|---|---|---|
| **ROCA** (2017, CVE-2017-15361) | Une bibliothèque Infineon générait des clés RSA prévisibles : la clé privée se recalculait depuis la clé **publique**. TPM, tokens et 760 000 cartes d'identité estoniennes touchés | Une clé matérielle peut être faible dès sa naissance ; il faut savoir réémettre tout un parc |
| **EUCLEAK** (2024, CVE-2024-45678) | Mesure électromagnétique d'une puce Infineon pendant une signature ECDSA : la clé se déduit. YubiKey 5 d'avant le firmware 5.7 touchées, sans mise à jour possible | L'attaque exige d'avoir la clé en main et de l'ouvrir ; elle vise des cibles choisies, pas un parc |
| **Écoute du bus** (BitLocker avec TPM seul) | Sur les PC à TPM séparé, la clé du disque passe en clair entre la puce et le processeur au démarrage | Ajouter un **PIN de démarrage** aux portables sensibles |

Sources : ROCA,[^roca] EUCLEAK,[^eucleak] recommandations BitLocker de Microsoft.[^bitlocker]

Pour vérifier la présence et l'état du TPM :

```powershell
Get-Tpm
```


```text
tpm.msc
```


[^hicks-ee-2]: Richard Hicks, [P-256 End-Entity Certificates](https://directaccess.richardhicks.com/2026/12/06/p256-end-entity-certificates/), 6 décembre 2026.
[^roca]: CERT-EU, [avis 2017-023](https://www.cert.europa.eu/publications/security-advisories/2017-023/), octobre 2017.
[^eucleak]: Yubico, [Security Advisory YSA-2024-03](https://www.yubico.com/support/security-advisory-ysa-2024-03/), septembre 2024.
[^bitlocker]: Microsoft Learn, [Contre-mesures BitLocker](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/countermeasures).
