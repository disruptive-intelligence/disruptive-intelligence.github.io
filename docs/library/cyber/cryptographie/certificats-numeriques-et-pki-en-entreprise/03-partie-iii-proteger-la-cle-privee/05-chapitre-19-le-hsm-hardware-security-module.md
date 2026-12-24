---
title: Chapitre 19 — Le HSM (Hardware Security Module)
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

Le **HSM** (module matériel de sécurité) est un équipement cryptographique spécialisé dans la protection et l'utilisation de clés particulièrement sensibles. Pour simplifier, c'est un coffre-fort cryptographique professionnel, destiné aux infrastructures et aux applications plutôt qu'à un utilisateur individuel.

Il protège notamment :

- les clés privées d'une **autorité de certification** ;
- les clés d'un système bancaire (cartes de paiement, transactions) ;
- les clés d'un service de signature centralisé (signature électronique à distance) ;
- les clés maîtres d'une infrastructure cloud (*Azure Key Vault Managed HSM*, *AWS CloudHSM*).

Il peut prendre la forme d'un boîtier réseau, d'une carte PCIe, d'une clé USB spécialisée ou d'un service dans le cloud. Les produits du marché : Thales Luna, Entrust nShield, Utimaco.

![Boîtier noir au format rack](../../../../assets/certificats-numeriques-et-pki-en-entreprise-hsm-reseau.webp)

*Un HSM réseau, le Luna SA : il se monte en baie et sert plusieurs serveurs. Image : HelmSE1, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Luna_SA_Hardware_Security_Module.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

![Carte PCIe nCipher nShield F3](../../../../assets/certificats-numeriques-et-pki-en-entreprise-hsm-pcie.webp)

*Un HSM en carte PCIe, le nShield F3 : il ne sert que la machine où il est installé. Image : Alexander Klink, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NCipher_nShield_F3_Hardware_Security_Module.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

Ce qui distingue un HSM :

- **certification** : FIPS 140-3 (États-Unis), Critères communs ou qualification ANSSI. Les certificats **FIPS 140-2** sont tous passés en liste « historique » en septembre 2026 : ils restent tolérés pour l'existant, mais un nouvel achat doit viser 140-3 ;[^fips]
- **résistance physique** : détection d'ouverture du boîtier, effacement des clés en cas d'intrusion (*tamper response*) ;
- **contrôle M parmi N** : une opération sensible (activer la clé de l'AC racine) exige la présence de plusieurs administrateurs, chacun avec sa carte (par exemple 3 sur 5) ;
- **journal d'audit** de chaque opération ;
- **performance** : des milliers de signatures par seconde.

Les applications dialoguent avec le HSM par une interface standard, le plus souvent **PKCS#11**, ou par un fournisseur KSP sous Windows (chapitre 33).

**Trois questions à poser au fournisseur de HSM aujourd'hui** :

- Le module gère-t-il **ML-DSA** et ML-KEM, dans le firmware **certifié** et pas seulement dans une version d'essai ?
- La mise à jour conserve-t-elle les clés existantes, et faut-il une nouvelle licence ?
- Le fournisseur KSP pour Windows expose-t-il ces algorithmes à AD CS ? La documentation de Microsoft ne donne d'exemple qu'avec le fournisseur **logiciel**.

[^fips]: NIST, [FIPS 140-3 Transition Effort](https://csrc.nist.gov/Projects/FIPS-140-3-Transition-Effort).
