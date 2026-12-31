---
title: Chapitre 19 — La séparation des tâches
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IV — Décider des droits
  - index.md
---

Certaines combinaisons de droits sont dangereuses même quand chaque droit, pris isolément, est légitime.

## 19.1 Le principe

Celui qui crée un fournisseur ne valide pas les paiements. Celui qui développe ne met pas en production sans relecture. Celui qui administre un système n'en efface pas les journaux. La **séparation des tâches** impose qu'une opération sensible demande au moins deux personnes, de sorte qu'une fraude exige une complicité et qu'une erreur ait une chance d'être vue.

On traduit ce principe par une liste de **combinaisons interdites**, établie avec le contrôle interne et la finance. Vingt règles bien choisies valent mieux que quatre cents règles livrées avec le progiciel et jamais lues.

## 19.2 Empêcher ou détecter

Un contrôle **préventif** bloque la demande au moment où elle créerait un conflit. Un contrôle **détectif** repère après coup. Le premier est préférable et suppose que les droits passent par un point unique. Le second reste indispensable, car des droits sont accordés directement dans les applications.

Dans une petite équipe, l'interdiction est parfois impossible : il n'y a que deux comptables. On met alors en place une **compensation** documentée, par exemple la relecture mensuelle, par la direction, de tous les paiements concernés. Un auditeur accepte une compensation réelle et écrite. Il n'accepte pas un silence.

## 19.3 Les conflits qui passent entre les applications

Les cas les plus dangereux ne se voient dans aucun système pris isolément. Une personne peut créer un fournisseur dans l'outil d'achat **et** valider un règlement dans la banque en ligne. Chaque application est irréprochable. Seule une vue transversale révèle le problème, et c'est l'un des apports réels d'un outil de gouvernance.

> **Fil rouge, épisode 4**
> Avec la directrice financière, Inès écrit dix-sept règles sur une page. Le croisement avec les droits réels fait apparaître 64 personnes en conflit. Pour 51 d'entre elles, un des deux droits n'avait jamais servi : il est retiré le jour même. Pour neuf, les tâches sont redistribuées. Les quatre dernières travaillent sur un petit site où l'on ne peut pas faire autrement ; leurs opérations sont relues chaque mois. Les 214 personnes capables de modifier des coordonnées bancaires ne sont plus que douze.

---
