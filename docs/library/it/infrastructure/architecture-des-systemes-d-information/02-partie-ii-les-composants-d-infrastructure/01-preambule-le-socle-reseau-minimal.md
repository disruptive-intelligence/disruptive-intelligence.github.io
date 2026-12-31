---
title: Préambule — Le socle réseau minimal
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

Les dix chapitres qui suivent supposent quelques notions, sans lesquelles on ne peut pas répondre à une question centrale : *qu'est-ce qui rend deux zones joignables ?* Ce préambule les donne en quelques pages, sans calcul d'adresse ni protocole de routage. Si vous connaissez déjà les réseaux, lisez seulement la fin, sur les deux familles d'adresses. Si vous voulez aller plus loin, le cours [Réseau](../../../reseau/reseau/index.md) prend le relais.

## P.1 Deux niveaux d'adressage, et pourquoi il en faut deux

Une machine possède deux sortes d'adresses.

L'**adresse de niveau liaison**, dite adresse MAC, est attribuée à l'interface réseau par son fabricant. Elle sert à joindre une machine *sur le même segment*, et ne sort jamais de ce segment. On la croit parfois immuable ; en réalité, un système peut la modifier, et les téléphones comme les ordinateurs récents en utilisent souvent une aléatoire sur les réseaux sans fil.

L'**adresse de niveau réseau**, l'adresse IP, est attribuée et modifiable. Elle sert à joindre une machine *n'importe où*, et traverse les routeurs.

Pourquoi deux ? Parce qu'elles répondent à deux questions différentes : *qui est ici, à côté de moi* et *où se trouve cette machine dans l'ensemble*. Cela explique trois observations courantes. Un switch relie des machines sans routeur, car il travaille au niveau liaison : tout est « à côté ». Deux machines branchées sur le même équipement peuvent ne pas se joindre, si elles appartiennent à des sous-réseaux différents. Et il faut un routeur entre deux segments, puisque le niveau liaison ne sort pas du sien.

## P.2 Adresse, sous-réseau, passerelle

Trois notions suffisent. L'**adresse** identifie une machine sur le réseau ; elle change, elle est réattribuée, et elle ne désigne pas toujours celui que l'on croit. Le **masque de sous-réseau** définit jusqu'où s'étend « à côté » : il découpe l'espace d'adresses en segments. La **passerelle par défaut** est l'endroit où envoyer ce qui n'est pas « à côté ».

Avec ces trois éléments, toute machine applique une seule règle avant d'émettre.

```mermaid
flowchart TB
  A["Une machine veut joindre une destination"] --> Q{"La destination est-elle<br/>dans mon sous-réseau ?"}
  Q -- Oui --> D["Je la joins directement<br/>par le switch"]
  Q -- Non --> P["J'envoie à ma passerelle"]
  P --> R["Un routeur prend le relais,<br/>puis peut-être d'autres"]
```


Une machine sans passerelle configurée fonctionne donc parfaitement à l'intérieur de son segment et ne joint rien au-delà. C'est un symptôme fréquent, et il ressemble à une panne applicative.

## P.3 Ports et état d'une connexion

L'adresse dit *où*, le **port** dit *quoi* : c'est le numéro qui identifie le service sur une machine. Une **connexion** est un échange établi entre deux couples adresse-port. Elle a un état : en cours d'établissement, établie, fermée.

La notion la plus utile de ce préambule est le **sens d'établissement**, c'est-à-dire la réponse à la question « qui a pris l'initiative ? ». Un pare-feu qui autorise un flux *sortant* laisse revenir les réponses de ce flux, parce qu'il suit l'état des connexions. C'est pourquoi « autoriser vers Internet » ne signifie pas « autoriser depuis Internet ».

En lecture de schéma, une flèche sans sens est donc ambiguë. Le sens d'établissement est l'une des informations les plus déterminantes d'un flux, et l'une de celles qui manquent le plus souvent.

## P.4 Le NAT (traduction d'adresses)

Ce mécanisme est omniprésent dans les architectures réelles et presque absent des schémas. Les adresses employées à l'intérieur d'une organisation sont réservées à cet usage privé et ne circulent pas sur Internet[^c0-1918]. Il faut donc les traduire au passage. On distingue deux sens.

```text
SORTANTE : plusieurs machines internes derrière une seule adresse publique

   10.0.4.23 ──┐
   10.0.4.24 ──┼──► [ traduction ] ──► 203.0.113.7 ──► Internet
   10.0.4.25 ──┘

ENTRANTE : une adresse publique redirigée vers une machine interne

   Internet ──► 203.0.113.7:443 ──► [ traduction ] ──► 10.0.4.80:8443
```


Dans le premier cas, les trois machines ont la même adresse pour le monde extérieur. Dans le second, un service interne devient joignable de l'extérieur.

Quatre conséquences en découlent. L'adresse observée dans un journal n'est pas forcément celle de la machine d'origine. Plusieurs machines partagent une adresse vue de l'extérieur, si bien que bloquer cette adresse les bloque toutes. Un service exposé n'est pas à l'adresse que l'on croit. Enfin, un composant intermédiaire, comme un proxy ou un load balancer, peut lui aussi masquer l'origine.

La première conséquence est la plus lourde. Elle explique pourquoi il est difficile de relier un journal applicatif à un utilisateur réel, et pourquoi une adresse dans un journal n'identifie pas une machine sans information complémentaire. Le [§34.1](../05-partie-v-les-flux/06-chapitre-34-suivre-un-journal.md#341-dou-nait-un-journal-et-ce-que-chacun-voit) y reviendra.

## P.5 Deux familles d'adressage

Deux familles d'adresses IP coexistent. **IPv4** dispose d'un espace limité, d'où le NAT (traduction d'adresses), sur lequel reposent la plupart des réseaux internes. **IPv6** offre un espace immense : la traduction devient généralement inutile, et une machine peut avoir une adresse directement routable. Dans le premier cas, l'adresse observée n'est souvent pas l'origine ; dans le second, elle peut l'être.

Pourquoi en parler ici ? Parce que l'image « adresse interne plus traduction », employée dans tout le cours, n'est pas universelle. IPv6 est aujourd'hui largement déployé chez les opérateurs, et les systèmes récents l'activent par défaut. Une machine peut donc disposer des deux familles en même temps, ce que l'on appelle la *double pile*, et suivre deux chemins différents selon celle qu'elle emploie.

La question à poser est donc : *ce schéma décrit-il une seule famille d'adresses, ou les deux ?* Le plus souvent, ce n'est pas précisé, et un flux peut être bloqué dans une famille et passer dans l'autre.

## P.6 Ce que ce préambule permet de faire

Vous devez maintenant pouvoir expliquer :

- pourquoi deux machines d'un même segment se joignent sans routeur ;
- pourquoi une machine sans passerelle ne sort pas de son segment ;
- pourquoi le sens d'établissement d'un flux est déterminant ;
- pourquoi une adresse dans un journal n'identifie pas une machine ;
- pourquoi un service exposé n'est pas forcément à l'adresse annoncée ;
- pourquoi le modèle « adresse interne plus traduction » n'est pas universel.

Vous ne savez pas dimensionner un plan d'adressage ni choisir un protocole de routage, et ce n'était pas le but.

[^c0-1918]: IETF, *RFC 1918 : Address Allocation for Private Internets*, 1996. https://www.rfc-editor.org/rfc/rfc1918
