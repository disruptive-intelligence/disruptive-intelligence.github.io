---
title: Chapitre 11 — Ce que l'utilisateur a fait
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 11.1 Ouvrir un fichier laisse un raccourci

Quand on ouvre un document, Windows crée un petit fichier `.lnk` dans `AppData\Roaming\Microsoft\Windows\Recent`. C'est lui qui alimente la liste des documents récents. Il contient bien plus qu'un chemin : la taille et les dates du document **au moment de l'ouverture**, le nom et le numéro de série du volume, et parfois le nom de la machine.[^c11-lecmd]

```powershell
$profil = "$brut\C\Users\lea\AppData\Roaming\Microsoft\Windows\Recent"
.\LECmd.exe -d $profil --csv $sortie --csvf raccourcis.csv
```


On y trouve `contrat_alpha` et `tarifs_2026`, les deux documents ouverts avant le vol. La date de création du raccourci correspond à la **première** ouverture, sa date de modification à la **dernière**. Le raccourci survit à la suppression du document, et même au retrait de la clé USB qui le contenait : le numéro de série du volume permet alors de relier un fichier à un support précis.

`contrat_beta.txt` n'a pas de raccourci, puisqu'il n'a jamais été ouvert. Pourtant il est parti dans l'archive avec les autres. Les raccourcis prouvent une consultation, et leur absence ne prouve pas qu'un fichier a été épargné.

## 11.2 Les listes de raccourcis

Un clic droit sur une icône de la barre des tâches affiche les derniers documents de l'application. Ces *Jump Lists* sont stockées dans deux sous-dossiers de `Recent`. Chaque fichier correspond à une application, désignée par un code.

```powershell
.\JLECmd.exe -d $profil --csv $sortie --csvf jumplists.csv
```


L'intérêt est double. On sait avec **quelle application** le document a été ouvert, et l'on retrouve parfois des entrées effacées de la liste des documents récents. Celle de l'explorateur donne les dossiers visités.

## 11.3 Les ShellBags : les dossiers visités

Windows se souvient de la façon dont on a affiché chaque dossier : taille des icônes, tri, position. Ces réglages, appelés **ShellBags**, sont conservés dans `UsrClass.dat` et `NTUSER.DAT`. Ils existent pour les dossiers locaux, mais aussi pour les partages réseau, les clés USB et même l'intérieur des archives ZIP.

```powershell
.\SBECmd.exe -d "$brut\C\Users\lea" --csv $sortie
```


Le dossier `Contrats` doit apparaître, ainsi que le dossier d'extraction. Un ShellBag prouve qu'un dossier a été affiché par ce compte, y compris s'il a été supprimé depuis. Il ne prouve pas que les fichiers qu'il contenait ont été ouverts. La date demande de la prudence : elle est celle de la clé, partagée par plusieurs informations.

## 11.4 Le navigateur

Edge et Chrome partagent la même organisation. L'historique est une base SQLite nommée `History`, dans `AppData\Local\Microsoft\Edge\User Data\Default` pour Edge, et `AppData\Local\Google\Chrome\User Data\Default` pour Chrome.

En copier le fichier dans le dossier de travail, l'ouvrir avec **DB Browser for SQLite**, puis exécuter cette requête dans l'onglet SQL.

```sql
SELECT datetime(start_time / 1000000 - 11644473600, 'unixepoch') AS debut_utc,
       target_path, tab_url, total_bytes
FROM downloads
ORDER BY start_time DESC;
```


La formule étrange convertit les dates. Chrome et Edge comptent les microsecondes depuis le 1er janvier 1601 ; on divise pour obtenir des secondes, puis on retranche l'écart avec 1970, l'origine attendue par SQLite. Le résultat est en UTC.

On voit alors le téléchargement de `maj_facturation.zip`, son adresse, son emplacement et sa taille. La même requête sur la table `urls`, avec la colonne `last_visit_time`, donne les pages visitées. Elle répond souvent à la question suivante : **qu'est-ce qui a amené Léa sur cette page ?** Un message, un moteur de recherche, une publicité ?

SQLECmd automatise cette extraction pour de nombreuses applications.

```powershell
.\SQLECmd\SQLECmd.exe -d "$brut\C\Users\lea" --csv $sortie --hunt
```


Trois limites sont à connaître. Edge et Chrome ne gardent qu'environ 90 jours d'historique. La navigation privée n'écrit presque rien. Et si le profil est synchronisé, une visite peut provenir du téléphone ou de l'ordinateur personnel : avant d'écrire « depuis ce poste », on vérifie.

## 11.5 Les clés USB

Deux endroits se complètent. La clé `SYSTEM\ControlSet001\Enum\USBSTOR` contient le modèle et le numéro de série de chaque support, avec les dates de première et de dernière connexion. Le fichier `C:\Windows\INF\setupapi.dev.log` note l'installation du périphérique, en heure **locale**, contrairement au reste.

Le scénario n'utilise pas de clé, mais l'exercice vaut la peine. En branchant une vraie clé USB dans la VM, y copier un document, l'ouvrir, la retirer, puis chercher : le numéro de série dans `USBSTOR`, le numéro de volume dans le raccourci `.lnk`, le dossier dans les ShellBags. On relie ainsi un support, un fichier et un compte. C'est la base des affaires de fuite interne.

Un point de vigilance : un raccourci prouve l'ouverture d'un fichier **depuis** la clé. La copie d'un fichier **vers** la clé laisse beaucoup moins de traces sur le poste. Le contenu de la clé elle-même est alors nécessaire.

## 11.6 Le Bloc-notes et les petites applications

Le Bloc-notes de Windows 11 conserve les onglets ouverts, même jamais enregistrés, dans `AppData\Local\Packages\Microsoft.WindowsNotepad_8wekyb3d8bbwe\LocalState\TabState`. Écrire une phrase dans un nouvel onglet, fermer sans enregistrer, puis chercher cette phrase dans les fichiers du dossier : elle y est souvent lisible.

Les attaquants utilisent le Bloc-notes comme tout le monde, pour coller une adresse ou un mot de passe. Cette source est récente et encore peu connue.[^c11-w11] Pour le même motif, elle est très intrusive envers l'utilisateur légitime, et ne se consulte que si la mission le justifie.

## 11.7 Ce que l'on sait maintenant

Rassemblons, dans l'ordre, ce que les chapitres 8 à 11 ont établi sans aucun journal particulier.

1. Le compte `lea` a téléchargé `maj_facturation.zip` avec Edge, depuis une adresse connue.
2. Il a lancé `majfacture.exe` deux fois depuis l'explorateur.
3. Le programme a été copié dans `ProgramData`, et ses dates falsifiées.
4. Deux documents du dossier `Contrats` ont été ouverts.
5. Une archive `envoi.zip` a été créée, lue par `majfacture.exe`, puis supprimée.
6. Des octets ont été envoyés par ce programme.

Il manque encore les comptes, les sessions, la persistance et l'effacement du journal. C'est le rôle des chapitres suivants.

## 11.8 À retenir

- Un raccourci garde l'état du document au moment de son ouverture.
- Un ShellBag prouve l'affichage d'un dossier, pas l'ouverture des fichiers.
- L'historique du navigateur donne l'adresse, et la raison de la visite.
- `setupapi.dev.log` est en heure locale : une exception à retenir.

[^c11-lecmd]: Eric Zimmerman, [documentation de LECmd](https://github.com/EricZimmerman/LECmd) et [de JLECmd](https://github.com/EricZimmerman/JLECmd).
[^c11-w11]: Kaspersky, [What makes Windows 11 interesting from a digital forensics perspective](https://securelist.com/forensic-artifacts-in-windows-11/117680/), 2025.

---
