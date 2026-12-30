---
title: 'Chapitre 19 — Référentiels vulnérabilités utiles à la gouvernance : CVE, CWE, CVSS, EPSS, KEV'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie IV — Sécurité opérationnelle vue GRC
  - index.md
---

*Avant de définir une politique de gestion des vulnérabilités, il faut parler le même langage. Ce chapitre présente les référentiels que la gouvernance utilise pour qualifier, prioriser, tracer et justifier ses décisions. L'objectif n'est pas d'entrer dans la technique d'exploitation, mais de comprendre ce que chaque indicateur apporte, et ce qu'il n'apporte pas.*

---

## 19.1 Pourquoi la gouvernance a besoin de ces référentiels

En GRC, la difficulté n'est pas de connaître des sigles. Elle est de disposer d'un vocabulaire commun entre des personnes qui regardent la même vulnérabilité avec des préoccupations différentes. Le RSSI veut savoir si l'entreprise est en danger, le responsable des vulnérabilités par quoi commencer, le SOC s'il faut chercher des traces d'exploitation, l'équipe d'exploitation quand interrompre le service, l'auditeur si la règle a été suivie, la direction si elle doit s'inquiéter.

Les tableaux de bord, les rapports d'audit, les tickets, les bulletins de veille et les scanners utilisent tous ces référentiels. Sans cadre partagé, les arbitrages deviennent incohérents. Un score CVSS élevé passe pour une urgence absolue, hors de tout contexte. Une CVE dont l'exploitation est avérée attend dans la même file que les autres. L'EPSS est pris pour une preuve d'exploitation. Et la direction reçoit des chiffres sans savoir quoi décider.

La GRC n'utilise donc pas ces référentiels pour faire de la technique. Elle les utilise pour transformer des données techniques en décisions traçables et défendables.

## 19.2 CVE — l'identifiant de référence

Une **CVE** (*Common Vulnerabilities and Exposures*) est l'identifiant unique d'une vulnérabilité connue, sous la forme `CVE-2026-12345`. Elle ne dit rien de la gravité. Son mérite est de permettre à tous de parler de la même chose : le bulletin de l'éditeur, le scanner, la note de veille, le ticket, l'exception, le rapport d'audit et, si les choses tournent mal, le dossier d'incident portent le même numéro.

Pour la gouvernance, la conséquence est pratique. La CVE figure dans tous les écrits qui engagent une décision : rapports, comptes rendus de comité, dérogations, preuves. Un an plus tard, on peut alors reconstituer ce que l'on savait, quand, et ce que l'on a décidé.

Une limite est à garder en tête : toutes les faiblesses n'ont pas de CVE. Une mauvaise configuration, un compte par défaut ou un défaut dans une application développée en interne n'en auront jamais. Une politique qui ne parle que des CVE laisse passer une grande partie des portes d'entrée.

## 19.3 CWE — la faiblesse sous-jacente et l'intérêt pour l'amélioration structurelle

Une **CWE** (*Common Weakness Enumeration*) décrit une catégorie de faiblesse : contrôle d'accès insuffisant, injection, mauvaise validation d'une entrée, erreur de gestion de la mémoire, désérialisation dangereuse. La CVE désigne un cas précis, la CWE désigne la famille à laquelle il appartient.

Cette information intéresse peu celui qui applique un correctif ce soir. Elle intéresse beaucoup celui qui prépare le budget de l'année prochaine. Si trois audits successifs relèvent des défauts de contrôle d'accès dans des applications différentes, le problème n'est plus dans les applications : il est dans la façon de développer. Corriger chaque cas coûte cher et ne s'arrête jamais. Former les développeurs, fournir un composant commun ou ajouter un contrôle automatique traite la cause.

La CWE alimente donc les plans d'action structurels, les exigences adressées aux fournisseurs, la politique de développement sécurisé et la conception des systèmes. La CVE aide à traiter un cas ; la CWE aide à corriger une cause récurrente.

## 19.4 CVSS — mesurer la sévérité technique d'une vulnérabilité

Le **CVSS** (*Common Vulnerability Scoring System*) est la note de sévérité la plus répandue, de 0 à 10. Elle résume la facilité d'exploitation, les conditions nécessaires et l'impact possible sur la confidentialité, l'intégrité et la disponibilité. Une vulnérabilité exploitable à distance, sans compte et sans intervention de l'utilisateur obtient une note élevée ; une autre qui demande un accès physique et des droits d'administration obtient une note faible.

Ce score est un bon **point de départ**. Il permet de comparer, de faire un premier tri et de fixer un seuil à partir duquel on examine le contexte. Il ne suffit jamais seul, et la politique doit empêcher deux lectures naïves : « 9,8, donc urgence absolue » et « 5,5, donc secondaire ». Le premier cas peut concerner un serveur éteint. Le second peut être le maillon qui, combiné à un autre, ouvre tout le domaine.

La version de CVSS se note toujours à côté du score. Un 8,1 en version 3.1 et un 8,1 en version 4.0 ne se calculent pas de la même manière.

## 19.5 EPSS — introduire la probabilité d'exploitation dans la décision

L'**EPSS** (*Exploit Prediction Scoring System*) estime la probabilité qu'une vulnérabilité soit exploitée dans les trente jours à venir. Il est recalculé chaque jour à partir de signaux observés[^c19-epss]. Il ne mesure pas la gravité, mais la pression. Deux vulnérabilités notées 8,8 peuvent présenter l'une une probabilité de 0,1 %, l'autre de 70 %, et cette différence change l'ordre des travaux.

Il est utile pour arbitrer entre plusieurs corrections concurrentes, pour justifier une accélération devant un comité et pour alléger la file d'attente. Trois précautions s'imposent. Ce n'est pas une preuve d'exploitation, mais une prévision statistique. Une valeur basse un jour peut monter le lendemain, et l'on ne prend donc pas une décision définitive sur elle. Enfin, il porte sur le monde entier et ignore tout de l'organisation : une attaque ciblée contre un logiciel peu répandu n'y apparaît pas.

## 19.6 KEV — quand la menace n'est plus théorique

Le catalogue **KEV** (*Known Exploited Vulnerabilities*) de la CISA recense les vulnérabilités dont l'exploitation est avérée[^c19-kev]. On ne parle plus de potentiel, mais de fait constaté.

La présence d'une CVE dans ce catalogue change la posture de gouvernance. Le délai se raccourcit, les actifs exposés sont recherchés immédiatement, le suivi devient quotidien et le RSSI prévient la direction si un service critique est touché. Elle ajoute aussi une question que l'on oublie facilement : si la vulnérabilité était exploitée avant que nous ne la corrigions, avons-nous vérifié que nous n'étions pas déjà compromis ? Corriger ferme la porte, mais ne fait pas sortir celui qui est entré.

Pour un auditeur, le KEV est un marqueur de diligence. Une vulnérabilité listée depuis six mois et toujours ouverte sur un serveur exposé est difficile à défendre. L'absence du catalogue, en revanche, ne prouve rien : il est établi aux États-Unis, à partir de ce qui y est observé. Les alertes du CERT-FR et des éditeurs le complètent.

## 19.7 Bien distinguer les rôles de chaque référentiel

| Référentiel | Ce qu'il dit | Ce qu'il ne dit pas |
|---|---|---|
| **CVE** | De quelle vulnérabilité on parle | Si elle est grave ou exploitée |
| **CWE** | Quelle famille de faiblesse est en cause | Si un système précis est touché |
| **CVSS** | Quelle est la sévérité technique | Quelle priorité retenir chez nous |
| **EPSS** | Quelle est la probabilité d'exploitation prochaine | Si la vulnérabilité est exploitée chez nous |
| **KEV** | Qu'elle est exploitée dans le monde réel | Quel est le risque précis pour notre système |

Aucun de ces référentiels ne suffit à décider. Leur valeur vient de leur combinaison, à laquelle s'ajoute ce que l'organisation est seule à savoir : l'actif est-il exposé, est-il critique, est-il protégé par autre chose ?

## 19.8 Ce que la gouvernance doit en faire concrètement

La gouvernance met par écrit ce qui, sans elle, resterait une habitude propre à chacun :

- les référentiels retenus officiellement et leur version ;
- les sources qui font foi, et celle qui l'emporte quand deux d'entre elles se contredisent ;
- qui les consulte, à quel rythme, et qui reçoit l'alerte ;
- la façon dont ils influencent la priorité, les délais et les exceptions ;
- ce qui est conservé comme preuve.

Le deuxième point est devenu concret depuis avril 2026. Face au volume, la base américaine NVD n'enrichit plus en priorité que certaines catégories de vulnérabilités. Une CVE peut donc y figurer longtemps sans score. Une politique qui dit « on traite à partir du score du NVD » laisse ces cas sans traitement ; il faut prévoir une source de remplacement, comme le score de l'éditeur, et une règle pour l'absence de score. Le chapitre 20 traite de ces règles de décision.

## 19.9 Fil rouge — COMPLIANCE : lecture gouvernance d'une vulnérabilité

> **📊 COMPLIANCE — Épisode 5**
>
> Marine reçoit un rapport de scan qui annonce 412 vulnérabilités, dont 57 « critiques », sur des serveurs exposés et internes. Le prestataire recommande de tout corriger sous 48 heures. L'équipe d'exploitation compte trois personnes.
>
> Avant de demander une mobilisation générale, elle fait clarifier la lecture. Parmi les 57, quatre figurent au catalogue KEV et deux concernent des serveurs accessibles depuis Internet. Dix-neuf portent sur la même bibliothèque, présente dans une image de serveur réutilisée partout : une seule correction, à la source, les fera disparaître. Onze concernent des machines que l'inventaire donne pour retirées depuis un an.
>
> Ce premier cadrage ne fixe pas encore de délai, mais il évite deux erreurs : traiter toutes les vulnérabilités comme équivalentes, ou s'en remettre au score brut. Il révèle aussi un troisième sujet, qui n'est pas une vulnérabilité : onze machines fantômes tournent sans propriétaire.

## 19.10 Transition vers le chapitre 20

> Connaître les référentiels ne suffit pas à piloter une gestion des vulnérabilités. La question décisive pour la gouvernance n'est pas seulement de savoir ce que signifie une CVE ou un score CVSS, mais de définir comment ces éléments seront utilisés dans l'organisation : qui peut requalifier, selon quelles règles, avec quels délais et avec quelle traçabilité. C'est l'objet du chapitre suivant.

[^c19-epss]: FIRST, [Exploit Prediction Scoring System](https://www.first.org/epss/).
[^c19-kev]: CISA, [Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).

---
