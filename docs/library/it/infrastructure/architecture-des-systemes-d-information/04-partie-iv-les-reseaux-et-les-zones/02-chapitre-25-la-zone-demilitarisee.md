---
title: Chapitre 25 — La zone démilitarisée
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

C'est l'un des concepts les plus cités du domaine, et l'un des plus mal compris.

## 25.1 Ce que c'est réellement

Le nom trompe. Il évoque une zone neutre entre deux camps. La réalité est plus simple :

> **La zone démilitarisée est l'endroit où l'on place ce qui doit être joignable depuis l'extérieur, en supposant qu'il sera compromis.**

C'est une hypothèse de conception, pas une protection. On n'y met pas des composants parce qu'ils y seraient en sécurité. On les y met pour que leur compromission ne donne pas accès au reste.

```mermaid
flowchart TB
  I((Internet)) --> F1["FRONTIÈRE 1<br/>seul le port 443 vers le mandataire"]
  F1 --> D
  subgraph D["ZONE DÉMILITARISÉE"]
    M[Mandataire inverse]
    R[Relais de messagerie]
  end
  D --> F2["FRONTIÈRE 2, la plus importante<br/>le mandataire ne joint que le serveur web,<br/>sur le port 8080"]
  F2 --> N["RÉSEAU INTERNE"]
```


La seconde frontière définit une vraie zone démilitarisée, et c'est celle que l'on oublie. Une « DMZ » qui peut joindre librement le réseau interne n'en est pas une : c'est un segment exposé.

Une question tranche : *si le mandataire était compromis, que pourrait-il atteindre ?* Si la réponse est « un serveur, sur un port », c'est une zone démilitarisée. Si c'est « plusieurs serveurs, sur plusieurs ports », elle est affaiblie et mérite des questions. Si c'est « tout le réseau interne », ce n'en est pas une.

Reprenez le schéma 1.1. La première frontière est dessinée, avec deux pare-feu. La seconde ne l'est pas. C'est la question que le [chapitre 5](../01-partie-i-lire-un-systeme-d-information/05-chapitre-5-les-grandes-zones.md) posait sans pouvoir la trancher, et la première à poser à l'auteur du schéma.

## 25.2 Le flux retour, et pourquoi il annule tout

Voici le point le plus subtil du chapitre, souvent mal conçu. Une zone démilitarisée ne sert à rien si le flux qui va *d'elle vers l'intérieur* est trop large. Or il faut bien qu'il existe, puisque le mandataire doit joindre le serveur web.

Bien conçue, la règle autorise le mandataire à joindre un serveur, sur un port, et rien d'autre. Trois variantes posent problème.

*Le mandataire peut joindre tout l'intérieur sur les ports web.* « C'est juste du web », dit-on. Mais tout serveur interne qui présente une interface web devient atteignable, y compris les consoles d'administration.

*Le mandataire peut joindre la base de données.* L'applicatif est court-circuité. L'architecture en couches se trouve contournée par une simple règle de pare-feu.

*Le mandataire peut joindre l'annuaire.* C'est nécessaire s'il authentifie les utilisateurs, mais cela signifie qu'un mandataire compromis peut interroger l'annuaire.

Le troisième cas est légitime, et il a un coût. On gagne un contrôle avant l'application, et l'on donne à un composant exposé une vue sur l'annuaire. C'est un compromis, pas une erreur. On peut le réduire en faisant authentifier l'utilisateur par un fournisseur d'identité, que le mandataire se contente de croire.

## 25.3 Les trois erreurs de conception classiques

La première est l'**absence de seconde frontière** : la zone devient un tremplin vers l'intérieur. La deuxième est un **composant exposé qui joint directement la base** : l'architecture en couches est contournée. La troisième est le **serveur à double interface**, avec une patte dans chaque zone : la frontière n'existe plus.

Cette dernière est la plus discrète. Une machine dotée de deux interfaces réseau, une dans chaque zone, ne traverse aucun pare-feu. Elle joue elle-même ce rôle, sans en avoir ni les règles, ni les journaux, ni la surveillance. Sur un schéma, elle ressemble à un composant ordinaire posé sur une frontière.

## 25.4 Trois architectures de publication

```mermaid
flowchart TB
  subgraph A["A. Publication directe"]
    A0((Internet)) --> A1[Pare-feu] --> A2["Serveur, dans le réseau interne"]
  end
  subgraph B["B. Zone démilitarisée classique"]
    B0((Internet)) --> B1[Pare-feu] --> B2[Zone démilitarisée] --> B3[Pare-feu] --> B4[Interne]
  end
  subgraph C["C. Publication par un tiers"]
    C0((Internet)) --> C1[Service du fournisseur]
    C2[Serveur interne] -- connexion sortante --> C1
  end
```


La publication **directe** place le serveur exposé dans le réseau interne. Une faille donne un pied à l'intérieur ; ce n'est acceptable que si rien de sensible ne se trouve autour. La **zone démilitarisée classique** reste le modèle de référence, avec deux jeux de règles et un composant à exploiter.

La publication **par un tiers** mérite d'être connue, car elle inverse la logique. Au lieu d'ouvrir un flux entrant, le serveur interne établit lui-même une connexion *sortante* vers un service qui reçoit les clients. Il n'y a plus aucun port à ouvrir. En revanche, un tiers se trouve dans le chemin et peut voir passer le contenu, et l'on en dépend entièrement. Ce principe sert aussi aux attaquants : un tunnel sortant monté discrètement par un poste compromis, ou par un salarié pressé, ouvre une porte que le pare-feu ne voit pas comme une entrée.

## 25.5 La passerelle d'interconnexion

Il s'agit d'une fonction architecturale, pas d'un équipement. Vous la rencontrerez dans les recommandations publiques françaises.

> **Une passerelle d'interconnexion est l'ensemble des composants et des fonctions par lesquels deux systèmes, ou deux zones de confiance distinctes, sont autorisés à échanger.**

Dire « une passerelle, c'est un pare-feu » est donc réducteur. Un pare-feu en est un composant possible, parmi d'autres.

```mermaid
flowchart TB
  A["Système A"] --> P
  subgraph P["PASSERELLE D'INTERCONNEXION"]
    P1[Filtrage réseau] --> P2[Relais ou mandataire applicatif]
    P2 --> P3[Contrôle du protocole ou du contenu]
    P3 --> P4[Authentification]
    P4 --> P5[Journalisation]
  end
  P --> B["Système B"]
```


L'idée forte est la suivante : interconnecter deux systèmes, ce n'est pas créer une route entre eux. C'est décider quels échanges sont permis, par quels intermédiaires, avec quelle confiance et quelle traçabilité.

### Les six choses que la passerelle matérialise

Elle établit d'abord une **frontière de confiance**, car les deux côtés n'ont pas le même niveau de confiance. Elle opère une **réduction des flux** : on n'ouvre pas les deux réseaux l'un à l'autre, on autorise ce qui est nécessaire. Elle insère des **fonctions intermédiaires**, selon ce que l'échange exige. Elle crée un **point de concentration**, excellent pour contrôler et observer, mais qui devient une dépendance forte. Elle pose une **question de sens** : un flux de A vers B n'implique pas que B vers A soit autorisé. Elle pose enfin une **question de protocole**, car certaines architectures évitent toute communication directe.

Ce dernier point mérite un mot. Quand la différence de confiance est très grande, on renonce à la connexion directe. Les données passent par un relais qui les reconstitue, ou par un mécanisme d'échange où aucune connexion ne traverse la frontière. C'est ce que l'on appelle une *rupture de flux* ou une *rupture protocolaire*.

### Connectivité et contrôle de frontière ne sont pas la même chose

Les deux sont constamment confondus. La **connectivité** répond à la question : *comment les paquets rejoignent-ils l'autre environnement ?* Un lien d'opérateur, Internet ou un SD-WAN y répondent. La **passerelle** répond à une autre question : *sous quelles conditions avons-nous décidé qu'ils pouvaient y entrer ?* Un même équipement ou un même contrat porte parfois les deux fonctions. Les responsabilités restent distinctes.

### Le principe à retenir

> **Relier deux réseaux ne signifie pas qu'ils doivent devenir un seul périmètre de confiance.**

Les zones, le filtrage, les mandataires, l'authentification et les flux explicitement autorisés existent pour cette raison : que l'interconnexion ne soit pas une extension de confiance.

### Vocabulaire de réunion — l'interconnexion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Ça passe par la passerelle d'interco » | Les échanges traversent un ensemble de contrôle dédié | Quelles fonctions contient-elle réellement ? |
| « On ouvre l'interconnexion » | De nouveaux flux vont être autorisés | Lesquels exactement, et dans quel sens ? |
| « Les deux SI sont interconnectés » | Une connectivité existe | Routage complet, ou seulement quelques services ? |
| « C'est filtré » | Un mécanisme de contrôle existe | À quel niveau, et selon quelle politique ? |

La troisième phrase est la plus révélatrice. « Interconnectés » recouvre aussi bien « trois flux applicatifs autorisés » que « les deux réseaux se voient entièrement ».

## 25.6 Ce que la DMZ ne protège pas

La zone démilitarisée protège l'intérieur quand un composant exposé est compromis. Elle évite d'exposer directement les serveurs internes et limite ce qu'un balayage depuis Internet peut découvrir. Elle ne protège pas les échanges entre les composants qu'elle contient, ni contre une faille du mandataire lui-même. Et elle ne protège pas du tout contre un poste interne compromis.

Ce dernier point est souvent oublié. Toute l'architecture de la zone démilitarisée suppose que la menace vient de l'extérieur. Elle est sans effet sur une attaque qui commence sur un poste.

### Scénario — la DMZ n'a servi à rien

Le serveur de fichiers interne est compromis, et la zone démilitarisée n'a rien vu. On croit qu'elle a été franchie. En réalité, l'entrée s'est faite par un poste, et la zone n'était pas sur le chemin. Le schéma aurait dû montrer les postes. La leçon est de segmenter aussi *à l'intérieur*, et pas seulement au périmètre.

## 25.7 Sur un schéma

Elle est presque toujours dessinée, comme une bande entre l'extérieur et l'intérieur. Cherchez la seconde frontière, comptez les composants qui s'y trouvent et demandez ce que chacun peut atteindre.

### Contrainte et coût

La zone démilitarisée publie des services sans exposer l'intérieur, contient une compromission attendue et permet d'authentifier en amont. Elle demande des composants dédiés, à corriger en priorité, des flux traversants à définir finement et à ne pas élargir, et une administration à part.

### Trois tailles — la zone démilitarisée

Atelier Martin n'en a pas, puisqu'elle ne publie aucun service. HELIOMED en a une, pour sa plateforme client. Novaris en a plusieurs, séparées par usage : publication web, échanges avec les partenaires, accès distant. Ces trois usages n'ont ni les mêmes flux entrants, ni les mêmes conséquences en cas de compromission.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est dans la DMZ » | Le composant est exposé | Que peut-il joindre à l'intérieur ? |
| « On va ouvrir un flux depuis la DMZ » | Une règle de la seconde frontière | Vers un serveur, ou vers toute une plage ? |
| « Le serveur a deux pattes » | Deux interfaces, deux zones | La frontière n'existe plus à cet endroit |
| « C'est une DMZ, c'est sécurisé » | Une confusion fréquente | La zone suppose la compromission, elle ne l'empêche pas |
