---
title: Chapitre 2 — Le vocabulaire
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

Ce chapitre est court, mais il n'est pas facultatif. Une bonne part des malentendus d'architecture vient de mots que trois personnes emploient en désignant trois choses différentes.

## 2.1 Les mots qui désignent trois choses

### « Serveur »

Pour l'exploitation, un serveur est une machine, physique ou virtuelle. Pour un développeur, c'est un logiciel qui écoute et qui répond : un serveur web, un serveur de base de données. Pour un métier, c'est un service : « le serveur de paie est tombé ».

Une même machine peut donc porter trois serveurs, et un même serveur peut être réparti sur trois machines. Quand quelqu'un annonce « on a 96 serveurs », la première question utile est : *machines, logiciels ou services ?*

### « Application »

Pour l'exploitation, c'est un processus installé sur une machine. Pour le développeur, un ensemble de code déployé. Pour l'acheteur, une licence et un contrat. Pour le métier, c'est ce que l'on ouvre le matin, et cela peut mobiliser huit composants à la fois.

### « Service »

C'est le mot le plus ambigu du domaine, et le plus important. Au sens *technique*, un service est un programme qui tourne en arrière-plan sur une machine. Au sens *réseau*, c'est ce qui écoute sur un port. Au sens *contractuel*, c'est ce qui est facturé avec un engagement. Au sens *métier*, c'est ce qui produit une valeur pour l'organisation.

Ce cours emploie « service » au sens métier, sauf mention contraire. C'est le sens qui permet de décider, et le [chapitre 35](../05-partie-v-les-flux/07-chapitre-35-du-serveur-au-service.md) lui est consacré.

### Les autres pièges

Quelques autres mots demandent la même prudence. Une *plateforme* peut être un ensemble matériel, un socle logiciel ou un produit commercial. Une *instance* peut être une machine, un processus ou l'espace réservé à un client chez un fournisseur. Un *nœud* désigne tantôt une machine, tantôt un point du réseau, tantôt un membre d'un groupe. Un *environnement* peut vouloir dire production, recette ou développement, mais aussi le contexte technique dans lequel un programme s'exécute.

Le plus trompeur est *cluster*. Il peut s'agir d'un groupe de machines redondantes, dont une seule travaille ; d'un groupe qui se répartit la charge ; ou d'un orchestrateur de conteneurs. Ce sont trois choses différentes, avec trois comportements différents en cas de panne.

## 2.2 Le vocabulaire minimal

Douze mots suffisent pour lire un schéma. Ils sont définis ici pour la lecture, pas pour l'exactitude protocolaire.

| Terme | Ce qu'il faut en savoir pour lire |
|---|---|
| **Client** | Ce qui demande. Un poste, mais aussi un serveur qui en appelle un autre |
| **Serveur** | Ce qui répond. Le rôle, pas la machine |
| **Protocole** | La convention de dialogue. Sur un schéma, il indique la nature du flux |
| **Port** | Le numéro qui identifie le service sur une machine. Il dit quoi, pas où |
| **Adresse** | L'endroit où se trouve une machine sur le réseau. Elle change |
| **Nom** | Ce que l'on retient. Il faut le traduire en adresse, comme l'explique le chapitre 14 |
| **Segment** | Un morceau de réseau, isolé des autres par un équipement |
| **Zone** | Un regroupement de segments partageant un même niveau de confiance |
| **Flux** | Ce qui circule entre deux points, dans une direction |
| **Session** | Une conversation en cours, avec un état. Voir le chapitre 31 |
| **Redondance** | Deux exemplaires d'un même rôle, dont un peut tomber |
| **Point de rupture** | Ce qui, en tombant, arrête un service. La notion la plus utile du cours |

Les couches des modèles de réseau, les classes d'adresses ou les mécanismes de contrôle de congestion n'y figurent pas, volontairement : ils ne servent pas à lire un schéma. Le cours [Réseau](../../../reseau/reseau/index.md) les traite.

## 2.3 Le vocabulaire du terrain

Entre les termes du cours et ceux que vous entendrez en réunion, il y a un écart. Le voici, avec les nuances à ne pas perdre.

| Terme du cours | En français | Ce que vous entendrez | Nuance à garder |
|---|---|---|---|
| Proxy | Serveur mandataire, mandataire sortant | « le proxy » | Il sert à *sortir* vers Internet |
| Reverse proxy | Mandataire inverse | « le reverse », « le proxy », « le frontal » | On dit souvent « proxy » tout court, alors qu'il fait l'inverse : il sert à *entrer* |
| Load balancer | Répartiteur de charge | « le LB », « la VIP » | La « VIP » est l'adresse virtuelle, pas l'équipement |
| DMZ | Zone démilitarisée | « la DMZ », « la zone exposée » | L'image militaire est trompeuse, voir le chapitre 25 |
| Switch | Commutateur | « le switch », « le cœur » | Le « cœur » est un switch particulier, placé au centre |
| DNS | Résolution de noms | « le DNS » | Le mot désigne à la fois le service et le serveur |
| DHCP | Attribution d'adresses | « le DHCP » | Il donne l'adresse, il ne contrôle pas qui la demande |
| NAT | Traduction d'adresses | « c'est natté » | Il masque les adresses, il ne filtre pas |
| PKI | Infrastructure de clés | « la PKI », « les certifs » | L'autorité et ce qu'elle émet ne se confondent pas |
| LAN, WAN | Réseau local, réseau étendu | « le LAN », « le WAN », « le MPLS » | Le WAN est en général la partie que l'on loue à un opérateur |
| VPN | Réseau privé virtuel, tunnel chiffré | « le VPN » | Il relie un poste *ou* un site entier, ce qui n'a pas les mêmes effets |
| Bastion | Serveur de rebond | « le bastion », « le jump » | Le bastion et le poste d'administration sont deux objets distincts |
| Point de rupture unique | — | « le SPOF » | *Single point of failure* |
| Annuaire | — | « l'AD », « le LDAP », « le domaine » | Trois choses différentes, souvent confondues |
| Segment réseau | — | « le VLAN », « le subnet » | Deux notions distinctes, souvent alignées, pas toujours |
| Orchestrateur | — | « le cluster », « K8s », « la plateforme » | Ce qui pilote les conteneurs, pas les machines elles-mêmes |
| Flux de dépendance | — | Aucun terme courant | L'absence de mot est le problème |

La dernière ligne est la plus significative. Il n'existe pas de mot d'usage pour désigner ce sans quoi un service ne peut pas s'établir. C'est l'une des raisons pour lesquelles ces flux sont absents des schémas : on ne dessine pas ce que l'on ne nomme pas.

## 2.4 Lire un protocole sur un schéma

Quelques protocoles suffisent à deviner la nature d'un flux, sans rien connaître de leur fonctionnement.

| Ce qui est écrit | Ce que cela dit du flux |
|---|---|
| `443`, `HTTPS` | Consultation web chiffrée. Flux métier, le plus courant |
| `80`, `HTTP` | La même chose sans chiffrement. Sur un schéma récent, c'est une question à poser |
| `53`, `DNS` | Résolution de noms. Flux de dépendance |
| `88`, `389`, `636`, `Kerberos`, `LDAP` | Annuaire et authentification. Flux de dépendance |
| `123`, `NTP` | Synchronisation d'horloge. Flux de dépendance, presque jamais dessiné |
| `514`, `6514`, `syslog` | Journaux. Flux d'exploitation |
| `22`, `3389`, `SSH`, `RDP` | Administration à distance. Flux d'exploitation, le plus sensible |
| `1433`, `3306`, `5432` | Bases de données. Flux métier, entre serveurs |

Ce tableau permet de classer immédiatement un flux dans l'une des trois familles. C'est le principe de coupe appliqué : juste ce qu'il faut pour décider. Il reste un indice, pas une preuve, car un service peut écouter sur un autre port que le sien.

Reprenez maintenant le schéma 1.1. Aucun numéro de port n'y figure. Vous ne pouvez donc pas savoir quels flux le traversent réellement. C'est le cas de beaucoup de schémas d'architecture, et c'est la première chose qui manque quand on veut raisonner.

## 2.5 🔬 Mini-lab 1 — Quatre phrases, quatre malentendus

L'objectif est de repérer une ambiguïté de vocabulaire et de poser la question qui la lève. Comptez vingt minutes. Pour chacune des quatre phrases, cherchez les interprétations possibles, la question à poser et ce que coûterait le malentendu.

1. « On a 96 serveurs. »
2. « L'application de paie est tombée ce matin. »
3. « Il faut mettre l'application derrière le proxy. »
4. « On a un cluster de trois nœuds. »

**Corrigé**

*Première phrase.* Il peut s'agir de 96 machines, de 96 systèmes, de 96 services ou de 96 lignes dans un référentiel. La question est : « machines physiques, machines virtuelles ou services ? » Si on ne la pose pas, tous les calculs qui suivront reposeront sur un dénominateur faux. L'erreur attendue est de traiter cette phrase comme une question de comptage. C'est une question de définition.

*Deuxième phrase.* L'application peut être un processus, un serveur ou un service métier composé de six éléments. La question est : « qu'est-ce qui ne marche plus, du point de vue de l'utilisateur ? » Sans elle, on redémarre une machine alors que le problème est ailleurs.

*Troisième phrase.* C'est celle qui produit les erreurs les plus coûteuses. Un *proxy* permet à l'application d'accéder à Internet ; un *reverse proxy* permet que l'on y accède depuis Internet. Les deux fonctions sont opposées et portent le même nom courant. La question est : « pour sortir, ou pour entrer ? » Sans elle, on ouvre un flux dans le mauvais sens, ou l'on expose ce qui ne devait pas l'être.

*Quatrième phrase.* Trois machines redondantes, trois machines qui se partagent la charge ou trois nœuds d'un orchestrateur ? La question est : « si un nœud tombe, que se passe-t-il ? » Sans elle, on croit avoir une redondance que l'on n'a pas.

## 2.6 🔴 FIL ROUGE — décembre 2025 : trois personnes, trois « serveurs »

Amélie reprend les trois nombres, 96, 71 et 118, et demande à chacun : « quand tu dis serveur, tu comptes quoi ? »

L'exploitation de Malik compte 96 *machines*, physiques et virtuelles, qu'elle administre. La comptabilité compte 71 *immobilisations*, c'est-à-dire du matériel acheté et non encore amorti. L'outil de découverte réseau compte 118 *adresses ayant répondu*, ce qui exclut les machines éteintes et celles qui se trouvent hors du segment balayé. Ce dernier nombre réserve d'ailleurs une surprise : 118 adresses ne font pas 118 machines, car un serveur à deux interfaces réseau y figure deux fois.

Trois définitions, trois périmètres, et aucun qui recouvre entièrement les autres. Amélie note : *personne ne s'est trompé. Nous avons trois réponses à trois questions différentes, et nous n'avions posé aucune des trois.* Il est décidé d'écrire ce que le mot désigne avant tout comptage.

## Synthèse mentale du chapitre 2

Trois mots portent l'essentiel des malentendus : serveur, application, service. Chacun désigne au moins trois choses selon qui parle. Une machine peut porter trois serveurs, et un serveur être réparti sur trois machines ; devant un nombre, il faut donc toujours demander s'il compte des machines, des logiciels ou des services.

Douze termes suffisent pour lire un schéma, et le plus utile est le point de rupture. Quelques protocoles suffisent à classer un flux dans l'une des trois familles. Enfin, le flux de dépendance n'a pas de nom courant, et cette absence contribue à le rendre invisible.

**Questions de vérification**

1. Quelqu'un vous annonce un nombre de serveurs. Quelle question posez-vous, et pourquoi n'est-ce pas une question de comptage ?
2. « Mets l'application derrière le proxy. » Pourquoi cette phrase est-elle dangereuse, et que demandez-vous ?
3. Pourquoi l'absence de terme courant pour « flux de dépendance » a-t-elle un effet concret sur les schémas ?
