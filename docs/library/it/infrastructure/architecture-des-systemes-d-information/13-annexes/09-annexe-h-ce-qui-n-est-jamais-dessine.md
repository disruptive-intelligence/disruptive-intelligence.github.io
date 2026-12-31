---
title: Annexe H — Ce qui n'est jamais dessiné
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

Passez cette liste sur tout schéma, systématiquement.

- [ ] **Résolution de noms** : sa panne arrête presque tout, de façon différée.
- [ ] **Annuaire** : dessiné parfois, presque jamais relié.
- [ ] **Synchronisation d'horloge** : sa dérive provoque des refus d'authentification.
- [ ] **Chemins d'administration** : la voie la plus courte vers la compromission totale.
- [ ] **Postes de travail** : le point de départ d'une grande part des flux et des incidents.
- [ ] **Postes des prestataires** : hors inventaire, avec des droits d'administration.
- [ ] **Sauvegardes et leur chemin** : le serveur est parfois dessiné, rarement son trajet.
- [ ] **Services en ligne** : ils ne sont pas chez vous, donc absents.
- [ ] **Liens avec les partenaires** : anciens et oubliés.
- [ ] **Certificats et leur autorité** : invisibles tant qu'ils fonctionnent.
- [ ] **Environnements de recette** : souvent des données de production, moins protégées.
- [ ] **Collecte de journaux** : un flux d'exploitation, rarement représenté.
- [ ] **Versions** : sans elles, on ne peut pas raisonner sur l'obsolescence.
- [ ] **Le temps** : un schéma est un instantané, sans histoire ni migration en cours.

Essayez de tous les dessiner sur votre schéma : la page devient vite illisible. C'est pour cela qu'ils n'y sont pas, et c'est pour cela qu'il faut savoir qu'ils existent.
