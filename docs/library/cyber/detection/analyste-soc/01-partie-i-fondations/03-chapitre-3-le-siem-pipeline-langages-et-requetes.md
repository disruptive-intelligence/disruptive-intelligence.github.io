---
title: 'Chapitre 3 — Le SIEM : pipeline, langages et requêtes'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie I — Fondations
  - index.md
---

*Ce chapitre traite le SIEM du point de vue de l'analyste — pas de l'architecte. L'objectif est de comprendre le pipeline (comment les logs deviennent des alertes), de maîtriser les langages de requête (pour investiguer), et de connaître les différences opérationnelles entre les SIEM majeurs (pour s'adapter rapidement à un nouvel environnement).*

## 3.1 Le pipeline SIEM

Le SIEM transforme des flux de journaux bruts en alertes contextualisées, en sept étapes. L'analyste n'a pas à les construire, mais il doit savoir qu'elles existent, car une règle parfaitement écrite ne sert à rien si l'une d'elles échoue.

La **collecte** reçoit les journaux depuis les sources via des agents (Splunk Forwarder, Elastic Agent, Beats), des protocoles réseau (syslog, SNMP), ou des APIs (connecteurs cloud). Le **découpage** (*parsing*) extrait les champs structurés du log brut (l'IP source, l'utilisateur, l'action, le résultat) à partir du texte brut — par regex, Grok patterns, ou parsers prédéfinis. La **normalisation** uniformise les noms de champs entre les sources (le champ « src_ip » dans une source, « SourceAddress » dans une autre, « srcip » dans une troisième → tous mappés vers un nom unique). Sans normalisation, la corrélation multi-sources est impossible. L'**enrichissement** ajoute du contexte (IP → géolocalisation + ASN + réputation, hostname → criticité depuis la CMDB, hash → score VirusTotal, utilisateur → département + niveau de privilège). L'**indexation** stocke les événements normalisés et enrichis pour une recherche rapide. La **corrélation** applique les règles de détection sur les événements indexés (une rafale de 4625 + un 4624 réussi depuis la même IP = brute force réussie). L'**alerting** génère une alerte quand les conditions d'une règle sont remplies, avec la sévérité, le contexte, et les entités concernées.

Le problème de la qualité du pipeline : si le parsing est mal configuré (un champ IP non extrait), la normalisation échoue, l'enrichissement est incomplet, et la corrélation ne matche pas — l'alerte ne se déclenche jamais. Et rien ne le signale : il n'y a pas de message d'erreur, seulement un silence qui ressemble à une journée calme. Surveiller la santé des sources fait donc partie du travail (chapitre 49).

Le tableau suivant associe à chaque étape la panne que l'on rencontre le plus souvent :

| Étape | Ce qui se passe | Panne typique |
|---|---|---|
| **1. Collecte** | Agents (Splunk Forwarder, Elastic Agent…), syslog, SNMP, API | Une source se tait, personne ne le voit |
| **2. Découpage** (*parsing*) | Extraire les champs du texte brut | Le champ `user` est vide après une mise à jour |
| **3. Normalisation** | `src_ip`, `SourceAddress` et `srcip` prennent un seul nom | La règle ne voit pas une des sources |
| **4. Enrichissement** | Pays, opérateur (ASN), réputation, criticité, service de l'utilisateur | L'inventaire est périmé |
| **5. Indexation** | Ranger pour chercher vite | Conservation trop courte |
| **6. Corrélation** | Appliquer les règles | Seuil mal choisi |
| **7. Alerte** | Créer le signal avec son contexte | Une alerte sans contexte coûte dix minutes |

## 3.2 Splunk (SPL)

Splunk, racheté par Cisco en 2024, est l'un des SIEM les plus répandus en entreprise. Son langage de requête — **SPL** (Search Processing Language) — enchaîne des commandes séparées par une barre verticale `|` : chacune transforme les résultats et les passe à la suivante. On lit donc une requête de haut en bas, comme une recette : prendre les événements, filtrer, compter, trier.

Voici cinq requêtes que l'on utilise presque tous les jours. Elles se comprennent mieux en ajoutant les lignes une par une et en regardant ce que chacune change.

**Force brute : échecs par adresse et par compte**

```text
index=windows EventCode=4625 earliest=-24h
| stats count by src_ip, user
| where count > 10
| sort - count
```


`stats count by` regroupe les échecs par adresse et par compte, `where` ne garde que les groupes supérieurs à dix. Le seuil est à adapter : dix échecs en une journée n'ont rien d'extraordinaire sur un serveur très fréquenté.

**Processus suspect : PowerShell encodé**

```text
index=sysmon EventCode=1 Image="*\\powershell.exe" CommandLine="*-enc*"
| table _time host User ParentImage CommandLine
```


Les colonnes choisies par `table` ne sont pas anodines : sans le parent, on ne saurait pas qui a lancé PowerShell, et c'est la première question que l'on se pose.

**Toute l'activité d'un utilisateur**

```text
index=* user="marc.dubois" earliest=-24h
| sort 0 _time
| table _time index sourcetype action src_ip dest_ip
```


Cette requête parcourt tous les index et coûte cher. On la limite dans le temps, et on la garde pour un compte déjà suspect.

**Connexions vers un serveur connu**

```text
index=firewall dest_ip="185.xx.xx.xx"
| stats count values(src_ip) as sources by dest_port
| sort - count
```


**Connexions régulières (battement)**

```text
index=proxy dest="185.xx.xx.xx"
| sort 0 _time
| streamstats current=f last(_time) as precedent by src_ip
| eval intervalle=_time-precedent
| stats avg(intervalle) as moyenne stdev(intervalle) as ecart count by src_ip dest
```


`sort 0` compte : sans le zéro, Splunk s'arrête à 10 000 lignes, et le calcul devient faux sans prévenir. Un écart-type faible devant la moyenne signifie que les connexions sont très régulières, donc probablement produites par un programme.

Splunk ES (Enterprise Security) ajoute une couche SOC avec les **notable events** (alertes qualifiées), l'**alerte par le risque** ou *risk-based alerting* (agrégation de signaux faibles sur une entité — un utilisateur qui accumule des scores de risque dépasse un seuil et déclenche une alerte composite), les **investigations** (espace partagé pour documenter une enquête), et les **data models** (CIM — Common Information Model, couche d'abstraction qui normalise les champs).

## 3.3 Elastic SIEM (KQL / EQL)

Elastic SIEM (Elastic Security) est la solution open-core basée sur la stack Elasticsearch + Kibana. Trois langages de requête coexistent.

**KQL** (*Kibana Query Language*) est le plus simple. Il sert à filtrer, directement dans la barre de recherche :

```text
event.code: "4625" and user.name: "marc.dubois"
process.name: "powershell.exe" and process.args: "-enc"
```


**EQL** (*Event Query Language*) sait chercher une **suite** d'événements, ce que les autres langages font mal. C'est l'outil naturel pour décrire une chaîne d'attaque. L'exemple reprend celle du fil rouge : Word, puis une invite de commandes lancée par Word, puis `certutil`, en moins de cinq minutes et sur la même machine.

```text
sequence by host.name with maxspan=5m
  [process where process.name == "winword.exe"]
  [process where process.name == "cmd.exe" and process.parent.name == "winword.exe"]
  [process where process.name == "certutil.exe" and process.args : "*urlcache*"]
```


**ES|QL** est le plus récent. Il filtre, compte et trie avec des `|`, à la manière de Splunk :

```text
FROM logs-*
| WHERE event.code == "4625"
| STATS echecs = COUNT(*) BY source.ip
| WHERE echecs > 10
| SORT echecs DESC
```


Elastic Security fournit aussi des règles prêtes à l'emploi reliées à ATT&CK, une chronologie pour l'enquête et une gestion des dossiers.

## 3.4 Microsoft Sentinel (KQL Kusto)

Sentinel est le SIEM cloud-native de Microsoft, intégré à Azure. Son langage — **KQL** (*Kusto Query Language*, sans rapport avec le KQL de Kibana malgré le nom) — est particulièrement puissant pour les agrégations et les jointures.

**Force brute suivie d'une réussite**

```text
let echecs = SecurityEvent
    | where TimeGenerated > ago(1d) and EventID == 4625
    | summarize Echecs = count(), DernierEchec = max(TimeGenerated)
        by TargetAccount, IpAddress
    | where Echecs > 10;
SecurityEvent
| where TimeGenerated > ago(1d) and EventID == 4624
| join kind=inner echecs on TargetAccount, IpAddress
| where TimeGenerated > DernierEchec
| project TimeGenerated, TargetAccount, IpAddress, Computer, Echecs
```


La première partie compte les échecs, la seconde cherche une réussite du même compte depuis la même adresse. Comparer les heures est indispensable : sans la dernière condition, une connexion **antérieure** aux échecs déclencherait l'alerte. Quelqu'un qui se connecte normalement le matin et se trompe dix fois l'après-midi passerait pour une victime.

**Un compte connecté depuis plusieurs pays en une heure**

```text
SigninLogs
| where ResultType == "0"
| summarize Pays = make_set(Location), Adresses = make_set(IPAddress)
    by UserPrincipalName, bin(TimeGenerated, 1h)
| where array_length(Pays) > 1
```


Cette requête signale les comptes vus dans plusieurs pays pendant la même heure. Elle produira des faux positifs : un VPN personnel ou un téléphone en itinérance suffisent à « déplacer » quelqu'un.

Sentinel excelle dans les environnements Microsoft (connecteurs natifs M365, Azure, Defender) et propose des règles d'analyse planifiées ou presque en temps réel (NRT), des tableaux de bord (*workbooks*), des requêtes de recherche prêtes à l'emploi, et des procédures automatiques par Logic Apps.

L'interface est en train de changer : Sentinel quitte le portail Azure pour le **portail Defender**, au 31 mars 2027[^s3-sen]. Les captures d'écran des anciens tutoriels ne correspondront donc plus à ce que vous verrez.

## 3.5 Comparaison opérationnelle pour l'analyste

Ce qui compte pour l'analyste au quotidien — pas pour l'architecte :

| Critère | Splunk | Elastic | Sentinel |
|---|---|---|---|
| Langage | SPL, très expressif | KQL, EQL, ES\|QL | KQL Kusto |
| Point fort | Puissance, écosystème | Suites d'événements, version gratuite | Intégration Microsoft |
| Point faible | Coût | Plusieurs langages | Dépendance au cloud Microsoft |
| EDR associé | Ajouté par connecteur | Elastic Defend | Defender for Endpoint |
| Automatisation | Splunk SOAR | Outil externe ou fonctions intégrées | Logic Apps |

Celui qui connaît SPL apprend KQL en une semaine environ, et l'inverse est vrai. L'analyste gagne à bien maîtriser un langage et à savoir lire les autres. D'autres produits sont courants en France : Sekoia, IBM QRadar, Google SecOps, Wazuh, Graylog. Leur syntaxe diffère, mais **la méthode ne change pas** : filtrer, compter, trier, pivoter. Le chapitre 42 l'apprend pas à pas, et l'annexe C donne les requêtes les plus courantes dans plusieurs langages.

[^s3-sen]: Microsoft, [New timeline for transitioning Sentinel experience to the Defender portal](https://techcommunity.microsoft.com/t5/microsoft-sentinel-blog/update-new-timeline-for-transitioning-sentinel-experience-to/ba-p/4490464).

---
