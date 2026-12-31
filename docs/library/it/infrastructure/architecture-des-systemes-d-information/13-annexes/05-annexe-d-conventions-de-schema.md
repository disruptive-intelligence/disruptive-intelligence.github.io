---
title: Annexe D — Conventions de schéma
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

| Convention | Signification habituelle | Peut-on s'y fier ? |
|---|---|---|
| Position haute | L'extérieur, Internet | Souvent |
| Position basse | Les données | Souvent |
| Nuage | Ce que l'on ne maîtrise ou ne détaille pas | Souvent |
| Boîtes empilées | Plusieurs exemplaires | Parfois |
| Trait pointillé | Flux logique, relation, lien non permanent | Rarement |
| Double ligne | Redondance, ou haut débit | Rarement |
| Composant à cheval | Il traverse une frontière, et doit toujours être interrogé | Souvent |

Les schémas de ce cours reprennent les symboles popularisés par les équipementiers et par les simulateurs réseau.

| Symbole | Ce qu'il représente |
|---|---|
| Cylindre plat, avec des flèches | Un routeur |
| Boîte plate, avec une rangée de prises | Un switch |
| Boîte plate, avec une roue fléchée | Un switch de niveau 3, qui sait aussi router entre VLAN |
| Mur de briques | Un pare-feu |
| Boîtier vert, avec des flèches en éventail | Un load balancer |
| Boîtier violet, avec un cadenas | Un chiffreur ou un concentrateur VPN |
| Écran violet, avec une loupe | Une sonde ou un dispositif de détection |
| Bouclier orange, avec une clé | Un bastion, ou un poste d'administration |
| Cylindre vertical | Une base de données |
| Triangles verts sur un lien | Le lien est actif aux deux bouts, comme dans Packet Tracer |

La couleur des traits indique leur nature, rappelée par la légende au bas de chaque dessin. La couleur des zones est une aide à la lecture : rouge pour l'extérieur, orange pour la DMZ et les passerelles, vert et bleu pour l'intérieur.

Aucune de ces conventions n'est imposée par une norme que tout le monde suivrait. Des notations formelles existent, comme UML, ArchiMate ou le modèle C4, qui décrit un système en quatre niveaux de détail. Vous les rencontrerez surtout chez les architectes et les développeurs. La première question devant un schéma inconnu reste donc : *y a-t-il une légende ?*

Une boîte peut représenter une machine, un rôle, un groupe, un service ou un fournisseur. Un trait peut représenter un câble, un flux, une relation, une simple proximité, ou rien de précis.
