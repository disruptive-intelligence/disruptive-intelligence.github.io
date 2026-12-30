---
title: Chapitre 8 — Le système de fichiers
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 8.1 La table des fichiers

La **MFT** est elle-même un fichier, nommé `$MFT`, invisible dans l'explorateur. Elle contient une fiche de 1 024 octets par fichier ou dossier. Chaque fiche porte un **numéro d'entrée** et un **numéro de séquence** ; le second augmente quand la fiche est réutilisée. Le couple des deux identifie donc un fichier précis, même après suppression.

Une fiche se compose d'**attributs**. Trois suffisent pour enquêter.

```mermaid
flowchart TB
    F["Une fiche de la MFT<br/>entrée 84213, séquence 3"] --> SI["$STANDARD_INFORMATION (0x10)<br/>4 dates, celles que Windows affiche"]
    F --> FN["$FILE_NAME (0x30)<br/>nom, dossier parent, 4 autres dates"]
    F --> DA["$DATA (0x80)<br/>le contenu, ou l'endroit où il se trouve"]
    DA --> ADS["Flux secondaires éventuels<br/>par exemple Zone.Identifier"]
```


Le détail qui change tout est que les dates existent **en double**. Celles de `$STANDARD_INFORMATION`, notées 0x10, sont affichées par l'explorateur et modifiables par n'importe quel programme. Celles de `$FILE_NAME`, notées 0x30, sont tenues par le noyau et bien plus difficiles à falsifier. Leur comparaison révèle les dates truquées.

## 8.2 Les quatre dates, et ce qui les change

Chaque jeu contient quatre dates : création, dernière modification du contenu, dernier changement de la fiche, dernier accès. On parle de dates MACB, pour *Modified, Accessed, Changed, Born*. Leur évolution obéit à des règles qu'il faut connaître, car elles contredisent parfois l'intuition.

| Action | Création | Modification | Lecture à faire |
|---|---|---|---|
| Nouveau fichier | Maintenant | Maintenant | Les deux dates sont égales |
| Modification du contenu | Inchangée | Maintenant | Modification postérieure à la création |
| **Copie** | **Maintenant** | **Conservée** | Création postérieure à la modification |
| Déplacement sur le même volume | Inchangée | Inchangée | Seule la fiche change |
| Renommage | Inchangée | Inchangée | Visible dans le journal USN |
| Extraction d'une archive | Selon l'outil | Souvent celle de l'archive | À interpréter avec prudence |

La troisième ligne est la plus utile. Un fichier dont la date de création est postérieure à sa date de modification n'a rien d'impossible : il a été **copié** sur ce volume. La date de création dit alors quand il y est arrivé, et la date de modification ce qu'il vaut depuis l'origine. On peut le vérifier en dix secondes en copiant n'importe quel fichier.

La date de dernier accès est, elle, peu fiable. Windows peut la mettre à jour avec retard ou pas du tout, selon la configuration et la taille du volume. On ne fonde pas une conclusion dessus.

## 8.3 Manipulation : lire la MFT

Sur la station, transformer la table en fichier CSV.

```powershell
$brut   = 'D:\Affaires\2026-001_MAJFACTURE\01_brut\Preuves\kape'
$sortie = 'D:\Affaires\2026-001_MAJFACTURE\02_traite'
cd C:\Outils\EZ\net10
.\MFTECmd.exe -f "$brut\C\`$MFT" --csv $sortie --csvf mft.csv --at
```


Ici, on utilise des guillemets doubles parce que le chemin contient une variable. Le signe dollar de `$MFT` est donc protégé par un accent grave. L'option `--at` demande d'écrire toutes les dates 0x30 ; sans elle, l'outil ne les affiche que si elles diffèrent des dates 0x10, et une case vide signifie « identique ».

Ouvrir `mft.csv` dans **Timeline Explorer**. La table compte plusieurs centaines de milliers de lignes, ce qui est normal. Dans la ligne de filtre, sous l'en-tête, saisir `majfacture` dans la colonne du nom. On doit trouver au moins :

- l'archive `maj_facturation.zip`, passée par la corbeille sous un autre nom ;
- `majfacture.exe` dans les téléchargements ;
- `majfacture.exe` dans `ProgramData\MajFacture`, avec une date de création en **2019** ;
- `trace.txt`, écrit par la commande PowerShell encodée.

Chercher aussi `envoi.zip`. S'il apparaît avec `InUse` à faux, sa fiche a survécu à la suppression. S'il n'apparaît pas, la fiche a déjà été réutilisée : on le retrouvera autrement.

## 8.4 Démasquer les dates falsifiées

Regarder de près la ligne du programme de `ProgramData`. La colonne de création 0x10 indique 2019, la colonne 0x30 indique le jour de l'exercice. Aucun fonctionnement normal ne produit cet écart : un fichier ne peut pas avoir été créé sur ce volume en 2019, alors que sa fiche a été ouverte en 2026 et que Windows lui-même n'était pas installé.

L'outil signale ce cas dans une colonne nommée `SI<FN`.[^c8-mft] Une autre colonne, `uSecZeros`, indique que les fractions de seconde sont à zéro. NTFS date à 100 nanosecondes près ; une date qui tombe exactement sur la seconde a donc souvent été écrite par un programme. Notre date de 2019 déclenche les deux.

Ces deux indices ont des explications innocentes, et il faut les connaître avant de crier à la falsification. Un installateur ou un logiciel d'archivage restitue souvent les dates d'origine des fichiers, ce qui crée le même écart. On regarde donc le contexte : un seul fichier, dans un dossier créé le jour même, et lancé au démarrage, ne ressemble pas à une installation ordinaire.

Un attaquant soigneux peut aussi tromper les dates 0x30, par exemple en déplaçant le fichier après avoir modifié ses dates. L'absence d'écart ne garantit donc rien. Restent alors le journal USN, le Prefetch et l'événement 2 de Sysmon, qui enregistre le changement de date au moment où il se produit.

## 8.5 Les petits fichiers vivent dans la table

Quand un fichier est très petit, quelques centaines d'octets, NTFS range son contenu directement dans la fiche. On dit que ses données sont **résidentes**. Conséquence remarquable : après suppression, le contenu reste lisible tant que la fiche n'est pas réutilisée, même sur un SSD où l'espace libéré est vite effacé.

```powershell
.\MFTECmd.exe -f "$brut\C\`$MFT" --csv $sortie --csvf mft_residents.csv --dr
```


L'option `--dr` extrait tous ces petits contenus dans un dossier `Resident`. Y chercher `trace.txt` et les trois fichiers de contrats. Si l'on avait supprimé `tarifs_2026.txt`, on aurait de bonnes chances d'en relire le texte ici.

## 8.6 D'où vient ce fichier : la marque du web

Un fichier NTFS peut contenir plusieurs **flux** de données. Le flux principal est le contenu ; les autres ne se voient pas dans l'explorateur. Les navigateurs s'en servent pour noter l'origine d'un téléchargement, dans un flux nommé `Zone.Identifier`. On l'appelle la *marque du web*.

```powershell
Get-Item .\majfacture.exe -Stream *
Get-Content .\majfacture.exe -Stream Zone.Identifier
```


Le résultat a cette forme.

```text
[ZoneTransfer]
ZoneId=3
ReferrerUrl=http://ADRESSE_DE_STATION:8080/
HostUrl=http://ADRESSE_DE_STATION:8080/maj_facturation.zip
```


`ZoneId=3` signifie « Internet ». `HostUrl` donne l'adresse exacte du téléchargement : on vient de répondre à la deuxième question de l'enquête. L'explorateur recopie la marque sur les fichiers extraits, avec le chemin de l'archive à la place de l'adresse. On peut donc remonter du programme à l'archive, puis de l'archive au site. Mieux encore, une copie ordinaire conserve les flux : le programme caché dans `ProgramData` porte probablement encore sa marque.

Dans le CSV de la MFT, ces informations apparaissent dans les lignes dont le nom se termine par `:Zone.Identifier`, colonne `ZoneIdContents`. Filtrer cette colonne sur `http` donne d'un coup tous les téléchargements encore présents. C'est un excellent premier geste sur n'importe quel poste.

L'absence de marque ne prouve rien. Une clé USB formatée autrement qu'en NTFS, certains outils d'extraction et la plupart des téléchargements en ligne de commande n'en laissent pas.

## 8.7 Le journal USN : le film des changements

La MFT est une photographie. Le journal **USN** est un film : il note chaque création, modification, renommage et suppression, dans l'ordre. Il se trouve dans `C:\$Extend\$UsnJrnl`, dans un flux nommé `$J`. Sa taille est limitée, si bien qu'il couvre de quelques jours à quelques semaines selon l'activité.[^c8-usn]

```powershell
.\MFTECmd.exe -f "$brut\C\`$Extend\`$J" -m "$brut\C\`$MFT" --csv $sortie --csvf usn.csv
```


L'option `-m` fournit la MFT, ce qui permet à l'outil de retrouver le chemin complet, y compris pour des dossiers disparus depuis. Le nom exact du fichier collecté peut varier selon l'outil de collecte ; un tour dans le dossier `$Extend` suffit à le trouver.

Filtrer sur `envoi.zip`. On doit lire une petite histoire en quelques lignes : création du fichier, ajout de données, fermeture, puis suppression. Nous avions effacé cette archive ; son nom, son heure de création et son heure de suppression sont pourtant là.

Les raisons les plus utiles sont les suivantes.

| Raison dans le journal | Signification |
|---|---|
| `FileCreate` | Fichier créé |
| `DataExtend`, `DataOverwrite` | Contenu ajouté, contenu réécrit |
| `RenameOldName`, `RenameNewName` | Ancien nom, puis nouveau nom |
| `StreamChange` | Un flux secondaire a changé, par exemple la marque du web |
| `BasicInfoChange` | Dates ou attributs modifiés |
| `FileDelete` | Fichier supprimé |

Filtrer maintenant sur `majfacture.exe` et repérer un `BasicInfoChange` isolé, quelques minutes après la copie dans `ProgramData`. C'est l'instant où les dates ont été falsifiées. L'attaquant a modifié la photographie, pas le film.

## 8.8 La corbeille

Un fichier envoyé à la corbeille n'est pas supprimé : il est déplacé dans `C:\$Recycle.Bin\<SID>\` et renommé. Windows crée deux fichiers. Celui qui commence par `$R` contient les données. Celui qui commence par `$I` contient le chemin d'origine, la taille et la date de suppression. Le nom du dossier donne le SID, donc le compte.

```powershell
.\RBCmd.exe -d "$brut\C\`$Recycle.Bin" --csv $sortie --csvf corbeille.csv
```


On y retrouve `maj_facturation.zip`, son emplacement d'origine et l'heure. En revanche, `envoi.zip` n'y est pas : `Remove-Item` supprime directement, sans passer par la corbeille. Cette différence renseigne sur la façon d'agir. Une corbeille remplie évoque une action à la souris ; une suppression sans corbeille évoque une commande ou un programme, ou la touche Maj.

## 8.9 Et le contenu des fichiers supprimés ?

Pour un fichier trop grand pour tenir dans la MFT, le contenu se trouvait dans des blocs du disque, désormais libres. Un disque magnétique les garde tant que rien ne les recouvre, et des outils comme Autopsy ou PhotoRec peuvent les retrouver.

Sur un SSD, Windows prévient le disque que ces blocs ne servent plus. Le contrôleur les efface de lui-même, et rend des zéros à la lecture, souvent en quelques secondes ou minutes. On ne promet donc jamais de récupérer un fichier supprimé sur un SSD. En revanche, on peut presque toujours prouver qu'il a **existé**, avec son nom, sa taille et ses dates.

![Barrette de circuit imprimé verte portant quatre grosses puces noires](../../../../assets/forensic-windows-par-la-pratique-ssd-nvme.webp)

*Un SSD au format M.2. Le contrôleur décide seul du moment où il efface les blocs libérés. Image : User5515, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:1TB_2280_NVME_SSD.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

## 8.10 Ce que cela prouve

| On observe | On peut écrire | On ne peut pas écrire |
|---|---|---|
| Une fiche MFT pour `majfacture.exe` | Le fichier était présent à cet emplacement | Il a été lancé |
| 0x10 en 2019, 0x30 en 2026 | Les dates affichées ne correspondent pas à l'arrivée du fichier | Quelqu'un les a modifiées, sans examiner les autres causes |
| `HostUrl` dans la marque du web | Le fichier est marqué comme venant de cette adresse | Léa l'a téléchargé volontairement |
| `FileDelete` pour `envoi.zip` | Un fichier de ce nom a existé, puis a été supprimé à telle heure | Il contenait les contrats |

La dernière ligne laisse une question ouverte. On sait qu'une archive a existé, pas ce qu'elle contenait. Il faudra d'autres traces, et on les trouvera au chapitre 10.

## 8.11 À retenir

- Deux jeux de dates par fichier ; leur désaccord est un signal, pas une preuve.
- Création postérieure à la modification : le fichier a été copié.
- La marque du web donne l'adresse d'origine, et suit les copies.
- Le journal USN raconte même ce qui a été supprimé.

[^c8-usn]: Microsoft, [Change Journals](https://learn.microsoft.com/en-us/windows/win32/fileio/change-journals).
[^c8-mft]: Eric Zimmerman, [documentation de MFTECmd](https://github.com/EricZimmerman/MFTECmd).

---
