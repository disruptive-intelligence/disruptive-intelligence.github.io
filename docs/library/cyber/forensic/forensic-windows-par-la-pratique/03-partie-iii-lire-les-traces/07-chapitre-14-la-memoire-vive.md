---
title: Chapitre 14 — La mémoire vive
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 14.1 Ce que le disque ne sait pas

![Vue au microscope d'une puce de mémoire : quatre grands blocs réguliers entourés de circuits](../../../../assets/forensic-windows-par-la-pratique-puce-dram.webp)

*Une puce de mémoire vive vue au microscope. Sans courant, son contenu s'efface : c'est donc la première chose à recueillir. Image : ZeptoBars, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MT4C1024-HD.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

La mémoire est l'instantané du système en marche. Elle contient les processus, leurs lignes de commande, leurs connexions, les bibliothèques chargées, parfois du code qui n'a jamais été écrit sur le disque. **Volatility 3** sait retrouver toutes ces structures dans une image brute.[^c14-vol]

Rappelons la limite : on voit ce qui existait **au moment de la capture**, plus quelques restes récents. Notre `majfacture.exe` ne vit qu'une fraction de seconde. Il y a donc peu de chances de le trouver en cours d'exécution, mais on peut en retrouver des traces. C'est une bonne leçon : la mémoire est irremplaçable pour un programme actif, et presque muette pour un programme déjà terminé.

## 14.2 Manipulation : premier contact

```powershell
cd C:\Outils\vol\Scripts
$mem = 'D:\Affaires\2026-001_MAJFACTURE\01_brut\memoire.raw'
.\vol -f $mem windows.info
```


La première exécution télécharge les symboles et peut durer plusieurs minutes. Le résultat donne la version de Windows et l'heure de la capture, en UTC. Si cette commande échoue, inutile d'aller plus loin : l'image est incomplète, ou les symboles manquent.

Certains tutoriels demandent de choisir un profil avec l'option `--profile`. Ils concernent Volatility 2, qui n'est plus maintenu.

## 14.3 Les processus

```powershell
.\vol -f $mem windows.pstree
.\vol -f $mem windows.psscan
.\vol -f $mem windows.cmdline
```


`pstree` affiche l'arbre des processus en suivant la liste officielle de Windows. `psscan` cherche les structures de processus dans toute la mémoire, y compris celles qui ont été retirées de la liste. Un processus présent dans le second et absent du premier est soit terminé depuis peu, ce qui est banal, soit volontairement caché.

En lisant l'arbre, on se pose toujours les mêmes questions. Ce programme est-il à sa place ? Son parent est-il normal ? Son nom ressemble-t-il à celui d'un composant de Windows, avec une lettre changée ? Y en a-t-il un seul, ou plusieurs ? Quelques repères aident à juger.

| Processus | Normal | Suspect |
|---|---|---|
| `lsass.exe` | Un seul, dans `System32`, parent `wininit.exe` | Deux exemplaires, ou un autre dossier |
| `svchost.exe` | Nombreux, parent `services.exe`, option `-k` | Sans option, ou parent différent |
| `explorer.exe` | Un par utilisateur connecté | Lancé par un document |
| `services.exe` | Un seul, parent `wininit.exe` | Plusieurs |
| `powershell.exe` | Lancé par une personne ou un outil connu | Lancé par Word, Excel ou un navigateur |

## 14.4 Le réseau

```powershell
.\vol -f $mem windows.netscan
```


Le résultat liste les connexions, avec l'adresse distante et le processus propriétaire, y compris quelques connexions fermées récemment. Chercher le port 8080 et l'adresse de la station. Si l'envoi a eu lieu peu avant la capture, il peut encore apparaître. Refaire la capture juste après un envoi pour comparer.

## 14.5 Le code injecté

Certains programmes malveillants se cachent à l'intérieur d'un processus légitime. Volatility repère les zones de mémoire à la fois modifiables et exécutables, ce qui est rare dans un programme ordinaire.

```powershell
.\vol -f $mem windows.malware.malfind
```


Le résultat contient **presque toujours** des lignes, même sur une machine saine. Les navigateurs, .NET et certains antivirus fabriquent du code à la volée et déclenchent l'alerte. Il faut lire le début de chaque zone : la présence des lettres `MZ`, qui marquent le début d'un programme, dans une zone qui n'est liée à aucun fichier, est nettement plus inquiétante qu'une suite d'octets quelconque.

La fiche [Repérer un accès à LSASS](../../../../../cheatsheets/windows/reperer-une-attaque/reperer-un-acces-a-lsass.md) traite d'une autre attaque liée à la mémoire, le vol de mots de passe.

## 14.6 Les fichiers et le registre en mémoire

Windows garde en mémoire une partie des fichiers utilisés. On peut en dresser la liste, puis en extraire certains.

```powershell
.\vol -f $mem windows.filescan | Select-String 'MajFacture|Contrats'
.\vol -f $mem -o D:\Affaires\2026-001_MAJFACTURE\03_analyse windows.dumpfiles --virtaddr 0xADRESSE
.\vol -f $mem windows.registry.printkey --key 'Software\Microsoft\Windows\CurrentVersion\Run'
```


La deuxième commande prend l'adresse donnée par la première. La troisième lit la clé `Run` telle qu'elle se trouvait en mémoire. C'est une bonne vérification croisée si la ruche du disque manque ou paraît incomplète.

## 14.7 Comparer mémoire et disque

L'exercice le plus instructif consiste à confronter l'image mémoire au relevé d'état du chapitre 6. Prendre les deux listes de processus et chercher les différences. Quelques-unes sont normales, car les deux relevés n'ont pas eu lieu au même instant. Toute autre différence s'explique, ou se creuse : une commande lancée sur la machine demande à Windows la liste des processus, et un programme installé dans le noyau peut mentir. L'image mémoire, analysée ailleurs, ne passe pas par lui.

## 14.8 À retenir

- La mémoire montre le présent, pas le passé.
- `windows.info` d'abord : si elle échoue, l'image n'est pas exploitable.
- `malfind` produit des faux positifs ; il désigne des endroits à examiner.
- Un processus hors de sa place, ou avec un parent anormal, mérite toujours une explication.

[^c14-vol]: Volatility Foundation, [documentation de Volatility 3](https://volatility3.readthedocs.io/en/latest/).

---
