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
| **AED** | Autorité d'enregistrement déléguée : assure une partie du rôle de l'AE, par délégation, sur un périmètre (direction, site) |
| **AIA** | Extension qui indique où télécharger le certificat de l'émetteur et où trouver le répondeur OCSP |
| **AC croisée** | Autorité signée aussi par une autre hiérarchie, pour être reconnue des deux côtés |
| **AK** | *Attestation Key*, clé du TPM qui signe les preuves d'attestation |
| **ARI** | *ACME Renewal Information* : l'autorité indique au client ACME quand renouveler (RFC 9773) |
| **Auto-enrollment** | Inscription automatique des utilisateurs et postes du domaine, activée par GPO |
| **Autorité d'enregistrement (AE, RA)** | Entité qui vérifie l'identité des demandeurs avant la signature |
| **Autorité de certification (AC, CA)** | Entité qui signe les certificats et garantit le lien entre une identité et une clé publique |
| **Autorité de séquestre déléguée** | Entité qui assure, par délégation de l'AC, le séquestre et le recouvrement des clés de confidentialité d'un périmètre |
| **Basic Constraints** | Extension qui indique si un certificat est celui d'une autorité |
| **Bi-clé** | Paire formée d'une clé publique et de la clé privée correspondante |
| **Cachet électronique** | Signature d'une personne morale, qui garantit l'origine et l'intégrité de données émises par une organisation |
| **CAdES** | Format de signature électronique fondé sur CMS |
| **CAA** | Enregistrement DNS qui liste les autorités autorisées à émettre pour un domaine (RFC 8659) |
| **CAPI2** | Journal Windows des constructions et vérifications de chaînes de certificats |
| **CBA** | *Certificate-Based Authentication*, authentification par certificat (Entra ID notamment) |
| **CDP** | *CRL Distribution Point*, emplacement de téléchargement de la CRL |
| **Certificat de confidentialité** | Nom donné au certificat de chiffrement dans les politiques françaises |
| **Certificat dérivé** | Certificat délivré sur un téléphone à partir d'une authentification par la carte à puce de l'agent |
| **Certificat double usage** | Certificat dont la clé sert à la fois à l'authentification et à la signature |
| **Certificat opérateur** | Certificat d'une personne qui tient un rôle de confiance dans l'IGC (opérateur d'AE, de recouvrement…) |
| **Certificats Merkle (MTC)** | Format en préparation pour le web post-quantique : une signature couvre un lot de certificats, chacun fournit une courte preuve |
| **Certighost** | CVE-2026-54121, faille d'AD CS corrigée en juillet 2026, qui permettait d'obtenir un certificat au nom d'une autre machine |
| **Certificate Transparency** | Journaux publics où sont inscrits tous les certificats TLS publics |
| **Chaîne de certification** | Suite de certificats reliant un certificat final à une autorité racine |
| **Chiffrement hybride** | Chiffrement des données par une clé symétrique, elle-même protégée par un mécanisme asymétrique ; à ne pas confondre avec l'hybridation post-quantique |
| **CMS (gestion de cartes)** | *Card Management System*, logiciel qui gère le cycle de vie des cartes à puce |
| **CNG** | *Cryptography Next Generation*, l'API cryptographique actuelle de Windows |
| **CP / CPS** | Politique de certification / déclaration des pratiques de certification |
| **CRL** | Liste signée des certificats révoqués par une autorité |
| **CRLite / CRLSets** | Listes de révocation compactes distribuées par Firefox / par Chrome |
| **Crypto-agilité** | Capacité à changer d'algorithme sans reconstruire l'infrastructure |
| **CSP** | *Cryptographic Service Provider*, fournisseur cryptographique de l'ancienne API CryptoAPI |
| **CSR** | Demande de signature de certificat (PKCS#10) |
| **DER** | Encodage binaire des objets cryptographiques |
| **DPAPI** | API de Windows qui chiffre les secrets (dont les clés logicielles) avec une clé liée à l'utilisateur ou à la machine |
| **DV / OV / EV** | Niveaux de validation des certificats TLS publics : domaine, organisation, validation étendue |
| **eIDAS** | Règlement européen sur l'identification électronique et les services de confiance |
| **EK** | *Endorsement Key*, clé d'identité unique d'un TPM |
| **EKU** | *Extended Key Usage*, usages applicatifs autorisés d'un certificat |
| **Enrollment Agent** | Agent d'inscription, autorisé à demander des certificats au nom d'autres utilisateurs |
| **ESC1…ESC17** | Familles de mauvaises configurations d'AD CS exploitables |
| **EST** | Protocole d'enrôlement sécurisé via TLS, successeur de SCEP |
| **Face-à-face** | Vérification de l'identité du porteur en sa présence, sur pièce d'identité |
| **FIDO2** | Standard d'authentification sans mot de passe par paire de clés liée à un service |
| **Forward Secrecy** | Propriété qui empêche de déchiffrer des échanges passés même si la clé du serveur est volée plus tard |
| **Hash** | Empreinte de taille fixe calculée à partir de données |
| **HSM** | Module matériel de sécurité, qui protège les clés des infrastructures sensibles |
| **Hybridation** | Combinaison d'un algorithme classique et d'un algorithme post-quantique, solide tant que l'un des deux tient |
| **IDevID / LDevID** | Identité d'usine d'un équipement / identité délivrée par l'entreprise (IEEE 802.1AR) |
| **Key Attestation** | Preuve, présentée à l'AC, que la clé d'une demande est protégée par un TPM |
| **Key Usage (KU)** | Opérations cryptographiques autorisées pour une clé |
| **KRA** | Agent de récupération des clés de chiffrement archivées |
| **KSP** | *Key Storage Provider*, fournisseur de stockage de clés de l'API CNG |
| **LTV** | Validation à long terme d'une signature, grâce aux éléments de validation embarqués |
| **Mandataire de certification (MC)** | Personne désignée par une entité pour vérifier l'identité de ses porteurs et déposer leurs demandes |
| **Mapping de certificat** | Association d'un certificat à un compte Active Directory |
| **ML-DSA / ML-KEM** | Algorithmes post-quantiques normalisés par le NIST (signature / échange de clés) |
| **mTLS** | TLS mutuel : le client et le serveur s'authentifient par certificat |
| **NDES** | Service Microsoft qui fait le pont entre le protocole SCEP et AD CS |
| **NTAuth** | Conteneur AD listant les AC autorisées à délivrer des certificats d'ouverture de session |
| **OCSP** | Protocole d'interrogation en temps réel du statut d'un certificat |
| **OCSP stapling** | Agrafage : le serveur TLS joint une réponse OCSP récente à la connexion |
| **OID** | Identifiant numérique normalisé d'un objet, d'un usage ou d'un algorithme |
| **Opérateur technique (OSC)** | Prestataire qui exploite la plateforme de l'IGC pour le compte de l'AC |
| **PAdES** | Format de signature électronique des PDF |
| **P-256 / P-384** | Courbes elliptiques normalisées par le NIST, de 256 et 384 bits ; P-256 est à abandonner depuis décembre 2026 |
| **PC Type** | Politique de certification modèle de l'ANSSI, base des politiques des administrations (RGS) |
| **PDS** | *PKI Disclosure Statement*, déclaration d'information publique d'une AC qualifiée |
| **PEM** | Encodage texte (Base64) des objets cryptographiques, avec en-têtes lisibles |
| **PFX / PKCS#12** | Conteneur protégé par mot de passe regroupant certificat, clé privée et chaîne |
| **PIV** | Standard de carte à puce et de token porteur de certificats X.509 |
| **PKCS#11** | Interface standard d'accès aux tokens et aux HSM |
| **PKI / IGC** | Infrastructure de gestion de clés : tout ce qui délivre, gère et révoque les certificats |
| **PKINIT** | Extension de Kerberos permettant d'obtenir un ticket avec un certificat |
| **Porteur** | Titulaire du certificat et détenteur de la clé privée |
| **PUK** | Code de déblocage d'une carte à puce ou d'un token |
| **QCP-n, QCP-l, QCP-w** | Politiques ETSI des certificats qualifiés de personne physique, de personne morale, de site web |
| **QcStatements** | Extension des certificats qualifiés eIDAS (qualification, QSCD, type, PDS) |
| **QES** | Signature électronique qualifiée, équivalente à une signature manuscrite |
| **QSCD** | Dispositif qualifié de création de signature électronique |
| **QTSP** | Prestataire de services de confiance qualifié |
| **QWAC** | Certificat qualifié d'authentification de site web (eIDAS) |
| **Recouvrement** | Restitution d'une clé de confidentialité séquestrée, sur demande validée |
| **Rekey** | Renouvellement d'un certificat avec une nouvelle paire de clés |
| **Révocation** | Invalidation d'un certificat avant son expiration |
| **RGS** | Référentiel général de sécurité de l'ANSSI, qui fixe notamment les niveaux \*, \*\* et \*\*\* des certificats des administrations |
| **Root CA** | Autorité racine, ancre de confiance d'une PKI |
| **S/MIME** | Standard de signature et de chiffrement des mails par certificat |
| **SAN** | *Subject Alternative Name*, noms alternatifs du titulaire (DNS, UPN, mail) |
| **SCEP** | Protocole d'enrôlement automatisé des équipements et des appareils mobiles |
| **Secure Boot** | Vérification par le firmware de la signature du chargeur de démarrage ; ses certificats de 2011 ont expiré en 2026 |
| **Séquestre** | Conservation par l'AC d'une copie protégée des clés de confidentialité |
| **Strong Certificate Mapping** | Mapping fort : association vérifiable d'un certificat à un compte AD |
| **Template (modèle)** | Gabarit AD CS qui définit les caractéristiques d'une catégorie de certificats |
| **Thumbprint** | Empreinte d'un certificat, qui sert d'identifiant |
| **TPM** | Module de plateforme de confiance, qui protège les clés d'un ordinateur |
| **TSA** | Autorité d'horodatage |
| **Utilisateur de certificat** | Celui qui se fie à un certificat pour vérifier une signature ou chiffrer pour le porteur |
| **Virtual Smart Card** | Carte à puce virtuelle reposant sur le TPM |
| **Wildcard** | Certificat couvrant tous les sous-domaines d'un niveau (`*.entreprise.fr`) |
| **Windows Hello for Business** | Authentification Windows par PIN ou biométrie, fondée sur une clé protégée par le TPM |
| **X.509** | Format standard des certificats numériques |
| **Zéroïsation** | Effacement complet d'une carte à puce pour la réutiliser |
