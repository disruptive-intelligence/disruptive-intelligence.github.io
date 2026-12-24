---
title: Chapitre 17 — Le token USB cryptographique et la carte à puce
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

## Le token USB (hard token)

Petit équipement cryptographique externe que l'utilisateur transporte et branche à son ordinateur. Exemples de familles de produits : YubiKey, Thales SafeNet eToken, HID Crescendo.

![Clé YubiKey 5C NFC sur un trousseau, à côté d’une clé neuve dans son emballage](../../../../assets/certificats-numeriques-et-pki-en-entreprise-token-yubikey.webp)

*Un token USB, ici une YubiKey 5C NFC. Image : Daniel Aleksandersen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:YubiKey_5C_NFC.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

Contrairement à une clé USB de stockage, un token cryptographique contient une **puce sécurisée** (*secure element*) qui génère et utilise les clés en interne. On ne peut pas « copier le contenu » d'un token comme on copie des fichiers.

Le fonctionnement typique :

1. Brancher le token.
2. Saisir son PIN.
3. Utiliser la clé (ouvrir sa session, signer, s'authentifier).

On combine ainsi deux facteurs d'authentification (voir [MFA](../../../notions/mfa.md)) :

- ce que tu **possèdes** : le token ;
- ce que tu **connais** : le code PIN.

Le PIN sert à **autoriser l'utilisation** de la clé privée. Il ne constitue pas la clé privée, et il n'est vérifié que localement par le token : il ne circule pas sur le réseau. Après un certain nombre d'erreurs, le token se bloque ; un code de déblocage (**PUK**) ou une clé d'administration permet de le réinitialiser.

Un token compatible peut héberger plusieurs certificats et plusieurs clés : une clé d'authentification, une clé de signature et une clé de déchiffrement, par exemple. Le standard **PIV** (*Personal Identity Verification*, issu de l'administration américaine) définit des emplacements (*slots*) pour chacun de ces usages.

On rencontre les tokens dans trois situations bien différentes :

| Situation | Qui délivre le certificat | Exemple |
|---|---|---|
| Token d'entreprise | La PKI interne, au bureau d'enrôlement | Ouverture de session des administrateurs, VPN des nomades |
| Token d'un prestataire qualifié | Un prestataire de certification (Certigna, ChamberSign, Certinomis…), après vérification de l'identité | Certificat RGS ou eIDAS qualifié, acheté par une entreprise pour signer ses réponses aux marchés publics, ses déclarations ou ses actes |
| Token de signature de code | Une autorité publique (Sectigo, DigiCert…) | Clé de signature de code livrée sur token, obligatoire depuis 2023 (chapitre 11) |

Pour que Windows et les applications utilisent le token, il faut un **middleware** : le pilote de l'éditeur (minidriver pour Windows, bibliothèque PKCS#11 pour Firefox, Java ou les logiciels de signature). Un « token non reconnu » est le plus souvent un middleware absent ou d'une mauvaise version.

## La carte à puce (smart card)

Carte au format badge contenant un composant sécurisé, utilisable avec un lecteur (contact ou sans contact NFC). Le principe est le même que celui du token USB ; la différence réside dans le format physique et les interfaces.

![Coupe d’une carte à puce : contacts, puce, fils de liaison, corps de la carte](../../../../assets/certificats-numeriques-et-pki-en-entreprise-carte-puce-coupe.webp)

*Sous les contacts dorés, une vraie puce : c’est elle qui garde la clé et qui calcule. Image : Justin Ormont, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Smartcard_chip_structure_and_packaging_EN.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

On en trouve dans les administrations (la carte agent des ministères, par exemple), les banques, les hôpitaux (carte CPS des professionnels de santé) et les environnements industriels sensibles.

Certaines cartes servent aussi de badges d'accès physique aux bâtiments, mais ce sont des fonctions distinctes portées par des puces ou des applications différentes sur la même carte. Le chapitre 18 détaille la carte agent et son cycle de vie.

## Token PIV et token FIDO2 : quelle différence ?

Un même équipement physique, comme une YubiKey, peut prendre en charge plusieurs technologies indépendantes :

| Application du token | Ce qu'elle fait | Certificat X.509 ? |
|---|---|---|
| **PIV / Smart Card** | Certificats X.509 classiques : ouverture de session Windows, signature, VPN | Oui |
| **FIDO2 / WebAuthn** | Authentification sans mot de passe par paire de clés, une clé par service | Non (sauf certificat d'attestation du modèle) |
| **OTP** | Codes d'authentification à usage unique | Non |
| **OATH** | Codes temporaires TOTP ou HOTP | Non |
| **OpenPGP** | Clés PGP pour signer et chiffrer des mails ou du code | Non (format PGP) |

En mode **FIDO2**, le token crée une nouvelle paire de clés pour **chaque service** sur lequel tu t'inscris, liée au nom de domaine du site. Il n'y a pas d'autorité de certification : le service enregistre simplement la clé publique. C'est ce qui rend FIDO2 résistant à l'hameçonnage (une clé enregistrée pour `login.microsoftonline.com` ne répondra pas à un faux site). Il existe toutefois des **certificats d'attestation** FIDO, qui prouvent le modèle du token, pas l'identité de l'utilisateur.

Les **passkeys** (clés d'accès) reposent sur le même standard ; elles peuvent être liées à un appareil (token, TPM) ou synchronisées entre appareils par un gestionnaire (Apple, Google, Microsoft).
