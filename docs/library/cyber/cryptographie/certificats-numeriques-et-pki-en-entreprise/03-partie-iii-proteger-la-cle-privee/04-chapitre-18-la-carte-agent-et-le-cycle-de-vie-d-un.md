---
title: Chapitre 18 — La carte agent et le cycle de vie d'une carte à puce
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

Dans les grandes organisations, et surtout dans l'administration, les certificats de personne sont portés par une **carte agent** : un badge unique qui sert à la fois à entrer dans les bâtiments et à s'authentifier sur le système d'information.

## Une carte, plusieurs fonctions

| Fonction | Technologie habituelle | Lien avec la PKI |
|---|---|---|
| Identification visuelle | Photo, nom, logo imprimés | Aucun |
| Accès aux bâtiments | Puce **sans contact** et lecteurs de portique | Aucun : système de contrôle d'accès physique distinct |
| Restauration, pointage, impression | Puce sans contact | Aucun |
| Ouverture de session, VPN, applications | Puce **à contact**, applet cryptographique | Certificat d'authentification |
| Signature de documents et de mails | Puce à contact | Certificat de signature (ou double usage) |
| Lecture de mails chiffrés | Puce à contact | Certificat de confidentialité |

Les fonctions physiques et cryptographiques cohabitent sur le même plastique, mais restent **cloisonnées** : le lecteur du portique ne lit pas les certificats, et le poste de travail ne lit pas le badge d'accès.

Quelques exemples publics dans l'administration française :

| Carte | Organisation | Ce qu'en disent les documents publics |
|---|---|---|
| Carte agent | Ministère de l'Intérieur | Clés et certificats dans la puce à contact ; durée de vie estimée de la carte de 6 ans, certificats de 3 ans |
| Carte agent et carte temporaire | Ministère de la Justice | Une carte temporaire dépanne un agent qui a perdu la sienne |
| Carte Rossignol | Ministères économiques et financiers | Carte agent et carte temporaire, certificats qualifiés RGS et eIDAS (annexe C) |
| CPS et e-CPS | Professionnels de santé | Carte de professionnel de santé et sa déclinaison sur smartphone |

## Carte permanente et carte temporaire

| | Carte permanente | Carte temporaire |
|---|---|---|
| Destinataire | Agent connu du référentiel RH | Nouvel arrivant, prestataire, agent qui a oublié ou perdu sa carte |
| Personnalisation graphique | Oui (photo, nom) | Non, ou visuel générique |
| Enregistrement | À partir du référentiel RH | Dossier constitué par un mandataire de certification |
| Durée | Plusieurs années, certificats renouvelés | Courte ; la carte est réinitialisée et réutilisée |
| Fin de vie | Destruction | Remise à zéro (*zéroïsation*), retour en stock |

## Le système de gestion des cartes (CMS)

Une carte ne se gère pas à la main. Un **CMS** (*Card Management System*) pilote tout son cycle de vie et dialogue avec les autres briques :

```mermaid
flowchart TB
    RH["Référentiel RH<br/>annuaire"] --> CMS["CMS<br/>gestion des cartes"]
    P["Portail<br/>libre-service"] --> CMS
    O["Poste opérateur<br/>de l'AE"] --> CMS
    CMS --> AC["Autorité de<br/>certification"]
    CMS --> SQ["Séquestre<br/>des clés"]
```


| Fonction du CMS | Détail |
|---|---|
| Synchronisation | Lit chaque jour le référentiel RH : nouveaux arrivants, départs, changements de nom |
| Gestion du stock | Numéros de série des cartes vierges, affectation d'une carte à un porteur |
| Personnalisation | Génère ou fait générer les clés, obtient les certificats de l'AC, les inscrit dans la carte |
| Secrets de la carte | Détient la clé d'administration de chaque carte, qui permet de la débloquer |
| Libre-service | Renouvellement, déblocage du PIN, signalement de perte par le porteur |
| Révocation | Transmet les révocations à l'AC |
| Journal | Enregistre chaque opération et l'opérateur qui l'a faite |

Exemples de produits : MyID (Intercede), vSEC:CMS (Versasec), ou les briques fournies par les opérateurs d'IGC. Microsoft a longtemps proposé MIM CM, module de *Microsoft Identity Manager 2016*, un produit qui n'évolue plus et dont le support s'arrête en janvier 2029.[^mim]

## Le cycle de vie d'une carte

```mermaid
flowchart TB
    S["Stock<br/>cartes vierges"] --> A["Affectation<br/>à un porteur"]
    A --> G["Personnalisation<br/>graphique"]
    G --> E["Personnalisation<br/>électrique"]
    E --> R["Remise<br/>en face-à-face"]
    R --> U["Utilisation"]
    U --> B["Blocage<br/>et déblocage"]
    B --> U
    U --> N["Renouvellement"]
    N --> U
    U --> F["Fin de vie<br/>révocation"]
    F --> Z["Zéroïsation<br/>ou destruction"]
```


| Étape | Ce qui se passe | Qui agit |
|---|---|---|
| Stock | Cartes vierges comptées et rangées sous clé, numéros de série inventoriés | Gestionnaire du stock |
| Affectation | Le CMS associe un numéro de carte à une demande validée | AE, CMS |
| Personnalisation graphique | Impression de la photo et du nom | Bureau de personnalisation |
| Personnalisation électrique | Génération des clés, inscription des certificats, initialisation des codes | Opérateur d'AE, en présence du porteur |
| Remise | Vérification de l'identité, choix du PIN, acceptation des CGU | Opérateur d'AE et porteur |
| Utilisation | Authentification, signature, déchiffrement | Porteur |
| Blocage et déblocage | Trop d'erreurs de PIN bloquent la carte ; déblocage par le CMS après authentification du porteur | Porteur, opérateur habilité |
| Renouvellement | Nouvelles clés et nouveaux certificats avant expiration, sur la même carte ou une nouvelle | Porteur (libre-service) ou opérateur |
| Fin de vie | Révocation des certificats (départ, perte, carte abîmée) | Porteur, hiérarchie, AE |
| Zéroïsation ou destruction | Carte temporaire effacée par le CMS pour réemploi ; carte nominative détruite (broyeuse, ciseaux à travers la puce) | Opérateur d'AE ou porteur |

## Clés générées dans la carte ou injectées

Toutes les clés d'une même carte ne naissent pas au même endroit :

| Clé | Lieu de génération | Pourquoi |
|---|---|---|
| Authentification | Dans la carte | La clé ne doit jamais exister ailleurs |
| Signature | Dans la carte | Exigence de contrôle exclusif par le porteur (QSCD) |
| Confidentialité | Dans le HSM de l'AC, puis injectée dans la carte par un canal chiffré | L'AC doit en garder une copie (séquestre) |

Une carte réserve souvent **plusieurs emplacements** aux clés de confidentialité : au renouvellement, la nouvelle clé s'ajoute sans effacer l'ancienne, pour que le porteur continue à lire les messages chiffrés pour son ancien certificat.

## PIN, PUK et déblocage

| Code | Qui le connaît | Rôle |
|---|---|---|
| **PIN** | Le porteur seul, qui le choisit à la remise | Autoriser l'usage des clés |
| **PUK** ou clé d'administration | Le CMS, différente pour chaque carte | Débloquer la carte et réinitialiser le PIN |
| Code à usage unique (OTP) | Le porteur, reçu par mail avant la remise | Prouver son identité au guichet et accepter les CGU |

L'opérateur ne connaît **jamais** le PIN du porteur. Pour débloquer une carte, le CMS authentifie le porteur (code à usage unique, défi-réponse lu au téléphone) puis utilise la clé d'administration de la carte. Un déblocage accordé sur simple appel, sans vérification, revient à laisser un tiers choisir le PIN de la carte volée de quelqu'un d'autre.

## Perte, vol, oubli : que faire ?

| Situation | Action immédiate | Suite |
|---|---|---|
| Carte perdue ou volée | Révocation des certificats (*Key Compromise*), désactivation du badge d'accès | Nouvelle carte ; recouvrement des clés de confidentialité dans la nouvelle carte |
| Carte oubliée chez soi | Carte temporaire pour la journée | Les certificats de la carte permanente restent valides |
| PIN oublié | Déblocage par le CMS après authentification | Nouveau PIN choisi par le porteur |
| Carte abîmée | Révocation, nouvelle carte | Destruction de l'ancienne |
| Départ de l'agent | Révocation, restitution de la carte | Destruction ; séquestre conservé pour d'éventuels besoins de lecture |

[^mim]: Microsoft, [Cycle de vie de Microsoft Identity Manager 2016](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-identity-manager-2016).
