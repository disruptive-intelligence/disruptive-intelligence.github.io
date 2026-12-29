---
title: Chapitre 17 — Construction de timeline multi-sources
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

La chronologie multi-sources, ou *timeline*, fusionne les événements de toutes les sources (EDR + SIEM + proxy + firewall + AD + email gateway + cloud) en une séquence chronologique unique. C'est le livrable le plus puissant de l'investigation — c'est aussi le plus exigeant à construire.

Les étapes de construction : normalisation des timestamps en UTC, identification des sources pertinentes pour chaque phase de l'attaque, extraction des événements clés par requête SIEM, fusion dans un format tabulaire (heure UTC | source | machine | utilisateur | action | détail), et analyse de la séquence (patterns, corrélations, lacunes). Les lacunes sont aussi informatives que les événements — un trou de plusieurs heures entre l'infection et le mouvement latéral pose la question : l'attaquant était-il inactif, ou les logs manquent-ils ?

La fenêtre commence un peu **avant** le premier signe connu, jamais pile dessus : le vrai début est presque toujours plus ancien qu'on ne le croit. Et l'on ne garde que les événements **importants**. Une chronologie de trois mille lignes n'en est plus une ; une bonne chronologie tient sur une page.

| Heure UTC | Source | Machine | Compte | Fait | Certitude |
|---|---|---|---|---|---|
| Sam. 08:12:04 | DNS | WKS-PROD-112 | — | Première résolution du domaine malveillant | Confirmé |
| Sam. 08:12:09 | Sysmon 1 | WKS-PROD-112 | marc.dubois | `certutil` lancé par `cmd`, lancé par Word | Confirmé |
| Sam. 22:30:41 | 4624, 7045 | WKS-IT-045 | marc.dubois | PsExec | Confirmé |
| Dim. 06:15:20 | 4769 | Contrôleur | marc.dubois | 8 services demandés en 2 min | Confirmé |
| Dim. 06:40 | Proxy | WKS-IT-045 | — | Début d'un envoi de 12 Go | Confirmé |
| Lun. 04:10 | Sysmon 1 | 3 machines | — | Clichés instantanés supprimés | Confirmé |
| Lun. 07:42 | EDR | WKS-PROD-112 | marc.dubois | Alerte critique | Confirmé |

Fil rouge : cette chronologie de 48 heures révèle que l'attaquant a agi en quatre phases distinctes : samedi 08h-10h (phishing + infection initiale), samedi 22h-01h (reconnaissance + mouvement latéral), dimanche 06h-10h (Kerberoasting + staging des données R&D), lundi 04h-07h (suppression des shadow copies sur 3 machines + dépôt du programme de chiffrement, non exécuté avant la détection par l'EDR à 07h42).

**Ce que disent les trous.** Entre samedi 10 h et samedi 22 h 30, il n'y a rien. Deux explications sont possibles : l'attaquant attendait la nuit, **ou** un journal manque. Il faut vérifier la seconde avant d'écrire la première, sous peine de bâtir un récit élégant sur une panne de collecte.

**Fabriquer la chronologie avec le SIEM.** Une seule recherche peut rassembler plusieurs sources et écrire une phrase par ligne :

```text
index=* (host="WKS-PROD-112" OR host="WKS-IT-045" OR src_host="WKS-PROD-112") earliest="03/07/2026:00:00:00" latest="03/09/2026:08:00:00"
| eval fait=case(
    EventCode==1, "Processus : ".CommandLine,
    EventCode==22, "DNS : ".QueryName,
    EventCode==4624, "Connexion de ".TargetUserName." type ".LogonType,
    EventCode==7045, "Service : ".ServiceName,
    index=="proxy", "Web : ".url." (".bytes_out." octets envoyés)")
| where isnotnull(fait)
| sort 0 _time
| table _time host index fait
```


`case` choisit la phrase selon le type d'événement, `isnotnull` écarte ce que l'on n'a pas prévu, et `sort 0` remet le tout dans l'ordre. On exporte ensuite le résultat, puis on **retire** tout ce qui n'aide pas à comprendre.

**Noter la certitude.** Une chronologie mélange des faits et des déductions. Les distinguer protège le lecteur, et protège l'analyste le jour où quelqu'un lui demandera d'où vient telle ligne :

| Mot | Quand l'employer |
|---|---|
| **Confirmé** | Vu directement dans une source fiable |
| **Probable** | Déduit de plusieurs faits concordants |
| **Possible** | Compatible avec les faits, sans preuve |
| **Non vérifiable** | Donnée absente ou effacée |

**Se méfier des heures.** Toutes n'ont pas la même valeur :

- la date de création d'un fichier peut être **falsifiée** ;
- la date d'un fichier copié change selon la façon de copier ;
- le retard d'envoi d'un agent ne change pas l'heure de l'événement, mais la recherche **en temps réel** l'a manqué.

---
