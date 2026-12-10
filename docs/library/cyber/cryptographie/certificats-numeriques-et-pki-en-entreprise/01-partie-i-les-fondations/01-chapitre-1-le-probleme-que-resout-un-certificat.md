---
title: Chapitre 1 — Le problème que résout un certificat
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie I — Les fondations
  - index.md
---

## Le problème : à qui appartient cette clé publique ?

La cryptographie asymétrique (chapitre 2) permet de chiffrer pour quelqu'un ou de vérifier sa signature avec sa **clé publique**. Reste une question : comment être sûr que la clé publique reçue appartient bien à la bonne personne ou au bon serveur ?

Sans garantie, un attaquant placé entre toi et le serveur (attaque de l'homme du milieu, *Man-in-the-Middle*) peut te présenter **sa** clé publique en prétendant être l'intranet de l'entreprise. Tu chiffrerais alors tes données pour lui.

```mermaid
flowchart LR
    A["Poste de Jean"] -- "Donne-moi ta clé publique" --> M["Attaquant au milieu"]
    M -- "Voici MA clé, je suis l'intranet" --> A
    M <--> S["Vrai serveur intranet"]
```


Le certificat répond à ce problème : un tiers de confiance, l'**autorité de certification** (AC, *CA*), atteste par sa signature que « cette clé publique appartient à intranet.entreprise.fr ». L'attaquant ne peut pas fabriquer cette signature sans la clé privée de l'autorité.

## Une carte d'identité vérifiable

Un certificat numérique est, en quelque sorte, une **carte d'identité informatique dont l'authenticité peut être vérifiée cryptographiquement**. Elle peut appartenir à un utilisateur, un ordinateur, un serveur, une application ou un équipement réseau.

La comparaison avec une carte d'identité fonctionne bien :

| Carte d'identité | Certificat numérique |
|---|---|
| Nom, prénom | Sujet (*Subject*) : `CN=Jean Dupont` |
| Photo, qui lie la carte à la personne | Clé publique, qui lie le certificat à la clé privée du titulaire |
| Préfecture qui l'a délivrée | Émetteur (*Issuer*) : l'autorité de certification |
| Hologramme, tampon officiel | Signature cryptographique de l'autorité |
| Date d'expiration | Période de validité (*Not Before* / *Not After*) |
| Opposition en cas de perte ou de vol | Révocation (CRL, OCSP) |
| Usage : voyager, voter | Usages : authentification, signature, chiffrement |

La comparaison a une limite importante : une carte d'identité volée permet de se faire passer pour son titulaire si l'on ressemble à la photo. Un certificat volé ne sert à rien sans la **clé privée** correspondante (chapitre 2).

## Exemple de certificat utilisateur (fictif)

| Champ | Valeur |
|---|---|
| Titulaire | **Jean Dupont** |
| Identité | jean.dupont@entreprise.fr |
| Émetteur | Entreprise Issuing CA |
| Valide à partir du | 10/12/2026 |
| Expiration | 10/12/2027 |
| Usage | Authentification client |
| Clé publique | RSA 2048 bits |
| Signature | Signature cryptographique de l'autorité émettrice |

Ce certificat permet à un système de vérifier **à quelle identité une clé publique est associée**, **qui a certifié cette association** et **à quelles conditions** elle peut être utilisée.

## Les trois grands objectifs

- **L'authentification** : prouver son identité.
- **La signature** : prouver l'origine et l'intégrité de données.
- **Le chiffrement** : protéger la confidentialité des données.

Un certificat peut être prévu pour un ou plusieurs de ces usages. Ces objectifs recoupent la [Triade CIA](../../../notions/triade-cia.md) : le chiffrement sert la confidentialité, la signature l'intégrité, l'authentification le contrôle d'accès.
