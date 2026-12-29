---
title: "Analyser un mail, une pièce jointe ou un lien"
cours:
  - library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/index.md
besoin: "Analyser un mail, une pièce jointe ou un lien sans sandbox"
---
# Analyser un mail, une pièce jointe ou un lien

Sans sandbox ni rétro-ingénierie : on observe **sans ouvrir**, puis on décide.

!!! warning "Avant de commencer"
    - Ne jamais ouvrir l'objet sur son poste, ni sur celui de la victime.
    - En ligne, chercher le **hash** : un fichier déposé sur VirusTotal n'est plus confidentiel.
    - Retirer l'adresse de la victime d'un lien avant de le chercher.

## Le mail

- [ ] Récupéré **en pièce jointe** (`.eml`, `.msg`), pas transféré
- [ ] Attendu par l'utilisateur ?
- [ ] `From` et `Reply-To` : même domaine ?
- [ ] `Return-Path` et premier `Received` ajouté par nos serveurs : cohérents ?
- [ ] `Authentication-Results` : SPF, DKIM, DMARC
- [ ] Ce qui est demandé : mot de passe, argent, code, appel, commande à coller

DMARC en `pass` prouve le domaine, pas l'intention : un compte piraté passe tous les contrôles.
Détail : [Analyser un e-mail](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/03-chapitre-15-analyser-un-e-mail.md).

## Le fichier

Empreinte, à chercher dans l'EDR puis sur VirusTotal :

```powershell
Get-FileHash .\fichier.suspect -Algorithm SHA256
```

Origine du téléchargement :

```powershell
Get-Content .\fichier.suspect -Stream Zone.Identifier
```

Signature :

```powershell
Get-AuthenticodeSignature .\fichier.suspect | Select-Object Status, @{n='Editeur';e={$_.SignerCertificate.Subject}}
```

Type réel, d'après les premiers octets :

```powershell
Format-Hex .\fichier.suspect | Select-Object -First 2
```

`MZ` = exécutable · `PK` = ZIP ou Office récent · `%PDF` = PDF · `D0 CF 11 E0` = ancien Office ou MSI.
Détail : [Analyser un fichier suspect](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/02-chapitre-14-analyser-un-fichier-suspect.md).

## La pièce jointe

Lister une archive, ou un document Office récent, sans l'extraire :

```powershell
tar -tf .\piece.zip
```

Chercher un modèle distant dans un document Word :

```powershell
tar -xOf .\rapport.docx word/_rels/settings.xml.rels
```

Lire un HTML ou un SVG comme du texte :

```powershell
Select-String -Path .\piece.txt -Pattern 'http','action=','password','atob','eval','window.location','<script'
```

Lire la cible d'un raccourci sans le lancer :

```powershell
$l = (New-Object -ComObject WScript.Shell).CreateShortcut('C:\Analyse\facture.lnk'); $l.TargetPath; $l.Arguments
```

Détail : [Analyser une pièce jointe](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/04-chapitre-16-analyser-une-piece-jointe.md).

## Le lien

- [ ] Vrai domaine : juste avant la première barre oblique
- [ ] Lien réécrit par la messagerie : décodé
- [ ] urlscan.io : **recherche** d'abord, analyse en *Private* ensuite
- [ ] Âge du domaine : moins de 30 jours, signal fort
- [ ] Qui l'a ouvert ici ? Proxy, DNS, EDR

Retrouver l'adresse d'origine :

```powershell
[uri]::UnescapeDataString('https%3A%2F%2Fportail.example%2Fdoc%3Fid%3D12')
```

Date de création du domaine :

```powershell
(Invoke-RestMethod https://rdap.org/domain/example.com).events | Select-Object eventAction, eventDate
```

Détail : [Analyser un lien, un domaine, une IP](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/05-chapitre-17-analyser-un-lien-un-domaine-une-ip.md).

## La commande encodée

Décoder **sans exécuter**. Ne coller que la chaîne, entre apostrophes :

```powershell
[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String('VwByAGkAdABlAC0ASABvAHMAdAAgACIARQB4AGUAcgBjAGkAYwBlACAAOgAgAGEAdQBjAHUAbgAgAGQAYQBuAGcAZQByACAAaQBjAGkAIgA='))
```

Relever trois choses : l'adresse contactée, le fichier écrit, la persistance créée.
Détail : [Décoder une commande suspecte](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/06-chapitre-18-decoder-une-commande-suspecte.md).

## Cas concrets

??? question "La pièce jointe est une archive avec le mot de passe écrit dans le mail"

    Signal fort : le mot de passe empêche l'analyse automatique. Lister le contenu, et traiter comme
    malveillant si l'archive contient un `.lnk`, un `.js`, un `.exe` ou un `.iso`.

??? question "VirusTotal ne connaît pas le hash"

    Inconnu ne veut pas dire sain. Fichier non signé et reçu par mail : le traiter comme malveillant, et
    demander une analyse à l'éditeur de l'antivirus ou de l'EDR.

??? question "L'utilisateur dit : « j'ai mis mon mot de passe, mais ça n'a pas marché »"

    Le mot de passe est parti. Révoquer les sessions et réinitialiser **avant** d'analyser la page :
    [procédure complète](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-32-lutilisateur-a-clique-ou-saisi-son-mot-de-passe).

??? question "Le PDF ne contient qu'un QR code"

    L'attaque vise le téléphone, hors des protections du poste. Lire l'adresse avec un outil hors ligne qui
    l'affiche sans l'ouvrir, puis la traiter comme un lien.

## Vue d'ensemble : conclure

| Constat | Décision |
|---|---|
| Hash connu malveillant, ou type réel différent de l'extension | Vrai positif |
| Page de connexion d'une marque sur un domaine sans rapport | Vrai positif, chercher les clics |
| Macro à démarrage automatique, qui lance un programme et contient une adresse web | Vrai positif |
| Inconnu partout, non signé, reçu par mail | Traiter comme malveillant, demander une analyse |
| Signé par l'éditeur attendu, répandu, emplacement normal | Faux positif probable, à confirmer |
| Exécuté **et** inconnu partout | S'arrêter, isoler, [demander de l’aide](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/07-chapitre-19-savoir-s-arreter.md) |

*D'après mon cours [Traiter les alertes de sécurité au quotidien](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/index.md).*
