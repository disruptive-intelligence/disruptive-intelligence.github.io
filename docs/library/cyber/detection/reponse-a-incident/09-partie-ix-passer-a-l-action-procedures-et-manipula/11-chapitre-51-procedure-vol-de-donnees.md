---
title: 'Chapitre 51 — Procédure : vol de données'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 51.1 Couper sans perdre la trace

1. Conserver les journaux de flux **avant** qu'ils ne tournent.
2. Bloquer la destination et l'outil.
3. Isoler la machine source, collecter mémoire et disque.
4. Révoquer les comptes et clés utilisés.
5. Chercher un **second canal** : les attaquants en ont souvent deux.

## 51.2 Répondre à « quoi, combien, quand »

| Élément | Où le trouver |
|---|---|
| **Volume** | Pare-feu, proxy, NetFlow : octets **sortants** par machine et destination |
| **Outil** | EDR, 4688, Prefetch ; un `rclone` renommé garde ses arguments (`copy`, `sync`, `--config`) |
| **Destination** | Fichier `rclone.conf`, configuration WinSCP, historique du navigateur |
| **Données préparées** | Archives récentes et volumineuses, dossiers temporaires, MFT |
| **Données lues** | 5145 et 4663 si l'audit est actif, journaux de l'application |
| **Confirmation** | Un second témoin : SRUM, facture ou journal du service cloud |

```powershell
# Archives de plus de 100 Mo créées ces 30 derniers jours
Get-ChildItem C:\ -Recurse -File -Include *.zip,*.7z,*.rar,*.tar,*.gz -ErrorAction SilentlyContinue |
  Where-Object { $_.Length -gt 100MB -and $_.CreationTime -gt (Get-Date).AddDays(-30) } |
  Select-Object CreationTime, @{n='Mo';e={[int]($_.Length/1MB)}}, FullName

# Configuration rclone, dans tous les profils
Get-ChildItem C:\Users\*\AppData\Roaming\rclone\rclone.conf -Force -ErrorAction SilentlyContinue
```


`rclone.conf` contient des identifiants de l'espace de stockage. **Ne pas s'y connecter** : c'est une preuve à remettre aux enquêteurs, et un accès non autorisé resterait illégal.

## 51.3 Écrire une conclusion honnête

| Ce qu'on peut prouver | Formulation |
|---|---|
| Volume et fichiers | « 380 Go sont sortis entre le 6 et le 13 mars. L'archive contenait les dossiers suivants : … » |
| Volume seul | « 380 Go sont sortis. Le compte avait accès aux dossiers suivants. Nous les considérons comme exposés. » |
| Accès seul | « L'attaquant a eu accès au serveur du 6 au 13 mars. Aucun volume anormal n'a été vu, mais les journaux ne couvrent pas les 6 et 7 mars. » |

## 51.4 Ce qui suit

- qualification avec le DPO, notification à la CNIL sous 72 heures ;
- personnes concernées prévenues si le risque est élevé ;
- clients et partenaires, selon les contrats ;
- **changer tous les secrets** contenus dans les fichiers volés ;
- surveillance des publications pendant plusieurs mois.

---
