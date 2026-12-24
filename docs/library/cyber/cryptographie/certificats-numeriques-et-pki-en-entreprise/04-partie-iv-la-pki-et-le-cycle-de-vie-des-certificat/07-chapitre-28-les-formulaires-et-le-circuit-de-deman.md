---
title: Chapitre 28 — Les formulaires et le circuit de demande en entreprise
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Hors auto-enrollment, presque chaque certificat naît d'un **formulaire**. Ce document n'est pas une formalité : il constitue le **dossier d'enregistrement**, la preuve que l'identité a été vérifiée et que le porteur a accepté ses obligations. En cas de litige sur une signature ou d'enquête après un incident, c'est lui qu'on ressort.

## Les principaux formulaires

| Formulaire | Qui le remplit | Qui le valide | Ce qu'il déclenche |
|---|---|---|---|
| Demande de certificat de personne | Le porteur, son responsable ou un opérateur | AE ou AED | Délivrance du support et des certificats |
| Demande pour un externe ou un arrivant hors annuaire | Le mandataire de certification, avec le porteur | AE ou AED | Carte temporaire |
| Demande de certificat serveur | Le responsable du serveur | Équipe PKI, après contrôle du nom | Délivrance sur CSR |
| Demande de certificat de cachet | Le responsable de l'application | Représentant légal de l'entité, AE | Certificat de personne morale |
| Mandat de mandataire de certification | Le représentant légal de l'entité | AE | Enregistrement du mandataire |
| Habilitation d'opérateur | Le responsable de l'AE | Responsable de sécurité de l'IGC | Certificat opérateur, accès au CMS |
| Demande de révocation | Le porteur, le mandataire, la hiérarchie | AE | Révocation, publication dans la CRL |
| Demande de recouvrement | Le porteur, le représentant légal, une autorité judiciaire | Fonction de gestion des recouvrements | Restitution d'une clé de confidentialité |
| Convention de délégation | L'AE et la direction concernée | Comité de l'IGC | Création d'une AED |

## La demande de certificat de personne

| Rubrique | Contenu | Ce que l'AE contrôle |
|---|---|---|
| Identité du porteur | Nom, prénoms, date de naissance, matricule | Concordance avec la pièce d'identité ou le référentiel RH |
| Rattachement | Entité, direction, service | Existence de l'entité, lien du porteur avec elle |
| Coordonnées professionnelles | Adresse de messagerie, identifiant de connexion (UPN) | Concordance avec l'annuaire : ces valeurs iront dans le SAN |
| Type de demande | Première demande, renouvellement, remplacement après perte | Révocation préalable de l'ancien support si besoin |
| Familles demandées | Authentification, signature, confidentialité | Droit du porteur à chaque famille |
| Support | Carte permanente, carte temporaire, token | Disponibilité, cohérence avec le statut |
| Séquestre | Information du porteur sur le séquestre de sa clé de confidentialité | Mention présente et acceptée |
| Engagements | Acceptation des CGU, signature et date du porteur | Signature présente, date récente (souvent moins de trois mois) |
| Visa | Signature du mandataire ou du responsable | Mandataire bien enregistré, dans son périmètre |
| Pièce jointe | Copie de la pièce d'identité, si la politique l'exige | Validité, photo |

## La demande de certificat serveur

| Rubrique | Contenu | Pourquoi c'est demandé |
|---|---|---|
| Noms | FQDN principal et tous les noms du SAN | Ce sont les seuls noms que le certificat couvrira |
| Usage | Serveur web, LDAPS, RADIUS, mTLS client | Choix du modèle et de l'EKU |
| Environnement | Production, recette, développement | Choix de l'AC (interne, publique), durée |
| Exposition | Interne ou accessible depuis Internet | Un nom public exige une autorité publique ; un nom interne ne doit jamais partir chez une autorité publique (il serait publié dans les journaux CT) |
| CSR | Fichier PKCS#10 généré sur le serveur | La clé privée reste sur le serveur |
| Responsable du certificat | Nom, suppléant, équipe | Quelqu'un doit recevoir les alertes d'expiration et demander la révocation |
| Preuve de légitimité | Propriété du nom de domaine, accord du responsable de l'application | Éviter qu'un tiers obtienne un certificat pour un nom qui n'est pas le sien |
| Date de mise en service et renouvellement | Échéance, automatisation possible (ACME) | Préparer le renouvellement avant l'expiration |

![Neuf étapes entre le serveur, l’administrateur, l’autorité d’enregistrement et l’autorité de certification](../../../../assets/certificats-numeriques-et-pki-en-entreprise-demande-certificat.webp)

*La demande en neuf étapes. La clé privée naît sur le serveur et n’en sort pas : seule la CSR circule. Figure : NIST, [SP 1800-16](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1800-16.pdf), figure 2-8 (recadrée).*

## Le circuit d'une demande

```mermaid
flowchart TB
    D["Demandeur"] --> H["Visa du<br/>responsable"]
    H --> M["Mandataire ou AED<br/>contrôle l'identité"]
    M --> AE["AE<br/>valide"]
    AE --> AC["AC<br/>émet"]
    AC --> R["Remise ou<br/>installation"]
    R --> A["Archivage<br/>du dossier"]
```


Chaque étape laisse une trace : le visa, le contrôle, la validation, l'émission et la remise doivent pouvoir être reconstitués des années plus tard.

## Papier ou dématérialisé

| Mode | Fonctionnement | Points d'attention |
|---|---|---|
| Papier | Formulaire signé, paraphé, copie de la pièce d'identité | Archivage physique sécurisé ; le mandataire doit avoir été rencontré en face-à-face |
| Portail de l'IGC | Demande en ligne, préremplie depuis l'annuaire | Authentification forte du demandeur |
| Dossier signé électroniquement | Le mandataire signe le dossier avec sa propre carte | La signature remplace le paraphe ; les pièces scannées sont elles aussi signées |
| Outil de tickets (ITSM) | La demande suit un circuit d'approbation, puis l'équipe PKI émet le certificat | Le ticket doit garder le lien avec le certificat émis (numéro de série) |
| Automatisation | Auto-enrollment, MDM, ACME : aucun formulaire | Le « formulaire » est remplacé par les permissions du modèle et l'appartenance aux groupes : c'est là que se fait le contrôle |

## Combien de temps garder les dossiers

Les politiques fixent une durée de conservation des dossiers d'enregistrement, en général **au moins sept ans** après la fin de vie du certificat, pour pouvoir prouver une certification devant un juge. Certaines vont au-delà (huit ans pour les dossiers de demande et de révocation de l'IGC interne des ministères économiques et financiers, annexe C). Ces dossiers contiennent des données personnelles : leur accès est restreint et leur durée de conservation est indiquée au porteur.

## Le formulaire de révocation

| Rubrique | Contenu |
|---|---|
| Porteur | Nom et prénom tels qu'ils figurent dans le certificat |
| Demandeur | Identité et qualité (porteur, mandataire, responsable hiérarchique) |
| Certificat | Numéro de série ou numéro de la carte, pour le retrouver sans erreur |
| Motif | Perte, vol, compromission, départ, changement d'informations |
| Date et signature | Le demandeur doit être authentifié avant toute révocation |

La révocation est traitée **en urgence** : les politiques des administrations imposent couramment un délai inférieur à 24 heures entre la demande authentifiée et la publication de l'information de révocation. Plusieurs canaux coexistent : portail libre-service, face-à-face, centre d'appel, courriel ou courrier signé.

## Les erreurs fréquentes

| Erreur | Conséquence |
|---|---|
| SAN incomplet sur une demande serveur | Erreur de nom pour l'un des noms d'accès |
| Clé privée générée par un collègue et envoyée par mail | La clé a circulé : le certificat n'apporte plus de garantie |
| Demande faite au nom d'un autre « pour aller plus vite » | Usurpation d'identité, même sans intention de nuire |
| Responsable du certificat parti sans successeur | Personne ne reçoit l'alerte : le certificat expire en production |
| Wildcard demandé par confort | Une clé unique exposée sur tous les serveurs |
| Formulaire signé mais pièce d'identité expirée | Dossier non conforme, à refaire |
| Ancien support non révoqué lors d'un remplacement | Deux supports valides pour une même personne |
