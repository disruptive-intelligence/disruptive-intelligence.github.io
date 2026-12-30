---
title: Chapitre 1 — Pourquoi un système d'information ressemble à ça
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

## 1.1 Le schéma que vous ne comprenez pas encore

Voici le système d'information du groupe HELIOMED, tel qu'il est dessiné en décembre 2025. Le cours va l'éclairer morceau par morceau. Nous l'appellerons le schéma 1.1.

```mermaid
flowchart TB
  NET((Internet)) --> FA[Pare-feu]
  NET --> FB[Pare-feu]
  subgraph DMZ["ZONE DÉMILITARISÉE"]
    MI[Mandataire inverse] --> RC[Répartiteur de charge]
    RM[Relais de messagerie]
  end
  FA --> MI
  FB --> MI
  FA --> RM
  FB --> RM
  subgraph INT["RÉSEAU INTERNE"]
    W1[Web 1] --> APP[Applicatif]
    W2[Web 2] --> APP
    W3[Web 3] --> APP
    APP --> BD[(Base de données)]
    AN[Annuaire]
    FI[Fichiers]
    SA[Sauvegarde]
    PO[Postes]
  end
  RC --> W1
  RC --> W2
  RC --> W3
  subgraph IND["SITE INDUSTRIEL, Saint-Étienne"]
    SU[Supervision] --- AU[Automates]
  end
  INT --- IND
```


Ne cherchez pas à tout comprendre. Répondez seulement à cinq questions, et notez vos réponses :

1. Combien de zones distinguez-vous ?
2. Par où arrive un utilisateur venu d'Internet ?
3. Où sont les données ?
4. Qu'est-ce qui, sur ce schéma, peut tomber sans que le service s'arrête ?
5. **Qu'est-ce qui manque ?**

La cinquième question est la plus importante du cours, et vous ne pouvez pas encore y répondre. Au [chapitre 50](../09-partie-ix-concevoir/05-chapitre-50-ce-qu-un-schema-ne-dira-jamais.md), vous saurez qu'il manque au moins onze choses, dont la résolution de noms, la synchronisation d'horloge, les chemins d'administration et l'ensemble des services en ligne utilisés par les métiers.

Voici tout de même ce qu'un œil exercé remarque dès maintenant. Deux pare-feu sont dessinés côte à côte : c'est une redondance, l'un peut tomber. Il y a trois serveurs web, mais un seul serveur applicatif : la redondance s'arrête à mi-parcours, et c'est probablement un choix plutôt qu'un oubli. La base de données est unique, ce qui en fait le point de rupture le plus probable. Le site industriel n'a qu'un seul lien avec le reste.

L'annuaire, enfin, est dessiné sans aucun trait. À lire le schéma, personne ne s'y connecte. C'est faux, et pourtant c'est normal. Presque tout ce qui figure ici utilise l'annuaire, mais les schémas ne dessinent pas les flux de dépendance. Ce n'est pas une erreur du dessinateur, c'est une habitude du métier, et le [chapitre 30](../05-partie-v-les-flux/02-chapitre-30-suivre-une-authentification.md) lui sera consacré. Cette simple observation contient déjà l'essentiel du cours.

## 1.2 Ce que ce cours n'est pas

Quatre disciplines voisines sont souvent confondues avec celle-ci.

L'**architecture d'entreprise** est le métier des urbanistes : ils cartographient les activités, les applications et les données d'une organisation pour piloter sa transformation. Ce cours ne produit ni cartographie d'entreprise ni référentiel de ce type. Le **fonctionnement détaillé des composants** relève des formations produit et de la documentation des éditeurs ; nous n'en retenons que ce qui éclaire une décision. L'**administration des systèmes et des réseaux** est le travail de l'exploitation : vous ne trouverez ici aucune commande à taper. L'**ingénierie et le dimensionnement**, enfin, appartiennent aux architectes techniques, qui mesurent et calculent ; nous nous arrêtons au raisonnement.

Ce que ce cours enseigne, et qu'aucune de ces quatre disciplines ne fait à sa place, tient en une phrase : pourquoi les choses sont agencées ainsi, ce que chaque agencement résout, ce qu'il coûte, et comment raisonner sur un agencement nouveau.

Un exemple montre la différence. Un cours sur le fonctionnement d'un réseau décrirait le protocole de résolution de noms. Celui-ci explique pourquoi la résolution de noms est l'un des points de rupture les plus spectaculaires d'une architecture. Ce n'est pas le même objet, et ce n'est pas le même métier.

## 1.3 Les quatre questions du lecteur

Devant n'importe quel schéma, posez quatre questions, dans cet ordre.

```mermaid
flowchart TB
  Q1["1. Qu'est-ce qui circule ?<br/>flux métier, de dépendance, d'exploitation"] --> Q2["2. Par où ?<br/>zones, frontières, points de passage"]
  Q2 --> Q3["3. Qu'est-ce qui s'arrête si ?<br/>ruptures, redondances, dégradations"]
  Q3 --> Q4["4. Où peut-on agir ?<br/>observer, filtrer, authentifier, segmenter, journaliser"]
```


La première question oblige à distinguer les trois familles de flux, dont deux sont invisibles sur la plupart des schémas. La deuxième demande de reconstituer un chemin complet, y compris les étapes qui ne sont pas dessinées. La troisième cherche les points de rupture réels, qui ne sont pas toujours les composants qui font peur. Les Parties V et VI développent ces trois premières questions.

La quatrième est la porte de sortie du cours. Elle ne décrit plus le système, elle décrit ce que l'on peut en faire : où observer, où filtrer, où isoler. Elle est déterminée par des décisions prises avant vous, souvent des années plus tôt. Les chapitres 43 à 45 lui sont consacrés, et c'est elle qui relie l'architecture à la détection, à la gestion des vulnérabilités et à la réponse à incident.

### En pratique : le test des quatre questions

Prenez le schéma d'architecture de votre organisation, posez les quatre questions et comptez les réponses que vous obtenez sans appeler personne. Avec quatre réponses, vous lisez déjà une architecture. Avec deux ou trois, vous reconnaissez les composants, mais pas les flux. Avec zéro ou une, vous regardez un dessin.

La première question est celle qui échoue le plus souvent, y compris chez des professionnels expérimentés, parce que l'on enseigne rarement que trois choses différentes circulent.

## 1.4 Les six contraintes qui produisent toute architecture

Le principe fondateur du cours tient en une phrase :

> **Toute architecture est un compromis.**

Une architecture n'a pas simplement été conçue : elle a été négociée, entre six contraintes qui se contredisent.

La **disponibilité** demande que le service tienne malgré les pannes. Elle entre en conflit avec le coût, puisque chaque redondance double quelque chose. La **performance** demande que ce soit rapide. Elle se heurte à la sécurité, car chaque contrôle ajoute un délai. Le **coût** demande que ce soit finançable, et s'oppose donc à tout le reste. La **sécurité** demande que ce soit cloisonné, contrôlé et tracé, au détriment de la performance et de la simplicité d'exploitation. La **conformité** demande que ce soit démontrable et conforme aux règles, ce qui pèse sur le coût et les délais. L'**histoire**, enfin, demande que ce qui existe continue de fonctionner.

Cette sixième contrainte est celle que l'on oublie, et c'est souvent la plus puissante. Une architecture doit composer avec ce qui est déjà là : un progiciel qui exige une version ancienne, une base que l'on ne peut pas migrer, un site racheté avec son propre annuaire. Le [chapitre 4](04-chapitre-4-la-sedimentation.md) lui est entièrement consacré.

### Ce que la contradiction produit concrètement

Prenons un seul besoin : publier une application interne pour 200 salariés nomades. Selon la contrainte que l'on fait passer en premier, on obtient trois architectures différentes.

```mermaid
flowchart TB
  subgraph A["Arbitrage A : le coût d'abord"]
    A0((Internet)) --> A1[Pare-feu] --> A2[Serveur applicatif]
  end
  subgraph B["Arbitrage B : la disponibilité d'abord"]
    B0((Internet)) --> B1[Pare-feu x2] --> B2[Répartiteur x2] --> B3[Serveurs x3]
  end
  subgraph C["Arbitrage C : la sécurité d'abord"]
    C0((Internet)) --> C1[Pare-feu] --> C2[Mandataire inverse] --> C3[Authentification] --> C4[Serveur applicatif]
  end
```


L'arbitrage A est simple et peu cher. Une panne arrête le service, et le serveur est directement exposé. L'arbitrage B résiste aux pannes, mais il faut exploiter environ trois fois plus de composants. L'arbitrage C ne laisse aucun accès direct au serveur et contrôle l'identité avant tout ; il ajoute en échange un composant, un délai et une dépendance forte à l'authentification.

Aucun des trois n'est meilleur dans l'absolu. Ils répondent à trois priorités différentes, et chacun serait une erreur dans le contexte des deux autres. Regarder une architecture réelle et reconstituer l'arbitrage qui l'a produite : voilà ce que vous devez savoir faire à la fin du cours.

## 1.5 Les trois familles de flux

Reprenons le principe des trois flux sur un exemple. Un salarié ouvre une application interne depuis son poste.

Le **flux métier** suit le chemin que l'on dessine : du poste au mandataire, puis au serveur web, à l'applicatif et à la base de données. C'est la réponse à la question « qu'est-ce que le service transporte ? ».

Les **flux de dépendance** partent en parallèle, et on ne les dessine presque jamais. Le poste interroge la résolution de noms : sans elle, il ne trouve rien. Il s'adresse à l'annuaire : sans lui, pas d'accès. Il fait valider un certificat : sans cela, un avertissement ou un refus. Les serveurs, de leur côté, consultent un serveur de temps : si les horloges divergent, des authentifications sont rejetées.

Les **flux d'exploitation**, enfin, partent des serveurs vers la collecte de journaux, la supervision et la sauvegarde. Sans eux, l'application fonctionne, mais on ne sait plus ce qui s'y passe et l'on ne pourra peut-être pas la reconstruire.

```mermaid
flowchart TB
  P[Poste] ==> M[Mandataire] ==> W[Web] ==> A[Applicatif] ==> B[(Base)]
  P -.-> D[Résolution de noms]
  P -.-> AN[Annuaire]
  P -.-> C[Validation du certificat]
  A -.-> T[Serveur de temps]
  W --> J[Collecte de journaux]
  A --> S[Supervision]
  B --> SA[Sauvegarde]
```


*Trait épais : flux métier. Pointillés : flux de dépendance. Trait fin : flux d'exploitation.*

Trois observations sont à retenir. D'abord, les flux de dépendance ne figurent presque jamais sur le schéma, alors que leur rupture arrête le service. C'est l'explication la plus courante de la phrase « tout est vert, et pourtant ça ne marche pas ». Ensuite, les flux d'exploitation ne conditionnent pas le service immédiat : si la collecte de journaux tombe, l'application continue, et vous devenez aveugle, ce qui est grave d'une autre manière. Enfin, les trois familles empruntent des chemins différents, traversent des zones différentes et échouent pour des raisons différentes.

L'erreur à éviter est donc une erreur de catégorie. Ranger la sauvegarde ou la journalisation parmi les dépendances conduit à surdimensionner ce qui n'a pas besoin de l'être et à sous-estimer ce qui compte vraiment. Un test simple tranche : **si ce flux s'arrête, le service continue-t-il de rendre son objet ?** Si oui, c'est de l'exploitation.

## 1.6 Les trois architectures de référence

Les trois organisations présentées en ouverture reviendront tout au long du cours, pour une seule raison : montrer à partir de quelle contrainte un composant apparaît.

| | Atelier Martin | HELIOMED | Novaris |
|---|---|---|---|
| Effectif | 40 | 1 380 | 12 000 |
| Sites | 1 | 3 | 40, dans 6 pays |
| Informatique | 1 personne à mi-temps | 14 personnes | 180 personnes |
| Activité | Menuiserie industrielle | Dispositifs médicaux connectés | Distribution |

La tentation est grande de lire ce tableau comme une échelle : petite, moyenne, grande architecture. C'est précisément ce qu'il faut éviter. On ne dira pas « une organisation de 12 000 personnes a plusieurs forêts d'annuaire », mais « Novaris a plusieurs forêts parce qu'elle a absorbé des sociétés et n'a jamais fusionné leurs annuaires ». On ne dira pas « une petite entreprise n'a pas de zone démilitarisée », mais « Atelier Martin n'en a pas parce qu'elle ne publie aucun service : la contrainte n'existe pas ». On ne dira pas « à partir de mille salariés, il faut une infrastructure de clés interne », mais « HELIOMED en a une parce qu'elle doit émettre des certificats pour des équipements médicaux qu'aucune autorité publique ne signera ».

La question revient à chaque composant : **à partir de quelle contrainte devient-il nécessaire ?**

## 1.7 La doctrine

Le cours défend douze idées. Elles sont listées ici pour y revenir ; chacune sera démontrée en son temps.

1. **Toute architecture est un compromis.** Elle n'a pas seulement été conçue, elle a été négociée.
2. **Aucune architecture n'a été construite d'un bloc.** L'héritage du passé est l'état normal.
3. **Un composant s'explique par ce qui se passe s'il disparaît.**
4. **Le service compte, pas le serveur.**
5. **Suivre un flux vaut mieux que lire une boîte.**
6. **Le système d'information n'existe que pour traiter de la donnée.**
7. **Concevoir, c'est choisir ce que l'on accepte de perdre.**
8. **La taille ne justifie jamais une brique.** La contrainte, oui.
9. **Ajouter n'est jamais gratuit.** Il faut savoir énoncer la contrainte résolue et le coût introduit.
10. **Un schéma révèle une intention de redondance.** Seul un test établit une capacité de basculement.
11. **Un composant que l'on ne sait pas exploiter dégrade l'architecture** au lieu de l'améliorer.
12. **Une architecture dessinée n'est pas une architecture réelle.** Le chapitre 50 referme le cours sur ce point.

## 1.8 La phrase fondatrice

> **Apprendre à raisonner une architecture, c'est savoir reconstituer les arbitrages qui l'ont produite, et énoncer ceux que l'on propose.**

Cette phrase explique la construction du cours. Un chapitre entier est consacré à l'histoire avant tout composant. Chaque brique est présentée avec son coût. Et le parcours se termine sur ce qu'un schéma ne dira jamais. À l'arrivée, vous ne saurez pas tout concevoir. Vous saurez poser les bonnes questions, proposer une architecture justifiée et identifier ce qu'il reste à vérifier.

### Fil rouge — décembre 2025 : Amélie regarde un schéma

Le 15 décembre 2025, Claire Nadeau propose à Amélie une mission d'un an : établir l'inventaire du système d'information d'HELIOMED. Trois sources donnent trois nombres de serveurs différents, 96, 71 et 118, et personne ne sait lequel est vrai. Amélie accepte et demande le schéma d'architecture du groupe.

Elle reçoit le schéma 1.1. Il date de mars 2023, tient sur une page et porte la mention « version de travail ». Elle comprend qu'il existe des zones séparées, que les serveurs web sont en trois exemplaires, que le site industriel est à part et que la base de données se trouve en bas. Elle ne comprend pas pourquoi la zone du milieu s'appelle « démilitarisée », pourquoi l'applicatif est seul, ni à quoi sert le mandataire inverse, qu'elle prend pour un pare-feu. Elle se demande aussi ce qui se passe si la base tombe.

Elle pose cinq questions à Malik Ferhaoui, et ces questions structurent le cours :

1. « Le mandataire inverse, c'est un pare-feu ? » La réponse est au [chapitre 12](../02-partie-ii-les-composants-d-infrastructure/06-chapitre-12-le-mandataire-inverse.md).
2. « Pourquoi trois serveurs web et un seul applicatif ? » Chapitres 13 et 35.
3. « Si la base tombe, qu'est-ce qui s'arrête ? » Chapitre 35.
4. « Où sont les postes de travail ? Ils ne sont pas dessinés. » Chapitre 6.
5. « Et l'annuaire, personne ne s'y connecte ? » Chapitre 30.

La réponse de Malik à la cinquième question est celle qu'Amélie retiendra :

> « Tout le monde s'y connecte. On ne le dessine jamais, sinon le schéma serait illisible. »

Dans son carnet, elle écrit ce soir-là : *je ne pourrai pas inventorier ce système tant que je ne saurai pas ce que je regarde. Avant de compter, il faut comprendre.* Ses cinq questions deviendront, au fil des semaines, la liste de ce que le schéma ne dit pas.

## Synthèse mentale du chapitre 1

Toute architecture est un compromis, négocié entre six contraintes qui se contredisent : disponibilité, performance, coût, sécurité, conformité et histoire. La dernière est celle qu'on oublie, et souvent la plus puissante. Trois priorités différentes produisent trois architectures différentes pour un même besoin, et aucune n'est meilleure en soi.

Quatre questions structurent la lecture : qu'est-ce qui circule, par où, qu'est-ce qui s'arrête, où peut-on agir. La première échoue souvent parce qu'on ignore que trois choses circulent. Le flux métier est dessiné. Le flux de dépendance l'est rarement, et sa rupture arrête le service. Le flux d'exploitation l'est encore moins, et sa rupture rend aveugle sans rien arrêter. Enfin, la taille d'une organisation ne justifie jamais un composant, et ajouter n'est jamais gratuit.

**Questions de vérification**

1. Un même besoin peut produire trois architectures différentes. Qu'est-ce qui les distingue, et laquelle est la meilleure ?
2. La collecte de journaux s'interrompt. Le service s'arrête-t-il ? À quelle famille de flux appartient-elle, et pourquoi la distinction compte-t-elle ?
3. Sur un schéma, un annuaire est dessiné sans aucun trait. Est-ce une erreur ? Que cela vous apprend-il sur les schémas en général ?
