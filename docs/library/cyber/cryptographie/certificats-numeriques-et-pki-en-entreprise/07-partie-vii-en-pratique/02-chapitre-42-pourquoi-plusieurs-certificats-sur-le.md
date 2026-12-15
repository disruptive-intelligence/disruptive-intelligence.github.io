---
title: Chapitre 42 — Pourquoi plusieurs certificats sur le même poste ?
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

C'est une bonne pratique de séparer les identités et les usages cryptographiques. Voici un inventaire fictif, mais représentatif, de ce que pourrait posséder un collaborateur :

| Certificat ou identifiant | Titulaire | Protection de la clé | Usage |
|---|---|---|---|
| Machine-Auth | PC-0042 | TPM | Authentification machine |
| User-Auth | Jean Dupont | TPM | Authentification utilisateur |
| User-VPN | Jean Dupont | TPM | VPN |
| User-Signature | Jean Dupont | Token USB | Signature de documents |
| User-SMIME | Jean Dupont | Logiciel ou matériel, clé archivée | Chiffrement des mails |
| SmartCard-Logon | Jean Dupont | Carte à puce | Ouverture de session |
| FIDO2 Credential* | Jean Dupont | Token USB | Authentification sans mot de passe |
| Entreprise Root CA | Autorité racine | Aucune clé privée sur le poste | Chaîne de confiance |
| Entreprise Issuing CA | Autorité intermédiaire | Aucune clé privée sur le poste | Chaîne de confiance |

*Un identifiant FIDO2 n'est pas un certificat X.509.*

Séparer les clés permet d'adapter la sécurité, les droits, la portabilité et les règles de renouvellement à chaque usage. C'est particulièrement important pour distinguer les clés de **signature** (sous le seul contrôle de leur titulaire) et les clés de **chiffrement** (qui peuvent nécessiter un archivage pour récupérer d'anciennes données), comme vu au chapitre 8.
