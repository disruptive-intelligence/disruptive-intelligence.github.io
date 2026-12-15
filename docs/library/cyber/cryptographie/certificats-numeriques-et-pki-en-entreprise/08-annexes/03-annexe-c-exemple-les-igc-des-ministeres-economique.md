---
title: 'Annexe C — Exemple : les IGC des ministères économiques et financiers'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Annexes
  - index.md
---

Cette annexe applique le cours à un cas réel, à partir des **documents publics** que les ministères économiques et financiers (MEF) publient sur leur site d'IGC : politiques de certification, déclaration des pratiques, conditions générales d'utilisation. Les éléments cités proviennent principalement de la politique de certification des AC personnes qualifiées (version 1.7 du 13 juin 2026), de sa déclaration des pratiques, et de la politique de l'AC de confidentialité du Secrétariat général.

## Deux ensembles d'IGC

Le site des IGC des MEF présente deux services distincts :

| Service | Contenu | Usage |
|---|---|---|
| **Service d'émission de certificats qualifiés des MEF** | Une AC racine qualifiée et deux AC émettrices, l'une pour l'authentification et la signature, l'autre pour la confidentialité | Certificats des agents et prestataires, portés par la carte **Rossignol** |
| **IGC interne du Secrétariat général** | Plusieurs familles d'AC : agents, prestataires, serveurs, services, technique, confidentialité | Certificats internes au Secrétariat général : postes, serveurs, services, chiffrement |

## Le service qualifié : la hiérarchie

```mermaid
flowchart TB
    R["AC RACINE MEF<br/>QUALIFIEE"]
    AS["AC AUTHENTIFICATION<br/>ET SIGNATURE"]
    C["AC CONFIDENTIALITE"]
    R --> AS
    R --> C
    AS --> P1["Certificat double usage<br/>de l'agent"]
    C --> P2["Certificat de<br/>confidentialité"]
```


| AC | Rôle | Qualification des certificats émis | Clé |
|---|---|---|---|
| AC RACINE MEF QUALIFIEE | Signe les deux AC émettrices | | RSA 4096 bits |
| AC AUTHENTIFICATION ET SIGNATURE MEF QUALIFIEE | Émet les certificats double usage des porteurs | RGS \*\* et eIDAS (QCP-n-qscd) | RSA 4096 bits, 10 ans |
| AC CONFIDENTIALITE MEF QUALIFIEE | Émet les certificats de chiffrement des porteurs | RGS \* | RSA 4096 bits, 10 ans |

Le site publie deux générations : la génération 2022 (certificats de porteurs en RSA 2048 bits) et une génération 2026 (clés de 3072 bits), chacune avec sa propre politique et ses propres OID. Une offre « standard », non qualifiée, suit le même schéma.

Les AC sont spécialisées **par usage** (chapitre 13) : l'authentification-signature et la confidentialité ont chacune leur AC, leur CRL et leur politique.

## La carte Rossignol

La carte Rossignol est la **carte agent ministérielle** des MEF. Elle porte les certificats et sert aussi aux usages physiques (accès aux bâtiments). Un compte rendu syndical de la réunion de présentation du projet, en février 2022, en donne le contexte :

- une seule carte pour plusieurs usages, avec une authentification à deux facteurs (carte et code secret) ;
- un déploiement d'abord à la Douane (en remplacement de la carte Cybèle), puis en administration centrale, puis dans les autres directions selon leur choix ;
- un fabricant, IN Groupe, retenu en 2021 ;
- un badge d'accès désactivé automatiquement après six mois sans utilisation ;
- des cartes provisoires pour les stagiaires.

La politique de certification distingue deux formes de carte, sans différence sur les certificats :

| Carte | Destinataire | Enregistrement |
|---|---|---|
| Carte **agent**, permanente, personnalisée graphiquement | Agent présent dans le référentiel des agents des MEF | À partir du référentiel, sans mandataire |
| Carte **temporaire**, graphiquement différente | Agent connu ayant besoin d'une carte de dépannage | À partir du référentiel |
| Carte temporaire | Agent absent du référentiel (nouvel arrivant) | Dossier déposé par un mandataire de certification |
| Carte temporaire | Prestataire externe | Dossier déposé par un mandataire de certification |

Le support est un dispositif qualifié de création de signature (QSCD) : une puce NXP *ChipDoc* sur plateforme *JCOP 3*. Il réserve **quatre emplacements** aux certificats d'authentification-signature et quatre aux certificats de confidentialité, pour absorber les renouvellements successifs (chapitre 18).

## Les certificats de la carte

| | Certificat authentification et signature | Certificat de confidentialité |
|---|---|---|
| AC émettrice | AC AUTHENTIFICATION ET SIGNATURE MEF QUALIFIEE | AC CONFIDENTIALITE MEF QUALIFIEE |
| Niveau | RGS \*\*, eIDAS QCP-n-qscd | RGS \* |
| Key Usage | digitalSignature, nonRepudiation | keyEncipherment |
| EKU | Client Authentication, Smart Card Logon, Email Protection | Email Protection |
| QcStatements | QcCompliance, QcSSCD, QcType *esign*, QcPDS | Aucun |
| Génération de la clé | **Dans la carte**, déclenchée par l'AE en présence du porteur | **Par l'AC**, dans son module cryptographique, puis injectée dans la carte |
| Séquestre | Interdit | Systématique, pendant **dix ans** |
| Durée | 3 ans | 3 ans |

C'est exactement l'organisation « double usage + confidentialité » vue au chapitre 5 : une seule clé pour s'authentifier et signer, sous le contrôle exclusif de l'agent, et une clé de chiffrement séparée, que le ministère peut recouvrer.

Le sujet des certificats suit le profil vu au chapitre 7 :

| Attribut | Valeur |
|---|---|
| C | FR |
| O | Nom de l'entité des MEF de rattachement |
| OU | « 0002 » suivi du SIREN de l'entité |
| organizationIdentifier | « NTRFR- » suivi du SIREN |
| CN, GN, SN | Nom complet, prénom et nom, tels qu'ils figurent dans le référentiel des agents ou sur la pièce d'identité |
| serialNumber | Valeur unique calculée par le CMS, pour distinguer les homonymes |
| SAN | UPN de l'annuaire, identifiant de connexion, adresse de messagerie |

Les pseudonymes sont interdits, et les certificats de test se reconnaissent au mot « TEST » placé avant le prénom et le nom.

## Qui fait quoi

| Rôle | Tenu par |
|---|---|
| Comité de surveillance | Entité des MEF qui valide la PC et la DPC et veille à leur application |
| Autorité de certification | Les MEF (Secrétariat général) |
| Opérateur technique | IN Groupe, pour toutes les fonctions sauf la publication, l'information sur l'état des certificats et l'archivage, conservées par les MEF |
| Autorités d'enregistrement | Chaque direction où la carte est déployée : la Direction générale des douanes et droits indirects et l'Administration centrale (DGCCRF comprise), avec des opérateurs sur plusieurs sites du territoire |
| Mandataire de certification | Agent des MEF désigné par un représentant légal de son entité ; obligatoire pour les externes et les agents absents du référentiel |
| Porteur | Agent des MEF ou personne externe liée contractuellement aux MEF |
| Personne autorisée | Responsable hiérarchique ou responsable RH, pour demander une révocation |

À l'intérieur de chaque composante, la politique reprend les **cinq rôles de confiance** du RGS (responsable de sécurité, responsable d'application, ingénieur système, opérateur, contrôleur) et les porteurs de parts de secret de l'AC (chapitre 23).

## Le parcours d'un agent

1. Le CMS lit chaque jour le référentiel des agents et y détecte les nouveaux arrivants.
2. La demande est faite en ligne par l'agent lui-même (portail libre-service) ou par l'opérateur de l'AE.
3. L'agent reçoit un mail avec un **code à usage unique** et le lien vers les CGU.
4. Au guichet de l'AE, l'opérateur vérifie sa pièce d'identité et en note le numéro.
5. L'opérateur insère la carte ; le CMS vérifie que son numéro de série est celui affecté à la demande.
6. La carte génère la clé d'authentification-signature et transmet la demande à l'AC ; la clé de confidentialité, générée par l'AC, est injectée par une liaison HTTPS à authentification mutuelle.
7. L'agent choisit son PIN ; le code de déblocage est modifié.
8. L'agent vérifie les certificats affichés et coche l'acceptation : avec le code à usage unique, cela vaut acceptation des CGU.
9. La carte lui est remise en mains propres.

Pour un prestataire, un mandataire constitue d'abord un dossier : demande cosignée par le porteur et le mandataire, datée de moins de trois mois, CGU signées et pièce d'identité. Le dossier est déposé sur papier (paraphé et signé) ou sous forme électronique (signé avec la carte Rossignol du mandataire).

## Renouvellement, révocation, recouvrement

| Opération | Règles publiées |
|---|---|
| Renouvellement | Clés et certificats renouvelés au moins tous les trois ans, toujours avec une nouvelle bi-clé ; alerte par mail 60 jours avant l'expiration ; le premier renouvellement d'une carte agent peut se faire seul, en libre-service, avec l'ancien certificat encore valide ; le suivant se fait sur une nouvelle carte |
| Demandeurs de révocation | Le porteur, un mandataire, un représentant légal ou une personne autorisée, l'AE, l'AC |
| Canaux de révocation | Portail libre-service, face-à-face, centre d'appel ou courriel et courrier signés, selon la direction |
| Délai | Traitement en urgence, moins de 24 heures entre la demande authentifiée et la publication ; fonction disponible 24 h sur 24 |
| Publication | CRL toutes les 12 heures, publiées en moins de 30 minutes ; répondeur OCSP pour chaque AC ; pas de suspension possible |
| Recouvrement | Demandé par le porteur (pour retrouver ses clés dans une nouvelle carte), par un représentant légal ou une personne dûment accréditée (indisponibilité prolongée du porteur), ou par toute entité autorisée par la loi (demande judiciaire) ; traité en deux jours ouvrés |
| Fin de vie des cartes | Carte temporaire remise à zéro par le CMS ; carte agent détruite (broyeuse, ciseaux) |

## L'IGC interne du Secrétariat général

Le site publie aussi les AC de l'IGC interne du Secrétariat général :

| Offre | AC publiées |
|---|---|
| Agents | AC3-FINANCES-RACINE, AC3-FINANCES-SG-RACINE, AC3-FINANCES-SG-AGENTS, AC3-FINANCES-SG-PRESTATAIRES |
| Confidentialité | AC2-FINANCES-CRYPT-RACINE, AC2-FINANCES-CRYPT-AGENTS |
| Serveurs et services | AC3-FINANCES-SERVEURS, AC3-FINANCES-SERVICES, AC3-FINANCES-TECHNIQUE ; la génération AC2 est en fin d'activité |

Les formulaires de révocation en ligne y sont distincts **selon le support** : certificat sur puce TPM (carte à puce virtuelle), certificat sur clé, certificat de prestataire.

La politique de l'AC2 FINANCES CRYPT AGENTS (version 1.1 d'octobre 2018) illustre plusieurs notions du cours :

| Notion | Ce qu'en dit la politique |
|---|---|
| Niveau | Certificats de confidentialité au niveau RGS une étoile |
| Supports | Trois OID distincts : certificat sur **token** cryptographique, certificat sur **puce TPM**, certificat en **mode délégué** |
| AED | L'AE peut déléguer tout ou partie de son activité à des AED, mises en place par **convention** entre le Secrétariat général et la direction ; l'AED vérifie et transmet les demandes de son périmètre mais n'enregistre pas les mandataires et n'archive pas définitivement les dossiers |
| Mandataire | Obligatoire pour une entité, désigné par courrier de la direction ; il ne doit jamais avoir accès à la clé du porteur |
| Séquestre délégué | Deux modes : séquestre centralisé à l'AC, ou séquestre délégué à une **autorité de séquestre déléguée**, qui assure pour sa direction la génération des clés, le séquestre et le recouvrement |
| Filialisation | La délégation aux systèmes d'information du Secrétariat général définit la politique de filialisation des IGC des directions et signe les certificats de leurs AC racines |
| Profil | Key Usage *keyEncipherment* seul, adresse de messagerie dans le SAN, durée de 3 ans, AC de 10 ans |
| Archives | Dossiers de demande et de révocation conservés 8 ans |

## Ce que l'exemple illustre

| Notion du cours | Dans l'exemple | Chapitre |
|---|---|---|
| Certificat double usage et séparation de la confidentialité | Deux AC, deux certificats, deux régimes de séquestre | 5 |
| Niveaux RGS et eIDAS cumulés | RGS \*\* et QCP-n-qscd sur le même certificat | 5 |
| Carte agent, carte temporaire, CMS | Carte Rossignol, référentiel des agents, CMS | 18 |
| AE, AED, mandataire | AE par direction, AED par convention, mandataires pour les externes | 24 |
| Poste d'enregistrement et face-à-face | Remise au guichet de l'AE avec code à usage unique | 25 |
| Rôles de confiance, opérateur technique | Cinq rôles, IN Groupe comme opérateur | 23 |
| Dossier d'enregistrement et formulaires | Demande cosignée de moins de trois mois, formulaire de révocation | 28 |
| Séquestre et recouvrement | Dix ans, recouvrement par le porteur, l'employeur ou la justice | 8 |

Sources : [site des IGC des MEF](https://igc1.finances.gouv.fr/), [PC des AC personnes qualifiées](https://igc1.finances.gouv.fr/pc-ac-personnes-mef-qualifiees.pdf), [DPC associée](https://igc1.finances.gouv.fr/dpc-ac-personnes-mef-qualifiees.pdf), [PC de l'AC2 FINANCES CRYPT AGENTS](https://igc1.finances.gouv.fr/ac2-finances-crypt-agents.pdf), [compte rendu de la réunion d'information sur la carte Rossignol (CGT Finances, 2022)](https://www.cgtfinances.fr/IMG/pdf/compte_rendu_gt_carte_rossignol_10022022.pdf).
