---
title: Chapitre 18 — L'intelligence artificielle comme brique
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 18.1 Trois niveaux d'usage

L'intelligence artificielle est devenue l'un des moteurs de la croissance du cloud. On la consomme à trois niveaux. On peut appeler un **modèle déjà prêt** par une interface, en payant au volume de texte traité. On peut l'**adapter** avec ses propres données. On peut enfin louer des **cartes graphiques** pour entraîner ou faire tourner son propre modèle.

Le premier niveau couvre presque tous les besoins d'une organisation ordinaire.

## 18.2 Les questions à poser

Du point de vue de l'architecture, un modèle est un service externe comme un autre, avec des particularités :

- les données envoyées sont-elles conservées, et servent-elles à améliorer le modèle ?
- dans quelle région le traitement a-t-il *réellement* lieu, y compris en cas de débordement ?
- que se passe-t-il quand la version du modèle est retirée ?
- quelles limites de débit et de budget sont fixées ?
- l'assistant peut-il *agir*, et avec quels droits ?

La dernière question est la plus grave. Un assistant qui lit des documents et dispose d'un accès étendu peut être trompé par un texte malveillant placé dans l'un d'eux. On lui donne donc une identité propre, avec des droits étroits, comme à n'importe quelle machine. Le cours [IA et sécurité](../../../../cyber/ia/ia-et-securite/index.md) approfondit ce sujet.

## 18.3 Interroger ses propres documents

L'usage le plus demandé consiste à poser des questions à ses propres documents. L'assemblage porte un nom, **RAG**, et combine des briques déjà vues.

On découpe les documents en passages. Un modèle transforme chaque passage en une suite de nombres qui représente son sens, rangée dans une base vectorielle. Quand une question arrive, on cherche les passages proches, puis on les fournit au modèle avec la question. Il rédige une réponse à partir d'eux.

```mermaid
flowchart TB
  D["Documents"] --> I["Découpage et calcul du sens"]
  I --> V["Base vectorielle"]
  Q["Question d'un employé"] --> F["Recherche des passages<br/>qu'il a le droit de lire"]
  V --> F
  F --> M["Modèle de langage"]
  M --> R["Réponse avec ses sources"]
```


Le point délicat se trouve dans la troisième case. Si l'on copie tous les documents dans une base unique sans leurs droits, l'assistant révélera les salaires au premier curieux. *Les droits d'origine doivent suivre les documents*, et la recherche doit les appliquer. Le défaut est courant, et il ne vient pas du modèle.

## 18.4 Ce que l'on contrôle avant la mise en service

- Une réponse sans source doit se reconnaître, car le modèle peut inventer avec assurance.
- Les questions et les réponses sont journalisées, avec une durée de conservation annoncée.
- Une limite de dépense existe par utilisateur et par jour.
- Un document piégé, contenant une fausse instruction, a été testé.
- Une personne identifiée répond de la qualité, et non « l'informatique ».

## 18.5 Le coût caché

Un essai coûte quelques euros. Un service ouvert à mille personnes, avec de longs documents à chaque question, peut coûter davantage que toute l'application qui l'entoure. Le volume de texte *envoyé* pèse souvent plus que la réponse. On réduit donc le nombre de passages fournis, on réutilise les réponses fréquentes, et l'on choisit un petit modèle quand il suffit.
