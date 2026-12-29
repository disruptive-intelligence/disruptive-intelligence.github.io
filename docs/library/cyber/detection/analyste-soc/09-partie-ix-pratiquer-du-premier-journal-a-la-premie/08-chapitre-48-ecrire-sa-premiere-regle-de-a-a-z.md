---
title: Chapitre 48 — Écrire sa première règle, de A à Z
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Ce chapitre écrit une règle complète, de l'idée à la mise en service. Elle est testée d'abord sans SIEM, puis dans le laboratoire. L'exemple est volontairement simple : détecter la création d'un compte local en ligne de commande (`T1136.001`). La méthode, elle, sert pour toutes les autres.*

## 48.1 Écrire l'idée en français

Tout commence par une phrase en français. Si l'on n'arrive pas à l'écrire clairement, la règle ne sera pas claire non plus :

> « Je veux savoir quand quelqu'un crée un compte local avec `net user … /add` ou `New-LocalUser`, car un attaquant s'en sert pour revenir. »

Le « car » de cette phrase est important : il dit pourquoi cette action nous intéresse, et il servira plus tard à l'analyste qui recevra l'alerte. Trois vérifications précèdent l'écriture :

- **Quel journal ?** Création de processus, avec la ligne de commande : Sysmon 1 ou 4688.
- **Est-il collecté** sur tous les postes ?
- **Qui le fait légitimement ?** L'équipe postes, un outil de déploiement.

La troisième évite une mauvaise surprise. Si l'équipe chargée des postes crée vingt comptes locaux par jour, la règle sera inutilisable telle quelle, et mieux vaut le savoir maintenant.

## 48.2 Installer l'outil

`sigma-cli` est l'outil officiel du projet. Il vérifie les règles, les teste et les convertit. Avec Python installé, dans un dossier de travail :

```powershell
python -m pip install sigma-cli
sigma plugin install splunk
sigma plugin install elasticsearch
sigma plugin install sysmon
sigma plugin install windows
```


Les quatre dernières lignes ajoutent des extensions : deux pour les SIEM visés, deux pour savoir comment s'appellent les champs dans les journaux de Windows et de Sysmon.

## 48.3 Écrire la règle

On enregistre ce texte dans un fichier `compte.yml` :

```yaml
title: Compte local créé en ligne de commande
id: 7c1d2f0e-4a39-4a55-8f0c-2b7c5d9e6a31
status: experimental
description: Détecte la création d'un compte local avec net.exe ou PowerShell.
references:
    - https://attack.mitre.org/techniques/T1136/001/
author: Votre nom
date: 2026-12-29
tags:
    - attack.persistence
    - attack.t1136.001
logsource:
    category: process_creation
    product: windows
detection:
    selection_net:
        Image|endswith:
            - '\net.exe'
            - '\net1.exe'
        CommandLine|contains|all:
            - ' user '
            - '/add'
    selection_powershell:
        CommandLine|contains: 'New-LocalUser'
    condition: 1 of selection_*
falsepositives:
    - Préparation des postes, outil de déploiement
level: medium
```


Trois détails méritent une explication. `net.exe` transmet son travail à `net1.exe`, un second programme ; si l'on n'en prévoit qu'un, un attaquant qui lance directement l'autre passera inaperçu. `' user '` est entouré d'espaces, pour ne pas attraper `net use`, qui sert à connecter un lecteur réseau et que l'on voit toute la journée. Enfin, `id` est un numéro unique, qui suivra la règle toute sa vie ; on en crée un avec `[guid]::NewGuid()`.

On contrôle ensuite l'écriture :

```powershell
sigma check compte.yml
```


La réponse attendue se termine par `No validation issues found.` L'outil vérifie la forme, pas le raisonnement : une règle parfaitement écrite peut très bien ne rien détecter.

## 48.4 Tester sans SIEM

D'où l'étape suivante. `sigma match` confronte la règle à un journal local, sans aucun SIEM. On enregistre quatre événements dans `processus.jsonl`, deux qui doivent déclencher une alerte et deux qui doivent rester silencieux :

```json
{"UtcTime":"2026-11-16 07:20:44","Image":"C:\\Windows\\System32\\net.exe","CommandLine":"net  user essai-soc * /add","ParentImage":"C:\\Windows\\System32\\cmd.exe"}
{"UtcTime":"2026-11-16 07:31:02","Image":"C:\\Windows\\System32\\net.exe","CommandLine":"net use P: \\\\srv-fic\\partage","ParentImage":"C:\\Windows\\explorer.exe"}
{"UtcTime":"2026-11-16 07:44:19","Image":"C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe","CommandLine":"powershell New-LocalUser -Name essai2","ParentImage":"C:\\Windows\\System32\\cmd.exe"}
{"UtcTime":"2026-11-16 07:50:00","Image":"C:\\Windows\\System32\\net.exe","CommandLine":"net user","ParentImage":"C:\\Windows\\System32\\cmd.exe"}
```


```powershell
sigma match compte.yml -e processus.jsonl --product windows --category process_creation
```


Résultat obtenu :

```text
2026-11-16T07:20:44+00:00 [medium] Compte local créé en ligne de commande
  CommandLine: net  user essai-soc * /add
2026-11-16T07:44:19+00:00 [medium] Compte local créé en ligne de commande
  CommandLine: powershell New-LocalUser -Name essai2
4 events processed, 2 matches of 1 rule.
```


Les deux créations sont trouvées. `net use` et `net user` seul ne déclenchent rien. **Tester ce qui doit rester silencieux** compte autant que tester ce qui doit alerter. Beaucoup de règles sont livrées sans ce second contrôle, et c'est en production que l'on découvre qu'elles se déclenchent à chaque lecteur réseau connecté.

## 48.5 Convertir pour son SIEM

La règle fonctionne, il reste à la traduire dans le langage de son SIEM. Pour Splunk avec Sysmon :

```powershell
sigma convert -t splunk -p sysmon compte.yml
```


```text
EventID=1 (((Image IN ("*\\net.exe", "*\\net1.exe")) CommandLine="* user *" CommandLine="*/add*") OR CommandLine="*New-LocalUser*")
```


On reconnaît les deux sélections, reliées par un `OR`. On ajoute l'index devant, puis on lance la recherche sur **30 jours**, sans créer d'alerte. Le nombre de résultats est précieux : c'est le bruit que la règle fera une fois en service. Zéro résultat ne garantit rien, d'ailleurs ; il peut vouloir dire que tout va bien, ou que le champ s'appelle autrement.

## 48.6 Provoquer l'événement dans la VM

Pour lever ce doute, on provoque l'événement soi-même. Dans la machine de test uniquement, en administrateur :

```powershell
net user essai-soc * /add
net user essai-soc /delete
```


La première commande demande un mot de passe et **crée** un compte. La seconde le **supprime**. On observe alors : l'alerte arrive-t-elle, et en combien de temps ? L'événement 4720 confirme-t-il la création ? Si l'alerte met vingt minutes à apparaître, ce n'est pas un détail, puisque l'attaquant aura vingt minutes d'avance.

## 48.7 Écrire la fiche de traitement

La règle est prête, et il manque encore la moitié du travail. Quelqu'un va recevoir cette alerte, probablement sans vous connaître. La fiche de traitement lui dit quoi en faire :

| Rubrique | Contenu |
|---|---|
| **Sens** | Un compte local vient d'être créé en ligne de commande |
| **Vérifier** | Qui, sur quelle machine, quel parent, compte ajouté aux administrateurs (4732) ? |
| **Bénin si** | Outil de déploiement, ou demande de l'équipe postes |
| **Grave si** | Compte système, serveur, nuit, parent inattendu |
| **Agir** | Désactiver le compte, isoler si d'autres signes, escalader |

Elle prend dix minutes à écrire, et fait gagner ce temps à chaque déclenchement. Elle oblige aussi à se demander à quoi ressemble le cas bénin, ce qui améliore souvent la règle elle-même.

## 48.8 Ce que cette règle ne voit pas

Une règle honnête s'accompagne de ses limites. Celle-ci ne verra pas :

- un compte créé par l'interface graphique ;
- un compte créé par un programme, sans ligne de commande ;
- un compte de **domaine** créé depuis un autre outil.

L'événement **4720**, produit par Windows à chaque création de compte, les verrait presque tous. Pourquoi alors avoir écrit une règle sur la ligne de commande ? Parce que 4720 dit qu'un compte a été créé, mais pas comment. Une bonne détection combine souvent les deux : 4720 pour ne rien rater, la ligne de commande pour comprendre.

---
