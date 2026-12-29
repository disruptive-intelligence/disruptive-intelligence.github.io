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

Le vol de données a remplacé le chiffrement comme premier moyen de pression. Il est aussi plus difficile à enquêter : un fichier copié est toujours à sa place, intact, et rien ne signale qu'il existe désormais en deux exemplaires. L'enquête repose donc sur des traces indirectes, qui s'effacent vite.

## 51.1 Couper sans perdre la trace

La première réaction, bloquer la destination, est la bonne. Il faut seulement la précéder d'une étape : conserver les journaux de flux, qui sont volumineux et que les équipements écrasent en quelques jours.

1. Conserver les journaux de flux **avant** qu'ils ne tournent.
2. Bloquer la destination et l'outil.
3. Isoler la machine source, collecter mémoire et disque.
4. Révoquer les comptes et clés utilisés.
5. Chercher un **second canal** : les attaquants en ont souvent deux.

Le cinquième point évite une déception classique. Une destination bloquée le lundi, et la même quantité de données qui sort le mardi vers un autre service.

## 51.2 Répondre à « quoi, combien, quand »

Ces trois questions viendront du DPO, de l'assureur, de la direction et des personnes concernées. Aucune source ne répond aux trois à la fois. On les rassemble :

| Élément | Où le trouver |
|---|---|
| **Volume** | Pare-feu, proxy, NetFlow : octets **sortants** par machine et destination |
| **Outil** | EDR, 4688, Prefetch ; un `rclone` renommé garde ses arguments (`copy`, `sync`, `--config`) |
| **Destination** | Fichier `rclone.conf`, configuration WinSCP, historique du navigateur |
| **Données préparées** | Archives récentes et volumineuses, dossiers temporaires, MFT |
| **Données lues** | 5145 et 4663 si l'audit est actif, journaux de l'application |
| **Confirmation** | Un second témoin : SRUM, facture ou journal du service cloud |

Sur la machine suspecte, deux recherches donnent souvent un résultat rapide : les archives récentes, puisque l'attaquant regroupe et compresse avant d'envoyer, et la configuration de l'outil de transfert.

```powershell
# Archives de plus de 100 Mo créées ces 30 derniers jours
Get-ChildItem C:\ -Recurse -File -Include *.zip,*.7z,*.rar,*.tar,*.gz -ErrorAction SilentlyContinue |
  Where-Object { $_.Length -gt 100MB -and $_.CreationTime -gt (Get-Date).AddDays(-30) } |
  Select-Object CreationTime, @{n='Mo';e={[int]($_.Length/1MB)}}, FullName

# Configuration rclone, dans tous les profils
Get-ChildItem C:\Users\*\AppData\Roaming\rclone\rclone.conf -Force -ErrorAction SilentlyContinue
```


`rclone.conf` contient des identifiants de l'espace de stockage. **Ne pas s'y connecter** : c'est une preuve à remettre aux enquêteurs, et un accès non autorisé resterait illégal.

L'absence d'archive ne prouve rien, car un attaquant soigneux l'efface après l'envoi. La table des fichiers (MFT) garde parfois la trace de son nom et de sa taille, même après suppression.

## 51.3 Écrire une conclusion honnête

Dans la plupart des enquêtes, on ne sait pas exactement ce qui a été pris. L'écrire clairement protège mieux l'organisation qu'une phrase rassurante démentie trois semaines plus tard. La formulation dépend de ce que l'on peut prouver :

| Ce qu'on peut prouver | Formulation |
|---|---|
| Volume et fichiers | « 380 Go sont sortis entre le 6 et le 13 mars. L'archive contenait les dossiers suivants : … » |
| Volume seul | « 380 Go sont sortis. Le compte avait accès aux dossiers suivants. Nous les considérons comme exposés. » |
| Accès seul | « L'attaquant a eu accès au serveur du 6 au 13 mars. Aucun volume anormal n'a été vu, mais les journaux ne couvrent pas les 6 et 7 mars. » |

Dans le troisième cas, la phrase sur les journaux manquants est la plus importante du paragraphe. « Aucune trace d'exfiltration » n'a pas le même sens quand tout était enregistré et quand deux jours sur huit ont disparu.

## 51.4 Ce qui suit

Une fois les données sorties, elles ne reviennent pas. Le travail porte désormais sur les conséquences :

- qualification avec le DPO, notification à la CNIL sous 72 heures ;
- personnes concernées prévenues si le risque est élevé ;
- clients et partenaires, selon les contrats ;
- **changer tous les secrets** contenus dans les fichiers volés ;
- surveillance des publications pendant plusieurs mois.

Le quatrième point est technique et souvent négligé. Les partages de fichiers contiennent des exports de mots de passe, des clés de connexion, des schémas réseau et des contrats de maintenance. Les données volées aujourd'hui sont le matériel de reconnaissance de l'attaque suivante.

---
