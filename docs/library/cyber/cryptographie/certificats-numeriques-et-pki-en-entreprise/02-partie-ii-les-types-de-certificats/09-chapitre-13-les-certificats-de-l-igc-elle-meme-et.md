---
title: Chapitre 13 — Les certificats de l'IGC elle-même et les certificats d'opérateur
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

Une infrastructure de gestion de clés utilise, pour fonctionner, ses propres certificats : ceux des autorités, ceux des services qui publient la révocation, et ceux des **personnes** qui l'administrent. Ces derniers sont les plus sensibles de toute l'organisation, parce qu'ils permettent de fabriquer des identités.

## Les certificats d'autorité

| Certificat | Signé par | Particularités |
|---|---|---|
| **AC racine** | Elle-même (autosigné) | KU *Certificate Signing* et *CRL Signing*, `CA: TRUE` ; durée de 10 à 20 ans |
| **AC intermédiaire de politique** | La racine | Ne délivre que des certificats d'AC |
| **AC émettrice** | La racine ou une intermédiaire | `CA: TRUE`, souvent `pathLen: 0` (elle ne peut pas créer d'autre AC) |
| **AC spécialisée par usage** | La racine | Une AC par famille : une pour l'authentification et la signature, une pour la confidentialité, une pour les serveurs. On peut ainsi révoquer ou faire évoluer une famille sans toucher aux autres |
| **Certificat croisé** | Une AC d'une autre hiérarchie | Relie deux PKI (fusion d'entreprises, renouvellement de racine) : un poste qui ne connaît que l'ancienne racine fait confiance à la nouvelle |

## Les certificats des services de l'IGC

| Certificat | Rôle | À savoir |
|---|---|---|
| **Répondeur OCSP** | Signe les réponses de statut (EKU *OCSP Signing*) | Durée courte ; porte souvent l'extension *ocsp-nocheck*, qui dispense le client de vérifier sa propre révocation |
| **Autorité d'horodatage** | Signe les jetons d'horodatage | Chapitre 11 |
| **Portails de l'IGC** | Certificat TLS du portail des opérateurs et du portail libre-service des porteurs | Souvent délivré par une autorité publique, pour être reconnu par tous les navigateurs |
| **Chiffrement des clés séquestrées** | Protège la base où sont conservées les clés de confidentialité | Sa perte rendrait le séquestre inutilisable |
| **Agent de récupération (KRA)** | Déchiffre les clés archivées dans AD CS | Chapitre 22 |

## Les certificats d'opérateur

Un **certificat opérateur** est délivré à une **personne** qui tient un rôle de confiance dans l'IGC : opérateur d'autorité d'enregistrement, opérateur de recouvrement, administrateur de l'AC, contrôleur. Il sert à deux choses :

- **s'authentifier** sur le portail ou le logiciel de gestion de l'IGC, en général par mTLS avec une carte à puce ;
- **signer** les opérations sensibles (valider une demande, déclencher une révocation), qui sont ainsi rattachées à une personne identifiée dans les journaux.

| Certificat | Titulaire | Ce qu'il permet | Ce qu'un attaquant en ferait |
|---|---|---|---|
| Opérateur d'AE ou d'AED | Agent habilité de l'autorité d'enregistrement | Valider des demandes, personnaliser des cartes, révoquer, débloquer | Délivrer une carte au nom de n'importe qui |
| Agent d'inscription (*Enrollment Agent*) | Opérateur du bureau d'enrôlement (AD CS) | Demander un certificat **au nom d'un autre** utilisateur (EKU *Certificate Request Agent*) | Obtenir un certificat d'administrateur (abus ESC3, chapitre 36) |
| Opérateur de recouvrement, KRA | Agent habilité au recouvrement | Récupérer les clés de chiffrement séquestrées | Lire les données chiffrées de tous les porteurs |
| Administrateur de l'AC | Ingénieur de l'IGC | Configurer l'AC, publier des modèles | Rendre un modèle vulnérable (ESC4, ESC7) |
| Porteur de secret | Membre du quorum de l'AC | Activer la clé de l'AC dans le HSM, avec d'autres porteurs | Seul, rien : il faut le quorum (M parmi N) |

Ces certificats obéissent à des règles plus strictes que ceux des porteurs ordinaires :

- délivrance après une **habilitation écrite**, qui désigne nommément la personne et son rôle ;
- clé toujours sur **carte à puce** ou token, jamais logicielle ;
- révocation dès le changement de fonction ou le départ, décidée par l'AE ou l'AC ;
- revue régulière de la liste des opérateurs habilités ;
- journalisation de chaque opération, analysée par un contrôleur distinct.

Il ne faut pas confondre l'**opérateur** (une personne qui tient un rôle) et l'**opérateur technique** ou **opérateur de service de certification** (OSC) : l'entreprise prestataire qui héberge et exploite la plateforme de l'IGC pour le compte de l'AC.

## Les rôles d'AD CS

AD CS distingue lui aussi des rôles, qui correspondent à des permissions sur l'autorité :

| Rôle AD CS | Ce qu'il fait |
|---|---|
| Administrateur de l'AC (*CA Administrator*) | Configure l'autorité, gère les rôles et les modèles publiés |
| Gestionnaire de certificats (*Certificate Manager*) | Approuve, refuse, révoque les demandes : c'est la fonction d'autorité d'enregistrement |
| Auditeur | Configure et consulte l'audit de l'AC |
| Opérateur de sauvegarde | Sauvegarde et restaure l'AC et sa clé |
| Agent d'inscription | Demande des certificats au nom d'autres utilisateurs, depuis un poste d'enrôlement |

AD CS peut **imposer la séparation** de ces rôles : une même personne ne peut alors plus cumuler administration, gestion des certificats et audit.

## Le certificat autosigné

Un certificat **autosigné** est signé avec sa propre clé privée : le sujet et l'émetteur sont identiques. Une AC racine est toujours autosignée, mais elle est digne de confiance parce qu'elle a été **explicitement installée** dans le magasin des autorités racines.

Un serveur web autosigné, en revanche, ne prouve rien : n'importe qui peut fabriquer un certificat autosigné au nom de `intranet.entreprise.fr`. Habituer les utilisateurs à cliquer sur « Continuer malgré l'avertissement » les prépare à accepter le certificat d'un attaquant. Pour les besoins internes, on délivre plutôt un certificat par la PKI de l'entreprise.
