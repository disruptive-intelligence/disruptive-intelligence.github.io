---
title: Chapitre 42 — Ses premières requêtes, pas à pas
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Personne n'écrit une requête de quinze lignes d'un seul coup, même après dix ans de métier. Une requête se construit par étapes : on part large, on regarde, on réduit.*

## 42.1 La recette, valable dans tous les SIEM

La syntaxe change d'un produit à l'autre, mais le chemin est toujours le même :

```mermaid
flowchart LR
    A[1. Période] --> B[2. Source] --> C[3. Regarder<br/>dix lignes] --> D[4. Filtrer] --> E[5. Compter] --> F[6. Trier] --> G[7. Ouvrir<br/>le détail]
```


On fixe d'abord la **période**, parce qu'une recherche sans limite est lente et parfois interrompue par le système. On choisit la **source**. Puis vient l'étape que presque tout le monde saute : **regarder dix lignes**, sans rien filtrer. Elle montre le vrai nom des champs et la forme réelle des valeurs. Dans un SIEM, l'adresse source s'appelle `src_ip`, dans l'autre `IpAddress`, dans un troisième `source.ip`. Une requête sans résultat vient très souvent de là, et non d'une absence d'attaque.

On **filtre** ensuite, une condition à la fois, puis on **compte** et on **trie**. Enfin, on **ouvre le détail** de ce qui dépasse : un tableau de chiffres indique où regarder, il ne remplace pas la lecture de l'événement.

## 42.2 En KQL, gratuitement, dans le navigateur

Microsoft propose un environnement de démonstration déjà rempli de données : [aka.ms/LADemo](https://aka.ms/LADemo). Il demande un compte Microsoft, sans abonnement ni installation. C'est le moyen le plus rapide de faire ses premières requêtes sur de vrais volumes.

**Étape 1 — Regarder.**

```text
SecurityEvent
| take 10
```


On lit les colonnes, on repère celles qui parlent : l'heure, la machine, le compte, le type d'événement. Rien d'autre à cette étape.

**Étape 2 — Compter par type d'événement.**

```text
SecurityEvent
| where TimeGenerated > ago(1d)
| summarize Nombre=count() by EventID, Activity
| order by Nombre desc
```


Cette vue d'ensemble apprend beaucoup sur l'environnement. Quelques types d'événements écrasent tous les autres, et ce sont rarement ceux qui intéressent l'enquêteur.

**Étape 3 — Se concentrer sur les échecs.**

```text
SecurityEvent
| where TimeGenerated > ago(1d) and EventID == 4625
| summarize Echecs=count(), Comptes=dcount(TargetAccount) by IpAddress
| order by Echecs desc
```


Deux chiffres sont calculés pour chaque adresse : le nombre d'échecs, et le nombre de comptes **différents** visés. C'est la combinaison qui compte. Mille échecs sur un seul compte et mille échecs sur neuf cents comptes ne racontent pas la même chose, comme on l'a vu au § 2.2.

**Étape 4 — Voir la forme dans le temps.**

```text
SecurityEvent
| where TimeGenerated > ago(1d) and EventID == 4625
| summarize Echecs=count() by bin(TimeGenerated, 1h)
| render timechart
```


Un graphique montre la **forme** : des échecs répartis sur la journée de travail évoquent des humains, une ligne parfaitement plate un programme, un pic soudain une attaque ou une panne.

Le contenu de la démonstration change. Si une table est vide, élargir la période ou en choisir une autre dans la liste de gauche.

Voici les mots de base du langage. Avec ces huit-là, on lit la plupart des requêtes que l'on rencontre :

| Mot | Sens |
|---|---|
| `where` | Garder les lignes qui remplissent la condition |
| `project` | Choisir les colonnes |
| `extend` | Créer une colonne |
| `summarize … by` | Compter ou calculer par groupe |
| `dcount` | Compter les valeurs différentes |
| `bin` | Découper le temps en tranches |
| `join` | Rapprocher deux tables |
| `has`, `contains` | Mot entier (rapide), morceau de texte (lent) |

## 42.3 En SPL, avec Boss of the SOC

Le jeu **BOTS v3** (*Boss of the SOC*) contient les journaux d'un incident complet, préparés par Splunk pour ses compétitions. Il est déjà indexé, donc sans effet sur la limite de Splunk Free[^s42-bots]. La première recherche est toujours la même, quel que soit le jeu de données :

```text
index=botsv3 earliest=0
| stats count by sourcetype
| sort - count
```


Elle dit **quelles sources existent**. On sait alors ce que l'on pourra chercher, et surtout ce que l'on ne trouvera pas. `earliest=0` demande tout l'historique, ce qui n'est acceptable que sur un jeu d'entraînement. On choisit ensuite une source et l'on descend d'un niveau :

```text
index=botsv3 earliest=0 sourcetype="WinEventLog:Security"
| stats count by EventCode
| sort - count
```


Les deux langages se ressemblent beaucoup, et la traduction devient vite naturelle :

| Mot | Équivalent KQL |
|---|---|
| `search`, `where` | `where` |
| `table`, `fields` | `project` |
| `eval` | `extend` |
| `stats count by` | `summarize count() by` |
| `dc(champ)` | `dcount(champ)` |
| `bin _time span=1h` | `bin(TimeGenerated, 1h)` |
| `rex` | `extract`, `parse` |

## 42.4 Les cinq erreurs de débutant

Ces cinq erreurs, tout le monde les a faites. Les connaître ne les évite pas toujours, mais permet de les reconnaître plus vite.

La première est de **chercher sur tout l'historique**, par peur de manquer quelque chose. La recherche est lente, coûteuse, et parfois arrêtée en route. On commence par une heure, puis on élargit.

La deuxième est de **commencer par la requête finale**, copiée d'un article ou d'un collègue. Quand elle ne renvoie rien, impossible de savoir lequel des six filtres a tout retiré. On repart de la première ligne, et l'on ajoute les autres une par une.

La troisième tient à des détails : une **majuscule**, un **espace** en trop, une barre oblique mal échappée. Le résultat est vide, sans message d'erreur.

La quatrième est de **lire un total sans regarder les lignes**. Dix mille échecs d'authentification impressionnent beaucoup, jusqu'à ce que l'on découvre qu'ils viennent tous d'une seule imprimante dont le mot de passe a expiré.

La cinquième est la plus grave : **croire une recherche vide**. Avant d'écrire « rien trouvé », on vérifie que la source parle, sur la même période, pour la même machine. Le chapitre 18 donne les trois requêtes à utiliser.

[^s42-bots]: Splunk, [Boss of the SOC v3 Dataset](https://github.com/splunk/botsv3).

---
