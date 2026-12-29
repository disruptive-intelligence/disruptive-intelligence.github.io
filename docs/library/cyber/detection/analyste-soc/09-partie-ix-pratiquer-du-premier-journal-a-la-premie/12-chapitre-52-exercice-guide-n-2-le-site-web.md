---
title: 'Chapitre 52 — Exercice guidé n° 2 : le site web'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Durée : 30 minutes. Matériel : PowerShell, ou un terminal Linux. Les données sont fictives.*

## 52.1 Les données

**Contexte.** Le WAF signale une injection SQL **bloquée** sur le site de l'entreprise. Enregistrer ces lignes dans `acces.log` :

```text
198.51.100.23 - - [16/Nov/2026:21:02:11 +0100] "GET / HTTP/1.1" 200 5123 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
198.51.100.23 - - [16/Nov/2026:21:02:14 +0100] "GET /contact.php HTTP/1.1" 200 3310 "https://www.exemple.fr/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
203.0.113.77 - - [16/Nov/2026:21:10:01 +0100] "GET /admin HTTP/1.1" 404 512 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:10:01 +0100] "GET /.env HTTP/1.1" 404 512 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:10:02 +0100] "GET /.git/config HTTP/1.1" 404 512 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:10:02 +0100] "GET /backup.zip HTTP/1.1" 404 512 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:10:03 +0100] "GET /depot.php HTTP/1.1" 200 1840 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:11:40 +0100] "GET /article.php?id=7%20UNION%20SELECT%201,2,3 HTTP/1.1" 403 512 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:11:42 +0100] "GET /article.php?id=7%27 HTTP/1.1" 500 240 "-" "python-requests/2.32"
198.51.100.61 - - [16/Nov/2026:21:12:09 +0100] "GET /article.php?id=7 HTTP/1.1" 200 8120 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)"
203.0.113.77 - - [16/Nov/2026:21:14:25 +0100] "POST /depot.php HTTP/1.1" 200 96 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:14:31 +0100] "GET /fichiers/logo.php HTTP/1.1" 200 0 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:14:52 +0100] "POST /fichiers/logo.php HTTP/1.1" 200 54 "-" "python-requests/2.32"
203.0.113.77 - - [16/Nov/2026:21:15:10 +0100] "POST /fichiers/logo.php HTTP/1.1" 200 1977 "-" "python-requests/2.32"
198.51.100.61 - - [16/Nov/2026:21:15:30 +0100] "GET /fichiers/plaquette.pdf HTTP/1.1" 200 884120 "https://www.exemple.fr/" "Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)"
203.0.113.77 - - [16/Nov/2026:21:19:03 +0100] "POST /fichiers/logo.php HTTP/1.1" 200 4821190 "-" "python-requests/2.32"
```


## 52.2 Les questions

1. Qui est le plus actif, et avec quel logiciel ?
2. L'injection SQL a-t-elle réussi ?
3. Quelle requête est vraiment grave ?
4. Des données sont-elles sorties ?
5. Que demander en premier à l'équipe web ?

Une indication : l'alerte du WAF parle d'une requête. Il y en a seize.

## 52.3 Le corrigé

**Question 1 — Qui est le plus actif ?** On extrait la première colonne, l'adresse, puis on compte. Sous PowerShell :

```powershell
Get-Content .\acces.log | ForEach-Object { ($_ -split ' ')[0] } |
    Group-Object | Sort-Object Count -Descending | Select-Object Count, Name
```


Sous Linux :

```bash
awk '{print $1}' acces.log | sort | uniq -c | sort -rn
```


```text
     12 203.0.113.77
      2 198.51.100.61
      2 198.51.100.23
```


L'adresse `203.0.113.77` domine largement. Elle se déclare comme `python-requests`, c'est-à-dire un script, et non un navigateur. Ses quatre premières requêtes reçoivent des `404` en deux secondes, sur `/admin`, `/.env`, `/.git/config` et `/backup.zip` : c'est un balayage, qui cherche des fichiers oubliés par les développeurs. Il ressemble à ce que reçoit n'importe quel site, tous les jours.

**Question 2 — L'injection a-t-elle réussi ?** La requête avec `UNION SELECT` reçoit `403` : elle est bloquée. L'essai suivant est plus discret, une simple apostrophe codée `%27`. Elle passe, et provoque une erreur `500`. L'application est donc **peut-être** vulnérable, puisque ce caractère l'a fait échouer ; il faudra le signaler aux développeurs. Mais rien ne montre une lecture de données par ce chemin.

**Question 3 — Quelle requête est vraiment grave ?** Au lieu de regarder ce qui a été refusé, on garde ce qui a **fonctionné**, c'est-à-dire les réponses `200` :

```bash
grep '^203.0.113.77' acces.log | awk '$9==200 {print $4, $6, $7, $10}'
```


```text
[16/Nov/2026:21:10:03 "GET /depot.php 1840
[16/Nov/2026:21:14:25 "POST /depot.php 96
[16/Nov/2026:21:14:31 "GET /fichiers/logo.php 0
[16/Nov/2026:21:14:52 "POST /fichiers/logo.php 54
[16/Nov/2026:21:15:10 "POST /fichiers/logo.php 1977
[16/Nov/2026:21:19:03 "POST /fichiers/logo.php 4821190
```


L'alerte du WAF n'était que du bruit de fond. La vraie attaque est ici, et aucun outil ne l'a signalée :

1. le balayage trouve `/depot.php`, une page d'envoi de fichiers ;
2. un fichier est envoyé (`POST`, 21:14:25) ;
3. six secondes après, `/fichiers/logo.php` répond : un **programme** se trouve dans le dossier des fichiers déposés ;
4. il reçoit ensuite des ordres par `POST`. C'est une **porte dérobée web** (*webshell*, `T1505.003`).

**Question 4 — Des données sont-elles sorties ?** La dernière réponse pèse **4,8 Mo**, alors que les autres font moins de 2 Ko. Quelque chose est sorti. Le journal ne dit pas quoi, parce que le contenu des échanges n'est pas enregistré ; il dit seulement qu'il y a eu quelque chose, à 21:19:03, et de cette taille. Il faut écrire exactement cela, ni plus ni moins.

**Question 5 — Que demander à l'équipe web ?** L'ordre compte, car certaines demandes détruisent ce dont les autres ont besoin :

- Copier `/fichiers/logo.php` et sa date **avant** de le retirer.
- Donner les processus lancés par le serveur web entre 21:14 et 21:20.
- Couper `/depot.php`, ou mettre le site hors ligne.
- Dire à quoi le serveur avait accès : base de données, mots de passe, réseau interne.
- Chercher d'autres fichiers déposés, même avec une autre extension.

**La leçon** de cet exercice vaut pour toute la carrière d'un analyste : une alerte « bloquée » invite à regarder **tout ce qu'a fait la même adresse**. Celui qui clôt le ticket parce que le WAF a fait son travail laisse une porte dérobée sur le serveur.

---
