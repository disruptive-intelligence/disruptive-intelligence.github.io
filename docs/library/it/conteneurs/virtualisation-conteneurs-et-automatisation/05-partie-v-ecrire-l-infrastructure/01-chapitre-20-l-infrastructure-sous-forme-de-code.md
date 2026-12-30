---
title: Chapitre 20 — L'infrastructure sous forme de code
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie V — Écrire l'infrastructure
  - index.md
---

## 20.1 Le classeur et la vérité

Dans beaucoup d'organisations, la description du système d'information se trouve dans un document. Il a été juste le jour de sa rédaction. Depuis, quelqu'un a ouvert un port en urgence, un autre a changé une adresse, et personne n'a mis le document à jour. Le jour où il faut reconstruire, on s'aperçoit que la vérité n'est écrite nulle part.

L'**infrastructure as code**, ou IaC, renverse la situation. On décrit les serveurs, les réseaux et les règles dans des fichiers texte. Un outil lit ces fichiers et construit ce qu'ils décrivent. Le document n'est plus une copie de la réalité : il en est la *source*.

Les conséquences dépassent largement la technique. Puisque l'infrastructure est du texte, on la range dans **Git**. On sait qui a changé quoi, quand et pourquoi. On relit une modification avant de l'appliquer. On revient à la version d'hier. On reconstruit à l'identique ailleurs.

## 20.2 Dire quoi, plutôt que dire comment

Deux approches existent. L'approche **impérative** énumère des actions : créer la machine, ajouter un disque, ouvrir le port. Un script classique procède ainsi. Relancé une seconde fois, il risque de créer une deuxième machine.

L'approche **déclarative** décrit un résultat : il existe une machine, avec ce disque et ce port. L'outil compare ce résultat à la réalité et n'effectue que les changements nécessaires. Relancé, il ne fait rien.

Cette propriété porte un nom : l'**idempotence**. Une opération est idempotente quand la répéter ne change rien de plus. C'est elle qui permet d'automatiser sans peur, et c'est le mot à retenir de tout ce chapitre.

## 20.3 Quatre familles d'outils

On confond souvent des outils qui ne répondent pas à la même question.

| Question | Famille | Exemples |
|---|---|---|
| Comment fabriquer un modèle de machine ? | Construction d'images | Packer, Dockerfile |
| Comment créer les machines et les réseaux ? | Provisionnement | OpenTofu, Terraform, Pulumi |
| Comment les configurer ? | Gestion de configuration | Ansible, Puppet, Salt, DSC |
| Comment livrer l'application ? | Déploiement | GitLab CI, GitHub Actions, Argo CD |

Ces familles s'enchaînent naturellement. Packer prépare le modèle, OpenTofu crée dix machines à partir de lui, Ansible les configure, et un pipeline orchestre l'ensemble. Les frontières sont souples, et certains outils débordent sur la famille voisine. Mais savoir à quelle question chacun répond évite bien des débats stériles.

```mermaid
flowchart TB
  G["Dépôt Git<br/>toute la description"] --> P["Packer<br/>modèle à jour"]
  P --> T["OpenTofu<br/>crée machines et réseaux"]
  G --> T
  T --> A["Ansible<br/>configure les systèmes"]
  G --> A
  A --> D["Pipeline<br/>déploie l'application"]
  G --> D
  D --> S["Service en production"]
  S -.->|écart constaté : on corrige le code| G
```


## 20.4 Ce qui change pour les personnes

Le plus difficile n'est pas l'outil. Un administrateur expérimenté sait réparer un serveur en trois minutes à la main. On lui demande désormais de modifier un fichier, de le faire relire et d'attendre qu'un automate l'applique. Il a l'impression de perdre du temps, et sur l'instant, il a raison.

Le gain apparaît plus tard : au quatrième serveur identique, au départ d'un collègue, au moment de la reconstruction. Pour que la bascule prenne, la règle doit être claire. Ce qui est géré par le code ne se modifie plus à la main. Et l'on prévoit une exception écrite pour l'urgence : on répare d'abord, puis on reporte la correction dans le code *le jour même*.

> **À retenir.** Une infrastructure écrite se relit, se compare et se reconstruit. Une infrastructure cliquée se devine.
