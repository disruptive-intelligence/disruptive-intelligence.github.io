---
title: Chapitre 41 — Conteneurs et orchestration
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VII — Les architectures modernes
  - index.md
---

## 41.1 Ce qui change réellement

L'histoire se lit comme une série de déplacements. Un **serveur physique** portait un système et une application. Une **machine virtuelle** a permis de placer plusieurs systèmes sur une machine. Un **conteneur** isole plusieurs applications qui partagent le même noyau de système. Une **fonction** exécute du code à la demande, sans machine visible.

À chaque étape, quelque chose disparaît et réapparaît ailleurs. En virtualisant, on supprime la dépendance à un matériel précis, et on la déplace vers l'hyperviseur et le stockage partagé. Avec les conteneurs, on supprime un système par application, et on déplace ses dépendances dans l'image. Avec l'orchestration, on supprime le placement manuel, et on le confie à un plan de contrôle. Avec les fonctions, on supprime la notion de serveur, au profit de la plateforme.

> **Rien ne disparaît du système. Tout se déplace, et souvent vers un composant que le schéma ne montre pas.**

## 41.2 Pourquoi ces schémas sont illisibles

Un schéma de conteneurs représente souvent des dizaines d'objets éphémères, sans hiérarchie apparente et avec un vocabulaire propre. La cause est simple : on dessine des *instances*, alors que la *structure* est ce qui compte.

```mermaid
flowchart TB
  U((Utilisateurs)) --> I
  subgraph K["GRAPPE (cluster)"]
    I["ENTRÉE<br/>contrôleur d'entrée"] --> S1["SERVICE front<br/>n exemplaires"]
    S1 --> S2["SERVICE api<br/>n exemplaires"]
    P["PLAN DE CONTRÔLE<br/>orchestrateur"] -.-> S1
    P -.-> S2
  end
  S2 --> D[("ÉTAT<br/>base, hors de la grappe")]
```


Dans une grappe, on lit donc quatre choses. L'**entrée** : par où arrive une requête externe ? C'est le point le plus stable. Les **services** : quels rôles, en combien d'exemplaires ? Le nombre varie, le rôle non. L'**état** : où sont les données ? Souvent à l'extérieur. Le **plan de contrôle** : qui pilote ? Sa compromission donne toute la grappe.

La question des données est la plus importante en lecture. Les conteneurs sont conçus pour être jetables ; les données ne le sont pas. Un schéma qui montre une base à l'intérieur de la grappe est soit une simplification, soit une architecture à interroger.

## 41.3 Les quatre nouvelles dépendances

L'orchestration ajoute quatre dépendances. Le **plan de contrôle** décide où tourne quoi et relance ce qui échoue ; s'il tombe, ce qui tourne continue, mais on ne peut plus rien déployer ni réparer. Le **registre d'images** fournit les images au démarrage ; s'il tombe, un conteneur placé sur une machine qui n'a pas l'image ne démarre pas. La **découverte de service** traduit un nom de service en adresse ; si elle tombe, les services ne se trouvent plus. La **configuration distribuée** fournit paramètres et secrets ; si elle tombe, les instances relancées échouent.

La plupart de ces pannes n'arrêtent pas ce qui tourne : elles empêchent ce qui redémarre. C'est le mécanisme du coffre à secrets et de l'attribution d'adresses, une panne différée jusqu'au prochain événement. La découverte de service fait exception, car ses effets se font sentir très vite.

### Scénario — le cluster fonctionne, mais plus rien ne peut être réparé

Les applications répondent, mais un déploiement échoue et un conteneur arrêté ne repart pas. On soupçonne le déploiement. En réalité, le plan de contrôle ou le registre est indisponible. Le schéma aurait dû montrer que le plan de contrôle est un composant, avec sa propre disponibilité.

Ce cas est redoutable parce que la dégradation est lente. Chaque conteneur qui s'arrête ne revient pas. Le service fonctionne à 95 %, puis à 80 %, puis à 60 %, et aucune alerte ne se déclenche, puisqu'il répond toujours.

## 41.4 La découverte de service

Hors d'une grappe, une application demande à la résolution de noms l'adresse d'une base, et cette adresse change rarement. Dans une grappe, elle demande un *service*, dont les instances apparaissent et disparaissent sans cesse.

La découverte de service ne remplace pas la résolution de noms. C'est une *fonction*, qui donne un nom stable à un ensemble changeant, et elle s'appuie très souvent sur la résolution de noms elle-même. Ce qui change n'est pas le protocole, c'est ce que le nom désigne.

La conséquence en lecture est importante. Dans une grappe, l'adresse d'une instance n'a plus de signification durable. Une règle de pare-feu par adresse ne tient pas, un journal qui ne contient qu'une adresse n'identifie presque rien, un blocage par adresse est inopérant. Il faut raisonner par *identité de service*, et conserver dans les journaux le nom du service, de l'image et de l'instance.

### À reconnaître — le maillage de services

Un **maillage de services**, ou *service mesh*, est une couche insérée entre les services pour prendre en charge ce qu'ils devraient sinon gérer chacun : identité, chiffrement, règles d'appel, mesures, routage. Souvent, un petit mandataire est placé à côté de chaque service et intercepte ce qui entre et ce qui sort ; des variantes plus récentes le mutualisent par machine.

Il apporte une identité vérifiée à chaque appel, un chiffrement systématique, des règles centralisées sur qui peut appeler qui, et des mesures uniformes sans modifier le code. Il coûte de nombreux composants supplémentaires, un plan de contrôle de plus, un délai ajouté à chaque appel, une compétence rare et un diagnostic plus difficile.

**Tous les environnements de microservices n'en ont pas besoin.** Avec cinq services et une équipe, il apporte plus de complexité qu'il n'en résout. Avec quatre-vingts services et six équipes, il devient difficile de s'en passer. Ce qui le justifie, c'est le nombre d'interactions à gouverner, pas la modernité. Et quand on vous dit « le mesh chiffre tout », rappelez-vous que c'est vrai entre les services : demandez ce qu'il en est vers l'extérieur.

## 41.5 Trois architectures de cluster

La **grappe managée avec des applications sans état** est la plus simple : le fournisseur exploite le plan de contrôle, et les données sont dans une base managée. On accepte une forte dépendance. La **grappe autogérée** donne une maîtrise complète, mais il faut exploiter le plan de contrôle, les nœuds, le réseau, le stockage et le registre, ce qui demande plusieurs personnes. La **grappe avec des données à l'intérieur** réunit tout sur une seule plateforme. C'est le cas le plus difficile, parce que deux logiques s'opposent : les conteneurs sont jetables, les données non.

Ce troisième modèle n'est pas fautif, et les outils ont beaucoup progressé. Mais il demande le plus de compétence, et on l'adopte souvent sans le savoir, en installant une base dans la grappe « pour commencer ». Les cours [Docker](../../../conteneurs/docker/index.md), [Kubernetes](../../../conteneurs/kubernetes/index.md) et [Conteneurs — Docker & Kubernetes](../../../conteneurs/conteneurs-docker-kubernetes/index.md) entrent dans le détail.

### Contrainte et coût

L'orchestration déploie de façon reproductible, remplace une instance sans interruption, densifie le matériel et permet de raisonner par service. Elle demande d'exploiter un système distribué complet, ajoute quatre dépendances, crée des composants éphémères que les inventaires ne voient pas et fait perdre leur sens aux adresses.

### Trois tailles — les conteneurs

Atelier Martin n'a aucun conteneur, et aucune contrainte ne le justifierait. HELIOMED a une petite grappe à Nantes pour sa chaîne de construction logicielle, parce que les développeurs en avaient besoin, pas pour la production. Novaris a plusieurs grappes de production, parce que ses variations de charge saisonnières l'imposent.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est sur le cluster » | L'application tourne dans l'orchestrateur | Et les données, dedans ou dehors ? |
| « Ça scale automatiquement » | Le nombre d'instances varie | Et la base derrière ? |
| « On a trois nœuds » | Trois machines portent la grappe | Le plan de contrôle est-il sur ces mêmes nœuds ? |
| « Le pod a redémarré » | Une instance a été recréée | Ce qu'elle contenait localement est perdu |
| « C'est déclaratif » | On décrit l'état voulu, l'orchestrateur l'applique | Que se passe-t-il s'il ne peut plus l'appliquer ? |
