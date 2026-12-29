---
title: Chapitre 14 — Scoping initial
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

délimiter l'étendue de la compromission



## 14.1 La question la plus critique et la plus difficile

L'attaquant a-t-il compromis un seul poste, un segment réseau, ou le domaine entier ? La réponse conditionne toutes les décisions suivantes : le périmètre du confinement (isoler 3 machines ou 3 sites ?), le dimensionnement de l'équipe IR (3 analystes ou 15 ?), les notifications réglementaires (incident technique interne ou violation de données à déclarer ?), et la durée prévisible de la réponse (2 jours ou 3 semaines ?).

Le scoping est un exercice d'approximation rapide — il sera affiné au fil de l'investigation, mais la première estimation doit être produite dans les premières heures pour guider les décisions de confinement. Sous-estimer le périmètre conduit à un confinement insuffisant. Surestimer conduit à un impact business disproportionné.

Une première estimation fausse, mais datée et annoncée comme provisoire, vaut mieux qu'un silence de douze heures : la direction peut travailler avec « au moins huit machines, probablement davantage, nouveau point à 6 h ».

## 14.2 Méthode de scoping rapide

Croiser les sources disponibles dans les premières heures pour délimiter le périmètre. Les IoC identifiés (hash du malware, domaine C2, IP C2) sont recherchés sur l'ensemble du parc via l'EDR — quelles machines ont communiqué avec le C2, exécuté le hash, ou présenté les mêmes artefacts ? Les logs d'authentification Active Directory sont analysés — quels comptes ont été utilisés, depuis quelles machines, à quelles heures ? Y a-t-il des authentifications anormales (voyages impossibles, horaires inhabituels, comptes de service utilisés manuellement) ? Les logs réseau sont examinés — quels systèmes communiquent avec des destinations suspectes ?

Le geste de base s'appelle le **pivot**. On part de ce que l'on a, une machine suspecte, et l'on suit trois fils : les comptes qui s'y sont connectés, les traces laissées par l'attaquant, les adresses contactées. Chacun mène à d'autres machines, sur lesquelles on recommence.

```mermaid
flowchart LR
    A["Une machine<br/>suspecte"] --> B["Comptes qui s'y<br/>sont connectés"]
    B --> C["Autres machines<br/>où ces comptes<br/>sont apparus"]
    A --> D["Fichiers, tâches,<br/>services de l'attaquant"]
    D --> E["Même trace<br/>ailleurs dans le parc"]
    A --> F["Adresses et domaines<br/>contactés"]
    F --> G["Autres machines<br/>qui les contactent"]
    C --> H["Nouvelle machine<br/>suspecte"]
    E --> H
    G --> H
    H --> A
```


Le tour s'arrête quand un passage complet n'apporte **aucune nouvelle machine**. C'est un travail répétitif, et c'est la raison pour laquelle il faut tenir un tableau à jour plutôt que des notes éparses.

L'intersection de ces sources donne le périmètre initial : les machines confirmées compromises, les machines probablement compromises, et les machines non touchées (à ce stade).

| Machine | État | Preuve | Première trace | Comptes exposés | Collecte | Action |
|---|---|---|---|---|---|---|
| FS01 | Confirmée | Service PsExec (7045) | 13/03 21:52 UTC | `svc_deploy` | Triage fait | Isolée |
| PC-214 | Suspecte | Connexion du même compte | 12/03 08:10 UTC | utilisateur local | À faire | Surveillée |
| SRV-WEB | Écartée | Aucune trace, journaux complets | sans objet | aucun | Journaux | Aucune |

Ces trois états, **confirmée, suspecte, écartée**, suffisent. Il faut seulement être strict sur le dernier : « nous n'avons pas trouvé de trace » n'est pas « la machine est saine » quand les journaux manquent. Une machine sans journaux reste suspecte.

## 14.3 Première timeline

La timeline provisoire est la reconstitution chronologique des événements identifiés à ce stade. Elle sera enrichie et corrigée tout au long de l'investigation (Ch.17), mais la première version oriente le scoping : si le premier signe de compromission remonte à 5 semaines, tout ce qui s'est passé pendant ces 5 semaines doit être investigué.

Une ligne par fait suffit : l'heure en UTC, la machine, le compte, l'action et la source. À ce stade, la première version n'a pas besoin d'être complète. Elle sert surtout à trouver la **date la plus ancienne**, celle qui fixe la période à fouiller.

## 14.4 Fil rouge — BLACKTIDE : le scoping

> **🔍 BLACKTIDE — Épisode 14**
>
> En deux heures et demie (22h30-01h00), l'équipe établit un périmètre provisoire.
>
> **Confirmé compromis :** DC01, DC02, DC03 (traces de PsExec, GPO malveillante, présence du binaire de chiffrement). Serveur de fichiers FS01-Lyon, FS01-Fos, FS01-Cologne (chiffrement en cours). Le poste du DRH de GestPaie (sous-traitant — point d'entrée de l'infostealer, confirmé par analyse de l'alerte antivirus de J-30).
>
> **Probablement compromis :** 40+ machines listées dans les logs PsExec. Le serveur SCCM (utilisé comme pivot via le compte svc_deploy). Au moins un serveur du réseau OT de Fos (le poste d'ingénierie a des traces de connexion depuis DC01).
>
> **Volume de l'exfiltration :** inconnu à 01h00. Des flux HTTPS vers AWS S3 sortent de 3 machines internes depuis 7 jours. La corrélation des logs proxy donnera 380 Go vers 06h00.
>
> **Timeline provisoire, complétée au fil de la nuit :** Patient zéro estimé à J-35 (phishing sur GestPaie). Compromission de l'AD estimée à J-14 (DCSync). Début d'exfiltration estimé à J-7. Déploiement du ransomware : J-0.

---
