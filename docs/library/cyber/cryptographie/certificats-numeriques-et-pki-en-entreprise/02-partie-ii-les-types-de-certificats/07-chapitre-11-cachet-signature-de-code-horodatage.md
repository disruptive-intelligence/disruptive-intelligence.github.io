---
title: Chapitre 11 — Cachet, signature de code, horodatage
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

les certificats d'organisation et de service

Certains certificats n'engagent ni une personne ni un équipement réseau, mais une **organisation** ou un **service applicatif** : ils signent des documents émis automatiquement, des logiciels, des jetons d'authentification ou des preuves de date.

## Le cachet électronique

Le cachet est la « signature » d'une **personne morale**. Il garantit qu'un document ou des données proviennent bien de l'organisation et n'ont pas été modifiés, sans qu'une personne ait à consentir à chaque opération.

| Exemple d'usage | Ce que le cachet apporte |
|---|---|
| Factures électroniques émises en masse | Origine et intégrité de chaque facture |
| Bulletins de paie ou attestations dématérialisés | Le salarié ou un tiers peut vérifier qu'ils viennent de l'employeur |
| Actes et courriers émis par une application administrative | Authenticité du document sans signature manuscrite |
| Justificatifs portant un code 2D-Doc | Le code imprimé contient des données signées, vérifiables avec un smartphone |
| Réponses d'une API ou journaux d'événements | Preuve de l'origine des données échangées |

En pratique :

- la clé est presque toujours dans un **HSM** relié au serveur qui produit les documents ;
- un **responsable du certificat**, nommément désigné, répond de son usage et demande sa révocation si besoin ;
- au sens eIDAS, un cachet qualifié bénéficie d'une présomption d'intégrité et d'exactitude de l'origine des données ;
- la famille RGS correspondante est le « cachet » des services applicatifs (chapitre 5).

## Le certificat d'application et le compte de service

Une application qui appelle une autre application doit, elle aussi, prouver son identité. Le certificat remplace avantageusement le mot de passe ou le secret partagé :

| Situation | Certificat utilisé |
|---|---|
| Application inscrite dans Entra ID (principal de service) | Certificat déclaré comme identifiant de l'application, à la place d'un secret client |
| Échanges entre deux applications par API | Certificat client en mTLS (authentification client de service) |
| Robot logiciel (RPA), script planifié | Certificat dont la clé est rangée dans un coffre (Key Vault, HSM) |

Un secret client se copie aussi facilement qu'un mot de passe ; une clé privée non exportable, dans un coffre, ne se copie pas. La contrepartie est le **renouvellement** : une application dont le certificat expire s'arrête net.

## Les certificats de signature de la fédération d'identité

Les serveurs de fédération (AD FS, fournisseur d'identité SAML, Entra ID) **signent** les jetons qu'ils délivrent aux applications. Les applications vérifient cette signature avec le certificat publié par le fournisseur d'identité.

| Certificat | Rôle |
|---|---|
| *Token-signing* | Signe les jetons SAML ou OpenID Connect |
| *Token-decrypting* | Déchiffre les jetons chiffrés reçus d'un autre fournisseur |
| Certificat TLS du service | Protège la connexion au portail de connexion |

Deux points de vigilance :

- quand le certificat *token-signing* change sans que les applications soient prévenues, **toutes** les connexions par fédération échouent ;
- si sa clé privée est volée, un attaquant peut fabriquer des jetons valides pour n'importe quel utilisateur, sans mot de passe (attaque dite *Golden SAML*). Cette clé se protège comme celle d'une AC.

Trois compléments utiles en pratique :

- **Durées par défaut** : AD FS renouvelle seul son certificat autosigné chaque année ; Entra ID crée un certificat de trois ans pour chaque application SAML, à renouveler à la main.[^entra-saml] C'est une panne classique : personne ne suit une échéance à trois ans.
- **Silver SAML** : la même attaque existe sans AD FS, si l'on importe dans Entra ID un certificat de signature généré à l'extérieur. Sa clé privée a circulé (PFX, mail, partage), et qui la détient fabrique des jetons. Semperis recommande de laisser Entra ID générer la clé.[^silver-saml]
- **Après une compromission AD FS, renouveler deux fois** le certificat de signature : Entra ID garde aussi l'ancien certificat en mémoire, comme pour le double changement du mot de passe `krbtgt`.[^adfs-rotation]

## La signature de code

La signature de code garantit qu'un exécutable, un pilote ou un script provient bien de son éditeur et n'a pas été modifié. Windows s'en sert partout :

- **SmartScreen** et l'avertissement « Éditeur inconnu » à l'ouverture d'un programme téléchargé ;
- **pilotes** : Windows 64 bits n'accepte un pilote noyau que s'il est signé par Microsoft (programme WHCP). Une exception ancienne tolérait les pilotes signés par leur éditeur avec un certificat « croisé » ; Windows la ferme depuis avril 2026 (ci-dessous) ;
- **PowerShell** : la stratégie d'exécution `AllSigned` n'exécute que les scripts signés par un éditeur approuvé (magasin *Trusted Publishers*) ;
- **WDAC / App Control for Business** et **AppLocker** : autoriser un logiciel selon son éditeur plutôt que selon son chemin ;
- **mises à jour** : les fichiers distribués par Windows Update et WSUS sont signés par Microsoft (voir [Mises à jour Windows et WSUS](../../../vulnerabilites/mises-a-jour-windows-et-wsus.md)).

La fin des pilotes à signature croisée concerne Windows 11 24H2 et suivants et Windows Server 2025. Le noyau observe d'abord les pilotes chargés, sans rien bloquer, pendant 250 heures et quelques redémarrages. Si tous passeraient la règle, il l'active ; sinon il reste en observation. Microsoft garde une liste d'exceptions pour des pilotes réputés.[^ms-drivers]

Pour vérifier la signature d'un fichier :

```powershell
Get-AuthenticodeSignature .\setup.exe | Format-List
```


Ce qu'il faut savoir sur ces certificats :

| Point | Détail |
|---|---|
| Clé sur matériel obligatoire | Depuis juin 2023, les autorités publiques ne délivrent plus de certificat de signature de code dont la clé serait logicielle : elle doit être sur un token ou dans un HSM |
| Durée maximale (certificat public) | **460 jours** pour tout certificat émis depuis le 1er mars 2026, contre 39 mois auparavant |
| Certificat EV | N'évite plus l'avertissement SmartScreen depuis 2024 : la réputation se construit avec les téléchargements, comme pour un certificat OV |
| Signature gérée | *Artifact Signing* de Microsoft (ex-*Trusted Signing*) signe à distance, sans token ni clé à garder |
| Horodatage de la signature | L'éditeur fait contresigner sa signature par une autorité d'horodatage : le logiciel reste valide après l'expiration du certificat |
| Interne ou public | Les scripts internes se signent avec un certificat de la PKI de l'entreprise, approuvé par GPO ; un logiciel distribué au public exige une autorité publique |

La durée de 460 jours vient du CA/Browser Forum,[^csc31] la fin de l'avantage EV de Microsoft.[^smartscreen]

Conséquence pratique : un pipeline de compilation qui dépend d'un token USB branché sur un poste devient pénible à renouveler tous les quinze mois. Un HSM ou un service de signature à distance s'impose, avec une vraie question de sécurité : **qui a le droit de déclencher une signature ?** Un attaquant qui prend la main sur le pipeline n'a pas besoin de voler la clé.

En investigation, la signature est un indice, pas une preuve d'innocuité : des attaquants volent des certificats de signature de code, en achètent sous de fausses identités ou chargent des **pilotes signés mais vulnérables** (*Bring Your Own Vulnerable Driver*). Microsoft tient une liste de blocage de pilotes vulnérables pour ce cas.

## Secure Boot : des certificats dans le firmware

Au démarrage, le firmware UEFI vérifie la signature du chargeur de Windows ou de Linux avec des certificats inscrits dans la carte mère. Ceux de Microsoft dataient de 2011 et **ont expiré en 2026** :[^secureboot]

| Certificat de 2011 | Emplacement | Expiration | Remplaçant de 2023 |
|---|---|---|---|
| Microsoft Corporation KEK CA 2011 | KEK | 24 juin 2026 | Microsoft Corporation KEK 2K CA 2023 |
| Microsoft Corporation UEFI CA 2011 | DB | 27 juin 2026 | Microsoft UEFI CA 2023 et Microsoft Option ROM UEFI CA 2023 |
| Microsoft Windows Production PCA 2011 | DB | 19 octobre 2026 | Windows UEFI CA 2023 |

- **KEK** : clés autorisées à modifier les listes. **DB** : signatures acceptées. **DBX** : signatures interdites.
- **Un poste non mis à jour démarre toujours** et continue de recevoir les mises à jour ordinaires de Windows : le firmware ne compare pas la date du jour à celle du certificat.
- **Il perd en revanche les nouvelles protections du démarrage** : plus de correctif du gestionnaire de démarrage, plus de mise à jour de la liste d'interdiction.[^secureboot-faq] Il reste donc exposé aux futurs *bootkits*.
- La plupart des PC reçoivent les nouveaux certificats par Windows Update. Restent à traiter à la main : serveurs, machines virtuelles, postes au firmware ancien, équipements jamais redémarrés.

C'est un bon exemple de certificat oublié de tous les inventaires : il n'est ni dans un magasin Windows, ni sur un serveur, mais dans le matériel.

## L'horodatage

Une **autorité d'horodatage** (TSA) délivre des jetons qui attestent qu'une donnée existait à un instant précis (RFC 3161). Son certificat porte l'EKU *Time Stamping*, marqué critique : il ne sert qu'à cela.

L'horodatage est indispensable dans deux cas :

- la **signature de code**, pour qu'un logiciel signé reste valide après l'expiration du certificat de l'éditeur ;
- la **signature électronique à long terme**, pour prouver que la signature a été faite quand le certificat était valide (chapitre 40).

## Signature de documents : pourquoi le PDF affiche « signature valide »

Un lecteur PDF considère une signature comme valide quand le certificat du signataire remonte à une racine qu'il connaît. Il s'appuie sur deux listes :

| Liste | Contenu |
|---|---|
| **AATL** (*Adobe Approved Trust List*) | Autorités reconnues par Adobe pour la signature de documents |
| **Liste de confiance européenne** (EUTL) | Prestataires qualifiés eIDAS de tous les États membres |

Un document signé avec un certificat de la PKI interne s'affiche donc « validité inconnue » chez un destinataire extérieur : la PKI interne n'est approuvée qu'à l'intérieur de l'entreprise. Pour signer des documents destinés à l'extérieur, on utilise un certificat d'un prestataire présent dans l'une de ces listes.

[^entra-saml]: Microsoft Learn, [Gérer les certificats de l'authentification unique fédérée](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/tutorial-manage-certificates-for-federated-single-sign-on).
[^silver-saml]: Semperis, [Meet Silver SAML: Golden SAML in the Cloud](https://www.semperis.com/blog/meet-silver-saml/), 2024.
[^adfs-rotation]: Microsoft Learn, [Rotation d'urgence des certificats AD FS](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-emergency-ad-fs-certificate-rotation).
[^ms-drivers]: Microsoft, [Removing trust for the cross-signed driver program](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-driver-security-removing-trust-for-the-cross-signed-driver-pro/4504818), 2026.
[^csc31]: CA/Browser Forum, [Ballot CSC-31: Maximum Validity Reduction](https://cabforum.org/2025/11/17/ballot-csc-31-maximum-validity-reduction), novembre 2025.
[^smartscreen]: Microsoft Learn, [SmartScreen et la réputation des applications](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).
[^secureboot]: Microsoft, [Windows Secure Boot certificate expiration and CA updates](https://support.microsoft.com/en-us/help/5062710).
[^secureboot-faq]: Microsoft, [Secure Boot : questions fréquentes](https://support.microsoft.com/en-us/help/5068008).
