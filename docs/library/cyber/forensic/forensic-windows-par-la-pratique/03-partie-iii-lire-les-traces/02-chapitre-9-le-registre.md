---
title: Chapitre 9 — Le registre
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 9.1 Une mémoire que personne n'efface

Windows et ses applications écrivent dans le registre des milliers de réglages, et ne font presque jamais le ménage. Une clé USB branchée une fois y reste inscrite des années. Le nom d'un réseau Wi-Fi d'hôtel aussi. Pour l'enquêteur, c'est une mémoire longue, là où les journaux ont une mémoire courte.

Le registre a une limite à garder en tête : seules les **clés** portent une date, celle de leur dernière modification. Les **valeurs** n'en ont pas. Si la clé `Run` contient cinq programmes et porte la date d'hier, on sait que quelque chose a changé hier dans cette clé, pas lequel des cinq programmes a été ajouté.

## 9.2 Des ruches et leurs journaux

Sur le disque, chaque ruche est accompagnée de deux fichiers, `.LOG1` et `.LOG2`.[^c9-hives] Windows y écrit d'abord les changements récents, puis les reporte dans la ruche principale un peu plus tard. Une ruche copiée sans eux est dite **sale** : il lui manque les dernières modifications, c'est-à-dire souvent celles de l'attaque.

Les outils Zimmerman rejouent automatiquement ces journaux s'ils se trouvent à côté. On vérifie donc leur présence dans la collecte avant toute analyse. S'ils manquent, l'outil refuse de continuer ou prévient ; l'option `--nl` permet de passer outre, et il faut alors l'écrire dans le rapport.

## 9.3 Une clé qui n'existe pas

En cherchant dans une ruche collectée, le débutant bute toujours sur la même difficulté : `CurrentControlSet` est introuvable. C'est normal. Cette clé n'existe que sur une machine en marche, où elle est un raccourci. Hors ligne, on ouvre `SYSTEM\Select`, on lit la valeur `Current`, et si elle vaut 1 on va dans `ControlSet001`. De même, `HKCU` n'existe pas : on ouvre le `NTUSER.DAT` de l'utilisateur concerné.

## 9.4 Manipulation : explorer à la main

Ouvrir **Registry Explorer** sur la station, puis charger `SOFTWARE`, `SYSTEM` et le `NTUSER.DAT` de Léa, pris dans la collecte. L'onglet des favoris propose une liste de clés intéressantes, déjà commentées.

Commencer par établir la carte d'identité de la machine. Ces quatre informations figurent en tête de tout rapport.

| Question | Emplacement |
|---|---|
| Quelle version de Windows, installée quand ? | `SOFTWARE\Microsoft\Windows NT\CurrentVersion` |
| Quel nom de machine ? | `SYSTEM\ControlSet001\Control\ComputerName\ComputerName` |
| Quel fuseau horaire ? | `SYSTEM\ControlSet001\Control\TimeZoneInformation` |
| Quels profils, avec quels SID ? | `SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList` |

Aller ensuite dans `NTUSER.DAT`, à `Software\Microsoft\Windows\CurrentVersion\Run`. La valeur `MajFacture` s'y trouve, avec son chemin complet. Noter la date de la clé, en UTC, et la comparer avec le journal du scénario.

## 9.5 Manipulation : extraire en masse

Explorer à la main apprend beaucoup, mais ne passe pas à l'échelle. **RECmd** lit une liste de clés préparée à l'avance et en extrait tout le contenu dans un seul tableau. Des listes sont fournies avec l'outil.[^c9-recmd]

```powershell
cd C:\Outils\EZ\net10\RECmd
.\RECmd.exe -d $brut --bn BatchExamples\DFIRBatch.reb --csv $sortie --csvf registre.csv
```


Dans Timeline Explorer, grouper le résultat par catégorie : on obtient une vue ordonnée des programmes au démarrage, des périphériques, des réseaux, de l'activité de l'utilisateur. RECmd sait aussi chercher un mot dans toutes les ruches.

```powershell
.\RECmd.exe -d $brut --sa MajFacture
```


L'option `--sa` cherche dans les noms de clés, les noms de valeurs et les données. Le nom doit ressortir à plusieurs endroits : la clé `Run`, le cache des tâches planifiées, et sans doute des traces d'exécution que l'on étudie au chapitre suivant.

## 9.6 Les tâches planifiées, aussi dans le registre

Une tâche planifiée est décrite dans un fichier de `C:\Windows\System32\Tasks\`, mais également dans la ruche `SOFTWARE`, sous `Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache`. La branche `Tree` contient une clé par tâche, avec son nom ; la branche `Tasks` contient ses dates.

Ce doublon est utile. Un attaquant qui supprime le fichier XML laisse la clé de registre. Certains retirent au contraire une valeur nommée `SD` dans la branche `Tree`, ce qui cache la tâche à l'outil graphique alors qu'elle continue de fonctionner. Une tâche présente d'un côté et absente de l'autre est donc une vraie anomalie.

## 9.7 Les clés effacées

Quand une clé est supprimée, son contenu reste dans la ruche jusqu'à ce que l'espace soit réutilisé, un peu comme dans la MFT. Registry Explorer affiche ces clés retrouvées à part, et RECmd les récupère par défaut. Dans le tableau, la colonne `Deleted` les signale.

Pour le voir, revenir au point de contrôle « avant attaque », rejouer l'étape 3, supprimer la valeur `Run`, puis collecter et chercher. Le résultat n'est pas garanti, et c'est la leçon : une récupération est une chance, pas un droit.

## 9.8 Aide-mémoire des clés utiles

| Sujet | Clé (hors ligne) | Ce qu'elle apporte |
|---|---|---|
| Démarrage, utilisateur | `NTUSER.DAT\…\CurrentVersion\Run` et `RunOnce` | Programmes lancés à l'ouverture de session |
| Démarrage, machine | `SOFTWARE\…\CurrentVersion\Run` et `RunOnce` | Idem, pour tous les comptes |
| Services | `SYSTEM\ControlSet001\Services` | Programme, compte et mode de démarrage |
| Boîte Exécuter | `NTUSER.DAT\…\Explorer\RunMRU` | Commandes tapées avec Win + R |
| Barre d'adresse | `NTUSER.DAT\…\Explorer\TypedPaths` | Chemins saisis dans l'explorateur |
| Documents récents | `NTUSER.DAT\…\Explorer\RecentDocs` | Derniers fichiers ouverts, par extension |
| Bureau à distance | `NTUSER.DAT\Software\Microsoft\Terminal Server Client` | Serveurs contactés depuis ce poste |
| Clés USB | `SYSTEM\ControlSet001\Enum\USBSTOR` | Modèle, numéro de série, dates |
| Réseaux | `SOFTWARE\…\NetworkList\Profiles` | Noms des réseaux, première et dernière connexion |
| Logiciels installés | `SOFTWARE\…\CurrentVersion\Uninstall` | Nom, éditeur, date |

La boîte Exécuter a retrouvé de l'importance avec les fausses pages de vérification, dites *ClickFix*, qui demandent à la victime de presser Win + R puis de coller une commande. Si l'on enquête sur une infection dont on ne trouve pas l'origine, on regarde `RunMRU` très tôt.

## 9.9 À retenir

- Une clé a une date, une valeur n'en a pas.
- Une ruche se collecte toujours avec ses `.LOG1` et `.LOG2`.
- Hors ligne, `CurrentControlSet` devient `ControlSet001`, et `HKCU` devient `NTUSER.DAT`.
- La même information existe souvent à deux endroits : les comparer.

[^c9-hives]: Microsoft, [Registry Hives](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-hives).
[^c9-recmd]: Eric Zimmerman, [documentation de RECmd](https://github.com/EricZimmerman/RECmd).

---
