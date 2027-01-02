---
title: Virtualisation, conteneurs et automatisation
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
format: cours
revue: '2027-01-02'
---

*Comprendre les plateformes sur lesquelles tournent les applications, et la façon dont on les construit aujourd'hui*

**Cours complet, du niveau débutant au niveau intermédiaire** — 29 chapitres, 7 parties, un laboratoire, 6 fiches réflexes, 5 exercices corrigés. *À jour au 30 décembre 2026.*

*Hyperviseurs • Clusters • Stockage et réseau virtuels • Sécurité • Conteneurs • Infrastructure as code • CI/CD*

---

## Avant de commencer

Il y a vingt ans, installer un nouveau service voulait dire commander un serveur, attendre six semaines, le visser dans une baie et y passer deux jours. Aujourd'hui, une équipe crée dix serveurs avant le café, les configure tous de la même façon, y déploie une application et les supprime le soir. Entre les deux, il s'est passé trois choses : on a *virtualisé* les machines, on a *isolé* les applications dans des conteneurs, puis on a *écrit* l'infrastructure dans des fichiers que des automates exécutent.

Ce cours raconte ces trois changements et ce qu'ils impliquent. Il ne cherche pas à faire de vous un développeur ni un intégrateur. Il doit vous permettre de comprendre une plateforme virtualisée, de discuter avec ceux qui l'exploitent, d'en repérer les faiblesses et d'y mettre les mains sans crainte.

### Ce que vous saurez faire

À la fin, vous saurez expliquer ce que fait un hyperviseur et reconnaître ses principaux composants. Vous saurez lire l'état d'un cluster, distinguer un instantané d'une sauvegarde, et dire pourquoi un rançongiciel vise en priorité cette couche. Vous choisirez entre une machine virtuelle et un conteneur avec des arguments. Vous lirez un fichier Terraform, un playbook Ansible et un pipeline, et vous saurez où se cachent les secrets et les risques.

### Comment ce cours se raccorde aux autres

Plusieurs cours de la Bibliothèque entrent dans le détail d'un outil. Celui-ci donne la vue d'ensemble et explique comment ils s'emboîtent. Pour manipuler, vous poursuivrez avec [Docker](../docker/index.md), [Kubernetes](../kubernetes/index.md), [Conteneurs — Docker & Kubernetes](../conteneurs-docker-kubernetes/index.md) et [Ansible](../ansible/index.md). Pour les notions de réseau, de zones et de flux, le cours [Architecture des systèmes d'information](../../infrastructure/architecture-des-systemes-d-information/index.md) est le compagnon naturel, et [Matériel informatique & connectique](../../infrastructure/materiel-informatique-connectique/index.md) décrit les serveurs eux-mêmes.

### Le fil rouge

Nous suivrons **HELIOMED**, le groupe fictif de dispositifs médicaux déjà rencontré dans le cours d'architecture : 1 380 salariés, avec Lyon, Nantes et l'usine de Saint-Étienne. En 2012, son site de Nantes possédait quarante serveurs physiques. Nous la verrons virtualiser, puis automatiser, puis subir une attaque, et enfin remettre en question ses choix.

## Sommaire

- [Partie I — Comprendre la virtualisation](01-partie-i-comprendre-la-virtualisation/index.md)
    - [Chapitre 1 — Pourquoi virtualiser](01-partie-i-comprendre-la-virtualisation/01-chapitre-1-pourquoi-virtualiser.md)
    - [Chapitre 2 — Comment un hyperviseur partage une machine](01-partie-i-comprendre-la-virtualisation/02-chapitre-2-comment-un-hyperviseur-partage-une-mach.md)
    - [Chapitre 3 — Partager le processeur et la mémoire](01-partie-i-comprendre-la-virtualisation/03-chapitre-3-partager-le-processeur-et-la-memoire.md)
    - [Chapitre 4 — Le stockage virtuel](01-partie-i-comprendre-la-virtualisation/04-chapitre-4-le-stockage-virtuel.md)
    - [Chapitre 5 — Le réseau virtuel](01-partie-i-comprendre-la-virtualisation/05-chapitre-5-le-reseau-virtuel.md)
    - [Chapitre 6 — Choisir une plateforme](01-partie-i-comprendre-la-virtualisation/06-chapitre-6-choisir-une-plateforme.md)
- [Partie II — Exploiter une plateforme virtualisée](02-partie-ii-exploiter-une-plateforme-virtualisee/index.md)
    - [Chapitre 7 — Cluster, migration à chaud et haute disponibilité](02-partie-ii-exploiter-une-plateforme-virtualisee/01-chapitre-7-cluster-migration-a-chaud-et-haute-disp.md)
    - [Chapitre 8 — Stockage partagé et hyperconvergence](02-partie-ii-exploiter-une-plateforme-virtualisee/02-chapitre-8-stockage-partage-et-hyperconvergence.md)
    - [Chapitre 9 — Modèles, clones et premier démarrage](02-partie-ii-exploiter-une-plateforme-virtualisee/03-chapitre-9-modeles-clones-et-premier-demarrage.md)
    - [Chapitre 10 — Sauvegarder et restaurer des machines virtuelles](02-partie-ii-exploiter-une-plateforme-virtualisee/04-chapitre-10-sauvegarder-et-restaurer-des-machines.md)
    - [Chapitre 11 — Virtualiser les postes de travail](02-partie-ii-exploiter-une-plateforme-virtualisee/05-chapitre-11-virtualiser-les-postes-de-travail.md)
    - [Chapitre 12 — Dimensionner, surveiller et migrer](02-partie-ii-exploiter-une-plateforme-virtualisee/06-chapitre-12-dimensionner-surveiller-et-migrer.md)
- [Partie III — Sécuriser la couche de virtualisation](03-partie-iii-securiser-la-couche-de-virtualisation/index.md)
    - [Chapitre 13 — Pourquoi l'hyperviseur est une cible de choix](03-partie-iii-securiser-la-couche-de-virtualisation/01-chapitre-13-pourquoi-l-hyperviseur-est-une-cible-d.md)
    - [Chapitre 14 — Protéger la plateforme](03-partie-iii-securiser-la-couche-de-virtualisation/02-chapitre-14-proteger-la-plateforme.md)
    - [Chapitre 15 — Détecter et réagir](03-partie-iii-securiser-la-couche-de-virtualisation/03-chapitre-15-detecter-et-reagir.md)
- [Partie IV — Des machines virtuelles aux conteneurs](04-partie-iv-des-machines-virtuelles-aux-conteneurs/index.md)
    - [Chapitre 16 — Deux façons d'isoler](04-partie-iv-des-machines-virtuelles-aux-conteneurs/01-chapitre-16-deux-facons-d-isoler.md)
    - [Chapitre 17 — Le conteneur au quotidien](04-partie-iv-des-machines-virtuelles-aux-conteneurs/02-chapitre-17-le-conteneur-au-quotidien.md)
    - [Chapitre 18 — Orchestrer : ce que fait Kubernetes](04-partie-iv-des-machines-virtuelles-aux-conteneurs/03-chapitre-18-orchestrer-ce-que-fait-kubernetes.md)
    - [Chapitre 19 — Faire cohabiter les deux mondes](04-partie-iv-des-machines-virtuelles-aux-conteneurs/04-chapitre-19-faire-cohabiter-les-deux-mondes.md)
- [Partie V — Écrire l'infrastructure](05-partie-v-ecrire-l-infrastructure/index.md)
    - [Chapitre 20 — L'infrastructure sous forme de code](05-partie-v-ecrire-l-infrastructure/01-chapitre-20-l-infrastructure-sous-forme-de-code.md)
    - [Chapitre 21 — Créer des ressources avec OpenTofu et Terraform](05-partie-v-ecrire-l-infrastructure/02-chapitre-21-creer-des-ressources-avec-opentofu-et.md)
    - [Chapitre 22 — Configurer les systèmes avec Ansible](05-partie-v-ecrire-l-infrastructure/03-chapitre-22-configurer-les-systemes-avec-ansible.md)
    - [Chapitre 23 — Git, la relecture et les secrets](05-partie-v-ecrire-l-infrastructure/04-chapitre-23-git-la-relecture-et-les-secrets.md)
- [Partie VI — Livrer en continu](06-partie-vi-livrer-en-continu/index.md)
    - [Chapitre 24 — L'intégration et le déploiement continus](06-partie-vi-livrer-en-continu/01-chapitre-24-l-integration-et-le-deploiement-contin.md)
    - [Chapitre 25 — GitOps : le dépôt aux commandes](06-partie-vi-livrer-en-continu/02-chapitre-25-gitops-le-depot-aux-commandes.md)
    - [Chapitre 26 — Protéger la chaîne de fabrication](06-partie-vi-livrer-en-continu/03-chapitre-26-proteger-la-chaine-de-fabrication.md)
- [Partie VII — Ce que cela implique](07-partie-vii-ce-que-cela-implique.md)
    - [Chapitre 27 — Les coûts et les licences](07-partie-vii-ce-que-cela-implique.md#chapitre-27-les-couts-et-les-licences)
    - [Chapitre 28 — Les équipes et les responsabilités](07-partie-vii-ce-que-cela-implique.md#chapitre-28-les-equipes-et-les-responsabilites)
    - [Chapitre 29 — Les tendances à suivre](07-partie-vii-ce-que-cela-implique.md#chapitre-29-les-tendances-a-suivre)
- [Annexes](08-annexes.md)
    - [Annexe A — Laboratoire : construire une petite plateforme](08-annexes.md#annexe-a-laboratoire-construire-une-petite-plateforme)
    - [Annexe B — Check-list d'une plateforme de virtualisation](08-annexes.md#annexe-b-check-list-dune-plateforme-de-virtualisation)
    - [Annexe C — Check-list de l'automatisation](08-annexes.md#annexe-c-check-list-de-lautomatisation)
    - [Annexe D — Fiches réflexes](08-annexes.md#annexe-d-fiches-reflexes)
    - [Annexe E — Exercices](08-annexes.md#annexe-e-exercices)
    - [Annexe F — Glossaire](08-annexes.md#annexe-f-glossaire)
    - [Annexe G — Pour aller plus loin](08-annexes.md#annexe-g-pour-aller-plus-loin)
