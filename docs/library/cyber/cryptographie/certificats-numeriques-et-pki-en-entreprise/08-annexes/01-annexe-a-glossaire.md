---
title: Annexe A — Glossaire
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Annexes
  - index.md
---

| Terme | Définition |
|---|---|
| **ACME** | Protocole d'automatisation de la délivrance et du renouvellement des certificats (RFC 8555) |
| **AD CS** | *Active Directory Certificate Services*, la PKI de Microsoft intégrée à Active Directory |
| **AIA** | Extension qui indique où télécharger le certificat de l'émetteur et où trouver le répondeur OCSP |
| **AK** | *Attestation Key*, clé du TPM qui signe les preuves d'attestation |
| **Autorité de certification (AC, CA)** | Entité qui signe les certificats et garantit le lien entre une identité et une clé publique |
| **Autorité d'enregistrement (AE, RA)** | Entité qui vérifie l'identité des demandeurs avant la signature |
| **Auto-enrollment** | Inscription automatique des utilisateurs et postes du domaine, activée par GPO |
| **Basic Constraints** | Extension qui indique si un certificat est celui d'une autorité |
| **Bi-clé** | Paire formée d'une clé publique et de la clé privée correspondante |
| **CAdES** | Format de signature électronique fondé sur CMS |
| **CAPI2** | Journal Windows des constructions et vérifications de chaînes de certificats |
| **CBA** | *Certificate-Based Authentication*, authentification par certificat (Entra ID notamment) |
| **CDP** | *CRL Distribution Point*, emplacement de téléchargement de la CRL |
| **Certificate Transparency** | Journaux publics où sont inscrits tous les certificats TLS publics |
| **Chaîne de certification** | Suite de certificats reliant un certificat final à une autorité racine |
| **Chiffrement hybride** | Chiffrement des données par une clé symétrique, elle-même protégée par un mécanisme asymétrique |
| **CNG** | *Cryptography Next Generation*, l'API cryptographique actuelle de Windows |
| **CP / CPS** | Politique de certification / déclaration des pratiques de certification |
| **CRL** | Liste signée des certificats révoqués par une autorité |
| **CSP** | *Cryptographic Service Provider*, fournisseur cryptographique de l'ancienne API CryptoAPI |
| **CSR** | Demande de signature de certificat (PKCS#10) |
| **DER** | Encodage binaire des objets cryptographiques |
| **DPAPI** | API de Windows qui chiffre les secrets (dont les clés logicielles) avec une clé liée à l'utilisateur ou à la machine |
| **eIDAS** | Règlement européen sur l'identification électronique et les services de confiance |
| **EK** | *Endorsement Key*, clé d'identité unique d'un TPM |
| **EKU** | *Extended Key Usage*, usages applicatifs autorisés d'un certificat |
| **Enrollment Agent** | Agent d'inscription, autorisé à demander des certificats au nom d'autres utilisateurs |
| **ESC1…ESC15** | Familles de mauvaises configurations d'AD CS exploitables |
| **EST** | Protocole d'enrôlement sécurisé via TLS, successeur de SCEP |
| **FIDO2** | Standard d'authentification sans mot de passe par paire de clés liée à un service |
| **Forward Secrecy** | Propriété qui empêche de déchiffrer des échanges passés même si la clé du serveur est volée plus tard |
| **Hash** | Empreinte de taille fixe calculée à partir de données |
| **HSM** | Module matériel de sécurité, qui protège les clés des infrastructures sensibles |
| **Key Attestation** | Preuve, présentée à l'AC, que la clé d'une demande est protégée par un TPM |
| **Key Usage (KU)** | Opérations cryptographiques autorisées pour une clé |
| **KRA** | Agent de récupération des clés de chiffrement archivées |
| **KSP** | *Key Storage Provider*, fournisseur de stockage de clés de l'API CNG |
| **LTV** | Validation à long terme d'une signature, grâce aux éléments de validation embarqués |
| **Mapping de certificat** | Association d'un certificat à un compte Active Directory |
| **ML-DSA / ML-KEM** | Algorithmes post-quantiques normalisés par le NIST (signature / échange de clés) |
| **mTLS** | TLS mutuel : le client et le serveur s'authentifient par certificat |
| **NDES** | Service Microsoft qui fait le pont entre le protocole SCEP et AD CS |
| **NTAuth** | Conteneur AD listant les AC autorisées à délivrer des certificats d'ouverture de session |
| **OCSP** | Protocole d'interrogation en temps réel du statut d'un certificat |
| **OCSP stapling** | Agrafage : le serveur TLS joint une réponse OCSP récente à la connexion |
| **OID** | Identifiant numérique normalisé d'un objet, d'un usage ou d'un algorithme |
| **PAdES** | Format de signature électronique des PDF |
| **PEM** | Encodage texte (Base64) des objets cryptographiques, avec en-têtes lisibles |
| **PFX / PKCS#12** | Conteneur protégé par mot de passe regroupant certificat, clé privée et chaîne |
| **PIV** | Standard de carte à puce et de token porteur de certificats X.509 |
| **PKCS#11** | Interface standard d'accès aux tokens et aux HSM |
| **PKI / IGC** | Infrastructure de gestion de clés : tout ce qui délivre, gère et révoque les certificats |
| **PKINIT** | Extension de Kerberos permettant d'obtenir un ticket avec un certificat |
| **PUK** | Code de déblocage d'une carte à puce ou d'un token |
| **QES** | Signature électronique qualifiée, équivalente à une signature manuscrite |
| **QSCD** | Dispositif qualifié de création de signature électronique |
| **QTSP** | Prestataire de services de confiance qualifié |
| **Rekey** | Renouvellement d'un certificat avec une nouvelle paire de clés |
| **Révocation** | Invalidation d'un certificat avant son expiration |
| **Root CA** | Autorité racine, ancre de confiance d'une PKI |
| **SAN** | *Subject Alternative Name*, noms alternatifs du titulaire (DNS, UPN, mail) |
| **SCEP** | Protocole d'enrôlement automatisé des équipements et des appareils mobiles |
| **S/MIME** | Standard de signature et de chiffrement des mails par certificat |
| **Strong Certificate Mapping** | Mapping fort : association vérifiable d'un certificat à un compte AD |
| **Template (modèle)** | Gabarit AD CS qui définit les caractéristiques d'une catégorie de certificats |
| **Thumbprint** | Empreinte d'un certificat, qui sert d'identifiant |
| **TPM** | Module de plateforme de confiance, qui protège les clés d'un ordinateur |
| **TSA** | Autorité d'horodatage |
| **Virtual Smart Card** | Carte à puce virtuelle reposant sur le TPM |
| **Wildcard** | Certificat couvrant tous les sous-domaines d'un niveau (`*.entreprise.fr`) |
| **Windows Hello for Business** | Authentification Windows par PIN ou biométrie, fondée sur une clé protégée par le TPM |
| **X.509** | Format standard des certificats numériques |
