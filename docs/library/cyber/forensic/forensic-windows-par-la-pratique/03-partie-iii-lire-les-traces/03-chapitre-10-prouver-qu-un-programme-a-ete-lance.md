---
title: Chapitre 10 — Prouver qu'un programme a été lancé
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 10.1 Huit témoins, aucun parfait

C'est la question centrale de la plupart des enquêtes, et celle où l'on se trompe le plus. Windows n'a pas « un » registre des lancements. Il a plusieurs mécanismes indépendants, conçus pour autre chose, qui en gardent chacun une version partielle. Comme des témoins d'un accident, l'un a vu l'heure, l'autre la couleur de la voiture, un troisième croit avoir vu quelque chose et se trompe.

Imaginons d'abord que ni le 4688, ni Sysmon, ni la journalisation PowerShell n'aient été activés. On travaille uniquement avec ce que Windows laisse de lui-même.

## 10.2 Prefetch : le meilleur témoin des postes de travail

Pour accélérer les lancements, Windows observe ce qu'un programme charge pendant ses premières secondes, et l'écrit dans un fichier de `C:\Windows\Prefetch\`. Le nom du fichier combine celui du programme et un code calculé à partir de son chemin, par exemple `MAJFACTURE.EXE-1A2B3C4D.pf`.

```powershell
.\PECmd.exe -d "$brut\C\Windows\Prefetch" --csv $sortie --csvf prefetch.csv
```


L'outil crée deux fichiers : `prefetch.csv`, avec une ligne par programme, et `prefetch_Timeline.csv`, avec une ligne par lancement. Pour chaque programme, on obtient le nombre de lancements, les huit dernières dates et la liste des fichiers chargés.[^c10-pecmd]

Trois observations sont à faire sur notre cas.

**Deux fichiers pour un même nom.** `MAJFACTURE.EXE` apparaît deux fois avec des codes différents, parce qu'il a été lancé depuis deux dossiers : les téléchargements, puis `ProgramData`. Quand on voit deux fichiers pour un même programme, on pense donc « deux emplacements ».

**Le nombre de lancements.** Le premier fichier doit indiquer deux exécutions, qui correspondent aux deux doubles-clics.

**Les fichiers chargés.** Afficher le détail du second fichier :

```powershell
.\PECmd.exe -f "$brut\C\Windows\Prefetch\MAJFACTURE.EXE-XXXXXXXX.pf" -k "majfacture,contrats"
```


Dans la liste des fichiers consultés pendant les premières secondes, on peut trouver `ENVOI.ZIP`. Le programme a donc ouvert cette archive. Voilà un lien direct entre l'outil et le butin, obtenu sans aucun journal.

Prefetch raconte aussi la reconnaissance. Dans la chronologie, trier par date et regarder autour de l'attaque : `WHOAMI.EXE`, `HOSTNAME.EXE`, `IPCONFIG.EXE`, `NET.EXE`, `TASKLIST.EXE`, en moins d'une minute. Aucun utilisateur de la comptabilité ne fait cela.

Ses limites sont nettes. Prefetch est désactivé par défaut sur Windows Server. Le dossier garde au plus 1 024 fichiers, et les plus anciens sont remplacés. Il ne dit ni quel compte a lancé le programme, ni avec quels arguments. Enfin, il est écrit une dizaine de secondes après le lancement : une machine coupée juste après n'en aura pas.

## 10.3 UserAssist : ce que l'utilisateur a cliqué

Pour proposer les applications les plus utilisées, l'explorateur compte les programmes lancés par l'interface graphique. La clé se trouve dans `NTUSER.DAT`, sous `Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist`. Les noms y sont écrits en ROT13, un décalage de treize lettres qui ne protège rien ; Registry Explorer et RECmd les décodent.

On y trouve le compteur, la dernière date et le temps passé au premier plan. Comme la clé appartient au profil de Léa, elle désigne son **compte**. Et comme elle n'enregistre que les lancements par l'interface, elle nous apprend *comment* : `majfacture.exe` des téléchargements y figure, car il a été double-cliqué. Celui de `ProgramData`, lancé en ligne de commande, n'y figure pas. Cette différence est précieuse pour distinguer ce que la victime a fait de ce que l'attaquant a fait.

## 10.4 BAM : le dernier lancement, par compte

Le service qui modère l'activité en arrière-plan, le BAM, tient à jour, pour chaque compte, le chemin des programmes et la date de leur dernière exécution. Il se trouve dans `SYSTEM\ControlSet001\Services\bam\State\UserSettings\<SID>`. L'information est brute mais forte : un chemin complet, une date et un SID réunis dans une seule trace. Les entrées anciennes sont purgées au bout d'une semaine environ, ce qui en fait un témoin des événements récents.[^c10-bam]

## 10.5 PCA : un simple fichier texte

Depuis Windows 11 22H2, l'assistant de compatibilité écrit la liste des programmes lancés depuis l'explorateur dans `C:\Windows\appcompat\pca\PcaAppLaunchDic.txt`. Chaque ligne contient un chemin et une date UTC, séparés par une barre verticale.

```text
C:\Users\lea\Downloads\maj_facturation\majfacture.exe|2026-11-17 09:14:08.063
```


Aucun outil n'est nécessaire, le Bloc-notes suffit. C'est l'artefact le plus facile à lire de tout Windows, et beaucoup d'enquêteurs l'oublient encore.[^c10-pca] Vérifier qu'il fait partie de la collecte ; sinon, copier tout le dossier `C:\Windows\appcompat\`.

## 10.6 Amcache : l'état civil des programmes

L'**Amcache** est un inventaire des programmes et pilotes rencontrés. Il se trouve dans `C:\Windows\appcompat\Programs\Amcache.hve`. Son grand intérêt est de conserver l'empreinte **SHA-1** du fichier, même si celui-ci a disparu depuis. Avec cette empreinte, on peut interroger une base de réputation sans avoir l'échantillon.

```powershell
.\AmcacheParser.exe -f "$brut\C\Windows\AppCompat\Programs" -i --csv $sortie --csvf amcache.csv
```


On donne le **dossier**, et non le seul fichier `Amcache.hve`. Les versions les plus récentes de Windows 11 rangent en effet une partie de l'inventaire dans des bases séparées, nommées `Inventory*.db`, au même endroit. Un outil ancien, ou un chemin trop précis, ne verrait qu'une fraction des programmes.

Deux précautions s'imposent. L'Amcache prouve qu'un fichier a été **présent et recensé**, pas qu'il a été lancé : l'inventaire est alimenté en partie par une tâche de fond. Et l'empreinte ne porte que sur les 31 premiers mégaoctets du fichier ; pour un très gros programme, elle diffère donc du SHA-1 habituel, ce qui donne une recherche infructueuse à tort.[^c10-amcache]

Pour notre programme, regarder aussi les champs descriptifs. Le nom du fichier est `majfacture.exe`, mais les informations internes parlent de `curl`. Un nom de fichier se change en une seconde ; le nom inscrit par l'éditeur reste. On peut le vérifier sur le fichier lui-même.

```powershell
(Get-Item .\majfacture.exe).VersionInfo | Select-Object OriginalFilename, ProductName, CompanyName
Get-AuthenticodeSignature .\majfacture.exe | Select-Object Status, SignerCertificate
```


La signature reste **valide** malgré le changement de nom, puisqu'elle porte sur le contenu. Une signature valide signifie que le fichier n'a pas été modifié depuis sa signature. Elle ne signifie pas que son usage est légitime.

## 10.7 ShimCache : présent, sans plus

Le **ShimCache** aide Windows à décider si un vieux programme a besoin d'une adaptation. Il est stocké dans la ruche `SYSTEM` et contient des chemins avec la date de **dernière modification du fichier**.

```powershell
.\AppCompatCacheParser.exe -f "$brut\C\Windows\System32\config\SYSTEM" --csv $sortie --csvf shimcache.csv
```


C'est l'artefact qui provoque le plus d'erreurs dans les rapports. La date affichée n'est pas celle du lancement. Le fait d'y figurer ne prouve pas l'exécution, puisqu'il suffit parfois d'avoir affiché le dossier dans l'explorateur.[^c10-shim] Pour notre programme de `ProgramData`, la date sera 2019, celle que l'attaquant a inventée. On s'en sert pour établir la présence, sur les serveurs notamment, où Prefetch manque.

Il n'est écrit sur le disque qu'à l'arrêt de la machine. Comparer les deux collectes du chapitre 7 : `majfacture.exe` doit être absent de la première et présent dans la seconde.

## 10.8 SRUM : combien d'octets sont partis

Windows mesure la consommation de chaque application pour afficher les statistiques de batterie et de données. Cette base, nommée **SRUM**, se trouve dans `C:\Windows\System32\sru\SRUDB.dat`. Elle conserve environ un à deux mois d'historique : pour chaque application et chaque compte, les octets envoyés et reçus, par tranches d'environ une heure.[^c10-srum]

```powershell
.\SrumECmd.exe -f "$brut\C\Windows\System32\sru\SRUDB.dat" -r "$brut\C\Windows\System32\config\SOFTWARE" --csv $sortie
```


La ruche `SOFTWARE` sert à traduire les numéros d'interface en noms de réseaux. Dans le fichier consacré à l'usage réseau, chercher `majfacture.exe` et lire la colonne des octets envoyés.

Pour une petite archive de laboratoire, le nombre est minuscule. Dans une vraie affaire, voir qu'un programme inconnu a envoyé 40 Go pendant la nuit répond à la question que toute direction pose : « qu'est-ce qui est sorti ? ». On ne connaît pas le contenu, mais on connaît l'ordre de grandeur, le programme, le compte et l'heure approximative. Refaire l'exercice avec un fichier de 200 Mo rend le résultat plus parlant.

## 10.9 La ligne de commande retrouvée : l'historique PowerShell

PowerShell garde les commandes **tapées** dans un fichier texte du profil : `AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`. Ouvrir celui de Léa. Presque tout le scénario est là, dans l'ordre, y compris la commande encodée et l'envoi de l'archive.

Ce fichier n'a pas d'heures, ne couvre que les consoles interactives et s'efface d'un geste. Un script lancé à distance n'y apparaît pas. Mais il suffit d'un attaquant distrait pour qu'il vaille à lui seul toute l'enquête. On le lit toujours, pour chaque compte.

## 10.10 Avec les journaux : la réponse complète

Voyons maintenant ce qu'aurait donné un poste bien configuré. L'événement 4688 et l'événement 1 de Sysmon donnent l'heure exacte, le compte, la ligne de commande et le processus parent. Sysmon y ajoute l'empreinte du fichier et son nom d'origine.

```powershell
$log = "$brut\C\Windows\System32\winevt\Logs\Microsoft-Windows-Sysmon%4Operational.evtx"
Get-WinEvent -FilterHashtable @{ Path = $log; Id = 1 } | ForEach-Object {
    $d = @{}
    ([xml]$_.ToXml()).Event.EventData.Data | ForEach-Object { $d[$_.Name] = $_.'#text' }
    [pscustomobject]@{
        HeureUTC = $d.UtcTime; Parent = $d.ParentImage; Programme = $d.Image
        NomOrigine = $d.OriginalFileName; Commande = $d.CommandLine; Compte = $d.User
    }
} | Where-Object NomOrigine -eq 'curl.exe' | Format-List
```


Cette dernière condition est un bon réflexe de chasse : chercher les programmes dont le nom d'origine ne correspond pas au nom du fichier. Le déguisement devient alors le signal d'alerte.

Comparer les parents. Lors du double-clic, le parent de `majfacture.exe` est `explorer.exe`. Lors de l'envoi, c'est `powershell.exe`. Au redémarrage, c'est `explorer.exe` pour la clé `Run`, et le service du planificateur, `svchost.exe`, pour la tâche. Quatre lancements, trois histoires différentes.

## 10.11 Le tableau des témoins

| Artefact | Prouve l'exécution ? | Date | Compte | Retard d'écriture |
|---|---|---|---|---|
| **Prefetch** | Oui | 8 derniers lancements | Non | Environ 10 secondes |
| **UserAssist** | Oui, par l'interface | Dernier | Oui | Faible |
| **BAM** | Oui | Dernier | Oui | Faible |
| **PCA** | Oui, par l'explorateur | Dernier | Non | Faible |
| **SRUM** | Oui | À l'heure près | Oui | Jusqu'à une heure |
| **Amcache** | Non | Recensement | Non | Variable |
| **ShimCache** | Non | Modification du fichier | Non | À l'arrêt |
| **4688, Sysmon 1** | Oui | Exacte | Oui | Aucun, si activé |

La règle professionnelle est d'exiger **deux sources indépendantes** avant d'écrire « exécuté » dans un rapport. Pour notre programme, Prefetch, UserAssist et PCA concordent à quelques secondes : l'affirmation est solide.

## 10.12 Exercice

Sans ouvrir les journaux d'événements, écrire en cinq lignes ce que l'on peut affirmer sur `majfacture.exe` : combien de lancements, depuis quels dossiers, à quelles heures, par quel compte, et ce qui a été envoyé. Pour chaque affirmation, citer l'artefact. Comparer ensuite avec les événements Sysmon, puis avec `journal-scenario.txt`.

L'écart entre les trois versions est le vrai enseignement du chapitre. Il montre ce que coûte l'absence de journalisation, et aussi tout ce que l'on peut dire sans elle.

## 10.13 À retenir

- Amcache et ShimCache prouvent la présence, pas le lancement.
- UserAssist et PCA disent que l'on est passé par l'interface ; leur silence oriente vers la ligne de commande.
- Prefetch montre aussi les fichiers ouverts par le programme.
- SRUM chiffre les envois quand aucun journal réseau n'existe.
- Deux sources indépendantes avant d'écrire « exécuté ».

[^c10-pecmd]: Eric Zimmerman, [documentation de PECmd](https://github.com/EricZimmerman/PECmd).
[^c10-amcache]: ANSSI, [Analyse de l'AmCache](https://cyber.gouv.fr/nous-connaitre/publications/publications-scientifiques/analyse-de-lamcache/), Blanche Lagny, 2019 ; Kaspersky, [AmCache forensic artifact](https://securelist.com/amcache-forensic-artifact/117622/).
[^c10-shim]: Mandiant, [Caching Out: The Value of Shimcache for Investigators](https://cloud.google.com/blog/topics/threat-intelligence/caching-out-the-val).
[^c10-bam]: Velociraptor, [artefact Windows.Forensics.Bam](https://docs.velociraptor.app/artifact_references/pages/windows.forensics.bam).
[^c10-srum]: Eric Zimmerman, [documentation de SrumECmd](https://github.com/EricZimmerman/Srum).
[^c10-pca]: Andrea Fortuna, [Windows 11 PCA artifact](https://andreafortuna.org/2026/03/19/windows11-pca-artifact/), 2026.

---
