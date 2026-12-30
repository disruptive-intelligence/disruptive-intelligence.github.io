---
title: Chapitre 27 — La résolution de noms, reine des pannes
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 27.1 Deux mondes, un même nom

Le [chapitre 10](../02-partie-ii-les-briques/03-chapitre-10-le-reseau-virtuel.md) a présenté les points d'accès privés. Voici leur difficulté. La base s'appelle `ventes.base.exemple-cloud.net`. Vue d'Internet, ce nom conduit à une adresse publique. Vue du réseau virtuel, il doit conduire à une adresse *privée*. Le même nom reçoit donc deux réponses, selon l'endroit d'où l'on demande.

Le fournisseur règle cela à l'intérieur du cloud, avec une **zone DNS privée**. Mais le serveur DNS de Lyon n'en sait rien. Il interroge Internet, reçoit l'adresse publique, et la connexion est refusée puisque l'accès public a été fermé.

## 27.2 La solution

On crée un **transfert conditionnel**. Le serveur de Lyon apprend que toute question sur ce domaine doit être envoyée à un résolveur situé dans le réseau central du cloud, à travers la liaison.

```mermaid
flowchart TB
  P["Poste à Lyon"] -->|1. nom de la base ?| D["DNS interne"]
  D -->|2. transfert conditionnel| R["Résolveur du réseau central"]
  R -->|3. consulte| Z["Zone DNS privée"]
  Z -->|4. adresse privée| R
  R --> D
  D --> P
  P -->|5. connexion par la liaison| B["Point d'accès privé de la base"]
```


## 27.3 Diagnostiquer en deux minutes

Depuis la machine qui échoue, on demande simplement le nom :

```powershell
Resolve-DnsName ventes.base.exemple-cloud.net
```


Si la réponse est une adresse publique, le problème se trouve dans le DNS et il est inutile d'examiner les pare-feu. Si la réponse est la bonne adresse privée, le DNS est innocent. On teste alors le port :

```powershell
Test-NetConnection ventes.base.exemple-cloud.net -Port 5432
```


Ces deux commandes, dans cet ordre, évitent des heures de réunion.

## 27.4 Le jour où le DNS du fournisseur s'est trompé

Les 19 et 20 octobre 2025, la région historique d'AWS, en Virginie, a connu une longue panne. À l'origine se trouvait un défaut dans l'automatisme qui met à jour les noms d'une base de données interne. Deux exécutions concurrentes ont laissé un enregistrement *vide*[^c27-aws]. La base fonctionnait, mais plus personne ne savait où la joindre. De nombreux services en dépendaient, puis des services qui dépendaient de ces services. Le dernier effet a disparu environ quatorze heures et demie plus tard.

On a coutume de dire en plaisantant que « c'est toujours le DNS ». La plaisanterie a une base statistique.

## 27.5 Ne pas laisser traîner des noms

Une équipe supprime un site de campagne, mais oublie l'enregistrement DNS qui pointait vers lui. Le nom `offre2025.exemple.fr` désigne désormais une ressource libre. Un inconnu la recrée chez le même fournisseur, et publie ses pages sous le nom de votre organisation, avec un certificat parfaitement valide.

Cette **prise de contrôle de sous-domaine** ne demande aucune intrusion. On l'évite par l'ordre des opérations : on supprime d'abord le nom, puis la ressource. On compare aussi régulièrement la zone DNS et les ressources réelles.

## 27.6 Qui peut modifier la zone ?

Celui qui modifie votre DNS public peut détourner votre site, recevoir vos courriels et obtenir des certificats à votre nom. Cette brique, souvent confiée à un vieux compte chez un bureau d'enregistrement, mérite le même soin que l'annuaire.

On active un verrou sur le domaine, un second facteur sur le compte, une alerte sur chaque modification et un renouvellement automatique, avec une adresse de contact qui n'appartient pas à une seule personne. On vérifie enfin que cette adresse ne dépend pas du domaine lui-même. Sinon, le jour où le domaine tombe, l'avertissement ne peut plus arriver.

## 27.7 La durée des réponses

Chaque réponse DNS porte une durée de validité, le **TTL**. Une valeur de vingt-quatre heures allège le trafic, mais ralentit toute bascule d'autant. Avant une migration, on abaisse cette durée à cinq minutes, *un jour à l'avance*, afin que les anciennes réponses aient expiré. On la remonte ensuite.

Certaines applications ignorent cette durée et gardent la première adresse jusqu'à leur redémarrage. Quand « tout le monde est passé sauf un serveur », c'est généralement l'explication.

[^c27-aws]: AWS, *Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia Region*, octobre 2025. https://aws.amazon.com/message/101925/
