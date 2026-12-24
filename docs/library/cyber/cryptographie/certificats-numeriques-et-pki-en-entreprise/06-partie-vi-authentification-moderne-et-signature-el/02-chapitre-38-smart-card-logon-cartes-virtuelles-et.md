---
title: Chapitre 38 — Smart Card Logon, cartes virtuelles et authentification par certificat
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VI — AUTHENTIFICATION moderne et SIGNATURE électronique
  - index.md
---

## L'ouverture de session par carte à puce

C'est le mécanisme qui permet de se connecter à Windows avec une carte à puce ou un token cryptographique compatible. Techniquement, il repose sur **PKINIT**, l'extension de Kerberos qui remplace le mot de passe par un certificat.

```mermaid
sequenceDiagram
    participant U as Poste + carte
    participant DC as Contrôleur de domaine (KDC)
    U->>U: L'utilisateur insère la carte et saisit son PIN
    U->>DC: Demande de TGT signée avec la clé privée de la carte + certificat
    DC->>DC: Valide la chaîne (AC présente dans NTAuth), la révocation, l'EKU
    DC->>DC: Associe le certificat à un compte (mapping fort)
    DC->>U: TGT, chiffré pour le poste
    U->>U: Session ouverte
```


Le contrôleur de domaine vérifie le certificat, la preuve de possession de la clé privée et l'**association entre le certificat et le compte** Active Directory (*Certificate Mapping*, chapitre 36). Le contrôleur de domaine présente lui aussi son propre certificat (modèle *Kerberos Authentication*) : le poste l'authentifie en retour.

Options utiles :

- **Exiger la carte à puce** pour un compte (case *La carte à puce est nécessaire pour ouvrir une session interactive*) : le mot de passe du compte est alors remplacé par une valeur aléatoire. On fait renouveler ce secret régulièrement (option de domaine en niveau fonctionnel 2016 et plus), sinon son condensat volé resterait valable indéfiniment.
- **Comportement au retrait de la carte** : verrouiller la session ou fermer la session (GPO).

## Les cartes à puce virtuelles

Une *Virtual Smart Card* reproduit les fonctions d'une carte à puce physique en utilisant le TPM du poste.

| Carte à puce physique | Carte à puce virtuelle |
|---|---|
| Puce externe | TPM du poste |
| Lecteur physique | Mécanisme logiciel |
| Transportable | Liée au poste |
| Code PIN | Code PIN |
| Clé privée protégée | Clé privée protégée |

Microsoft invite à remplacer les cartes virtuelles par Windows Hello for Business ou des clés FIDO2.[^vsc] Elles fonctionnent encore, sans date d'arrêt annoncée, mais mieux vaut ne plus en déployer.

## L'authentification par certificat dans Entra ID (CBA)

Microsoft Entra ID sait authentifier directement un utilisateur par certificat X.509 (*Certificate-Based Authentication*, **CBA**), sans AD FS : l'entreprise déclare ses AC dans Entra ID, et l'utilisateur présente son certificat (carte à puce, token, certificat poussé par Intune) lors de la connexion à Microsoft 365. Le certificat peut compter comme authentification multifacteur, selon la configuration.

Les réglages qui comptent :[^entra-cba]

| Réglage | Choix prudent | Pourquoi |
|---|---|---|
| Liaison au compte | **Haute affinité** : identifiant de clé (SKI), empreinte de clé, émetteur + numéro de série | Une liaison par nom (UPN, adresse mail) dépend de ce que l'AC a bien voulu écrire |
| Force de l'authentification | Multifacteur seulement pour les AC ou les OID dont la clé est sur support matériel | Sinon, un certificat logiciel exportable compte comme deux facteurs |
| Validation de la CRL | **Exigée** | Par défaut, une AC déclarée **sans** CRL est acceptée, sans aucun contrôle de révocation |
| Inspection TLS | Exclue pour les adresses d'authentification par certificat | Un proxy qui déchiffre casse la présentation du certificat client |

La révocation a ses propres pièges dans Entra ID :[^entra-crl]

- la CRL doit être joignable **depuis Internet**, en HTTP : une adresse LDAP interne ne convient pas ;
- une CRL déclarée mais injoignable **bloque** toutes les connexions par certificat ;
- elle ne doit pas dépasser 20 Mo pour être téléchargée pendant une connexion ;
- OCSP n'est pas pris en charge, et la CRL reste en cache : en urgence, il faut aussi **révoquer les sessions** de l'utilisateur.

[^vsc]: Microsoft Learn, [Cartes à puce virtuelles : vue d'ensemble](https://learn.microsoft.com/en-us/windows/security/identity-protection/virtual-smart-cards/virtual-smart-card-overview).
[^entra-cba]: Microsoft Learn, [Authentification par certificat dans Entra ID : fonctionnement détaillé](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-certificate-based-authentication-technical-deep-dive).
[^entra-crl]: Microsoft Learn, [Listes de révocation pour l'authentification par certificat](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-certificate-based-authentication-certificate-revocation-list).
