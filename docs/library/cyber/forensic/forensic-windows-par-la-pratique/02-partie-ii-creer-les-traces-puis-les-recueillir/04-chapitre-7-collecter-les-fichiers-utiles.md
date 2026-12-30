---
title: Chapitre 7 — Collecter les fichiers utiles
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie II — Créer les traces, puis les recueillir
  - index.md
---

## 7.1 Tout copier, ou choisir

Deux stratégies se complètent. L'**image complète** copie chaque secteur du disque, y compris l'espace des fichiers supprimés. Elle est exhaustive, mais longue et volumineuse. La **collecte ciblée**, ou triage, ne prend que les fichiers connus pour contenir des traces : quelques centaines de mégaoctets, en quelques minutes.

En réponse à incident, on commence presque toujours par le triage. Il donne les premières réponses pendant que l'on décide si une image complète se justifie. En matière judiciaire ou disciplinaire, l'image complète reste la règle, car on ne peut pas revenir chercher plus tard ce que l'on n'a pas pris.

## 7.2 Pourquoi un copier-coller ne marche pas

On pourrait vouloir copier `C:\Windows\System32\config\SYSTEM` dans l'explorateur. Windows répond que le fichier est utilisé. Les ruches du registre, la table des fichiers et la base SRUM sont ouvertes en permanence par le système. Les outils de collecte contournent ce verrou en lisant le disque directement, sans passer par l'ouverture normale des fichiers. Ils préservent au passage les dates d'origine, ce que ne fait pas une copie ordinaire : on l'a vu, copier un fichier lui donne une nouvelle date de création.

## 7.3 KAPE, l'outil de triage

**KAPE** fait deux choses. Ses *targets* décrivent quels fichiers copier. Ses *modules* décrivent quels outils lancer ensuite sur ces copies. L'usage est gratuit pour se former et en interne ; une mission facturée à un tiers demande une licence. Le téléchargement passe par un formulaire sur le site de Kroll. La documentation est publique.[^c7-kape]

KAPE est livré avec des centaines de définitions. L'une d'elles, `KapeTriage`, rassemble ce qu'il faut pour la plupart des enquêtes : fichiers du système NTFS, registre, journaux, preuves d'exécution, raccourcis, tâches planifiées, base SRUM, corbeille.

## 7.4 Manipulation : le triage

Copier le dossier de KAPE sur le disque `E:` depuis la station. Sur `POSTE-LEA`, en administrateur :

```powershell
cd E:\Outils\KAPE
.\kape.exe --tsource C: --tdest E:\Preuves\kape --target KapeTriage
```


`--tsource` désigne le volume à examiner, `--tdest` le dossier de sortie, `--target` la définition à appliquer. Il n'y a volontairement pas d'option `--tflush` : elle **efface** le dossier de destination avant de commencer, et une erreur de chemin peut coûter cher.

La copie dure quelques minutes. Dans `E:\Preuves\kape`, on retrouve l'arborescence de `C:`, réduite aux fichiers utiles. KAPE dépose aussi ses propres journaux : la liste des fichiers copiés avec leur empreinte, et celle des fichiers ignorés. Les conserver, ils font partie de la preuve.

Calculer enfin l'empreinte de l'ensemble.

```powershell
Get-ChildItem E:\Preuves -Recurse -File -Force | Get-FileHash -Algorithm SHA256 |
    Export-Csv E:\empreintes_collecte.csv -NoTypeInformation -Encoding UTF8
```


## 7.5 Sans KAPE

Si la licence pose problème, plusieurs solutions libres font le même travail. **Velociraptor** peut fabriquer un collecteur autonome : un seul programme, préparé à l'avance, que l'on lance sur le poste. **DFIR-ORC**, publié par l'ANSSI, est conçu pour collecter sur de grands parcs.

Pour apprendre, on peut aussi s'en passer. Les outils Zimmerman savent lire directement la plupart des fichiers verrouillés, à condition d'être administrateur.

```powershell
E:\Outils\EZ\MFTECmd.exe -f 'C:\$MFT' --csv E:\Traite
E:\Outils\EZ\PECmd.exe -d C:\Windows\Prefetch --csv E:\Traite
```


Attention aux apostrophes simples autour de `$MFT`. Avec des guillemets doubles, PowerShell croit que `$MFT` est une variable, la remplace par du vide, et l'outil répond que le fichier n'existe pas. C'est l'erreur de débutant la plus fréquente de tout ce cours.

Cette méthode a un défaut : elle lance beaucoup de programmes sur la machine examinée, et chacun laisse sa trace. Acceptable en laboratoire, à éviter ailleurs.

## 7.6 Redémarrer, puis collecter de nouveau

Voici une expérience que l'on ne peut faire qu'en laboratoire, et qui apprend beaucoup. Plusieurs artefacts ne sont écrits sur le disque qu'à l'arrêt de Windows ou à intervalles réguliers. C'est le cas du ShimCache, écrit à l'arrêt, et de la base SRUM, vidée environ une fois par heure.

1. Faire une première collecte tout de suite, dans `E:\Preuves\kape_1`.
2. Redémarrer la VM, ouvrir la session de `lea`, attendre une heure.
3. Faire une seconde collecte, dans `E:\Preuves\kape_2`.

Au chapitre 10, on comparera les deux. On verra par soi-même que « l'artefact ne contient rien » peut simplement vouloir dire « pas encore ». Au passage, le redémarrage déclenchera les deux mécanismes de persistance, ce qui créera de nouvelles traces à expliquer.

## 7.7 L'image du disque

Sur un vrai poste, on démonterait le disque pour le relier à la station par un **bloqueur en écriture**, un boîtier qui laisse passer les lectures et refuse toute écriture.

![Petit boîtier noir relié à un disque dur par des câbles de données et d'alimentation](../../../../assets/forensic-windows-par-la-pratique-pont-ecriture-bloquee.webp)

*Un bloqueur en écriture portable, entre le disque et la station d'analyse. Image : ErrantX, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portable_forensic_tableau.JPG), domaine public.*

L'outil gratuit le plus répandu pour créer l'image est **FTK Imager**. Le déroulement est toujours le même : choisir le disque physique, le format **E01**, un dossier de destination, renseigner le numéro d'affaire, puis laisser l'outil calculer et vérifier les empreintes. À la fin, un petit fichier texte récapitule tout. Il va directement en annexe du rapport.

Sur une machine virtuelle, le disque est déjà un fichier. VM éteinte, il suffit de copier le `.vhdx` ou le `.vmdk` et d'en calculer l'empreinte. S'il existe des points de contrôle, le disque est réparti en plusieurs fichiers liés : les fusionner ou les exporter depuis l'hyperviseur, sinon la copie sera incomplète. Un fichier `.vhdx` s'ouvre ensuite en lecture seule sur la station, avec une commande de Windows.

```powershell
Mount-DiskImage -ImagePath D:\Affaires\2026-001_MAJFACTURE\01_brut\POSTE-LEA.vhdx -Access ReadOnly
```


Un nouveau lecteur apparaît. On peut alors lancer KAPE ou les outils Zimmerman sur cette lettre, sans jamais toucher à l'original.

## 7.8 Le transfert

Éteindre `POSTE-LEA`, détacher le disque `PREUVES` et l'attacher à `STATION`. Copier son contenu dans `01_brut`, puis vérifier que les empreintes n'ont pas changé en route.

```powershell
$attendu = Import-Csv E:\empreintes_collecte.csv
$racine = 'D:\Affaires\2026-001_MAJFACTURE\01_brut\Preuves'
$ecarts = foreach ($l in $attendu) {
    $copie = $l.Path -replace '^E:\\Preuves', $racine
    if ((Get-FileHash -LiteralPath $copie -Algorithm SHA256).Hash -ne $l.Hash) { $copie }
}
"Fichiers differents ou absents : $(@($ecarts).Count)"
```


Le résultat attendu est zéro. On note le nombre de fichiers et le résultat dans le journal. À partir de maintenant, la machine de Léa peut rester éteinte : tout se passe sur la station.

## 7.9 Manipulation : le traitement automatique

KAPE peut lancer d'un coup tous les outils Zimmerman sur la collecte. Il faut au préalable que leurs programmes se trouvent dans le dossier `Modules\bin` de KAPE.

```powershell
cd C:\Outils\KAPE
.\kape.exe --msource D:\Affaires\2026-001_MAJFACTURE\01_brut\Preuves\kape `
    --mdest D:\Affaires\2026-001_MAJFACTURE\02_traite --module !EZParser
```


On obtient une dizaine de dossiers remplis de fichiers CSV. C'est pratique, et c'est ce que l'on fera en situation réelle. Pour apprendre, il vaut mieux lancer chaque outil à la main, comme le font les chapitres suivants, puis comparer avec cette sortie automatique.

## 7.10 À retenir

- Le triage donne une première réponse, l'image complète garde tout.
- Les fichiers utiles sont verrouillés : il faut un outil de collecte.
- En PowerShell, `'$MFT'` s'écrit entre apostrophes simples.
- Certaines traces ne sont écrites qu'à l'arrêt ou une fois par heure.
- L'empreinte se vérifie après chaque transfert.

[^c7-kape]: Eric Zimmerman, [documentation de KAPE](https://ericzimmerman.github.io/KapeDocs/) et [définitions publiques](https://github.com/EricZimmerman/KapeFiles).

---
