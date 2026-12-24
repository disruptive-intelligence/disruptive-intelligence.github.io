---
title: Chapitre 30 — Lire un certificat X.509
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

**X.509** est le format de certificat utilisé dans les PKI d'entreprise et sur le web (version 3, avec extensions). Voici un exemple fictif, tel qu'on le rencontre dans Windows (onglet *Détails*) :

| Champ | Valeur | Ce que ça veut dire |
|---|---|---|
| Version | V3 | Version du format, qui autorise les extensions |
| Subject | `CN=Jean Dupont` | Identité du titulaire ; le CN est le *Common Name* |
| Issuer | `CN=Entreprise Issuing CA` | L'autorité qui a signé ce certificat |
| Serial Number | `4A:82:9F:31:07` | Numéro unique chez cette autorité ; c'est lui que liste la CRL |
| Not Before | 10/12/2026 | Début de validité |
| Not After | 10/12/2027 | Fin de validité |
| Public Key | RSA 2048 bits (clé dans le TPM) | La clé publique du titulaire |
| Signature Algorithm | SHA-256 with RSA | Algorithme utilisé par l'autorité pour signer |
| SAN | `UPN=jean.dupont@entreprise.fr` | Noms alternatifs : DNS, UPN, adresse mail |
| Key Usage | Digital Signature | Opérations cryptographiques autorisées |
| Extended Key Usage | Client Authentication | Usages applicatifs autorisés |
| Basic Constraints | `CA: FALSE` | Ce certificat n'est pas une autorité : il ne peut pas en signer d'autres |
| Subject Key Identifier | `5C:1E:…` | Identifiant de la clé du titulaire |
| Authority Key Identifier | `7B:40:…` | Identifiant de la clé de l'émetteur, pour construire la chaîne |
| CDP | `http://pki.entreprise.fr/IssuingCA.crl` | Où télécharger la CRL |
| AIA | `http://pki.entreprise.fr/IssuingCA.crt`, `http://ocsp.entreprise.fr` | Où trouver le certificat de l'émetteur et le répondeur OCSP |
| Certificate Template | `ENTREPRISE-User-TPM-Authentication` | Modèle AD CS utilisé (extension propre à Microsoft) |
| SID (extension de sécurité) | `S-1-5-21-…-1104` | SID du compte AD, ajouté par AD CS pour le mapping fort |
| Thumbprint | `9B:23:87:A1:…` | Empreinte de tout le certificat (calculée, pas stockée dedans) |

## Subject, CN, DN, SAN et UPN

| Terme | Signification | Exemple |
|---|---|---|
| Subject | Identité du titulaire | Jean Dupont |
| CN | Common Name | Jean Dupont |
| DN | Distinguished Name | `CN=Jean Dupont, OU=Informatique, O=Entreprise, C=FR` |
| SAN | Subject Alternative Name | DNS, UPN, mail, adresse IP, URI |
| UPN | User Principal Name | jean.dupont@entreprise.fr |
| FQDN | Nom de domaine complet | serveur01.entreprise.fr |
| O | Organization | Entreprise |
| OU | Organizational Unit | Informatique |
| C | Country | FR |

Le **SAN** est le champ qui compte pour la validation des noms de serveurs TLS et pour l'identification des utilisateurs à l'ouverture de session. C'est aussi un champ sensible : une AC qui laisse le demandeur choisir librement le SAN lui permet de demander un certificat au nom de n'importe qui (chapitre 36).

## Key Usage (KU)

Le Key Usage définit les catégories d'opérations cryptographiques pour lesquelles la clé est prévue.

| Key Usage | Fonction |
|---|---|
| Digital Signature | Signature numérique (authentification, TLS, signature de mails) |
| Key Encipherment | Protection de clés cryptographiques (chiffrement d'une clé de session en RSA) |
| Data Encipherment | Chiffrement direct de données (rare) |
| Key Agreement | Établissement d'un secret partagé (ECDH) |
| Content Commitment | Engagement relatif au contenu signé, anciennement *Non Repudiation* |
| Certificate Signing | Signature d'autres certificats (réservé aux AC) |
| CRL Signing | Signature des listes de révocation (réservé aux AC) |

## Extended Key Usage (EKU)

L'EKU précise la **finalité applicative** du certificat. Chaque usage est désigné par un **OID** (*Object Identifier*), un identifiant numérique normalisé.

| EKU | OID |
|---|---|
| Server Authentication | 1.3.6.1.5.5.7.3.1 |
| Client Authentication | 1.3.6.1.5.5.7.3.2 |
| Code Signing | 1.3.6.1.5.5.7.3.3 |
| Email Protection | 1.3.6.1.5.5.7.3.4 |
| Time Stamping | 1.3.6.1.5.5.7.3.8 |
| OCSP Signing | 1.3.6.1.5.5.7.3.9 |
| Smart Card Logon | 1.3.6.1.4.1.311.20.2.2 |
| PKINIT Client Authentication | 1.3.6.1.5.2.3.4 |
| Certificate Request Agent (agent d'inscription) | 1.3.6.1.4.1.311.20.2.1 |
| KDC Authentication (contrôleur de domaine) | 1.3.6.1.5.2.3.5 |
| Document Signing | 1.3.6.1.4.1.311.10.3.12 |
| Encrypting File System | 1.3.6.1.4.1.311.10.3.4 |
| EFS Recovery | 1.3.6.1.4.1.311.10.3.4.1 |
| Key Recovery Agent | 1.3.6.1.4.1.311.21.6 |
| IP Security IKE Intermediate (VPN IPsec) | 1.3.6.1.5.5.8.2.2 |
| Any Purpose | 2.5.29.37.0 |

Lorsque les extensions KU et EKU sont toutes les deux présentes, l'usage doit être compatible avec **les deux**. Un certificat **sans EKU** ou avec **Any Purpose** est accepté pour tous les usages applicatifs : c'est dangereux sur un modèle que des utilisateurs peuvent demander.

Exemple concret : un certificat peut être valide, non expiré et associé à une clé privée utilisable, mais être refusé par le VPN parce qu'il n'a pas l'EKU *Client Authentication*.

## Basic Constraints

Cette extension indique si le certificat est celui d'une autorité (`CA: TRUE`) et, si oui, combien de niveaux d'autorités peuvent exister sous elle (`Path Length Constraint`). Un certificat final porte `CA: FALSE` : même s'il « signe » un autre certificat, aucun système correct ne l'acceptera comme émetteur.

## Voir le contenu d'un certificat

```powershell
certutil -dump .\certificat.cer
```


```bash
openssl x509 -in certificat.pem -noout -text
```
