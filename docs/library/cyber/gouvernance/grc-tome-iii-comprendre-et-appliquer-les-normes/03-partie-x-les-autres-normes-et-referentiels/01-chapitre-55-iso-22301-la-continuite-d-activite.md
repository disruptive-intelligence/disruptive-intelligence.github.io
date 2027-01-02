---
title: 'Chapitre 55 — ISO 22301 : la continuité d''activité'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Un hôpital perd son logiciel d'imagerie pendant deux jours. Le prestataire présente un certificat ISO 27001 impeccable. « Et pour la continuité ? » Il répond que la sauvegarde est faite. Ce n'est pas la même question.

## 55.1 Ce que la norme ajoute

ISO 22301 définit les exigences d'un **système de management de la continuité d'activité**, ou SMCA. Elle a la même ossature qu'ISO 27001. Sa différence tient à l'objet : elle ne protège pas l'information, elle maintient les **produits et services** à un niveau acceptable pendant une perturbation, quelle qu'en soit la cause. Cyberattaque, grève, inondation, fournisseur en faillite, tout entre.

L'édition en vigueur est celle de 2019, complétée en 2024 par l'amendement sur le climat. Une révision est engagée : elle se trouvait au stade du projet de comité au printemps 2026, et aucune date de parution n'est fixée[^c55-rev]. Un projet lancé aujourd'hui se fonde donc sur 2019, sans crainte.

## 55.2 Le cœur de la norme, en cinq étapes

La clause 8 contient l'essentiel du travail.

**Le bilan d'impact sur l'activité.** On identifie les activités qui soutiennent les produits et services. On évalue l'effet de leur arrêt dans le temps. On en déduit le **délai maximal d'interruption admissible**, au-delà duquel les conséquences deviennent inacceptables, puis l'objectif de reprise, qui doit être plus court. Cette marge est souvent oubliée. Si la clinique ne tient pas plus de huit heures, viser huit heures revient à accepter l'échec.

**L'appréciation des risques de perturbation.** Qu'est-ce qui pourrait arrêter ces activités prioritaires ? On s'intéresse aux ressources : personnes, locaux, informatique, fournisseurs, énergie.

**Les stratégies et solutions.** Pour chaque activité prioritaire, on choisit comment tenir : travailler autrement, ailleurs, avec moins, avec d'autres. Une solution informatique n'est qu'une possibilité. Un carnet de bons papier en est une autre.

**Les plans.** Ils disent qui déclenche, qui fait quoi, avec quels moyens, comment communiquer, et comment revenir à la normale. Un bon plan s'ouvre à la page utile. S'il commence par trois pages d'historique des versions, il ne servira pas.

**Les exercices.** La norme demande un programme, pas un essai isolé. Sur plusieurs années, il doit éprouver l'ensemble des solutions.

## 55.3 Certifier, ou s'en inspirer ?

Le certificat intéresse les opérateurs dont les clients dépendent fortement : hébergeurs, télécoms, services financiers, logistique. Pour les autres, appliquer la méthode sans certifier suffit souvent. C'est le cas de Néoforma. Marine reprend le bilan d'impact et le programme d'exercices, et garde le budget d'audit pour la deuxième salle.

Trois textes poussent dans le même sens. NIS 2 inclut la continuité dans ses mesures, DORA l'impose aux acteurs financiers, et la loi sur les entités critiques vise explicitement la capacité à fournir un service essentiel. Un SMCA répond à une grande partie de leurs demandes, sans y répondre automatiquement.

## 55.4 Articuler avec ISO 27001

Deux mesures de l'annexe A font le lien : 5.29, sur la sécurité pendant la perturbation, et 5.30, sur la préparation informatique. Un seul bilan d'impact alimente les deux systèmes. Deux bilans séparés produisent deux listes d'activités critiques différentes, et une belle dispute le jour de la panne.

[^c55-rev]: ISO, [projet de révision d'ISO 22301](https://www.iso.org/standard/93606.html), stade « Committee Draft », consulté le 2 janvier 2027.
