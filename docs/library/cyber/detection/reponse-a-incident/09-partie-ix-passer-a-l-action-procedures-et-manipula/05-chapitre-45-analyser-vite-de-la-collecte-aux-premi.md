---
title: 'Chapitre 45 — Analyser vite : de la collecte aux premières réponses'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 45.1 L'ordre qui donne le plus vite des réponses

Une fois les collectes rapatriées, il y a trop de données et trop peu de temps. L'erreur consiste à lire la mémoire du premier serveur pendant deux jours, alors que la question du moment est de savoir combien de machines sont touchées. On commence par la source qui donne le plus vite des heures et des comptes, puis on resserre :

```mermaid
flowchart LR
    A["Journaux Windows<br/>Hayabusa"] --> B["Heures et comptes<br/>suspects"]
    B --> C["Exécution<br/>EDR, Prefetch, 4688"]
    C --> D["Persistance<br/>tâches, services, Run"]
    D --> E["Fichiers<br/>MFT autour de l'heure"]
    E --> F["Réseau<br/>proxy, DNS, pare-feu"]
    F --> G["Machine<br/>suivante"]
```


Chaque étape fournit le point de départ de la suivante. Les journaux donnent une heure ; à cette heure, on cherche ce qui s'est exécuté ; autour de cette exécution, on regarde ce qui a été installé et quels fichiers sont apparus. La dernière flèche est la plus importante : l'analyse d'une machine se termine quand elle désigne la **suivante**, pas quand on sait tout d'elle.

Travailler sur un poste d'analyse, **jamais** sur la machine collectée.

## 45.2 Trier les journaux avec Hayabusa

Lire des journaux Windows ligne à ligne est décourageant : un contrôleur de domaine produit des centaines de milliers d'événements par jour. Hayabusa fait ce premier tri. Il lit un dossier de fichiers `.evtx`, applique des règles de détection et produit une chronologie des événements suspects[^c45-hay].

```powershell
.\hayabusa.exe update-rules
.\hayabusa.exe dfir-timeline -d E:\travail\PC-214\evtx -w -o pc214.csv -H pc214.html
```


Les options à connaître :

- `-d` : le dossier ; `-w` : sans assistant ; `-o` : la chronologie ; `-H` : un rapport de synthèse.
- `-m high` ne garde que les alertes hautes et critiques.
- Les versions anciennes appelaient cette commande `csv-timeline`.

Deux autres vues utiles :

```powershell
# Qui s'est connecté, d'où, combien de fois
.\hayabusa.exe logon-summary -d E:\travail\PC-214\evtx
# Quels événements sont présents : repérer un journal vide
.\hayabusa.exe eid-metrics -d E:\travail\PC-214\evtx
```


Reste à lire le résultat, et c'est là que l'on perd le plus de temps quand on débute, parce que l'on ouvre le fichier à la première ligne. Mieux vaut partir de la vue d'ensemble :

1. ouvrir le rapport HTML pour voir les dates les plus chargées ;
2. ouvrir le CSV dans **Timeline Explorer**, trier par heure ;
3. partir d'une alerte critique et lire **les 15 minutes avant** ;
4. noter compte, machine source, commande ;
5. écarter ce qui vient de l'administration normale, en le vérifiant auprès de l'équipe.

La troisième étape est celle qui fait avancer l'enquête. L'alerte critique signale souvent la fin d'une action ; ce qui l'explique se trouve juste avant.

Une règle qui se déclenche est une **piste**. Une chronologie vide ne prouve rien si le journal était trop petit.

## 45.3 Chercher un mot ou un événement avec Chainsaw

Hayabusa donne une vue d'ensemble. Chainsaw rend surtout service ensuite, quand on sait ce que l'on cherche : un compte, un nom de machine, un numéro d'événement. Il parcourt tout un dossier de journaux en quelques secondes ou quelques minutes, sans passer par un SIEM.

```powershell
# Règles Sigma sur un dossier
.\chainsaw.exe hunt E:\travail\PC-214\evtx -s sigma\ --mapping mappings\sigma-event-logs-all.yml --csv --output resultats

# Un nom, dans tous les journaux
.\chainsaw.exe search svc_deploy -i E:\travail\PC-214\evtx

# Tous les scripts PowerShell enregistrés
.\chainsaw.exe search -t 'Event.System.EventID: =4104' E:\travail\PC-214\evtx
```


La deuxième commande est celle que l'on relance le plus. Chaque nom découvert dans l'enquête se cherche immédiatement dans les journaux de **toutes** les machines déjà collectées.

## 45.4 Les questions, et où trouver la réponse

Un artefact ne se retient bien qu'à partir de la question à laquelle il répond. Le tableau se lit donc par la colonne de gauche :

| Question | Où regarder | Outil |
|---|---|---|
| Ce programme a-t-il été lancé ? | Prefetch, 4688, Sysmon 1, BAM | `PECmd`, `RECmd` |
| Ce fichier était-il là ? | MFT, Amcache | `MFTECmd`, `AmcacheParser` |
| Quand est-il arrivé, d'où ? | MFT, flux `Zone.Identifier` | `MFTECmd` |
| Qui s'est connecté ? | 4624, 4625, 4648, journaux du bureau à distance | Hayabusa |
| D'où vient cette session ? | 4624 : type et adresse source | Hayabusa |
| Qu'a-t-on installé pour rester ? | 4698, 7045, clés `Run`, WMI | `RECmd`, Autoruns |
| Quel processus a envoyé des données ? | SRUM, EDR, Sysmon 3 | `SrumECmd` |

Aucune de ces sources ne suffit seule. L'Amcache montre qu'un fichier était présent, pas qu'il a été exécuté ; le Prefetch montre une exécution, mais il est désactivé par défaut sur les serveurs. C'est l'accord de deux sources indépendantes qui permet d'écrire « établi » dans le rapport.

Les outils d'Eric Zimmerman suivent tous le même modèle :

```powershell
.\MFTECmd.exe -f 'E:\travail\PC-214\C\$MFT' --csv E:\analyse --csvf mft.csv
.\PECmd.exe -d 'E:\travail\PC-214\C\Windows\Prefetch' --csv E:\analyse
.\AmcacheParser.exe -f 'E:\travail\PC-214\C\Windows\AppCompat\Programs\Amcache.hve' --csv E:\analyse
```


Chaque commande produit un fichier CSV, qui s'ouvre dans Timeline Explorer comme la chronologie de Hayabusa.

## 45.5 Lire la mémoire en dix minutes

Une analyse complète de la mémoire est un métier. Mais quatre commandes de Volatility suffisent pour savoir si une machine mérite que l'on s'y arrête : l'arbre des processus, leurs lignes de commande, leurs connexions, et les zones de mémoire suspectes.

```bash
vol -f PC-214_memoire.raw windows.pstree
vol -f PC-214_memoire.raw windows.cmdline
vol -f PC-214_memoire.raw windows.netscan
vol -f PC-214_memoire.raw windows.malware.malfind
```


On lit ces quatre résultats ensemble, en se posant toujours les mêmes questions :

1. un processus a-t-il un **parent** étrange ? (`winword.exe` qui lance `powershell.exe`)
2. un nom connu tourne-t-il depuis un **mauvais dossier** ? (`svchost.exe` hors de `System32`)
3. qui parle à l'extérieur, alors qu'il ne devrait pas ?
4. la zone signalée par `malfind` appartient-elle à **ce même** processus ?

Prise seule, chacune a des réponses innocentes. `malfind` en particulier signale beaucoup de logiciels légitimes qui génèrent leur propre code, comme les navigateurs. Mais deux réponses positives sur le **même** processus justifient de creuser.

## 45.6 Exemple : lire une chaîne d'événements

Voici cinq événements relevés sur un serveur de fichiers, tels qu'ils apparaissent après un tri par heure :

| Heure (UTC) | Événement | Lecture |
|---|---|---|
| 21:51:58 | 4624 type 3, `svc_deploy`, depuis SRV-ADM | Connexion réseau avec un compte de service |
| 21:52:01 | 5145, partage `ADMIN$`, `PSEXESVC.exe` | Dépôt de l'exécutable |
| 21:52:02 | 7045, service `PSEXESVC` | Installation du service |
| 21:52:03 | 4688, `cmd.exe`, parent `PSEXESVC.exe` | Commande à distance |
| 21:52:40 | 4688, `vssadmin delete shadows` | Suppression des copies de volume |

Lues séparément, les trois premières lignes ressemblent à de l'administration. **Ensemble**, en 42 secondes, avec un compte qui ne sert jamais la nuit, elles racontent le début d'un chiffrement. La question suivante est toujours la même : qui était sur **SRV-ADM** à 21:51 ?

C'est tout le travail d'analyse en miniature. On ne juge pas une ligne, on lit une suite, et l'on repart vers la machine d'où elle est venue.

[^c45-hay]: Yamato Security, [Hayabusa : commandes](https://yamato-security.github.io/hayabusa/commands/)

---
