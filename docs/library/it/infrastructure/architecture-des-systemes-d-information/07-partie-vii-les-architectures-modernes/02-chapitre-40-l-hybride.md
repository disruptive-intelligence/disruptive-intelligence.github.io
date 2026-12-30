---
title: Chapitre 40 — L'hybride
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VII — Les architectures modernes
  - index.md
---

## 40.1 Ce qu'est une architecture hybride

Une architecture hybride a une partie sur site et une partie chez un fournisseur, avec des flux entre les deux. C'est la situation d'un très grand nombre d'organisations, et rarement le résultat d'une décision unique. Une application est passée en ligne, puis une autre, puis la messagerie, et personne n'a dessiné l'ensemble.

## 40.2 Les trois liens, et leurs fragilités

```mermaid
flowchart LR
  subgraph S["SUR SITE"]
    S1[Réseau]
    S2[Annuaire]
    S3[(Données)]
  end
  subgraph C["CLOUD"]
    C1[Réseau]
    C2[Fournisseur d'identité]
    C3[(Copies)]
  end
  S1 -- "1. lien réseau" --> C1
  S2 -- "2. synchronisation des identités" --> C2
  S3 -- "3. flux de données" --> C3
```


Le lien **réseau** est souvent unique, parfois un simple accès à Internet ; sa perte coupe les échanges entre les deux mondes. Le lien d'**identités** est un flux de dépendance critique, dont la panne peut bloquer les authentifications ou laisser ouverts des accès qui devraient être fermés. Le lien de **données** rassemble réplications, sauvegardes croisées et exports ; c'est le plus difficile à cartographier.

## 40.3 Le lien d'identités, en détail

C'est un composant fragile, et trop rarement supervisé. Un logiciel de synchronisation s'exécute quelque part, souvent sur une seule machine. Il recopie l'annuaire interne vers le fournisseur d'identité, auquel les services en ligne font confiance.

Il s'arrête pour des raisons banales. Le service a été stoppé. Son certificat ou son secret a expiré. La machine qui l'héberge a été déplacée ou supprimée. Dans ces trois cas, les créations et les suppressions de comptes ne remontent plus, et cela peut rester invisible pendant des jours. Si l'authentification elle-même est renvoyée vers l'annuaire interne, une coupure du lien réseau la bloque immédiatement.

Le cas silencieux est le plus grave. Un salarié qui quitte l'organisation est désactivé dans l'annuaire interne, *et reste actif côté cloud*. Personne ne s'en aperçoit avant un audit, ou pire.

Ce composant est aussi une cible de choix, puisqu'il dispose de droits élevés des deux côtés. Il doit être protégé comme un contrôleur d'annuaire. Et il vaut mieux créer les comptes d'administration du cloud *dans* le cloud, sans les synchroniser, pour qu'une compromission sur site n'emporte pas les deux mondes.

### Scénario — tout fonctionne, personne ne peut se connecter

L'annuaire interne répond, les services en ligne aussi, et pourtant les nouveaux mots de passe ne fonctionnent pas. On croit que les utilisateurs se trompent. En réalité, la synchronisation est arrêtée depuis trois jours. Un signe ne trompe guère : les anciens mots de passe fonctionnent, les nouveaux non. Il faut superviser la *fraîcheur* de la synchronisation, et pas seulement l'état du service.

## 40.4 La question à poser à toute architecture hybride

> **Que peut-on faire si le lien tombe ?**

Si plus rien ne fonctionne des deux côtés, la dépendance est mutuelle : c'est le pire cas. Si le local fonctionne et pas le cloud, c'est le cas auquel on pense. Si le cloud fonctionne et pas le local, la situation surprend davantage : les nomades travaillent, le siège est bloqué. Si les deux fonctionnent séparément, l'architecture est solide, et elle a coûté cher. Comme pour les sites distants, la réponse est rarement connue, faute d'avoir essayé.

## 40.5 Trois architectures hybrides

Dans l'**extension simple**, l'essentiel reste sur site et quelques services sont en ligne. Si le lien tombe, le site continue. Dans la **bascule progressive**, les deux côtés portent du métier et les flux vont dans les deux sens. Si le lien tombe, les deux sont dégradés. Dans le **cloud principal avec un reste sur site**, le cloud est autonome et seul le reste, souvent l'industriel et les anciennes applications, dépend du lien.

Le deuxième modèle est le plus fragile. C'est un état de transition qui dure des années, combine les contraintes des deux mondes et n'a souvent été choisi par personne.

### Contrainte et coût

L'hybride permet d'adopter des services en ligne sans tout déplacer, de conserver les identités internes et de garder des données sur site. Il impose les contraintes des deux mondes, un composant de synchronisation critique et peu visible, et des flux de données difficiles à cartographier.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On est en hybride » | Une partie est en ligne | Quel modèle ? Que se passe-t-il si le lien tombe ? |
| « Les identités sont synchronisées » | Un composant recopie l'annuaire | Où s'exécute-t-il ? Avec quelle fraîcheur ? |
| « On a une interco » | Un lien privé existe | Est-il redondé ? L'identité y passe-t-elle ? |
| « Ça marche depuis chez moi » | Le nomade accède au cloud directement | Il ne teste pas le lien du siège |
