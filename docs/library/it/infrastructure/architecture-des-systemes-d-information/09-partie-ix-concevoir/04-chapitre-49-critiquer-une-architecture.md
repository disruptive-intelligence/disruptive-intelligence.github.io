---
title: Chapitre 49 — Critiquer une architecture
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IX — Concevoir
  - index.md
---

C'est la compétence de fin de cours, et la plus délicate à exercer.

## 49.1 La grille en six points

1. **Le point fort** : ce qui est bien pensé, et pourquoi.
2. **Le point faible** : ce qui est fragile, et sous quelle condition.
3. **Le point de rupture** : ce qui n'a pas de doublure.
4. **La dépendance cachée** : ce dont tout dépend et qui n'est pas dessiné.
5. **Le risque principal** : le scénario qui associe le plus probable et le plus coûteux.
6. **L'amélioration** : celle qui offre le meilleur rapport entre l'effet et le coût. Une seule.

L'ordre compte, à commencer par le premier point. Une critique qui commence par les faiblesses ne sera pas entendue de ceux qui ont conçu l'architecture. Partir de ce qui est bien pensé n'est pas une politesse, c'est une condition d'efficacité.

## 49.2 Ce qui distingue une critique utile

| Critique inutile | Critique utile |
|---|---|
| « Il n'y a pas de zone démilitarisée » | « Aucun service n'est publié aujourd'hui. Si l'un devait l'être, la publication directe deviendrait un problème : c'est ce qu'il faut surveiller » |
| « L'applicatif n'est pas redondé » | « L'applicatif est unique. Est-ce un arbitrage documenté ? Quelle interruption a été jugée tolérable ? » |
| « Cette passerelle ne devrait pas exister » | « Cette passerelle date de 2018 et porte un export vers le contrôle de gestion. Le besoin existe-t-il encore, et peut-il passer autrement ? » |
| « C'est du legacy » | « Ce composant a quinze ans. Qu'est-ce qui en dépend, et l'éditeur le maintient-il encore ? » |

Les critiques utiles *posent une question* au lieu de rendre un verdict. Elles supposent que la personne en face avait une raison.

## 49.3 Les cinq erreurs du critique débutant

La première est de **juger sans demander l'histoire**, alors que chaque anomalie a une date. La deuxième est de **comparer à un idéal théorique**, auquel aucune architecture réelle ne ressemble. La troisième est de **traiter la taille comme une norme**. La quatrième est de **proposer dix améliorations** : aucune ne sera faite, alors qu'une seule aurait eu ses chances. La cinquième est d'**oublier le coût de sa propre proposition**.

La quatrième coûte le plus en crédibilité. Une liste de dix recommandations est reçue comme un jugement global. Une recommandation unique, chiffrée et justifiée, est reçue comme une contribution. Une exception existe : dans un audit commandé, vous devez tout rapporter. Mais hiérarchisez, et mettez en avant la première action.

## 49.4 Formuler une critique qui sera entendue

### En pratique — le format en cinq lignes

```text
CE QUI FONCTIONNE       un ou deux éléments précis
CE QUE J'AI OBSERVÉ     le constat, factuel, sans jugement
CE QUE JE N'AI PAS SU   ce qui manque pour conclure, souvent l'histoire
LE RISQUE               le scénario, sa probabilité, sa conséquence
CE QUE JE PROPOSE       une action, son coût, son effet attendu
```


La troisième ligne change la réception. « Je n'ai pas su pourquoi l'applicatif n'est pas redondé » ouvre une conversation. « L'applicatif n'est pas redondé » ferme la porte.

## 49.5 🔬 Mini-lab 13 — Critiquer trois architectures

L'objectif est d'appliquer la grille, puis de rédiger une critique en cinq lignes. Comptez quarante-cinq minutes. Critiquez celle d'Atelier Martin, celle du mini-lab 7 et celle du [§37.4](../06-partie-vi-lire-une-architecture/02-chapitre-37-dix-architectures.md#374-architecture-4-un-systeme-herite-mal-documente), avec `HERMES`.

**Corrigé — Atelier Martin**

*Point fort* : l'architecture est proportionnée, avec peu de composants, et une seule personne peut l'exploiter. *Point faible* : l'atelier et la bureautique communiquent sans filtrage. *Points de rupture* : le contrôleur d'annuaire unique et le pare-feu tout-en-un. *Dépendance cachée* : le prestataire local, avec un accès permanent et sans traçabilité. *Risque principal* : un poste compromis atteint les machines de production, avec un arrêt possible et peut-être une question de sûreté. *Amélioration* : filtrer entre l'atelier et la bureautique.

Voici la critique telle qu'on la formulerait :

> *Ce qui fonctionne : l'architecture est dimensionnée pour ce que l'organisation peut exploiter, ce qui est rare et précieux.*
>
> *Ce que j'ai observé : les deux machines à commande numérique sont joignables directement depuis les postes bureautiques.*
>
> *Ce que je n'ai pas su : si cette situation résulte d'un choix, ou si la question n'a jamais été posée.*
>
> *Le risque : un poste compromis atteint directement les machines. La production s'arrête et, selon les machines, la sûreté est en cause.*
>
> *Ce que je propose : filtrer entre l'atelier et la bureautique, avec une règle sur le boîtier existant et, si nécessaire, un commutateur. C'est peu coûteux, et c'est la seule action que je recommande cette année.*

Cette critique ne dit pas que l'annuaire n'est pas redondé. C'est pourtant vrai, mais ce n'est pas la priorité. La grille relève six éléments, et la critique n'en propose qu'un ; les autres ont servi à établir que celui-ci est bien le plus urgent.

**Corrigé — L'architecture du mini-lab 7**

*Point fort* : les flux entrants sont filtrés, et un composant dédié reçoit le trafic externe. *Point faible* : rien ne sépare ce composant de l'intérieur. *Points de rupture* : l'annuaire, la base et l'applicatif, tous uniques sur le schéma. *Dépendance cachée* : la résolution de noms. *Risque principal* : un poste parmi quatre cents atteint la supervision industrielle. *Amélioration* : séparer la supervision des postes. On posera la question de la seconde frontière dans la même conversation, sans en faire une deuxième recommandation.

**Corrigé — L'architecture avec `HERMES`**

*Point fort* : elle fonctionne depuis quinze ans et porte un processus réel. *Point faible* : personne ne sait dire ce que fait `HERMES`. *Point de rupture* : `HERMES` lui-même. *Dépendance cachée* : la connaissance d'une personne peut-être partie. *Risque principal* : une panne, ou une suppression bien intentionnée, interrompt un flux dont on ignore les destinataires. *Amélioration* : consacrer une journée à observer ses flux et à interroger les anciens, avant toute décision. Ici, la meilleure recommandation n'est pas technique.
