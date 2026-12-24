---
title: Chapitre 35 — AD CS et les modèles de certificats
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
| Taille de clé | RSA 2048 bits (compromis imposé par le TPM, voir plus bas) |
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

## Choisir l'algorithme et la taille de clé aujourd'hui

| Cas | Choix | Pourquoi |
|---|---|---|
| Nouvelle AC (racine ou émettrice) | RSA 3072 ou 4096, ou P-384 | Recommandation ANSSI et NSA depuis décembre 2026 |
| Certificat de serveur interne | RSA 3072 ou P-384 | Tous les clients récents le gèrent |
| Poste ou utilisateur, clé dans le TPM | P-384 ou RSA 3072 si **tout** le parc le permet, sinon RSA 2048 | Le TPM limite le choix ; une clé RSA 2048 matérielle vaut mieux qu'une clé plus longue mais logicielle |
| Profil SCEP Intune avec clé TPM | RSA 2048 | Seule option qui fonctionne partout à ce jour |
| P-256, partout | Ne plus en émettre | Chapitre 3 |

Passer un modèle de RSA 2048 à P-384 n'est pas anodin. À tester d'abord : cartes à puce, NPS/RADIUS, VPN, NDES, répondeur OCSP, et surtout les certificats des **contrôleurs de domaine**, utilisés par PKINIT et Windows Hello. La méthode : dupliquer le modèle, tester sur un groupe pilote, puis déclarer l'ancien dans l'onglet *Modèles obsolètes* du nouveau pour que les postes basculent seuls.[^hicks-ee-3]

## AD CS et le post-quantique

Depuis la mise à jour de mai 2026 (KB5087539), une AC sous **Windows Server 2025** peut signer avec **ML-DSA** (44, 65 ou 87).[^adcs-mldsa-2]

| Point | État fin 2026 |
|---|---|
| Serveur | Windows Server 2025 à jour uniquement |
| Clients capables de vérifier | Windows 11 26H2, ou 24H2 et 25H2 à jour |
| Types d'AC | Racine, subordonnée, d'entreprise, autonome |
| Usage | Signature seulement ; pas de chiffrement (ML-KEM annoncé pour plus tard) |
| Certificats composites (RSA + ML-DSA) | Pas encore |
| NDES / SCEP | Non pris en charge |
| Clés matérielles (TPM, carte, HSM) | Rien d'annoncé dans cette documentation : à vérifier avec chaque fournisseur |

Deux règles évitent les mauvaises surprises :

- **On ne convertit pas une AC existante.** Renouveler une AC RSA avec une clé ML-DSA casse la publication de la CRL de l'ancienne clé, et la panne n'apparaît que des jours plus tard, à l'expiration de la dernière CRL.[^hicks-renew]
- **On construit une hiérarchie parallèle** : nouvelle racine ML-DSA, nouvelle émettrice, déployées à côté des anciennes. Les usages passent un par un, et l'ancienne PKI s'éteint quand son dernier certificat expire.

À ce stade, l'intérêt est d'apprendre et de tester, pas de basculer la production : un seul équipement incapable de lire ML-DSA suffit à bloquer un usage.

[^hicks-ee-3]: Richard Hicks, [P-256 End-Entity Certificates](https://directaccess.richardhicks.com/2026/12/06/p256-end-entity-certificates/), 6 décembre 2026.
[^adcs-mldsa-2]: Microsoft Learn, [ML-DSA dans AD CS : vue d'ensemble](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/ml-dsa-overview).
[^hicks-renew]: Richard Hicks, [CA Renewal Is Not a PQC Migration Strategy](https://directaccess.richardhicks.com/2026/12/17/ca-renewal-not-pqc-migration-strategy/), 17 décembre 2026.
