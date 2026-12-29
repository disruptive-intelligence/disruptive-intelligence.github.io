---
title: Chapitre 49 — Santé des sources et tableaux de bord
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Une source muette ne prévient pas. Elle ne produit ni erreur ni alerte, seulement un calme trompeur. Il faut donc aller la chercher, tous les jours, avant de faire confiance au reste.*

## 49.1 Qui ne parle plus ?

La question est la même dans tous les outils : quand chaque machine a-t-elle parlé pour la dernière fois ? Voici la réponse dans trois SIEM.

**Sentinel**

```text
Heartbeat
| summarize Dernier=max(TimeGenerated) by Computer
| where Dernier < ago(1h)
| order by Dernier asc
```


**Splunk**

```text
| tstats latest(_time) as dernier where index=* earliest=-7d by host
| eval heures=round((now()-dernier)/3600,1)
| where heures > 1
| sort - heures
```


**Elastic**

```text
FROM logs-*
| WHERE @timestamp > NOW() - 7 days
| STATS dernier = MAX(@timestamp) BY host.name
| WHERE dernier < NOW() - 1 hour
| SORT dernier ASC
```


Ces recherches ont une limite importante. Elles montrent les machines qui **ont cessé** de parler, parce que le SIEM se souvient d'elles. Celles qui n'ont **jamais** parlé n'apparaissent nulle part. Pour les trouver, il faut comparer la liste avec l'inventaire, et le résultat de cette première comparaison est rarement flatteur.

## 49.2 Les quatre pannes silencieuses

Une machine entièrement muette est la panne la plus facile à voir. Trois autres sont plus discrètes :

| Panne | Comment la voir |
|---|---|
| **Machine muette** | Dernier événement trop ancien |
| **Journal manquant** | Security arrive, Sysmon non : compter par source **et** par machine |
| **Retard** | Écart entre l'heure de l'événement et l'heure d'arrivée |
| **Champ vide** | Pourcentage de `user` ou `src_ip` vides, avant et après une mise à jour |

Le **journal manquant** est un bon exemple. La machine envoie des centaines d'événements par heure, elle est verte sur le tableau de bord, et pourtant Sysmon n'arrive plus depuis une mise à jour. Il faut compter par source **et** par machine pour s'en apercevoir.

Le **retard** est tout aussi trompeur. Une règle qui examine les cinq dernières minutes toutes les cinq minutes ne verra jamais un événement qui arrive avec un quart d'heure de retard. On le mesure ainsi dans Sentinel :

```text
SecurityEvent
| where TimeGenerated > ago(1h)
| extend Retard = ingestion_time() - TimeGenerated
| summarize percentiles(Retard, 50, 95) by Computer
```


Les deux chiffres renvoyés sont la médiane et le 95ᵉ centile. C'est le second qui doit guider le réglage des règles.

## 49.3 Un tableau de bord qui sert

Un tableau de bord n'est pas une décoration murale. Il doit répondre, en trente secondes, à la question « où dois-je regarder maintenant ? ». Cinq blocs suffisent :

1. alertes ouvertes, par sévérité et par **âge** ;
2. sources muettes ;
3. dix règles les plus bruyantes de la semaine ;
4. machines avec **plusieurs** alertes différentes ;
5. nouveautés du jour : premier compte administrateur, premier pays, premier logiciel d'accès distant.

Le quatrième est souvent le plus rentable. Trois alertes mineures et **différentes** sur une même machine valent mieux, comme signal, que dix fois la même. Quant aux blocs que personne ne regarde depuis un mois, on les retire : ils cachent les autres.

## 49.4 L'événement témoin

Il reste un contrôle, le plus simple et le plus complet. Chaque jour, une tâche planifiée produit une action connue sur une machine de test, par exemple la commande encodée du § 41.6. Si l'alerte prévue **n'arrive pas**, la chaîne est cassée quelque part : la machine, l'agent, la collecte, la règle ou la notification. On ne sait pas encore où, mais on le sait le jour même, au lieu de le découvrir pendant un incident.

---
