---
title: Chapitre 3 — Monter son laboratoire
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie I — Comprendre avant de toucher
  - index.md
---

## 3.1 Deux machines virtuelles

Le laboratoire repose sur deux ordinateurs simulés, appelés **machines virtuelles** ou VM. La première, `POSTE-LEA`, sera la victime. La seconde, la **station d'analyse**, servira à examiner ce que l'on en a extrait. Les séparer n'est pas un luxe de scène de crime : si l'on analyse sur la machine examinée, chaque outil lancé ajoute ses propres traces et peut recouvrir les anciennes.

La VM a un autre avantage décisif, le **point de contrôle** (*snapshot* ou *checkpoint*). On enregistre l'état de la machine à un instant, et l'on y revient en un clic. On peut ainsi refaire une manipulation autant de fois que nécessaire, ou essayer une variante.

```mermaid
flowchart TB
    H["Votre ordinateur<br/>avec un hyperviseur"] --> V["VM POSTE-LEA<br/>Windows 11, la victime"]
    H --> S["VM STATION<br/>Windows 11, l'analyse"]
    V -->|"collecte sur un disque dédié"| D["Disque PREUVES"]
    D -->|"lecture seule"| S
```


## 3.2 Ce qu'il faut

Un ordinateur avec 16 Go de mémoire suffit, à condition de ne pas lancer les deux VM en même temps, sauf au chapitre 5 et au chapitre 15. Avec 32 Go, on est à l'aise. Prévoir environ 150 Go d'espace libre.

L'**hyperviseur** est le logiciel qui fait tourner les VM. Hyper-V est inclus dans les éditions professionnelles de Windows, VMware Workstation et VirtualBox fonctionnent sur toutes. Le choix a peu d'importance ici. Il faut seulement que la VM dispose d'une puce **TPM virtuelle** et du démarrage sécurisé, exigés par Windows 11.

Pour Windows, Microsoft propose une version d'évaluation de Windows 11 Entreprise, valable 90 jours, à télécharger sur son site.[^c3-eval] Elle est complète et suffit largement. Pendant l'installation, créer un **compte local** nommé `lea`, en choisissant l'option qui permet de joindre un domaine plus tard plutôt qu'un compte Microsoft. Donner à la première machine le nom `POSTE-LEA`, à la seconde le nom `STATION`.

| | POSTE-LEA | STATION |
|---|---|---|
| Rôle | Victime | Analyse |
| Mémoire | 4 Go (un petit volume accélère le chapitre 14) | 8 Go |
| Disque système | 64 Go | 100 Go |
| Second disque | 20 Go, nommé `PREUVES` | — |
| Outils installés | Aucun | Tous |

Le second disque de la victime est important. On y placera les outils de collecte et les preuves recueillies, afin de ne pas écrire sur `C:`. Dans la vraie vie, ce serait un disque USB.

## 3.3 Le réseau

Les deux VM doivent se voir entre elles au chapitre 5, sans exposer le reste du réseau. Pendant l'installation, les laisser accéder à Internet pour les mises à jour et les téléchargements. Ensuite, les placer toutes deux sur un **réseau interne** ou privé de l'hyperviseur, qui ne communique avec rien d'autre. C'est inutile pour notre scénario, qui est inoffensif, mais c'est une habitude à prendre : le jour où l'on analysera un vrai programme malveillant, elle évitera un accident.

> **Ne jamais faire ce cours sur son poste de travail.** Le scénario crée un compte administrateur, modifie le démarrage et efface un journal. Rien n'est dangereux en soi, mais sur un poste professionnel, ces gestes déclencheraient à juste titre une alerte de l'équipe de sécurité.

## 3.4 Les outils de la station

L'essentiel du travail se fait avec des outils gratuits. Les plus importants sont ceux d'**Eric Zimmerman**, une vingtaine de petits programmes dont chacun sait lire un type d'artefact et le transformer en tableau.[^c3-ez] Voici l'ensemble utilisé dans ce cours.

| Outil | Rôle | Chapitre |
|---|---|---|
| Outils Zimmerman | Lire MFT, registre, Prefetch, journaux, raccourcis | 8 à 13 |
| Timeline Explorer | Parcourir et filtrer de grands tableaux CSV | Tous |
| Registry Explorer | Naviguer dans une ruche | 9 |
| KAPE | Collecter et traiter d'un coup | 7 |
| FTK Imager | Créer et ouvrir une image de disque | 7 |
| Hayabusa | Passer les journaux au crible de règles de détection | 12 |
| Volatility 3 | Analyser une capture de mémoire | 14 |
| WinPmem | Capturer la mémoire vive | 6 |
| DB Browser for SQLite | Ouvrir l'historique d'un navigateur | 11 |

### Installer les outils Zimmerman

Les outils demandent le moteur d'exécution **.NET 10** de Microsoft, à installer d'abord (choisir la version *Desktop Runtime*). Un script officiel, `Get-ZimmermanTools`, télécharge ensuite toute la suite et la tient à jour.

1. Télécharger `Get-ZimmermanTools.zip` depuis la page officielle et l'extraire dans `C:\Outils\EZ`, avec 7-Zip plutôt qu'avec l'extracteur de Windows.
2. Ouvrir PowerShell dans ce dossier.
3. Lancer le script.

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\Get-ZimmermanTools.ps1 -Dest C:\Outils\EZ -NetVersion 10
```


La consigne sur 7-Zip a une raison concrète. L'extracteur de Windows recopie sur chaque fichier la marque « vient d'Internet », et .NET refuse alors de charger certaines bibliothèques. On obtient des erreurs incompréhensibles. Pour la même raison, l'auteur demande de ne pas placer ses outils dans `C:\Program Files`.

La mise à jour n'est pas un détail. Windows 11 change régulièrement le format de ses traces, et un outil ancien peut ne rien afficher sans signaler d'erreur. Relancer le script avant chaque enquête, et noter les versions utilisées.

### Installer Volatility 3

Volatility est un programme Python. Installer Python depuis le site officiel, puis créer un environnement séparé.[^c3-vol]

```powershell
python -m venv C:\Outils\vol
C:\Outils\vol\Scripts\pip install volatility3
C:\Outils\vol\Scripts\vol -h
```


La première analyse télécharge des **symboles**, c'est-à-dire la description de la version exacte de Windows examinée. Il faut donc un accès à Internet à ce moment-là, ou récupérer ces fichiers à l'avance.

### Un mot sur l'antivirus

Microsoft Defender signale parfois des outils d'enquête ou leurs règles de détection, car celles-ci contiennent des morceaux de texte propres aux attaques. Sur la station d'analyse, on peut créer une exclusion limitée au dossier `C:\Outils` et au dossier des preuves. On ne désactive jamais l'antivirus de la machine victime : son journal fait partie des traces.

## 3.5 Ranger les preuves

Une enquête produit vite des centaines de fichiers. Mieux vaut fixer l'arborescence avant de commencer.

```text
D:\Affaires\2026-001_MAJFACTURE\
├── 00_journal\      journal d'enquête, mandat, empreintes
├── 01_brut\         ce qui a été collecté, en lecture seule
├── 02_traite\       les CSV produits par les outils
├── 03_analyse\      chronologie, notes, captures d'écran
└── 04_rapport\
```


La règle qui compte est la suivante : rien n'est jamais modifié dans `01_brut`. Tout traitement lit ce dossier et écrit ailleurs. En cas de doute, on peut toujours repartir de l'original et comparer son empreinte.

## 3.6 Manipulation : vérifier l'installation

Sur la station, lancer chaque outil avec son option d'aide. Si les trois commandes affichent une liste d'options, tout est prêt.

```powershell
cd C:\Outils\EZ\net10
.\PECmd.exe --version
.\MFTECmd.exe --version
.\EvtxeCmd\EvtxECmd.exe --version
```


Le nom exact des sous-dossiers peut varier avec la version du script : `Get-ChildItem C:\Outils\EZ -Recurse -Filter *.exe` donne la liste. Terminer en créant un point de contrôle nommé « installation propre » sur chacune des deux VM. C'est à lui que l'on reviendra en cas de problème.

## 3.7 À retenir

- On n'analyse jamais sur la machine que l'on examine.
- Les points de contrôle permettent de recommencer sans crainte.
- Les outils se mettent à jour avant chaque enquête, et leur version se note.
- Le dossier des preuves brutes reste intact du début à la fin.

[^c3-eval]: Microsoft, [Windows 11 Entreprise, version d'évaluation](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-11-enterprise).
[^c3-ez]: Eric Zimmerman, [page officielle des outils](https://ericzimmerman.github.io/), avec les prérequis et la rubrique de dépannage.
[^c3-vol]: Volatility Foundation, [dépôt de Volatility 3](https://github.com/volatilityfoundation/volatility3).

---
