---
title: Chapitre 26 — Rapport forensic et expertise judiciaire
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VII — Finalisation et production
  - index.md
---

## 26.1 Le rapport comme produit final

Le rapport forensic transforme des centaines d'heures d'analyse technique en conclusions compréhensibles et défendables. C'est le document qui sera lu par le juge, le COMEX, l'assureur, ou le conseil d'administration. Le piège le plus fréquent : écrire un rapport technique brillant que seul un autre analyste forensic peut comprendre.

**Structure type du rapport forensic :**

**Résumé exécutif** (1-2 pages maximum) : résumé non technique des conclusions principales, de l'impact, et des recommandations. C'est souvent la seule section lue par les décideurs — elle doit être autonome et compréhensible.

**Cadre de l'investigation** : mandat (qui a demandé l'investigation, dans quel contexte), périmètre (quels systèmes, quelle période), questions investigatives, et méthodologie utilisée (outils, versions, paramètres — pour la reproductibilité et le contradictoire).

**Faits constatés** : chaque constatation est présentée factuellement, avec sa source (Event Log, artefact, capture réseau), sa date, et son niveau de confiance. La distinction fait/déduction/hypothèse (Ch.11) est explicite à chaque étape. Mauvais exemple : « L'attaquant a volé les données. » Bon exemple : « Le fichier `rclone.exe` a été exécuté sur WKS-RD-047 le 5 mars 2026 à 22h15 UTC (source : Prefetch, confirmé par le SRUM — fait vérifié). Les logs proxy montrent des flux HTTPS sortants vers des endpoints AWS S3 totalisant 180 Go depuis cette machine entre le 22 février et le 5 mars (source : logs Squid — fait vérifié). Ces éléments sont compatibles avec une exfiltration d'environ 180 Go vers un espace de stockage externe (déduction). Le contenu exact des fichiers transférés n'a pas pu être déterminé, le trafic n'ayant pas été conservé (limite). »

**Limites** : ce qui n'a pas été examiné, ce qui avait disparu, ce qui reste incertain. Une limite écrite par l'expert le rend crédible ; la même limite trouvée par la partie adverse le décrédibilise.

**Choisir ses mots, et s'y tenir :**

| Formule | Quand l'utiliser |
|---|---|
| **« établi »** | Au moins deux sources indépendantes concordent |
| **« compatible avec »** | L'hypothèse explique la trace, d'autres aussi |
| **« aucune trace de… n'a été observée »** | On a cherché, on dit où |
| **« ne peut être déterminé »** | La donnée n'existe pas ou plus |

À bannir : « il n'y a pas eu d'exfiltration ». Écrire : « aucune trace d'exfiltration n'a été observée dans les sources examinées, qui couvrent la période du … au … ».

**Analyse et interprétation** : reconstitution de la timeline complète, mapping ATT&CK, hypothèses concurrentes testées, et conclusions avec niveaux de confiance.

**Recommandations** : mesures correctives (éradication, durcissement, prévention), recommandations pour la procédure judiciaire (éléments de preuve exploitables, réquisitions complémentaires suggérées), et recommandations pour le forensic readiness.

**Annexes techniques** : IoC complets, timeline détaillée, captures d'écran, hash des preuves, et chaîne de custody.

## 26.2 Écrire pour un juge

Le rapport judiciaire doit être compréhensible par un non-technicien. Les termes techniques sont définis quand ils sont utilisés pour la première fois. Les captures d'écran illustrent les constatations. Le raisonnement est explicite (« J'en déduis que... parce que... »). Les conclusions ne dépassent pas les constatations — l'expert donne un avis technique, pas un verdict.

Le témoignage d'expert (à la barre ou en audience) exige de vulgariser sans simplifier. L'expert doit être capable d'expliquer un timestamp NTFS à un procureur, une injection de processus à un avocat, et une chaîne de custody à un jury — en langage clair, sans condescendance. Quand il ne sait pas, il le dit : « je ne sais pas » est une réponse d'expert.

## 26.3 Le rapport de triage DFIR

Le rapport de triage est plus court (5-10 pages), orienté action et IoC, destiné au SOC et à l'équipe IR. Il contient les IoC (hash, domaines, IP, artefacts de persistance — immédiatement injectables dans le SIEM/EDR), les TTP observées (mapping ATT&CK — pour orienter le confinement et la remédiation), le périmètre de compromission connu (quelles machines, quels comptes), et les recommandations immédiates (quoi isoler, quoi reseter, quoi surveiller). Porter une heure et un numéro de version : il sera remplacé plusieurs fois, et quelqu'un agira sur l'ancien. Y mettre un marquage TLP, et envoyer ce rapport par un canal que l'attaquant ne lit pas.

---
