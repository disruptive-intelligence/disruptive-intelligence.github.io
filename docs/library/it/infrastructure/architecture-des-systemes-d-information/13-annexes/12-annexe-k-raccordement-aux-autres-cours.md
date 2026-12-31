---
title: Annexe K — Raccordement aux autres cours
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

L'architecture détermine une bonne part de ce que les autres disciplines pourront faire. Voici où poursuivre dans la Bibliothèque.

| Ce que l'architecture détermine | Où poursuivre |
|---|---|
| Ce que l'on peut arrêter, donc corriger, et les fenêtres de maintenance | [Maintien en condition de sécurité (MCS)](../../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) |
| Les chemins d'administration, la fédération, les comptes privilégiés | [Identités et contrôle d'accès](../../../../cyber/hardening/identites-et-controle-d-acces.md) |
| Les points de passage où observer, et la durée de conservation des journaux | [Analyste SOC](../../../../cyber/detection/analyste-soc/index.md) |
| Ce que l'on peut isoler, et si l'on peut encore administrer | [Réponse à incident](../../../../cyber/detection/reponse-a-incident/index.md) |
| La façon dont une attaque peut traverser l'architecture | [Threat modeling](../../../../cyber/notions/threat-modeling.md) |
| Le découpage en zones et le filtrage | [Segmentation réseau](../../../../cyber/notions/segmentation-reseau.md), [Zero Trust](../../../../cyber/notions/zero-trust.md) |
| L'annuaire et ses dépendances | [Active Directory](../../../active-directory/active-directory/index.md) |
| Les certificats, leur autorité et leur renouvellement | [Certificats numériques et PKI en entreprise](../../../../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) |
| Les copies, la reprise et leurs tests | [Sauvegardes et reprise d'activité](../../../../cyber/gouvernance/sauvegardes-et-reprise-d-activite/index.md) |
| Les bases du réseau | [Réseau](../../../reseau/reseau/index.md) |
| Les conteneurs et leur orchestration | [Docker](../../../conteneurs/docker/index.md), [Kubernetes](../../../conteneurs/kubernetes/index.md), [Conteneurs — Docker & Kubernetes](../../../conteneurs/conteneurs-docker-kubernetes/index.md) |

Chacune de ces disciplines a sa limite. Une architecture est un compromis accumulé avec le temps. Un inventaire n'est jamais le système. La détection ne voit que là où l'on regarde. La réponse à incident oblige à décider sans tout savoir. Les droits, eux, s'accumulent et se réduisent rarement d'eux-mêmes. Garder ces limites en tête évite d'attendre d'un outil ce qu'il ne peut pas donner.
