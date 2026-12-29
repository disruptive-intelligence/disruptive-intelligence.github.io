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

Le principe fondamental de la reconstruction post-incident : un système compromis ne peut jamais être « nettoyé » avec certitude absolue. Le nettoyage (suppression du malware visible, patchs, reset des configurations) laisse un doute résiduel — l'attaquant a pu installer un mécanisme de persistance non détecté par l'investigation (rootkit, firmware implant, backdoor dans un fichier système légitime). Le seul moyen fiable de garantir l'éradication est la reconstruction à partir de sources propres : images gold (images système de référence, maintenues à jour), sauvegardes vérifiées antérieures à la compromission, ou installation fraîche depuis les médias d'origine.

En pratique, la reconstruction complète de tout le parc est rarement réalisable (trop long, trop coûteux). L'approche courante est un mix : reconstruction des systèmes critiques (DC, serveurs d'infrastructure, serveurs sensibles), nettoyage vérifié des systèmes moins critiques (postes de travail — réinstallation du poste si compromission confirmée, scan EDR approfondi sinon), et surveillance renforcée post-éradication (Ch.29) pour détecter une persistance non identifiée.

Un poste de travail confirmé compromis se réinstalle toujours : c'est plus rapide que de l'expertiser. À l'inverse, on n'hésite pas pour les contrôleurs de domaine, les hyperviseurs, les serveurs de sauvegarde et les consoles de sécurité, car une porte dérobée sur l'un d'eux rouvre tout le reste.

| Système | Choix |
|---|---|
| Contrôleurs de domaine, hyperviseurs, sauvegardes, consoles de sécurité | **Réinstaller** |
| Serveur où l'attaquant a été administrateur | **Réinstaller**, puis restaurer les données |
| Poste confirmé compromis | **Réinstaller** : c'est plus rapide que de l'expertiser |
| Machine suspecte, sans preuve | Contrôle approfondi par l'EDR, surveillance |
| Machine sans trace, journaux complets | Contrôle standard |

L'expression « source saine » demande un peu de rigueur. C'est un support de l'éditeur dont on a vérifié l'empreinte, ou une image de référence **antérieure** à l'intrusion et stockée hors d'atteinte. L'image maintenue à jour chaque mois sur un partage que l'attaquant pouvait modifier n'en est pas une.

## 28.2 Reconstruction par cercles de confiance

L'infrastructure est reconstruite en 3 cercles concentriques. Le **cercle 1 (noyau de confiance)** comprend les DC, le DNS interne, la PKI, l'infrastructure de sécurité (EDR console, SIEM, serveur de logs). Ces systèmes sont reconstruits en premier, à partir d'images gold, sur un réseau isolé. Ils forment le « noyau dur » à partir duquel le reste est déployé. Le **cercle 2 (services critiques)** comprend les serveurs de fichiers, la messagerie, les applications métier essentielles, le VPN, les portails clients. Ils sont reconstruits ou restaurés une fois le cercle 1 validé. Le **cercle 3 (reste du parc)** comprend les postes de travail, les services secondaires, les applications non critiques. Chaque cercle n'est reconnecté au réseau de production qu'après vérification complète du cercle précédent.

```mermaid
flowchart LR
    A["Cercle 1<br/>annuaire, DNS, PKI,<br/>administration,<br/>supervision"] --> B["Cercle 2<br/>fichiers, messagerie,<br/>applications vitales,<br/>accès distant"]
    B --> C["Cercle 3<br/>postes, services<br/>secondaires"]
```


Le cercle 1 se construit sur un **réseau neuf**, sans lien avec l'ancien, et on l'administre depuis des postes neufs, jamais depuis un poste de l'ancien réseau. C'est la contrainte la plus pénible à tenir au quotidien, et celle que l'on contourne en premier quand la fatigue arrive : il suffit d'une clé USB « juste pour récupérer un fichier ». Pour l'éviter, on prévoit un **sas** officiel, où chaque élément est analysé avant d'être transféré. Si le passage autorisé existe et fonctionne, personne n'a de raison d'en inventer un autre.

## 28.3 Restauration des données

La restauration des données (à distinguer de la reconstruction des systèmes) pose des questions spécifiques. Les sauvegardes sont-elles intactes ? (si elles sont chiffrées par le ransomware, elles sont inutilisables). Sont-elles antérieures à la compromission ? (attention au dwell time — si la compromission a commencé il y a 5 semaines et que les sauvegardes ont 4 semaines, elles contiennent potentiellement le malware ou des backdoors). Contiennent-elles des données exploitables ? (une sauvegarde de données utilisateur est différente d'une sauvegarde d'image système — restaurer les données sur un système reconstruit proprement est la bonne approche, restaurer une image système potentiellement compromise est la mauvaise).

Stratégie recommandée : restaurer les DONNÉES sur des SYSTÈMES reconstruits proprement (pas les images système depuis des sauvegardes qui pourraient être compromises). Vérifier l'intégrité des données restaurées (scan EDR, recherche d'artefacts malveillants).

En pratique, on procède dans cet ordre. On fixe d'abord la date de la première trace connue de l'attaquant. On prend une sauvegarde **antérieure** à cette date pour tout ce qui touche aux systèmes. Pour les données, on peut remonter moins loin : les fichiers sont contrôlés avant leur remise en service, et perdre cinq semaines de travail quand quelques jours suffisent n'aurait pas de sens.

La vérification de la sauvegarde se fait **hors du réseau** : elle s'ouvre, elle est complète, elle ne contient ni outil ni script de l'attaquant.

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
