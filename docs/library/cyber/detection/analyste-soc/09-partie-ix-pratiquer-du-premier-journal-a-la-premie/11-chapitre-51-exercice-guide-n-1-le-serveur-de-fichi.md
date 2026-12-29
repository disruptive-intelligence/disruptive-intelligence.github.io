---
title: 'Chapitre 51 — Exercice guidé n° 1 : le serveur de fichiers'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Durée : 30 minutes. Matériel : PowerShell, sans droits particuliers. Les données sont fictives. Prenez vraiment le temps de chercher : lire le corrigé tout de suite donne l'impression d'avoir compris, ce qui n'est pas la même chose.*

## 51.1 Les données

**Contexte.** Un collègue signale un compte inconnu, `mainten`, sur le serveur SRV-FIC. Enregistrer ces lignes dans `evenements.csv`. Les heures sont celles de Paris, donc UTC + 1 à cette date :

```text
Heure,Machine,Id,Compte,Source,Type,Detail
2026-11-16 08:01:12,SRV-FIC,4624,a.morel,PC-COMPTA-04,3,Kerberos
2026-11-16 08:04:55,SRV-FIC,4624,svc-sauvegarde,SRV-SAUV,3,Kerberos
2026-11-16 08:12:30,SRV-FIC,4625,a.morel,PC-ACCUEIL-02,3,0xC000006A
2026-11-16 08:12:31,SRV-FIC,4625,b.petit,PC-ACCUEIL-02,3,0xC000006A
2026-11-16 08:12:31,SRV-FIC,4625,c.robert,PC-ACCUEIL-02,3,0xC000006A
2026-11-16 08:12:32,SRV-FIC,4625,d.leroy,PC-ACCUEIL-02,3,0xC0000064
2026-11-16 08:12:33,SRV-FIC,4625,e.garnier,PC-ACCUEIL-02,3,0xC000006A
2026-11-16 08:12:34,SRV-FIC,4625,adm-fic,PC-ACCUEIL-02,3,0xC000006A
2026-11-16 08:12:35,SRV-FIC,4624,support,PC-ACCUEIL-02,3,NTLM
2026-11-16 08:12:35,SRV-FIC,4672,support,-,-,Privileges administrateur
2026-11-16 08:15:02,SRV-FIC,4625,f.simon,PC-RH-01,2,0xC000006A
2026-11-16 08:15:20,SRV-FIC,4624,f.simon,PC-RH-01,3,Kerberos
2026-11-16 08:19:41,SRV-FIC,7045,support,-,-,Service PSEXESVC : %SystemRoot%\PSEXESVC.exe
2026-11-16 08:20:03,SRV-FIC,4688,SYSTEM,-,-,PSEXESVC.exe > cmd.exe
2026-11-16 08:20:44,SRV-FIC,4688,SYSTEM,-,-,cmd.exe > net.exe user mainten /add
2026-11-16 08:20:44,SRV-FIC,4720,mainten,-,-,Cree par SYSTEM
2026-11-16 08:21:10,SRV-FIC,4732,mainten,-,-,Ajoute au groupe Administrateurs
2026-11-16 08:26:18,SRV-FIC,4624,mainten,PC-ACCUEIL-02,10,NTLM
2026-11-16 08:30:00,SRV-FIC,4624,svc-sauvegarde,SRV-SAUV,3,Kerberos
2026-11-16 08:41:37,SRV-FIC,1102,mainten,-,-,Journal Security efface
```


## 51.2 Les questions

1. Quels types d'événements sont présents, et lesquels sont rares ?
2. Qui échoue à se connecter, depuis où, sur combien de comptes ?
3. L'un de ces essais a-t-il réussi ?
4. Que s'est-il passé ensuite ?
5. Verdict, étendue, premiers gestes ?

Essayez de répondre avant de lire la suite, même à moitié, même au crayon. Un conseil : commencez par lire les vingt lignes d'une traite, sans outil, et notez celles qui vous arrêtent.

## 51.3 Le corrigé

**Question 1 — Compter par type.** On charge le fichier, puis on regroupe les lignes par numéro d'événement :

```powershell
$e = Import-Csv .\evenements.csv
$e | Group-Object Id | Sort-Object Count -Descending | Select-Object Count, Name
```


```text
Count Name
----- ----
    7 4625
    6 4624
    2 4688
    1 1102
    1 4732
    1 4720
    1 4672
    1 7045
```


Les événements rares racontent l'histoire : un service installé, un compte créé, un ajout à un groupe, un **journal effacé**. Avant même de connaître le détail, on sait déjà que ce n'est pas une matinée ordinaire.

**Question 2 — Regrouper les échecs par source.** On garde les 4625, et l'on compte pour chaque machine le nombre de comptes **différents** visés :

```powershell
$e | Where-Object Id -eq 4625 | Group-Object Source |
    Select-Object Count, Name, @{n='Comptes';e={($_.Group.Compte | Sort-Object -Unique).Count}}
```


```text
Count Name          Comptes
----- ----          -------
    6 PC-ACCUEIL-02       6
    1 PC-RH-01            1
```


PC-ACCUEIL-02 essaie **six comptes différents en quatre secondes**. Aucun humain ne tape aussi vite : c'est une pulvérisation de mots de passe, faite par un programme. PC-RH-01 présente une erreur, puis une réussite 18 secondes après ; quelqu'un s'est simplement trompé en tapant. Un détail est amusant : `d.leroy` renvoie `0xC0000064`, compte inexistant. L'attaquant travaille avec une liste de noms qui n'est pas à jour, peut-être récupérée ailleurs il y a longtemps.

**Question 3 — Chercher la réussite de la même source.** Des échecs seuls ne sont qu'une tentative. La vraie question est de savoir si l'un des essais a fonctionné :

```powershell
$e | Where-Object { $_.Source -eq 'PC-ACCUEIL-02' -and $_.Id -eq 4624 } |
    Format-Table Heure, Compte, Type, Detail
```


```text
Heure               Compte  Type Detail
-----               ------  ---- ------
2026-11-16 08:12:35 support 3    NTLM
2026-11-16 08:26:18 mainten 10   NTLM
```


Le compte `support` est tombé à 08:12:35, une seconde après le dernier échec. Le 4672 qui suit montre qu'il possède des droits d'administration. C'est un cas classique : un compte partagé, ancien, au mot de passe facile, que tout le monde avait oublié.

**Question 4 — Dérouler la suite.** On prend tout ce qui se passe après cette réussite, pour les comptes concernés :

```powershell
$e | Where-Object { $_.Heure -gt '2026-11-16 08:12:34' -and $_.Compte -in 'support','SYSTEM','mainten' } |
    Format-Table Heure, Id, Compte, Detail
```


En associant chaque fait à sa technique ATT&CK, on obtient un récit complet :

| Heure | Fait | Technique |
|---|---|---|
| 08:12:35 | `support` ouvre une session, avec des droits élevés | `T1110.003`, `T1078` |
| 08:19:41 | PsExec installe son service | `T1569.002`, `T1021.002` |
| 08:20:44 | Compte `mainten` créé par le système | `T1136.001` |
| 08:21:10 | `mainten` devient administrateur | `T1098.007` |
| 08:26:18 | Connexion RDP avec `mainten` | `T1021.001` |
| 08:41:37 | Journal Security effacé | `T1685.005` |

**Question 5 — Conclure.** Le verdict est un **vrai positif**, de sévérité haute à critique selon les données que contient le serveur.

L'étendue est d'au moins deux machines, et c'est le point le plus important. **PC-ACCUEIL-02 est la source** : ce poste d'accueil est le premier compromis, et rien, dans ces lignes, n'explique encore comment. Les premiers gestes consistent à isoler les deux machines, désactiver `support` et `mainten`, garder les preuves et escalader.

Plusieurs questions restent ouvertes, et un bon ticket les écrirait. `support` a-t-il servi ailleurs ? Le même mot de passe existe-t-il sur d'autres serveurs ? Que s'est-il passé entre 08:26 et 08:41, pendant le quart d'heure où l'attaquant avait un bureau à distance ouvert ?

**Le piège** était de s'arrêter à la suppression de `mainten`, puisque c'est de lui que parlait le collègue. Ce compte est la conséquence, pas la cause. Le supprimer sans rien faire d'autre laisserait à l'attaquant le compte `support` et le poste d'accueil.

**Pourquoi voit-on encore tout**, alors que le journal a été effacé ? Parce que ces lignes viennent du SIEM. Sur le serveur, le journal est vide. C'est tout l'intérêt de la centralisation, en un seul exemple.

---
