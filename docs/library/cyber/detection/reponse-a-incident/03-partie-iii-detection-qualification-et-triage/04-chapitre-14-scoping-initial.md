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

Un poste, un segment ou tout le domaine ? La réponse détermine le confinement, la taille de l'équipe, les notifications et la durée.

- **Sous-estimer** laisse l'attaquant derrière le cordon.
- **Surestimer** arrête l'activité pour rien.
- Une première estimation est due dans les premières heures, même fausse. Elle sera corrigée.

## 14.2 Méthode de scoping rapide

Partir de ce qu'on a, et **pivoter** :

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


Le tour s'arrête quand un passage complet n'apporte **aucune nouvelle machine**. Tenir un tableau à jour :

| Machine | État | Preuve | Première trace | Comptes exposés | Collecte | Action |
|---|---|---|---|---|---|---|
| FS01 | Confirmée | Service PsExec (7045) | 13/03 21:52 UTC | `svc_deploy` | Triage fait | Isolée |
| PC-214 | Suspecte | Connexion du même compte | 12/03 08:10 UTC | utilisateur local | À faire | Surveillée |
| SRV-WEB | Écartée | Aucune trace, journaux complets | sans objet | aucun | Journaux | Aucune |

Trois états seulement : **confirmée, suspecte, écartée**. « Pas de trace » n'est pas « écartée » si les journaux manquent.

## 14.3 Première timeline

- Une ligne par fait : heure UTC, machine, compte, action, source.
- La première version sert à trouver la **date la plus ancienne**. C'est elle qui fixe la période à fouiller.
- Elle sera enrichie au chapitre 17.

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
