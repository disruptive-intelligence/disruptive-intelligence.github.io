---
title: Cas A — Le schéma qu'on vous donne le premier jour
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - index.md
---

Comptez deux heures. Vous devez produire une lecture en sept passes, la liste de ce qui est invisible et trois questions.

## A.1 La situation

Vous arrivez comme référent sécurité dans une organisation de services de 700 personnes, répartie sur trois sites. On vous remet un schéma daté de *mars 2021* et un accès en lecture à l'outil d'inventaire.

```mermaid
flowchart TB
  I((Internet)) --> FE["FW-EXT"]
  FE --> W["WEB-PUB"]
  FE --> M["MAIL-RELAY"]
  FE --> V["VPN-GW"]
  W --> FI["FW-INT"]
  M --> FI
  V --> FI
  FI --> A["APP-01"]
  FI --> D[("DB-01")]
  FI --> F["FILE-01"]
  FI --> C["DC-01"]
  FI --> S["SAUV-01"]
  FI --> P["Segment des postes"]
```


Voici ce que l'on vous dit par ailleurs :

- l'inventaire compte 214 machines, le schéma montre 8 serveurs et 2 pare-feu ;
- le site de Bordeaux a été ouvert en 2023 ;
- la messagerie est passée vers un service en ligne en 2024 ;
- `MAIL-RELAY` existe toujours dans l'inventaire ;
- l'auteur du schéma a quitté l'organisation en 2022.

## A.2 Les questions

1. Appliquez les sept passes. Que produisez-vous ?
2. Combien de zones comptez-vous, et lesquelles sont réellement matérialisées ?
3. Que manque-t-il, et pourquoi ?
4. Qu'est-ce qui a probablement changé depuis mars 2021 ?
5. Quelles trois questions posez-vous, et à qui ?
6. Quatre anomalies sont glissées dans le dossier. Lesquelles ?

## A.3 Corrigé — les sept passes

**Les zones.** Trois apparaissent : l'extérieur, une zone entre les deux pare-feu, l'intérieur. La seconde frontière existe, c'est `FW-INT`, et c'est bon signe. En revanche, rien ne matérialise de frontière *à l'intérieur* de la zone interne : `DC-01`, `DB-01` et les postes semblent joignables entre eux.

**L'entrée.** Trois entrées sont dessinées : le web, la messagerie et l'accès distant. Une quatrième manque, l'administration. Une cinquième se devine : les postes, réduits à une seule boîte.

**Les données.** `DB-01`, `FILE-01` et `SAUV-01` sont là. Les copies manquent : répliques, recette, exports, et, depuis 2024, les messages hébergés par un fournisseur.

**L'identité.** `DC-01` est dessiné comme un serveur parmi d'autres, sans que rien ne montre que tout en dépend. Et la migration de 2024 pose une question nouvelle : la messagerie en ligne utilise-t-elle les identités de `DC-01`, ou possède-t-elle les siennes ?

**Les flux.** Une requête externe suit les étapes du [chapitre 29](05-partie-v-les-flux/01-chapitre-29-suivre-une-requete.md). Aucun des flux de dépendance ni d'exploitation n'est représenté.

**Les ruptures.** `FW-EXT` et `FW-INT` en sont, sauf redondance non dessinée. `APP-01` et `DB-01` sont uniques, comme `VPN-GW` pour les nomades. `DC-01` est unique, et l'on ne voit pas que tout s'y connecte. S'y ajoutent la résolution de noms, sans doute portée par `DC-01`, et les certificats, à une date connue d'avance.

**L'invisible.** Aux éléments de l'annexe H s'ajoutent quatre absents propres à ce dossier : le site de Bordeaux, le service de messagerie en ligne, les quelque deux cents machines que l'inventaire connaît et que le schéma ignore, et les prestataires.

## A.4 Corrigé — les quatre anomalies insérées

*`MAIL-RELAY` existe encore après la migration.* C'est un composant construit, dessiné et devenu inutile, probablement toujours joignable depuis Internet. *Le site de Bordeaux est absent* : le schéma date de 2021 et le site de 2023. Ce n'est pas une erreur, c'est une péremption. *Une dizaine de machines sont dessinées, contre 214 inventoriées* : un schéma logique montre des rôles et non des machines, mais personne n'a documenté l'écart. *`DC-01` est unique, et rien ne signale son importance* : c'est un point de rupture majeur doublé d'une dépendance invisible.

La première anomalie est la plus discrète, et ses conséquences sont les plus larges. Un relais inutile reste exposé, plus personne ne le surveille, et on le corrige au mieux par habitude. C'est le cas d'école du retrait inachevé.

## A.5 Corrigé — les trois questions

Le choix du destinataire compte autant que celui de la question.

1. **À l'exploitation** : « `MAIL-RELAY` est-il encore utilisé, et est-il joignable depuis Internet ? » Retirer un composant exposé et sans usage offre le meilleur rapport entre le risque évité et l'effort.
2. **À l'exploitation** : « Comment administre-t-on ces machines, et depuis quel poste ? » Le chemin le plus court vers la compromission totale n'est pas dessiné.
3. **Au responsable de la messagerie** : « Depuis 2024, les identités de la messagerie viennent-elles de `DC-01` ? » La synchronisation des identités est un point de fragilité récurrent.

Certaines questions attendront. « Pourquoi un seul serveur applicatif ? » sonne comme un reproche, et viendra quand vous connaîtrez l'histoire. « Pourquoi le schéma n'est-il pas à jour ? » n'apporte rien, puisqu'ils le sont rarement. « Où est la documentation ? » mérite d'être posée, mais sans en attendre beaucoup.

## A.6 Le barème

| Critère | Points |
|---|---|
| Relever `MAIL-RELAY` comme composant inutile et exposé | **20** |
| Relever l'absence de chemin d'administration | **20** |
| Dater le schéma et identifier les deux événements postérieurs | 15 |
| Identifier `DC-01` comme point de rupture | 15 |
| Comprendre l'écart de machines comme un choix de vue, pas comme une faute | 10 |
| Poser la question des identités de la messagerie | 10 |
| Formuler trois questions, et pas dix | 10 |

Une faute élimine : commencer par critiquer l'architecture avant d'en avoir demandé l'histoire.
