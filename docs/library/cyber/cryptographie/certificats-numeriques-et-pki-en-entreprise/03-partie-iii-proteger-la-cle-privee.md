---
title: Partie III — Protéger la clé privée
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - index.md
---

C'est ici qu'interviennent les notions de TPM, de token USB et de HSM. Le principal enjeu de sécurité n'est pas d'empêcher quelqu'un de **consulter** le certificat public, mais d'empêcher quelqu'un de **récupérer** ou **d'utiliser abusivement** la clé privée.

Deux menaces sont à distinguer :

| Menace | Exemple | Ce qui protège |
|---|---|---|
| **Vol de la clé** (copie) | Un attaquant exporte la clé et l'utilise ailleurs, depuis sa propre machine, pendant des mois | Clé non exportable, stockage matériel (TPM, token, HSM) |
| **Usage abusif sur place** | Un logiciel malveillant sur le poste demande au TPM de signer à la place de l'utilisateur | PIN ou biométrie à chaque usage, présence physique (toucher le token), détection sur le poste |

Le stockage matériel supprime la première menace, pas la seconde : un poste compromis peut **utiliser** la clé tant qu'il a la main, même s'il ne peut pas la **copier**. C'est déjà beaucoup : l'attaquant perd l'accès dès qu'il perd le poste.


## Chapitre 9 — Le certificat logiciel (soft token)

La clé privée est stockée et protégée par des mécanismes logiciels sur un ordinateur ou un serveur : sous Windows, dans le profil de l'utilisateur ou de la machine, chiffrée par **DPAPI** (l'API de protection des données de Windows) et protégée par les permissions du système de fichiers.

| Avantages | Inconvénients |
|---|---|
| Simple, gratuit | Protection plus faible face à une compromission du système |
| Déploiement facile et automatisable | Exportable selon la configuration (fichier PFX) |
| Fonctionne sur tous les systèmes | Copie possible par un attaquant administrateur du poste |

Un certificat logiciel peut être configuré avec une clé privée **non exportable**. C'est une protection utile contre l'export accidentel par un utilisateur, mais ce n'est **pas une isolation matérielle** : la clé reste en mémoire et sur le disque, et un attaquant disposant des droits administrateur (ou SYSTEM) peut contourner ce marquage. Seul un composant matériel garantit qu'une clé ne sort pas.

Emplacements des clés logicielles sous Windows (pour comprendre, pas pour y toucher) :

| Type de clé | Emplacement |
|---|---|
| Clés utilisateur (CNG) | `%APPDATA%\Microsoft\Crypto\Keys` |
| Clés utilisateur (CryptoAPI, ancien) | `%APPDATA%\Microsoft\Crypto\RSA\<SID>` |
| Clés machine (CNG) | `C:\ProgramData\Microsoft\Crypto\Keys` |
| Clés machine (CryptoAPI, ancien) | `C:\ProgramData\Microsoft\Crypto\RSA\MachineKeys` |


## Chapitre 10 — Le TPM (Trusted Platform Module)

### Un coffre-fort intégré au PC

Le **TPM** (module de plateforme de confiance) est un composant cryptographique sécurisé intégré à l'ordinateur. Il peut être :

- **discret** : une puce dédiée sur la carte mère ;
- **intégré** à un autre composant ;
- **firmware** : implémenté dans l'environnement sécurisé du processeur (Intel PTT, AMD fTPM) ;
- **virtuel** : fourni par l'hyperviseur à une machine virtuelle (vTPM).

La version actuelle est **TPM 2.0**, exigée par Windows 11.

Le TPM permet de générer, protéger et utiliser des clés cryptographiques. Imagine un coffre-fort intégré dans le PC : tu peux demander au coffre d'effectuer une opération cryptographique **sans qu'il te remette jamais la clé**. La clé privée est utilisée à l'intérieur de la frontière de sécurité du TPM ; l'application reçoit seulement le résultat (la signature, le déchiffrement).

Le TPM résiste aussi aux attaques par force brute sur le PIN : après plusieurs essais erronés, il se verrouille temporairement (protection *anti-hammering*). C'est pourquoi un PIN court Windows Hello reste sûr, alors qu'un mot de passe court ne l'est pas.

### À quoi sert le TPM

- **BitLocker** : la clé de chiffrement du disque n'est libérée que si la séquence de démarrage n'a pas été modifiée.
- **Windows Hello for Business** : protège la clé d'authentification de l'utilisateur (chapitre 26).
- **Certificats** machine ou utilisateur dont la clé est générée et protégée dans le TPM.
- **Démarrage mesuré** (*Measured Boot*) et **attestation** : le TPM enregistre les empreintes de chaque composant de démarrage dans ses registres (PCR) ; un service distant peut vérifier que le poste a démarré dans un état sain.
- **Credential Guard** et protection des secrets de session.

### Que signifie « certificat TPM » ?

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

### Les limites à connaître

- Si tu changes d'ordinateur ou de carte mère, les clés non migrables protégées par l'ancien TPM ne peuvent pas être transférées : il faut générer de nouvelles clés et obtenir de nouveaux certificats.
- **Effacer le TPM** (`Clear TPM`) détruit toutes les clés qu'il protège : BitLocker passera en récupération, Windows Hello devra être reconfiguré, les certificats à clé TPM deviendront inutilisables.
- Le TPM protège la clé contre la **copie**, pas contre l'**usage** par un logiciel malveillant qui s'exécute dans la session de l'utilisateur.

Pour vérifier la présence et l'état du TPM :

```powershell
Get-Tpm
```


```text
tpm.msc
```



## Chapitre 11 — Le token USB cryptographique et la carte à puce

### Le token USB (hard token)

Petit équipement cryptographique externe que l'utilisateur transporte et branche à son ordinateur. Exemples de familles de produits : YubiKey, Thales SafeNet eToken, HID Crescendo.

Contrairement à une clé USB de stockage, un token cryptographique contient une **puce sécurisée** (*secure element*) qui génère et utilise les clés en interne. On ne peut pas « copier le contenu » d'un token comme on copie des fichiers.

Le fonctionnement typique :

1. Brancher le token.
2. Saisir son PIN.
3. Utiliser la clé (ouvrir sa session, signer, s'authentifier).

On combine ainsi deux facteurs d'authentification (voir [MFA](../../notions/mfa.md)) :

- ce que tu **possèdes** : le token ;
- ce que tu **connais** : le code PIN.

Le PIN sert à **autoriser l'utilisation** de la clé privée. Il ne constitue pas la clé privée, et il n'est vérifié que localement par le token : il ne circule pas sur le réseau. Après un certain nombre d'erreurs, le token se bloque ; un code de déblocage (**PUK**) ou une clé d'administration permet de le réinitialiser.

Un token compatible peut héberger plusieurs certificats et plusieurs clés : une clé d'authentification, une clé de signature et une clé de déchiffrement, par exemple. Le standard **PIV** (*Personal Identity Verification*, issu de l'administration américaine) définit des emplacements (*slots*) pour chacun de ces usages.

### La carte à puce (smart card)

Carte au format badge contenant un composant sécurisé, utilisable avec un lecteur (contact ou sans contact NFC). Le principe est le même que celui du token USB ; la différence réside dans le format physique et les interfaces.

On en trouve dans les administrations (la carte agent des ministères, par exemple), les banques, les hôpitaux (carte CPS des professionnels de santé) et les environnements industriels sensibles.

Certaines cartes servent aussi de badges d'accès physique aux bâtiments, mais ce sont des fonctions distinctes portées par des puces ou des applications différentes sur la même carte.

### Token PIV et token FIDO2 : quelle différence ?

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


## Chapitre 12 — Le HSM (Hardware Security Module)

Le **HSM** (module matériel de sécurité) est un équipement cryptographique spécialisé dans la protection et l'utilisation de clés particulièrement sensibles. Pour simplifier, c'est un coffre-fort cryptographique professionnel, destiné aux infrastructures et aux applications plutôt qu'à un utilisateur individuel.

Il protège notamment :

- les clés privées d'une **autorité de certification** ;
- les clés d'un système bancaire (cartes de paiement, transactions) ;
- les clés d'un service de signature centralisé (signature électronique à distance) ;
- les clés maîtres d'une infrastructure cloud (*Azure Key Vault Managed HSM*, *AWS CloudHSM*).

Il peut prendre la forme d'un boîtier réseau, d'une carte PCIe, d'une clé USB spécialisée ou d'un service dans le cloud. Les produits du marché : Thales Luna, Entrust nShield, Utimaco.

Ce qui distingue un HSM :

- **certification** : FIPS 140-2/140-3 (États-Unis), Critères communs ou qualification ANSSI ;
- **résistance physique** : détection d'ouverture du boîtier, effacement des clés en cas d'intrusion (*tamper response*) ;
- **contrôle M parmi N** : une opération sensible (activer la clé de l'AC racine) exige la présence de plusieurs administrateurs, chacun avec sa carte (par exemple 3 sur 5) ;
- **journal d'audit** de chaque opération ;
- **performance** : des milliers de signatures par seconde.

Les applications dialoguent avec le HSM par une interface standard, le plus souvent **PKCS#11**, ou par un fournisseur KSP sous Windows (chapitre 22).


## Chapitre 13 — Comparer les supports

| Critère | Logiciel | TPM | Token USB | Carte à puce | HSM |
|---|---|---|---|---|---|
| Protection matérielle dédiée | Non | Selon implémentation | Oui | Oui | Oui |
| Clé extractible par un administrateur du poste | Possible | Non | Non | Non | Non |
| Transportable indépendamment du PC | Selon export | Non | Oui | Oui | Selon modèle |
| Usage individuel | Oui | Oui | Oui | Oui | Possible via service distant |
| Usage serveur | Oui | Oui | Possible | Rare | Oui |
| Déploiement à grande échelle | Facile | Facile à automatiser | Distribution physique | Distribution physique | Centralisé |
| Coût | Nul | Inclus dans le poste | ~30 à 80 € par utilisateur | Carte + lecteur | Plusieurs milliers à dizaines de milliers d'euros |
| Protection de la clé | Logicielle | Liée à la plateforme | Composant externe | Puce sécurisée | Infrastructure spécialisée |

Le choix dépend du niveau de sécurité recherché, de la portabilité nécessaire et du coût de gestion. Une règle simple :

- **poste de travail et utilisateur courant** : TPM (gratuit, transparent, non copiable) ;
- **administrateurs, signature engageante, utilisateurs nomades multipostes** : token ou carte à puce ;
- **autorités de certification et services de signature** : HSM ;
- **logiciel** : seulement quand rien d'autre n'est possible (serveurs sans TPM, équipements anciens), avec clé non exportable.


## Chapitre 14 — Le mot « token » : attention aux différents sens

En informatique, un « token » (jeton) ne désigne pas toujours un équipement physique. Le contexte change tout :

| Type de token | Ce que c'est |
|---|---|
| Hardware Token | Équipement physique de sécurité |
| USB Token | Token connecté en USB |
| Soft Token | Identifiant ou mécanisme de sécurité logiciel (certificat logiciel, application d'authentification) |
| OTP Token | Générateur de codes temporaires |
| FIDO2 Token | Clé de sécurité utilisant FIDO2/WebAuthn |
| Access Token | Jeton permettant d'accéder à une ressource (OAuth 2.0) |
| Refresh Token | Jeton permettant d'obtenir de nouveaux jetons d'accès sans se réauthentifier |
| ID Token | Jeton contenant des informations relatives à l'authentification (OpenID Connect) |
| JWT | Format standardisé de jeton numérique (JSON signé) |
| Jeton d'accès Windows | Structure du système qui porte l'identité et les groupes d'un processus (*access token*) |
| Ticket Kerberos (TGT, TGS) | Jeton délivré par le contrôleur de domaine après authentification |

### Exemple : le certificat et le jeton dans Microsoft 365

Lorsque tu te connectes à Microsoft 365, tu peux t'authentifier avec un mot de passe, Windows Hello, une clé FIDO2 ou un certificat, selon les politiques de l'entreprise. Microsoft Entra ID délivre ensuite des **jetons** (ID token, access token, refresh token) qui permettent à tes applications d'accéder aux ressources autorisées, sans te redemander de t'authentifier à chaque fois.

Le certificat est donc un **moyen de s'authentifier** ; l'access token est **délivré à la suite de l'authentification** pour accéder à une ressource.

Les jetons sont signés par Entra ID avec une clé dont le certificat est publié : c'est encore la même mécanique de signature. Un jeton volé (vol de cookie de session, attaque de type *Adversary-in-the-Middle*) permet de se faire passer pour l'utilisateur jusqu'à son expiration, **sans** avoir sa clé privée ni son token physique. C'est pourquoi les protections récentes lient les jetons à l'appareil (*Token Protection*, jetons liés à une clé du TPM).

---
