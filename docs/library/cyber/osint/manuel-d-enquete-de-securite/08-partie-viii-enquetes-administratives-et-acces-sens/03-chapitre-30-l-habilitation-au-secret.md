---
title: Chapitre 30 — L'habilitation au secret
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie VIII — Enquêtes administratives et accès sensibles
  - index.md
---

L'accès aux informations classifiées obéit à un régime particulier, décrit par l'instruction générale interministérielle n° 1300, approuvée en 2021 et accessible au public. Le ministère de la Justice a publié en 2026 une circulaire qui l'explique pour ses propres agents, et dont on reprend ici les éléments généraux.[^justice]

## 30.1 Deux conditions

Il faut une **habilitation** et le **besoin d'en connaître**. L'habilitation dit que l'on peut faire confiance à une personne pour un niveau donné. Le besoin d'en connaître dit que cette information est nécessaire à sa mission, aujourd'hui. La première sans le second n'ouvre aucune porte. Un collègue habilité qui demande « par curiosité » doit s'entendre répondre non.

Depuis 2021, la France compte deux niveaux, **Secret** et **Très Secret**, ce dernier comportant des classifications spéciales. Le poste lui-même doit figurer dans une liste des emplois qui exigent l'habilitation.

## 30.2 Le parcours

La personne remplit une notice individuelle. Elle porte sur l'identité, le parcours, l'entourage, les séjours et les liens à l'étranger. Le service enquêteur rend ensuite un **avis**, et l'autorité d'habilitation **décide**.

```mermaid
flowchart TB
  A["Un poste exige<br/>l'habilitation"] --> B["Notice remplie<br/>par la personne"]
  B --> C["Enquête du service"]
  C --> D["Avis : sans objection,<br/>restrictif ou défavorable"]
  D --> E["Décision de<br/>l'autorité d'habilitation"]
  E --> F["Information, engagement,<br/>puis suivi dans le temps"]
```


L'avis est **sans objection** si aucune vulnérabilité à risque n'est apparue. Il est **restrictif** si des vulnérabilités existent mais peuvent être maîtrisées. Il est **défavorable** si aucune mesure ne suffirait. L'autorité n'est pas liée par l'avis. Elle peut habiliter avec des mises en garde ou des mesures particulières.

## 30.3 Les durées

La circulaire de 2026 donne ces repères : une enquête de trois mois en principe pour Secret et de six mois pour Très Secret ; une habilitation valable **sept ans** pour Secret et **cinq ans** pour Très Secret, à partir de la date de l'avis. Une procédure d'urgence, exceptionnelle, permet une décision provisoire de six mois. L'habilitation prend fin plus tôt si la personne quitte le poste qui la justifiait. Un nouvel employeur ne la reprend pas automatiquement.

## 30.4 Ce que l'on évalue

Le mot important est **vulnérabilité**. On ne cherche pas des gens parfaits. On cherche ce qu'un tiers malveillant pourrait exploiter : une dépendance, une dette cachée, une pression sur un proche, un secret honteux, une relation dissimulée. Une difficulté connue et assumée est moins dangereuse qu'une petite chose que l'on cache, puisque c'est le secret qui donne prise au chantage.

De là vient le conseil constant donné aux candidats : **répondre complètement et exactement**. Une omission découverte pose une question plus grave que l'information omise. Si l'on ne sait plus une date, on l'écrit. Si l'on hésite, on demande à l'officier de sécurité, et non à un forum.

## 30.5 Les entreprises aussi

Une entreprise qui doit exécuter un contrat classifié est elle-même examinée. On regarde ses dirigeants, son capital, ses liens étrangers, ses locaux et ses systèmes d'information. Posséder l'habilitation ne suffit pas : encore faut-il que le lieu et l'ordinateur soient **aptes** à recevoir les documents.

L'officier de sécurité tient la liste des personnes habilitées, organise la sensibilisation, contrôle les documents et signale les incidents. Une compromission, même involontaire, doit être déclarée sans délai. On ne cherche pas d'abord un responsable. On cherche ce qui a pu être vu, par qui, et comment en limiter les effets. Le code pénal punit la divulgation, y compris par imprudence, ce qui rend la déclaration difficile. Une bonne préparation consiste à avoir expliqué, bien avant, que **se taire aggrave toujours**.

[^justice]: Ministère de la Justice, [circulaire JUST2605601C](https://www.justice.gouv.fr/sites/default/files/2026-03/JUST2605601C.pdf), mars 2026, et ANSSI, [présentation de l'IGI 1300](https://cyber.gouv.fr/igi1300/).
