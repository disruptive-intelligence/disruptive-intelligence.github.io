---
title: Chapitre 34 — Analyser un réseau
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome II, Savoir et anticiper.md
note: Intelligence économique — Tome II, Savoir et anticiper
up:
- - Intelligence économique — Tome II, Savoir et anticiper
  - ../index.md
- - 'Partie V — Analyser : donner du sens'
  - index.md
---

L'organigramme dit qui commande. Le réseau dit qui l'on appelle. Dans une affaire d'intelligence économique, la seconde information est souvent la plus utile, et elle se construit à partir de faits modestes : deux personnes ont siégé au même conseil, deux sociétés partagent une adresse, trois brevets citent le même inventeur.

## 34.1 Des points et des traits

Un réseau se compose de **nœuds** (des personnes, des sociétés, des brevets, des lieux) et de **liens**. Toute la qualité de l'analyse tient à la définition des liens. Un trait qui signifie tantôt « détient », tantôt « a rencontré », tantôt « travaille dans la même ville » ne veut rien dire, et l'image qui en sort ment avec élégance.

On écrit donc une règle avant de commencer :

| Lien | Ce qui le prouve | Force |
|---|---|---|
| **Détient plus de 50 %** | Registre, comptes consolidés | Forte |
| **Dirige ou administre** | Statuts, annonces légales | Forte, à dater |
| **A cosigné un brevet** | Base de brevets | Moyenne, à dater |
| **Fournit** | Contrat public, communiqué | Moyenne |
| **A étudié au même endroit** | Profil public | Faible |
| **Apparaît sur la même photo** | Presse, réseau social | Très faible |

Chaque lien reçoit une **date** et une **source**. Un mandat terminé en 2018 se dessine en pointillé. Oublier de le faire fabrique des proximités qui n'existent plus.

## 34.2 Quatre façons d'être important

Un graphique impressionne plus qu'il n'informe si l'on ne sait pas y lire une position. Quatre notions suffisent.

Le **degré** compte les liens directs. C'est celui qui connaît le plus de monde. L'**intermédiarité** repère celui par qui il faut passer pour aller d'un groupe à un autre : il peut avoir peu de liens et être indispensable. La **proximité** mesure en combien d'étapes on atteint tous les autres : c'est celui qui apprend les nouvelles le premier. Le **vecteur propre**, malgré son nom savant, traduit une idée courante : on compte davantage quand on connaît des gens qui comptent.

L'intermédiaire est le plus intéressant pour nous. Un consultant, un avocat, un administrateur présent dans deux conseils relie des mondes qui s'ignorent. C'est une porte d'entrée pour convaincre, et un point de passage pour une fuite.

```mermaid
flowchart LR
    A1["Acheteur"] --- A2["Chef de<br/>projet"]
    A1 --- A3["Directeur<br/>technique"]
    A2 --- A3
    A3 --- P["Consultante<br/>2 liens seulement"]
    P --- B1["Commission<br/>de normes"]
    B1 --- B2["Laboratoire"]
    B1 --- B3["Ministère"]
    B2 --- B3
```


*La consultante a moins de contacts que l'acheteur. Retirez-la pourtant, et les deux groupes n'ont plus aucun lien.*

Le sociologue Mark Granovetter a montré dès 1973 la « force des liens faibles » : les proches savent les mêmes choses que nous, tandis que les connaissances lointaines apportent du nouveau. Pour un réseau de veille, la leçon est directe. Dix contacts dans dix milieux valent mieux que trente au même endroit.

## 34.3 La méthode

1. **Partir d'une question** : « par qui passe la décision ? », « ces deux sociétés ont-elles un point commun caché ? »
2. **Fixer le périmètre** : deux étapes autour de la cible, rarement plus. À trois, tout le monde est relié à tout le monde.
3. **Saisir dans un tableur**, à raison d'une ligne par lien : source du lien, cible, nature, date de début, date de fin, preuve.
4. **Visualiser.** Le logiciel libre Gephi lit ce tableau et calcule les indicateurs. Pour moins de trente nœuds, un dessin à la main est souvent plus clair.
5. **Douter.** Qui manque ? Les acteurs discrets laissent peu de traces et paraissent isolés, alors qu'ils sont seulement mal documentés.
6. **Réduire.** L'image destinée au décideur montre douze nœuds au plus, et une seule idée.

## 34.4 Trois pièges

**Le lien n'est pas l'influence.** Deux administrateurs qui siègent ensemble peuvent se détester. Le réseau indique une possibilité de contact, jamais son contenu.

**Le réseau montre ce qu'on a cherché.** Si l'on a surtout fouillé les sociétés françaises, les nœuds français paraîtront centraux. Il faut dire ce qui a été couvert, et ce qui ne l'a pas été.

**La culpabilité par association.** Être à deux étapes d'une personne sanctionnée ne signifie rien en soi. Une note qui le suggère sans le démontrer expose son auteur à une plainte en diffamation et, surtout, trompe son lecteur.

Ces précautions rejoignent celles de la cartographie capitalistique (28.3). Les recherches sur les personnes, leur cadre et leurs limites sont traitées dans le [Manuel d'enquête de sécurité](../../../osint/manuel-d-enquete-de-securite/index.md).

> **📋 BANYAN — Épisode 3 : qui décide chez STL ?**
>
> L'organigramme de STL désigne un directeur des achats. Inès relève les membres des comités d'évaluation des cinq derniers appels d'offres, publiés sur le portail des marchés, les participants à une commission indienne de normalisation et les auteurs d'articles techniques communs.
>
> Trois noms apparaissent partout. Le directeur des achats n'en fait pas partie. Le nœud le plus central est **une ingénieure du bureau des matériaux**, qui siège à la commission de normalisation et a cosigné deux articles avec un laboratoire de Pune, celui où Sahyadri Composites fait ses essais.
>
> Camille écrit dans la marge : *bon point d'entrée technique, à aborder ouvertement dans une réunion officielle, et jamais pendant la période d'évaluation.* Le réseau a montré où parler. La loi et le règlement de la consultation disent quand.
