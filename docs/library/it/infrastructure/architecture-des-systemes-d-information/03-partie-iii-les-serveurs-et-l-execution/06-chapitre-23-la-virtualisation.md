---
title: Chapitre 23 — La virtualisation
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 23.1 À quoi ça sert

La virtualisation fait tourner plusieurs machines logiques sur une machine physique, et permet de les déplacer d'une machine physique à une autre.

Un serveur physique dédié à une seule application n'utilise souvent qu'une fraction de sa capacité. La virtualisation densifie. Elle rend aussi une machine *déplaçable*, ce qui transforme la gestion des pannes matérielles. Ce chapitre s'en tient à la lecture d'architecture ; les conteneurs, eux, ont leur cours : [Conteneurs — Docker & Kubernetes](../../../conteneurs/conteneurs-docker-kubernetes/index.md).

![Allée d'une salle serveurs, bordée de baies aux voyants allumés](../../../../assets/architecture-des-systemes-d-information-salle-serveurs.webp)

*La salle serveurs des Archives nationales britanniques. De l'extérieur, rien n'indique combien de machines virtuelles chaque baie porte. Image : The National Archives (UK), [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:A_view_of_the_server_room_at_The_National_Archives.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

## 23.2 Les quatre objets à distinguer

Quatre objets se cachent derrière le mot « virtualisation », et les schémas les confondent.

L'**hôte** est la machine physique. S'il tombe, ses machines s'arrêtent, ou redémarrent ailleurs si le mécanisme existe et fonctionne. Le **stockage partagé** est l'endroit où résident les disques des machines. S'il tombe, tout s'arrête : c'est souvent le vrai point de rupture d'une plateforme. Le **réseau de la plateforme** relie les hôtes et le stockage ; s'il tombe, les machines perdent leurs disques, et l'effet est identique. Le **plan de gestion** est la console qui pilote l'ensemble. S'il tombe, rien ne se passe immédiatement, mais on ne peut plus rien administrer ni créer, et certaines bascules ne se déclenchent plus.

Le stockage partagé mérite que l'on s'y arrête. Dix hôtes redondés, quarante machines réparties, *un seul stockage* : la configuration est très répandue, et son point de rupture est justement l'objet qui n'apparaît pas sur les schémas logiques.

## 23.3 La redondance qui n'en est pas

```mermaid
flowchart TB
  subgraph S["Ce que le schéma montre"]
    S1[Web 1]
    S2[Web 2]
    S3[Web 3]
  end
  subgraph R["La réalité physique"]
    subgraph HA["Hôte A"]
      R1[Web 1]
      R2[Web 2]
      R3[Web 3]
    end
    HB["Hôte B<br/>aucun exemplaire"]
  end
  S --> R
```


Si l'hôte A tombe, les trois serveurs « redondés » tombent ensemble. Devant toute redondance, le principe de preuve impose donc quatre questions :

1. Les exemplaires sont-ils sur des *hôtes* différents ?
2. Ces hôtes utilisent-ils le même *stockage* ?
3. Sont-ils dans la même *baie*, sur la même *alimentation* ?
4. Sont-ils sur le même *site* ?

Un « non » à la première question suffit à annuler la redondance face à une panne d'hôte. Un « oui » aux trois suivantes la réduit à une protection contre cette seule panne. C'est déjà utile, mais bien moins que ce que le schéma laisse croire.

Des mécanismes, dits d'*anti-affinité*, empêchent deux machines d'un même rôle de se retrouver sur le même hôte. Ils sont efficaces, à condition d'être configurés : par défaut, la plateforme place les machines où elle veut.

### À reconnaître — le VDI et la publication d'applications

Avec un **VDI**, ou infrastructure de postes virtuels, le poste de travail ne s'exécute plus devant l'utilisateur mais dans le centre de données. L'utilisateur n'a plus qu'un écran, un clavier et une session distante. Les données ne quittent pas le centre, un ordinateur perdu ne contient rien, et un prestataire peut travailler sans que l'on lui confie de matériel.

```mermaid
flowchart TB
  subgraph P["Poste classique"]
    P1[Utilisateur] --> P2[Son poste] --> P3[Application]
  end
  subgraph V["VDI"]
    V1["Terminal<br/>ne contient rien"] -- session distante --> V2["Poste centralisé<br/>tout s'exécute ici"] --> V3[Application]
  end
```


Cela oblige à poser une question qui vaut bien au-delà du VDI : *où s'exécute réellement l'application ?* Deux variantes existent. On peut publier un *bureau complet*, ou une *application seule* qui s'affiche dans l'environnement habituel. Citrix est l'un des noms historiques de ce marché, au point d'être parfois employé pour désigner la fonction.

De nouvelles dépendances apparaissent. Dans un parc classique, une panne de réseau dégrade le travail ; en VDI, elle l'arrête. La plateforme centrale devient commune à tous. Un composant peu connu, le *courtier de sessions*, qui oriente chaque utilisateur vers son poste, est un point de rupture réel. Le coût est celui d'une infrastructure dimensionnée pour tous les utilisateurs simultanés, d'une expérience dégradée pour les usages graphiques et d'une concentration du risque.

En réunion, « ils sont en VDI » appelle la question « bureau complet ou application publiée ? ». « Les prestataires passent par Citrix » est plutôt une bonne nouvelle : demandez ce qu'ils peuvent atteindre depuis la session. Et n'oubliez pas que la passerelle d'accès à ces sessions est exposée à Internet, donc très convoitée.

### À reconnaître — l'hyperconvergence

Dans l'architecture classique, les serveurs calculent et une baie de stockage conserve les disques, avec un réseau dédié entre les deux. Cela fonctionne, mais demande trois compétences. L'**hyperconvergence** réunit calcul et stockage dans des nœuds standardisés, pilotés par une couche logicielle. Pour grandir, on ajoute un nœud.

```mermaid
flowchart TB
  subgraph C["Architecture classique"]
    C1[Serveurs] --- C2[Réseau de stockage] --- C3[(Baie)]
  end
  subgraph H["Hyperconvergence"]
    H1["Nœud 1<br/>calcul + stockage"] --- H2["Nœud 2<br/>calcul + stockage"] --- H3["Nœud 3<br/>calcul + stockage"]
    H1 --- H3
  end
```


Le point important est contre-intuitif : *la simplification physique déplace la complexité dans le logiciel*. Il n'y a plus de baie à administrer, mais une couche de stockage distribuée, avec ses règles de copie et ses comportements quand des nœuds disparaissent. Le point de rupture a changé de nature, il n'a pas disparu.

On ajoute toujours calcul et stockage ensemble, même si l'on n'a besoin que de l'un, et l'on dépend fortement d'un fournisseur. Quand on vous dit « on est en HCI », demandez combien il y a de nœuds et combien on peut en perdre. Quand on vous dit « on n'a plus de SAN », demandez avec quelle réplication les données sont réparties.

## 23.4 Le stockage — bloc, fichier, objet

Le stockage est présent sur beaucoup de schémas d'infrastructure, et souvent mal compris.

### Les trois familles

Le stockage **bloc** dit au serveur : « voici un disque, débrouille-toi ». Le serveur voit un volume brut et y installe son propre système de fichiers. Les machines virtuelles et les bases de données l'utilisent.

Le stockage **fichier** dit : « voici un dossier partagé ». Plusieurs serveurs ou postes montent le même partage, y lisent et y écrivent. C'est celui des partages bureautiques et de certaines données applicatives.

Le stockage **objet** dit : « voici une adresse, dépose ton fichier et récupère-le par son nom ». Il n'y a ni disque ni dossier à monter ; tout passe par une interface applicative. On s'en sert pour les sauvegardes, les archives, les contenus web et les données massives.

| | Bloc | Fichier | Objet |
|---|---|---|---|
| Ce que le serveur voit | Un disque | Un dossier réseau | Une adresse à appeler |
| Accès par plusieurs serveurs | Difficile | Oui, c'est son rôle | Oui |
| Modification partielle | Oui | Oui | Non en général, on remplace l'objet |
| Sur un schéma | Un lien vers une baie | Un serveur de fichiers | Souvent un nuage, ou rien |

La possibilité de modifier une partie du contenu explique la plupart des choix. Une base de données réécrit sans cesse de petits fragments ; il lui faut du bloc. Une archive s'écrit une fois et se relit ; l'objet convient, et coûte bien moins cher.

### Les architectures de stockage sur un schéma

Avec un stockage **local**, le serveur utilise ses propres disques. C'est simple et sans dépendance externe, mais la machine se déplace difficilement. Avec un stockage **partagé en réseau**, plusieurs hôtes utilisent la même baie ; les machines passent de l'un à l'autre, et la baie devient le point de rupture réel. Avec un **serveur de fichiers**, le partage est simple et la cible facile pour un rançongiciel. Avec un stockage **objet**, la capacité est presque illimitée, souvent chez un tiers.

Ce dernier cas mérite une attention particulière. Un stockage objet s'atteint par une interface, avec une clé. Il peut donc être joignable de n'importe où si la clé fuit. Votre pare-feu ne le protège pas, sauf si vous avez restreint les accès chez le fournisseur. Et il n'apparaît sur aucun schéma réseau, puisqu'il n'y a pas de lien à dessiner. C'est l'un des composants les plus souvent oubliés dans un inventaire, et l'une des causes classiques de fuite de données.

### Réplication, instantané, sauvegarde — les trois qu'on confond

C'est la confusion la plus lourde de conséquences du chapitre.

| | Réplication | Instantané | Sauvegarde |
|---|---|---|---|
| Ce que c'est | Une copie continue vers un autre stockage | Un état figé, en général sur le même stockage | Une copie indépendante, ailleurs |
| Protège contre | La panne d'un stockage | Une erreur récente | Presque tout, y compris la perte du site |
| Ne protège pas contre | Une suppression, copiée aussitôt | La perte du stockage | Rien n'est garanti si elle n'a jamais été testée |
| Délai de restauration | Très court, par bascule | Quelques minutes | Des heures, parfois des jours |

**Une réplication n'est pas une sauvegarde.** Elle copie tout, y compris les erreurs. Un fichier supprimé l'est des deux côtés en quelques secondes. Un chiffrement par rançongiciel est répliqué lui aussi.

**Un instantané n'est pas une sauvegarde.** Il vit en général sur le même stockage que l'original. Si la baie tombe, il disparaît avec elle. Si un compte d'administration est compromis, il peut être supprimé.

**Une sauvegarde n'en est une que si elle est indépendante** : autre support, autre système, autres comptes, idéalement hors ligne ou non modifiable. Et si elle n'a jamais été restaurée pour de vrai, c'est une croyance. L'ANSSI rassemble ces principes dans un guide consacré à la sauvegarde des systèmes d'information[^c23-sauv], et le cours [Sauvegardes et reprise d'activité](../../../../cyber/gouvernance/sauvegardes-et-reprise-d-activite/index.md) les développe.

### Scénario — « on a des snapshots » ne suffit pas

Un rançongiciel a chiffré les partages. L'équipe annonce des instantanés toutes les heures : « on restaure, on perd une heure ». En réalité, ils se trouvaient sur la même baie, et le compte compromis pouvait les supprimer. Le schéma aurait dû dire où ils vivent et qui peut les effacer. Il fallait une copie hors de portée d'un compte d'exploitation.

### Scénario — la baie tombe, dix hôtes redondés s'arrêtent

Dix hôtes de virtualisation sont en bonne santé, et quarante machines sont arrêtées. On cherche un problème d'hyperviseur. En réalité, le stockage partagé est tombé : c'était la dépendance commune que le schéma logique ne montrait pas. On peut ajouter un second stockage avec réplication et bascule testée, ou bien accepter ce risque et le déclarer.

### Contrainte et coût — le stockage

Le stockage partagé permet de déplacer une machine entre hôtes, et devient la dépendance commune. Le stockage fichier partage des données, avec des droits à tenir. Le stockage objet croît presque sans limite, avec un accès par clé. L'instantané restaure vite, sans protéger contre la perte du stockage. La sauvegarde restaure en toute circonstance, au prix d'un délai, d'un dispositif à exploiter et d'un test à faire.

### Vocabulaire de réunion — le stockage

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est sur la baie » | Un stockage partagé en bloc | Une seule baie ? C'est le point de rupture réel |
| « On a des snapshots » | Des états figés existent | Sur le même stockage ? Qui peut les supprimer ? |
| « C'est répliqué » | Une copie continue existe | Ce n'est pas une sauvegarde |
| « C'est dans le bucket » | Un stockage objet | Qui possède la clé ? L'accès public est-il interdit ? |
| « On est en NAS » | Un stockage fichier | Partagé par combien de serveurs ? Avec quels droits ? |

## 23.5 Autour du stockage : trois notions à reconnaître

### À reconnaître — le réseau de stockage dédié

Un **SAN** est un réseau distinct du réseau ordinaire, réservé aux échanges entre les serveurs et les baies. Ces échanges sont massifs et sensibles aux délais ; les isoler évite qu'une sauvegarde ne ralentisse une application. **Fibre Channel** en est la technologie historique.

Chaque serveur possède alors deux raccordements, deux cartes et deux ensembles d'équipements. Le second n'apparaît presque jamais sur un schéma logique, alors que toutes les données y transitent. Trois mots sont à connaître : un **LUN** est un volume présenté à un serveur, le **zoning** définit qui a le droit de parler à quoi, et un **commutateur FC** relie le tout.

Quand on vous dit « c'est sur le SAN », demandez combien il y a de baies et si les serveurs voient tous les mêmes volumes. « Il y a un problème de zoning » signifie qu'un serveur ne voit plus son volume, sans qu'aucun matériel ne soit en panne.

### À reconnaître — l'immutabilité du stockage

L'**immutabilité** empêche la modification ou la suppression d'un objet pendant une durée déterminée, y compris, selon le mode choisi, par un administrateur. On l'appelle souvent *Object Lock* sur les stockages objet. Elle répond exactement au problème précédent : un compte compromis ne peut plus effacer les sauvegardes existantes avant la fin du délai.

Deux réserves sont importantes. Elle protège une copie, mais ne garantit ni qu'elle soit complète, ni qu'elle soit exploitable. Et elle n'empêche pas l'attaquant d'interrompre la création de nouvelles copies, ce qu'il faut donc surveiller. Il faut aussi dimensionner avec soin, car un volume verrouillé ne peut plus être réduit avant l'échéance.

« Nos sauvegardes sont immuables » appelle trois questions : pour combien de temps ? Un administrateur peut-il modifier ce délai ? Quand a-t-on restauré pour la dernière fois ?

### À reconnaître — le quorum

Cette notion est plus fondamentale qu'elle n'en a l'air. Elle explique pourquoi trois nœuds ne signifient pas trois fois plus de sécurité.

Imaginez trois nœuds, A, B et C, qui forment un même système. Le réseau se coupe entre A et les deux autres. Sans règle, A se croit seul survivant et continue ; B et C croient A mort et continuent aussi. On obtient deux systèmes actifs et deux vérités qui divergent, ce que l'on appelle le *split-brain*.

```mermaid
flowchart TB
  subgraph M1["Minorité : 1 sur 3"]
    A["Nœud A<br/>s'arrête"]
  end
  subgraph M2["Majorité : 2 sur 3"]
    B["Nœud B<br/>continue"] --- C["Nœud C<br/>continue"]
  end
  A -. lien coupé .- B
```


Le **quorum** est la règle qui tranche : seule la partie majoritaire a le droit de continuer. Un membre en parfaite santé peut donc être contraint de s'arrêter, non parce qu'il est en panne, mais parce qu'il ne peut pas prouver qu'il est du bon côté.

Deux conséquences en découlent. Un nombre impair de membres est préférable, car avec deux nœuds, une coupure donne un contre un et aucun n'est majoritaire. Et il faut parfois un *arbitre*, un troisième élément dont le seul rôle est de départager. On retrouve ce mécanisme dans les groupes de bases de données, la virtualisation, le stockage distribué et les orchestrateurs de conteneurs : partout où plusieurs machines doivent se mettre d'accord.

« On a deux nœuds en cluster » appelle la question du lien entre eux et de l'arbitre. « Le cluster s'est arrêté tout seul » fait penser à une perte de quorum. « On a trois nœuds sur deux sites » cache un piège classique : si le site qui en porte deux disparaît, le troisième s'arrête aussi. Il faut un arbitre sur un troisième emplacement.

## 23.6 Le plan de gestion

Voici le composant le moins dessiné et le plus critique de cette partie. C'est la console qui pilote l'ensemble des hôtes et des machines : VMware vCenter en est l'exemple le plus connu. Elle permet de créer, supprimer, déplacer et cloner des machines, et même d'ouvrir la console de l'une d'elles sans passer par son réseau.

Celui qui contrôle ce plan de gestion peut cloner une machine et examiner son disque à l'écart, sans s'authentifier sur son système ni laisser de trace dans ses journaux. S'il s'agit d'un contrôleur d'annuaire, il obtient les empreintes de tous les mots de passe du domaine. Un contrôle placé à l'intérieur d'une machine protège mal contre cela ; seul un chiffrement dont la clé reste hors de portée de la plateforme y répond en partie.

On retrouve l'idée du [chapitre 27](../04-partie-iv-les-reseaux-et-les-zones/04-chapitre-27-le-reseau-d-administration.md) : le chemin d'administration est plus puissant que ce qu'il administre, et il n'est pas représenté. Plusieurs groupes de rançonneurs l'ont bien compris et chiffrent directement les machines virtuelles depuis l'hyperviseur.

## 23.7 S'il disparaît

### Scénario — deux machines redondées tombent ensemble

Les deux exemplaires d'un service s'arrêtent en même temps. On cherche un défaut commun de l'application. En réalité, ils partagent l'hôte, le stockage ou l'alimentation. Le schéma aurait dû montrer la couche physique. Une règle d'anti-affinité, configurée *et vérifiée*, aurait évité le problème.

### Scénario — le plan de gestion tombe pendant une panne

Un hôte tombe en panne, et la bascule attendue ne se produit pas. On conclut qu'elle ne fonctionne pas. En réalité, sur cette plateforme, c'est le plan de gestion qui l'orchestre, et il tournait lui-même sur l'hôte en panne. Selon les produits, la bascule est assurée par le plan de gestion ou par les hôtes entre eux : c'est à vérifier avant d'en avoir besoin.

Ce cas est une *dépendance circulaire* : l'outil qui répare dépend de ce qu'il répare. On la retrouve partout, et il faut la chercher systématiquement en conception.

## 23.8 Ce qu'il fait à la donnée

L'hôte ne la lit pas dans son fonctionnement normal, mais il y a accès. Qui contrôle l'hyperviseur contrôle la mémoire et les disques des machines qu'il porte.

## 23.9 Sur un schéma

La virtualisation est souvent absente. On dessine des serveurs sans dire lesquels sont virtuels ni sur quoi ils reposent.

### Contrainte et coût

La virtualisation densifie, permet de créer une machine en quelques minutes, de la déplacer et de la relancer ailleurs en cas de panne. Elle introduit un plan de gestion dont la compromission donne tout, un stockage partagé qui devient le vrai point de rupture, et des machines créées sans être déclarées. Elle crée aussi une dépendance à un éditeur. Le rachat de VMware par Broadcom, fin 2023, et la refonte des licences qui a suivi ont conduit de nombreuses organisations à étudier d'autres plateformes. La contrainte « histoire » du [chapitre 1](../01-partie-i-lire-un-systeme-d-information/01-chapitre-1-pourquoi-un-systeme-d-information-resse.md) s'est alors rappelée à elles.

### Trois tailles — la virtualisation

Atelier Martin a deux hôtes, sans stockage partagé ni bascule automatique, parce que sa contrainte de continuité ne le justifie pas. HELIOMED a six hôtes, un stockage partagé et une bascule testée deux fois par an. Novaris a plusieurs centaines d'hôtes, parce qu'elle exploite quatre mille machines.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a deux nœuds, mais le stockage est commun » | La redondance porte sur les hôtes seuls | Cette phrase est précieuse : elle nomme le point de rupture |
| « On va migrer la VM à chaud » | La déplacer sans l'arrêter | De quel stockage dépend-elle ? |
| « C'est virtualisé » | La machine est logique | Sur quel hôte, et avec quoi d'autre ? |
| « On a du HA sur le cluster » | Un mécanisme de bascule existe | Testé quand ? Où tourne le plan de gestion ? |

## 🔬 Mini-lab 6 — Attribuer un rôle à sept serveurs

L'objectif est de proposer un rôle probable à partir des seules connexions, et de dire ce qui reste à vérifier. Comptez trente minutes. Voici les connexions observées pendant une journée :

```text
SRV-01  reçoit : 443 depuis la DMZ       émet : 8080 vers SRV-02, 389 vers SRV-06
SRV-02  reçoit : 8080 depuis SRV-01      émet : 1433 vers SRV-03, 389 vers SRV-06
SRV-03  reçoit : 1433 depuis SRV-02      émet : rien (hors sauvegarde)
SRV-04  reçoit : 445 depuis 600 postes   émet : 389 vers SRV-06
SRV-05  reçoit : 25 depuis la DMZ        émet : 443 vers Internet, 389 vers SRV-06
SRV-06  reçoit : 389 et 636 de partout   émet : 389 vers SRV-07
SRV-07  reçoit : 389 depuis SRV-06       émet : 389 vers SRV-06
```


1. Quel est le rôle probable de chaque serveur ?
2. Lesquels sont des points de rupture ?
3. Qu'est-ce qui manque dans ces données ?

**Corrigé**

*Les rôles.* SRV-01 est probablement un serveur web : il reçoit du web depuis la zone démilitarisée et relaie vers un applicatif. SRV-02 est ce serveur applicatif, placé entre le web et la base. SRV-03 est la base de données : il reçoit des requêtes sur 1433 et n'émet rien. SRV-04 est un serveur de fichiers, avec son port 445 et ses six cents postes. SRV-05 est un serveur ou un relais de messagerie : il reçoit sur le port 25. SRV-06 est un contrôleur d'annuaire, interrogé de partout. SRV-07 est probablement un second contrôleur, car les échanges mutuels évoquent une réplication, à confirmer.

*Les points de rupture.* Pour SRV-01, on ne peut pas conclure : un seul est listé, mais d'autres n'ont peut-être pas été observés. SRV-02 est un point de rupture, seul applicatif du service. SRV-03 est le plus grave, car sa perte peut être définitive. SRV-04 l'est pour le partage de fichiers, SRV-05 pour la messagerie. Pour SRV-06 et SRV-07, on ne peut pas trancher : deux contrôleurs suggèrent une redondance, mais rien ne dit qu'ils ne partagent pas un hôte, un stockage ou un site.

*Ce qui manque* est la vraie question. Aucun flux sur le port 53 n'apparaît, alors que la résolution de noms existe forcément ; elle est hors du champ d'observation. Il en va de même de Kerberos sur le port 88 et de la synchronisation d'horloge. Les hôtes de virtualisation sont inconnus : ces sept serveurs occupent peut-être trois machines physiques. Aucun flux d'administration n'est visible : soit il n'a pas été observé, soit l'administration passe ailleurs. Les sauvegardes, enfin, sont mentionnées sans détail.

Trois erreurs sont attendues. La première est de déclarer SRV-01 redondé parce qu'il « doit y en avoir d'autres ». La deuxième, qui est le piège central, est d'oublier la résolution de noms parce qu'elle n'apparaît nulle part : *une observation de flux ne montre que ce que l'on a observé*. La troisième est de tenir la redondance de SRV-06 et SRV-07 pour établie, alors que leurs échanges ne sont qu'un indice.

## Ce que vous savez à la fin de la Partie III

Vous savez que l'on sépare des serveurs parce qu'ils n'ont pas les mêmes contraintes. Vous savez pourquoi un serveur web conçu sans état se redonde facilement, et pourquoi cet état doit alors vivre ailleurs. Vous savez pourquoi la base se trouve au fond dans le modèle à trois niveaux, et pourquoi une réplication non testée est une croyance.

Vous savez que la messagerie est à la fois une voie d'entrée et le moyen de récupération de nombreux comptes. Vous distinguez les trois familles de stockage, ainsi que la réplication, l'instantané et la sauvegarde. Vous savez que des serveurs dessinés comme redondés peuvent partager le même hôte, que le plan de gestion donne accès à tout ce qu'il pilote, et que l'on peut déduire un rôle probable à partir des seules connexions.

Il reste à voir comment ces serveurs sont répartis dans des zones et des segments, et ce que cette répartition permet ou interdit. C'est l'objet de la Partie IV.

[^c23-sauv]: ANSSI, *Sauvegarde des systèmes d'information : les fondamentaux*. https://messervices.cyber.gouv.fr/guides/fondamentaux-sauvegarde-systemes-dinformation

---
