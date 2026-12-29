---
title: Chapitre 28 — Reconstruction des systèmes
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 28.1 Reconstruire plutôt que nettoyer

- Un système compromis au niveau administrateur ne peut pas être déclaré propre avec certitude. On **réinstalle** depuis une source saine.
- Réinstaller tout le parc est rarement possible. On choisit :

| Système | Choix |
|---|---|
| Contrôleurs de domaine, hyperviseurs, sauvegardes, consoles de sécurité | **Réinstaller** |
| Serveur où l'attaquant a été administrateur | **Réinstaller**, puis restaurer les données |
| Poste confirmé compromis | **Réinstaller** : c'est plus rapide que de l'expertiser |
| Machine suspecte, sans preuve | Contrôle approfondi par l'EDR, surveillance |
| Machine sans trace, journaux complets | Contrôle standard |

- Une source saine, c'est un support de l'éditeur vérifié ou une image de référence **antérieure** à l'intrusion et stockée hors d'atteinte.

## 28.2 Reconstruction par cercles de confiance

```mermaid
flowchart LR
    A["Cercle 1<br/>annuaire, DNS, PKI,<br/>administration,<br/>supervision"] --> B["Cercle 2<br/>fichiers, messagerie,<br/>applications vitales,<br/>accès distant"]
    B --> C["Cercle 3<br/>postes, services<br/>secondaires"]
```


- Le cercle 1 se construit sur un **réseau neuf**, sans lien avec l'ancien.
- On administre ce réseau depuis des postes neufs, jamais depuis un poste de l'ancien.
- Rien ne passe de l'ancien au nouveau sans contrôle. Prévoir un **sas** : analyse, puis transfert.
- Un cercle n'ouvre que lorsque le précédent est vérifié.

## 28.3 Restauration des données

**Quelle sauvegarde ?**

1. Fixer la date de la première trace de l'attaquant.
2. Prendre une sauvegarde **antérieure** pour les systèmes.
3. Pour les données, on peut prendre plus récent : les fichiers sont contrôlés avant remise en service.

Deux règles :

- restaurer des **données** sur un système neuf, pas une image système douteuse ;
- vérifier la sauvegarde **hors du réseau** : elle s'ouvre, elle est complète, elle ne contient ni outil ni script de l'attaquant.

> **Piège fréquent :** brancher le seul support intact sur le réseau encore compromis. Travailler sur une copie, dans une zone isolée.

## 28.4 Fil rouge — BLACKTIDE : la reconstruction

> **🔍 BLACKTIDE — Épisode 28**
>
> La reconstruction suit le modèle par cercles de confiance.
>
> **Cercle 1 (J+5 à J+7) :** 3 DC réinstallés sous Windows Server 2022 et durcis selon le CIS Benchmark, avec les mêmes noms et adresses qu'avant. Ils reprennent l'annuaire nettoyé sur DC-PIVOT, qui est ensuite rétrogradé et détruit : il contenait les nouveaux secrets. SIEM Splunk vérifié. Console EDR CrowdStrike vérifiée.
>
> **Cercle 2 (J+7 à J+10) :** Serveurs de fichiers reconstruits (installation fraîche Windows Server 2022). Données restaurées depuis les sauvegardes hebdomadaires sur bandes offline — intactes, mais avec 6 jours de perte de données (les sauvegardes quotidiennes sur NAS réseau sont partiellement chiffrées — inutilisables). Messagerie Microsoft 365 : tokens révoqués, conditional access policies renforcées, règles de forwarding malveillantes supprimées.
>
> **Cercle 3 (J+10 à J+12) :** Postes de travail des 3 sites impactés : les postes confirmés compromis (12 machines) sont réinstallés. Les autres subissent un scan EDR approfondi et un reset de l'utilisateur local admin (LAPS activé à cette occasion).

---
