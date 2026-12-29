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

```mermaid
flowchart LR
    A["Journaux Windows<br/>Hayabusa"] --> B["Heures et comptes<br/>suspects"]
    B --> C["Exécution<br/>EDR, Prefetch, 4688"]
    C --> D["Persistance<br/>tâches, services, Run"]
    D --> E["Fichiers<br/>MFT autour de l'heure"]
    E --> F["Réseau<br/>proxy, DNS, pare-feu"]
    F --> G["Machine<br/>suivante"]
```


Travailler sur un poste d'analyse, **jamais** sur la machine collectée.

## 45.2 Trier les journaux avec Hayabusa

Hayabusa lit un dossier de fichiers `.evtx`, applique des règles de détection et produit une chronologie[^c45-hay].

```powershell
.\hayabusa.exe update-rules
.\hayabusa.exe dfir-timeline -d E:\travail\PC-214\evtx -w -o pc214.csv -H pc214.html
```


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


**Comment lire le résultat :**

1. ouvrir le rapport HTML pour voir les dates les plus chargées ;
2. ouvrir le CSV dans **Timeline Explorer**, trier par heure ;
3. partir d'une alerte critique et lire **les 15 minutes avant** ;
4. noter compte, machine source, commande ;
5. écarter ce qui vient de l'administration normale, en le vérifiant auprès de l'équipe.

Une règle qui se déclenche est une **piste**. Une chronologie vide ne prouve rien si le journal était trop petit.

## 45.3 Chercher un mot ou un événement avec Chainsaw

```powershell
# Règles Sigma sur un dossier
.\chainsaw.exe hunt E:\travail\PC-214\evtx -s sigma\ --mapping mappings\sigma-event-logs-all.yml --csv --output resultats

# Un nom, dans tous les journaux
.\chainsaw.exe search svc_deploy -i E:\travail\PC-214\evtx

# Tous les scripts PowerShell enregistrés
.\chainsaw.exe search -t 'Event.System.EventID: =4104' E:\travail\PC-214\evtx
```


## 45.4 Les questions, et où trouver la réponse

| Question | Où regarder | Outil |
|---|---|---|
| Ce programme a-t-il été lancé ? | Prefetch, 4688, Sysmon 1, BAM | `PECmd`, `RECmd` |
| Ce fichier était-il là ? | MFT, Amcache | `MFTECmd`, `AmcacheParser` |
| Quand est-il arrivé, d'où ? | MFT, flux `Zone.Identifier` | `MFTECmd` |
| Qui s'est connecté ? | 4624, 4625, 4648, journaux du bureau à distance | Hayabusa |
| D'où vient cette session ? | 4624 : type et adresse source | Hayabusa |
| Qu'a-t-on installé pour rester ? | 4698, 7045, clés `Run`, WMI | `RECmd`, Autoruns |
| Quel processus a envoyé des données ? | SRUM, EDR, Sysmon 3 | `SrumECmd` |

Les outils d'Eric Zimmerman suivent tous le même modèle :

```powershell
.\MFTECmd.exe -f 'E:\travail\PC-214\C\$MFT' --csv E:\analyse --csvf mft.csv
.\PECmd.exe -d 'E:\travail\PC-214\C\Windows\Prefetch' --csv E:\analyse
.\AmcacheParser.exe -f 'E:\travail\PC-214\C\Windows\AppCompat\Programs\Amcache.hve' --csv E:\analyse
```


## 45.5 Lire la mémoire en dix minutes

```bash
vol -f PC-214_memoire.raw windows.pstree
vol -f PC-214_memoire.raw windows.cmdline
vol -f PC-214_memoire.raw windows.netscan
vol -f PC-214_memoire.raw windows.malware.malfind
```


Dans l'ordre, se demander :

1. un processus a-t-il un **parent** étrange ? (`winword.exe` qui lance `powershell.exe`)
2. un nom connu tourne-t-il depuis un **mauvais dossier** ? (`svchost.exe` hors de `System32`)
3. qui parle à l'extérieur, alors qu'il ne devrait pas ?
4. la zone signalée par `malfind` appartient-elle à **ce même** processus ?

Deux réponses positives sur le même processus : on creuse.

## 45.6 Exemple : lire une chaîne d'événements

| Heure (UTC) | Événement | Lecture |
|---|---|---|
| 21:51:58 | 4624 type 3, `svc_deploy`, depuis SRV-ADM | Connexion réseau avec un compte de service |
| 21:52:01 | 5145, partage `ADMIN$`, `PSEXESVC.exe` | Dépôt de l'exécutable |
| 21:52:02 | 7045, service `PSEXESVC` | Installation du service |
| 21:52:03 | 4688, `cmd.exe`, parent `PSEXESVC.exe` | Commande à distance |
| 21:52:40 | 4688, `vssadmin delete shadows` | Suppression des copies de volume |

Lues séparément, les trois premières lignes ressemblent à de l'administration. **Ensemble**, en 42 secondes, avec un compte qui ne sert jamais la nuit, elles racontent le début d'un chiffrement. La question suivante est toujours la même : qui était sur **SRV-ADM** à 21:51 ?

[^c45-hay]: Yamato Security, [Hayabusa : commandes](https://yamato-security.github.io/hayabusa/commands/)

---
