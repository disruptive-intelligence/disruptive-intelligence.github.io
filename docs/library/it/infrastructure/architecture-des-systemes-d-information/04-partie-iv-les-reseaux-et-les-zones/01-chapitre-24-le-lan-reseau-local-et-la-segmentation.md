---
title: Chapitre 24 — Le LAN (réseau local) et la segmentation
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

## 24.1 Le segment, unité de base

Un segment est un ensemble de machines qui se joignent directement, sans traverser d'équipement de routage. La règle de lecture se formule ainsi :

> **Placer deux systèmes dans un même segment ne crée entre eux aucune frontière de filtrage.** S'ils sont isolés l'un de l'autre, c'est par un autre mécanisme, et le schéma ne le montre pas.

![Un switch porte trois VLAN et les relie au pare-feu par un lien trunk](../../../../assets/architecture-des-systemes-d-information-ch24-vlans-et-routage.svg){ width="815" }

*Trois VLAN sur un même switch. Tout échange entre eux remonte jusqu'au pare-feu.*

Sur ce schéma, deux postes du VLAN 10 se parlent à travers le switch, sans que le pare-feu en sache rien. Un poste qui ouvre un fichier du VLAN 20 fait au contraire un aller-retour par le pare-feu, qui applique ses règles. Et le visiteur du VLAN 30 n'atteint les serveurs que si une règle l'y autorise. Attention à une variante très répandue, où c'est le switch qui route entre les VLAN : le pare-feu ne voit alors plus rien. L'architecture 11 de l'[annexe F](../13-annexes/07-annexe-f-les-seize-architectures.md) la met en scène.

Ces mécanismes existent. Un *pare-feu local*, sur chaque machine, peut refuser les connexions des voisines ; il faut le déployer et le maintenir partout. L'*isolation de ports*, sur le switch, empêche deux prises de se parler ; elle demande une configuration réseau fine. Le *contrôle d'accès au réseau* décide à la connexion ; c'est un composant de plus, avec ses exceptions. La *microsegmentation* applique une politique à chaque machine ; c'est un système complet à exploiter.

La conséquence est à retenir. Un pare-feu entre deux zones ne dit rien des échanges *à l'intérieur* de chaque zone. Sans l'un de ces mécanismes, une compromission dans un segment de six cents postes atteint les autres sans jamais traverser la frontière dessinée. La question n'est donc pas « sont-ils isolés ? », mais « par quel mécanisme le seraient-ils ? ».

## 24.2 Segmenter, et jusqu'où

On peut découper de plusieurs façons. Par **fonction**, en séparant les postes, les serveurs et l'impression : le coût est faible, et cela se justifie presque toujours. Par **sensibilité**, en séparant la production, la recette et le développement : cela s'impose dès qu'un environnement contient des données réelles. Par **service métier**, quand les conséquences d'une propagation diffèrent fortement d'une application à l'autre ; le coût devient sensible. Par **poste**, avec une isolation totale : c'est très exigeant, et irréaliste sans outillage dédié.

### Contrainte et coût — la segmentation fine

Segmenter finement limite la propagation d'une attaque, applique des règles par population et démontre un cloisonnement. En échange, il faut ouvrir, documenter et maintenir des dizaines de flux, et le diagnostic s'allonge. Le plus grave est ailleurs : si l'ouverture d'un flux demande trois semaines, les équipes trouveront d'autres chemins. En dix-huit mois, on verra apparaître des machines à double interface, des comptes partagés et des règles « temporaires ». Une segmentation contournée protège moins qu'une segmentation absente, parce que l'on croit qu'elle protège.

## 24.3 Le coût réel d'une segmentation, chiffré

Avant de segmenter, on oublie souvent d'évaluer le travail. Prenons un parc que l'on veut passer de deux à six zones. Les ordres de grandeur ci-dessous sont indicatifs, mais les étapes sont toujours les mêmes.

1. **Recenser les flux existants**, ce qui prend de deux à quatre semaines.
2. **Les documenter et les valider** : chaque flux a un demandeur, qu'il faut retrouver.
3. **Écrire les règles**, entre cinquante et trois cents selon le parc.
4. **Basculer** par lots, en prévoyant des retours arrière.
5. **Traiter les flux oubliés**, l'étape la plus longue, car on ne les découvre qu'en les coupant.
6. **Maintenir**, puisque chaque projet ajoutera des flux.

La cinquième étape fait échouer beaucoup de projets. La méthode la plus sûre consiste à observer d'abord et à filtrer ensuite : on laisse passer pendant plusieurs semaines, en journalisant ce qui serait bloqué, avant d'appliquer la moindre règle.

### Scénario — la segmentation casse un flux que personne ne connaissait

Trois semaines après la segmentation, une facturation mensuelle échoue. On cherche un défaut applicatif. En réalité, un flux mensuel entre deux serveurs, jamais documenté, a été coupé par une règle. Le schéma aurait dû montrer les flux périodiques, qui n'apparaissent dans aucune observation courte.

Les flux périodiques sont l'angle mort de toute observation. Un flux trimestriel ne se verra pas dans deux semaines de journaux. Il faut donc observer au moins un cycle métier complet, un mois ou parfois un trimestre, et interroger les métiers sur les traitements de fin de mois et de fin d'année.

### À reconnaître — VXLAN et EVPN

Dans un grand environnement virtualisé, on veut qu'une machine garde son segment logique quel que soit l'hôte où elle s'exécute, y compris après un déplacement vers une autre baie ou une autre salle. Le découpage physique du réseau ne le permet pas naturellement. La solution consiste à construire des réseaux logiques *par-dessus* un réseau IP existant.

![Un réseau logique overlay construit au-dessus d'un réseau physique underlay](../../../../assets/architecture-des-systemes-d-information-ch24-overlay-et-underlay.svg){ width="690" }

*L'overlay relie les machines virtuelles ; l'underlay transporte.*

Cinq mots sont à reconnaître. L'**underlay** est le réseau physique qui transporte. L'**overlay** est le réseau logique construit au-dessus. **VXLAN** est le mécanisme d'encapsulation. Un **VTEP** est le point où elle commence et se termine. **EVPN** est un mécanisme de contrôle, fréquemment employé pour distribuer les informations nécessaires.

En lecture, deux machines du même segment peuvent donc se trouver dans deux salles différentes. Le schéma logique et le schéma physique divergent radicalement. Le diagnostic devient plus difficile, car une panne peut venir de l'un ou de l'autre avec des symptômes semblables. Et un point de sécurité est souvent oublié : étendre un segment entre deux salles étend aussi ce qui peut s'y propager. Quand on vous dit « on étend le VLAN entre les deux salles », c'est la remarque à faire.

## 24.4 L'accès sans fil

Quand les postes figurent sur un schéma, ils sont reliés par un trait, comme s'ils étaient tous câblés. Beaucoup ne le sont plus depuis longtemps.

### Le chemin d'un poste sans fil

![Le chemin d'un poste en Wi-Fi, de la borne à son segment réseau](../../../../assets/architecture-des-systemes-d-information-ch24-chemin-sans-fil.svg){ width="853" }

*Le parcours d'un poste sans fil jusqu'à son segment.*

Les étapes 2 et 3 sont invisibles sur presque tous les schémas, et ce sont elles qui décident de tout.

### La question qui structure la lecture

> **Le Wi-Fi est-il un réseau distinct, ou seulement une autre manière d'entrer dans le même segment ?**

Trois réponses existent, et elles décrivent trois architectures.

**A. Le Wi-Fi est une porte sur le segment interne.** Le poste sans fil arrive dans le même segment que les postes câblés. C'est simple, mais les murs du bâtiment ne protègent plus rien : quiconque obtient la clé est dans le réseau interne.

**B. Le Wi-Fi est un segment à part, filtré vers l'intérieur.** Une frontière existe, et l'on peut restreindre ce que le sans-fil atteint. C'est un bon compromis dans la plupart des cas.

**C. Le Wi-Fi est traité comme l'extérieur.** Le poste ne tire aucun privilège de sa présence dans le bâtiment et revient par le même chemin qu'un poste nomade. C'est cohérent et exigeant, puisque l'accès sécurisé devient obligatoire pour tous.

Le premier modèle est fréquent, et rarement assumé comme un choix. Il transforme une clé partagée en entrée directe sur le réseau interne. Le pare-feu du périmètre n'y peut rien, car l'entrée se fait derrière lui.

### Les réseaux multiples, et ce qu'ils ne garantissent pas

Une même infrastructure porte en général plusieurs réseaux annoncés. Le réseau d'*entreprise* accueille des postes gérés. Le réseau *invités*, ouvert à tous avec un code, ne devrait mener qu'à Internet. Le réseau des *appareils* reçoit les imprimantes et les capteurs, et devrait aboutir dans un segment très restreint. Le réseau *personnel*, pour les téléphones des salariés, est souvent confondu avec celui des invités : il faut trancher.

Mais deux réseaux annoncés séparément ne sont pas nécessairement deux segments. La séparation visible pour l'utilisateur ne dit rien de la séparation réelle. Demandez donc : *ces réseaux aboutissent-ils dans des segments différents, et qu'est-ce qui filtre entre eux ?*

### Les deux façons d'autoriser un poste

Avec une **clé partagée**, tous les postes connaissent le même secret. Un départ n'invalide rien, la clé circule, et les journaux ne contiennent aucune identité individuelle. Avec une **authentification individuelle**, le poste ou l'utilisateur est vérifié auprès d'un service, souvent relié à l'annuaire. Chaque connexion porte une identité. L'ANSSI recommande cette seconde méthode, avec des certificats, pour un réseau professionnel[^c24-wifi].

Elle crée cependant une dépendance peu anticipée : si le service d'authentification est indisponible, les postes sans fil ne rejoignent plus le réseau du tout. C'est un flux de dépendance de plus, et il précède même l'ouverture de session.

### Scénario — le sans-fil ne fonctionne plus, le câblé oui

Les postes câblés fonctionnent, aucun poste sans fil ne se connecte. On accuse les points d'accès. En réalité, l'authentification sans fil s'appuie sur un service indisponible. Le schéma aurait dû montrer lequel. Un signe permet de le reconnaître : les postes déjà connectés le restent, seules les nouvelles connexions échouent.

### Scénario — un visiteur atteint un serveur interne

Un audit montre qu'un poste du réseau invités joint un serveur de fichiers. On croit à une erreur sur un point d'accès. En réalité, les deux réseaux annoncés aboutissent dans le même segment. Il fallait un segment par usage, avec un filtrage explicite entre eux.

### Contrainte et coût — le sans-fil

Le sans-fil connecte des postes sans câblage, mais crée une entrée qui contourne le périmètre physique. Authentifier individuellement ajoute une dépendance. Séparer les usages demande autant de segments et de règles, sans quoi la séparation est décorative. Couvrir un site exige de nombreux équipements à corriger et à surveiller.

### Trois tailles — le sans-fil

Atelier Martin a un point d'accès, une clé partagée et le même segment que les postes câblés, sans avoir conscience qu'il s'agit d'un choix. HELIOMED annonce trois réseaux, authentifie individuellement et filtre le sans-fil vers l'intérieur. Novaris a des contrôleurs redondés par région et quatre usages séparés, parce que ses magasins accueillent du public et que le réseau invités doit être totalement disjoint.

### Vocabulaire de réunion — le sans-fil

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a un SSID invités » | Un réseau séparé est annoncé | Aboutit-il dans un segment distinct ? |
| « Le Wi-Fi est en 802.1X » | L'authentification est individuelle | Contre quoi ? Que se passe-t-il si ce service tombe ? |
| « C'est le même réseau que le filaire » | Le modèle A | Les murs ne protègent plus rien |
| « On a changé la clé » | La clé est partagée | Combien de fois en cinq ans ? Qui la connaît ? |
| « Les AP sont gérés par un contrôleur » | La configuration est centralisée | Le contrôleur est-il un point de rupture ? |

### À reconnaître — le NAC

Le **NAC**, ou contrôle d'accès au réseau, répond à une question que beaucoup de réseaux ne posent jamais : *qui décide qu'un équipement a le droit d'entrer ?* Par défaut, un câble branché fonctionne. Un poste inconnu obtient une adresse et se retrouve dans le segment. Le NAC insère une décision avant l'accès.

![Un équipement contrôlé par le NAC, puis placé dans le segment qui lui correspond](../../../../assets/architecture-des-systemes-d-information-ch24-nac.svg){ width="756" }

*Le NAC décide avant l'accès, et choisit le segment.*

Il ne fait donc pas qu'autoriser ou refuser : il place le terminal dans un segment selon ce qu'il est. C'est une segmentation dynamique, souvent fondée sur le protocole **802.1X**.

Le projet est long, car il faut d'abord savoir ce qui se connecte : imprimantes, capteurs, équipements industriels, prestataires. Des exceptions sont inévitables pour les appareils qui ne savent pas s'authentifier. Souvent, elles reposent sur l'adresse matérielle, qui se falsifie facilement. Il faut enfin décider du mode dégradé : si le NAC tombe, laisse-t-on tout entrer, ou plus rien ?

Quand on vous dit « on a du NAC », demandez s'il couvre tout le parc ou seulement le sans-fil. Le réseau filaire est souvent laissé de côté.

## 24.5 Trois architectures de segmentation

**Deux zones**, postes d'un côté et serveurs de l'autre : c'est simple, avec une seule frontière à tenir, mais la compromission d'un poste peut atteindre tous les postes. Une **segmentation par fonction** sépare postes, serveurs, impression, administration et industriel : c'est le modèle courant, avec un bon rapport entre l'effet et le coût. La **microsegmentation** donne à chaque machine sa propre politique : la propagation devient très difficile, au prix d'un système complet à exploiter et d'une connaissance totale des flux.

Ce qui fait passer du premier modèle au deuxième, c'est la présence d'éléments dont la compromission aurait des conséquences très différentes : un automate, un serveur de sauvegarde, un poste d'administration. Quant au troisième, ce n'est pas une version améliorée du deuxième. C'est un changement de nature, car il suppose de connaître tous les flux, en permanence. Une organisation qui n'a pas réussi le deuxième aura peu de chances de réussir le troisième.

### Trois tailles — la segmentation

| | Atelier Martin | HELIOMED | Novaris |
|---|---|---|---|
| Segments | 2 : bureautique et atelier, sur le papier | 9 | Plusieurs centaines |
| Ce qui les justifie | La séparation entre l'atelier et les bureaux | Postes par site, serveurs, DMZ, administration, industriel, recette | Le cloisonnement par entité après acquisitions, et les usages |

Novaris n'a pas des centaines de segments parce qu'elle est grande. Elle en a parce que sept acquisitions ont apporté sept plans d'adressage qui n'ont jamais été rationalisés. Quant à Atelier Martin, le [§28.6](06-chapitre-28-le-reseau-industriel.md#286-ce-quon-peut-faire-et-ce-quon-ne-peut-pas) montrera que sa séparation n'est pas ce que l'on croit.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est segmenté » | Plusieurs zones existent | Combien ? Et à l'intérieur de chacune ? |
| « On a un VLAN par service » | La segmentation logique est fine | Entre les VLAN, est-ce filtré ou seulement routé ? |
| « On va tout ouvrir en attendant » | Une règle large, temporaire | Quelle date de fin ? |
| « Ça marchait avant » | Un flux a été coupé | Un flux périodique ? |

[^c24-wifi]: ANSSI, *Recommandations de sécurité relatives aux réseaux Wi-Fi*. https://messervices.cyber.gouv.fr/guides/securiser-les-acces-wi-fi
