---
title: Chapitre 31 — Techniques de hunting concrètes
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VI — Threat hunting
  - index.md
---

Les techniques qui suivent reposent toutes sur la même idée. Dans un parc de plusieurs centaines de machines, ce qui est normal est **fréquent**, parce que tout le monde utilise les mêmes logiciels et suit les mêmes horaires. Un attaquant, lui, est presque toujours seul de son espèce. On ne cherche donc pas directement le mal, on cherche le rare, le régulier ou le nouveau, puis on l'explique.

## 31.1 Compter le rare (*stacking*)

Le *stacking* consiste à empiler des événements semblables et à regarder les plus petites piles. « Quels sont les processus les plus rares exécutés sur le parc cette semaine ? » La requête compte les **machines**, pas les exécutions : un malware lancé mille fois sur un seul poste reste rare.

```text
index=sysmon EventCode=1 earliest=-7d
| stats dc(host) as postes count min(_time) as premiere by Image
| where postes <= 2
| sort postes - count
```


Un programme présent sur un ou deux postes sur cinq cents mérite une question simple : pourquoi ce poste, et lui seul, exécute-t-il ce binaire ? La réponse est souvent banale, un logiciel métier ou un outil installé par quelqu'un de curieux. On compare aussi le **chemin**, car un `svchost.exe` lancé hors de `System32` saute alors aux yeux.

![Barres décroissantes : programmes présents sur 500 postes jusqu'à ceux présents sur un seul](../../../../assets/analyste-soc-longue-traine.webp)

*Le rare se trouve à droite. Figure du cours, données simulées.*

## 31.2 Trouver un battement

Un programme qui appelle son serveur le fait à intervalle régulier. On calcule donc, pour chaque couple « poste et destination », le temps écoulé entre deux connexions, puis la moyenne et la variation de ce temps :

```text
index=proxy earliest=-24h
| sort 0 _time
| streamstats current=f last(_time) as precedent by src_ip dest
| eval intervalle=_time-precedent
| stats avg(intervalle) as moyenne stdev(intervalle) as ecart count by src_ip dest
| eval variation=round(ecart/moyenne*100,1)
| where count > 50 AND variation < 15 AND moyenne > 10
| sort variation
```


`streamstats` compare chaque ligne à la précédente, ce qui donne l'intervalle. Un intervalle moyen stable, par exemple 45 secondes, avec une variation inférieure à 15 %, est un indicateur fort d'automatisme.

Reste à séparer les automates légitimes, et ils sont nombreux. On retire d'abord les destinations contactées par **beaucoup** de postes, comme les mises à jour ou la messagerie. Dans l'autre sens, certains outils d'attaque ajoutent volontairement du hasard à leur intervalle ; un seuil trop strict les laisserait passer, et il vaut la peine de relancer la requête avec 30 ou 40 % pour voir ce qui apparaît.

## 31.3 La longue traîne

Dans presque toute distribution, quelques valeurs occupent l'essentiel du volume, et des centaines d'autres n'apparaissent qu'une ou deux fois. C'est la « longue traîne », et presque personne ne va la regarder :

- domaines demandés par **un seul** poste ;
- navigateurs déclarés vus une ou deux fois ;
- pays rares en sortie ;
- comptes qui se connectent pour la première fois à un serveur.

Ces valeurs sont le plus souvent du bruit légitime. Mais de temps en temps, l'une d'elles est un serveur de commande discret, qui n'a contacté qu'une seule machine et que personne n'aurait jamais vu autrement. Vingt minutes par semaine suffisent, à condition de noter ce que l'on a déjà expliqué pour ne pas recommencer à chaque fois.

## 31.4 Les outils Windows détournés

Les outils de Windows détournés demandent un regard différent, puisqu'ils ne sont ni rares ni malveillants par eux-mêmes. On les liste tous, avec leur ligne de commande :

```text
index=sysmon EventCode=1 earliest=-30d (Image="*\\certutil.exe" OR Image="*\\mshta.exe" OR Image="*\\regsvr32.exe" OR Image="*\\bitsadmin.exe" OR Image="*\\rundll32.exe")
| stats count dc(host) as postes values(ParentImage) as parents by Image CommandLine
| sort postes
```


L'outil est légitime, c'est donc le contexte qui distingue l'usage malveillant : **qui** l'exécute (un utilisateur ordinaire, ou un administrateur), **depuis quel parent** (`winword.exe`, ou une invite ouverte à la main), **avec quels arguments** (`certutil -urlcache -f`, ou `certutil -verify`), et **à quelle heure**. Une adresse web en argument suffit à rendre la ligne intéressante.

## 31.5 Comparer avec avant

« Nouveau » est l'un des signes les plus riches. Un attaquant apporte presque toujours quelque chose qui n'existait pas la veille. Cette recherche liste les programmes vus **aujourd'hui** et jamais dans les 30 jours précédents :

```text
DeviceProcessEvents
| where Timestamp > ago(1d)
| where FolderPath !startswith @"C:\Windows\"
| summarize Postes=dcount(DeviceName), Exemple=any(FolderPath) by SHA256, FileName
| join kind=leftanti (
    DeviceProcessEvents
    | where Timestamp between (ago(30d) .. ago(1d))
    | distinct SHA256
  ) on SHA256
| where Postes <= 3
```


Le mot important est `leftanti` : il garde les lignes **absentes** de la seconde liste, c'est-à-dire les programmes sans passé. Le jour d'une mise à jour, la liste s'allonge brusquement, d'où la limite à trois postes, qui écarte les déploiements. La même idée fonctionne pour les domaines, les pays, ou les couples « compte et serveur ».

## 31.6 Écrire le résultat

Une chasse dont il ne reste aucune trace écrite sera refaite dans trois mois par quelqu'un d'autre. Cinq lignes suffisent :

| Rubrique | Exemple |
|---|---|
| **Hypothèse** | Outil d'accès à distance non autorisé |
| **Couverture** | 480 postes sur 500, 30 jours |
| **Résultat** | 2 installations, dont une par le support : autorisée après coup |
| **Suite** | Règle créée, liste des outils autorisés publiée |
| **Limite** | 20 postes sans EDR, non vérifiés |

La dernière rubrique est celle que l'on oublie. Elle transforme « nous n'avons rien trouvé » en « nous n'avons rien trouvé sur 480 postes, et nous ne savons rien des 20 autres », ce qui n'est pas du tout la même information.

---
