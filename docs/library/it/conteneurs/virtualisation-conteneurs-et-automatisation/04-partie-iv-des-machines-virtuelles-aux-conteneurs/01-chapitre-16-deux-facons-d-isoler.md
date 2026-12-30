---
title: Chapitre 16 — Deux façons d'isoler
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie IV — Des machines virtuelles aux conteneurs
  - index.md
---

## 16.1 Ce que partage un conteneur

Une VM emporte un système d'exploitation entier. Pour lancer un petit site web, on démarre donc un noyau, des dizaines de services et plusieurs gigaoctets de fichiers. C'est solide, et c'est lourd.

Un **conteneur** adopte une autre idée. Il ne simule pas une machine : il isole un *processus* du système existant. Le programme voit ses propres fichiers, son propre réseau et sa propre liste de processus, mais il utilise le *même noyau* que ses voisins. Il démarre en une fraction de seconde et n'occupe que ce dont il a besoin.

```mermaid
flowchart TB
  subgraph VM["Machines virtuelles"]
    direction TB
    a["Application A"] --> ka["Système et noyau A"]
    b["Application B"] --> kb["Système et noyau B"]
    ka --> hy["Hyperviseur"]
    kb --> hy
  end
  subgraph CT["Conteneurs"]
    direction TB
    c["Application A<br/>et ses bibliothèques"] --> no["Noyau Linux partagé"]
    d["Application B<br/>et ses bibliothèques"] --> no
  end
```


Linux réalise cet isolement avec deux mécanismes. Les **namespaces** limitent ce que le processus *voit*. Les **cgroups** limitent ce qu'il *consomme*. D'autres protections restreignent les appels qu'il peut adresser au noyau. Il n'existe donc pas d'objet « conteneur » dans Linux : c'est un nom commode pour un ensemble de cloisons.

![Terminal portuaire couvert de conteneurs de couleur](../../../../assets/virtualisation-conteneurs-et-automatisation-port.webp)

*Le terminal d'Aarhus, au Danemark. L'image a donné son nom à la technique : une boîte au format standard, que l'on déplace sans connaître son contenu. Image : Guillaume Baviere, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Aarhus_container_terminal.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

## 16.2 Le même noyau, avec ses conséquences

Partager le noyau explique les avantages *et* les limites. Un conteneur Linux a besoin d'un noyau Linux ; sur Windows ou macOS, Docker Desktop lance donc discrètement une VM. Et une faille du noyau, ou du programme qui crée les conteneurs, peut ouvrir la cloison.

C'est arrivé plusieurs fois. En novembre 2025, trois failles de **runc**, le composant qui démarre la plupart des conteneurs du monde, permettaient d'en sortir à condition de pouvoir lancer un conteneur avec une configuration piégée[^c16-runc]. Des correctifs sont parus aussitôt. L'épisode rappelle qu'une plateforme de conteneurs se met à jour comme un hyperviseur.

## 16.3 Tout un éventail entre les deux

L'opposition entre VM et conteneur est commode, mais incomplète. Il existe des solutions intermédiaires, qui cherchent la légèreté de l'un et la solidité de l'autre.

| Solution | Principe | Isolement | Usage type |
|---|---|---|---|
| Conteneur ordinaire | Processus cloisonné, noyau partagé | Moyen | Applications d'une même organisation |
| Conteneur sans privilège, *rootless* | L'administrateur du conteneur n'est personne sur l'hôte | Moyen à bon | Bonne pratique par défaut |
| Conteneur de système, LXC | Se comporte comme une petite machine | Moyen | Services Linux légers, laboratoire |
| gVisor | Un faux noyau s'interpose | Bon | Code peu fiable |
| Kata Containers | Chaque conteneur dans une petite VM | Fort | Clients différents sur un même hôte |
| MicroVM, Firecracker | VM minimale démarrée en une fraction de seconde | Fort | Fonctions à la demande chez les fournisseurs |
| Machine virtuelle | Machine complète | Fort | Systèmes variés, applications classiques |
| Serveur physique dédié | Aucun partage | Maximal | Exigence réglementaire ou de performance |

## 16.4 Choisir

La question n'est pas de savoir laquelle est la meilleure, mais ce que l'on veut isoler, de qui, et avec quelle équipe.

Une VM convient quand l'application a besoin de Windows, d'un noyau particulier, d'un état durable, ou quand son éditeur ne prend en charge que ce mode. Un conteneur convient quand l'application est livrée souvent, se multiplie facilement et ne garde pas de données en elle. Pour exécuter du code dont on se méfie, on choisit une frontière forte : VM ou microVM.

Dans la réalité, on combine. La plupart des conteneurs du monde tournent *dans des machines virtuelles*. L'hyperviseur apporte la solidité et la gestion du matériel, les conteneurs apportent la vitesse de livraison.

> **À retenir.** Une VM isole une machine, un conteneur isole un processus. Le premier est une cloison de béton, le second une cloison légère, très pratique entre gens de confiance.

[^c16-runc]: CNCF, *runc container breakout vulnerabilities: a technical overview*, novembre 2025. https://www.cncf.io/blog/2025/11/28/runc-container-breakout-vulnerabilities-a-technical-overview/
