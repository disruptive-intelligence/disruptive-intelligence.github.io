---
title: Annexe G — Pièges de lecture
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

## Lire les symboles

| Piège | Comment le déjouer |
|---|---|
| Lire un rôle comme une machine | Combien y en a-t-il réellement ? |
| Croire qu'un trait signifie une autorisation | Est-ce permis, ou seulement possible ? |
| Prendre une frontière dessinée pour une frontière réelle | Qu'est-ce qui empêche de passer ? |
| Prendre une identification pour une certitude | Un port et une position font un faisceau d'indices, pas une preuve |
| Croire un schéma à jour | Datez-le |
| Juger une anomalie sans demander sa date | Chaque anomalie a une histoire |
| Déduire une architecture de la taille de l'organisation | Cherchez la contrainte |

## Comprendre les composants

| Piège | Comment le déjouer |
|---|---|
| Confondre proxy et reverse proxy | Sert-il à sortir, ou à entrer ? |
| Croire qu'un reverse proxy voit toujours le contenu | Où le chiffrement est-il terminé ? |
| Oublier la seconde frontière d'une DMZ | Que pourrait atteindre un composant exposé ? |
| Croire que des VLAN suffisent à séparer | Qui route entre eux, et avec quelles règles ? |
| Entendre « pas d'accès à Internet » comme « isolé » | Pas d'accès direct, ou aucun chemin ? |
| Croire qu'un tunnel chiffré protège des deux côtés | Que peut-on atteindre à sa sortie ? |
| Prendre un réseau partagé pour un réseau de confiance | Chaque entité filtre-t-elle chez elle ? |
| Confondre LDAP et authentification | LDAP interroge l'annuaire, d'autres mécanismes authentifient |
| Croire qu'un certificat chiffre | Il lie une identité à une clé, et le protocole chiffre |
| Croire que la base est la donnée | Elle n'en porte qu'une partie |
| Supposer qu'IPv4 avec traduction est universel | Vérifiez aussi IPv6 |
| Croire que deux réseaux sans fil annoncés sont deux segments | Où chacun aboutit-il ? |
| Oublier que le sans-fil contourne les murs du bâtiment | La clé donne-t-elle un accès interne ? |

## Juger une redondance ou une copie

| Piège | Comment le déjouer |
|---|---|
| Croire une redondance parce qu'elle est dessinée | Mêmes hôtes, stockage, site, alimentation ? Bascule testée ? |
| Oublier que la session peut annuler la redondance | Où vit la session ? |
| Confondre réplication et sauvegarde | La réplication copie aussi les suppressions |
| Confondre snapshot et sauvegarde | Vit-il sur le même stockage ? |
| Confondre tolérance du métier, objectif et délai réel | Ce sont trois chiffres différents |

## Suivre les flux

| Piège | Comment le déjouer |
|---|---|
| Ne pas voir les composants reliés à rien | Annuaire et résolution : tout s'y connecte |
| Chercher une panne parmi les seuls composants dessinés | Déroulez les douze étapes |
| Oublier le poste de l'utilisateur | Une grande part des flux et des incidents en part |
| Prendre une adresse dans un journal pour l'origine | Y a-t-il une traduction ou un proxy ? |
| Croire qu'un jeton autoporté ne peut pas être révoqué | À quel prix, et dans quel délai ? |
| Croire qu'une file asynchrone protège de tout | Elle déplace la panne vers une accumulation silencieuse |
| Oublier de rendre un consommateur idempotent | Un message peut arriver deux fois |

## Lire le cloud et les tiers

| Piège | Comment le déjouer |
|---|---|
| Oublier le prestataire | Il est au cœur de l'administration, même dessiné en marge |
| Croire que rien n'est possible sur un service en ligne | Agissez sur la configuration, les identités et les données |
| Lire un cluster par ses instances | Cherchez l'entrée, les services, l'état, le plan de contrôle |
| Oublier le stockage objet, faute de lien réseau | Qui possède la clé ? |

## Concevoir et critiquer

| Piège | Comment le déjouer |
|---|---|
| Placer un dispositif au périmètre en croyant tout couvrir | Que ne voit-il pas ? |
| Proposer dix améliorations | Une seule a ses chances |
| Transposer un chiffre d'exploitation tiré d'un corrigé | Ce sont des données de scénario |
