---
title: 'Chapitre 25 — GitOps : le dépôt aux commandes'
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie VI — Livrer en continu
  - index.md
---

## 25.1 Pousser ou tirer

Dans un pipeline classique, l'automate *pousse* la nouvelle version vers la production. Il doit donc en posséder les clés. S'il est compromis, la production l'est aussi.

L'approche **GitOps** inverse le mouvement. Un agent installé *dans* la production surveille le dépôt. Dès que la description change, il la *tire* et l'applique. Le pipeline n'a plus besoin d'accès à la production : il se contente d'écrire dans Git. Argo CD et Flux sont les outils les plus répandus, tous deux conçus pour Kubernetes.

```mermaid
flowchart TB
  D["Équipe"] -->|propose et fait relire| G["Dépôt Git<br/>état souhaité"]
  subgraph P["Production"]
    A["Agent GitOps"] --> K["Cluster"]
    K -.->|état réel| A
  end
  A -->|lit en continu| G
```


## 25.2 Ce que cela apporte

L'agent ne se contente pas de déployer. Il compare en permanence. Si quelqu'un modifie un réglage à la main, il le signale ou le remet en place. La dérive disparaît.

Le retour en arrière devient un geste simple, puisqu'il suffit d'annuler un commit. L'audit aussi : l'historique de Git *est* l'historique de la production. Et une reconstruction complète revient à pointer un cluster vide vers le dépôt.

L'inconvénient suit logiquement. Celui qui peut écrire dans ce dépôt dirige la production. L'agent lui-même possède de grands droits. Et un accès direct pour les urgences doit être prévu, avec une alerte à chaque usage.
