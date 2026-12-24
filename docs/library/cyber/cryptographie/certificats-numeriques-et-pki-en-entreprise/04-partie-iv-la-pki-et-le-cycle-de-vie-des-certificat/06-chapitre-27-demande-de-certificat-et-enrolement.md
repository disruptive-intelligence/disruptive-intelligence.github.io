---
title: Chapitre 27 — Demande de certificat et enrôlement
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

## La CSR (Certificate Signing Request)

Une CSR est une **demande de création de certificat**, au format PKCS#10. Elle contient :

- la clé publique ;
- les informations d'identité demandées (sujet, SAN) ;
- d'éventuelles extensions demandées ;
- une signature réalisée avec la clé privée correspondante, qui prouve que le demandeur possède bien cette clé.

La CSR est envoyée à l'autorité de certification, qui vérifie la demande selon sa politique, puis produit le certificat.

```mermaid
sequenceDiagram
    participant D as Demandeur (poste, serveur)
    participant RA as Autorité d'enregistrement
    participant CA as Autorité de certification
    D->>D: Génère la paire de clés (la clé privée ne sort pas)
    D->>RA: CSR = clé publique + identité, signée
    RA->>RA: Vérifie l'identité et les droits du demandeur
    RA->>CA: Demande validée
    CA->>CA: Construit le certificat selon le modèle et le signe
    CA->>D: Certificat
    D->>D: Associe le certificat à sa clé privée
```


**La clé privée n'est pas envoyée à l'AC** lorsque la paire de clés est générée sur l'équipement demandeur. Si un fournisseur ou un collègue génère la clé à ta place et t'envoie un PFX, quelqu'un d'autre que toi a eu la clé privée entre les mains.

Pour lire une CSR, quel que soit l'outil qui l'a produite :

```powershell
certutil -dump .\demande.csr
```


```bash
openssl req -in demande.csr -noout -text
```


## Anatomie d'une CSR

| Partie | Contenu | Remarque |
|---|---|---|
| Version | Toujours 0 | |
| *Subject* | Le nom demandé (CN, O, OU…) | L'AC peut le remplacer par les valeurs de l'annuaire |
| *SubjectPublicKeyInfo* | La clé publique et son algorithme (RSA 3072, ECDSA P-384, ML-DSA-65…) | Ce que l'AC va certifier |
| Attributs | Extensions demandées (*extensionRequest* : SAN, KU, EKU), parfois un mot de passe de défi (SCEP) | Simples souhaits : c'est la politique ou le modèle qui décide |
| Algorithme de signature | Par exemple `sha256WithRSAEncryption` | |
| Signature | Signature de tout ce qui précède avec la clé **privée** | Preuve de possession de la clé privée |

## Ce que l'AC garde, corrige ou ignore

Une CSR est une **demande**, pas un ordre. L'AC applique sa politique :

| Élément de la CSR | Ce que fait une AC bien configurée |
|---|---|
| Clé publique | La reprend telle quelle, après avoir vérifié la signature de la CSR et la taille de clé |
| Sujet | Le reconstruit à partir de l'annuaire, ou le vérifie avant de l'accepter |
| SAN | Ne l'accepte que pour des noms que le demandeur a le droit d'utiliser |
| Usages (KU, EKU) | Applique ceux du modèle, quelle que soit la demande |
| Durée | Applique celle du modèle, dans la limite de la durée de vie de l'AC |

C'est quand l'AC **fait confiance** au sujet ou au SAN fournis dans la CSR que naissent les abus : la mauvaise configuration ESC1 d'AD CS consiste précisément à accepter, pour un modèle d'authentification, le nom que le demandeur a choisi (chapitre 36).

## Où générer la clé

| Lieu de génération | Exemple | Ce qu'il faut savoir |
|---|---|---|
| Sur le serveur lui-même | Serveur web, contrôleur de domaine | Le cas normal : la clé ne quitte pas le serveur |
| Dans un HSM | Cachet, signature de code, AC | La CSR est produite par le HSM ; la clé n'existe que dedans |
| Dans la carte ou le token | Carte agent, token de signature | La puce génère la paire et signe la CSR |
| Dans le TPM | Certificat machine, Windows Hello | Avec l'attestation de clé, l'AC peut vérifier que la clé est bien dans un TPM |
| Par l'AC elle-même | Clé de confidentialité séquestrée | Pas de CSR du porteur : l'AC génère la paire, la séquestre et l'injecte dans le support |
| Sur l'appliance d'un éditeur | Pare-feu, équilibreur de charge | Vérifier que la clé est générée sur l'équipement et pas importée |
| Par un tiers, envoyée en PFX | Prestataire, collègue | À proscrire : quelqu'un d'autre a eu la clé |

## Les autres formats de demande

La CSR PKCS#10 est le format universel, mais les protocoles d'enrôlement l'enveloppent ou la remplacent :

| Format ou protocole | Rapport avec la CSR |
|---|---|
| SCEP | Transporte une CSR PKCS#10, avec un mot de passe de défi |
| EST | Transporte une CSR PKCS#10 en HTTPS, avec authentification du client |
| ACME | Le client envoie une CSR à l'étape de finalisation, après avoir prouvé qu'il contrôle le domaine |
| CMC (RFC 5272) | Enveloppe une CSR signée, éventuellement contresignée par un agent d'inscription ; c'est le format des demandes *au nom de* dans AD CS |
| CRMF (RFC 4211) | Format alternatif utilisé par le protocole CMP |

## Les pièges courants

- Oublier un nom dans le SAN : le certificat ne couvrira pas ce nom, même si le CN est correct.
- Générer une nouvelle CSR, puis importer le certificat sur un autre serveur que celui qui détient la clé : le certificat est inutilisable (« clé privée introuvable »).
- Réutiliser indéfiniment la même CSR à chaque renouvellement : la même clé sert pendant des années.
- Demander une clé trop courte ou un algorithme refusé par la politique : la demande est rejetée.
- Supprimer la demande en attente sur le serveur avant d'avoir installé le certificat : la clé privée part avec elle.
- Reprendre un vieux script qui crée une clé en P-256 (`prime256v1`) : c'est la valeur par défaut de beaucoup de modes d'emploi. La remplacer par P-384 (`secp384r1`) ou RSA 3072.

## L'enrôlement (enrollment)

L'enrôlement désigne le processus complet par lequel un utilisateur ou un équipement obtient son certificat. En entreprise, il peut être manuel ou automatique.

| Mécanisme | Rôle |
|---|---|
| Enrôlement manuel | Demande manuelle d'un certificat (console `certmgr.msc`, `certreq`, page web) |
| Auto-enrollment | Enrôlement automatique des postes et utilisateurs du domaine, activé par GPO |
| GPO | Stratégie de groupe Active Directory qui active l'auto-enrollment et déploie les racines |
| Intune / MDM | Déploiement de profils de certificats sur les appareils administrés |
| SCEP | Protocole d'enrôlement automatisé, ancien mais très répandu (équipements réseau, MDM) ; décrit seulement en 2020 par la RFC 8894 |
| NDES | Service Microsoft qui fait le pont entre SCEP et AD CS |
| EST | Protocole d'enrôlement sécurisé via TLS, successeur moderne de SCEP |
| ACME | Automatisation de la délivrance et du renouvellement (Let's Encrypt, step-ca) |
| PKCS via MDM | Le service de gestion génère ou demande le certificat et le pousse sur l'appareil |
| CMP | Protocole de gestion de certificats, fréquent dans l'industrie et les télécoms |

## Comment marche l'auto-enrollment AD CS

1. Une GPO active l'inscription automatique (`Configuration ordinateur` ou `utilisateur` › `Stratégies` › `Paramètres Windows` › `Paramètres de sécurité` › `Stratégies de clé publique` › *Client des services de certificats – Inscription automatique*).
2. Le poste lit dans Active Directory la liste des modèles publiés et ses permissions.
3. Pour chaque modèle où il a les droits **Enroll** et **Autoenroll**, il génère une clé et envoie une demande à l'AC émettrice.
4. L'AC délivre le certificat, qui est installé dans le bon magasin.
5. Le poste refait le tour périodiquement (toutes les 8 heures environ et à l'ouverture de session) et renouvelle les certificats proches de l'expiration.

Pour déclencher l'auto-enrollment sans attendre :

```powershell
gpupdate /force
certutil -pulse
```


## Comment marche l'enrôlement par Intune (SCEP)

Pour les appareils gérés par Intune (PC Entra ID, mobiles), le poste ne parle pas directement à AD CS :

1. Intune envoie à l'appareil un profil SCEP (sujet, usages, durée, adresse du serveur NDES) et un défi à usage unique.
2. L'appareil génère sa clé (de préférence dans le TPM) et envoie la demande à NDES, publié sur Internet via un proxy d'application.
3. Le connecteur de certificats Intune valide le défi auprès d'Intune.
4. NDES transmet la demande à AD CS, qui délivre le certificat.

Avec le mode **PKCS**, c'est le connecteur Intune qui demande le certificat à l'AC puis le pousse vers l'appareil (la clé est alors générée hors de l'appareil). Microsoft propose aussi une PKI managée dans le cloud (*Microsoft Cloud PKI*) qui évite de maintenir NDES.

**Ne pas oublier le SID.** Une AC qui reçoit une demande SCEP ne sait pas à quel compte AD elle correspond : elle ne peut pas ajouter l'extension SID toute seule. Sans elle, le contrôleur de domaine refuse le certificat (mapping fort, chapitre 36). Il faut donc :

- en **SCEP** : ajouter au profil un SAN de type **URI** qui contient la variable `{{OnPremisesSecurityIdentifier}}` ;
- en **PKCS** : activer l'ajout du SID sur le connecteur de certificats, dans une version de juin 2024 ou plus récente ;
- dans les deux cas, **réémettre** les certificats déjà déployés : le changement de profil ne corrige pas l'existant.

La marche à suivre est décrite par l'équipe Intune.[^intune-sid]

**Microsoft Cloud PKI : à choisir en connaissance de cause**[^cloudpki]

| Point | Détail |
|---|---|
| Architecture | Racine et émettrice dans le cloud, ou émettrice rattachée à une racine existante (*BYOCA*) |
| Clés des AC | RSA 2048, 3072 ou 4096, dans un HSM managé ; en version d'essai, la clé est logicielle et **ne peut pas être convertie** ensuite |
| Limite | Trois AC par tenant |
| Enrôlement | SCEP, pour les seuls appareils inscrits dans Intune |
| CRL | Valable 7 jours, republiée tous les 3,5 jours |
| Ce qu'elle ne fait pas | Certificats de serveurs, contrôleurs de domaine, équipements réseau : une autre PKI reste nécessaire |

## ACME : l'automatisation des certificats serveur

ACME (RFC 8555) automatise la délivrance des certificats TLS. Le client (certbot, win-acme, ou le serveur web lui-même) prouve qu'il contrôle le nom de domaine par un **défi** :

| Défi | Preuve |
|---|---|
| HTTP-01 | Publier un fichier précis sur `http://<domaine>/.well-known/acme-challenge/` |
| DNS-01 | Créer un enregistrement TXT `_acme-challenge.<domaine>` ; nécessaire pour un wildcard chez Let's Encrypt |
| TLS-ALPN-01 | Répondre avec un certificat spécial sur le port 443 |
| DNS-PERSIST-01 | Publier **une fois** un enregistrement TXT qui autorise un compte ACME précis ; plus de modification du DNS à chaque renouvellement. Adopté par le CA/Browser Forum fin 2025, en préparation chez Let's Encrypt |

**DNS-01 : le défi pratique qui ouvre une porte.** Le client a besoin d'un secret capable de modifier la zone DNS. Volé sur un serveur web, ce secret permet de détourner tout le domaine. Deux parades : déléguer `_acme-challenge` par un CNAME vers une zone dédiée, ou un secret limité à ce seul enregistrement. DNS-PERSIST-01 supprime ce secret, mais déplace le risque sur la **clé du compte ACME**, qui devient l'élément à protéger.[^dns-persist]

**Bien renouveler :**

- **ARI** (*ACME Renewal Information*, RFC 9773) : l'autorité indique au client quand renouveler. Lors d'une révocation massive, elle avance la date et les certificats sont remplacés avant la coupure.[^ari]
- Sans ARI, renouveler aux **deux tiers** de la durée de vie, jamais à intervalle fixe.
- Étaler les demandes par un délai aléatoire, et **vérifier le certificat réellement servi** : le cas classique est un fichier renouvelé, mais un service jamais rechargé.
- Surveiller les échecs, pas seulement les échéances : à 47 jours, trois semaines de panne silencieuse suffisent.

**ACME en interne.** AD CS ne parle pas ACME nativement ; step-ca, EJBCA ou Vault, si. On peut les rattacher à la racine de l'entreprise comme autorité dédiée aux serveurs.

[^intune-sid]: Microsoft, [Implementing strong mapping in Microsoft Intune certificates](https://techcommunity.microsoft.com/t5/intune-customer-success/support-tip-implementing-strong-mapping-in-microsoft-intune/ba-p/4053376).
[^cloudpki]: Microsoft Learn, [Microsoft Cloud PKI : vue d'ensemble](https://learn.microsoft.com/en-us/intune/intune-service/protect/microsoft-cloud-pki-overview).
[^dns-persist]: Let's Encrypt, [DNS-PERSIST-01](https://letsencrypt.org/2026/02/18/dns-persist-01), février 2026.
[^ari]: IETF, [RFC 9773 : ACME Renewal Information](https://www.rfc-editor.org/rfc/rfc9773.html), 2025.
