---
title: Chapitre 3 — Hachage, signature et chiffrement
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie I — Les fondations
  - index.md
---

les briques cryptographiques

Lorsque des collègues parlent de RSA 2048, ECC, SHA-256 ou AES, ils parlent des mécanismes mathématiques utilisés autour des certificats.

## Le hachage (hash)

Un **hash** est une empreinte de taille fixe calculée à partir de données de taille quelconque. Une bonne fonction de hachage a trois propriétés :

- **Déterministe** : les mêmes données donnent toujours la même empreinte.
- **Effet avalanche** : modifier un seul caractère change complètement l'empreinte.
- **Résistante aux collisions** : il est impossible en pratique de trouver deux données différentes qui ont la même empreinte, ou de retrouver les données à partir de l'empreinte.

Exemple réel, en SHA-256 : un seul chiffre change, et l'empreinte n'a plus rien à voir.

```text
« Virement de 100 euros à Sophie »  →  e9893d069a382f4d9e2768c86f70b3c5d42bee9905327c8798e3a29880cb4a1d
« Virement de 900 euros à Sophie »  →  c78d058b822d666d8f4e23fb9f58485331b34012e34459b936942dbed2f64430
```


Pour le tester sous Windows :

```powershell
Get-FileHash .\contrat.pdf -Algorithm SHA256
```


**Un hash n'est pas un chiffrement** : il n'existe aucune clé permettant de « déchiffrer » l'empreinte pour retrouver le contenu original.

L'empreinte d'un certificat lui-même s'appelle le **thumbprint** (empreinte numérique) : c'est le hash de tout le certificat. Windows l'affiche en SHA-1 par habitude, ce qui sert seulement d'identifiant, pas de mécanisme de sécurité.

## La signature numérique, étape par étape

On ne signe pas un document entier avec la clé privée (ce serait lent) : on signe son **empreinte**.

```mermaid
flowchart LR
    subgraph Signataire
    D1["Document"] --> H1["Hash SHA-256"] --> S["Chiffrement de l'empreinte<br/>avec la clé PRIVÉE"] --> SIG["Signature"]
    end
    subgraph Vérificateur
    D2["Document reçu"] --> H2["Hash recalculé"]
    SIG --> V["Vérification<br/>avec la clé PUBLIQUE"]
    H2 --> C{"Les deux<br/>correspondent ?"}
    V --> C
    end
```


1. Le signataire calcule l'empreinte du document.
2. Il produit la signature de cette empreinte avec sa clé privée.
3. Il envoie le document, la signature et son certificat.
4. Le destinataire recalcule l'empreinte du document reçu.
5. Il vérifie la signature avec la clé publique contenue dans le certificat.
6. Si les deux correspondent, le document n'a pas été modifié et il a bien été signé avec la clé privée associée au certificat.

Il reste ensuite à vérifier que le **certificat** lui-même est digne de confiance (chapitre 16) : une signature mathématiquement correcte faite avec un certificat autosigné par un inconnu ne prouve rien.

Un certificat est lui-même un document signé : l'autorité de certification signe l'empreinte de son contenu avec **sa** clé privée. C'est exactement le même mécanisme.

## Symétrique contre asymétrique

| | Symétrique | Asymétrique |
|---|---|---|
| Clés | Une même clé secrète pour chiffrer et déchiffrer | Deux clés distinctes mais mathématiquement liées |
| Exemples | AES, ChaCha20 | RSA, ECDSA, ECDH, Ed25519 |
| Vitesse | Très rapide | Lent (de l'ordre de mille fois plus) |
| Difficulté | Partager la clé secrète sans qu'elle soit interceptée | Prouver à qui appartient la clé publique (d'où le certificat) |

En pratique, on combine les deux : c'est le **chiffrement hybride**. Une clé symétrique aléatoire (clé de session) chiffre les données, et la cryptographie asymétrique sert à échanger ou protéger cette clé de session. TLS, S/MIME et BitLocker fonctionnent ainsi.

## Les algorithmes courants

| Algorithme | Catégorie | Usage |
|---|---|---|
| RSA | Asymétrique | Signature et certains mécanismes de chiffrement |
| ECDSA | Asymétrique (courbes elliptiques) | Signature numérique |
| ECDH | Asymétrique (courbes elliptiques) | Établissement de secrets partagés |
| ECC | Famille asymétrique | Cryptographie sur courbes elliptiques |
| Ed25519 | Asymétrique | Signature numérique |
| AES | Symétrique | Chiffrement des données |
| SHA-256, SHA-384 | Hachage | Calcul d'empreintes |
| SHA-1, MD5 | Hachage | **Obsolètes** : collisions démontrées, refusés pour les signatures de certificats |

## Tailles de clés et robustesse

À sécurité équivalente, les courbes elliptiques utilisent des clés bien plus courtes que RSA :

| Niveau de sécurité | RSA | Courbe elliptique | Remarque |
|---|---|---|---|
| ~112 bits | 2048 bits | — | Minimum courant aujourd'hui |
| ~128 bits | 3072 bits | 256 bits (P-256) | Recommandé au-delà de 2030 pour RSA |
| ~192 bits | 7680 bits | 384 bits (P-384) | Autorités racines, usages sensibles |

L'ANSSI (guide des mécanismes cryptographiques) admet RSA 2048 pour des usages qui ne dépassent pas 2030 et recommande 3072 bits au-delà ; pour les courbes elliptiques, 256 bits minimum. Un certificat d'AC racine valable vingt ans doit donc être dimensionné pour la fin de sa vie, pas pour aujourd'hui.

## La menace quantique et la cryptographie post-quantique

Un ordinateur quantique suffisamment puissant casserait RSA et les courbes elliptiques (algorithme de Shor). Il n'existe pas encore, mais deux raisons poussent à s'y préparer dès maintenant :

- **« Récolter maintenant, déchiffrer plus tard »** (*harvest now, decrypt later*) : un attaquant peut enregistrer aujourd'hui des échanges chiffrés pour les déchiffrer dans dix ou quinze ans. C'est un risque pour le **chiffrement** de données qui doivent rester secrètes longtemps.
- **La durée de vie des PKI** : une AC racine créée aujourd'hui pour vingt ans sera encore en service quand la menace se concrétisera.

Le NIST a publié en 2024 les premiers standards post-quantiques : **ML-KEM** (FIPS 203, échange de clés) et **ML-DSA** (FIPS 204, signature). Les navigateurs utilisent déjà un échange de clés **hybride** (classique + ML-KEM) dans TLS. Pour les certificats, la transition est plus lente. L'ANSSI recommande l'**hybridation** (algorithme classique et post-quantique combinés) pendant la transition.

La capacité à changer d'algorithme sans tout reconstruire s'appelle la **crypto-agilité** : savoir inventorier ses certificats et ses algorithmes, et pouvoir les remplacer.
