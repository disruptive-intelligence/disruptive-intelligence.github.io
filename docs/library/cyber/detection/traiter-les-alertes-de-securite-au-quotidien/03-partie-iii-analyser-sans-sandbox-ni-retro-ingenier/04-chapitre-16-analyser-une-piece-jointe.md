---
title: Chapitre 16 — Analyser une pièce jointe
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

## Le type dit presque tout

| Extension | Risque | Première manipulation |
|---|---|---|
| `.exe`, `.scr`, `.msi`, `.bat`, `.cmd`, `.ps1`, `.vbs`, `.js`, `.hta` | Exécution directe | Presque jamais légitime par mail : malveillant jusqu'à preuve du contraire |
| `.lnk`, `.url` | Raccourci qui lance une commande | Lire la cible, sans ouvrir |
| `.html`, `.htm`, `.svg` | Fausse page de connexion ou script | Lire comme du **texte** |
| `.zip`, `.rar`, `.7z` | Masque le contenu, surtout avec mot de passe | Lister sans extraire |
| `.iso`, `.img`, `.vhd` | Se monte comme un disque, contourne des contrôles | Ne pas double-cliquer |
| `.docm`, `.xlsm`, `.doc`, `.xls` | Macros | `olevba` |
| `.docx`, `.xlsx` | Lien, QR code, modèle distant | Lister les relations |
| `.pdf` | Lien ou QR code le plus souvent | `pdfid`, relever les liens |
| `.one` | Fichier incorporé derrière un faux bouton | Ne pas ouvrir |

## Archive : lister sans extraire

`tar` est fourni avec Windows et lit les ZIP :

```powershell
tar -tf .\facture.zip
```


- Un seul fichier `.lnk`, `.js` ou `.iso` à l'intérieur : malveillant.
- **Mot de passe donné dans le mail** : il empêche l'analyse automatique. C'est un signal fort.

## Page HTML ou SVG : lire le texte

Ne pas double-cliquer. Copier, renommer en `.txt`, et chercher :

```powershell
Select-String -Path .\piece.txt -Pattern 'http','action=','password','atob','eval','unescape','window.location','<script' |
  Select-Object LineNumber, @{n='Extrait';e={ $t=$_.Line.Trim(); $t.Substring(0, [Math]::Min(150, $t.Length)) }}
```


| Trouvé | Sens |
|---|---|
| `<form … action="https://…">` | Le mot de passe est envoyé à cette adresse : **voilà l'IOC** |
| `atob(`, `unescape(`, `eval(` | Contenu caché, décodé à l'ouverture |
| `window.location` | Redirection vers une autre page |
| L'adresse mail de la victime | Attaque ciblée ou personnalisée |

Un SVG est une image **écrite en texte**, qui peut contenir du script. Une image `.svg` avec une balise `<script>` n'a rien à faire dans un mail.

## Document Office

Un `.docx` est une archive ZIP : on peut lire ce qu'il contient sans Word.

```powershell
tar -tf .\rapport.docx                                   # vbaProject.bin = macros
tar -xOf .\rapport.docx word/_rels/settings.xml.rels     # modèle distant ?
tar -xOf .\rapport.docx word/_rels/document.xml.rels     # liens externes
```


- `vbaProject.bin` : le document contient des macros.
- `TargetMode="External"` vers un `.dotm` ou une adresse inconnue : le document va chercher un modèle sur Internet à l'ouverture.

Si `oletools` est disponible dans la machine d'analyse :

```text
oleid  fichier.docm      résumé : macros, chiffrement, liens externes
olevba fichier.docm      code des macros et mots suspects
```


| Dans la sortie d'`olevba` | Sens |
|---|---|
| `AutoExec` : `AutoOpen`, `Document_Open`, `Workbook_Open` | S'exécute dès l'ouverture |
| `Suspicious` : `Shell`, `CreateObject`, `WScript.Shell` | Lance un programme |
| `IOC` | Adresses et fichiers trouvés |
| `Base64 String`, `Hex String` | Contenu masqué |

**Démarrage automatique + lancement d'un programme + adresse web = malveillant.** Inutile de comprendre chaque ligne.

Les macros des fichiers portant la marque du web sont bloquées par défaut.[^c16-motw] La question à poser à l'utilisateur est donc : « avez-vous débloqué le fichier ou cliqué sur Activer ? ».

## PDF

```text
pdfid.py fichier.pdf                      compte les éléments sensibles
pdf-parser.py --search URI fichier.pdf    affiche les liens
```


| Élément | Sens |
|---|---|
| `/URI` | Lien : le cas le plus courant |
| `/JavaScript`, `/JS` | Script : rare et suspect dans une facture |
| `/OpenAction`, `/AA` | Action à l'ouverture |
| `/EmbeddedFile`, `/Launch` | Fichier incorporé, lancement de programme |

Un PDF qui ne contient qu'une image et un **QR code** déplace l'attaque vers le téléphone, hors des protections du poste. Lire le QR code avec un outil hors ligne qui **affiche** l'adresse sans l'ouvrir.

## Raccourci `.lnk`

```powershell
$l = (New-Object -ComObject WScript.Shell).CreateShortcut('C:\Analyse\entree\facture.lnk')
$l.TargetPath; $l.Arguments; $l.IconLocation
```


La commande lit le raccourci sans le lancer. Une cible `powershell.exe`, `mshta.exe` ou `cmd.exe` avec une icône de PDF : malveillant.

[^c16-motw]: Microsoft, [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
