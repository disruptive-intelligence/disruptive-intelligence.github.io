---
title: Partie III — Protéger la clé privée
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
---

C'est ici qu'interviennent les notions de TPM, de token USB et de HSM. Le principal enjeu de sécurité n'est pas d'empêcher quelqu'un de **consulter** le certificat public, mais d'empêcher quelqu'un de **récupérer** ou **d'utiliser abusivement** la clé privée.

Deux menaces sont à distinguer :

| Menace | Exemple | Ce qui protège |
|---|---|---|
| **Vol de la clé** (copie) | Un attaquant exporte la clé et l'utilise ailleurs, depuis sa propre machine, pendant des mois | Clé non exportable, stockage matériel (TPM, token, HSM) |
| **Usage abusif sur place** | Un logiciel malveillant sur le poste demande au TPM de signer à la place de l'utilisateur | PIN ou biométrie à chaque usage, présence physique (toucher le token), détection sur le poste |

Le stockage matériel supprime la première menace, pas la seconde : un poste compromis peut **utiliser** la clé tant qu'il a la main, même s'il ne peut pas la **copier**. C'est déjà beaucoup : l'attaquant ne peut plus **signer** dès qu'il perd le poste.

Mais il peut garder ce qu'il a obtenu pendant qu'il avait la main :

- un **ticket Kerberos** ou un **jeton** de session (Entra ID, application web), valable des heures, parfois des semaines ;
- un **autre certificat**, demandé au nom de la victime avec une clé qu'il contrôle, valable un an si un modèle le permet.

Couper le poste ne suffit donc pas : il faut aussi fermer les sessions, chercher les certificats émis depuis le compte et les révoquer (chapitre 36).

## Dans cette partie

- [Chapitre 15 — Le certificat logiciel (soft token)](01-chapitre-15-le-certificat-logiciel-soft-token.md)
- [Chapitre 16 — Le TPM (Trusted Platform Module)](02-chapitre-16-le-tpm-trusted-platform-module.md)
- [Chapitre 17 — Le token USB cryptographique et la carte à puce](03-chapitre-17-le-token-usb-cryptographique-et-la-car.md)
- [Chapitre 18 — La carte agent et le cycle de vie d'une carte à puce](04-chapitre-18-la-carte-agent-et-le-cycle-de-vie-d-un.md)
- [Chapitre 19 — Le HSM (Hardware Security Module)](05-chapitre-19-le-hsm-hardware-security-module.md)
- [Chapitre 20 — Comparer les supports](06-chapitre-20-comparer-les-supports.md)
- [Chapitre 21 — Le mot « token » : attention aux différents sens](07-chapitre-21-le-mot-token-attention-aux-differents.md)
