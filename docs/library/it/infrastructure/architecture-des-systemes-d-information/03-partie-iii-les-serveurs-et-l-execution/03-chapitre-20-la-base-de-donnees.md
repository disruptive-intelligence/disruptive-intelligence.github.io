---
title: Chapitre 20 — La base de données
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 20.1 À quoi ça sert

La base de données conserve les données de manière durable, cohérente et interrogeable, en gérant les accès simultanés.

Pourquoi un composant séparé ? Si deux personnes modifient la même donnée au même instant, il faut obtenir un résultat cohérent. C'est ce problème, la *concurrence*, qui justifie un composant spécialisé, davantage que le stockage lui-même.

## 20.2 Pourquoi elle est au fond, et pourquoi c'est un choix

```mermaid
flowchart TB
  W["Web x3<br/>exposé et remplaçable<br/>perte d'un exemplaire : aucune conséquence"] --> A["Applicatif<br/>perte : service arrêté, données intactes"]
  A --> B[("Base x1<br/>protégée et irremplaçable<br/>perte : données perdues")]
```


Plus on descend, moins il y a de composants et plus il y a de valeur. L'exposition diminue et les conséquences augmentent. Quatre raisons expliquent cette position. Ce qui est irremplaçable doit se trouver le plus loin possible de l'extérieur. Chaque couche traversée peut constituer un contrôle de plus. Redonder une base est difficile et coûteux, d'où un petit nombre d'exemplaires. Enfin, une base vit dix ou vingt ans, alors qu'une couche web se remplace tous les quelques ans.

Ce schéma décrit le modèle à trois niveaux, pas une propriété générale des systèmes d'information. Les architectures récentes le bousculent souvent : stockage joignable directement, sources multiples, données réparties. Le [chapitre 42](../07-partie-vii-les-architectures-modernes/04-chapitre-42-microservices-fonctions-et-services-en.md) en parlera.

## 20.3 Trois façons de tenir une base

```mermaid
flowchart TB
  subgraph A["A. Exemplaire unique"]
    A1[(Base)]
  end
  subgraph B["B. Réplication avec bascule"]
    B1[(Primaire)] == copie continue ==> B2[(Secondaire)]
  end
  subgraph C["C. Répartition sur plusieurs nœuds"]
    C1[(Nœud 1)] --- C2[(Nœud 2)] --- C3[(Nœud 3)]
    C1 --- C3
  end
```


L'**exemplaire unique** est simple. Une panne provoque un arrêt, suivi d'une restauration depuis la sauvegarde. Il convient quand l'interruption tolérable dépasse le délai de restauration *mesuré*, et non estimé.

La **réplication avec bascule** réduit l'interruption, à condition que la bascule fonctionne. Il y a deux exemplaires à exploiter, à corriger et à surveiller. La **répartition sur plusieurs nœuds** tolère la perte d'un nœud, au prix d'un système distribué complet à exploiter.

Le passage de A à B ne se justifie pas par la taille. Il se justifie en comparant l'interruption tolérable et le délai de restauration. Si restaurer prend deux heures et que quatre heures d'arrêt sont acceptables, l'exemplaire unique suffit, et coûte nettement moins cher.

La réplication cache un point délicat. Quand elle est **asynchrone**, les transactions sont copiées avec un léger retard ; en cas de bascule, les dernières peuvent être perdues. Quand elle est **synchrone**, on ne perd rien, mais chaque écriture attend la confirmation de l'autre copie, ce qui ralentit et devient difficile entre deux sites éloignés. C'est un compromis entre performance et perte de données tolérable, et il doit être écrit, comme le demandera le [§46.5](../09-partie-ix-concevoir/01-chapitre-46-les-quatre-questions-du-concepteur.md#465-4-quels-compromis-assume-t-on-et-les-a-t-on-ecrits).

## 20.4 Ce qu'il fait à la donnée

Dans ce modèle, la base porte l'état durable principal du service. Mais elle n'*est* pas la donnée : c'est un endroit où une partie de la donnée réside. Le [chapitre 32](../05-partie-v-les-flux/04-chapitre-32-suivre-une-donnee.md) montrera que la même information existe aussi dans des copies de réplication, des sauvegardes, des exports, des rapports, des environnements de test et des messageries. Confondre les deux conduit à sous-évaluer l'étendue d'une fuite.

## 20.5 S'il disparaît

Ce qui dépend de la base s'arrête. Et, contrairement aux couches du dessus, sa perte peut être définitive : un serveur web se réinstalle en une heure, une base perdue sans sauvegarde valide ne se reconstitue pas.

Quelques cas nuancent ce tableau. Si l'application dispose d'un cache, elle sert encore des données en lecture pendant un temps. Si les écritures sont mises en file, elles seront rejouées. Si l'application utilise plusieurs sources, seule une partie du service s'arrête. Et si la base est répliquée, l'interruption est courte, sous réserve que la bascule ait été testée.

### Scénario — la base répond, le service est lent, puis s'arrête

Le service ralentit pendant deux heures, puis s'arrête. On pense à un excès de charge. En réalité, le stockage sous-jacent est saturé : la base fonctionne, mais elle ne peut plus écrire. Le schéma aurait dû montrer qu'elle dépend d'un stockage partagé, souvent commun à d'autres machines. La leçon est de superviser l'espace disponible, et pas seulement l'état du service.

On voit ici une dépendance en cascade rarement dessinée : la base dépend du stockage, qui porte parfois aussi l'hôte de virtualisation sur lequel tourne la base.

## 20.6 Sur un schéma

Elle se trouve en bas dans la grande majorité des représentations, souvent en un seul exemplaire, parfois en deux avec une mention de réplication.

### Contrainte et coût

La base conserve des données cohérentes et durables et gère les accès simultanés. Elle est souvent le point de rupture principal et demande une administration spécialisée. La répliquer ajoute une complexité importante, un basculement à tester et une perte possible en mode asynchrone.

Une réplication non testée n'est pas une redondance, c'est une croyance. Elle figure au schéma, elle rassure, et personne ne sait si la bascule fonctionne.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On est en cluster » | Il y a plusieurs nœuds de base | Actif/passif ou actif/actif ? Stockage partagé ou non ? |
| « On a de la réplication » | Une copie existe | Synchrone ou asynchrone ? Combien de données peut-on perdre ? |
| « La bascule est automatique » | Un mécanisme existe | Quand a-t-elle été testée pour la dernière fois ? |
| « La base est saturée » | Un seuil est atteint | Espace disque, connexions ou mémoire ? |
