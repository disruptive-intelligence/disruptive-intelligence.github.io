---
title: Chapitre 24 — AD CS et les modèles de certificats
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie V — Les certificats dans Windows et active directory
  - index.md
---

## Les rôles d'AD CS

| Rôle | Fonction |
|---|---|
| Autorité de certification | Signe les certificats ; **d'entreprise** (intégrée à AD, utilise les modèles) ou **autonome** (hors domaine, typique de la racine hors ligne) |
| Inscription via le web (*Web Enrollment*) | Pages `/certsrv` pour demander un certificat depuis un navigateur |
| Répondeur en ligne (*Online Responder*) | Service OCSP |
| NDES | Pont SCEP pour les équipements réseau et Intune |
| CEP / CES | Services web de stratégie et d'inscription (postes hors domaine ou hors réseau) |

Une **AC d'entreprise** publie sa configuration dans Active Directory, dans la partition de configuration (`CN=Public Key Services,CN=Services,CN=Configuration,DC=…`) : modèles, AC, conteneur **NTAuthCertificates** (les AC autorisées pour l'ouverture de session), AIA et CDP. Chaque poste du domaine y lit ce dont il a besoin.

## Les modèles de certificats (Certificate Templates)

Un **modèle** définit les caractéristiques d'une catégorie de certificats. Au lieu de configurer chaque certificat, l'entreprise définit des gabarits réutilisables, puis les **publie** sur une ou plusieurs AC émettrices.

Exemple de modèle AD CS :

| Paramètre | Valeur |
|---|---|
| Nom | `ENTREPRISE-User-TPM-Authentication` |
| Titulaire | Utilisateur Active Directory |
| Validité | 1 an, renouvellement 6 semaines avant |
| Taille de clé | RSA 2048 bits |
| Fournisseur | Microsoft Platform Crypto Provider |
| Clé exportable | Non |
| EKU | Client Authentication |
| Auto-enrollment | Activé |
| Permissions | Groupe « Utilisateurs authentifiés » : Lecture, Inscription, Inscription automatique |
| Subject / SAN | Construits à partir des informations de l'annuaire |
| Approbation du gestionnaire | Non |

On trouve par défaut des modèles nommés `User`, `Computer`, `Web Server`, `Domain Controller Authentication`, `Kerberos Authentication`, `Smartcard Logon`, `Enrollment Agent`, et on crée des modèles personnalisés pour le VPN, le Wi-Fi ou la signature. On ne modifie jamais un modèle par défaut : on le **duplique**, puis on adapte la copie.

Les onglets d'un modèle (console `certtmpl.msc`) :

| Onglet | Ce qu'on y règle |
|---|---|
| Général | Nom, durée de validité, période de renouvellement, publication dans AD |
| Compatibilité | Versions minimales de l'AC et des clients (débloque les options modernes) |
| Traitement de la demande | Objet (signature, chiffrement), clé exportable, archivage de la clé |
| Chiffrement | Fournisseur (logiciel, TPM, carte à puce), algorithme, taille de clé |
| Attestation de clé | Exiger une clé protégée par un TPM |
| Nom du sujet | **Construit à partir d'AD** ou **fourni dans la demande** |
| Conditions d'émission | Approbation d'un gestionnaire, signatures d'agents d'inscription |
| Extensions | Stratégies d'application (EKU), utilisation de la clé, stratégies d'émission |
| Sécurité | Qui peut lire, s'inscrire, s'inscrire automatiquement, modifier le modèle |

Un modèle se comprend avec les quatre questions du chapitre 4 : *Nom du sujet* et *Sécurité* répondent à « à qui », *Extensions* à « à quoi », *Chiffrement* à « où est la clé ».
