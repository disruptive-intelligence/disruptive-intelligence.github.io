---
title: Annexe C — Cheat sheets requêtes SIEM
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

*Dix recherches essentielles, dans les principaux langages.* Les noms d'index et de champs varient d'une installation à l'autre. Avant d'utiliser l'une d'elles, on vérifie donc avec une recherche simple, sans filtre, que la source existe et que les champs portent bien ces noms (chapitre 42).

## 1. Brute force / Password spraying

On compte à la fois les échecs et le nombre de comptes différents visés par une même source, sur dix minutes. Beaucoup d'échecs sur peu de comptes évoquent une force brute ; peu d'échecs sur beaucoup de comptes, une pulvérisation.

**SPL**

```text
index=windows EventCode=4625
| bin _time span=10m
| stats count dc(TargetUserName) as comptes by _time IpAddress
| where count > 30 OR comptes >= 20
```


**KQL (Sentinel)**

```text
SecurityEvent
| where EventID == 4625
| summarize Echecs=count(), Comptes=dcount(TargetAccount)
    by IpAddress, bin(TimeGenerated, 10m)
| where Echecs > 30 or Comptes >= 20
```


**ES|QL (Elastic)**

```text
FROM logs-*
| WHERE event.code == "4625"
| STATS echecs = COUNT(*), comptes = COUNT_DISTINCT(user.name) BY source.ip
| WHERE echecs > 30 OR comptes >= 20
```


## 2. Mouvement latéral PsExec

PsExec installe un service sur la machine de destination, ce que Windows enregistre toujours, même quand l'outil est utilisé légitimement.

**SPL**

```text
index=windows EventCode=7045 ServiceName="PSEXESVC"
| table _time host ServiceFileName AccountName
```


**KQL (Sentinel)**

```text
Event
| where EventLog == "System" and EventID == 7045
| where RenderedDescription has "PSEXESVC"
| project TimeGenerated, Computer, RenderedDescription
```


Le nom du service se change avec une option de PsExec. Chercher aussi les services dont le nom ou le programme paraît tiré au hasard.

## 3. Kerberoasting

La recherche compte les services **différents** demandés par une même source en cinq minutes, sans se limiter au chiffrement RC4.

**SPL**

```text
index=windows EventCode=4769 ServiceName!="*$" ServiceName!="krbtgt"
| bin _time span=5m
| stats dc(ServiceName) as services values(ServiceName) as liste by _time IpAddress
| where services > 5
```


**KQL (Sentinel).** Le type de chiffrement n'est pas une colonne : il faut l'extraire du champ `EventData`.

```text
SecurityEvent
| where EventID == 4769
| extend d = parse_xml(EventData).EventData.Data
| mv-apply d on (
    summarize champs = make_bag(bag_pack(tostring(d['@Name']), tostring(d['#text']))))
| extend Service = tostring(champs.ServiceName),
         Chiffrement = tostring(champs.TicketEncryptionType),
         Source = tostring(champs.IpAddress)
| where Service !endswith "$" and Service != "krbtgt"
| summarize Services=dcount(Service), Liste=make_set(Service, 20), Types=make_set(Chiffrement)
    by Source, bin(TimeGenerated, 5m)
| where Services > 5
```


## 4. Beaconing C2

Un intervalle stable entre deux connexions trahit un programme. Il reste ensuite à écarter les automates légitimes, décrits au § 31.2.

**SPL**

```text
index=proxy earliest=-24h
| sort 0 _time
| streamstats current=f last(_time) as precedent by src_ip dest
| eval intervalle=_time-precedent
| stats avg(intervalle) as moyenne stdev(intervalle) as ecart count by src_ip dest
| eval variation=round(ecart/moyenne*100,1)
| where count > 50 AND variation < 15 AND moyenne > 10
```


## 5. PowerShell obfusqué

On cherche les options et les fonctions les plus utilisées pour masquer une commande ou télécharger du code. Les outils de déploiement apparaîtront aussi ; le processus parent permet de les reconnaître.

**SPL**

```text
index=sysmon EventCode=1 Image="*\\powershell.exe" (CommandLine="*-enc*" OR CommandLine="*IEX*" OR CommandLine="*DownloadString*" OR CommandLine="*FromBase64String*")
| table _time host User ParentImage CommandLine
```


**KQL (Defender, Advanced Hunting)**

```text
DeviceProcessEvents
| where Timestamp > ago(7d)
| where FileName in~ ("powershell.exe", "pwsh.exe")
| where ProcessCommandLine has_any ("-enc", "IEX", "DownloadString", "FromBase64String")
| project Timestamp, DeviceName, AccountName, InitiatingProcessFileName, ProcessCommandLine
```


## 6. Certutil download cradle

`certutil` sert à gérer des certificats. Avec l'option `-urlcache`, il télécharge n'importe quel fichier, ce qui a presque toujours une explication à trouver.

**SPL**

```text
index=sysmon EventCode=1 (Image="*\\certutil.exe" OR OriginalFileName="CertUtil.exe") (CommandLine="*urlcache*" OR CommandLine="*verifyctl*")
| table _time host User ParentImage CommandLine
```


## 7. Shadow copy deletion (pré-ransomware)

C'est l'une des rares recherches dont **chaque** résultat mérite d'être ouvert tout de suite, quelle que soit l'heure.

**SPL**

```text
index=sysmon EventCode=1 (CommandLine="*vssadmin*delete*shadows*" OR CommandLine="*shadowcopy*delete*" OR CommandLine="*wbadmin*delete*catalog*")
| table _time host User ParentImage CommandLine
```


## 8. Forwarding rule M365

La recherche couvre les règles de messagerie et le transfert posé directement sur la boîte, que l'on oublie souvent de vérifier.

**KQL (Sentinel)**

```text
OfficeActivity
| where Operation in ("New-InboxRule", "Set-InboxRule", "Set-Mailbox")
| where Parameters has_any ("ForwardTo", "RedirectTo", "ForwardingSmtpAddress", "DeleteMessage")
| project TimeGenerated, UserId, ClientIP, Operation, Parameters
```


## 9. Timeline utilisateur

Pour obtenir d'un coup tout ce qu'un compte a fait en 48 heures, toutes sources confondues. Elle est coûteuse, et se réserve à un compte déjà suspect.

**SPL**

```text
index=* user="marc.dubois" earliest=-48h
| sort 0 _time
| table _time index sourcetype action src_ip dest_ip CommandLine
```


## 10. Scope IP (quels autres hosts contactent une IP suspecte)

C'est la recherche qui a révélé la deuxième machine dans FALCONWATCH. Elle devrait suivre automatiquement toute découverte d'une adresse malveillante.

**SPL**

```text
index=firewall dest_ip="185.xx.xx.xx"
| stats count min(_time) as premiere max(_time) as derniere by src_ip
| convert ctime(premiere) ctime(derniere)
| sort - count
```


**KQL (Defender)**

```text
DeviceNetworkEvents
| where Timestamp > ago(30d) and RemoteIP == "203.0.113.50"
| summarize Premiere=min(Timestamp), Derniere=max(Timestamp), Nb=count()
    by DeviceName, InitiatingProcessFileName
```


---
