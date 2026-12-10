---
title: Chapitre 2 — La clé publique et la clé privée
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie I — Les fondations
  - index.md
---

C'est probablement la notion la plus importante pour comprendre tout le reste.

La cryptographie asymétrique repose sur deux clés mathématiquement liées, que l'on appelle une **paire de clés** ou une **bi-clé**. On ne peut pas, en pratique, retrouver la clé privée à partir de la clé publique : la sécurité repose sur des problèmes mathématiques difficiles (factorisation de grands nombres pour RSA, logarithme discret sur courbe elliptique pour ECC).

- **Clé publique** : peut être communiquée à tout le monde. Elle figure dans le certificat.
- **Clé privée** : doit rester secrète. Elle permet de prouver son identité, de signer ou de déchiffrer.

| Fonction | Clé publique | Clé privée |
|---|---|---|
| Partageable | Oui | Non |
| Présente dans le certificat X.509 | Oui | Non |
| Vérifier une signature | Oui | Non |
| Créer une signature | Non | Oui |
| Chiffrer pour un destinataire* | Oui | Non |
| Déchiffrer les données reçues* | Non | Oui |

*Selon l'algorithme et le mécanisme cryptographique employés : ECDSA ou Ed25519, par exemple, servent seulement à signer.*

## Exemple simple : la boîte aux lettres

- Tout le monde peut déposer une lettre dans ta boîte (chiffrer avec ta clé publique).
- Seul le propriétaire possède la clé qui l'ouvre (déchiffrer avec ta clé privée).

C'est une analogie du **chiffrement** asymétrique.

Pour la **signature**, le sens est inversé : tu utilises ta clé privée pour créer une signature, que tout le monde peut vérifier avec ta clé publique. Pense à un sceau de cire : un seul sceau existe (la clé privée), mais chacun peut comparer l'empreinte avec le modèle publié (la clé publique).

| Opération | Clé utilisée par l'émetteur | Clé utilisée par le destinataire |
|---|---|---|
| Chiffrement | Clé **publique** du destinataire | Sa propre clé **privée** pour déchiffrer |
| Signature | Sa propre clé **privée** pour signer | Clé **publique** de l'émetteur pour vérifier |

## Ce que contient (et ne contient pas) un certificat

**Le certificat ne contient jamais la clé privée.** Il contient la clé publique, des informations d'identité, des usages et la signature de l'autorité qui l'a délivré.

En revanche, un **fichier** peut regrouper les deux : un conteneur PFX / PKCS#12 contient le certificat **et** sa clé privée (chapitre 20). C'est la source de nombreuses confusions : « envoie-moi le certificat » peut vouloir dire « envoie-moi le `.cer` » (sans risque) ou « envoie-moi le `.pfx` » (un secret).

!!! tip "À retenir"
    Récupérer le certificat de quelqu'un ne permet pas de se faire passer pour lui. Récupérer sa **clé privée**, si.
    Toute la sécurité des certificats revient donc à protéger les clés privées : c'est l'objet de la partie III.
