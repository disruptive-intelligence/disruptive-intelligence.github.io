---
title: Annexe L — Checklists
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

## L.1 — Devant un schéma inconnu

- [ ] Y a-t-il une légende ?
- [ ] De quand date-t-il ?
- [ ] Pour qui a-t-il été fait ?
- [ ] De quelle vue s'agit-il : physique, logique, flux ou service ?
- [ ] Que représente une boîte ici ?
- [ ] Que représente un trait ?

## L.2 — Avant de croire à une sauvegarde

- [ ] Est-ce une réplication, un snapshot ou une sauvegarde ?
- [ ] Sur quel stockage vit-elle ?
- [ ] Un compte d'exploitation compromis peut-il la supprimer ?
- [ ] Quand a-t-elle été restaurée pour de vrai ?

## L.3 — Avant de croire à une séparation sans fil

- [ ] Combien de réseaux sont annoncés ?
- [ ] Chacun aboutit-il dans un segment distinct ?
- [ ] Qu'est-ce qui filtre entre eux ?
- [ ] Contre quoi authentifie-t-on, et que se passe-t-il si ce service tombe ?

## L.4 — Avant de croire à un découplage asynchrone

- [ ] Que se passe-t-il si le consommateur est arrêté ?
- [ ] Qui supervise la taille de la file et l'âge du plus ancien message ?
- [ ] Le consommateur est-il idempotent ?
- [ ] Qui regarde la file d'échecs ?
- [ ] Les messages en attente sont-ils enregistrés sur disque ?

## L.5 — Avant de conclure à un point de rupture

- [ ] Est-ce un rôle ou une machine ?
- [ ] Combien d'exemplaires existent réellement ?
- [ ] Sont-ils sur des hôtes différents ?
- [ ] Partagent-ils le stockage, le site ou l'alimentation ?
- [ ] La bascule a-t-elle été testée, et quand ?
- [ ] Où vivent les sessions ?

## L.6 — Avant d'affirmer le rôle d'un composant

- [ ] Sur quels indices : port, position, connexions ?
- [ ] Le port peut-il être non standard ?
- [ ] Le composant cumule-t-il deux rôles ?
- [ ] Qu'est-ce qui confirmerait l'hypothèse ?
- [ ] Ai-je écrit « probablement » ?

## L.7 — Avant de critiquer

- [ ] Ai-je demandé la date et le motif ?
- [ ] Ai-je commencé par un point fort ?
- [ ] Ai-je une seule recommandation ?
- [ ] Ai-je chiffré son coût ?

## L.8 — Avant de concevoir

- [ ] Le service est-il formulé du côté du métier ?
- [ ] L'interruption tolérable est-elle chiffrée ?
- [ ] La perte de données tolérable est-elle chiffrée ?
- [ ] Combien d'exploitants sont disponibles ?
- [ ] Qu'accepte-t-on de perdre ?
- [ ] Ai-je envisagé de renoncer à une fonctionnalité ?

## L.9 — Avant de livrer une conception

- [ ] Le registre des compromis est-il écrit ?
- [ ] Contient-il des conditions de réexamen ?
- [ ] Ai-je listé ce qui reste à vérifier ?
- [ ] L'organisation, telle qu'elle est, saura-t-elle exploiter cette architecture ?

## L.10 — Avant de placer un dispositif

- [ ] Que voit-il depuis cet emplacement ?
- [ ] Que ne voit-il pas ?
- [ ] Quelle part des flux y passe ?
- [ ] Est-ce le point le plus riche disponible ?
- [ ] Que déclare-t-on non couvert ?
