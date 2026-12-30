---
title: Chapitre 10 — Le réseau virtuel
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 10.1 Un réseau à vous, dans un réseau partagé

Le **réseau virtuel** est un espace privé que l'on dessine soi-même. On choisit une plage d'adresses, on la découpe en **sous-réseaux**, et l'on y place les machines. Personne d'autre n'y accède, même si les câbles sont les mêmes pour tous.

La plage d'adresses paraît être un détail. C'est l'une des décisions les plus difficiles à changer. Si le réseau cloud utilise la même plage que le siège, les deux ne pourront jamais être reliés simplement. On tient donc un *plan d'adressage* commun à toute l'organisation, y compris pour les filiales et les futurs projets.

## 10.2 Sous-réseaux publics et privés

Un sous-réseau est dit **public** quand ses machines peuvent dialoguer directement avec Internet, et **privé** dans le cas contraire. Cette différence ne tient pas au sous-réseau lui-même, mais à sa **table de routage**, la liste qui indique par où sortir selon la destination.

```mermaid
flowchart TB
  I((Internet)) --> E["Point d'entrée Internet"]
  E --> LB["Répartiteur de charge<br/>sous-réseau public"]
  LB --> A1["Application, zone A<br/>sous-réseau privé"]
  LB --> A2["Application, zone B<br/>sous-réseau privé"]
  A1 --> D["Base de données<br/>sous-réseau de données"]
  A2 --> D
  A1 --> N["Passerelle NAT<br/>sortie seulement"]
  A2 --> N
  N --> E
```


Le schéma montre l'organisation la plus répandue. Seul le répartiteur est joignable de l'extérieur. Les applications sont dans des sous-réseaux privés et sortent par une passerelle qui n'accepte aucune entrée. Les données se trouvent plus loin encore, sans aucun chemin vers Internet.

## 10.3 Les groupes de sécurité

Il n'y a pas de pare-feu central au milieu du réseau, sauf si l'on en installe un. Chaque ressource porte son propre filtre, appelé **groupe de sécurité**. Il indique qui peut lui parler, et sur quel port.

Leur force vient d'une particularité : une règle peut désigner *un autre groupe* plutôt qu'une adresse. On écrit « la base accepte le port 5432 depuis le groupe application ». Si dix nouvelles applications apparaissent, la règle reste valable.

Leur faiblesse vient de leur nombre. Au bout de deux ans, on en compte des centaines, dont certains ouvrent l'accès d'administration à `0.0.0.0/0`, c'est-à-dire au monde entier. Une telle règle sur le port 22 ou 3389 reçoit ses premières tentatives d'intrusion en quelques minutes.

## 10.4 Sortir vers Internet

Une machine privée doit télécharger des mises à jour. Elle passe par une **passerelle NAT**, qui présente une seule adresse à l'extérieur. Ce service est facturé à l'heure *et* au volume, et surprend beaucoup de budgets.

Chez Azure, une machine sans adresse publique pouvait longtemps sortir vers Internet par un chemin implicite. Microsoft a mis fin à cette facilité pour les nouveaux réseaux en 2026[^c10-azure] : il faut désormais prévoir une sortie explicite. C'est un progrès, car une sortie que personne n'a décidée est une sortie que personne ne surveille.

On réfléchit d'ailleurs aux sorties autant qu'aux entrées. Un serveur de base de données n'a aucune raison de joindre un site inconnu. S'il le fait, c'est un signe.

## 10.5 Les accès privés aux services gérés

Un stockage d'objets ou une base gérée possède souvent une adresse publique, même si l'accès est protégé. Pour éviter ce passage, on crée un **point d'accès privé**, ou *private endpoint* : le service reçoit une adresse *dans votre réseau*, et l'on ferme son accès public.

Cette brique est l'une des plus utiles en entreprise. Elle est aussi la source de la moitié des problèmes de résolution de noms, comme le montrera le [chapitre 27](../04-partie-iv-rattacher-le-cloud-a-l-existant/04-chapitre-27-la-resolution-de-noms-reine-des-pannes.md).

## 10.6 Dessiner un premier réseau

Voici un raisonnement que l'on peut refaire sur papier. HELIOMED prépare le réseau du portail dans une région à trois zones.

Elle réserve d'abord un bloc de 4 096 adresses, `10.60.0.0/20`, qui n'est utilisé nulle part ailleurs dans le groupe. Elle le découpe ensuite en trois étages : l'entrée, les applications, les données. Chaque étage reçoit un sous-réseau par zone, donc neuf en tout. Les étages d'application sont les plus grands, car les conteneurs consomment beaucoup d'adresses. Elle garde enfin un quart de l'espace libre pour l'avenir.

Puis elle écrit les règles comme des phrases :

- l'entrée accepte le port 443 depuis le CDN ;
- les applications acceptent leur port depuis l'entrée ;
- les données acceptent le port de la base depuis les applications ;
- personne n'accepte de port d'administration ;
- seules les applications peuvent sortir, vers une liste de destinations.

Cinq phrases que tout le monde comprend. Si l'on ne parvient pas à écrire les règles en français, le réseau n'est pas encore pensé.

## 10.7 Les filtres à deux étages

Il existe souvent un second filtre, placé sur le *sous-réseau* et non sur la ressource. Chez AWS, on le nomme liste de contrôle d'accès réseau. Sa particularité est d'être **sans mémoire** : il faut autoriser l'aller *et* le retour. Un groupe de sécurité, lui, se souvient de la conversation et laisse passer la réponse.

Cette différence provoque des pannes incompréhensibles, où la demande arrive et la réponse se perd. La plupart des équipes laissent donc ce second filtre ouvert et s'en servent comme d'un coupe-circuit, pour bloquer rapidement une plage hostile.

## 10.8 Voir passer les flux

Les **journaux de flux** enregistrent, pour chaque conversation, la source, la destination, le port, le volume et la décision. Ils ne montrent pas le contenu. Ils suffisent pour répondre à trois questions précieuses : cette machine a-t-elle parlé à cette adresse, quel volume est sorti cette nuit, et cette règle sert-elle encore à quelqu'un ?

On les active au moins aux frontières et sur les réseaux de données. Leur volume justifie un tri et une durée de conservation réfléchie.

[^c10-azure]: Microsoft, *Default outbound access in Azure*. https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/default-outbound-access
