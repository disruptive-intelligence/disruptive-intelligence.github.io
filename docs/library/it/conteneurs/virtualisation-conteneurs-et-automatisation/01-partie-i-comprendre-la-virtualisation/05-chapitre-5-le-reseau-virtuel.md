---
title: Chapitre 5 — Le réseau virtuel
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 5.1 Un commutateur qui n'existe pas

Quinze VM se partagent un hôte qui possède quatre prises réseau. L'hyperviseur crée donc un **commutateur virtuel**, un programme qui se comporte comme un vrai. Chaque VM y branche sa carte virtuelle, et le commutateur est relié au monde extérieur par les cartes physiques.

Deux VM du même hôte et du même réseau échangent *sans jamais sortir de la machine*. C'est très rapide. C'est aussi un angle mort : le pare-feu, la sonde de détection et le commutateur de la baie ne voient rien passer.

## 5.2 VLAN et liaisons agrégées

L'entreprise ne veut pas que la paie et l'invité du Wi-Fi se trouvent sur le même réseau. Chaque groupe de VM reçoit donc un numéro de **VLAN**. La prise physique de l'hôte doit transporter tous ces réseaux à la fois : on la configure en mode **trunk**, où chaque trame porte l'étiquette de son réseau.

```mermaid
flowchart TB
  V1["VM paie<br/>VLAN 20"] --> S["Commutateur virtuel"]
  V2["VM web<br/>VLAN 30"] --> S
  V3["VM de test<br/>VLAN 90"] --> S
  S --> N["Deux cartes physiques agrégées<br/>trunk : 20, 30, 90"]
  N --> C["Commutateur de la baie"]
  C --> F["Pare-feu : filtre entre les VLAN"]
  G["Interface d'administration de l'hôte<br/>réseau séparé"] --> C
```


Un hôte sérieux sépare au moins quatre usages : l'administration, le trafic des VM, le stockage et la migration. Le trafic de migration transporte la *mémoire* des machines, avec tout ce qu'elle contient ; on l'isole et on le chiffre. Le réseau d'administration ne doit être joignable que depuis des postes dédiés.

## 5.3 Suivre une trame, de la VM jusqu'à Internet

Pour bien comprendre ces briques, suivons un paquet. La VM « web » du VLAN 30 veut joindre un serveur sur Internet.

1. Le système invité remet la trame à sa carte virtuelle. Il croit parler à du matériel.
2. Le commutateur virtuel reçoit la trame. Il sait que ce port appartient au VLAN 30, et vérifie ses propres règles de filtrage.
3. La destination ne se trouve pas dans l'hôte. Le commutateur ajoute l'étiquette 30 et envoie la trame par une carte physique.
4. Le commutateur de la baie reçoit la trame sur un port en mode trunk. Il lit l'étiquette et la dirige vers le pare-feu.
5. Le pare-feu contrôle, traduit l'adresse et envoie le paquet vers Internet.

Si la VM ne joint personne, on refait ce trajet étape par étape. Le VLAN est-il bien attribué à la carte virtuelle ? Est-il autorisé sur le port physique ? Le pare-feu voit-il arriver quelque chose ? Dans un nombre étonnant de cas, le VLAN a été oublié sur *un seul* des hôtes : tout fonctionne, puis la VM migre, et le service disparaît.

## 5.4 Le réseau défini par logiciel

Dans une grande plateforme, configurer chaque commutateur physique à chaque nouveau réseau devient impossible. On construit alors des réseaux *par-dessus* le réseau. Les trames des VM sont emballées dans des paquets ordinaires qui voyagent entre les hôtes, grâce à un protocole comme **VXLAN**. Le réseau physique ne transporte que des paquets entre hôtes, sans connaître les réseaux qui circulent à l'intérieur. On parle de **SDN**, pour réseau défini par logiciel.

Cette approche apporte une possibilité intéressante : filtrer *au niveau de chaque carte virtuelle*. Deux serveurs du même VLAN peuvent être empêchés de se parler. C'est la **microsegmentation**, et elle répond directement à l'angle mort du paragraphe précédent. NSX chez VMware, le pare-feu intégré de Proxmox ou les groupes de sécurité d'OpenStack reposent sur ce principe.

Elle a un coût : quelqu'un doit connaître les flux légitimes, les écrire et les entretenir. Sans ce travail, on finit par tout autoriser.

## 5.5 L'accès direct au matériel

Pour certains usages, le passage par un commutateur logiciel est trop lent. On peut alors confier un périphérique entier à une VM, ce que l'on nomme **PCI passthrough**, ou le découper en plusieurs périphériques virtuels, avec **SR-IOV**. Les cartes graphiques destinées à l'intelligence artificielle s'utilisent souvent ainsi.

La VM gagne en vitesse et perd en souplesse. Attachée à un matériel précis, elle ne se déplace plus aussi facilement. L'isolement repose alors sur l'**IOMMU**, décrite dans le cours [Matériel informatique & connectique](../../../infrastructure/materiel-informatique-connectique/index.md).
