---
title: Chapitre 6 — Choisir une plateforme
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 6.1 Un marché bousculé

Pendant quinze ans, la question ne se posait presque pas : on prenait VMware. Le rachat de l'éditeur par Broadcom, conclu en novembre 2023, a tout remis en jeu. Les licences perpétuelles ont disparu au profit d'abonnements, les offres ont été regroupées, et de nombreux clients ont vu leur facture fortement augmenter.

Le calendrier ajoute sa pression. Le support général de vSphere 8 doit prendre fin le 11 octobre 2027[^c6-vsphere]. Les organisations doivent donc choisir entre passer à la génération suivante, avec son nouveau modèle commercial, et migrer ailleurs. Une migration sérieuse prend souvent près d'un an. En cette fin de 2026, ceux qui n'ont pas commencé à y réfléchir sont déjà en retard.

## 6.2 Les principales options

| Plateforme | Base | Points forts | Points d'attention |
|---|---|---|---|
| **VMware vSphere, VCF** | ESXi | Maturité, écosystème, compétences disponibles | Coût, dépendance à l'éditeur, cible privilégiée |
| **Hyper-V** | Windows | Intégré à Windows Server, familier des équipes Microsoft | Gestion à grande échelle, dépendance à l'écosystème |
| **Proxmox VE** | KVM, LXC, Debian | Libre, complet, sauvegarde associée | Support à organiser, moins d'outils tiers |
| **XCP-ng** | Xen | Libre, éditeur français, gestion avec Xen Orchestra | Communauté plus réduite |
| **Nutanix AHV** | KVM | Hyperconvergence intégrée, simplicité | Coût, dépendance à l'éditeur |
| **OpenStack** | KVM | Véritable cloud privé, multi-client | Complexité, équipe dédiée nécessaire |
| **OpenShift Virtualization, KubeVirt** | KVM dans Kubernetes | Réunit VM et conteneurs | Suppose de maîtriser Kubernetes |

**Proxmox VE** mérite un mot, parce que beaucoup le découvrent à la maison avant de le proposer au bureau. Cette plateforme autrichienne réunit KVM pour les machines virtuelles et LXC pour des conteneurs de système. Elle a beaucoup mûri ; la version 9.3 est sortie le 25 novembre 2026[^c6-pve]. Le logiciel est libre et complet sans payer. L'abonnement donne accès au dépôt destiné à la production et à une assistance.

## 6.3 Les bonnes questions

Comparer des listes de fonctions mène rarement à une bonne décision. Ces questions-là en disent davantage :

- **Que sait faire l'équipe ?** Une plateforme gratuite que personne ne maîtrise coûte cher à la première panne nocturne.
- **Que disent les éditeurs de nos applications ?** Certains n'assurent leur support que sur des hyperviseurs précis.
- **Quels outils s'y branchent ?** Sauvegarde, supervision et sécurité doivent suivre.
- **Comment en sort-on ?** On vérifie le format des disques et l'existence d'un outil de conversion.
- **Quel est le coût sur cinq ans ?** On y met les licences, le support, la formation et le temps passé.
- **Qui corrige les failles, et en combien de temps ?**

## 6.4 Le choix de HELIOMED

HELIOMED compare trois scénarios. Rester lui coûte trois fois le prix de l'ancien contrat. Passer à Hyper-V demande peu de formation, puisque l'équipe connaît Windows. Proxmox VE coûte peu en licences, mais deux applications médicales n'y sont pas certifiées.

L'entreprise retient une solution mixte : Proxmox pour les trois quarts des machines, et un petit cluster Hyper-V pour les deux applications certifiées. Ce n'est pas élégant. C'est honnête : la décision suit les contraintes réelles, et elle est écrite avec ses raisons, pour ceux qui la reprendront dans cinq ans.

> **À retenir.** Le meilleur hyperviseur est celui que votre équipe sait réparer, que vos éditeurs acceptent et dont vous pouvez sortir.

[^c6-vsphere]: Broadcom, *Upcoming End of Service for vSphere 8, vSAN 8, Aria 8, NSX 4 and VCF 5 product suite*. https://knowledge.broadcom.com/external/article/456708/upcoming-end-of-service-for-vsphere-8-vs.html
[^c6-pve]: Proxmox, *What's new in Proxmox VE 9.3*. https://proxmox.com/en/services/training-courses/videos/proxmox-virtual-environment/whats-new-in-proxmox-ve-9-3
