---
title: Chapitre 8 — Le switch (commutateur)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 8.1 À quoi ça sert

Le switch, ou *commutateur*, relie des machines à l'intérieur d'un même segment et achemine leurs échanges de l'une à l'autre, sans les envoyer à toutes.

Avant lui, les machines partageaient un même support. Chacune voyait passer tout le trafic, et deux machines qui émettaient en même temps se gênaient. Le switch règle les deux problèmes : il apprend quelle machine se trouve derrière quelle prise, et n'envoie qu'à la bonne.

![Baie de brassage : des panneaux de prises et des switchs reliés par de nombreux câbles](../../../../assets/architecture-des-systemes-d-information-baie-brassage.webp)

*Une baie de brassage : les câbles relient les prises des bureaux aux ports des switchs. Image : Dsimic, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:19-inch_rackmount_Ethernet_switches_and_patch_panels.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Pour raisonner, retenez ceci : **un switch crée un espace où les machines se joignent directement ; il ne crée pas, par lui-même, de frontière de filtrage.**

## 8.2 Comment il fonctionne, juste assez pour raisonner

Une trame arrive sur la prise 3. Le switch note que la machine émettrice se trouve derrière cette prise. Il regarde ensuite la destination. S'il sait où elle est, il envoie la trame sur cette seule prise. S'il ne le sait pas, il l'envoie sur toutes les prises, et la réponse lui apprendra où se trouve la destination.

Trois conséquences en découlent. Comme il *apprend* les emplacements, une machine déplacée est retrouvée automatiquement. Comme il *diffuse* ce qu'il ne connaît pas, un segment très large produit du trafic inutile partout. Et comme il *ne filtre pas*, deux machines du même segment peuvent se joindre, sauf mécanisme dédié que présentera le [§24.1](../04-partie-iv-les-reseaux-et-les-zones/01-chapitre-24-le-lan-reseau-local-et-la-segmentation.md#241-le-segment-unite-de-base).

## 8.3 Les segments logiques

Un mécanisme change tout, et peu de schémas le montrent : un même switch physique peut porter plusieurs segments logiques indépendants, appelés **VLAN**. Deux machines branchées côte à côte dans la même baie peuvent être aussi séparées que si elles se trouvaient dans deux bâtiments.

```text
UN SEUL SWITCH PHYSIQUE

   prises 1 à 8     segment « postes »       ┐
   prises 9 à 16    segment « serveurs »     ├─ trois segments,
   prises 17 à 24   segment « supervision »  ┘  aucun ne voit les autres

   Pour qu'ils communiquent, il faut un routeur.
```


Reste à transporter ces segments d'un switch à l'autre. On ne tire pas un câble par VLAN : un seul lien, appelé **trunk**, les porte tous, et chaque trame y reçoit une étiquette qui indique son VLAN (norme 802.1Q). Une prise ordinaire, dite *d'accès*, n'appartient qu'à un seul VLAN. Si un étage entier a du réseau « sauf la téléphonie », l'une des premières causes à vérifier est un VLAN oublié sur le trunk.

En lecture, un schéma physique qui montre un seul switch peut donc décrire une architecture logiquement segmentée. À l'inverse, deux switchs dessinés séparément peuvent porter le même segment. Ne comptez pas les équipements : demandez combien il y a de segments.

## 8.4 Trois architectures, trois usages

![Trois montages : un switch unique, des switchs d'étage en cascade, un cœur doublé](../../../../assets/architecture-des-systemes-d-information-ch08-trois-usages-du-switch.svg){ width="717" }

*Switch unique, cascade, cœur doublé.*

Le switch **unique** est simple, mais sa panne arrête tout le site ; il convient quand on peut supporter une interruption assez longue. La **cascade** limite les dégâts : une panne d'étage n'affecte qu'un étage. En revanche, la panne du cœur affecte tout, et c'est lui le point de rupture. Le **cœur redondé** absorbe la panne d'un des deux équipements, au prix de deux configurations à tenir cohérentes. Le principe de preuve impose alors une question : les deux cœurs sont-ils sur la même alimentation ?

Ce qui fait passer de A à C n'est pas le nombre de machines. C'est la durée d'interruption tolérable, comparée au délai de remplacement d'un équipement. Si le remplacement prend quatre heures et qu'une journée d'arrêt est acceptable, un seul switch suffit.

## 8.5 Ce qu'il fait à la donnée

Il la transporte. Il lit les informations d'adressage de niveau liaison, sans avoir besoin d'interpréter le contenu. Comme il voit passer ce qui traverse le segment, il constitue un point d'observation possible : beaucoup de switchs savent recopier le trafic d'une prise vers une sonde. Le [chapitre 43](../08-partie-viii-la-vue-cybersecurite/01-chapitre-43-ou-peut-on-agir.md) y reviendra.

## 8.6 S'il disparaît

Tout ce qui y est raccordé tombe immédiatement, et l'utilisateur comprend : il n'y a plus de réseau ici. C'est une panne localisée et totale. Un segment entier disparaît, et le reste du système ne s'en aperçoit pas, sauf s'il en dépendait.

### Scénario — le switch de l'étage tombe

Quarante personnes n'ont plus de réseau, mais le reste du site fonctionne. On pense d'abord à une panne générale. En réalité, elle touche ces quarante postes *et tout service hébergé sur ce segment*, par exemple un petit serveur installé un jour sous un bureau. Le schéma aurait dû montrer quels serveurs se trouvent là. La leçon de conception est simple : ne pas mélanger postes et serveurs sur un même segment.

### Scénario — un câble de trop

Un vendredi, tout le site ralentit, puis plus rien ne répond, serveurs compris. On pense à une attaque. En réalité, quelqu'un a trouvé un câble qui pendait dans une salle de réunion et l'a rebranché dans la prise murale voisine : les deux extrémités arrivent sur le même réseau. Les messages de diffusion tournent en rond et se multiplient jusqu'à saturer tous les équipements. C'est une **boucle**.

Les switchs savent s'en protéger, grâce à un protocole nommé *spanning tree* qui désactive les liens en trop. Encore faut-il qu'il soit actif partout, y compris sur le petit switch acheté dans l'urgence et posé sous une table. En lecture, tout lien redondant entre switchs appelle donc une question : *qu'est-ce qui empêche la boucle ?*

## 8.7 Sur un schéma

Le switch est souvent absent. Quand il figure, c'est sur une vue physique. Sur une vue logique, il est implicite : deux machines dessinées dans la même zone sont supposées reliées.

L'absence de switch ne signifie donc pas qu'il n'y en a pas, mais que la vue ne s'y intéresse pas. Reste la vraie question : *qui peut joindre qui à l'intérieur d'une zone ?* Sans information contraire, supposez que tout le monde peut joindre tout le monde.

### Contrainte et coût

Le switch relie efficacement des machines proches et permet de segmenter sans recâbler. En contrepartie, c'est un équipement à alimenter, à corriger et à surveiller, avec une configuration de segments à maintenir, souvent mal documentée. Redonder le cœur ajoute un mécanisme de bascule qu'il faut tester.

### Trois tailles — les switchs

Atelier Martin en a deux, dont un pour l'atelier. HELIOMED en a une trentaine, dont deux forment un cœur redondé. Novaris en compte plusieurs centaines. Ce qui fait passer de deux à trente n'est pas le nombre de salariés, c'est le nombre de bâtiments à desservir et de segments à isoler.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est sur le même switch » | Les machines sont sur le même segment | Même équipement ne veut pas dire même segment. Combien de segments logiques ? |
| « On a mis un VLAN » | Un segment logique a été créé | Entre les segments, le trafic est-il filtré ou seulement routé ? |
| « Le cœur de réseau » | Le switch central | Est-il redondé ? Les deux exemplaires partagent-ils une alimentation ? |
