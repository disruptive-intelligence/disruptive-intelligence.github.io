---
title: Chapitre 13 — Un cloud dans le cloud
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie IV — Kubernetes
  - index.md
---

## 13.1 Pourquoi il attire

Un cluster Kubernetes réunit au même endroit des dizaines d'applications, leurs secrets, leurs droits sur le cloud et une interface unique pour tout commander. Unit 42 a mesuré une hausse de 282 % en un an des opérations d'attaquants liées à Kubernetes, vol de jetons compris, et relevé une activité suspecte de ce type dans 22 % des environnements cloud observés en 2025.[^u13]

## 13.2 Trois frontières

On confond facilement trois limites qui n'ont pas la même solidité.

Le **conteneur** isole un processus, avec un noyau partagé. C'est une cloison, pas un mur. L'**espace de noms** range les objets et sert à découper les droits ; il n'isole rien par lui-même, ni le réseau, ni les machines. Le **cluster** est la seule frontière forte. Des applications de sensibilités très différentes, ou de clients différents, méritent des clusters distincts, ou au moins des nœuds séparés.

## 13.3 Le trajet type

```mermaid
flowchart TB
    A["Faille dans une application"] --> B["Code exécuté<br/>dans un pod"]
    B --> C["Jeton du pod"]
    B --> D["Service de métadonnées<br/>du nœud"]
    B --> E["Réseau interne<br/>du cluster"]
    C --> F["Interface de Kubernetes"]
    F --> G["Secrets, autres pods"]
    F --> H["Pod privilégié"]
    H --> I["Nœud entier"]
    D --> J["Compte cloud"]
    I --> J
```


Toute la partie consiste à couper ces flèches, une par une.

[^u13]: Unit 42, [*Understanding Current Threats to Kubernetes Environments*](https://unit42.paloaltonetworks.com/modern-kubernetes-threats/), 2026.

---
