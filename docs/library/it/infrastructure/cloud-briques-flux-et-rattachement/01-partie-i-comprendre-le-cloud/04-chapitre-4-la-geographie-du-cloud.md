---
title: Chapitre 4 — La géographie du cloud
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 4.1 Régions et zones

Un grand fournisseur découpe le monde en **régions**. Une région est un ensemble de centres de données situés dans une même zone géographique, comme Paris, Francfort ou Dublin. On choisit la région où l'on crée ses ressources, et l'essentiel y reste, sauf si l'on demande une copie ailleurs.

Une région se compose le plus souvent de plusieurs **zones de disponibilité**. Chaque zone comprend un ou plusieurs bâtiments, avec sa propre alimentation, son refroidissement et son réseau. Les zones d'une même région sont assez éloignées pour ne pas subir le même incendie, et assez proches pour échanger en une ou deux millisecondes.

```mermaid
flowchart TB
  subgraph R["Région, par exemple Paris"]
    subgraph Z1["Zone A"]
      B1["Bâtiments, énergie, réseau"]
    end
    subgraph Z2["Zone B"]
      B2["Bâtiments, énergie, réseau"]
    end
    subgraph Z3["Zone C"]
      B3["Bâtiments, énergie, réseau"]
    end
    Z1 <-->|1 à 2 ms| Z2
    Z2 <-->|1 à 2 ms| Z3
  end
  R <-->|dizaines de ms| S["Autre région"]
  R --> P["Points de présence<br/>au plus près des utilisateurs"]
```


![Vue aérienne de trois grands bâtiments entourés d'installations électriques](../../../../assets/cloud-briques-flux-et-rattachement-zone.webp)

*Une partie d'une seule zone de disponibilité d'AWS, dans l'Oregon : trois centres de données, avec leurs propres installations électriques. Image : Tedder, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Amazon_AWS_us-west-2_beach_AZ.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 4.2 Les points de présence

Les fournisseurs possèdent aussi des centaines de **points de présence**, de petites installations proches des utilisateurs. Elles accélèrent la diffusion de contenus, absorbent les attaques et raccourcissent le trajet jusqu'au réseau du fournisseur. On n'y range pas ses données principales, mais des copies peuvent y séjourner, un détail à connaître quand la localisation compte.

![Bâtiment clair derrière un mur, avec une haute antenne](../../../../assets/cloud-briques-flux-et-rattachement-atterrage.webp)

*Une station d'atterrage au Japon. Les câbles sous-marins y rejoignent la terre : c'est par eux que les régions éloignées se parlent. Image : 妖精書士, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:KDDI_CHIKURA_Cable_Landing_Station.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

## 4.3 Ce que la géographie décide

Choisir une région, c'est décider de quatre choses à la fois. La **latence** : un utilisateur de Lyon attendra davantage une réponse de Virginie que de Paris. Le **droit** : certaines données doivent rester dans l'Union européenne ou en France. Le **catalogue** : les nouveaux services arrivent d'abord dans quelques régions. Et le **prix**, qui varie de l'une à l'autre.

## 4.4 Quand le bâtiment existe trop

Le vocabulaire abstrait fait oublier la matière. Le 10 mars 2021, un incendie a détruit un centre de données d'OVHcloud à Strasbourg. Des clients ont perdu leurs sites, d'autres leurs sauvegardes, rangées dans le même bâtiment.

En mars 2026, des frappes de drones ont endommagé des installations d'AWS aux Émirats arabes unis et à Bahreïn. Aux Émirats, deux des trois zones de la région ont été directement touchées[^c4-aws]. Le modèle à plusieurs zones suppose qu'une seule tombe à la fois. L'événement a montré la limite de cette hypothèse, et AWS a recommandé à ses clients de déplacer leurs charges vers d'autres régions.

Peu d'organisations doivent se protéger contre la guerre. Toutes devraient savoir *dans quelle région, dans combien de zones* se trouvent leurs données, et où est la copie.

## 4.5 Comprendre la latence avec les mains

La lumière parcourt environ deux cents kilomètres par milliseconde dans une fibre. Un aller-retour entre Paris et la côte est des États-Unis ne peut donc pas descendre sous soixante millisecondes environ, et en demande plutôt quatre-vingts. Aucun budget n'y changera rien.

Cette durée semble négligeable. Elle ne l'est plus quand elle se *multiplie*. Une page qui interroge vingt fois de suite une base située de l'autre côté de l'océan attend plus d'une seconde et demie, sans compter le travail utile. Voilà pourquoi on garde l'application et sa base dans la même région, et pourquoi déplacer seulement l'une des deux provoque tant de déceptions.

Vous pouvez l'observer. Les fournisseurs et des sites indépendants publient des pages qui mesurent, depuis votre navigateur, le délai vers chaque région. Notez les valeurs pour Paris, Francfort et la Virginie. Elles rendent les discussions d'architecture beaucoup plus concrètes.

## 4.6 Une zone n'est pas une étiquette universelle

Deux clients peuvent voir la « zone a » d'une même région et ne pas parler du même bâtiment : dans plusieurs régions, AWS mélange les noms d'un compte à l'autre pour répartir la charge, et fournit un identifiant distinct pour désigner la zone réelle. Deux équipes qui comparent leurs incidents doivent donc comparer ces identifiants, et non les lettres.

Toutes les régions n'ont pas non plus plusieurs zones, et tous les services n'en profitent pas de la même manière. Un service peut être *zonal*, comme un disque, *redondant entre zones*, comme un stockage d'objets, ou *mondial*, comme une gestion d'identités. Le dernier cas surprend : un service mondial peut dépendre, pour ses modifications, d'une seule région bien précise.

## 4.7 L'empreinte physique

Un centre de données consomme de l'électricité, parfois de l'eau, et du terrain. L'essor de l'intelligence artificielle a rendu ces questions politiques : raccordement au réseau électrique, choix des sites, oppositions locales. Pour un client, cela se traduit de façon très concrète par des régions saturées, des délais d'obtention de certaines cartes graphiques et des prix qui ne baissent plus mécaniquement.

Les fournisseurs publient des estimations d'émissions par compte. Elles servent surtout à comparer deux architectures. La mesure la plus efficace reste la même que pour la facture : éteindre ce qui ne sert pas.

> **À retenir.** Plusieurs zones protègent d'une panne de bâtiment. Seule une autre région, ou un autre fournisseur, protège de la perte de la région.

[^c4-aws]: The Register, *AWS says drones hit two of its datacenters in UAE*, mars 2026. https://www.theregister.com/2026/03/02/amazon_outages_middle_east/
