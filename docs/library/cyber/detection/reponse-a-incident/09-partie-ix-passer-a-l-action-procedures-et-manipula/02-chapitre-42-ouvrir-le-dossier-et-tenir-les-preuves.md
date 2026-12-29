---
title: Chapitre 42 — Ouvrir le dossier et tenir les preuves
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 42.1 L'arborescence

Le dossier s'ouvre dès la première heure, quand il paraît encore disproportionné. Trois jours plus tard, il contiendra des centaines de fichiers venus de cinq personnes, et il sera trop tard pour y mettre de l'ordre. On crée donc un dossier par incident, sur un support chiffré, hors du système touché :

```text
BLACKTIDE/
  00_main-courante/
  01_preuves-originales/     lecture seule, personne ne travaille ici
  02_copies-de-travail/
  03_analyses/
  04_chronologie/
  05_indicateurs/
  06_decisions-et-points/
  07_juridique/
```


La séparation entre les **preuves originales** et les **copies de travail** est la plus importante. Personne n'ouvre un original pour l'analyser : on en fait une copie, et c'est elle que l'on manipule. Si un outil la modifie ou si quelqu'un se trompe, il suffit d'en refaire une. Le dossier juridique reste à part, avec des droits plus restreints, car il contient des échanges avec l'avocat que l'équipe technique n'a pas à lire.

## 42.2 Nommer les preuves

Un fichier nommé `memoire_finale_v2.raw` ne veut plus rien dire au bout d'une semaine. Le nom doit se trier tout seul et répondre à trois questions sans ouvrir le fichier : quelle machine, quel type de preuve, quel moment. On combine un numéro d'ordre, la machine, le type et la date en UTC :

```text
BT-007_PC-214_triage_20260314T0230Z.zip
BT-008_PC-214_memoire_20260314T0245Z.raw
```


Le numéro est celui de la fiche de preuve et de la ligne correspondante dans la main courante. On peut ainsi partir d'une phrase du rapport, retrouver la preuve qui la soutient, puis savoir qui l'a collectée et quand.

## 42.3 Calculer et vérifier les empreintes

L'empreinte se calcule **au moment de la collecte**, avant la première copie. C'est elle qui permettra de démontrer, des mois plus tard, que le fichier analysé est bien celui qui a été prélevé. La première commande enregistre les empreintes de tout un dossier, la seconde les recalcule et n'affiche que ce qui a changé :

```powershell
# Au moment de la collecte
Get-ChildItem E:\collecte -File -Recurse |
  Get-FileHash -Algorithm SHA256 |
  Select-Object Hash, Path |
  Export-Csv E:\empreintes.csv -NoTypeInformation -Encoding utf8

# Plus tard : lister les fichiers dont l'empreinte a changé
Import-Csv E:\empreintes.csv | Where-Object {
  (Get-FileHash $_.Path -Algorithm SHA256).Hash -ne $_.Hash
}
```


Aucune ligne affichée à la seconde commande : rien n'a changé. Sous Linux, `sha256sum` fait le même travail.

Le fichier `empreintes.csv` se conserve ailleurs que sur le disque qu'il décrit, et sa propre empreinte se note à la main sur la fiche de preuve. Une personne capable de modifier une preuve saurait aussi modifier la liste rangée juste à côté.

## 42.4 Tenir la main courante

La main courante est le document que l'on néglige le plus et que l'on relit le plus. Elle sert à la relève de nuit, au rapport, à l'assureur et parfois à un juge. Elle n'a pas besoin d'être bien écrite, elle a besoin d'être précise :

| À écrire | À éviter |
|---|---|
| « 02:41 UTC. PC-214 isolé par l'EDR. Vérifié : plus de réponse au ping depuis SRV-ADM. » | « PC isolé » |
| « 03:05 UTC. Selon le prestataire, entrée par le VPN. **Non vérifié.** » | « L'attaquant est entré par le VPN » |
| « 03:20 UTC. Erreur : la ligne de 02:41 concerne PC-241. » | Corriger la ligne de 02:41 |

La troisième ligne du tableau étonne souvent. On ne corrige jamais une ligne passée, on en ajoute une nouvelle qui la rectifie. Un journal sans aucune erreur ni rature, rédigé d'un trait, inspire d'ailleurs moins confiance qu'un journal qui montre ses hésitations.

Quelques règles pratiques :

- Une seule personne écrit, les autres lui dictent.
- Les heures sont en UTC. En France : UTC+1 l'hiver, UTC+2 l'été.
- Les captures d'écran reçoivent un numéro et une ligne.

## 42.5 La feuille des indicateurs

Au fil de l'enquête, chacun découvre des adresses, des noms de fichiers et des comptes. S'ils restent dans des conversations, la moitié ne sera jamais recherchée ailleurs. Une feuille unique les rassemble :

| Type | Valeur | Vu sur | Première vue | Confiance | Où il a été cherché |
|---|---|---|---|---|---|
| Domaine | `update-srv-infra[.]xyz` | DC01 | 01/03 | Forte | DNS, proxy, pare-feu |
| Fichier | SHA-256 de `bc.exe` | FS01 | 13/03 | Forte | EDR |
| Compte | `svc_monitor01` | Annuaire | 01/03 | Forte | Tous les contrôleurs |

La dernière colonne évite la fausse assurance : un indicateur « introuvable » n'a de valeur que si l'on sait **où** on l'a cherché. Neutraliser les adresses avec des crochets évite les clics accidentels.

---
