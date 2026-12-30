---
title: Chapitre 29 — Comptes critiques, authentification et secrets
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

> **Note pédagogique** : ce chapitre est long. Il est structuré en trois sous-blocs majeurs : (A) comptes critiques et récupération, (B) mots de passe et coffres, (C) MFA, passkeys et clés physiques. Chacun peut être lu indépendamment, mais ensemble ils forment l’architecture d’authentification personnelle.

## A. Comptes critiques et récupération

## 29.1 L’email principal comme centre de gravité

L’email principal n’est pas un compte parmi d’autres. C’est le **pivot** :

- Récupération de mot de passe de la quasi-totalité des services.
- Réception des codes MFA par email (à éviter, mais courant).
- Notifications de connexion suspectes.
- Identifiant de récupération de comptes Apple/Google/Microsoft.

**Sa compromission cascade en compromission massive**. Sa protection prime sur tout.

Mesures concrètes :

- Mot de passe unique et long (gestionnaire obligatoire, Ch 29.7).
- Clé d’accès ou clé de sécurité matérielle ; à défaut TOTP. Jamais de SMS, **y compris comme méthode de secours**.
- Audit régulier des sessions actives.
- Surveillance des notifications de connexion (paramétrer alertes).
- Récupération configurée mais audit régulier (méthodes de récupération, contacts de récupération, codes).
- Règles de transfert et filtres : vérifier qu’aucune ne copie les messages vers une adresse inconnue. C’est la trace la plus durable d’une intrusion, elle survit au changement de mot de passe.
- Applications tierces autorisées et mots de passe d’application : révoquer ce qui ne sert plus.

## 29.2 Comptes pivots : Apple ID, Google, Microsoft

Selon l’écosystème, ces comptes contiennent : iCloud (photos, contacts, sauvegardes, mails, Keychain), Google (Gmail, Drive, photos, contacts, Android backup), Microsoft (OneDrive, Office, BitLocker recovery). Leur compromission = perte d’une grande partie de la vie numérique.

Mesures :

- Vérification en 2 étapes activée (FIDO2 idéalement).
- Clés de sécurité matérielles enregistrées.
- Mode protection avancée Google (Advanced Protection Program — pour cibles à risque).
- ADP iCloud activée.

## 29.3 Récupération de compte : le maillon faible

La compromission d’un compte sécurisé passe presque toujours par **la récupération**, pas par l’attaque directe :

- SIM swap pour intercepter les SMS de récupération (voir 29.5).
- Réponse à questions de sécurité devinées (par OSINT sur la cible).
- Accès au mail de récupération.
- Social engineering du support client.

Audit régulier :

- Numéro de téléphone de récupération : à jour, sécurisé (cf. anti-SIM swap).
- Email de récupération : sur compte sérieusement sécurisé.
- Questions de sécurité : réponses **fausses** mais mémorisables (« nom de jeune fille de ta mère » → ne pas répondre la vraie ; répondre une chaîne aléatoire stockée dans le gestionnaire).
- Contacts de récupération (Apple « Account Recovery Contacts ») : choisir précautionneusement.

**Le piège inverse : se verrouiller dehors.** Plus tu durcis, plus la perte de tes facteurs est définitive. Avec la Protection avancée de Google ou l’ADP d’Apple, le support **ne peut pas** t’aider. Deux clés de sécurité dans deux lieux, codes de secours sur papier, et un test réel une fois par an.

## 29.4 Sessions actives et appareils

Tous les services majeurs proposent une vue « appareils connectés » ou « sessions actives ». À auditer mensuellement :

- Quelles sessions sont actives ?
- Sur quels appareils, depuis où, depuis quand ?
- Y a-t-il des sessions inconnues ?
- Révoquer les sessions inactives ou suspectes.

## 29.5 Anti-SIM swap

Le SIM swap consiste, pour un attaquant, à convaincre ton opérateur de lui donner ta ligne sur sa SIM. Tous les SMS et appels arrivent chez lui. La récupération de comptes par SMS devient sienne. Le fraudeur est parfois aidé de l’intérieur, par un employé ou un compte de boutique volé. En novembre 2025, le tribunal judiciaire de Paris a condamné ensemble une banque et un opérateur à rembourser une victime[^simswap].

Défenses :

- **La seule défense complète : ne dépendre d’aucun SMS.** Retirer son numéro des comptes critiques, une fois la clé d’accès ou le TOTP en place.
- **Compte client de l’opérateur** : c’est lui qu’on attaque. Mot de passe unique, second facteur, e-mail dédié. Demander quelles vérifications supplémentaires l’opérateur propose ; un code de blocage existe chez certains, rarement en France.
- **eSIM** : elle empêche le vol physique de la carte, **pas** le transfert frauduleux, qui se fait alors par un simple QR code.
- **Numéro discret** pour les comptes : un numéro qui n’est publié nulle part ne se demande pas à un opérateur.
- **Signal d’alerte** : perte soudaine et durable du réseau, SMS « votre nouvelle SIM est activée ». Appeler l’opérateur **immédiatement** depuis un autre téléphone, puis la banque, puis changer la récupération de l’e-mail. Chaque minute compte.

## B. Mots de passe et coffres

## 29.6 Unicité > complexité mémorisée

L’ère du « mot de passe complexe à mémoriser » est révolue. Un mot de passe par service, généré aléatoirement, stocké dans un gestionnaire. C’est la seule approche soutenable :

- **Unicité** : la réutilisation est la première cause de compromission de comptes. Quand un service fuite (et il fuitera), tous tes autres comptes avec le même mot de passe tombent.
- **Longueur > complexité** : 20+ caractères aléatoires > 8 caractères « complexes ». Un gestionnaire les génère.
- **Mot de passe maître** : ton unique mot de passe humainement mémorisable. Doit être long, unique, aléatoire dans une certaine mesure. Phrase de passe Diceware (6 à 8 mots tirés **aux dés**, pas choisis) recommandée. À noter sur papier, en lieu sûr, jusqu’à ce qu’elle soit retenue.

## 29.7 Gestionnaires : Bitwarden, KeePassXC, 1Password, Proton Pass

- **Bitwarden** : open source, freemium, cloud par défaut (auto-hébergement via Vaultwarden possible). Audits réguliers. Standard pour la plupart.
- **KeePassXC** : open source, 100 % local. Base chiffrée à synchroniser manuellement si multi-appareil (Syncthing, Nextcloud, Dropbox+Cryptomator). Pour profils techniques privacy-maximalistes.
- **1Password** : commercial, propre, cloud propre. Bonne UX. Audits réguliers. Canadien. Une **clé secrète** de 128 bits, créée sur ton appareil, s’ajoute au mot de passe : un coffre volé chez l’éditeur est inutilisable sans elle.
- **Proton Pass** : open source, intégré à Proton, alias e-mail intégrés.
- **Mots de passe (Apple)** et le gestionnaire de Google : corrects pour qui n’en utiliserait pas d’autre, à condition d’activer le chiffrement de bout en bout côté Google. Tout dépend alors du compte pivot.

**Anti-recommandation** : LastPass, après les fuites de 2022-2023 (compromission des coffres clients, exfiltration des données chiffrées qui permettent un brute-force offline). Des vols de cryptomonnaies liés à ces coffres se poursuivaient des années après : **un coffre volé reste attaquable indéfiniment**. Changer le mot de passe maître ne protège pas la copie déjà partie ; il faut changer les mots de passe qu’elle contient. À éviter.

**Ce que « zéro connaissance » ne garantit pas.** En février 2026, des chercheurs de l’ETH Zurich ont montré que des serveurs **malveillants** pouvaient, chez Bitwarden, LastPass et Dashlane, récupérer des mots de passe par les fonctions de partage, de récupération ou de compatibilité ancienne[^ethpw]. Les éditeurs ont corrigé une partie. Ce scénario suppose que l’éditeur lui-même soit piraté ou contraint. Conséquences :

- tenir l’application à jour, ne pas activer les fonctions de récupération par un tiers sans nécessité ;
- pour un secret que même l’éditeur ne doit pouvoir atteindre : KeePassXC, hors ligne ;
- ne pas mettre le **second facteur** des comptes vitaux dans le même coffre que le mot de passe.

**L’extension de navigateur** est la partie exposée. En août 2025, un chercheur a montré comment une page piégée peut faire remplir des identifiants par un clic détourné. Désactiver le remplissage automatique à l’ouverture ; déclencher le remplissage soi-même. En contrepartie, l’extension protège de l’hameçonnage : si elle ne **propose rien** sur la page, c’est que l’adresse est fausse.

## 29.8 Vaultwarden self-hosted

**Vaultwarden** est une réimplémentation serveur compatible avec les clients Bitwarden. Auto-héberger sur un VPS ou un serveur domestique te donne :

- Contrôle total des données chiffrées.
- Latence faible.
- Pas de dépendance à un fournisseur externe.

Coût : maintenance technique (mises à jour, sauvegardes du serveur, monitoring). Ne pas l’exposer directement sur Internet : le placer derrière un VPN. Si tu n’es pas en mesure de gérer cela, Bitwarden cloud est préférable.

## 29.9 KDF : Argon2id, scrypt, PBKDF2

La **Key Derivation Function** transforme ton mot de passe maître en clé de chiffrement. Sa résistance détermine la difficulté du brute-force offline en cas de fuite du coffre.

- **Argon2id** : la référence, coûteux à attaquer avec des cartes graphiques. À privilégier.
- **scrypt** : bonne alternative, plus ancienne.
- **PBKDF2** : ancienne génération, moins résistante. Par défaut historique de Bitwarden, qui a migré vers Argon2id en option en 2023.

Configurer son gestionnaire avec Argon2id et paramètres élevés (mémoire ≥ 64 Mo, itérations ≥ 3, parallélisme 4). Si l’on reste en PBKDF2 : 600 000 itérations au minimum. Compromis : un déverrouillage un peu plus lent. Aucun réglage ne sauve un mot de passe maître faible.

## C. MFA, passkeys et clés physiques

## 29.10 MFA : hiérarchie de sécurité

|MFA                                         |Sécurité                              |Recommandation              |
|--------------------------------------------|--------------------------------------|----------------------------|
|**SMS**                                     |Faible (SIM swap, MITM)               |À éviter                    |
|**Email**                                   |Faible (cascade si mail compromis)    |À éviter                    |
|**TOTP** (Aegis, Ente Auth, 2FAS)           |Moyen : le code se tape aussi sur un faux site|Acceptable          |
|**Push** (Microsoft, Duo)                   |Moyen ; exiger la saisie du numéro affiché    |Acceptable          |
|**FIDO2 / WebAuthn**                        |Excellent (résistant phishing)        |**Recommandé**              |
|**Clé matérielle FIDO2** (YubiKey, Nitrokey)|Excellent (hardware-bound)            |**Recommandé pour critique**|

**Ce que le MFA classique ne bloque pas.** Un faux site placé entre toi et le vrai (*adversary-in-the-middle*) relaie ton mot de passe **et** ton code, puis garde la session. SMS, TOTP et push tombent tous. Seuls FIDO2 et les clés d’accès résistent, parce que la clé vérifie elle-même le nom du site.

**Le code d’appareil** (*device code phishing*) contourne même cette protection. On te fait saisir un code sur la **vraie** page de Microsoft ou de Google, ce qui connecte l’appareil de l’attaquant. La règle est simple : ne jamais saisir un code que l’on t’a envoyé, seulement celui affiché sur ton propre appareil.

**La méthode la plus faible fait la loi.** Une clé physique ne sert à rien si le SMS reste accepté en secours. Il faut donc relire la liste des méthodes de récupération de chaque compte important, et en retirer les plus fragiles.

Pour le **TOTP**, pense enfin à exporter une sauvegarde chiffrée de l’application. L’application Raivo est à remplacer : revendue en 2023, une mise à jour a effacé les codes d’utilisateurs en 2024.

## 29.11 Passkeys

**Passkeys** sont l’implémentation grand public de WebAuthn. Une passkey est une paire de clés cryptographiques, stockée sur ton appareil (ou dans un trousseau cloud E2EE), qui s’authentifie auprès d’un service sans mot de passe.

Deux types :

- **Synchronisées** (via iCloud Keychain, Google Password Manager, Bitwarden, 1Password) : disponibles sur tous tes appareils, mais dépendantes du trousseau : qui prend le compte Apple, Google ou le gestionnaire prend toutes les clés d’accès.
- **Device-bound** (sur clé physique FIDO2) : ne sortent jamais de la clé. Maximum de sécurité.

Adoption en 2025-2026 : Google, Apple, Microsoft, GitHub, Amazon, et beaucoup d’autres. Vérifier, service par service, que le mot de passe et le SMS peuvent ensuite être **retirés**.

## 29.12 Clés physiques : YubiKey, Nitrokey, SoloKey

- **YubiKey 5 series** : référence commerciale. Multiples protocoles (FIDO2/WebAuthn, FIDO U2F, OTP, OpenPGP smartcard, PIV). Micrologiciel fermé et **non modifiable** : une clé achetée avant la version 5.7 (mai 2024) garde la faille EUCLEAK, qui permet de cloner une clé avec un accès physique et du matériel de laboratoire. Risque faible pour la plupart, à remplacer pour un profil très exposé. Différents form factors (USB-A, USB-C, NFC).
- **Nitrokey 3** : open source matériel et logiciel. Allemagne. Bon pour profil sensible/transparence.
- **SoloKey** : open source, plus militante. Développement très ralenti : ne plus acheter sans vérifier l’état du projet.

![Clé YubiKey 5C NFC sur un trousseau, à côté d’une clé neuve dans son emballage](../../../../assets/opsec-privacy-yubikey-5c.webp)

*Une principale sur le trousseau, une de secours encore emballée : la bonne façon d’acheter ses clés. Image : Daniel Aleksandersen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:YubiKey_5C_NFC.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Stratégie à deux clés** : toujours avoir une clé principale et une clé de secours, enregistrées toutes deux sur tes comptes critiques. La principale au quotidien, la secondaire dans un coffre. Une clé FIDO2 **ne se copie pas** : il faut enregistrer les deux séparément sur chaque compte. Leur définir un code PIN.

## 29.13 Procédure en cas de compromission

Tu suspectes ton compte compromis :

1. **Prendre un appareil sain.** Si un logiciel voleur est sur l’ordinateur, changer le mot de passe depuis cette machine le donne à l’attaquant.
1. **Changer le mot de passe, puis révoquer toutes les sessions et les applications autorisées.** L’un sans l’autre laisse l’attaquant connecté.
1. **Audit des modifications récentes** : email de récupération changé ? Règle de transfert ou filtre qui efface des notifications ? Mot de passe d’application créé ? Appareil relié ? Méthodes MFA ajoutées par un tiers ?
1. **Vérifier les logs** (Google Account → Activité, Apple ID → Appareils, etc.).
1. **Si compromission confirmée du gestionnaire de mots de passe** : changer *tous* les mots de passe critiques, considérer le coffre comme exposé.
1. **Communication** : prévenir les contacts si phishing depuis ton compte ; déclarer aux plateformes ; déposer plainte si pertinent.

**Avant tout nettoyage** : captures d’écran datées des connexions, adresses et modifications. Elles serviront à la plainte et disparaissent vite.

[^simswap]: Synaris, [Arnaque à la carte SIM](https://synaris.fr/arnaques/carte-sim/), décision du TJ de Paris du 25 novembre 2025.
[^ethpw]: SecurityWeek, [Password managers vulnerable to vault compromise under malicious server](https://www.securityweek.com/password-managers-vulnerable-to-vault-compromise-under-malicious-server/), février 2026.

-----
