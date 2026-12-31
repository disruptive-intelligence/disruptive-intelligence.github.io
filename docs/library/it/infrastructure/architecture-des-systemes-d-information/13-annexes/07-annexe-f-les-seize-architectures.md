---
title: Annexe F — Les seize architectures
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

Les quatre premières se trouvent au chapitre 37 : une application interne, un site web public, trois niveaux avec redondance partielle, un système hérité. Voici les douze suivantes. Prenez cinq minutes sur chaque schéma avant de lire le commentaire. Les architectures 5 à 10 prolongent le cours ; les architectures 11 à 16 montrent des contextes précis, et peuvent se lire dans n'importe quel ordre.

## Architecture 5 — La haute disponibilité complète

![Une architecture où chaque composant dessiné est doublé](../../../../assets/architecture-des-systemes-d-information-archi-05-haute-disponibilite.svg){ width="783" }

*Architecture 5.*

*Qu'est-ce qui reste unique ? Contre quoi cette architecture ne protège-t-elle pas ?*

Tout ce qui est dessiné est doublé. Cherchez donc ce qui ne l'est pas : la résolution de noms, l'annuaire, les certificats, qui expireront en même temps sur les deux reverse proxies. Cherchez aussi ce qui est partagé : le site, l'alimentation, la baie de stockage, le lien Internet.

**Ce qu'il fallait observer.** La redondance protège de la panne d'un exemplaire. Elle ne protège ni d'une erreur de configuration, déployée partout à la fois, ni d'un défaut logiciel commun, ni d'une suppression, aussitôt répliquée, ni d'une attaque. Une redondance parfaite n'enlève donc rien à la nécessité d'une sauvegarde. Et son coût n'est pas de deux fois, mais davantage, puisqu'il faut aussi des mécanismes de bascule et des tests.

## Architecture 6 — Le multi-sites

![Un siège et des sites distants reliés entre eux](../../../../assets/architecture-des-systemes-d-information-archi-06-multi-sites.svg){ width="849" }

*Architecture 6.*

*Que reste-t-il si le lien tombe à 9 heures ? Et si la coupure dure trois jours ?*

À 9 heures, les postes déjà allumés ouvrent leurs sessions grâce à l'annuaire local, et accèdent à leurs fichiers. Les applications et Internet sont perdus. Tout semble tenir.

**Ce qu'il fallait observer.** Le DHCP est au siège. Au fil des échéances, les postes perdront leur adresse un par un, et le site s'éteindra lentement sans cause apparente. L'autonomie annoncée est donc partielle et *datée*. La correction est peu coûteuse : un DHCP local. Il fallait seulement y penser avant.

## Architecture 7 — L'hybride

![Un système interne relié à des services en ligne](../../../../assets/architecture-des-systemes-d-information-archi-07-hybride.svg){ width="822" }

*Architecture 7.*

*Quel composant unique relie les deux mondes ? Dans quel sens va le flux du portail ?*

Le composant de synchronisation est unique et discret. S'il s'arrête, rien ne se voit pendant des jours, et les comptes supprimés restent actifs en ligne.

**Ce qu'il fallait observer.** Le portail, exposé dans le cloud, lit les données d'une application restée sur site. C'est un chemin *entrant*, d'un service exposé vers le cœur du système. Le schéma le présente comme un simple échange de données. En sécurité, c'est la première chose à interroger : par où passe-t-il, avec quel compte, et que pourrait atteindre quelqu'un qui contrôlerait le portail ?

## Architecture 8 — L'industrielle

![Un réseau de gestion et un réseau industriel séparés par une zone intermédiaire](../../../../assets/architecture-des-systemes-d-information-archi-08-industrielle.svg){ width="847" }

*Architecture 8.*

*Quel lien contredit la séparation ? Quel chemin contourne la zone intermédiaire ?*

La zone intermédiaire est bien conçue : les mesures remontent vers la gestion, et rien ne semble redescendre.

**Ce qu'il fallait observer.** Deux traits annulent une partie de l'effort. Le poste de supervision ouvre ses sessions auprès de l'annuaire de gestion : une panne ou une compromission de l'annuaire atteint donc la production. Et la télémaintenance arrive directement sur le poste d'ingénierie, le plus sensible de tous. La séparation se juge à son lien le plus permissif, pas à sa belle zone centrale.

## Architecture 9 — Réelle et désordonnée

![Une architecture réelle, avec plusieurs entrées et des liens inattendus](../../../../assets/architecture-des-systemes-d-information-archi-09-reelle-et-desordonnee.svg){ width="647" }

*Architecture 9.*

*Combien y a-t-il d'entrées ? Que se passe-t-il le vendredi ? Qui est ZEUS ?*

C'est ce que l'on trouve en arrivant quelque part. Il y a deux entrées, et non une : le boîtier « provisoire » de 2017 donne sur le réseau de la filiale, lui-même relié au nouveau progiciel. `SRV-WEB3` laisse supposer un web 1 et un web 2, dont on ignore le sort. Deux progiciels se synchronisent, ce qui signale une migration jamais terminée.

**Ce qu'il fallait observer.** Un poste ordinaire, posé sous un bureau, porte un processus comptable. Il n'est ni sauvegardé, ni supervisé, ni inventorié, et quelqu'un l'éteindra un jour pour brancher un chargeur. Quant à `ZEUS`, personne ne sait. La bonne réponse n'est pas un plan de refonte. C'est une liste de trois questions : à quoi sert encore le boîtier de 2017, que fait le poste du vendredi, et qui se souvient de `ZEUS` ?

## Architecture 10 — Le système complet d'HELIOMED

![Le système d'information complet d'HELIOMED, avec les éléments absents du schéma 1.1](../../../../assets/architecture-des-systemes-d-information-archi-10-heliomed-complet.svg){ width="875" }

*Architecture 10.*

*Comparez ce schéma au schéma 1.1. Qu'avez-vous appris ?*

C'est le même système, avec ce que l'on a découvert au fil du cours. Les postes et les nomades sont apparus, comme l'annuaire et la résolution de noms, dont presque tout dépend, l'administration, les prestataires et le site de Nantes. Le trait vers la production porte maintenant une date.

**Ce qu'il fallait observer.** Ce schéma est plus exact, et moins lisible. Il ne remplace pas le schéma 1.1, qui servait à présenter le système à une direction. Il répond à une autre question, pour un autre lecteur. Et il reste incomplet, puisqu'une boîte avoue son ignorance : *nombre inconnu*. C'est peut-être la plus honnête du dessin.

## Architecture 11 — Une PME découpée en VLAN

![Une PME : box, pare-feu, DMZ, switch de cœur, deux switchs d'étage et quatre VLAN](../../../../assets/architecture-des-systemes-d-information-archi-11-pme-vlans.svg){ width="849" }

*Architecture 11.*

*Un visiteur branché au Wi-Fi peut-il atteindre les serveurs ? Quel équipement en décide ?*

Quatre VLAN séparent les postes, les serveurs, les invités et la téléphonie, et le site vitrine a sa DMZ. Un même câble, le *trunk*, transporte tous les VLAN entre les étages et le cœur. Pour trente à cent personnes, c'est une base très convenable, et elle ne demande que du matériel courant.

**Ce qu'il fallait observer.** Le switch de cœur porte le symbole d'un routeur : il sait faire passer le trafic d'un VLAN à l'autre. S'il le fait, ce trafic ne remonte jamais au pare-feu. Les VLAN existent alors sur le papier, et un visiteur peut joindre les serveurs sans qu'aucune règle ne s'applique. Tout dépend donc d'une question absente du dessin : *qui route entre les VLAN ?* Si c'est le pare-feu, il filtre. Si c'est le switch, il faut y écrire des règles, et quelqu'un doit penser à le faire.

## Architecture 12 — Le campus en trois couches

![Un campus : une couche cœur doublée, une couche distribution, une couche accès dans deux bâtiments](../../../../assets/architecture-des-systemes-d-information-archi-12-campus-trois-couches.svg){ width="822" }

*Architecture 12.*

*Que perd-on si Distrib. 1 tombe ? Et si le switch de l'étage 1 tombe ?*

C'est le modèle classique des grands sites : hôpital, université, siège social. L'**accès** raccorde les équipements. La **distribution** route et filtre pour un bâtiment. Le **cœur** relie les bâtiments entre eux, le plus vite possible, et ne fait rien d'autre. Chaque switch d'étage est relié à deux switchs de distribution, et chacun de ceux-ci aux deux cœurs.

**Ce qu'il fallait observer.** La redondance s'arrête à l'accès. Un switch de distribution peut tomber sans que personne ne le remarque. Un switch d'étage, lui, emporte tout son étage : les postes n'ont qu'un câble. C'est presque toujours un choix raisonnable, puisqu'un étage peut attendre deux heures. Mais une borne Wi-Fi ou une caméra de sûreté n'attend pas forcément autant qu'un bureau. Notez aussi que tant de liens croisés forment des boucles, qu'un protocole doit neutraliser, comme on l'a vu au [§8.6](../02-partie-ii-les-composants-d-infrastructure/02-chapitre-8-le-switch-commutateur.md#86-sil-disparait).

## Architecture 13 — Le centre de données en spine-leaf

![Un centre de données spine-leaf : deux spines reliés à quatre leafs, un par baie](../../../../assets/architecture-des-systemes-d-information-archi-13-spine-leaf.svg){ width="796" }

*Architecture 13.*

*Combien d'équipements sépare deux machines situées dans deux baies différentes ? Que manque-t-il pour que la perte d'un leaf soit indolore ?*

Le modèle en trois couches a été pensé pour des utilisateurs qui vont vers des serveurs. Dans un centre de données moderne, l'essentiel du trafic circule entre serveurs. Le **spine-leaf** y répond : chaque baie a son switch, le *leaf*, et chaque leaf est relié à tous les *spines*. Deux machines de baies différentes sont donc toujours à la même distance : un leaf, un spine, un leaf. Pour plus de débit, on ajoute un spine.

**Ce qu'il fallait observer.** Aucun lien ne relie les leafs entre eux, ni les spines entre eux. Ce n'est pas un oubli, c'est ce qui rend le délai constant. En revanche, chaque hyperviseur du dessin n'est relié qu'à un seul leaf : la perte de ce leaf isole toute la baie. En pratique, on installe deux leafs par baie. Remarquez enfin la place du pare-feu, au bord. Le trafic entre deux machines virtuelles ne le croise pas, et c'est précisément le trafic majoritaire. C'est là que l'on rencontre l'overlay et la microsegmentation du chapitre 24.

## Architecture 14 — Une administration raccordée au RIE

![Une administration : système usuel, passerelle, système sensible à part, raccordement au RIE et à la plateforme d'accès à Internet](../../../../assets/architecture-des-systemes-d-information-archi-14-administration-et-rie.svg){ width="875" }

*Architecture 14.*

*Par où passe un agent qui consulte un site web ? Le poste dédié a-t-il Internet ? Par où entre un agent en déplacement ?*

C'est une architecture composée pour l'exercice, et non celle d'une administration réelle. Un agent du système usuel traverse le pare-feu interne, le proxy, le pare-feu externe, le réseau de l'État, puis la plateforme d'accès à Internet : c'est le trajet du [§25 bis.3](../04-partie-iv-les-reseaux-et-les-zones/03-chapitre-25-bis-l-interconnexion-le-rie-et-l-acces.md#25-bis3-le-trajet-dune-page-web-pas-a-pas). Le poste dédié du système sensible n'a aucun chemin vers le web. Il échange des fichiers avec le sas, et rien d'autre.

**Ce qu'il fallait observer.** Trois points. Le système sensible *initie* la liaison vers le sas ; si la flèche était dans l'autre sens, le système usuel pourrait l'atteindre. L'agent nomade n'entre pas par la passerelle web, mais par un accès chiffré qui aboutit au pare-feu externe : est-il ensuite filtré comme un poste interne, ou mieux ? Enfin, l'administration est raccordée au cœur du système usuel. Rien ne dit comment on administre la passerelle elle-même, alors que c'est l'équipement le plus exposé.

## Architecture 15 — L'hôpital

![Un hôpital : soins, biomédical, bâtiment, invités et télémaintenance autour d'un cœur de réseau](../../../../assets/architecture-des-systemes-d-information-archi-15-hopital.svg){ width="875" }

*Architecture 15.*

*Quels équipements ne pourrez-vous pas mettre à jour ? Lesquels ne pouvez-vous pas arrêter ? Qui entre par la télémaintenance ?*

Un hôpital réunit dans un même bâtiment à peu près tout ce que ce cours a séparé : de la bureautique, un système industriel, un accueil du public, des tiers permanents et des données de santé. Les scanners sont livrés avec leur système, certifiés ainsi par le constructeur, et restent en service bien plus longtemps qu'un poste.

**Ce qu'il fallait observer.** Tout converge vers un même cœur. La segmentation est dessinée, avec des zones bien nommées, mais aucun équipement de filtrage ne figure entre elles : le pare-feu n'est qu'au bord. Un poste de soins peut-il parler à un scanner ? Le schéma ne le dit pas, et c'est la première question. Deux points sont en revanche bien conçus : la télémaintenance passe par un bastion, et le Wi-Fi des patients ne va que vers Internet. Demandez enfin comment on soigne quand le cœur est arrêté. La réponse est une procédure papier, et elle doit avoir été répétée.

## Architecture 16 — Le commerce en ligne

![Un site marchand : CDN, load balancer, deux zones de disponibilité, base répliquée, file de commandes et paiement par un tiers](../../../../assets/architecture-des-systemes-d-information-archi-16-commerce-en-ligne.svg){ width="821" }

*Architecture 16.*

*Que se passe-t-il un jour de soldes si la logistique est arrêtée ? Et si la zone de disponibilité A disparaît ? Où sont les numéros de carte ?*

Le CDN absorbe les visites, le load balancer répartit entre deux zones, et les commandes sont déposées dans une file. Si la logistique s'arrête, les commandes s'accumulent et seront traitées plus tard : le client ne voit rien. C'est l'intérêt de l'asynchrone, vu au [chapitre 42](../07-partie-vii-les-architectures-modernes/04-chapitre-42-microservices-fonctions-et-services-en.md).

**Ce qu'il fallait observer.** Les deux boutiques écrivent dans la même base primaire ; celle de la zone B lit aussi la copie placée à côté d'elle. Si la zone A disparaît, la boutique de la zone B tourne toujours, mais il faut d'abord promouvoir la base de secours : *qui décide, et en combien de temps ?* Remarquez ensuite que seule la boutique B alimente la file. Est-ce un raccourci du dessin, ou une vraie dépendance ? C'est exactement le genre de question qu'un schéma doit provoquer. Quant au paiement, le client le règle chez le prestataire. Les numéros de carte n'entrent jamais dans ce système, et c'est la meilleure protection qui soit : on ne peut pas perdre ce que l'on ne détient pas.

## 🔬 Mini-lab 15 — Monter l'architecture 11 dans Packet Tracer

Les schémas de ce cours reprennent les conventions visuelles des outils de simulation réseau. L'un d'eux, Cisco Packet Tracer, est gratuit pour qui s'inscrit sur la plateforme de formation du constructeur. L'objectif n'est pas d'apprendre une syntaxe : c'est de *voir* ce qu'un VLAN sépare et ce qu'il ne sépare pas. Comptez deux heures. Les commandes se trouvent dans la documentation de l'outil ; notez ici ce que vous cherchez à obtenir.

**Le matériel à poser.** Un routeur, qui jouera la box et le pare-feu ; un switch de niveau 3 pour le cœur ; deux switchs de niveau 2 pour les étages ; trois postes ; deux serveurs ; une borne Wi-Fi et un portable.

| VLAN | Contenu | Doit joindre | Ne doit pas joindre |
|---|---|---|---|
| 10, postes | Deux postes | Les serveurs, Internet | — |
| 20, serveurs | Annuaire et fichiers | — | Internet en direct |
| 30, invités | Borne et portable | Internet | Les postes, les serveurs |
| 40, téléphonie | Un poste, qui joue le téléphone | Les serveurs | Les invités |

Avancez par étapes, et vérifiez chacune avant la suivante.

1. Placez deux postes dans le même VLAN, sur deux switchs différents. Ils se joignent si le lien entre les switchs est un trunk. Transformez-le en lien d'accès : que se passe-t-il ?
2. Placez un poste et un serveur dans deux VLAN. Ils ne se joignent pas, et c'est normal : rien ne route encore.
3. Activez le routage sur le switch de cœur. Tout le monde joint tout le monde, *y compris le visiteur*. Prenez une capture : c'est l'erreur de l'architecture 11.
4. Ajoutez les règles qui isolent les invités. Vérifiez qu'ils atteignent encore Internet.
5. Passez en mode simulation et suivez un message du portable vers un serveur. À quel équipement s'arrête-t-il ?
6. Débranchez le trunk du second étage. Notez ce qui tombe, puis comparez avec ce que vous aviez prévu.

**Ce qu'il faut retenir.** À l'étape 3, l'architecture *paraît* segmentée : quatre VLAN, quatre couleurs. Elle ne l'est pas. Le découpage crée les zones, seul le filtrage crée la frontière.
