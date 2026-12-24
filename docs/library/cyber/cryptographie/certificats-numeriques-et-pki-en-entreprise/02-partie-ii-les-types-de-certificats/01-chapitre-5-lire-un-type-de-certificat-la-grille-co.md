---
title: 'Chapitre 5 — Lire un type de certificat : la grille complète'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

En entreprise comme dans l'administration, on parle rarement de « certificat » tout court. On entend « certificat agent », « certificat machine », « certificat de cachet », « certificat RGS deux étoiles sur carte », « certificat Sectigo »… Chaque appellation met en avant **un seul critère** parmi plusieurs. Ce chapitre donne la grille complète ; les chapitres suivants détaillent chaque famille.

## Les sept critères d'un certificat

| Critère | Question | Valeurs possibles | Où le lire |
|---|---|---|---|
| **Titulaire** | Qui est identifié ? | Personne physique (agent, salarié, prestataire), personne morale (organisation), équipement (poste, serveur, routeur, téléphone, objet), service ou application, autorité (AC, répondeur OCSP, horodatage) | *Subject*, *SAN* |
| **Usage** | À quoi sert la clé ? | Authentification, signature, confidentialité (chiffrement), cachet, signature de code, horodatage, signature de certificats | *Key Usage*, *EKU* |
| **Support** | Où vit la clé privée ? | Logiciel, TPM, carte à puce, token USB, élément sécurisé d'un téléphone, HSM | Fournisseur (CSP/KSP), politique de l'AC |
| **Niveau de garantie** | Quel degré de confiance l'AC engage-t-elle ? | Interne sans qualification, RGS une, deux ou trois étoiles, eIDAS non qualifié ou qualifié | *Certificate Policies* (OID), *QcStatements* |
| **Émetteur** | Qui l'a délivré ? | PKI interne (AD CS), IGC ministérielle, autorité publique (Sectigo, DigiCert, Let's Encrypt…), prestataire qualifié | *Issuer*, chemin de certification |
| **Mode de délivrance** | Comment l'obtient-on ? | Auto-enrollment, MDM, ACME, demande avec face-à-face, dossier déposé par un mandataire | Procédures de l'autorité d'enregistrement |
| **Durée** | Combien de temps est-il valable ? | Quelques semaines (TLS public automatisé), 1 à 3 ans (personnes, équipements), 10 à 20 ans (autorités) | *Validity* |

Exemple de lecture : « un certificat d'authentification et de signature RGS ** sur carte agent, délivré par l'AC ministérielle après un face-à-face » se décompose ainsi :

| Critère | Valeur |
|---|---|
| Titulaire | Une personne physique, agent du ministère |
| Usage | Authentification et signature, avec la **même** clé (certificat « double usage ») |
| Support | Carte à puce qualifiée |
| Niveau de garantie | RGS deux étoiles |
| Émetteur | L'IGC du ministère |
| Mode de délivrance | Vérification d'identité en face-à-face par l'autorité d'enregistrement |

## Le vocabulaire des politiques de certification

| Terme | Signification |
|---|---|
| **Bi-clé** | La paire clé publique / clé privée (terme courant dans les documents français) |
| **Porteur** | La personne (ou l'équipement) identifiée dans le certificat et qui détient la clé privée |
| **Utilisateur de certificat** | Celui qui **se fie** au certificat : le serveur qui vérifie une authentification, le destinataire d'un document signé, l'expéditeur qui chiffre pour le porteur |
| **Famille de certificats** | Ensemble de certificats délivrés selon les mêmes règles (même usage, même niveau, même population) |
| **Profil de certificat** | Gabarit technique d'une famille : champs du sujet, extensions, durée, algorithmes. Équivalent du *modèle* AD CS |
| **Politique de certification (PC)** | Document public qui décrit les règles de la famille ; il est identifié par un **OID**, recopié dans l'extension *Certificate Policies* de chaque certificat |
| **Déclaration des pratiques de certification (DPC)** | Comment l'AC applique concrètement la PC ; souvent en partie confidentielle |
| **Conditions générales d'utilisation (CGU)** | Engagements du porteur, qu'il accepte à la remise du certificat |
| **Certificat de test** | Certificat émis sur la chaîne de production pour des essais, reconnaissable à son nom (par exemple « TEST » dans le CN) ; il n'a aucune valeur pour un usage réel |

## Un certificat par usage, ou plusieurs usages par certificat ?

Une même personne reçoit souvent **plusieurs** certificats, un par grande famille d'usages. Trois organisations se rencontrent :

| Organisation | Bi-clés | Exemple |
|---|---|---|
| Un certificat par usage | Trois : authentification, signature, confidentialité | Standard PIV (emplacements 9A authentification, 9C signature, 9D gestion de clés), plusieurs cartes agents ministérielles |
| Double usage + confidentialité | Deux : authentification-signature d'un côté, confidentialité de l'autre | Carte agent des ministères économiques et financiers (annexe C) |
| Un seul certificat multi-usages | Une | PKI interne simple ; à éviter dès qu'il y a du chiffrement |

La règle qui ne souffre aucune exception : la **clé de confidentialité est toujours séparée**, parce qu'elle est séquestrée par l'organisation alors que les clés d'authentification et de signature restent sous le seul contrôle du porteur (chapitre 8).

## Les niveaux de garantie : RGS et eIDAS

Deux référentiels fixent, en France, le niveau de confiance d'un certificat.

**Le RGS** (*Référentiel général de sécurité*, publié par l'ANSSI, version 2.0 de 2014, toujours en vigueur) s'impose aux **autorités administratives** (administrations de l'État, collectivités, établissements publics) pour leurs échanges électroniques. Ses « politiques de certification types » (PC Types) couvrent deux grandes catégories :

| PC Type | Familles couvertes |
|---|---|
| Certificats électroniques de **personne** | Authentification, signature, confidentialité, authentification et signature |
| Certificats électroniques de **services applicatifs** | Authentification serveur, authentification client d'un service, cachet |

Chaque famille existe à trois niveaux, notés en étoiles. Tableau simplifié (le détail figure dans les PC Types de l'ANSSI) :

| Niveau | Support de la clé privée | Vérification de l'identité | Usage typique |
|---|---|---|---|
| **RGS \*** | Logiciel accepté | Sur dossier, sans face-à-face obligatoire | Chiffrement courant, authentification simple |
| **RGS \*\*** | Dispositif matériel qualifié (carte à puce, token) | Face-à-face | Authentification forte et signature des agents |
| **RGS \*\*\*** | Dispositif matériel qualifié au niveau renforcé | Face-à-face et exigences renforcées | Usages les plus sensibles |

**Le règlement eIDAS** (européen) distingue les certificats **qualifiés** et non qualifiés. Les normes ETSI EN 319 411-1 et 319 411-2 traduisent ces niveaux en politiques, identifiées par des OID qu'on retrouve dans les certificats :

| Politique ETSI | Signification | OID |
|---|---|---|
| LCP | Certificat non qualifié, niveau de base | 0.4.0.2042.1.3 |
| NCP | Certificat non qualifié, niveau normalisé (identité vérifiée comme pour un qualifié) | 0.4.0.2042.1.1 |
| NCP+ | NCP avec clé sur dispositif sécurisé | 0.4.0.2042.1.2 |
| QCP-n | Certificat qualifié de **personne physique** | 0.4.0.194112.1.0 |
| QCP-l | Certificat qualifié de **personne morale** (cachet) | 0.4.0.194112.1.1 |
| QCP-n-qscd | Certificat qualifié de personne physique dont la clé est sur un **QSCD** : il permet la **signature qualifiée** | 0.4.0.194112.1.2 |
| QCP-l-qscd | Cachet qualifié sur QSCD | 0.4.0.194112.1.3 |
| QCP-w | Certificat qualifié d'authentification de site web (QWAC) | 0.4.0.194112.1.4 |

Un certificat qualifié porte aussi une extension **QcStatements**, avec des déclarations normalisées :

| Déclaration | Sens |
|---|---|
| QcCompliance | Le certificat est qualifié au sens d'eIDAS |
| QcSSCD | La clé privée est dans un dispositif qualifié (QSCD) |
| QcType | Type : signature (*esign*), cachet (*eseal*) ou site web (*web*) |
| QcPDS | Adresse de la déclaration d'information publique de l'AC (*PKI Disclosure Statement*) |

Les deux référentiels se cumulent : une administration peut faire qualifier la même famille au titre du RGS **et** d'eIDAS. C'est le cas des certificats de la carte agent des ministères économiques et financiers, qualifiés RGS \*\* et QCP-n-qscd (annexe C).

!!! tip "Le réflexe"
    Devant un certificat inconnu, ouvrir l'onglet *Détails* et lire, dans cet ordre : *Subject* et *SAN* (titulaire),
    *Key Usage* et *EKU* (usages), *Certificate Policies* (niveau et famille, par l'OID), *Issuer* (émetteur).
    La politique de certification correspondant à l'OID dit tout le reste : support, vérification d'identité, durée.
