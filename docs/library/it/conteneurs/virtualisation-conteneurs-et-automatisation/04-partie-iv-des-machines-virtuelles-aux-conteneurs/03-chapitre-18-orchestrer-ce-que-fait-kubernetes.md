---
title: 'Chapitre 18 — Orchestrer : ce que fait Kubernetes'
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie IV — Des machines virtuelles aux conteneurs
  - index.md
---

## 18.1 Le problème qui apparaît à grande échelle

Avec cinq conteneurs sur une machine, un fichier *Compose* suffit. Avec trois cents conteneurs sur vingt machines, de nouvelles questions se posent. Où placer chacun ? Que faire quand une machine tombe ? Comment déployer une version sans coupure ? Comment un service en trouve-t-il un autre, si son adresse change sans cesse ?

**Kubernetes** répond à ces questions. On lui déclare un *état souhaité*, par exemple « je veux trois exemplaires de cette application », et il travaille sans relâche pour que la réalité y corresponde. Un exemplaire meurt ? Il en relance un. Une machine disparaît ? Il replace ses conteneurs ailleurs.

Cette logique, la **réconciliation**, est l'idée centrale de tout ce qui suit. On ne donne pas des ordres, on décrit un but.

## 18.2 Le vocabulaire minimal

| Terme | Ce que c'est |
|---|---|
| **Cluster** | L'ensemble des machines gérées |
| **Nœud** | Une machine du cluster, souvent une VM |
| **Plan de contrôle** | Le cerveau : interface de commande, planificateur et base d'état |
| **Pod** | La plus petite unité, un ou plusieurs conteneurs solidaires |
| **Deployment** | « Je veux tant d'exemplaires de ce pod » |
| **Service** | Une adresse stable devant des pods qui changent |
| **Ingress, Gateway** | L'entrée du trafic extérieur |
| **ConfigMap, Secret** | Les réglages et les secrets fournis aux pods |
| **Namespace** | Un espace de rangement et de droits |

Un point d'actualité mérite d'être connu. Le contrôleur d'entrée le plus répandu, *Ingress NGINX*, n'est plus maintenu depuis mars 2026 et ne reçoit plus de correctifs de sécurité[^c18-ingress]. Un cluster qui l'emploie encore doit migrer, par exemple vers l'interface *Gateway API*. Voilà une question simple et utile à poser lors d'un audit.

## 18.3 Suivre un déploiement, étape par étape

Que se passe-t-il quand on demande trois exemplaires d'une application ?

```mermaid
sequenceDiagram
  participant U as Équipe
  participant A as Interface de commande
  participant E as Base d'état
  participant P as Planificateur
  participant N as Agent d'un nœud
  participant R as Registre d'images
  U->>A: Je veux trois exemplaires
  A->>A: Vérifier l'identité, les droits et les règles
  A->>E: Enregistrer l'état souhaité
  P->>A: Trois pods n'ont pas de place attribuée
  P->>A: Je les place sur ces nœuds
  N->>A: Un pod m'est attribué
  N->>R: Télécharger l'image
  N->>A: Le pod est démarré et répond
```


Personne ne commande directement personne. Chaque composant observe l'état enregistré, remarque un écart et fait sa part. Cette organisation explique la robustesse de l'ensemble. Elle explique aussi pourquoi l'interface de commande et la base d'état sont les deux éléments à protéger en premier : la seconde contient tous les réglages, secrets compris.

## 18.4 En avez-vous besoin ?

Kubernetes est puissant et exigeant. Il faut le mettre à jour plusieurs fois par an, surveiller son réseau, gérer ses droits et former des personnes. Une organisation qui exploite dix applications internes stables n'y gagne souvent rien. Quelques VM avec Docker Compose feront le même travail avec beaucoup moins de soucis.

Il devient intéressant quand plusieurs équipes livrent souvent, quand la charge varie, ou quand l'on veut la même plateforme dans sa salle et chez un fournisseur. Dans ce cas, une offre *gérée*, où un prestataire exploite le plan de contrôle, épargne une grande partie de l'effort.

Pour apprendre à le manipuler, voyez le cours [Kubernetes](../../kubernetes/index.md).

> **À retenir.** Kubernetes maintient un état que l'on a décrit. C'est une excellente réponse à un problème que beaucoup d'organisations n'ont pas.

[^c18-ingress]: Kubernetes, *Ingress NGINX Retirement: What You Need to Know*, novembre 2025. https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/
