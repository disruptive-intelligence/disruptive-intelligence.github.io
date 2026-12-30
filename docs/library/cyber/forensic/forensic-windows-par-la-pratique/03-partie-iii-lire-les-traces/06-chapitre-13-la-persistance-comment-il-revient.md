---
title: 'Chapitre 13 — La persistance : comment il revient'
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 13.1 La question qui décide de tout

Un attaquant qui perd son accès au premier redémarrage a travaillé pour rien. Il cherche donc à se faire relancer par Windows lui-même. Trouver **tous** ces mécanismes est essentiel : si l'on en supprime quatre et que l'on en oublie un, l'incident recommence le lendemain. L'expérience apprend d'ailleurs qu'il y en a rarement un seul. Dans notre scénario, il y en a trois : une clé `Run`, une tâche planifiée et un compte.

Il existe plus de cent façons de persister sous Windows.[^c13-attack] Elles se ramènent à une même question : *qui, dans Windows, lance un programme sans qu'on le lui demande ?*

| Moment | Mécanisme | Droits nécessaires |
|---|---|---|
| Ouverture de session | Clés `Run` et `RunOnce`, dossier Démarrage, `Winlogon` | Utilisateur ou administrateur, selon l'emplacement |
| À l'heure dite, ou sur un événement | Tâche planifiée | Utilisateur ou administrateur |
| Démarrage de la machine | Service, pilote | Administrateur |
| Quand un autre programme se lance | Bibliothèque détournée, extension, option de débogage | Variable |
| Sur un événement du système | Abonnement WMI | Administrateur |
| Quand il veut | Compte ajouté, outil de prise en main à distance | Administrateur |

La dernière ligne est la plus oubliée. Un compte valide ou un logiciel d'assistance légitime ne ressemblent pas à un programme malveillant, et aucun antivirus ne les signale.

## 13.2 Manipulation : Autoruns

**Autoruns**, de Microsoft Sysinternals, dresse la liste la plus complète des démarrages automatiques.[^c13-autoruns] Il travaille sur une machine allumée, mais sait aussi examiner un système hors ligne : dans le menu *File*, *Analyze Offline System*, indiquer le dossier `Windows` du disque monté en lecture seule et le profil de l'utilisateur.

Trois réglages rendent la liste lisible.

1. Dans *Options*, masquer les entrées de Microsoft et de Windows.
2. Activer la vérification des signatures.
3. Trier par date.

Il reste une vingtaine de lignes au lieu de plusieurs centaines. `MajFacture` apparaît deux fois, dans la clé `Run` et dans les tâches.

**Attention au premier réglage.** Notre programme est signé par Microsoft. Avec le filtre activé, il peut disparaître de la liste. C'est exactement ce que recherche un attaquant qui détourne un outil légitime. On fait donc une première lecture avec le filtre, puis une seconde sans, en regardant les **emplacements** : un programme signé par Microsoft n'a rien à faire dans `ProgramData\MajFacture`.

## 13.3 Lire une tâche planifiée

Le fichier de la tâche se trouve dans `C:\Windows\System32\Tasks\MajFacture`. C'est un document XML qui se lit avec le Bloc-notes. Quatre éléments comptent.

- `RegistrationInfo` donne l'auteur et la date de création. L'attaquant peut les choisir librement ; une date de création incohérente avec celle du fichier est un indice.
- `Triggers` donne le déclencheur : ici, l'ouverture de session.
- `Principals` donne le compte et le niveau de droits.
- `Actions` donne le programme et ses arguments.

Pour toute la collecte, une recherche simple fait ressortir les tâches qui lancent quelque chose depuis un dossier inhabituel.

```powershell
Get-ChildItem "$brut\C\Windows\System32\Tasks" -Recurse -File | ForEach-Object {
    $x = [xml](Get-Content -LiteralPath $_.FullName -Raw)
    [pscustomobject]@{
        Tache = $_.Name
        Commande = $x.Task.Actions.Exec.Command -join ' ; '
        Arguments = $x.Task.Actions.Exec.Arguments -join ' ; '
    }
} | Where-Object Commande -match 'ProgramData|AppData|Temp|Users|powershell|cmd'
```


Les tâches légitimes sont nombreuses à passer ce filtre, car plusieurs éditeurs installent leurs mises à jour dans `AppData`. On compare avec la référence du chapitre 4, puis on vérifie la signature et l'ancienneté du programme.

## 13.4 Les services

Les services sont décrits dans `SYSTEM\ControlSet001\Services`. Le champ `ImagePath` donne le programme, `ObjectName` le compte, et `Start` le mode de démarrage : 2 pour automatique, 3 pour manuel, 4 pour désactivé.

L'installation d'un service produit l'événement **7045** dans le journal `System`. Or ce journal a été effacé. C'est l'occasion de vérifier autrement : la date de la clé de registre du service, la date du fichier et la comparaison avec la référence. Dans notre scénario, aucun service n'a été créé ; il faut savoir l'écrire correctement. « Aucun service ajouté n'a été identifié en comparant la configuration avec la référence du 17 novembre » est une phrase juste. « Aucun service n'a été installé » ne l'est pas : un service installé puis supprimé, avec un journal effacé, nous aurait échappé.

## 13.5 Les mécanismes discrets

Quatre techniques reviennent régulièrement dans les rapports et échappent à un premier examen.

**Les abonnements WMI.** Windows permet de lancer une commande quand un événement survient, par exemple cinq minutes après le démarrage. Tout est stocké dans `C:\Windows\System32\wbem\Repository`, une base que peu de gens ouvrent. Autoruns possède un onglet dédié, et Sysmon enregistre leur création dans les événements 19, 20 et 21.

**Le détournement de bibliothèque.** Un programme légitime charge une bibliothèque piégée, posée dans son propre dossier. La ligne de démarrage paraît normale, puisqu'elle désigne le bon programme. La fiche [Repérer un DLL hijacking](../../../../../cheatsheets/windows/reperer-une-attaque/reperer-un-dll-hijacking.md) montre comment le voir.

**L'option de débogage.** Une clé nommée *Image File Execution Options* permet de lancer un autre programme à la place de celui demandé. Prévue pour les développeurs, elle sert parfois à remplacer les outils d'accessibilité de l'écran de connexion.

**Les outils de prise en main à distance.** Beaucoup d'intrusions récentes n'installent aucun logiciel malveillant, seulement un outil d'assistance du commerce. On liste les logiciels installés et les services, et l'on demande au service informatique lesquels il utilise réellement.

## 13.6 Manipulation : ajouter un piège et le retrouver

Revenir au point de contrôle « avant attaque » et demander à un collègue, ou à soi-même une semaine plus tard, d'installer un seul mécanisme de persistance parmi ceux du tableau, sans dire lequel. Chronométrer la recherche. En refaisant l'exercice cinq fois, on passe facilement d'une heure à dix minutes, et l'on construit sa propre liste de vérification.

## 13.7 À retenir

- Il y a rarement un seul mécanisme : on les cherche tous avant de nettoyer.
- Un compte ajouté et un outil d'assistance sont des persistances.
- Filtrer les entrées signées par Microsoft fait gagner du temps, et peut cacher l'attaquant.
- L'emplacement du programme parle autant que sa signature.

[^c13-autoruns]: Microsoft, [Autoruns](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns).
[^c13-attack]: MITRE ATT&CK, [tactique Persistence](https://attack.mitre.org/tactics/TA0003/).

---
