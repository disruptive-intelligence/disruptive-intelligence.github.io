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

Un dossier par incident, sur un support chiffré, hors du système touché :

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


## 42.2 Nommer les preuves

Un nom qui se trie tout seul : numéro, machine, type, date UTC.

```text
BT-007_PC-214_triage_20260314T0230Z.zip
BT-008_PC-214_memoire_20260314T0245Z.raw
```


## 42.3 Calculer et vérifier les empreintes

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

## 42.4 Tenir la main courante

| À écrire | À éviter |
|---|---|
| « 02:41 UTC. PC-214 isolé par l'EDR. Vérifié : plus de réponse au ping depuis SRV-ADM. » | « PC isolé » |
| « 03:05 UTC. Selon le prestataire, entrée par le VPN. **Non vérifié.** » | « L'attaquant est entré par le VPN » |
| « 03:20 UTC. Erreur : la ligne de 02:41 concerne PC-241. » | Corriger la ligne de 02:41 |

- Une seule personne écrit, les autres lui dictent.
- Les heures sont en UTC. En France : UTC+1 l'hiver, UTC+2 l'été.
- Les captures d'écran reçoivent un numéro et une ligne.

## 42.5 La feuille des indicateurs

| Type | Valeur | Vu sur | Première vue | Confiance | Où il a été cherché |
|---|---|---|---|---|---|
| Domaine | `update-srv-infra[.]xyz` | DC01 | 01/03 | Forte | DNS, proxy, pare-feu |
| Fichier | SHA-256 de `bc.exe` | FS01 | 13/03 | Forte | EDR |
| Compte | `svc_monitor01` | Annuaire | 01/03 | Forte | Tous les contrôleurs |

La dernière colonne évite la fausse assurance : un indicateur « introuvable » n'a de valeur que si l'on sait **où** on l'a cherché. Neutraliser les adresses avec des crochets évite les clics accidentels.

---
