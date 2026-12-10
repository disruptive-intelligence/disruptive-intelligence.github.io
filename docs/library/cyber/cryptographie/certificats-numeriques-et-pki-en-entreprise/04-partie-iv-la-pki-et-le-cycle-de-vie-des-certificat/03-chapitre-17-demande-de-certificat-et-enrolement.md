---
title: Chapitre 17 — Demande de certificat et enrôlement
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


## L'enrôlement (enrollment)

L'enrôlement désigne le processus complet par lequel un utilisateur ou un équipement obtient son certificat. En entreprise, il peut être manuel ou automatique.

| Mécanisme | Rôle |
|---|---|
| Enrôlement manuel | Demande manuelle d'un certificat (console `certmgr.msc`, `certreq`, page web) |
| Auto-enrollment | Enrôlement automatique des postes et utilisateurs du domaine, activé par GPO |
| GPO | Stratégie de groupe Active Directory qui active l'auto-enrollment et déploie les racines |
| Intune / MDM | Déploiement de profils de certificats sur les appareils administrés |
| SCEP | Protocole d'enrôlement automatisé, ancien mais très répandu (équipements réseau, MDM) |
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

## ACME : l'automatisation des certificats serveur

ACME (RFC 8555) automatise la délivrance des certificats TLS. Le client (certbot, win-acme, ou le serveur web lui-même) prouve qu'il contrôle le nom de domaine par un **défi** :

| Défi | Preuve |
|---|---|
| HTTP-01 | Publier un fichier précis sur `http://<domaine>/.well-known/acme-challenge/` |
| DNS-01 | Créer un enregistrement TXT `_acme-challenge.<domaine>` (seul moyen d'obtenir un wildcard) |
| TLS-ALPN-01 | Répondre avec un certificat spécial sur le port 443 |

Le renouvellement devient automatique, ce qui est indispensable avec des certificats de quelques semaines.
