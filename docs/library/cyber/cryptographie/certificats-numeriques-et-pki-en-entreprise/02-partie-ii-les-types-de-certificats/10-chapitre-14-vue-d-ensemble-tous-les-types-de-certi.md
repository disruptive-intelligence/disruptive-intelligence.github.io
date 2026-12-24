---
title: 'Chapitre 14 — Vue d''ensemble : tous les types de certificats'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

## Le grand tableau

| Type de certificat | Titulaire | Usage (EKU principal) | Support habituel de la clé | Durée habituelle | Émetteur habituel | Chapitre |
|---|---|---|---|---|---|---|
| Authentification de personne | Personne | Client Authentication, Smart Card Logon | TPM, carte, token | 1 à 3 ans | PKI interne, IGC ministérielle | 8 |
| Signature de personne | Personne | Email Protection, Document Signing | Carte, token (QSCD si qualifiée) | 1 à 3 ans | IGC, prestataire qualifié | 8 |
| Double usage authentification-signature | Personne | Client Authentication, Smart Card Logon, Email Protection | Carte agent | 3 ans | IGC ministérielle | 5 |
| Confidentialité (chiffrement) | Personne | Email Protection, EFS | Carte, token, logiciel ; clé séquestrée | 1 à 3 ans | PKI interne, IGC | 8 |
| Administrateur | Compte à privilèges | Smart Card Logon | Carte ou token dédiés | Courte | PKI interne | 7 |
| Poste de travail | Équipement | Client Authentication | TPM | 1 an | PKI interne (auto-enrollment) | 9 |
| Contrôleur de domaine | Équipement | KDC Authentication, Server Authentication | TPM ou logiciel | 1 an | PKI interne | 9 |
| Serveur TLS interne | Serveur | Server Authentication | Logiciel, TPM, HSM | 1 à 2 ans | PKI interne | 10 |
| Serveur TLS public | Serveur | Server Authentication | Logiciel, HSM | 200 jours, 100 jours au 15 mars 2027, 47 jours en 2029 | Autorité publique (Sectigo, DigiCert, Let's Encrypt…) | 10 |
| Client de service (mTLS) | Application | Client Authentication | Coffre, HSM | 1 an | PKI interne | 11 |
| RADIUS, VPN | Serveur | Server Authentication, IKE | Logiciel, HSM | 1 à 2 ans | PKI interne | 9 |
| Équipement réseau, objet | Équipement | Client Authentication | Puce de l'équipement | Variable | Fabricant puis PKI interne | 9 |
| Smartphone géré | Appareil ou utilisateur | Client Authentication, Email Protection | Puce du téléphone | 1 an | PKI interne via MDM | 12 |
| Téléphone sécurisé | Utilisateur et terminal | Propre à la solution | Carte à puce amovible | Propre à la solution | IGC de la solution | 12 |
| Téléphone IP | Appareil | Client Authentication | Puce du téléphone | Variable | Fabricant puis serveur de téléphonie | 12 |
| Cachet | Organisation | Document Signing, Email Protection | HSM | 1 à 3 ans | IGC, prestataire qualifié | 11 |
| Signature de code | Éditeur | Code Signing | Token, HSM (obligatoire) | 460 jours maximum (public), 1 à 3 ans (interne) | PKI interne ou autorité publique | 11 |
| Horodatage | Service | Time Stamping | HSM | Plusieurs années | IGC, prestataire | 11 |
| Fédération (*token-signing*) | Service d'identité | Signature de jetons | Logiciel, HSM | 1 an (AD FS), 3 ans (Entra ID) | Autosigné ou PKI interne | 11 |
| AC racine | Autorité | Certificate et CRL Signing | HSM hors ligne | 10 à 20 ans | Elle-même | 13 |
| AC émettrice | Autorité | Certificate et CRL Signing | HSM | 5 à 10 ans | Racine | 13 |
| Répondeur OCSP | Service | OCSP Signing | HSM ou logiciel | Courte | AC émettrice | 13 |
| Opérateur d'AE | Personne habilitée | Client Authentication | Carte à puce | 1 à 3 ans | IGC | 13 |
| Agent d'inscription | Personne habilitée | Certificate Request Agent | Carte à puce | 1 à 2 ans | PKI interne | 13 |
| KRA | Personne habilitée | Key Recovery Agent | Carte à puce | 2 ans | PKI interne | 13 |
| EFS et agent de récupération EFS | Personne | Encrypting File System | Logiciel | 1 an | PKI interne ou autosigné | 8 |
| Attestation (TPM, FIDO) | Puce, modèle de token | Attestation | Puce | Vie de l'équipement | Fabricant | 16 |
| Secure Boot (KEK, DB) | Éditeur du système ou fabricant | Signature des chargeurs de démarrage | Firmware UEFI | 15 ans environ | Microsoft, fabricant | 11 |

## Le même mot, des réalités différentes

Les appellations courantes ne désignent qu'**un** critère de la grille (chapitre 5). Savoir lequel évite bien des malentendus :

| On dit… | Le critère mis en avant | Ce qu'il faut demander pour compléter |
|---|---|---|
| « Certificat agent » | Le titulaire (une personne de l'organisation) | Quel usage ? Sur quel support ? |
| « Certificat machine » | Le titulaire (un équipement) | Poste, serveur, contrôleur ? Clé dans le TPM ? |
| « Certificat TPM » | Le support de la clé | Pour quel titulaire et quel usage ? |
| « Certificat sur carte » ou « sur clé USB » | Le support | Quels certificats la carte contient-elle ? |
| « Certificat de confidentialité » | L'usage (chiffrement) | La clé est-elle séquestrée ? |
| « Certificat RGS deux étoiles » | Le niveau de garantie | Quel usage ? Quelle AC ? |
| « Certificat qualifié » | Le niveau de garantie (eIDAS) | Signature, cachet ou site web ? Sur QSCD ? |
| « Certificat Sectigo » | L'émetteur | DV, OV, EV ? Serveur, code, S/MIME ? |
| « Certificat opérateur » | Le rôle du titulaire dans l'IGC | Quelles opérations permet-il ? |
| « Certificat serveur » | Le titulaire et l'usage | Interne ou public ? Quels noms dans le SAN ? |

## Les certificats qui ne sont pas des certificats X.509

Plusieurs mécanismes ressemblent à des certificats sans en être :

| Mécanisme | Différence |
|---|---|
| Clé FIDO2, passkey | Une paire de clés par service, sans autorité de certification (chapitre 17) |
| Clé SSH | Simple clé publique ajoutée dans `authorized_keys` (il existe des certificats SSH, mais dans un format propre à SSH) |
| Clé OpenPGP | Format et modèle de confiance différents (toile de confiance) |
| Jeton OAuth, ticket Kerberos | Preuve d'authentification délivrée **après** coup, valable quelques heures (chapitre 21) |

---
