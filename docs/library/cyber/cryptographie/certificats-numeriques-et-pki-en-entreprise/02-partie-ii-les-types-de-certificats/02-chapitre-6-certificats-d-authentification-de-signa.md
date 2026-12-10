---
title: Chapitre 6 — Certificats d'authentification, de signature et de chiffrement
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

## Le certificat d'authentification

Son objectif est de **prouver une identité** auprès d'un système. Exemple : tu te connectes au VPN de l'entreprise sans saisir de mot de passe, grâce à un certificat.

Le serveur ne se contente pas de recevoir ton certificat : il vérifie que tu possèdes effectivement la clé privée associée. C'est la **preuve de possession**, par un mécanisme de défi-réponse :

```mermaid
sequenceDiagram
    participant P as Poste de Jean
    participant S as Serveur VPN
    P->>S: Voici mon certificat (clé publique + identité)
    S->>S: Vérifie la chaîne, la validité, la révocation, l'EKU
    S->>P: Défi : signe ce nombre aléatoire
    P->>P: Signe le défi avec la clé privée (TPM, token…)
    P->>S: Réponse signée
    S->>S: Vérifie la signature avec la clé publique du certificat
    S-->>P: Accès accordé
```


C'est essentiel, car n'importe qui peut récupérer une copie d'un certificat public : il est envoyé en clair à chaque connexion. **Posséder le certificat public ne permet pas de se faire passer pour son propriétaire.** Le défi étant aléatoire et différent à chaque fois, une réponse enregistrée ne peut pas non plus être rejouée.

## Le certificat de signature électronique

Il permet de **signer numériquement** des données ou des documents :

- signature d'un PDF ou d'un contrat ;
- signature d'un courrier électronique ;
- validation d'un bon de commande ;
- signature d'une facture ou d'un acte administratif.

Le principe a été vu au chapitre 3 : une empreinte du document est calculée, la clé privée sert à produire la signature, le destinataire la vérifie avec la clé publique. Si les données couvertes par la signature sont modifiées, la vérification échoue.

La signature permet d'établir :

| Propriété | Signification |
|---|---|
| Authenticité | Identifier le signataire, sous réserve de la confiance accordée au certificat |
| Intégrité | Vérifier que les données signées n'ont pas été altérées |
| Non-répudiation | Fournir des éléments de preuve de la signature, selon les garanties techniques et juridiques |

**Une signature électronique ne chiffre pas le document.** Il peut rester lisible par tout le monde. Signer et chiffrer sont deux opérations distinctes, qu'on peut combiner.

La valeur juridique d'une signature dépend du niveau de garantie (règlement eIDAS, chapitre 29).

## Le certificat de chiffrement

Son rôle est de **protéger la confidentialité** des données. Exemple d'un échange de mails entre Jean et Sophie :

```mermaid
sequenceDiagram
    participant J as Jean
    participant S as Sophie
    J->>J: Récupère le certificat de Sophie (annuaire, GAL)
    J->>J: Chiffre le message avec une clé AES aléatoire
    J->>J: Chiffre la clé AES avec la clé PUBLIQUE de Sophie
    J->>S: Message chiffré + clé AES chiffrée
    S->>S: Déchiffre la clé AES avec sa clé PRIVÉE
    S->>S: Déchiffre le message avec la clé AES
```


On utilise donc un **chiffrement hybride** : une clé symétrique chiffre les données et un mécanisme asymétrique protège cette clé. On rencontre ces certificats dans S/MIME, Outlook, EFS (chiffrement de fichiers Windows) et certains systèmes de protection documentaire.

Pour envoyer un mail chiffré, il faut disposer du **certificat du destinataire** : c'est pourquoi les certificats S/MIME sont publiés dans l'annuaire (attribut `userCertificate` dans Active Directory, carnet d'adresses global d'Exchange).

!!! warning "Perte de la clé de chiffrement = perte des données"
    Lorsqu'une clé privée de chiffrement est définitivement perdue (token cassé, poste réinstallé, TPM effacé), les
    données chiffrées avec la clé publique correspondante deviennent **irrécupérables**. C'est pourquoi les entreprises
    mettent en place un **archivage sécurisé des clés de chiffrement** (*Key Archival*, agent KRA, chapitre 15).
    On n'archive jamais une clé de **signature** : elle doit rester sous le seul contrôle de son titulaire.

## Pourquoi séparer signature et chiffrement ?

Les besoins sont opposés :

| | Clé de signature | Clé de chiffrement |
|---|---|---|
| En cas de perte | On en génère une nouvelle ; les anciennes signatures restent vérifiables | Les données chiffrées sont perdues sans copie de la clé |
| Copie de secours (séquestre) | **Interdite** : une copie ruinerait la non-répudiation | **Souhaitable** pour l'entreprise |
| Contrôle | Exclusif au titulaire | Partagé avec un agent de recouvrement |

D'où la bonne pratique : **deux certificats distincts**, l'un pour signer (*Key Usage* Digital Signature), l'autre pour chiffrer (*Key Usage* Key Encipherment).
