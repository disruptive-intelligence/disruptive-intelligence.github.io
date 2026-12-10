---
title: Partie VI — Authentification moderne et signature électronique
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - index.md
---

## Chapitre 26 — Windows Hello for Business

Windows Hello for Business permet de s'authentifier avec un **PIN**, une **empreinte digitale** ou une **reconnaissance faciale**, en s'appuyant sur une paire de clés cryptographiques protégée de préférence par le TPM.

```mermaid
flowchart LR
    V["Visage"] --> T
    E["Empreinte"] --> T
    P["Code PIN"] --> T
    T["Clé privée dans le TPM<br/>usage autorisé localement"] --> A["Authentification<br/>AD ou Entra ID"]
```


Le geste biométrique ou le PIN ne quittent jamais le poste : ils servent seulement à **déverrouiller l'usage** de la clé privée dans le TPM. C'est ensuite la clé qui prouve l'identité au serveur, par le mécanisme de défi-réponse vu au chapitre 6.

### Le PIN Windows Hello n'est pas un mot de passe

| | Mot de passe AD | PIN Windows Hello |
|---|---|---|
| Lié à | Au compte | À **un** appareil |
| Utilisable depuis | N'importe quel ordinateur | Seulement le poste où il a été configuré |
| Circule sur le réseau (sous une forme dérivée) | Oui | Non : il reste local |
| Volé par hameçonnage | Réutilisable par l'attaquant | Inutile sans le poste |
| Force brute | Possible hors ligne sur un condensat volé | Bloquée par l'anti-martèlement du TPM |

Un PIN de 6 chiffres sur un poste avec TPM est donc plus sûr qu'un mot de passe complexe : sa sécurité ne repose pas sur sa longueur, mais sur le fait qu'il ne sert à rien sans le matériel.

### Les modèles de confiance

| Modèle | Principe | PKI nécessaire |
|---|---|---|
| Key Trust | Le contrôleur de domaine fait confiance à la **clé publique** de l'utilisateur, enregistrée dans AD (attribut `msDS-KeyCredentialLink`) | Certificats sur les contrôleurs de domaine seulement |
| Certificate Trust | Un **certificat utilisateur** est délivré pour la clé Windows Hello | PKI complète (AD FS en hybride) |
| Cloud Kerberos Trust | Entra ID délivre un ticket Kerberos partiel ; l'accès aux ressources AD se fait sans certificat utilisateur | Aucune pour les utilisateurs ; modèle recommandé par Microsoft en hybride |

Windows Hello for Business n'implique donc pas systématiquement un certificat utilisateur X.509 : cela dépend de l'architecture choisie.

Remarque de sécurité : l'attribut `msDS-KeyCredentialLink` est sensible. Un compte capable de l'écrire sur un autre compte peut y ajouter sa propre clé et s'authentifier à sa place (*Shadow Credentials*). Les droits d'écriture sur cet attribut doivent être restreints, et ses modifications surveillées (événement 5136 de modification d'objet AD, si l'audit est configuré).


## Chapitre 27 — Smart Card Logon, cartes virtuelles et authentification par certificat

### L'ouverture de session par carte à puce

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


Le contrôleur de domaine vérifie le certificat, la preuve de possession de la clé privée et l'**association entre le certificat et le compte** Active Directory (*Certificate Mapping*, chapitre 25). Le contrôleur de domaine présente lui aussi son propre certificat (modèle *Kerberos Authentication*) : le poste l'authentifie en retour.

Options utiles :

- **Exiger la carte à puce** pour un compte (case *La carte à puce est nécessaire pour ouvrir une session interactive*) : le mot de passe du compte est alors remplacé par une valeur aléatoire. On fait renouveler ce secret régulièrement (option de domaine en niveau fonctionnel 2016 et plus), sinon son condensat volé resterait valable indéfiniment.
- **Comportement au retrait de la carte** : verrouiller la session ou fermer la session (GPO).

### Les cartes à puce virtuelles

Une *Virtual Smart Card* reproduit les fonctions d'une carte à puce physique en utilisant le TPM du poste.

| Carte à puce physique | Carte à puce virtuelle |
|---|---|
| Puce externe | TPM du poste |
| Lecteur physique | Mécanisme logiciel |
| Transportable | Liée au poste |
| Code PIN | Code PIN |
| Clé privée protégée | Clé privée protégée |

Microsoft oriente aujourd'hui vers Windows Hello for Business pour ce besoin.

### L'authentification par certificat dans Entra ID (CBA)

Microsoft Entra ID sait authentifier directement un utilisateur par certificat X.509 (*Certificate-Based Authentication*, **CBA**), sans AD FS : l'entreprise déclare ses AC dans Entra ID, et l'utilisateur présente son certificat (carte à puce, token, certificat poussé par Intune) lors de la connexion à Microsoft 365. Le certificat peut compter comme authentification multifacteur, selon la configuration.


## Chapitre 28 — Authentification et autorisation

Il ne faut pas confondre ces deux concepts :

- **Authentification** : qui es-tu ?
- **Autorisation** : qu'as-tu le droit de faire ?

Un certificat peut prouver que tu es Jean Dupont, mais ce sont ensuite les **groupes Active Directory**, les **rôles applicatifs** ou les **politiques d'accès** (accès conditionnel Entra ID) qui déterminent les ressources auxquelles tu as accès. Le principe de [Moindre privilège](../../notions/moindre-privilege.md) s'applique à l'autorisation, quel que soit le moyen d'authentification.

Les moyens d'authentification se classent selon leur résistance à l'hameçonnage :

| Moyen | Résiste à l'hameçonnage | Remarque |
|---|---|---|
| Mot de passe seul | Non | Réutilisable par l'attaquant |
| Mot de passe + code SMS ou TOTP | Non | Le code peut être relayé en temps réel |
| Mot de passe + notification push | Partiellement | Sensible à la fatigue MFA |
| Certificat sur carte à puce ou token (CBA, PIV) | Oui | La clé privée ne quitte pas la carte |
| Windows Hello for Business | Oui | Clé liée au poste |
| Clé FIDO2 / passkey | Oui | Clé liée au nom de domaine du site |


## Chapitre 29 — La signature électronique et sa valeur juridique

### Le règlement eIDAS

Dans un contexte professionnel français et européen, la signature électronique est encadrée par le règlement **eIDAS** (règlement (UE) n° 910/2014, révisé en 2024 par le règlement (UE) 2024/1183, dit « eIDAS 2 », qui crée notamment le portefeuille européen d'identité numérique). Il distingue plusieurs niveaux de signature :

| Niveau | Description simplifiée |
|---|---|
| Signature électronique simple (SES) | Tout mécanisme électronique de signature (case cochée, signature dessinée, code reçu par SMS) ; garanties variables |
| Signature électronique avancée (AdES) | Liée au signataire de manière univoque, permet de l'identifier, créée avec des moyens qu'il garde sous son contrôle exclusif, et détecte toute modification ultérieure |
| Signature avancée reposant sur un certificat qualifié | Signature avancée utilisant un certificat qualifié |
| Signature électronique qualifiée (QES) | Signature avancée reposant sur un certificat qualifié **et** créée avec un dispositif qualifié (QSCD) |

La signature électronique **qualifiée** a un effet juridique équivalent à celui d'une signature manuscrite dans toute l'Union européenne. Les autres signatures électroniques peuvent aussi avoir une valeur juridique : un juge ne peut pas les écarter au seul motif qu'elles sont électroniques, mais c'est alors à celui qui s'en prévaut d'en prouver la fiabilité.

Le règlement prévoit l'équivalent pour les organisations : le **cachet électronique**, qui atteste l'origine d'un document émis par une personne morale (factures, attestations générées automatiquement).

### Le certificat de signature qualifié

C'est un certificat qui répond aux exigences du règlement et qui est délivré par un **prestataire de services de confiance qualifié** (QTSP), inscrit sur la liste de confiance européenne. En France, l'ANSSI qualifie ces prestataires et publie leur liste.

Sa clé privée est protégée par un **dispositif qualifié de création de signature** (QSCD) : un token, une carte à puce, ou un **service de signature à distance** qualifié, où la clé est gardée dans le HSM du prestataire et activée par l'utilisateur (code reçu sur son téléphone, par exemple).

**Posséder un token USB et un certificat de signature ne suffit pas automatiquement à produire une signature qualifiée** : il faut un certificat qualifié, un dispositif qualifié et un format de signature conforme.

### Les termes associés à la signature

| Terme | Signification |
|---|---|
| PAdES | Format de signature adapté aux PDF (celle qu'affiche Adobe Reader) |
| XAdES | Format de signature adapté aux documents XML |
| CAdES | Format de signature basé sur CMS (fichiers quelconques, signature détachée `.p7s`) |
| JAdES | Format de signature pour JSON |
| QSCD | Dispositif qualifié de création de signature |
| QTSP | Prestataire de services de confiance qualifié |
| Timestamp | Horodatage |
| TSA | Autorité d'horodatage |
| LTV | Validation à long terme (*Long-Term Validation*) |

### Horodatage et validation à long terme

L'**horodatage** apporte une preuve qu'une donnée ou une signature existait à une date donnée : une autorité d'horodatage signe l'empreinte du document avec la date et l'heure.

C'est ce qui règle la question de l'expiration : **un document correctement signé reste vérifiable après l'expiration du certificat utilisé**, si l'on peut prouver que la signature a été faite pendant la validité du certificat (horodatage) et si l'on a conservé les éléments de validation de l'époque (chaîne, CRL ou réponses OCSP). Les niveaux des formats AdES décrivent ce que contient la signature :

| Niveau | Contenu | Durée de vérifiabilité |
|---|---|---|
| B-B | Signature seule | Tant que le certificat est valide et vérifiable |
| B-T | + horodatage | Prouve la date de signature |
| B-LT | + éléments de validation (chaîne, CRL, OCSP) embarqués | Vérifiable après expiration du certificat et disparition des CRL |
| B-LTA | + horodatages d'archive renouvelés | Plusieurs décennies, même si les algorithmes vieillissent |

L'expiration du certificat ne rend donc pas automatiquement les anciennes signatures invalides. La **révocation** est différente : une signature faite **après** la révocation du certificat n'est pas valable ; une signature faite **avant** reste valable si l'horodatage le prouve.

---
