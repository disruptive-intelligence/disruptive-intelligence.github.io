---
title: Partie VII — En pratique
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - index.md
---

## Chapitre 30 — Une journée dans une entreprise sécurisée

Imaginons une entreprise équipée d'Active Directory, d'Intune, d'une PKI interne, de TPM et de tokens USB.

| Heure | Ce que tu fais | Ce qui se passe côté certificats |
|---|---|---|
| 08 h 00 | Tu allumes ton ordinateur | Le poste présente son **certificat machine** (clé dans le TPM) au commutateur ou à la borne Wi-Fi (802.1X, EAP-TLS) et au VPN machine, avant toute ouverture de session |
| 08 h 05 | Tu ouvres ta session | Ton **PIN Windows Hello** autorise l'usage de ta clé privée dans le TPM ; le contrôleur de domaine présente son certificat Kerberos |
| 08 h 10 | Tu ouvres l'intranet | Le navigateur vérifie le **certificat TLS** du serveur, sa chaîne jusqu'à la racine interne, sa révocation et son nom |
| 09 h 00 | Tu accèdes à une application sensible | L'application exige un **certificat utilisateur** d'authentification (mTLS) |
| 10 h 00 | Tu te connectes à Microsoft 365 | Entra ID t'authentifie (Windows Hello, CBA) et délivre les **jetons** nécessaires à tes applications |
| 11 h 00 | Tu signes un contrat | Tu branches ton **token USB**, saisis ton PIN et utilises ta clé privée de **signature** ; la signature est horodatée |
| 14 h 00 | Tu envoies un mail confidentiel | Outlook chiffre le message avec le **certificat S/MIME** de ton correspondant et le signe avec le tien |
| 15 h 00 | Tu installes un outil validé | Windows vérifie la **signature de code** de l'installateur |
| 16 h 00 | Ton certificat approche de l'expiration | L'**auto-enrollment** demande un nouveau certificat à la PKI, sans action de ta part |

Tu as potentiellement utilisé une dizaine de clés et de certificats différents au cours de la même journée, souvent sans t'en apercevoir. C'est le signe d'une PKI bien intégrée : elle ne se remarque que lorsqu'elle tombe en panne.


## Chapitre 31 — Pourquoi plusieurs certificats sur le même poste ?

C'est une bonne pratique de séparer les identités et les usages cryptographiques. Voici un inventaire fictif, mais représentatif, de ce que pourrait posséder un collaborateur :

| Certificat ou identifiant | Titulaire | Protection de la clé | Usage |
|---|---|---|---|
| Machine-Auth | PC-0042 | TPM | Authentification machine |
| User-Auth | Jean Dupont | TPM | Authentification utilisateur |
| User-VPN | Jean Dupont | TPM | VPN |
| User-Signature | Jean Dupont | Token USB | Signature de documents |
| User-SMIME | Jean Dupont | Logiciel ou matériel, clé archivée | Chiffrement des mails |
| SmartCard-Logon | Jean Dupont | Carte à puce | Ouverture de session |
| FIDO2 Credential* | Jean Dupont | Token USB | Authentification sans mot de passe |
| Entreprise Root CA | Autorité racine | Aucune clé privée sur le poste | Chaîne de confiance |
| Entreprise Issuing CA | Autorité intermédiaire | Aucune clé privée sur le poste | Chaîne de confiance |

*Un identifiant FIDO2 n'est pas un certificat X.509.*

Séparer les clés permet d'adapter la sécurité, les droits, la portabilité et les règles de renouvellement à chaque usage. C'est particulièrement important pour distinguer les clés de **signature** (sous le seul contrôle de leur titulaire) et les clés de **chiffrement** (qui peuvent nécessiter un archivage pour récupérer d'anciennes données), comme vu au chapitre 6.


## Chapitre 32 — Incidents, pannes et diagnostic

### Ce qui se passe en cas d'incident

| Événement | Conséquence habituelle |
|---|---|
| Perte du token USB | Révocation des certificats concernés et remplacement du token |
| Oubli du PIN | Procédure de déblocage (PUK) ou de réinitialisation selon le matériel |
| PIN erroné trop souvent | Blocage du token ou verrouillage temporaire du TPM |
| Réinstallation de Windows | Perte possible des clés logicielles ou TPM et de leurs références |
| Effacement du TPM | Perte d'accès aux clés et aux données protégées (BitLocker en récupération) |
| Changement de carte mère | Réenrôlement nécessaire pour les clés non migrables |
| Départ d'un collaborateur | Désactivation du compte et révocation selon la politique |
| Expiration d'un certificat serveur | Erreurs de connexion ou interruption de service |
| Expiration d'une CRL | Certificats invérifiables : refus d'authentification en chaîne |
| Compromission d'une clé privée | Révocation (motif *Key Compromise*) et génération d'une nouvelle paire de clés |
| Compromission d'une AC | Remise en cause de la confiance dans tout ou partie de la PKI : révocation de l'AC, retrait de NTAuth, réémission de tous ses certificats |
| Perte d'une clé de chiffrement | Données irrécupérables sans archivage |

!!! warning "Ne jamais effacer un TPM pour un simple problème de certificat"
    Effacer le TPM détruit toutes les clés qu'il protège. Sans avoir évalué les conséquences (BitLocker, Windows Hello,
    autres certificats) et vérifié la disponibilité de la clé de récupération BitLocker, c'est remplacer une panne par
    une autre.

### Les erreurs les plus fréquentes

| Problème | Cause potentielle | Première vérification |
|---|---|---|
| Certificate Expired | Certificat expiré | Dates dans l'onglet *Général* ; horloge du poste |
| Certificate Revoked | Certificat révoqué | Statut dans `certsrv.msc` ; motif de révocation |
| Untrusted Root | Autorité racine non approuvée | Racine présente dans `Root` (GPO appliquée ?) |
| Incomplete Chain | Autorité intermédiaire manquante | Le serveur envoie-t-il l'intermédiaire ? AIA joignable ? |
| Private Key Not Found | Clé privée absente ou référence inaccessible | `HasPrivateKey`, token branché, TPM fonctionnel |
| Key Not Exportable | Clé configurée comme non exportable | Normal : réémettre un certificat sur le nouveau poste |
| Wrong EKU | Usage applicatif incompatible | EKU attendu par l'application |
| Name Mismatch | Le nom du serveur ne correspond pas au SAN | Nom utilisé dans l'adresse (alias DNS, adresse IP, nom court) |
| Revocation Offline | Service de révocation injoignable | `certutil -verify -urlfetch` ; proxy, pare-feu, serveur de CRL |
| Access Denied | Permissions insuffisantes sur la clé privée | Compte du service autorisé sur la clé (*Gérer les clés privées*) |
| Smart Card Not Detected | Token, lecteur ou pilote indisponible | Service *Carte à puce*, minidriver, `certutil -scinfo` |
| PIN Blocked | Code PIN bloqué | Procédure PUK du support |
| Mapping Failure | Association certificat/compte incorrecte | Événements 39, 40, 41 du KDC ; extension SID |
| Enrollment Failed | Modèle, droits, communication ou politique | Modèle publié ? droit *Inscription* ? AC joignable ? |

### Diagnostic pas à pas

La plupart des pannes se résolvent en remontant le chemin de validation du chapitre 16, dans l'ordre :

1. **Le certificat est-il là ?** Bon magasin (utilisateur ou ordinateur), bonne empreinte.
2. **A-t-il sa clé privée ?** `HasPrivateKey`, fournisseur disponible, token branché.
3. **Est-il dans sa période de validité ?** Et l'horloge du poste est-elle juste ?
4. **La chaîne est-elle complète et approuvée ?** Onglet *Chemin d'accès de certification*.
5. **La révocation est-elle vérifiable ?** `certutil -verify -urlfetch`.
6. **Les usages et le nom conviennent-ils à l'application ?** EKU, SAN.
7. **L'application a-t-elle le droit d'utiliser la clé ?** Compte de service, permissions.
8. **Le compte est-il bien associé ?** Mapping AD, journaux du KDC.

Le journal CAPI2 (chapitre 23) donne la cause exacte quand le message de l'application reste vague.

### Check-list de diagnostic

- [ ] Le certificat est dans le bon magasin Windows.
- [ ] Il est dans sa période de validité, et l'horloge du poste est juste.
- [ ] La clé privée associée est présente et accessible.
- [ ] L'autorité racine est approuvée.
- [ ] La chaîne de certification est complète.
- [ ] Le certificat n'est pas révoqué et son statut est vérifiable.
- [ ] Les Key Usage et EKU sont compatibles avec l'application.
- [ ] Le Subject ou le SAN correspond à l'identité attendue.
- [ ] Le fournisseur cryptographique est disponible.
- [ ] Le TPM ou le token fonctionne correctement.
- [ ] L'application possède les droits d'utilisation de la clé.
- [ ] L'association avec le compte AD est correcte, si nécessaire.


## Chapitre 33 — Maintenir une PKI en condition de sécurité

Une PKI ne se remarque que lorsqu'elle tombe en panne, et ses pannes sont prévisibles : presque toutes sont des **dates d'expiration**. Le [Maintien en condition de sécurité (MCS)](../../vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) d'une PKI repose sur quelques tâches récurrentes :

| Tâche | Contenu | Fréquence |
|---|---|---|
| Inventaire | AC, modèles publiés, certificats émis, algorithmes, dates d'échéance (certificats **et** CRL) | Continue |
| Supervision des échéances | Alertes à 90, 60 et 30 jours pour les certificats serveur, les AC et les CRL | Continue |
| Republication des CRL de la racine hors ligne | Rallumer la racine, publier sa CRL, la copier sur les CDP | Avant chaque *Next Update* (souvent semestrielle) |
| Revue des modèles et des permissions | Modèles inutiles dépubliés, ESC corrigés, permissions justifiées | Trimestrielle |
| Revue des journaux d'audit | Demandes, refus, révocations, modifications de modèles | Continue, via le SIEM |
| Sauvegarde de l'AC | Base de l'AC, clé (ou sauvegarde du HSM), configuration | Régulière, avec test de restauration |
| Correctifs | Serveurs de l'AC, NDES, répondeurs OCSP, firmware des HSM | Mensuelle |
| Crypto-agilité | Retrait de SHA-1 et des clés trop courtes, préparation post-quantique | Annuelle |
| Renouvellement des AC | Renouveler une AC émettrice bien avant son expiration (elle ne peut pas émettre au-delà de sa propre date) | À mi-vie de l'AC |

Le renouvellement d'une AC se prépare : une AC qui expire dans un an ne peut plus délivrer de certificats d'un an ; une AC racine expirée invalide toute la hiérarchie.

Commandes de supervision vues dans ce cours :

```powershell
# certificats de la machine qui expirent dans les 30 jours
Get-ChildItem Cert:\LocalMachine\My -ExpiringInDays 30
```


```text
pkiview.msc
```



## Chapitre 34 — Les phrases que tu risques d'entendre au travail

| Ce que dit ton collègue | Ce que cela signifie |
|---|---|
| « On pousse le certificat par GPO. » | On automatise son déploiement ou son enrôlement via Active Directory. |
| « Le cert est dans le store machine. » | Le certificat est dans le magasin de l'ordinateur (`certlm.msc`). |
| « On provisionne le token. » | On initialise le token et on configure ses identifiants, clés et certificats. |
| « La clé est dans le TPM. » | La clé privée est protégée par les mécanismes du TPM. |
| « On fait du rekey. » | On génère une nouvelle paire de clés au renouvellement. |
| « Le cert n'a pas le bon EKU. » | Il ne possède pas l'usage applicatif attendu. |
| « La clé n'est pas exportable. » | Elle ne peut pas être extraite par les mécanismes d'exportation prévus. |
| « La CRL est expirée. » | Les informations de révocation ne sont plus à jour : les certificats deviennent invérifiables. |
| « Il manque l'intermédiaire. » | La chaîne de confiance est incomplète. |
| « On fait tourner les certificats. » | On les remplace périodiquement, éventuellement avec de nouvelles clés. |
| « Le template est publié. » | Le modèle est disponible à la délivrance sur une autorité. |
| « Il faut un PFX. » | On demande un conteneur de certificat, généralement avec sa clé privée. |
| « Le cert est autosigné. » | Le certificat est signé avec sa propre clé privée. |
| « On fait de l'auth forte. » | On utilise un mécanisme d'authentification aux garanties renforcées. |
| « Il faut du passwordless. » | On veut s'authentifier sans mot de passe traditionnel. |
| « On fait de la CBA. » | On utilise une authentification basée sur les certificats. |
| « Il faut onboarder le device. » | On enregistre et configure l'équipement dans l'infrastructure (Intune, AD). |
| « On fait de l'attestation TPM. » | On vérifie des propriétés de confiance du TPM ou d'une clé. |
| « Le cert n'est pas mappé. » | Le système ne parvient pas à associer le certificat à un compte. |
| « La racine est offline. » | L'AC racine est éteinte et hors réseau ; on ne la rallume que pour signer. |
| « Il y a un ESC1 sur le template. » | Le modèle permet de demander un certificat au nom d'un autre compte. |
| « On passe en full enforcement. » | Le contrôleur de domaine exige un mapping fort des certificats. |
| « Le serveur ne staple pas. » | Le serveur TLS ne joint pas de réponse OCSP à la connexion. |


## Chapitre 35 — Vérifier ses acquis

Chaque réponse est repliée : réfléchir avant de l'ouvrir.

??? question "1. Un certificat X.509 contient-il la clé privée ?"
    **Non.** Il contient la clé publique, l'identité, les usages et la signature de l'autorité. Un fichier PFX peut en
    revanche regrouper le certificat et la clé privée.

??? question "2. Quelqu'un récupère une copie de ton certificat public. Peut-il se faire passer pour toi ?"
    **Non.** Pour s'authentifier, il faut prouver la possession de la clé privée en signant un défi aléatoire. Le
    certificat seul est envoyé en clair à chaque connexion.

??? question "3. Quelle clé sert à signer, et laquelle à vérifier ?"
    On **signe** avec sa clé **privée** ; les autres **vérifient** avec la clé **publique** contenue dans le certificat.

??? question "4. Un document signé électroniquement est-il chiffré ?"
    **Non, pas nécessairement.** La signature garantit l'origine et l'intégrité, pas la confidentialité. Le document
    peut rester lisible par tous.

??? question "5. Quelle est la différence entre un certificat machine et un certificat utilisateur ?"
    Le certificat machine identifie un **équipement** (magasin *Local Machine*, disponible avant l'ouverture de
    session) ; le certificat utilisateur identifie une **personne** (magasin *Current User*).

??? question "6. À quoi sert le TPM vis-à-vis d'un certificat ?"
    À **protéger la clé privée** : elle est générée et utilisée dans le TPM, qui ne la remet jamais. Le certificat,
    lui, est public.

??? question "7. Supprimer un certificat de son poste suffit-il à le rendre inutilisable ?"
    **Non.** Il faut le **révoquer** auprès de l'autorité. Une copie de la clé (PFX exporté) resterait utilisable
    jusqu'à l'expiration.

??? question "8. Le VPN refuse un certificat valide, non expiré, avec sa clé privée. Que vérifier en premier ?"
    Les **usages** : l'EKU *Client Authentication* est-il présent ? Puis la chaîne (l'AC est-elle acceptée par le VPN ?)
    et la révocation.

??? question "9. Pourquoi l'autorité racine est-elle maintenue hors ligne ?"
    Pour limiter l'exposition de sa clé privée : sa compromission remettrait en cause **toute** la hiérarchie. Elle ne
    sert qu'à signer les AC intermédiaires et à publier sa CRL.

??? question "10. Une clé FIDO2 utilise-t-elle un certificat X.509 pour chaque authentification ?"
    **Non.** FIDO2 crée une paire de clés par service, sans autorité de certification. Seul un certificat
    d'attestation peut prouver le modèle du token.

??? question "11. Que se passe-t-il si la CRL de l'AC racine expire ?"
    Les systèmes ne peuvent plus vérifier la révocation des certificats de la hiérarchie : selon les applications,
    ils les refusent tous. C'est pourquoi la republication de la CRL de la racine hors ligne est planifiée.

??? question "12. Pourquoi un modèle de certificat où « le sujet est fourni dans la demande » est-il dangereux ?"
    Si ce modèle porte un EKU d'authentification et qu'un utilisateur ordinaire peut s'y inscrire sans approbation,
    il peut demander un certificat **au nom d'un administrateur** (ESC1) et s'authentifier comme lui.

??? question "13. Un certificat de signature a expiré. Les documents signés l'an dernier sont-ils invalides ?"
    **Pas automatiquement.** Si la signature est horodatée et que les éléments de validation ont été conservés
    (niveau LT), elle reste vérifiable après l'expiration du certificat.

??? question "14. Pourquoi archive-t-on les clés de chiffrement, mais jamais les clés de signature ?"
    Perdre une clé de chiffrement rend les données illisibles : l'entreprise en garde une copie. Une copie d'une clé
    de signature permettrait de signer à la place du titulaire et ruinerait la non-répudiation.

??? question "15. Le PIN Windows Hello est-il un mot de passe plus court ?"
    **Non.** Il est lié à **un** poste et ne circule pas sur le réseau : il déverrouille localement la clé dans le TPM,
    qui bloque la force brute. Volé seul, il ne sert à rien.


## Chapitre 36 — La fiche mémo

Si tu ne devais retenir qu'une partie de ce cours, ce serait celle-ci.

| Notion | En une ligne |
|---|---|
| **Certificat** | Carte d'identité numérique qui associe une identité à une clé publique, signée par une autorité |
| **Clé privée** | Secret cryptographique qui permet d'utiliser cette identité ; ne doit jamais circuler |
| **Clé publique** | Clé partageable, qui permet notamment de vérifier les signatures et de chiffrer pour le titulaire |
| **Hash** | Empreinte de taille fixe ; un caractère modifié change tout ; ne se déchiffre pas |
| **TPM** | Coffre-fort cryptographique lié à l'ordinateur |
| **Token USB** | Dispositif cryptographique externe et transportable, déverrouillé par PIN |
| **Smart Card** | Carte à puce qui protège et utilise des clés |
| **HSM** | Coffre-fort cryptographique des infrastructures sensibles (clés des AC) |
| **PKI** | Infrastructure complète de gestion des certificats : AC, procédures, révocation |
| **CA** | Autorité qui délivre et signe les certificats |
| **Chaîne de confiance** | Suite de signatures qui relie un certificat à une racine approuvée |
| **CSR** | Demande de certificat : clé publique + identité, signées par la clé privée |
| **KU / EKU** | Usages cryptographiques / applicatifs autorisés |
| **SAN** | Le nom qui compte vraiment (DNS, UPN, mail) |
| **Authentification** | Prouver qui l'on est |
| **Autorisation** | Ce que l'on a le droit de faire |
| **Signature** | Prouver l'origine et l'intégrité de données |
| **Chiffrement** | Empêcher la lecture des données par des tiers non autorisés |
| **Révocation** | Invalider un certificat avant son expiration (CRL, OCSP) |
| **Template** | Modèle qui définit les caractéristiques d'un certificat à délivrer |
| **Mapping fort** | Lien vérifiable entre un certificat et un compte AD (extension SID) |

Les quatre questions à se poser devant n'importe quel certificat : **à qui appartient-il, à quoi sert-il, où est sa clé privée, qui l'a délivré ?**

---
