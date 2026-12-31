---
title: Chapitre 14 — Le DNS (résolution de noms)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

Voici un composant dont la disparition produit des effets particulièrement déroutants, et l'un des moins dessinés.

## 14.1 À quoi ça sert

Le **DNS** (*domain name system*) assure la résolution de noms : il traduit un nom en adresse. Rien de plus, et c'est un préalable à presque tout. Les adresses changent, et personne ne les retient. Le nom est un identifiant stable, l'adresse un détail d'installation. Cette indirection permet de déplacer un service sans reconfigurer ceux qui l'utilisent.

## 14.2 La séquence complète

```mermaid
flowchart TB
  U["L'utilisateur saisit www.exemple.fr"] --> R["Le résolveur interrogé par le poste<br/>(dit récursif)"]
  R --> C{"Réponse<br/>en cache ?"}
  C -- oui --> A[Adresse]
  C -- non --> F["Il interroge de proche en proche<br/>les serveurs qui font autorité"]
  F --> M["Il obtient l'adresse et la garde en cache<br/>pour la durée annoncée"]
  M --> A
  A --> S["Le client se connecte au serveur"]
```


La recherche « de proche en proche » commence par les serveurs racine, continue avec ceux de l'extension, ici `.fr`, et se termine chez le serveur qui détient la réponse pour `exemple.fr`. Les principes n'ont pas changé depuis 1987[^c14-1034].

## 14.3 Les cinq notions qui suffisent à raisonner

Le **résolveur récursif** est celui que le poste interroge ; sa panne arrête presque tout à l'intérieur. Le **serveur faisant autorité** détient la réponse pour un nom ; sa panne rend l'organisation injoignable de l'extérieur. Le **cache** conserve une réponse un certain temps ; il masque une panne, puis l'aggrave d'un coup. La **durée de vie**, ou TTL, fixe ce temps, et détermine donc le délai d'un changement d'adresse. La **vue interne** et la **vue externe**, enfin, permettent qu'un même nom reçoive deux réponses selon l'endroit d'où l'on demande.

Le mot « DNS » recouvre donc deux pannes très différentes. Si le résolveur récursif tombe, *vos utilisateurs* sont touchés : plus rien ne fonctionne à l'intérieur. Si le serveur faisant autorité tombe, ce sont *vos clients externes* : l'organisation disparaît d'Internet, alors que l'intérieur va bien. Confondre les deux conduit à chercher au mauvais endroit. Le cas de synthèse B s'en servira.

![Un poste interroge le DNS interne, qui répond pour les noms internes et transmet les autres à un résolveur relais en DMZ](../../../../assets/architecture-des-systemes-d-information-ch14-dns-interne.svg){ width="847" }

*Les noms internes trouvent leur réponse sur place, les noms publics passent par un relais.*

Le schéma montre l'installation la plus courante en entreprise. Le poste ne choisit pas son DNS : c'est le DHCP qui le lui indique. Pour `intranet`, le DNS interne connaît la réponse. Pour un site public, il ne va pas la chercher lui-même sur Internet ; il interroge un relais placé en DMZ. Aucun poste n'a donc besoin de parler à un DNS extérieur, et tenter de le faire devient un signal intéressant à surveiller.

## 14.4 La durée de vie, et pourquoi elle décide d'une migration

Vous changez l'adresse d'un service à 10 heures, et la durée de vie annoncée est de 24 heures. Un client qui n'a jamais demandé ce nom obtient tout de suite la nouvelle adresse. Un client qui l'a demandé à 9 heures garde l'ancienne jusqu'au lendemain 9 heures, voire un peu plus si un autre cache s'intercale. Pendant toute cette période, des demandes continuent d'arriver sur l'ancien serveur.

La conséquence pratique est claire : on ne coupe pas l'ancien serveur le jour de la bascule. Et si l'on prépare une migration, on réduit la durée de vie plusieurs jours *avant*. Sinon, le changement met une journée à se propager, et personne ne sait quels clients sont passés.

## 14.5 Les deux vues, et le piège qu'elles créent

```text
VUE EXTERNE   portail.exemple.fr → 203.0.113.7   (le reverse proxy)
VUE INTERNE   portail.exemple.fr → 10.0.4.80     (le serveur, en direct)
```


Un client externe passe par le reverse proxy et par ses contrôles. Un poste interne va directement au serveur. Un contrôle placé sur le reverse proxy, qu'il s'agisse d'authentification, d'inspection ou de journalisation, ne s'applique donc pas aux accès internes. C'est l'une des raisons pour lesquelles un dispositif placé en façade couvre moins qu'on ne le croit ; les [§29.3](../05-partie-v-les-flux/01-chapitre-29-suivre-une-requete.md#293-le-meme-service-quatre-chemins-differents) et [§44.4](../08-partie-viii-la-vue-cybersecurite/02-chapitre-44-placer-les-dispositifs.md#444-les-quatre-emplacements-impossibles-et-ce-quon-fait-alors) le montreront.

## 14.6 Ce qu'il fait à la donnée

Rien : il ne voit pas le contenu. En revanche, il voit toutes les *intentions* : chaque nom demandé, par qui et quand. C'est une source de journaux particulièrement riche pour la détection, car beaucoup de logiciels malveillants commencent par demander un nom. Notez qu'un poste peut échapper à cette observation si son navigateur chiffre ses demandes vers un résolveur public, ce que l'on appelle DNS sur HTTPS. Une organisation doit donc décider explicitement quel résolveur est autorisé.

## 14.7 S'il disparaît

L'essentiel des connexions qui partent d'un nom échoue, d'une manière déroutante : le réseau fonctionne, les serveurs fonctionnent, et rien n'est joignable.

Certaines choses continuent pourtant de marcher, et il faut le savoir pour ne pas se tromper de diagnostic. Une connexion vers une adresse écrite en dur n'a pas besoin de traduction. Une connexion déjà établie non plus. Un nom encore en cache reçoit sa réponse. Un service découvert par un autre mécanisme n'est pas touché. Et un client qui passe par un reverse proxy laisse celui-ci traduire pour lui.

### Scénario — une panne progressive

À 9 h 15, deux signalements. À 9 h 40, quarante. À 10 heures, tout le site. On croit à une dégradation, donc à un problème de charge. En réalité, la panne date de 9 heures, et les caches expirent un par un. Le schéma aurait dû montrer le résolveur, et dire combien il y en a. Une panne qui s'étend par vagues sans cause apparente doit faire penser à la résolution de noms ou aux certificats.

### Scénario — un résolveur sur deux tombe

Certaines résolutions sont lentes, mais la plupart aboutissent. On accuse la charge du réseau. En réalité, les clients interrogent le premier serveur, attendent l'expiration du délai, puis passent au second. Le schéma aurait dû préciser que les deux résolveurs sont configurés *sur les postes*, et dans quel ordre.

Ce cas est fréquent et souvent mal diagnostiqué. Une redondance de résolution ne fonctionne que si les clients connaissent les deux serveurs. Beaucoup n'en connaissent qu'un, et la redondance existe sur le schéma sans exister en pratique. C'est le principe de preuve.

### Un cas réel — la panne d'AWS du 20 octobre 2025

Ce jour-là, une grande partie des services d'Amazon Web Services dans la région de Virginie du Nord est devenue inaccessible, entraînant avec elle des milliers d'applications dans le monde. À l'origine, un défaut dans l'automatisation qui gère les noms d'un service de base de données, DynamoDB. L'enregistrement DNS de ce service s'est retrouvé vide. Les serveurs fonctionnaient, mais plus personne ne pouvait les trouver, et de nombreux autres services internes en dépendaient[^c14-aws].

On retrouve ici tout le chapitre : une dépendance universelle, invisible sur les schémas, dont la rupture produit une cascade sans rapport apparent avec sa cause.

## 14.8 Sur un schéma

On ne la voit presque jamais. C'est l'exemple type du flux de dépendance. Devant tout schéma, demandez donc : *où est la résolution de noms, et combien y en a-t-il ?* Si personne ne sait répondre, vous venez d'identifier une dépendance non maîtrisée.

### Contrainte et coût

La résolution de noms désigne les services par un nom stable et permet de changer une adresse sans toucher aux configurations. Elle crée en échange une dépendance universelle et invisible, ainsi qu'un délai de propagation. Distinguer deux vues oblige à maintenir une double configuration, avec des contrôles qui ne s'appliquent pas partout. La redonder n'est efficace que si les clients connaissent les deux serveurs.

### Trois tailles — le DNS

Chez Atelier Martin, elle est portée par le boîtier tout-en-un, et c'est un point de rupture assumé. HELIOMED a deux résolveurs internes, portés par les contrôleurs d'annuaire. Novaris a une infrastructure dédiée, parce que porter la résolution sur les contrôleurs d'annuaire cumule deux pannes en une, ce qu'elle a jugé inacceptable au vu du coût d'une heure d'arrêt.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le DNS est sur les DC » | Les contrôleurs d'annuaire assurent aussi la résolution | Une panne d'annuaire est alors aussi une panne de résolution |
| « C'est un problème de DNS » | Une résolution échoue | Récursif ou faisant autorité ? Interne ou externe ? |
| « On a baissé le TTL » | La durée de vie a été réduite | Depuis quand ? Une migration est-elle en cours ? |
| « Il faut créer une entrée » | Ajouter un nom | Dans quelle vue : interne, externe ou les deux ? |

La première phrase mérite que l'on s'y arrête. Quand les contrôleurs d'annuaire portent aussi la résolution, une seule panne produit deux effets qui semblent sans rapport : plus d'authentification et plus de noms. Le diagnostic devient difficile.

[^c14-1034]: IETF, *RFC 1034 : Domain names, concepts and facilities*, 1987. https://www.rfc-editor.org/rfc/rfc1034
[^c14-aws]: Amazon Web Services, *Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region*, octobre 2025. https://aws.amazon.com/message/101925/
