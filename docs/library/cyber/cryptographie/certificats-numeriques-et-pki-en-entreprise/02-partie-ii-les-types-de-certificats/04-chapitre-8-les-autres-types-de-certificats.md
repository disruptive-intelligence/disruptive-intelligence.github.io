---
title: Chapitre 8 — Les autres types de certificats
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

| Type de certificat | Utilisation |
|---|---|
| Code Signing | Signer des exécutables, logiciels, pilotes ou scripts |
| S/MIME Signing | Signer des mails |
| S/MIME Encryption | Chiffrer des mails |
| Smart Card Logon | Ouvrir une session avec une carte à puce ou un token compatible |
| Domain Controller / Kerberos Authentication | Authentification et services sécurisés des contrôleurs de domaine (PKINIT, LDAPS) |
| Root CA | Ancre de confiance d'une infrastructure de certification |
| Intermediate CA | Délivrance d'autres certificats selon sa politique |
| OCSP Signing | Signer les réponses de vérification du statut des certificats |
| Time Stamping | Signer des preuves d'horodatage |
| Cachet électronique (eSeal) | Attester l'origine et l'intégrité de données d'une **organisation** (et non d'une personne) |
| Device Attestation | Attester certaines propriétés de sécurité d'un équipement ou d'une clé |
| Certificat IoT | Authentifier un objet connecté |
| Certificat applicatif | Authentifier une application ou un service (principal de service Entra ID, compte de service) |
| Agent d'inscription (Enrollment Agent) | Demander des certificats **au nom d'autres utilisateurs** (bureau d'enrôlement des cartes à puce) |
| Agent de récupération de clés (KRA) | Récupérer les clés de chiffrement archivées |
| EFS / Recovery Agent EFS | Chiffrer des fichiers avec EFS, et les récupérer |

## Zoom : la signature de code

La signature de code garantit qu'un exécutable, un pilote ou un script provient bien de son éditeur et n'a pas été modifié. Windows s'en sert partout :

- **SmartScreen** et l'avertissement « Éditeur inconnu » à l'ouverture d'un programme téléchargé ;
- **pilotes** : Windows 64 bits refuse de charger un pilote noyau non signé par Microsoft ;
- **PowerShell** : la stratégie d'exécution `AllSigned` n'exécute que les scripts signés par un éditeur approuvé (magasin *Trusted Publishers*) ;
- **WDAC / App Control for Business** et **AppLocker** : autoriser un logiciel selon son éditeur plutôt que selon son chemin ;
- **mises à jour** : les fichiers distribués par Windows Update et WSUS sont signés par Microsoft (voir [Mises à jour Windows et WSUS](../../../vulnerabilites/mises-a-jour-windows-et-wsus.md)).

Pour vérifier la signature d'un fichier :

```powershell
Get-AuthenticodeSignature .\setup.exe | Format-List
```


En investigation, la signature est un indice, pas une preuve d'innocuité : des attaquants volent des certificats de signature de code, en achètent sous de fausses identités ou chargent des **pilotes signés mais vulnérables** (*Bring Your Own Vulnerable Driver*). Microsoft tient une liste de blocage de pilotes vulnérables pour ce cas.

## Zoom : le certificat autosigné

Un certificat **autosigné** est signé avec sa propre clé privée : le sujet et l'émetteur sont identiques. Une AC racine est toujours autosignée, mais elle est digne de confiance parce qu'elle a été **explicitement installée** dans le magasin des autorités racines.

Un serveur web autosigné, en revanche, ne prouve rien : n'importe qui peut fabriquer un certificat autosigné au nom de `intranet.entreprise.fr`. Habituer les utilisateurs à cliquer sur « Continuer malgré l'avertissement » les prépare à accepter le certificat d'un attaquant. Pour les besoins internes, on délivre plutôt un certificat par la PKI de l'entreprise.

---
