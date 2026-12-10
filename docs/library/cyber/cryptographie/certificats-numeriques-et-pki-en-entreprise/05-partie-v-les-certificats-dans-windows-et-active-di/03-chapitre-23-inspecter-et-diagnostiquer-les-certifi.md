---
title: Chapitre 23 — Inspecter et diagnostiquer les certificats sous Windows
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie V — Les certificats dans Windows et active directory
  - index.md
---

## Les consoles

Avec `Windows + R` :

| Commande | Ce qu'elle ouvre |
|---|---|
| `certmgr.msc` | Certificats de l'utilisateur courant |
| `certlm.msc` | Certificats de l'ordinateur (droits administrateur) |
| `mmc.exe` | Console générique, dans laquelle on ajoute le composant *Certificats* (pour un compte de service, par exemple) |
| `certtmpl.msc` | Gestion des modèles de certificats (administrateurs de la PKI) |
| `certsrv.msc` | Administration de l'autorité de certification |
| `pkiview.msc` | État de toute la PKI d'entreprise : AC, CRL, AIA et leurs dates d'expiration |
| `tpm.msc` | Gestion et état du TPM |

En ouvrant un certificat (double-clic), trois onglets répondent aux questions du chapitre 4 :

- **Général** : titulaire, émetteur, période de validité, usages ; la mention *« Vous disposez d'une clé privée correspondant à ce certificat »* ;
- **Détails** : tous les champs et extensions (SAN, KU, EKU, CDP, AIA, empreinte) ;
- **Chemin d'accès de certification** : la chaîne jusqu'à la racine, et l'état de chaque maillon.

La mention de clé privée indique qu'une clé associée est **référencée**. Elle ne signifie pas que la clé est exportable, ni que toutes les applications ont le droit de l'utiliser.

## PowerShell

Le lecteur `Cert:` de PowerShell expose les magasins comme des dossiers.

Afficher les certificats personnels de l'utilisateur :

```powershell
Get-ChildItem Cert:\CurrentUser\My
```


Afficher les certificats personnels du poste :

```powershell
Get-ChildItem Cert:\LocalMachine\My
```


Afficher les principales informations :

```powershell
Get-ChildItem Cert:\LocalMachine\My |
    Select-Object Subject, Issuer, NotAfter,
                  Thumbprint, HasPrivateKey
```


Lister les certificats qui expirent dans les 30 prochains jours :

```powershell
Get-ChildItem Cert:\LocalMachine\My -ExpiringInDays 30
```


Afficher les usages (EKU) et les noms (SAN) d'un certificat :

```powershell
$c = Get-ChildItem Cert:\CurrentUser\My | Select-Object -First 1
$c.EnhancedKeyUsageList
$c.DnsNameList
```


Vérifier la présence et l'état du TPM :

```powershell
Get-Tpm
```


## certutil

Consulter les certificats et informations cryptographiques de l'utilisateur :

```powershell
certutil -user -store My
```


Consulter les certificats machine :

```powershell
certutil -store My
```


Consulter les informations d'une carte à puce ou d'un token compatible (peut déclencher une demande de PIN) :

```powershell
certutil -scinfo
```


Vérifier toute la chaîne d'un certificat **et** télécharger réellement ses CRL et réponses OCSP : c'est la commande de diagnostic la plus utile, elle montre quel maillon échoue et pourquoi.

```powershell
certutil -verify -urlfetch .\certificat.cer
```


## Le journal CAPI2

Windows journalise chaque construction et vérification de chaîne dans le journal **Microsoft-Windows-CAPI2/Operational** (Observateur d'événements › Journaux des applications et des services › Microsoft › Windows › CAPI2). Il est **désactivé par défaut** car très bavard ; on l'active le temps d'un diagnostic :

```powershell
wevtutil sl Microsoft-Windows-CAPI2/Operational /e:true
```


| Event ID | Contenu |
|---|---|
| 11 | Construction de la chaîne (*Build Chain*) : chaque certificat trouvé, les erreurs |
| 30 | Vérification de la politique de la chaîne (*Verify Chain Policy*) : SSL, authentification… |
| 53 | Vérification de révocation |
| 90 | Objets X.509 manipulés (le détail des certificats) |

Les événements d'erreur affichent le code exact (`CERT_E_UNTRUSTEDROOT`, `CRYPT_E_REVOCATION_OFFLINE`…), bien plus précis que le message vu par l'utilisateur. Le cours [Analyse des journaux d'événements Windows (Event Logs)](../../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md) détaille la lecture de l'Observateur d'événements.

Les journaux **Microsoft-Windows-CertificateServicesClient-Lifecycle-System** et **-User** retracent, eux, l'installation, le renouvellement et l'expiration des certificats d'auto-enrollment.

!!! warning "Inspecter n'est pas modifier"
    Ces commandes servent à l'inspection et au diagnostic. Certaines nécessitent des droits particuliers. Sur un poste
    professionnel, on respecte les règles du service informatique : on n'exporte ni ne modifie de clé sans autorisation.
