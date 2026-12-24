---
title: 'Chapitre 24 — AE, AE déléguée, mandataire : qui vérifie l''identité ?'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

L'autorité de certification **signe** ; elle ne rencontre presque jamais les porteurs. La vérification de l'identité est confiée à une chaîne d'acteurs placés au plus près des personnes. C'est sur cette chaîne que repose toute la valeur d'un certificat : une AC parfaitement sécurisée qui signe une demande mal vérifiée produit un faux parfait.

## Pourquoi séparer l'enregistrement de la certification

- **Proximité** : les porteurs sont répartis sur des dizaines de sites ; l'AC est dans une salle sécurisée.
- **Séparation des pouvoirs** : celui qui vérifie l'identité n'est pas celui qui détient la clé de signature.
- **Responsabilité** : chaque dossier porte la signature de la personne qui a vérifié l'identité.

## Les niveaux de l'enregistrement

| Acteur | Qui c'est | Ce qu'il fait | Ce qu'il ne fait pas | Comment il est désigné |
|---|---|---|---|---|
| **AE** (autorité d'enregistrement) | Une entité (service, direction) | Vérifie l'identité, constitue et transmet la demande, archive les dossiers, remet les supports ; enregistre les mandataires ; peut déléguer | Ne signe pas les certificats | Désignée par l'AC dans la PC |
| **AED** (AE déléguée) | Une entité locale : une direction, une région, un site | Par délégation de l'AE et sur son seul périmètre : vérifie l'identité, constitue le dossier, transmet la demande, l'envoie à l'AE pour archivage | N'enregistre pas les mandataires, ne fait pas l'archivage définitif (ces tâches restent à l'AE) | Convention signée entre l'AE (ou l'AC) et l'entité |
| **MC** (mandataire de certification) | Une personne de l'entité cliente | Vérifie l'identité des futurs porteurs de **son** entité, constitue leur dossier, le signe, le dépose à l'AE ; peut demander des révocations | N'a jamais accès à la clé ni au PIN du porteur ; ne délivre rien lui-même | Mandat signé par le représentant légal de l'entité, accepté par le MC |
| **Opérateur d'AE ou d'AED** | Une personne habilitée | Utilise le logiciel de l'IGC sur le poste d'enregistrement : valide, personnalise, remet, révoque, débloque | N'agit que dans son périmètre ; ne contrôle pas ses propres actions | Habilitation écrite, certificat opérateur |
| **Personne autorisée** | Le responsable hiérarchique, les RH | Demande la révocation du certificat d'un porteur | Ne demande pas de certificat | Prévue par la PC |

Les mots varient d'une organisation à l'autre : « correspondant de certification », « guichet d'enregistrement », « bureau des cartes », « RA locale » désignent l'un ou l'autre de ces rôles. Ce qui compte, c'est la question : **qui a vérifié l'identité, et sous quelle délégation ?**

## AE déléguée ou mandataire : la différence

Les deux rôles se ressemblent, mais ne sont pas du même ordre :

| | AED | Mandataire de certification |
|---|---|---|
| Nature | Une **composante de l'IGC** | Un **représentant du client** de l'IGC |
| Lien | Délégation de l'AE, par convention | Mandat de son entité, enregistré par l'AE |
| Outils | Accès au logiciel de l'IGC, poste dédié, certificat opérateur | Généralement aucun accès direct : il dépose des dossiers (papier ou signés électroniquement) |
| Périmètre | Toutes les demandes d'une direction ou d'un site | Les porteurs de son entité, souvent les cas particuliers (externes, arrivants hors annuaire) |
| Remise du support | Oui | Non (sauf organisation particulière) |
| Exigences | Celles de l'AE : sécurité physique, rôles de confiance, journalisation | Contrôles d'identité corrects et indépendants ; signaler son départ |

Une AED est un morceau d'AE installé dans une direction ; un mandataire est un relais de confiance dans une entité cliente.

## Le mandat du mandataire

Le dossier d'enregistrement d'un mandataire contient typiquement :

- un **mandat** daté de moins de trois mois, signé par le représentant légal de l'entité, et contresigné par le mandataire pour acceptation ;
- l'**engagement** du mandataire à effectuer les contrôles correctement et de façon indépendante, et à signaler son départ ;
- une **pièce d'identité** officielle avec photo, dont l'AE garde une copie ou une trace.

L'AE rencontre le mandataire en face-à-face, ou accepte son dossier signé électroniquement s'il dispose déjà d'un certificat de signature. Une fois enregistré, il peut lui-même déposer les dossiers des porteurs de son entité.

## Un circuit complet

Cas d'un prestataire externe qui a besoin d'une carte :

```mermaid
sequenceDiagram
    participant P as Prestataire
    participant MC as Mandataire
    participant AED as AED du site
    participant AC as AC
    P->>MC: Pièce d'identité, CGU signées
    MC->>MC: Vérifie l'identité, signe la demande
    MC->>AED: Dépose le dossier
    AED->>AED: Contrôle et valide le dossier
    AED->>P: Mail avec code à usage unique
    P->>AED: Se présente avec sa pièce
    AED->>AC: Lance la personnalisation
    AC->>AED: Certificats signés
    AED->>P: Remise de la carte, choix du PIN
    AED->>AED: Archive le dossier
```


## Le face-à-face

La vérification en présence de la personne reste la règle pour les niveaux élevés (RGS \*\*, certificats qualifiés). L'opérateur contrôle :

| Contrôle | Pourquoi |
|---|---|
| Pièce d'identité officielle avec photo, en cours de validité | Établir l'identité de la personne physique |
| Ressemblance avec la photo | Écarter l'usage de la pièce d'un tiers |
| Cohérence avec la demande (nom, prénoms, entité) | Éviter l'erreur d'homonyme et la demande frauduleuse |
| Code à usage unique reçu par le porteur | Prouver que c'est bien la personne qui a reçu la convocation |
| Lecture des CGU | Le porteur s'engage en connaissance de cause |

L'opérateur conserve le numéro de la pièce ou une copie signée, selon la politique. Il existe désormais des **prestataires de vérification d'identité à distance** (PVID), certifiés par l'ANSSI selon un référentiel publié en 2021, qui remplacent le face-à-face par une vidéo contrôlée ; ils servent surtout aux prestataires de certification grand public.

Un contrôle à distance se trompe autrement qu'un guichet. Il faut résister au **visage généré ou échangé en temps réel**, à la vidéo injectée à la place de la caméra et à la fausse pièce présentée à l'écran. D'où les défis imprévisibles demandés à la personne et la vérification finale par un opérateur humain.

## Et dans AD CS ?

AD CS n'a pas d'autorité d'enregistrement au sens d'une IGC administrative, mais les mêmes fonctions existent sous d'autres formes :

| Fonction | Équivalent AD CS |
|---|---|
| Vérification de l'identité | L'authentification Kerberos du demandeur : le domaine « connaît » déjà l'utilisateur |
| Validation par une personne | Option du modèle « approbation du gestionnaire de certificats » : la demande reste en attente |
| Signature du dossier par un tiers habilité | Option « nombre de signatures autorisées » : la demande doit être signée par un agent d'inscription |
| Bureau d'enrôlement des cartes | Poste d'agent d'inscription (*Enroll On Behalf Of*) |
| Autorité d'enregistrement pour les équipements | NDES, qui reçoit les demandes SCEP et les relaie à l'AC avec ses propres certificats d'autorité d'enregistrement |

Le danger propre à AD CS est que la « vérification d'identité » se résume souvent aux **permissions du modèle** : si un modèle laisse le demandeur fournir le nom de son choix sans approbation, il n'y a plus d'enregistrement du tout (ESC1, chapitre 36).
