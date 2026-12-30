---
title: Chapitre 44 — Organiser les équipes
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VII — Décider et gouverner
  - index.md
---

## 44.1 L'équipe de plateforme

Le cloud fait disparaître quelques métiers et en modifie beaucoup. L'erreur fréquente consiste à laisser chaque projet se débrouiller, ou à l'inverse à créer une équipe centrale par laquelle tout doit passer.

Une voie intermédiaire fonctionne mieux. Une petite équipe de **plateforme** construit la zone d'atterrissage, les modèles, les garde-fous et la documentation. Les équipes d'application se servent elles-mêmes, dans ce cadre. La plateforme traite ses utilisateurs comme des clients : si son chemin est plus pénible que le contournement, ils contourneront.

## 44.2 Qui fait quoi

| Sujet | Équipe de plateforme | Équipe d'application | Sécurité | Finance et achats |
|---|---|---|---|---|
| Structure des comptes, garde-fous | **Fait** | Informée | Valide | Informée |
| Réseau central et liaisons | **Fait** | Consultée | Valide | — |
| Droits dans l'application | Conseille | **Fait** | Contrôle | — |
| Correctifs des images | Fournit la base | **Fait** | Mesure | — |
| Journaux et détection | Fournit | Consultée | **Fait** | — |
| Budget de l'application | Fournit les données | **Fait** | — | Suit |
| Choix d'un nouveau fournisseur | Avis | Demande | Avis | **Pilote** |

## 44.3 Les compétences

On forme avant de migrer. On garde aussi la connaissance de l'existant : pendant deux ou trois ans, les deux mondes cohabitent, et ce sont souvent les mêmes personnes qui les tiennent. Cette double charge est la cause discrète de beaucoup d'épuisements et de beaucoup de retards.

## 44.4 Une décision, une trace

Les choix d'architecture s'oublient. Deux ans plus tard, quelqu'un demande pourquoi l'on a choisi cette base, et personne ne sait répondre. On écrit donc une **fiche de décision** : le contexte, les options, le choix, les conséquences acceptées, la date et les noms. Une page suffit.

Cette fiche a une seconde utilité. Quand le contexte change, on peut rouvrir la discussion honnêtement : « nous avions choisi ce service parce que l'équipe était petite ; elle a triplé ». Sans trace, on débat des goûts de chacun.

## 44.5 La communauté

Une personne par équipe, intéressée plus que désignée, se réunit chaque mois avec la plateforme. On y montre un problème résolu, un modèle nouveau, un incident raconté sans accuser. Cette heure transmet davantage qu'un document de cent pages.

On y entend surtout ce qui ne va pas. « Votre modèle de base de données est très bien, mais il faut quatre jours pour l'obtenir. » Une plateforme qui écoute cette phrase progresse. Une plateforme qui se défend sera contournée.

## 44.6 Le rôle de celui qui n'est pas spécialiste

Vous pouvez être très utile sans savoir écrire une ligne de Terraform. Les réunions sur le cloud manquent rarement d'experts techniques. Elles manquent souvent de quelqu'un qui demande : à quoi cela sert-il, qui en sera responsable, que se passe-t-il en cas de panne, combien cela coûte-t-il, et qu'est-ce que l'on éteint ?

Ces questions ne trahissent pas une ignorance. Posées avec le vocabulaire de ce cours, elles font gagner des mois.
