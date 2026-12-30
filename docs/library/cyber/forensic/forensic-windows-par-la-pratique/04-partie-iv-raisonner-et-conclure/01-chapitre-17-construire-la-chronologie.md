---
title: Chapitre 17 — Construire la chronologie
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie IV — Raisonner et conclure
  - index.md
---

## 17.1 Du tas de traces au récit

À ce stade, une dizaine de fichiers CSV contiennent chacun une partie de l'histoire. Séparés, ils sont muets. Réunis dans un seul tableau trié par heure, ils se répondent : un téléchargement à 9 h 11, un lancement à 9 h 14, une copie à 9 h 22, une archive à 9 h 31. La chronologie est l'outil de raisonnement principal de l'enquêteur, bien plus que n'importe quel logiciel.

Il en existe deux sortes. La **chronologie complète** rassemble tout, des centaines de milliers de lignes ; on la consulte pour explorer. La **chronologie de l'affaire** ne contient que les faits retenus, une trentaine de lignes, chacune avec sa source ; c'est elle qui va dans le rapport. L'erreur est de vouloir livrer la première.

## 17.2 Manipulation : fusionner les sources

Ce petit script réunit les journaux, le Prefetch et le journal USN dans un tableau commun. L'enregistrer sous `Fusion-Chronologie.ps1` sur la station.

```powershell
param([string]$Evtx, [string]$Prefetch, [string]$Usn, [string]$Sortie = 'chronologie.csv')
$c = [Globalization.CultureInfo]::InvariantCulture

function Ligne($heure, $source, $quoi, $detail) {
    if (-not $heure) { return }
    [pscustomobject]@{
        HeureUTC = ([datetime]::Parse($heure, $c)).ToString('yyyy-MM-dd HH:mm:ss.fff', $c)
        Source = $source; Evenement = $quoi; Detail = $detail; Commentaire = ''
    }
}

$lignes = @(
    if ($Evtx) { Import-Csv $Evtx | ForEach-Object {
        Ligne $_.TimeCreated "$($_.Channel) $($_.EventId)" $_.MapDescription `
            (@($_.UserName, $_.PayloadData1, $_.ExecutableInfo | Where-Object { $_ }) -join ' | ') } }
    if ($Prefetch) { Import-Csv $Prefetch | ForEach-Object {
        Ligne $_.RunTime 'Prefetch' 'Execution' $_.ExecutableName } }
    if ($Usn) { Import-Csv $Usn | ForEach-Object {
        Ligne $_.UpdateTimestamp 'Journal USN' $_.UpdateReasons "$($_.ParentPath)\$($_.Name)" } }
)
$lignes | Sort-Object HeureUTC | Export-Csv $Sortie -NoTypeInformation -Encoding UTF8
"$($lignes.Count) lignes dans $Sortie"
```


```powershell
cd D:\Affaires\2026-001_MAJFACTURE\02_traite
.\Fusion-Chronologie.ps1 -Evtx evenements.csv -Prefetch prefetch_Timeline.csv -Usn usn.csv `
    -Sortie ..\03_analyse\chronologie.csv
```


Le script a été essayé sur de petits fichiers. Sur un journal USN complet, il peut prendre plusieurs minutes et beaucoup de mémoire : filtrer d'abord la période utile dans Timeline Explorer, puis exporter. La colonne vide, `Commentaire`, est la plus importante. C'est là que l'on écrit ce que l'on comprend.

## 17.3 Partir d'un point sûr

Devant un tableau de cent mille lignes, on ne lit pas du début à la fin. On choisit un **point d'ancrage**, un fait daté dont on est certain, puis on s'en éloigne petit à petit.

1. Prendre un fait solide. Ici, la création du compte `support_lab`, dans l'événement 4720.
2. Regarder les cinq minutes avant et les cinq minutes après, toutes sources confondues.
3. Repérer un nouvel élément : un nom de fichier, un compte, une adresse.
4. Chercher cet élément partout, sur toute la durée.
5. Recommencer avec ce que l'on vient de trouver.

On appelle cela pivoter. En trois ou quatre pivots, on remonte de `support_lab` à la commande encodée, de celle-ci à `MajFacture`, de `MajFacture` au premier lancement, et du lancement à la page de téléchargement.

## 17.4 Remonter jusqu'au début

Il faut toujours chercher **le premier** événement anormal, et non le premier que l'on a trouvé. La question à se poser est : « comment ceci est-il arrivé là ? ». Le programme vient d'une archive, l'archive d'un site, le site d'un lien, le lien d'un message. On s'arrête quand la chaîne sort du poste, ou quand on ne peut plus répondre.

Ce point de départ a des conséquences directes. Si l'on se trompe de trois jours, on restaure une sauvegarde déjà compromise.

## 17.5 Les outils de chronologie complète

Pour un dossier important, **Plaso** extrait automatiquement les dates de centaines de types de fichiers à partir d'une image de disque, et **Timesketch** permet à plusieurs enquêteurs d'annoter la même chronologie. Ils tournent plutôt sous Linux ou dans des conteneurs. Ils demandent un peu d'installation et donnent un volume impressionnant de données. On y vient naturellement quand la méthode manuelle est maîtrisée[^c17-plaso] ; commencer par eux noie le débutant.

## 17.6 À retenir

- Une chronologie pour explorer, une autre pour convaincre.
- On part d'un fait sûr et l'on pivote.
- Chaque ligne retenue porte sa source.
- On cherche le premier événement, pas le plus visible.

[^c17-plaso]: Projet [Plaso](https://plaso.readthedocs.io/) et projet [Timesketch](https://timesketch.org/).

---
