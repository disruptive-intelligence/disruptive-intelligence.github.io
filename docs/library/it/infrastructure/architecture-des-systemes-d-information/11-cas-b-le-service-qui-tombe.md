---
title: Cas B — Le service qui tombe
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - index.md
---

Comptez une heure et demie. Vous devez produire une liste ordonnée de causes possibles et de vérifications.

## B.1 La situation

Mardi, 10 h 15. Le « Portail clients » est inaccessible depuis l'extérieur. Vous n'avez que le schéma 1.1, et quinze minutes avant le point de crise. Voici les faits rapportés :

- les clients externes obtiennent une erreur de connexion ;
- les salariés accèdent normalement au portail depuis les bureaux ;
- la supervision est au vert sur les trois serveurs web, l'applicatif et la base ;
- l'incident a commencé vers 9 h 40 ;
- aucune intervention n'était planifiée.

## B.2 Les questions

1. Que vous apprend le fait que l'interne fonctionne et pas l'externe ?
2. Listez les causes possibles, par ordre de probabilité.
3. Quelles vérifications faites-vous, dans quel ordre, et en combien de temps ?
4. Que dit la supervision au vert, et que ne dit-elle pas ?

## B.3 Corrigé — ce que la dissymétrie révèle

C'est l'information la plus précieuse du dossier. Elle écarte tout ce qui est commun aux deux chemins : les serveurs web, l'applicatif, la base, l'annuaire et le segment des serveurs. Il reste ce qui est *propre au chemin externe*.

![Le chemin externe et le chemin interne, qui se rejoignent au load balancer](../../../assets/architecture-des-systemes-d-information-cas-b-deux-chemins.svg){ width="902" }

*Deux chemins vers le même service, communs à partir du load balancer.*

Les deux chemins se rejoignent au load balancer. Le problème se trouve donc très probablement avant lui, du côté d'Internet.

## B.4 Corrigé — les causes, par ordre de probabilité

1. **Un certificat expiré sur le reverse proxy.** C'est une cause fréquente, conforme aux symptômes, et qui survient sans intervention.
2. **Une résolution de noms externe défaillante.** L'enregistrement public a été modifié ou supprimé, ou les serveurs qui font autorité ne répondent plus. L'interne utilise une autre vue.
3. **Un reverse proxy en panne ou saturé.** Sa panne n'affecte que l'externe.
4. **Une règle de pare-feu modifiée.** « Aucune intervention planifiée » n'exclut pas une intervention non planifiée.
5. **Un lien Internet dégradé.** On s'attendrait à ce que la sortie des postes soit touchée aussi.
6. **Une attaque par déni de service.** C'est possible, mais rien ne l'indique pour l'instant.

Les deux premières causes ont un point commun qui explique leur rang : elles surviennent sans que personne n'ait rien fait ce jour-là.

Le mot « expiration » recouvre d'ailleurs trois choses en résolution de noms et en chiffrement. Quand la *durée de vie d'une réponse en cache* expire, le client redemande, et rien ne change si les serveurs répondent : c'est le fonctionnement normal. Quand l'*enregistrement du nom de domaine* expire, le nom cesse d'être délégué et le service devient injoignable. Quand un *certificat* expire, les clients refusent la connexion à l'heure exacte inscrite dedans. Seules les deux dernières arrêtent un service.

## B.5 Corrigé — les vérifications, dans l'ordre

1. **Ouvrir le service depuis l'extérieur et lire l'erreur exacte** (2 minutes). Une erreur de certificat, de nom ou de connexion désigne directement l'une des trois premières causes.
2. **Vérifier la date d'expiration du certificat** (3 minutes).
3. **Résoudre le nom public depuis l'extérieur** (3 minutes).
4. **Examiner le reverse proxy** : processus, charge, journaux depuis 9 h 30 (5 minutes).
5. **Chercher un changement récent sur le pare-feu** (5 minutes).

L'ensemble prend moins de vingt minutes, et les trois premières vérifications couvrent les deux causes les plus probables en huit minutes. Un simple téléphone, déconnecté du Wi-Fi de l'entreprise, permet de tester depuis l'extérieur.

L'erreur classique est de commencer par les serveurs web, parce qu'ils sont au centre du schéma et qu'on sait les vérifier. Ils sont déjà écartés, puisque l'interne fonctionne.

## B.6 Corrigé — ce que la supervision au vert dit et ne dit pas

Elle dit que les processus tournent, que les machines répondent et que la base accepte des connexions. Elle ne dit pas que le service est rendu, que le certificat est valide, ni que le chemin externe fonctionne. Elle ne dit rien, surtout, de ce qui n'est pas surveillé.

> **Une supervision au vert pendant un incident signifie que l'incident se produit là où l'on ne regarde pas.** C'est une information, pas une contradiction.

Le vrai livrable du cas est ce constat : personne ne surveille l'expiration des certificats, ni la résolution du nom depuis l'extérieur. Ce sont deux flux de dépendance, ni dessinés ni supervisés. La correction tient en une sonde externe qui ouvre le portail toutes les minutes, comme le ferait un client, et en une alerte trente jours avant chaque expiration.

## B.7 Le barème

| Critère | Points |
|---|---|
| Exploiter la différence entre interne et externe pour éliminer | **25** |
| Placer le certificat et la résolution en tête | **20** |
| Commencer par lire l'erreur exacte | 15 |
| Ordonner les vérifications par coût croissant | 15 |
| Expliquer ce que signifie la supervision au vert | 15 |
| Conclure sur ce qui n'est pas supervisé | 10 |

Une faute élimine : commencer par redémarrer un serveur web.
