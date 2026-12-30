---
title: Chapitre 6 — Recueillir ce qui va disparaître
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie II — Créer les traces, puis les recueillir
  - index.md
---

## 6.1 L'ordre de volatilité

On change de rôle. L'attaque est finie, on arrive sur le poste. Par quoi commencer ? Par ce qui disparaîtra en premier. Les connexions en cours et les processus n'existent qu'en mémoire et s'évanouissent à l'arrêt. Les fichiers temporaires vivent quelques jours. Le contenu du disque reste là plus longtemps. Cet ordre, dit de volatilité, est formulé depuis 2002 dans un texte de référence, la RFC 3227.[^c6-rfc]

La question qui fâche est toujours la même : faut-il débrancher la machine ? Le vieux réflexe était de couper le courant. Il faisait perdre la mémoire, et sur un disque chiffré il pouvait rendre les données inaccessibles. Aujourd'hui, on isole plutôt la machine du réseau en la laissant allumée. L'attaquant perd la main, et la mémoire reste disponible. On ne coupe brutalement que si une destruction est en cours, par exemple un chiffrement par rançongiciel que rien d'autre n'arrête.

## 6.2 Ouvrir son journal d'enquête

Avant toute commande, on commence le journal. Il est d'une simplicité décevante, et c'est la pièce que l'on regrette le plus de ne pas avoir.

```text
Affaire 2026-001 MAJFACTURE — enquêteur : (nom)
Poste : POSTE-LEA — demande de : (nom, date, référence du mandat)

Heure UTC            Action                                     Résultat
2026-11-19 08:02:10  Arrivée. Poste allumé, session lea ouverte Photo de l'écran
2026-11-19 08:03:00  Heure du poste 09:03:42, heure de référence 09:03:01
                     -> le poste avance de 41 s
2026-11-19 08:04:30  Poste isolé du réseau
2026-11-19 08:06:00  Disque PREUVES branché (E:)
```


L'annexe D donne un modèle vierge.

## 6.3 Manipulation : relever l'état à chaud

On relance sur `POSTE-LEA` le script du chapitre 4. Il est sur `E:`, il ne copie donc rien sur `C:`.

```powershell
powershell -ExecutionPolicy Bypass -File E:\Relever-Etat.ps1
query user
arp -a
ipconfig /displaydns > E:\cache_dns.txt
```


Comparer maintenant les deux relevés.

```powershell
$avant = Import-Csv E:\etat_AVANT\taches.csv
$apres = Import-Csv E:\etat_APRES\taches.csv
Compare-Object $avant $apres -Property Chemin, Action |
    Where-Object SideIndicator -eq '=>'
```


La tâche `MajFacture` doit apparaître immédiatement. Refaire la même comparaison avec `comptes.csv` (propriété `Name`), `administrateurs.csv` et `demarrage.csv`. En cinq minutes, on a trouvé la persistance et le compte ajouté. Voilà ce que vaut une référence.

## 6.4 Pourquoi capturer la mémoire

La mémoire contient ce qu'aucun fichier ne garde : les processus en cours, y compris ceux qui se cachent, les connexions réseau, des morceaux de commandes, parfois un programme malveillant qui n'a jamais touché le disque. Elle contient aussi des mots de passe et des documents ouverts. C'est donc une pièce très sensible, à chiffrer et à limiter aux personnes qui en ont besoin.

Capturer la mémoire est un geste imparfait. Pendant les minutes que dure la copie, la machine continue de vivre, et l'image obtenue mélange des instants légèrement différents. On le sait, on l'accepte, et on le mentionne.

## 6.5 Manipulation : capturer la mémoire

Trois voies existent. La première est celle du terrain, les deux autres ne valent que pour une machine virtuelle.

**Avec WinPmem.** C'est un petit programme libre, sans installation, qui charge un pilote signé le temps de la capture.[^c6-pmem] Le télécharger sur la station, le copier sur `E:`, puis lancer en administrateur :

```powershell
E:\Outils\winpmem_mini_x64_rc2.exe E:\memoire.raw
```


Le nom du fichier change avec la version. Le résultat a la taille de la mémoire de la VM : 4 Go ici. Si Windows refuse le pilote, à cause de l'intégrité de la mémoire ou de l'antivirus, ne pas désactiver ces protections sur un poste réel : passer à un autre outil, par exemple FTK Imager, qui propose « Capture Memory » dans son menu.

**Avec l'hyperviseur.** Une VM se fige de l'extérieur, sans rien lancer à l'intérieur. C'est la capture la plus propre qui soit. Avec VMware, suspendre la machine produit un fichier `.vmem` que Volatility lit directement, à condition de garder à côté le fichier `.vmss` ou `.vmsn`. Avec VirtualBox, une commande écrit la mémoire dans un fichier :

```powershell
VBoxManage debugvm POSTE-LEA dumpvmcore --filename=D:\memoire.elf
```


**Avec Hyper-V**, l'état enregistré demande une conversion. Pour ce cours, WinPmem dans la VM est plus simple.

Quelle que soit la voie, calculer l'empreinte aussitôt et l'inscrire dans le journal.

```powershell
Get-FileHash E:\memoire.raw -Algorithm SHA256
```


## 6.6 Vérifier le chiffrement avant d'éteindre

Beaucoup de postes ont leur disque chiffré par **BitLocker**. Tant que la machine est allumée, le volume est ouvert et tout est lisible. Une fois éteinte, sans la clé de récupération, le disque n'est plus qu'une suite de données sans signification. La vérification prend dix secondes.

```powershell
manage-bde -status C:
manage-bde -protectors -get C:
```


La seconde commande affiche la clé de récupération. En entreprise, elle est en principe conservée dans l'annuaire ou dans la console de gestion. On s'assure de l'avoir **avant** d'éteindre, et on la note comme un secret, pas dans le journal partagé.

## 6.7 À retenir

- On isole, on n'éteint pas, sauf destruction en cours.
- Mémoire d'abord, puis état de la machine, puis disque.
- L'empreinte se calcule tout de suite, pas le soir.
- La clé BitLocker se récupère avant l'arrêt.

[^c6-rfc]: IETF, [RFC 3227 : Guidelines for Evidence Collection and Archiving](https://datatracker.ietf.org/doc/html/rfc3227), 2002.
[^c6-pmem]: Velocidex, [dépôt de WinPmem](https://github.com/Velocidex/WinPmem).

---
