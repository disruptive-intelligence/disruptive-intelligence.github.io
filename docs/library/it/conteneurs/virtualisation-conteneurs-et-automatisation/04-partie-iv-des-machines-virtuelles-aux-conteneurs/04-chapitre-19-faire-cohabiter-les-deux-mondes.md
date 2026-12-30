---
title: Chapitre 19 — Faire cohabiter les deux mondes
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie IV — Des machines virtuelles aux conteneurs
  - index.md
---

## 19.1 Des VM dans Kubernetes

Beaucoup d'organisations se retrouvent avec deux plateformes, deux équipes et deux outils de supervision. Le projet **KubeVirt** propose de les réunir : il fait tourner de vraies machines virtuelles *à l'intérieur* de Kubernetes, décrites comme le reste. Red Hat le propose sous le nom d'OpenShift Virtualization.

L'idée séduit ceux qui quittent VMware et investissent déjà dans les conteneurs. Elle suppose toutefois une équipe à l'aise avec Kubernetes. Celle qui cherche seulement à faire tourner quarante VM Windows aura une vie plus simple avec Proxmox ou Hyper-V.

## 19.2 Moderniser sans se perdre

Déplacer une application ancienne dans un conteneur ne la modernise pas. Si elle écrit ses données dans son propre dossier, garde ses sessions en mémoire et exige un redémarrage manuel, elle fera exactement la même chose, en plus difficile à comprendre.

On examine donc chaque application et l'on choisit une voie : la laisser sur sa VM, la mettre en conteneur après quelques adaptations, la remplacer par un service du marché, ou l'arrêter. Cette dernière option est la plus oubliée, et souvent la plus rentable.

Chez HELIOMED, sur soixante-dix applications, neuf sont passées en conteneurs : le portail client et ses services, qui changent chaque semaine. Quarante-huit sont restées sur des VM. Treize ont été supprimées, et personne n'a réclamé.
