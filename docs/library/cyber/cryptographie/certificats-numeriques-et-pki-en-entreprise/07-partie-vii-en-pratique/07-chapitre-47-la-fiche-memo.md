---
title: Chapitre 47 — La fiche mémo
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

Si tu ne devais retenir qu'une partie de ce cours, ce serait celle-ci.

| Notion | En une ligne |
|---|---|
| **Certificat** | Carte d'identité numérique qui associe une identité à une clé publique, signée par une autorité |
| **Clé privée** | Secret cryptographique qui permet d'utiliser cette identité ; ne doit jamais circuler |
| **Clé publique** | Clé partageable, qui permet notamment de vérifier les signatures et de chiffrer pour le titulaire |
| **Hash** | Empreinte de taille fixe ; un caractère modifié change tout ; ne se déchiffre pas |
| **TPM** | Coffre-fort cryptographique lié à l'ordinateur |
| **Token USB** | Dispositif cryptographique externe et transportable, déverrouillé par PIN |
| **Smart Card** | Carte à puce qui protège et utilise des clés |
| **HSM** | Coffre-fort cryptographique des infrastructures sensibles (clés des AC) |
| **PKI** | Infrastructure complète de gestion des certificats : AC, procédures, révocation |
| **CA** | Autorité qui délivre et signe les certificats |
| **Chaîne de confiance** | Suite de signatures qui relie un certificat à une racine approuvée |
| **CSR** | Demande de certificat : clé publique + identité, signées par la clé privée |
| **KU / EKU** | Usages cryptographiques / applicatifs autorisés |
| **SAN** | Le nom qui compte vraiment (DNS, UPN, mail) |
| **Authentification** | Prouver qui l'on est |
| **Autorisation** | Ce que l'on a le droit de faire |
| **Signature** | Prouver l'origine et l'intégrité de données |
| **Chiffrement** | Empêcher la lecture des données par des tiers non autorisés |
| **Révocation** | Invalider un certificat avant son expiration (CRL, OCSP) |
| **Template** | Modèle qui définit les caractéristiques d'un certificat à délivrer |
| **Mapping fort** | Lien vérifiable entre un certificat et un compte AD (extension SID) |
| **Grille d'un certificat** | Titulaire, usage, support, niveau de garantie, émetteur, mode de délivrance, durée |
| **Double usage** | Authentification et signature sur la même clé ; la confidentialité toujours à part |
| **Certificat de confidentialité** | Certificat de chiffrement, dont la clé est séquestrée |
| **RGS \* / \*\* / \*\*\*** | Niveaux de garantie des administrations : logiciel accepté / matériel et face-à-face / renforcé |
| **Qualifié (eIDAS)** | Certificat d'un prestataire qualifié ; sur QSCD, il permet la signature qualifiée |
| **AE / AED / MC** | Enregistre / enregistre par délégation sur un périmètre / vérifie pour le compte de son entité |
| **Certificat opérateur** | Certificat d'une personne habilitée à agir sur l'IGC ; le plus sensible de tous |
| **CMS** | Système qui gère le cycle de vie des cartes à puce |
| **DV / OV / EV** | Ce que l'autorité publique a vérifié : le domaine, l'organisation, l'organisation en profondeur |
| **Taille de clé en 2026** | RSA 3072 ou P-384 au minimum pour toute nouvelle autorité ; plus de P-256 |
| **Post-quantique** | ML-KEM pour l'échange de clés (maintenant), ML-DSA pour les certificats (à préparer) |
| **Durée du TLS public** | 200 jours, 100 au 15 mars 2027, 47 en 2029 : automatiser |
| **Certificat client public** | N'existe plus : mTLS = PKI privée |

Les quatre questions à se poser devant n'importe quel certificat : **à qui appartient-il, à quoi sert-il, où est sa clé privée, qui l'a délivré ?**

---
