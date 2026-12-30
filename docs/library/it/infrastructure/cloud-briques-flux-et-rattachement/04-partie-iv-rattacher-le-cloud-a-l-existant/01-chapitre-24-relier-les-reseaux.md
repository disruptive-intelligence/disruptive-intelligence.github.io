---
title: Chapitre 24 — Relier les réseaux
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 24.1 Trois façons de relier

La première consiste à *ne pas relier*. Les utilisateurs accèdent à une application par Internet, avec une authentification forte. C'est le cas de presque tous les SaaS, et c'est souvent suffisant. Chaque liaison évitée est un chemin en moins pour un attaquant.

La deuxième est le **VPN de site à site** : un tunnel chiffré qui passe par Internet, entre un équipement de l'entreprise et une passerelle du fournisseur. Il s'installe en un jour et coûte peu. Son débit est limité et sa qualité dépend d'Internet.

La troisième est la **liaison dédiée**, *Direct Connect*, *ExpressRoute* ou *Cloud Interconnect*. Un opérateur relie directement le réseau de l'entreprise à celui du fournisseur, dans un centre d'interconnexion. Le débit et la latence sont stables. Il faut des semaines ou des mois pour l'obtenir.

| | Internet et authentification | VPN de site à site | Liaison dédiée |
|---|---|---|---|
| Délai | Immédiat | Un à quelques jours | Semaines à mois |
| Débit | Celui de l'accès Internet | Souvent autour de 1 Gbit/s par tunnel | De 50 Mbit/s à 100 Gbit/s |
| Chiffrement | Oui, par l'application | Oui | *Pas par défaut* |
| Usage | SaaS, applications web | Début de projet, secours | Volumes importants, dépendance forte |

La ligne « chiffrement » réserve une surprise. Une liaison dédiée est *privée*, ce qui ne signifie pas *chiffrée*. L'opérateur transporte les données en clair, sauf si l'on ajoute une protection.

## 24.2 Le rattachement complet

```mermaid
flowchart TB
  subgraph E["Entreprise"]
    L["Lyon : annuaire, serveurs"]
    F["Pare-feu et routeur"]
    L --- F
  end
  F ===|liaison dédiée| X["Centre d'interconnexion"]
  F -.->|VPN de secours| V["Passerelle VPN"]
  X === G["Passerelle dédiée"]
  subgraph C["Cloud"]
    G --> H["Réseau central<br/>pare-feu, DNS"]
    V --> H
    H --> P1["Réseau du portail"]
    H --> P2["Réseau des données de l'usine"]
  end
```


## 24.3 Les routes

Relier un câble ne suffit pas. Chaque côté doit savoir quelles adresses se trouvent en face. Les deux routeurs échangent cette information avec un protocole, **BGP**, qui sert aussi à faire fonctionner Internet.

Deux incidents sont classiques. Dans le premier, les plages d'adresses se chevauchent et rien ne marche. Dans le second, le cloud annonce « je connais le chemin vers tout Internet », et l'ensemble du trafic de l'entreprise se met à passer par lui. On filtre donc les annonces des deux côtés et l'on n'accepte que ce que l'on attend.

## 24.4 Avant de relier, une question de sécurité

Une liaison réunit deux mondes. Si un rançongiciel frappe Lyon, pourra-t-il traverser ? Si le portail est compromis, pourra-t-il atteindre l'annuaire ? On place un pare-feu au point de rencontre et l'on n'ouvre que des flux nommés. Une règle « tout le réseau interne vers tout le cloud » annule des mois de cloisonnement.

## 24.5 Suivre un paquet de Lyon jusqu'à la base

Un poste de Lyon veut joindre une base placée dans le cloud. Décomposer ce trajet permet de comprendre presque toutes les pannes de rattachement.

1. Le poste demande l'adresse du nom. Le [chapitre 27](04-chapitre-27-la-resolution-de-noms-reine-des-pannes.md) s'en occupe.
2. Il constate que cette adresse n'est pas sur son réseau et envoie le paquet à sa passerelle.
3. Le routeur de Lyon connaît la plage du cloud grâce aux routes reçues. Il choisit la liaison dédiée, ou le VPN si elle est coupée.
4. Le pare-feu de Lyon vérifie que ce flux est autorisé.
5. La passerelle du cloud reçoit le paquet et le remet au réseau central.
6. Le pare-feu central l'examine et l'enregistre.
7. La table de routage du centre l'envoie vers le réseau d'application.
8. Le groupe de sécurité de la base accepte la source, ou la refuse.
9. *La réponse suit le même chemin à l'envers*, à condition que chaque table connaisse la route du retour.

L'étape 9 est la cause la plus fréquente des connexions « qui ne répondent pas ». L'aller est parfait, et le retour part ailleurs. Quand un pare-feu voit une réponse sans avoir vu la demande, il la jette.

## 24.6 Une rupture sans panique

La liaison dédiée tombe. Le trafic bascule sur le VPN, en quelques secondes ou en quelques minutes selon les réglages. Le débit est dix fois plus faible. Que se passe-t-il pour la copie nocturne de deux téraoctets, qui occupe tout le tunnel pendant que l'usine attend ses ordres de fabrication ?

On définit donc des **priorités** : d'abord les flux de production, puis les bureaux, puis les copies. Et l'on essaie la bascule deux fois par an, en journée, en prévenant tout le monde. Une liaison de secours que l'on n'ose pas essayer n'est pas une liaison de secours.

On vérifie enfin que les deux chemins sont vraiment différents. Deux liaisons achetées à deux opérateurs peuvent passer dans la même tranchée. Une pelleteuse ne lit pas les contrats.

## 24.7 Et les télétravailleurs ?

Faire passer un télétravailleur par Lyon pour rejoindre une application située dans le cloud est un détour inutile. On lui donne donc un accès direct, application par application, avec contrôle de son identité et de son appareil. Ce modèle porte le nom de **ZTNA**. Il remplace peu à peu le VPN qui ouvrait tout le réseau. Le cours [Architecture des systèmes d'information](../../architecture-des-systemes-d-information/index.md) explique ce modèle et son intégration dans les offres SASE.

> **À retenir.** Plan d'adressage, routes filtrées, pare-feu au milieu, secours testé. Et avant tout cela : a-t-on vraiment besoin de relier ?
