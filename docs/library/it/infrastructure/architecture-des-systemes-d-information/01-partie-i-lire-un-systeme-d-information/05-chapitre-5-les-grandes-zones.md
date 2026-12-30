---
title: Chapitre 5 — Les grandes zones
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

## 5.1 Pourquoi on sépare

Le principe est unique :

> **On sépare ce qui n'a pas le même niveau de confiance, ni les mêmes conséquences en cas de compromission.**

Le reste, c'est-à-dire les noms, les technologies et le nombre de zones, en découle largement.

### Contrainte et coût — la segmentation

Séparer apporte quatre choses. On limite la propagation d'une compromission. On contrôle ce qui traverse une frontière. On peut appliquer des règles différentes selon la sensibilité. On peut enfin démontrer un cloisonnement lors d'un audit.

En face, il y a un prix. Il faut ouvrir, documenter et maintenir des flux. Le dépannage devient plus difficile, avec sa question éternelle : « ça ne passe pas, mais où ? ». La complexité grandit avec le nombre de zones. Et surtout, une segmentation trop pénible provoque des contournements : un compte partagé, un flux ouvert « temporairement », une machine à cheval sur deux zones.

Ce dernier point est le plus mal anticipé. Une zone contournée est pire qu'une zone absente, parce que l'on croit qu'elle protège.

## 5.2 Les six zones de référence

On retrouve, dans la plupart des architectures, tout ou partie de six zones. Le schéma ci-dessous, que nous appellerons le schéma 5.1, les empile de la moins fiable à la plus sensible, avec l'industriel à part.

```mermaid
flowchart TB
  E["EXTÉRIEUR<br/>Internet, partenaires, mobilité<br/>confiance : aucune"]
  B["BORDURE<br/>pare-feu, accès distant, publication<br/>filtre ce qui traverse"]
  D["ZONE DÉMILITARISÉE<br/>ce qui est exposé volontairement<br/>confiance : faible"]
  I["INTERNE<br/>postes, serveurs métier, données<br/>confiance : moyenne"]
  A["ADMINISTRATION<br/>ce qui pilote tout le reste<br/>confiance : maximale requise, rarement dessinée"]
  X["INDUSTRIEL OU SPÉCIFIQUE<br/>contraintes inversées<br/>règles à part"]
  E --> B --> D --> I
  A -.pilote.-> B
  A -.pilote.-> D
  A -.pilote.-> I
  I --- X
```


L'**extérieur** regroupe ce que l'on ne maîtrise pas ; on ne lui accorde aucune confiance et l'on ne fait aucune hypothèse à son sujet. La **bordure** contient les pare-feu et les passerelles d'accès distant : elle est exposée par conception, et le [chapitre 10](../02-partie-ii-les-composants-d-infrastructure/04-chapitre-10-le-pare-feu.md) montrera pourquoi ce point est devenu si sensible. La **zone démilitarisée** accueille ce qui doit être joignable de l'extérieur ; on la conçoit en supposant qu'elle sera compromise un jour. La zone **interne** rassemble les postes, les serveurs et les données : c'est le plus grand volume et la plus grande valeur.

La zone d'**administration** réunit les postes d'administration, les consoles et les outils d'automatisation. Sa compromission donne tout le reste. C'est la plus importante et la moins dessinée, et le [chapitre 27](../04-partie-iv-les-reseaux-et-les-zones/04-chapitre-27-le-reseau-d-administration.md) lui est consacré. La zone **industrielle**, enfin, obéit à des priorités inversées : on y protège d'abord la continuité physique, comme l'expliquera le [chapitre 28](../04-partie-iv-les-reseaux-et-les-zones/05-chapitre-28-le-reseau-industriel.md).

## 5.3 Ce qui définit une frontière

Une zone ne se définit pas par un trait sur un schéma, mais par ce qu'il faut traverser pour y entrer. Toutes les frontières ne se valent pas.

| Type de frontière | Ce qui la matérialise | Force | Ce qui la contourne |
|---|---|---|---|
| **Physique** | Des réseaux distincts, sans lien | Maximale, et rare | Un support amovible, un portable branché tour à tour sur les deux |
| **Filtrage** | Un pare-feu entre deux segments | Forte, si les règles sont fines | Une règle trop large, un chemin oublié |
| **Segmentation logique** | Des segments distincts, routés | Moyenne, dépend du routage | Une route ajoutée sans filtrage |
| **Applicative** | Un mandataire inverse, une passerelle | Forte sur un protocole, nulle sur les autres | Tout ce qui n'emprunte pas ce protocole |
| **Déclarative** | « C'est la DMZ », sans mécanisme | Nulle | Il n'y a rien à contourner |

La dernière ligne est un piège de lecture très répandu. Sur beaucoup de schémas, une zone est dessinée sans qu'aucun mécanisme ne la matérialise. Devant toute frontière, demandez : *qu'est-ce qui empêche de passer ?*

Reprenez le schéma 1.1. La zone démilitarisée est protégée par des pare-feu en haut, mais rien n'est dessiné entre elle et le réseau interne. Soit la frontière existe et n'est pas représentée, soit elle n'existe pas. Le schéma ne permet pas de trancher, et c'est l'une des questions les plus importantes qu'on puisse lui poser.

## 5.4 Les composants à cheval

Le cas le plus intéressant, en lecture, est celui du composant qui appartient à deux zones. Un *mandataire inverse* reçoit de l'extérieur et appelle l'intérieur : c'est sa fonction. Un *serveur de sauvegarde* atteint toutes les zones. Un *poste d'administration* en pilote plusieurs. Un *serveur à deux interfaces réseau* est souvent un contournement historique, à interroger systématiquement. Un *portable d'intervenant*, enfin, se branche successivement sur deux réseaux et forme un pont différé dans le temps, que l'on retrouvera au §28.5.

La règle de lecture est simple : un composant à cheval sur deux zones est soit une frontière assumée, soit une brèche. On les distingue en demandant si c'était voulu.

La sauvegarde mérite une remarque à part. C'est l'un des composants les plus transverses d'une architecture : elle atteint tout, pour tout copier. Sa compromission peut donner accès à l'ensemble des données de l'organisation sans que l'attaquant ait touché un seul serveur de production. Pourtant, on la trouve rarement dans la zone d'administration. Les groupes de rançonneurs le savent, et s'en prennent régulièrement aux serveurs de sauvegarde avant de chiffrer le reste.

### À reconnaître — les architectures de calcul intensif

Certaines architectures sont construites pour des calculs massifs et parallèles : simulation, recherche, modélisation, entraînement de modèles d'intelligence artificielle. Elles diffèrent d'un système de gestion sur presque tous les points.

Un système de gestion cherche la disponibilité, la cohérence et la sécurité. Son unité de travail est la transaction, son réseau relie des services, et son arrêt est un incident. Un système de calcul intensif cherche le débit de calcul, la vitesse des échanges entre machines et le débit de stockage. Son unité de travail est une tâche que l'on soumet et qui dure des heures ou des jours. Son réseau relie des nœuds qui calculent ensemble, et le délai entre eux conditionne le résultat. S'il s'arrête, c'est une file d'attente qui s'allonge.

Ce qu'il faut en retenir : une zone de calcul obéit à d'autres priorités, comme le réseau industriel du chapitre 28. Lui appliquer sans discernement les règles du système de gestion produit les mêmes blocages, mais l'oublier dans le plan de sécurité est tout aussi risqué, car elle manipule souvent des données de grande valeur. Quand on vous dit « c'est sur le cluster de calcul », demandez qui l'administre et quels flux le relient au reste.

## 5.5 Combien de zones, et pourquoi

Faut-il six zones ? La question revient à chaque projet.

Deux zones, l'intérieur et l'extérieur, suffisent quand aucun service n'est publié et qu'aucun équipement n'est à part ; cela ne coûte presque rien. Une troisième, la zone démilitarisée, se justifie dès qu'un service est publié, et demande deux jeux de règles. Une quatrième, l'administration, se justifie quand des administrateurs sont distincts des utilisateurs ; elle suppose des postes dédiés. Une cinquième, industrielle ou spécifique, répond à un environnement aux contraintes inversées, auquel il faut donner une autonomie. Au-delà, des entités, des sensibilités ou des obligations distinctes peuvent en demander davantage, mais la complexité croît vite.

Le principe de la contrainte s'applique pleinement. Le nombre de zones ne se déduit pas de la taille. Il se déduit du nombre de niveaux de confiance *réellement* différents. Une organisation de deux mille personnes avec un seul métier et aucun service publié peut légitimement s'en tenir à trois zones.

### Scénario — la zone existe sur le schéma, pas sur le réseau

Un audit demande la preuve du cloisonnement. Le schéma montre trois zones, et l'on se dit d'abord que le schéma fait foi. En réalité, aucun équipement ne filtre entre deux d'entre elles : elles sont routées, donc séparées en apparence, mais tout passe. Le schéma aurait dû indiquer ce qui matérialise chaque frontière.

La vérification prend dix minutes et ne demande aucun outil particulier, seulement l'accord de l'exploitation : depuis une machine de la zone A, on tente de joindre une machine de la zone B. Une connexion réussie entre deux zones censées être séparées vaut tous les schémas du monde.

## 5.6 🔴 FIL ROUGE — décembre 2025 : combien de zones ?

Amélie compte trois zones sur le schéma 1.1 : démilitarisée, interne, industrielle. Elle vérifie auprès de Malik. Il y en a six.

L'extérieur est implicite, et la bordure correspond bien aux deux pare-feu. La zone démilitarisée est correcte. En revanche, la zone interne regroupe en réalité trois segments : les serveurs, les postes de Lyon et les postes de Nantes. La zone industrielle est exacte, mais le lien de 2018 la traverse. Quant à la zone d'administration, elle n'est pas dessinée du tout. Elle existe pourtant : un segment dédié, deux postes, un accès possible depuis Lyon uniquement.

Le schéma cache donc plusieurs frontières là où il en dessine une, et il omet la zone la plus sensible. Amélie demande pourquoi. « Parce que ce schéma, on le montre aux clients », répond Malik.

Elle en tire un principe de lecture à part entière : *un schéma est fait pour quelqu'un. Celui-ci est fait pour rassurer un client. Il ne ment pas, il ne montre pas ce qui ne le regarde pas. Je dois savoir pour qui un schéma a été dessiné avant de le lire.*

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est dans une autre zone » | Une séparation existe sur le schéma | Qu'est-ce qui la matérialise ? |
| « C'est cloisonné » | La même chose, en plus affirmatif | Depuis quand le cloisonnement a-t-il été testé ? |
| « Le serveur a une patte dans les deux » | Il a deux interfaces réseau | La frontière n'existe plus à cet endroit |
| « La sauvegarde accède à tout » | C'est un constat | Où se trouve-t-elle, et qui l'administre ? |

## Synthèse mentale du chapitre 5

On sépare ce qui n'a pas le même niveau de confiance ni les mêmes conséquences en cas de compromission. Six zones reviennent souvent : extérieur, bordure, zone démilitarisée, interne, administration, industriel. La zone d'administration est la plus importante et la moins dessinée.

Une frontière se définit par ce qui empêche réellement de passer, pas par un trait. Un composant à cheval sur deux zones est une frontière assumée ou une brèche. Le nombre de zones découle du nombre de niveaux de confiance, pas de la taille, et une zone contournée est pire qu'une zone absente. Enfin, un schéma est toujours fait pour quelqu'un.

**Questions de vérification**

1. Deux zones sont dessinées côte à côte. Que demandez-vous pour savoir si elles sont vraiment séparées ?
2. Pourquoi un serveur de sauvegarde est-il un composant particulièrement sensible ?
3. Une organisation de 3 000 personnes n'a que trois zones. Est-ce insuffisant ?
