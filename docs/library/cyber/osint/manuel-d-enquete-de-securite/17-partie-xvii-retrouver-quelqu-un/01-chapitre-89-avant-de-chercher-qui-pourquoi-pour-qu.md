---
title: 'Chapitre 89 — Avant de chercher : qui, pourquoi, pour qui'
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVII — Retrouver quelqu'un
  - index.md
---

## 89.1 Six situations

| Situation | La personne est-elle en danger ? | Peut-elle refuser d'être retrouvée ? | Qui cherche |
|---|---|---|---|
| Enfant disparu | Présumé, oui | Non | Police, gendarmerie, tout de suite |
| Adulte disparu, signes inquiétants | Oui | Elle peut refuser que l'on révèle où elle est | Police, gendarmerie |
| Adulte parti volontairement | Non | **Oui** | Personne d'officiel ; ses proches, avec respect |
| Débiteur, partie à un procès | Non | Non, pour l'acte de justice | Commissaire de justice |
| Personne en fuite | Souvent, pour autrui | Non | Police spécialisée |
| Proche perdu de vue, héritier, famille séparée | Non | Oui | Notaire, généalogiste, Croix-Rouge |

La troisième ligne surprend. Un adulte a le droit de partir sans laisser d'adresse. Même quand une enquête a été ouverte et a réussi, il reste libre de ne pas reprendre contact avec ses proches.[^t4-dispa] Le service dit alors à la famille : « Il est en vie. Il ne souhaite pas vous joindre. » C'est douloureux, et c'est la loi.

## 89.2 La règle du relais

Les professionnels qui cherchent des personnes pour une raison humaine appliquent une même règle, que l'on appellera ici le **relais**. Quand on trouve quelqu'un, on ne donne pas son adresse au demandeur. On contacte la personne retrouvée, on lui explique qui la cherche et pourquoi, puis on lui laisse le choix.

```mermaid
flowchart TB
    A["Quelqu'un demande<br/>à retrouver une personne"] --> B["On vérifie l'identité<br/>et le motif du demandeur"]
    B --> C["Recherche"]
    C --> D["On contacte la personne,<br/>seule et discrètement"]
    D -->|"elle accepte"| E["Mise en relation"]
    D -->|"elle refuse"| F["On dit seulement<br/>que le message est passé"]
    D -->|"elle a peur"| G["On protège<br/>et on ne révèle rien"]
```


Cette règle résout le problème le plus grave de tout ce tome. **Le demandeur peut mentir.** Un homme violent se présente en mari inquiet, un harceleur en ami d'enfance, un réseau criminel en notaire. Le relais rend le mensonge inutile, puisqu'il ne livre jamais l'adresse.

## 89.3 Reconnaître une demande dangereuse

Plusieurs signes doivent faire arrêter la recherche : le demandeur refuse que la personne soit prévenue ; il exige l'adresse plutôt qu'un contact ; son récit change ; il mentionne une plainte, une séparation ou un éloignement décidé par un juge ; il possède déjà beaucoup de détails sur les horaires et les trajets. On ne discute pas. On répond que l'on ne peut pas traiter la demande. Si une menace est exprimée, on prévient la police.

## 89.4 Exercice

**Mission.** Une femme demande à un généalogiste fictif de retrouver sa demi-sœur, dont elle a découvert l'existence à la mort de leur père. Elle souhaite « l'adresse, pour lui faire une surprise ». Rédigez la réponse.

**Corrigé.** « Je peux rechercher votre demi-sœur. Si je la retrouve, je lui transmettrai votre lettre et vos coordonnées. Elle sera libre de vous répondre. Je ne vous communiquerai pas son adresse sans son accord. Vous pouvez m'indiquer dans la lettre ce que vous souhaitez lui dire de votre père. » Le motif est sincère, et la réponse ne change pas pour autant. La demi-sœur ignore peut-être tout, et une surprise à sa porte serait une violence. S'il existe une succession, le notaire a sa propre obligation de la rechercher.

[^t4-dispa]: Service public et ministère de la Justice, [*Disparition d'un adulte*](https://www.justice.fr/fiche/disparition-adulte).
