---
title: Chapitre 18 — Construire des rôles qui vivent
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IV — Décider des droits
  - index.md
---

Peu de projets ont aussi mauvaise réputation que la modélisation des rôles. On y a vu des équipes de dix personnes travailler dix-huit mois et produire un classeur que l'organisation avait déjà rendu faux par une réorganisation.

## 18.1 Par le haut, par le bas

La démarche **descendante** part des métiers : que doit pouvoir faire un technicien de maintenance ? Elle donne des rôles propres et oublie ce que les gens font réellement.

La démarche **ascendante** part des droits existants et cherche des regroupements. Des outils d'analyse, aujourd'hui aidés par l'apprentissage automatique, proposent des paquets de droits fréquemment présents ensemble. Elle est réaliste et reproduit toutes les erreurs du passé. Si trente acheteurs ont conservé un droit inutile, il entrera dans le rôle « acheteur ».

On combine les deux. L'analyse fournit une proposition, le responsable métier la relit et **retire**. La consigne à lui donner n'est pas « ce rôle est-il correct ? », à laquelle tout le monde répond oui, mais « expliquez-moi pourquoi cette ligne est nécessaire ».

## 18.2 Viser juste, pas parfait

Une règle empirique évite l'enlisement : quelques rôles larges doivent couvrir **80 % des droits de 80 % des personnes**. Le reste passe par des demandes individuelles. Un rôle qui ne concerne qu'une personne n'est pas un rôle. Un rôle dont personne ne sait expliquer le contenu non plus.

On distingue utilement trois couches. Le **socle** est donné à tous : messagerie, intranet, congés. Le **rôle métier** découle de la fonction. L'**accès spécifique** se demande, se justifie et expire. Chaque rôle a un **propriétaire** côté métier, qui le relit une fois par an et répond de ce qu'il contient.

## 18.3 Nommer

Un nom comme `GRP_APP_FIN_RW_2` n'aide personne à décider. Celui qui approuve une demande lit une phrase, pas un code. « Finance – Modifier les coordonnées bancaires des fournisseurs » déclenche une réflexion. Rédiger ces descriptions est un travail ingrat, qui prend quelques semaines et améliore toutes les revues à venir. C'est probablement l'investissement le plus rentable de cette partie.

---
