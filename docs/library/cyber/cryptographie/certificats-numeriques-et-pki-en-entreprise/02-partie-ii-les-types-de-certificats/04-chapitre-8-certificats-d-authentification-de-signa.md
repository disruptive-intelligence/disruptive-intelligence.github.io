---
title: Chapitre 8 — Certificats d'authentification, de signature et de chiffrement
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


C'est essentiel, car n'importe qui peut récupérer une copie d'un certificat public. Il figure dans un annuaire, dans un mail signé ou dans la connexion elle-même (en clair jusqu'à TLS 1.2 ; TLS 1.3 le chiffre, mais l'interlocuteur le reçoit quand même). **Posséder le certificat public ne permet pas de se faire passer pour son propriétaire.** Le défi étant aléatoire et différent à chaque fois, une réponse enregistrée ne peut pas non plus être rejouée.

Les mêmes mécanismes servent dans de nombreux contextes :

| Contexte | Mécanisme | EKU attendu |
|---|---|---|
| Ouverture de session Windows par carte ou Windows Hello | Kerberos PKINIT auprès du contrôleur de domaine | Smart Card Logon, Client Authentication |
| VPN utilisateur | Authentification IKEv2 ou TLS au concentrateur | Client Authentication |
| Wi-Fi et réseau filaire | 802.1X, EAP-TLS auprès du serveur RADIUS | Client Authentication |
| Application web ou API | mTLS (chapitre 10) | Client Authentication |
| Microsoft 365, Entra ID | Authentification par certificat (CBA) | Client Authentication |
| Origine d'un mail | Signature S/MIME | Email Protection |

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

La valeur juridique d'une signature dépend du niveau de garantie (règlement eIDAS, chapitre 40).

Ce qu'on signe détermine le format de la signature :

| Objet signé | Format | Où on le rencontre |
|---|---|---|
| Document PDF | PAdES | Contrats, arrêtés, parapheurs électroniques |
| Document ou flux XML | XAdES | Échanges entre administrations, factures structurées |
| Fichier quelconque | CAdES (fichier `.p7s` à côté du document) | Réponses aux marchés publics, archives |
| Mail | S/MIME | Outlook, Thunderbird |

Dans les organisations, la signature des documents passe souvent par un **parapheur électronique** : le document circule de signataire en signataire, chacun signe avec sa carte ou son token, et le parapheur conserve le circuit de validation.

Une particularité des administrations françaises : le **certificat double usage**, qui sert à la fois à l'authentification et à la signature avec une même clé. C'est admis, car les deux usages exigent le même contrôle exclusif du porteur ; seule la clé de confidentialité doit rester séparée (chapitre 5).

Ce choix a tout de même un coût. S'authentifier, c'est signer une valeur envoyée par le serveur ; signer un contrat, c'est signer l'empreinte d'un document. Avec une seule clé, rien dans la carte ne distingue les deux gestes : un logiciel malveillant qui obtient une « authentification » peut obtenir une signature. Deux parades :

- des **PIN distincts**, ou un PIN redemandé à chaque signature, quand la carte le permet ;
- une clé **réservée à la signature** pour les actes les plus engageants : c'est le choix de beaucoup de prestataires qualifiés.

## Le certificat de chiffrement (ou de confidentialité)

Son rôle est de **protéger la confidentialité** des données. Les politiques de certification françaises parlent de **certificat de confidentialité**. Exemple d'un échange de mails entre Jean et Sophie :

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
    mettent en place un **archivage sécurisé des clés de chiffrement** (*Key Archival*, agent KRA, chapitre 22).
    On n'archive jamais une clé de **signature** : elle doit rester sous le seul contrôle de son titulaire.

Les usages courants du certificat de confidentialité :

| Usage | Exemple |
|---|---|
| Messagerie chiffrée | S/MIME dans Outlook |
| Chiffrement de fichiers | EFS sous Windows ; produits de chiffrement de fichiers et de conteneurs qualifiés par l'ANSSI, répandus dans l'administration |
| Partage de documents sensibles | Chiffrement pour une liste de destinataires, chacun avec son certificat |
| Applications métier | Pièces jointes chiffrées pour un service destinataire |

## Le séquestre et le recouvrement

Le **séquestre** consiste, pour l'AC, à garder une copie protégée de la clé privée de confidentialité ; le **recouvrement** consiste à la restituer, sur demande validée. Comme l'AC doit garder la clé, c'est souvent **elle** qui la génère, dans son HSM, avant de l'injecter dans la carte ou le token du porteur : le porteur ne fait pas de CSR pour ce certificat.

| Question | Réponse habituelle des politiques |
|---|---|
| Le porteur est-il informé ? | Oui, dans les CGU qu'il accepte ; le séquestre est souvent systématique |
| Combien de temps la clé est-elle gardée ? | Au moins la durée de vie du certificat, souvent bien plus (dix ans, par exemple) |
| Qui peut demander le recouvrement ? | Le porteur (nouvelle carte, ancien message à relire), son employeur par un représentant habilité (porteur absent ou parti), l'autorité judiciaire |
| Comment est-il fait ? | Par un opérateur de recouvrement habilité, après vérification de l'identité et du droit du demandeur ; l'opération est journalisée |
| Que devient l'ancienne clé au renouvellement ? | Elle est conservée à côté de la nouvelle, dans un autre emplacement de la carte, pour relire les anciens messages |

Certaines IGC délèguent le séquestre à une **autorité de séquestre déléguée** par direction, qui génère, conserve et recouvre les clés de son périmètre (annexe C).

## Pourquoi séparer signature et chiffrement ?

Les besoins sont opposés :

| | Clé de signature | Clé de chiffrement |
|---|---|---|
| En cas de perte | On en génère une nouvelle ; les anciennes signatures restent vérifiables | Les données chiffrées sont perdues sans copie de la clé |
| Copie de secours (séquestre) | **Interdite** : une copie ruinerait la non-répudiation | **Souhaitable** pour l'entreprise |
| Contrôle | Exclusif au titulaire | Partagé avec un agent de recouvrement |

D'où la bonne pratique : **deux certificats distincts**, reconnaissables à leur *Key Usage* :

| Certificat | Clé RSA | Clé sur courbe elliptique |
|---|---|---|
| Signature | Digital Signature, et Content Commitment (ex-*Non Repudiation*) pour un engagement | Identique |
| Chiffrement | Key Encipherment | Key Agreement |
