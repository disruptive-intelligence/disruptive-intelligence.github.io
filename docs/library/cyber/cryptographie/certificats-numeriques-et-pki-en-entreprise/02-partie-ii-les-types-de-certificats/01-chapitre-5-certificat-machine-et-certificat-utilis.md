---
title: Chapitre 5 — Certificat machine et certificat utilisateur
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

## Le certificat poste ou machine

Également appelé *Computer Certificate*, *Machine Certificate* ou *Device Certificate*. Il représente l'identité d'un **équipement**, et non celle de la personne qui l'utilise.

Exemple :

- Nom du poste : `PC-ENTREPRISE-0042`
- Domaine : `entreprise.local`
- Identité AD : `PC-ENTREPRISE-0042$` (le `$` final désigne un compte ordinateur)
- SAN : `DNS=PC-ENTREPRISE-0042.entreprise.local`
- Usage : authentification de la machine.

Il permet notamment :

- de connecter un ordinateur au réseau d'entreprise (802.1X filaire) ;
- de monter un VPN machine (*Always On VPN* « device tunnel », par exemple) ;
- de s'authentifier sur un réseau Wi-Fi sécurisé (WPA2/WPA3-Entreprise en EAP-TLS) ;
- de permettre des échanges authentifiés entre équipements (IPsec, mTLS).

Il est utilisable **avant même qu'un utilisateur ouvre sa session Windows**. C'est ce qui permet au poste de joindre le contrôleur de domaine, d'appliquer les GPO ou de se mettre à jour alors que personne n'est connecté.

## Le certificat utilisateur

Également appelé *User Certificate*. Il représente une **personne** ou un compte utilisateur, par exemple `jean.dupont@entreprise.fr`.

Il peut servir à ouvrir une session Windows, accéder à un VPN, s'authentifier sur une application métier, signer des documents ou chiffrer des mails, selon les usages prévus par le certificat.

```mermaid
flowchart LR
    M["Certificat machine<br/>« Je suis le PC 0042 »"] --> R{"Réseau d'entreprise<br/>vérifie les deux identités"}
    U["Certificat utilisateur<br/>« Je suis Jean Dupont »"] --> R
```


| Caractéristique | Certificat machine | Certificat utilisateur |
|---|---|---|
| Identifie | Un équipement | Une personne ou un compte |
| Lié à | L'ordinateur | L'utilisateur |
| Disponible avant ouverture de session | Généralement oui | Généralement non, sauf mécanisme de connexion dédié |
| Magasin Windows habituel | Local Machine (`certlm.msc`) | Current User (`certmgr.msc`) |
| Qui peut utiliser la clé privée | Le système (SYSTEM) et les comptes autorisés | L'utilisateur connecté |
| Wi-Fi d'entreprise | Oui | Oui |
| VPN | Oui (tunnel machine) | Oui (tunnel utilisateur) |
| Ouverture de session personnelle | Non, à lui seul | Oui, si prévu |
| Signature de documents personnels | Non destiné à cet usage | Oui, si prévu |
| Modèle AD CS par défaut | `Computer` / `Workstation Authentication` | `User` |

Un même ordinateur peut contenir plusieurs certificats machine et plusieurs certificats utilisateur. Un utilisateur peut aussi disposer de certificats différents sur chacun de ses postes.

!!! note "Authentifier la machine **et** l'utilisateur"
    Les architectures [Zero Trust](../../../notions/zero-trust.md) combinent souvent les deux : le réseau vérifie que **le poste** est un poste géré de
    l'entreprise (certificat machine), puis que **la personne** est autorisée (certificat ou jeton utilisateur). Un
    identifiant utilisateur volé ne suffit plus si l'attaquant n'a pas un poste de l'entreprise.
