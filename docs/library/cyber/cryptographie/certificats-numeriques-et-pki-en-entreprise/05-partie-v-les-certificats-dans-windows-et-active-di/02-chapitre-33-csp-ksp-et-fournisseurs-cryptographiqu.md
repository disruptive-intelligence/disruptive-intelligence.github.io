---
title: Chapitre 33 — CSP, KSP et fournisseurs cryptographiques
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie V — Les certificats dans Windows et active directory
  - index.md
---

Ce sont les composants par lesquels Windows accède aux fonctions et aux clés cryptographiques. Une application ne parle pas directement au TPM ou au token : elle passe par un **fournisseur**.

| Acronyme | Signification |
|---|---|
| CSP | *Cryptographic Service Provider* — architecture CryptoAPI historique |
| KSP | *Key Storage Provider* — architecture CNG plus moderne |
| CNG | *Cryptography Next Generation*, l'API cryptographique actuelle de Windows |
| PKCS#11 | Interface standardisée d'accès aux équipements cryptographiques (tokens, HSM), surtout hors Windows |
| Minidriver | Pilote qui intègre une carte à puce ou un token dans Windows |

| Fournisseur | Fonction habituelle |
|---|---|
| Microsoft Software Key Storage Provider | Protection logicielle des clés |
| Microsoft Enhanced RSA and AES Cryptographic Provider | Ancien fournisseur logiciel CryptoAPI |
| Microsoft Platform Crypto Provider | Protection des clés **par le TPM** |
| Microsoft Smart Card Key Storage Provider | Utilisation de clés sur cartes à puce compatibles |
| SafeNet CSP/KSP | Accès à certains tokens et dispositifs Thales |

Si un collègue dit : « On a changé le provider du template pour utiliser le Platform Crypto Provider », cela signifie qu'il veut faire protéger les clés par le TPM plutôt que par un stockage purement logiciel.

Le fournisseur décide aussi des **algorithmes possibles**. Un ancien CSP CryptoAPI ne connaît que RSA ; P-384 et ML-DSA exigent un KSP (CNG). Quand un modèle refuse P-384, le fournisseur est la première chose à regarder.
