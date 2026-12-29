---
title: Chapitre 14 — Analyser un fichier suspect
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

Cinq minutes, six vérifications.

## 1. Le hash

```powershell
Get-FileHash .\fichier.suspect -Algorithm SHA256
```


Le chercher dans l'EDR, puis sur VirusTotal et MalwareBazaar.[^c14-bazaar] Regarder **la date de première analyse** et le nom des familles, pas seulement le score. Mode d'emploi détaillé : [VirusTotal](../../../outils/virustotal.md).

## 2. L'origine

```powershell
Get-Content .\fichier.suspect -Stream Zone.Identifier
```


## 3. La signature

```powershell
Get-AuthenticodeSignature .\fichier.suspect |
  Select-Object Status, @{n='Editeur';e={$_.SignerCertificate.Subject}}
```


| Résultat | Lecture |
|---|---|
| `Valid`, éditeur attendu | Rassurant, pas suffisant |
| `Valid`, éditeur inconnu ou sans rapport | Suspect : certificat volé ou acheté |
| `HashMismatch` | Fichier **modifié après signature** : très suspect |
| `NotSigned` | Fréquent pour un petit outil interne, anormal pour un grand éditeur |

## 4. Le type réel

Les premiers octets ne mentent pas, l'extension oui.

```powershell
Format-Hex .\fichier.suspect | Select-Object -First 2
```


| Premiers octets | Affichage | Type réel |
|---|---|---|
| `4D 5A` | `MZ` | Exécutable Windows (`.exe`, `.dll`, `.scr`) |
| `50 4B 03 04` | `PK` | ZIP, et aussi `.docx`, `.xlsx`, `.jar` |
| `D0 CF 11 E0` | illisible | Ancien Office, `.msi`, `.msg` |
| `25 50 44 46` | `%PDF` | PDF |
| `52 61 72 21` | `Rar!` | RAR |
| `37 7A BC AF` | `7z` | 7-Zip |
| `4C 00 00 00` | `L` | Raccourci `.lnk` |

Un fichier `facture.pdf` qui commence par `MZ` est un exécutable déguisé : le verdict est fait.

## 5. Le nom

- Double extension : `facture.pdf.exe`.
- Beaucoup d'espaces avant la vraie extension.
- Caractère invisible qui inverse le texte (U+202E) : un fichier qui se termine en réalité par `fdp.exe` s'affiche `annexeexe.pdf`.
- Nom système au mauvais endroit : `C:\Users\Public\svchost.exe`.

## 6. La cohérence

- Un « Adobe Reader » de 300 Ko n'est pas Adobe Reader.
- Un fichier de 700 Mo rempli de zéros cherche à dépasser la taille maximale analysée.
- Une facture créée il y a trois ans, reçue ce matin, mérite une question.

## Interpréter

| Constat | Décision |
|---|---|
| Hash connu malveillant, famille précise | Vrai positif. Passer à l'exécution (chapitre 9) |
| Type réel différent de l'extension | Vrai positif |
| Signé par l'éditeur attendu, répandu, emplacement normal | Probable faux positif : confirmer avec l'éditeur |
| Inconnu partout, non signé, arrivé par mail | Traiter comme malveillant, demander une analyse |
| Outil interne non signé | Faire confirmer par son auteur, puis autoriser le hash |

[^c14-bazaar]: abuse.ch, [MalwareBazaar](https://bazaar.abuse.ch/browse/)
