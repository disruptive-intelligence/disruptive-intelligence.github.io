---
title: Chapitre 7 — Les certificats de personne
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

Le titulaire est une **personne physique**. C'est la famille la plus nombreuse dans une organisation : chaque collaborateur peut en détenir deux ou trois, sur son poste, sa carte ou son téléphone.

## Les populations de porteurs

Toutes les personnes ne s'enregistrent pas de la même façon. La différence tient surtout à la **source de l'identité** : un référentiel fiable (annuaire RH) ou un dossier constitué à la main.

| Porteur | Source de l'identité | Particularités | Support habituel |
|---|---|---|---|
| Agent ou salarié permanent | Référentiel RH, annuaire synchronisé | Demande simple, souvent en libre-service ; certificat lié au compte AD | Carte agent, TPM |
| Nouvel arrivant absent de l'annuaire | Dossier d'enregistrement | Pièce d'identité et validation par un mandataire de certification | Carte temporaire |
| Prestataire, intérimaire, stagiaire | Dossier déposé par un mandataire | Durée limitée à la mission ; révocation au départ | Carte temporaire, token |
| Administrateur (compte à privilèges) | Compte d'administration distinct | Certificat **séparé** de celui du compte bureautique, sur une carte ou un token dédiés | Carte ou token administrateur |
| Agent nomade, multiposte | Référentiel RH | Clé transportable d'un poste à l'autre | Carte à puce, token USB |
| Usager externe (client, fournisseur, citoyen) | Prestataire de certification public | Certificat acheté par l'usager, pas délivré par la PKI interne | Token USB d'un prestataire qualifié |

## Ce que contient un certificat de personne

Exemple fictif d'un certificat d'agent :

| Champ | Exemple | Rôle |
|---|---|---|
| *Subject* C | `FR` | Pays |
| *Subject* O | `ENTREPRISE EXEMPLE` | Organisation de rattachement |
| *Subject* OU | `0002 123456789` | Identifiant de l'organisation (SIREN précédé de 0002, convention française) |
| *Subject* organizationIdentifier | `NTRFR-123456789` | Identifiant légal de l'organisation au format eIDAS |
| *Subject* CN | `Jean DUPONT` | Nom du porteur |
| *Subject* GN / SN | `Jean` / `DUPONT` | Prénom et nom séparés |
| *Subject* serialNumber | `A1B2C3` | Valeur unique qui distingue les homonymes |
| *SAN* otherName UPN | `jean.dupont@entreprise.fr` | Lien avec le compte Active Directory (ouverture de session) |
| *SAN* rfc822Name | `jean.dupont@entreprise.fr` | Adresse de messagerie (S/MIME) |
| *Certificate Policies* | `1.2.250.1.xxx…` | OID de la politique de certification de la famille |

Deux points méritent attention :

- **Les homonymes.** Deux « Jean DUPONT » ne peuvent pas avoir le même DN dans une même AC. Un attribut supplémentaire (numéro unique, rang d'homonymie) garantit l'unicité.
- **Les pseudonymes.** Le règlement eIDAS les autorise, mais la plupart des politiques d'administration les interdisent : le nom doit être celui de la pièce d'identité ou du référentiel RH.

## Certificat nominatif, de fonction, de service

| Type | Ce qu'il désigne | Exemple | À retenir |
|---|---|---|---|
| **Nominatif** | Une personne, par son nom | `CN=Jean DUPONT` | Le cas général |
| **De fonction** | Une personne **dans** une fonction | Le directeur des achats, qui signe des bons de commande | Révoqué dès que la personne quitte la fonction |
| **De service ou de boîte partagée** | Un service, pas une personne | Le mail du support, une boîte fonctionnelle | Ce n'est plus un certificat de personne : on utilise un **cachet** (chapitre 11) ou un certificat d'application |

Une clé privée de personne ne se **partage jamais**, même entre collègues d'un même service : la signature ou l'authentification perdrait toute valeur de preuve.

## Le certificat et le compte de l'utilisateur

Le certificat de personne vit au rythme du compte et de la carrière de son titulaire :

| Événement | Conséquence sur les certificats |
|---|---|
| Arrivée | Enregistrement, délivrance après vérification de l'identité |
| Changement de nom | Nouveau certificat ; l'ancien est révoqué (*Superseded* ou *Affiliation Changed*) |
| Mutation vers une autre direction | Nouveau certificat si l'organisation (O, OU) figure dans le sujet |
| Perte ou vol du support | Révocation immédiate (*Key Compromise*), nouveau support |
| Départ | Révocation de tous les certificats ; recouvrement des clés de chiffrement si des données doivent être relues |

Pour l'ouverture de session Windows, le contrôleur de domaine associe le certificat au compte par l'UPN du SAN et, depuis le durcissement de 2022, par l'extension SID ou un mapping explicite (chapitre 36).

## Le certificat d'administrateur

Les comptes à privilèges reçoivent un certificat **distinct**, lié au compte d'administration et non au compte bureautique :

- support dédié (carte ou token d'administration), jamais une clé logicielle ;
- ouverture de session par carte imposée sur les comptes sensibles (option *La carte à puce est nécessaire pour l'ouverture de session interactive* du compte AD) ;
- aucune messagerie ni navigation avec ce certificat ;
- durée courte et révocation dès la fin de la mission.

Le cours [Active Directory](../../../../it/active-directory/active-directory/index.md) détaille le modèle de cloisonnement des comptes d'administration.

## Personne physique ou personne morale ?

| | Personne physique | Personne morale |
|---|---|---|
| Titulaire | Un individu | Une organisation (entreprise, administration) |
| Opération de « signature » | **Signature** électronique | **Cachet** électronique |
| Ce qui est attesté | Le consentement d'une personne | L'origine et l'intégrité de données émises par l'organisation |
| Activation de la clé | PIN saisi par la personne à chaque usage | Souvent automatique, par un serveur et un HSM |
| Politique eIDAS qualifiée | QCP-n, QCP-n-qscd | QCP-l, QCP-l-qscd |

Une facture signée par un serveur la nuit, sans intervention humaine, ne peut pas porter la signature d'une personne : c'est le rôle du cachet.
