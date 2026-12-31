---
title: Annexe A — Glossaire
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

**Actif éphémère** : composant dont la durée de vie est plus courte que l'intervalle entre deux inventaires, comme un conteneur. (Chapitre 41)

**Active Directory** : service d'annuaire de Microsoft, très répandu en entreprise. Le cours s'en sert pour rendre le concept concret ; ses propriétés ne sont pas celles de tous les annuaires. (Chapitre 16)

**Adresse** : identifiant d'une machine sur le réseau. Elle peut changer, être réattribuée et, derrière une traduction, ne pas désigner l'origine réelle. (Préambule)

**Annuaire** : composant qui détient les identités, les groupes et des règles. (Chapitre 16)

**Arbitrage** : choix entre deux contraintes contradictoires. Toute architecture en est faite. (Chapitre 1)

**Bastion** (serveur de rebond) : point de passage unique et journalisé des accès d'administration. Il ne remplace pas un poste d'administration dédié. (Chapitre 27)

**Bordure** : zone de contact avec l'extérieur, où se trouvent les pare-feu et les accès distants. (Chapitre 5)

**Broker de messages** (courtier) : composant qui porte des messages entre un producteur et un consommateur. Il découple leur disponibilité et devient ce dont tout dépend. (Chapitre 42)

**Chemin d'administration** : voie par laquelle on pilote un système. Elle est plus puissante que ce qu'elle administre. (Chapitre 27)

**Classes 0, 1 et 2** : dans les recommandations de l'ANSSI, trois degrés d'isolement d'un système, de celui qui est relié à Internet à celui qui en est physiquement séparé. (Chapitre 25 bis)

**Compromis** : arbitrage assumé et écrit. S'il n'est pas écrit, il est subi. (Chapitre 46)

**Contrainte** : l'une des six forces qui produisent une architecture, à savoir la disponibilité, la performance, le coût, la sécurité, la conformité et l'histoire. (Chapitre 1)

**Dégradation** : état où le service fonctionne en partie. À distinguer de l'arrêt et de la cécité. (Chapitre 35)

**DHCP** (attribution d'adresses) : service qui donne à une machine son adresse et toute sa configuration réseau, pour une durée limitée. (Chapitre 15)

**Diode** : équipement qui ne laisse passer l'information que dans un sens, par construction physique. (Chapitre 25 bis)

**DMZ** (zone démilitarisée) : zone où l'on place ce qui doit être joignable de l'extérieur, en supposant que ce sera compromis. Sa seconde frontière la définit. (Chapitre 25)

**DNS** (résolution de noms) : traduction d'un nom en adresse. Sa panne est l'une des plus déroutantes. (Chapitre 14)

**Double pile** : coexistence d'IPv4 et d'IPv6 sur une même machine. Il y a alors deux chemins possibles et deux jeux de règles. (Préambule)

**File d'échecs** : endroit où finissent les messages qu'un consommateur n'arrive pas à traiter. (Chapitre 42)

**Flux de dépendance** : ce sans quoi un service ne peut pas s'établir. Il est rarement dessiné. (Partie V)

**Flux d'exploitation** : ce qui permet d'administrer, d'observer et de restaurer. Sa rupture rend aveugle sans arrêter le service. (Partie V)

**Flux métier** : ce que le service transporte ou traite. C'est en général le seul dessiné. (Partie V)

**Frontière** : ce qu'il faut traverser pour passer d'une zone à une autre. Une frontière qui n'existe que sur le dessin n'en est pas une. (Chapitre 5)

**Idempotence** : propriété d'une opération que l'on peut rejouer sans changer le résultat. (Chapitre 42)

**Kerberos** : protocole d'authentification employé dans un domaine Active Directory. À ne pas confondre avec LDAP, qui sert à interroger l'annuaire. (Chapitre 16)

**LAN** (réseau local) : réseau d'un site, sous votre maîtrise. (Chapitre 24)

**Load balancer** (répartiteur de charge) : composant qui distribue les demandes entre plusieurs exemplaires. Il résout un point de rupture et en crée un autre. (Chapitre 13)

**Masque de sous-réseau** : ce qui définit jusqu'où s'étend le voisinage direct d'une machine. (Préambule)

**NAT** (traduction d'adresses) : mécanisme qui remplace une adresse au passage. L'adresse observée n'est alors plus celle de l'origine. (Préambule)

**Overlay et underlay** : réseau logique construit au-dessus d'un réseau physique. (Chapitre 24)

**Passerelle d'interconnexion** : ensemble des composants et des fonctions par lesquels deux zones de confiance sont autorisées à échanger. Ce n'est pas un équipement. (Chapitre 25)

**Passerelle par défaut** : adresse à laquelle une machine envoie ce qui n'est pas destiné à son sous-réseau. (Préambule)

**PFAI** : plateforme d'accès à Internet du RIE, par laquelle les agents rejoignent Internet. (Chapitre 25 bis)

**PKI** (infrastructure de clés) : ce qui émet, publie et révoque les certificats. (Chapitre 17)

**Point de rupture** : ce qui, en tombant, arrête un service. (Chapitre 2)

**Poste de rebond** : machine réservée à une tâche risquée, comme la navigation, et utilisée à distance depuis un poste mieux protégé. (Chapitre 25 bis)

**Proxy** (serveur mandataire) : composant qui concentre les accès des postes vers l'extérieur. (Chapitre 11)

**Quorum** : règle par laquelle un ensemble distribué décide quelle partie a le droit de continuer quand ses membres ne communiquent plus. (Chapitre 23)

**Réplication** : copie continue vers un autre stockage. Elle protège de la panne, pas de la suppression. (Chapitre 23)

**Reverse proxy** (mandataire inverse) : composant qui reçoit les demandes de l'extérieur à la place des serveurs internes. Il voit le contenu si le chiffrement y est terminé. (Chapitre 12)

**RIE** : réseau interministériel de l'État, qui relie les sites des ministères. Il apporte la connectivité, pas la confiance. (Chapitre 25 bis)

**RPO** : objectif de perte de données, exprimé en temps. (Chapitre 46)

**RTO** : objectif de délai de reprise. À distinguer de la tolérance du métier et du délai réellement mesuré. (Chapitre 46)

**Rupture de flux** : fait, pour un relais, de terminer une connexion et d'en ouvrir une autre, sans jamais laisser les deux extrémités se parler directement. (Chapitres 25 et 25 bis)

**Sas d'échange** : dispositif où un fichier est déposé, analysé, puis retiré depuis l'autre côté. (Chapitre 25 bis)

**Sauvegarde** : copie indépendante, sur un autre support et avec d'autres accès. Elle ne vaut que si l'on a testé la restauration. (Chapitre 23)

**Sédimentation** : empilement de décisions prises à des époques différentes. C'est l'état normal d'un système en service. (Chapitre 4)

**Segment** : ensemble de machines qui se joignent directement, sans traverser d'équipement de routage. (Chapitre 24)

**Sens d'établissement** : qui a pris l'initiative d'une connexion. C'est l'information la plus souvent absente des schémas. (Préambule)

**Service** : ce qui produit une valeur pour l'organisation. Il ne correspond à aucun composant unique. (Chapitre 35)

**Snapshot** (instantané) : état figé à un moment donné, en général sur le même stockage. Il protège d'une erreur récente, pas de la perte du stockage. (Chapitre 23)

**Spine-leaf** : architecture de centre de données où chaque switch de baie est relié à tous les switchs centraux. (Annexe F)

**Split-brain** : situation où deux parties d'un même système, séparées, continuent chacune de leur côté. (Chapitre 23)

**Stockage bloc, fichier, objet** : trois façons d'offrir du stockage, à savoir un disque, un dossier partagé, une adresse à appeler. (Chapitre 23)

**Strate** : couche historique d'une architecture, reconnaissable à ses noms et à ses technologies. (Chapitre 4)

**Switch** (commutateur) : équipement qui relie les machines d'un même segment. (Chapitre 8)

**Terminaison du chiffrement** : point où un flux chiffré est ouvert. Elle détermine qui voit le contenu. (Chapitre 12)

**Trunk** : lien entre deux équipements qui transporte plusieurs VLAN à la fois. (Chapitre 8)

**VLAN** : segment logique, indépendant du câblage. Il sépare, mais ne filtre pas. (Chapitres 8 et 24)

**Vue** : représentation partielle d'un système, qu'elle soit physique, logique, de flux ou de service. (Chapitre 3)

**WAN** (réseau étendu) : réseau qui relie des sites distants, le plus souvent loué à un opérateur. (Chapitre 26)

**Zone** : regroupement de segments qui partagent un même niveau de confiance. (Chapitre 5)
