---
title: Annexes
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - index.md
---

Ces annexes sont des outils de travail. Elles reprennent le cours sous une forme que l'on peut consulter vite, ou imprimer.

| J'ai besoin de… | Annexe |
|---|---|
| Comprendre un terme | [A, le glossaire](#annexe-a-glossaire) |
| Retrouver un composant et l'effet de sa panne | [B, les fiches composants](#annexe-b-fiches-composants) |
| Reconnaître une technologie citée en réunion | [B bis, l'index des notions](#annexe-b-bis-index-des-notions-a-reconnaitre) |
| Lire une architecture avec méthode | [C, la grille en sept passes](#annexe-c-la-grille-en-sept-passes) |
| Comprendre une convention de dessin | [D, les conventions](#annexe-d-conventions-de-schema) |
| Retrouver un schéma du cours | [E, le catalogue](#annexe-e-catalogue-des-schemas) |
| M'entraîner sur des architectures types | [F, les dix architectures](#annexe-f-les-dix-architectures) |
| Éviter un piège de lecture | [G, les pièges](#annexe-g-pieges-de-lecture) |
| Savoir ce qui n'est jamais dessiné | [H, la liste de contrôle](#annexe-h-ce-qui-nest-jamais-dessine) |
| Placer un dispositif de sécurité | [I, les cinq actions](#annexe-i-les-cinq-actions-et-leurs-emplacements) |
| Concevoir et écrire mes compromis | [J, la grille de conception](#annexe-j-grille-de-conception-et-registre-des-compromis) |
| Poursuivre avec un autre cours | [K, le raccordement](#annexe-k-raccordement-aux-autres-cours) |
| Cocher une liste avant d'agir | [L, les checklists](#annexe-l-checklists) |


## Annexe A — Glossaire

**Actif éphémère** : composant dont la durée de vie est plus courte que l'intervalle entre deux inventaires, comme un conteneur. (Chapitre 41)

**Active Directory** : service d'annuaire de Microsoft, très répandu en entreprise. Le cours s'en sert pour rendre le concept concret ; ses propriétés ne sont pas celles de tous les annuaires. (Chapitre 16)

**Adresse** : identifiant d'une machine sur le réseau. Elle peut changer, être réattribuée et, derrière une traduction, ne pas désigner l'origine réelle. (Préambule)

**Annuaire** : composant qui détient les identités, les groupes et des règles. (Chapitre 16)

**Arbitrage** : choix entre deux contraintes contradictoires. Toute architecture en est faite. (Chapitre 1)

**Bordure** : zone de contact avec l'extérieur, où se trouvent les pare-feu et les accès distants. (Chapitre 5)

**Chemin d'administration** : voie par laquelle on pilote un système. Elle est plus puissante que ce qu'elle administre. (Chapitre 27)

**Compromis** : arbitrage assumé et écrit. S'il n'est pas écrit, il est subi. (Chapitre 46)

**Contrainte** : l'une des six forces qui produisent une architecture, à savoir la disponibilité, la performance, le coût, la sécurité, la conformité et l'histoire. (Chapitre 1)

**Courtier de messages** : composant qui porte des messages entre un producteur et un consommateur. Il découple leur disponibilité et devient ce dont tout dépend. (Chapitre 42)

**Dégradation** : état où le service fonctionne en partie. À distinguer de l'arrêt et de la cécité. (Chapitre 35)

**Double pile** : coexistence d'IPv4 et d'IPv6 sur une même machine. Il y a alors deux chemins possibles et deux jeux de règles. (Préambule)

**File d'échecs** : endroit où finissent les messages qu'un consommateur n'arrive pas à traiter. (Chapitre 42)

**Flux de dépendance** : ce sans quoi un service ne peut pas s'établir. Il est rarement dessiné. (Partie V)

**Flux d'exploitation** : ce qui permet d'administrer, d'observer et de restaurer. Sa rupture rend aveugle sans arrêter le service. (Partie V)

**Flux métier** : ce que le service transporte ou traite. C'est en général le seul dessiné. (Partie V)

**Frontière** : ce qu'il faut traverser pour passer d'une zone à une autre. Une frontière qui n'existe que sur le dessin n'en est pas une. (Chapitre 5)

**Idempotence** : propriété d'une opération que l'on peut rejouer sans changer le résultat. (Chapitre 42)

**Instantané** : état figé à un moment donné, en général sur le même stockage. Il protège d'une erreur récente, pas de la perte du stockage. (Chapitre 23)

**Kerberos** : protocole d'authentification employé dans un domaine Active Directory. À ne pas confondre avec LDAP, qui sert à interroger l'annuaire. (Chapitre 16)

**Mandataire inverse** : composant qui reçoit les demandes de l'extérieur à la place des serveurs internes. Il voit le contenu si le chiffrement y est terminé. (Chapitre 12)

**Mandataire sortant** : composant qui concentre les accès des postes vers l'extérieur. (Chapitre 11)

**Masque de sous-réseau** : ce qui définit jusqu'où s'étend le voisinage direct d'une machine. (Préambule)

**Overlay et underlay** : réseau logique construit au-dessus d'un réseau physique. (Chapitre 24)

**Passerelle d'interconnexion** : ensemble des composants et des fonctions par lesquels deux zones de confiance sont autorisées à échanger. Ce n'est pas un équipement. (Chapitre 25)

**Passerelle par défaut** : adresse à laquelle une machine envoie ce qui n'est pas destiné à son sous-réseau. (Préambule)

**Point de rupture** : ce qui, en tombant, arrête un service. (Chapitre 2)

**Quorum** : règle par laquelle un ensemble distribué décide quelle partie a le droit de continuer quand ses membres ne communiquent plus. (Chapitre 23)

**Répartiteur de charge** : composant qui distribue les demandes entre plusieurs exemplaires. Il résout un point de rupture et en crée un autre. (Chapitre 13)

**Réplication** : copie continue vers un autre stockage. Elle protège de la panne, pas de la suppression. (Chapitre 23)

**Résolution de noms** : traduction d'un nom en adresse. Sa panne est l'une des plus déroutantes. (Chapitre 14)

**RPO** : objectif de perte de données, exprimé en temps. (Chapitre 46)

**RTO** : objectif de délai de reprise. À distinguer de la tolérance du métier et du délai réellement mesuré. (Chapitre 46)

**Sauvegarde** : copie indépendante, sur un autre support et avec d'autres accès. Elle ne vaut que si l'on a testé la restauration. (Chapitre 23)

**Sédimentation** : empilement de décisions prises à des époques différentes. C'est l'état normal d'un système en service. (Chapitre 4)

**Segment** : ensemble de machines qui se joignent directement, sans traverser d'équipement de routage. (Chapitre 24)

**Sens d'établissement** : qui a pris l'initiative d'une connexion. C'est l'information la plus souvent absente des schémas. (Préambule)

**Service** : ce qui produit une valeur pour l'organisation. Il ne correspond à aucun composant unique. (Chapitre 35)

**Split-brain** : situation où deux parties d'un même système, séparées, continuent chacune de leur côté. (Chapitre 23)

**Stockage bloc, fichier, objet** : trois façons d'offrir du stockage, à savoir un disque, un dossier partagé, une adresse à appeler. (Chapitre 23)

**Strate** : couche historique d'une architecture, reconnaissable à ses noms et à ses technologies. (Chapitre 4)

**Terminaison du chiffrement** : point où un flux chiffré est ouvert. Elle détermine qui voit le contenu. (Chapitre 12)

**Traduction d'adresses** : mécanisme qui remplace une adresse au passage. L'adresse observée n'est alors plus celle de l'origine. (Préambule)

**Vue** : représentation partielle d'un système, qu'elle soit physique, logique, de flux ou de service. (Chapitre 3)

**Zone** : regroupement de segments qui partagent un même niveau de confiance. (Chapitre 5)

**Zone démilitarisée** : zone où l'on place ce qui doit être joignable de l'extérieur, en supposant que ce sera compromis. Sa seconde frontière la définit. (Chapitre 25)


## Annexe B — Fiches composants

Ce tableau dit, pour chaque composant, son rôle, ce qui s'arrête s'il disparaît, dans quel délai, et si la panne se comprend facilement.

| Composant | Rôle | S'il disparaît | Délai | Panne facile à comprendre ? |
|---|---|---|---|---|
| **Commutateur** | Relie les machines d'un segment | Un segment entier est coupé | Immédiat | Oui |
| **Routeur** | Relie les segments | Les échanges entre segments cessent | Immédiat | En partie |
| **Pare-feu** | Autorise ou refuse entre deux zones | Tout ce qui le traverse s'arrête | Immédiat | En partie |
| **Mandataire sortant** | Concentre l'accès des postes au web | Les postes perdent Internet | Immédiat | Difficile |
| **Mandataire inverse** | Reçoit l'extérieur à la place des serveurs | Les accès externes seuls s'arrêtent | Immédiat | Difficile |
| **Répartiteur** | Distribue vers plusieurs exemplaires | Tout le service s'arrête, malgré des serveurs sains | Immédiat | Difficile |
| **Résolution de noms** | Traduit les noms en adresses | Presque tout s'arrête | Différé par les caches | Difficile |
| **Attribution d'adresses** | Donne une adresse aux machines | Les machines sont coupées une à une | Différé, en heures ou en jours | Difficile |
| **Annuaire** | Détient les identités | Les authentifications échouent, puis le reste | Progressif | En partie |
| **Infrastructure de clés** | Émet les certificats | Un service s'arrête à chaque expiration | Différé, en semaines ou en mois | Difficile |
| **Serveur web** | Sert les pages et relaie | Rien, s'il est redondé | Immédiat | Oui |
| **Applicatif** | Exécute la logique métier | Le site s'affiche, rien ne marche | Immédiat | En partie |
| **Base de données** | Conserve les données structurées | Ce qui en dépend s'arrête, perte peut-être définitive | Immédiat | En partie |
| **Serveur de fichiers** | Partage les documents | Le travail s'arrête, pas toujours le service | Immédiat | Oui |
| **Messagerie** | Échange les courriels | Les courriels, puis les réinitialisations de mots de passe | Immédiat, puis différé | En partie |
| **Hôte de virtualisation** | Porte des machines virtuelles | Ses machines s'arrêtent ou redémarrent ailleurs | Immédiat | En partie |
| **Stockage partagé** | Porte les disques des machines | Toute la plateforme s'arrête | Immédiat | En partie |
| **Stockage objet** | Conserve des objets par adresse | Ce qui l'appelle échoue | Immédiat | En partie |
| **Plan de gestion** | Pilote la plateforme | Rien d'abord, mais on ne peut plus administrer | Immédiat | Difficile |

Les composants dont la panne est difficile à comprendre sont, pour la plupart, ceux que les schémas ne dessinent pas. Ce n'est pas un hasard : on ne pense pas à soupçonner ce que l'on ne voit pas.


## Annexe B bis — Index des notions à reconnaître

Vous rencontrerez ces technologies sans avoir à les maîtriser. On attend de vous que vous sachiez ce qu'elles impliquent et quelle question poser, pas que vous sachiez les configurer.

| Notion | Ce qu'il faut en retenir | Chapitre |
|---|---|---|
| **BGP** | Le chemin sur Internet dépend de ce que d'autres annoncent | 9 |
| **Calcul intensif** | Une zone où les priorités s'inversent, comme dans l'industriel | 5 |
| **CDN** | Le chiffrement se termine chez un tiers, et le cache peut servir une page à la mauvaise personne | 12 |
| **Consensus distribué** | La forte cohérence se paie en disponibilité ou en performance | 42 |
| **HSM** | La clé peut être utilisée sans pouvoir être exportée | 17 |
| **Hyperconvergence** | La simplification physique déplace la complexité dans le logiciel | 23 |
| **Immutabilité** | Protège une copie existante, n'empêche pas de cesser d'en créer | 23 |
| **Maillage de services** | Tous les ensembles de microservices n'en ont pas besoin | 41 |
| **Mainframe** | Ancien ne veut dire ni inutile, ni secondaire | 4 |
| **MPLS** | Un réseau privé d'opérateur n'est pas un chiffrement | 26 |
| **NAC** | Place le terminal dans un segment selon ce qu'il est | 24 |
| **PAM** | Transforme un droit permanent en événement daté et motivé | 27 |
| **Passerelle d'interfaces** | Une façade avec une politique, devant des interfaces applicatives | 42 |
| **Quorum** | Un membre sain peut devoir s'arrêter, faute de majorité | 23 |
| **Réseau de stockage dédié** | Une infrastructure entière, absente des schémas logiques | 23 |
| **SASE, SSE, CASB** | Des familles de fonctions, pas des produits identiques | 39 |
| **SD-WAN** | Une couche de pilotage : le chemin devient dynamique | 26 |
| **VDI** | Où s'exécute réellement l'application ? Une panne de réseau arrête le travail | 23 |
| **VXLAN et EVPN** | Étendre un segment étend aussi ce qui peut s'y propager | 24 |
| **WAF** | Juge le contenu d'une requête web, seulement sur ce qui le traverse | 12 |


## Annexe C — La grille en sept passes

```text
1. ZONES        Combien ? Qu'est-ce qui matérialise chaque frontière ?
                Y a-t-il une seconde frontière après la DMZ ?
                Un composant est-il à cheval ?

2. ENTRÉE       Utilisateur externe : par où ?
                Utilisateur interne : par où ? (souvent plus court)
                Administrateur : par où ? (rarement dessiné)

3. DONNÉES      Où sont-elles ? En combien d'endroits existent-elles ?
                Répliques, sauvegardes, recette, exports, rapports

4. IDENTITÉ     Contre quoi s'authentifie-t-on ? Combien de fois ?
                Que se passe-t-il si ce composant tombe ?

5. FLUX         Quel chemin suit une requête, en douze étapes ?
                À quelle famille appartient chaque flux ?

6. RUPTURES     Quels composants sont uniques ?
                Les exemplaires sont-ils sur des hôtes différents ?
                La bascule a-t-elle été testée ? Où sont les sessions ?

7. INVISIBLE    La liste de l'annexe H
```


Le résultat attendu tient sur une page et se termine par trois questions, pas par un jugement. Comptez une heure pour une architecture simple, une demi-journée pour un système réel.


## Annexe D — Conventions de schéma

| Convention | Signification habituelle | Peut-on s'y fier ? |
|---|---|---|
| Position haute | L'extérieur, Internet | Souvent |
| Position basse | Les données | Souvent |
| Nuage | Ce que l'on ne maîtrise ou ne détaille pas | Souvent |
| Boîtes empilées | Plusieurs exemplaires | Parfois |
| Trait pointillé | Flux logique, relation, lien non permanent | Rarement |
| Double ligne | Redondance, ou haut débit | Rarement |
| Composant à cheval | Il traverse une frontière, et doit toujours être interrogé | Souvent |

Aucune de ces conventions n'est imposée par une norme que tout le monde suivrait. Des notations formelles existent, comme UML, ArchiMate ou le modèle C4, qui décrit un système en quatre niveaux de détail. Vous les rencontrerez surtout chez les architectes et les développeurs. La première question devant un schéma inconnu reste donc : *y a-t-il une légende ?*

Une boîte peut représenter une machine, un rôle, un groupe, un service ou un fournisseur. Un trait peut représenter un câble, un flux, une relation, une simple proximité, ou rien de précis.


## Annexe E — Catalogue des schémas

| Je cherche un schéma sur… | Où |
|---|---|
| L'architecture d'HELIOMED, qui sert de fil rouge (schéma 1.1) | Chapitre 1 |
| Les quatre vues d'un même système | Chapitre 3 |
| Les strates d'un système d'information | Chapitre 4 |
| Les six zones de référence | Chapitre 5 |
| Ce qu'un poste atteint, et les chemins d'un poste nomade | Chapitre 6 |
| La décision que prend toute machine, et la traduction d'adresses | Préambule de la Partie II |
| Ce que change le suivi d'état d'un pare-feu | Chapitre 10 |
| Le mandataire inverse et les trois modes de terminaison du chiffrement | Chapitre 12 |
| La place réelle de la résolution de noms | Chapitre 14 |
| Les trois architectures d'un frontal | Chapitre 18 |
| La position de la base, et trois façons de la tenir | Chapitre 20 |
| La redondance qui n'en est pas | Chapitre 23 |
| Le chemin d'un poste sans fil, et le contrôle d'accès au réseau | Chapitre 24 |
| Les deux frontières d'une zone démilitarisée, et la passerelle d'interconnexion | Chapitre 25 |
| Les architectures de sites, et le SD-WAN | Chapitre 26 |
| Le chemin d'administration | Chapitre 27 |
| Les trois modèles de frontière industrielle | Chapitre 28 |
| Une requête de bout en bout, et quatre chemins vers un même service | Chapitre 29 |
| La panne progressive d'un annuaire | Chapitre 30 |
| Les emplacements possibles d'une session | Chapitre 31 |
| Le cycle de vie d'une donnée | Chapitre 32 |
| Le chemin d'un journal | Chapitre 34 |
| L'arbre de dépendance et la superposition des flux | Chapitre 35 |
| Les sept passes | Chapitre 36 |
| Les liens d'une architecture hybride | Chapitre 40 |
| La structure d'une grappe de conteneurs | Chapitre 41 |
| Le synchrone et l'asynchrone | Chapitre 42 |
| Les trois emplacements d'une sonde | Chapitre 44 |
| Une architecture sur deux sites | Chapitre 48 |


## Annexe F — Les dix architectures

Les quatre premières se trouvent au chapitre 37 : une application interne, un site web public, trois niveaux avec redondance partielle, un système hérité. Voici les six suivantes. Prenez cinq minutes sur chaque schéma avant de lire le commentaire.

### Architecture 5 — La haute disponibilité complète

```mermaid
flowchart TB
  I((Internet)) --> F["Pare-feu x2"]
  F --> M["Mandataire x2"] --> R["Répartiteur x2"] --> W["Web x3"] --> A["Applicatif x2"]
  A --> S[("Magasin de sessions x2")]
  A --> B1[("Base primaire")]
  B1 == réplication ==> B2[("Base secondaire")]
```


*Qu'est-ce qui reste unique ? Contre quoi cette architecture ne protège-t-elle pas ?*

Tout ce qui est dessiné est doublé. Cherchez donc ce qui ne l'est pas : la résolution de noms, l'annuaire, les certificats, qui expireront en même temps sur les deux mandataires. Cherchez aussi ce qui est partagé : le site, l'alimentation, la baie de stockage, le lien Internet.

**Ce qu'il fallait observer.** La redondance protège de la panne d'un exemplaire. Elle ne protège ni d'une erreur de configuration, déployée partout à la fois, ni d'un défaut logiciel commun, ni d'une suppression, aussitôt répliquée, ni d'une attaque. Une redondance parfaite n'enlève donc rien à la nécessité d'une sauvegarde. Et son coût n'est pas de deux fois, mais davantage, puisqu'il faut aussi des mécanismes de bascule et des tests.

### Architecture 6 — Le multi-sites

```mermaid
flowchart TB
  subgraph S["SIÈGE"]
    S1["Applications"]
    S2["Annuaire principal"]
    S3["Attribution d'adresses"]
    S4["Sortie Internet"]
  end
  subgraph D["SITE DISTANT"]
    D1["40 postes"]
    D2["Annuaire et noms, en local"]
    D3["Fichiers"]
  end
  D == lien unique ==> S
```


*Que reste-t-il si le lien tombe à 9 heures ? Et si la coupure dure trois jours ?*

À 9 heures, les postes déjà allumés ouvrent leurs sessions grâce à l'annuaire local, et accèdent à leurs fichiers. Les applications et Internet sont perdus. Tout semble tenir.

**Ce qu'il fallait observer.** L'attribution d'adresses est au siège. Au fil des échéances, les postes perdront leur adresse un par un, et le site s'éteindra lentement sans cause apparente. L'autonomie annoncée est donc partielle et *datée*. La correction est peu coûteuse : une attribution d'adresses locale. Il fallait seulement y penser avant.

### Architecture 7 — L'hybride

```mermaid
flowchart TB
  subgraph S["SUR SITE"]
    A["Annuaire interne"] --> Y["Synchronisation<br/>une seule machine"]
    P["Postes du siège"]
    M["Application métier"]
  end
  subgraph C["CLOUD"]
    I["Fournisseur d'identité"]
    O["Messagerie et bureautique"]
    X["Portail clients"]
  end
  Y --> I
  I --> O
  I --> X
  P --> O
  X -- lit les données --> M
```


*Quel composant unique relie les deux mondes ? Dans quel sens va le flux du portail ?*

Le composant de synchronisation est unique et discret. S'il s'arrête, rien ne se voit pendant des jours, et les comptes supprimés restent actifs en ligne.

**Ce qu'il fallait observer.** Le portail, exposé dans le cloud, lit les données d'une application restée sur site. C'est un chemin *entrant*, d'un service exposé vers le cœur du système. Le schéma le présente comme un simple échange de données. En sécurité, c'est la première chose à interroger : par où passe-t-il, avec quel compte, et que pourrait atteindre quelqu'un qui contrôlerait le portail ?

### Architecture 8 — L'industrielle

```mermaid
flowchart TB
  subgraph G["GESTION"]
    G1["Contrôle de gestion"]
    G2["Annuaire"]
  end
  subgraph Z["ZONE INTERMÉDIAIRE"]
    H["Historisation"]
  end
  subgraph U["INDUSTRIEL"]
    V["Poste de supervision"]
    N["Poste d'ingénierie"]
    A["Automates"]
  end
  A --> V
  A --> H --> G1
  N --> A
  V -- ouverture de session --> G2
  T["Constructeur"] -. télémaintenance .-> N
```


*Quel lien contredit la séparation ? Quel chemin contourne la zone intermédiaire ?*

La zone intermédiaire est bien conçue : les mesures remontent vers la gestion, et rien ne semble redescendre.

**Ce qu'il fallait observer.** Deux traits annulent une partie de l'effort. Le poste de supervision ouvre ses sessions auprès de l'annuaire de gestion : une panne ou une compromission de l'annuaire atteint donc la production. Et la télémaintenance arrive directement sur le poste d'ingénierie, le plus sensible de tous. La séparation se juge à son lien le plus permissif, pas à sa belle zone centrale.

### Architecture 9 — Réelle et désordonnée

```mermaid
flowchart TB
  I((Internet)) --> F1["FW-2012"]
  I --> F2["Boîtier de l'opérateur<br/>« provisoire », 2017"]
  F1 --> W["SRV-WEB3"]
  W --> E["ERP-NEW"]
  W --> O["ERP-OLD"]
  O <--> E
  O --> X["PC sous un bureau<br/>export chaque vendredi"]
  X --> C["Comptabilité"]
  F2 --> L["Réseau de la filiale rachetée"]
  L --- E
  Q["ZEUS"] --- O
```


*Combien y a-t-il d'entrées ? Que se passe-t-il le vendredi ? Qui est ZEUS ?*

C'est ce que l'on trouve en arrivant quelque part. Il y a deux entrées, et non une : le boîtier « provisoire » de 2017 donne sur le réseau de la filiale, lui-même relié au nouveau progiciel. `SRV-WEB3` laisse supposer un web 1 et un web 2, dont on ignore le sort. Deux progiciels se synchronisent, ce qui signale une migration jamais terminée.

**Ce qu'il fallait observer.** Un poste ordinaire, posé sous un bureau, porte un processus comptable. Il n'est ni sauvegardé, ni supervisé, ni inventorié, et quelqu'un l'éteindra un jour pour brancher un chargeur. Quant à `ZEUS`, personne ne sait. La bonne réponse n'est pas un plan de refonte. C'est une liste de trois questions : à quoi sert encore le boîtier de 2017, que fait le poste du vendredi, et qui se souvient de `ZEUS` ?

### Architecture 10 — Le système complet d'HELIOMED

```mermaid
flowchart TB
  I((Internet)) --> F["Pare-feu x2"]
  F --> M["Mandataire inverse"] --> L["Répartiteur"] --> W["Web x3"] --> A["Applicatif x1"] --> B[("Base")]
  N["180 nomades"] --> G["Passerelle d'accès distant"]
  P["620 postes"] --> L
  P -.-> D["Annuaire et résolution de noms"]
  W -.-> D
  A -.-> D
  K["Postes d'administration<br/>et prestataires"] -.-> A
  K -.-> B
  S["Sauvegarde"] -.-> B
  U["Production, Saint-Étienne"] -- lien de 2018 --> B
  T["Site de Nantes"] --- D
  Z["Services en ligne<br/>nombre inconnu"] -.- P
```


*Comparez ce schéma au schéma 1.1. Qu'avez-vous appris ?*

C'est le même système, avec ce que l'on a découvert au fil du cours. Les postes et les nomades sont apparus, comme l'annuaire et la résolution de noms, dont presque tout dépend, l'administration, les prestataires et le site de Nantes. Le trait vers la production porte maintenant une date.

**Ce qu'il fallait observer.** Ce schéma est plus exact, et moins lisible. Il ne remplace pas le schéma 1.1, qui servait à présenter le système à une direction. Il répond à une autre question, pour un autre lecteur. Et il reste incomplet, puisqu'une boîte avoue son ignorance : *nombre inconnu*. C'est peut-être la plus honnête du dessin.


## Annexe G — Pièges de lecture

### Lire les symboles

| Piège | Comment le déjouer |
|---|---|
| Lire un rôle comme une machine | Combien y en a-t-il réellement ? |
| Croire qu'un trait signifie une autorisation | Est-ce permis, ou seulement possible ? |
| Prendre une frontière dessinée pour une frontière réelle | Qu'est-ce qui empêche de passer ? |
| Prendre une identification pour une certitude | Un port et une position font un faisceau d'indices, pas une preuve |
| Croire un schéma à jour | Datez-le |
| Juger une anomalie sans demander sa date | Chaque anomalie a une histoire |
| Déduire une architecture de la taille de l'organisation | Cherchez la contrainte |

### Comprendre les composants

| Piège | Comment le déjouer |
|---|---|
| Confondre mandataire sortant et mandataire inverse | Sert-il à sortir, ou à entrer ? |
| Croire qu'un mandataire inverse voit toujours le contenu | Où le chiffrement est-il terminé ? |
| Oublier la seconde frontière d'une zone démilitarisée | Que pourrait atteindre un composant exposé ? |
| Confondre LDAP et authentification | LDAP interroge l'annuaire, d'autres mécanismes authentifient |
| Croire qu'un certificat chiffre | Il lie une identité à une clé, et le protocole chiffre |
| Croire que la base est la donnée | Elle n'en porte qu'une partie |
| Supposer qu'IPv4 avec traduction est universel | Vérifiez aussi IPv6 |
| Croire que deux réseaux sans fil annoncés sont deux segments | Où chacun aboutit-il ? |
| Oublier que le sans-fil contourne les murs du bâtiment | La clé donne-t-elle un accès interne ? |

### Juger une redondance ou une copie

| Piège | Comment le déjouer |
|---|---|
| Croire une redondance parce qu'elle est dessinée | Mêmes hôtes, stockage, site, alimentation ? Bascule testée ? |
| Oublier que la session peut annuler la redondance | Où vit la session ? |
| Confondre réplication et sauvegarde | La réplication copie aussi les suppressions |
| Confondre instantané et sauvegarde | Vit-il sur le même stockage ? |
| Confondre tolérance du métier, objectif et délai réel | Ce sont trois chiffres différents |

### Suivre les flux

| Piège | Comment le déjouer |
|---|---|
| Ne pas voir les composants reliés à rien | Annuaire et résolution : tout s'y connecte |
| Chercher une panne parmi les seuls composants dessinés | Déroulez les douze étapes |
| Oublier le poste de l'utilisateur | Une grande part des flux et des incidents en part |
| Prendre une adresse dans un journal pour l'origine | Y a-t-il une traduction ou un mandataire ? |
| Croire qu'un jeton autoporté ne peut pas être révoqué | À quel prix, et dans quel délai ? |
| Croire qu'une file asynchrone protège de tout | Elle déplace la panne vers une accumulation silencieuse |
| Oublier de rendre un consommateur idempotent | Un message peut arriver deux fois |

### Lire le cloud et les tiers

| Piège | Comment le déjouer |
|---|---|
| Oublier le prestataire | Il est au cœur de l'administration, même dessiné en marge |
| Croire que rien n'est possible sur un service en ligne | Agissez sur la configuration, les identités et les données |
| Lire une grappe par ses instances | Cherchez l'entrée, les services, l'état, le plan de contrôle |
| Oublier le stockage objet, faute de lien réseau | Qui possède la clé ? |

### Concevoir et critiquer

| Piège | Comment le déjouer |
|---|---|
| Placer un dispositif au périmètre en croyant tout couvrir | Que ne voit-il pas ? |
| Proposer dix améliorations | Une seule a ses chances |
| Transposer un chiffre d'exploitation tiré d'un corrigé | Ce sont des données de scénario |


## Annexe H — Ce qui n'est jamais dessiné

Passez cette liste sur tout schéma, systématiquement.

- [ ] **Résolution de noms** : sa panne arrête presque tout, de façon différée.
- [ ] **Annuaire** : dessiné parfois, presque jamais relié.
- [ ] **Synchronisation d'horloge** : sa dérive provoque des refus d'authentification.
- [ ] **Chemins d'administration** : la voie la plus courte vers la compromission totale.
- [ ] **Postes de travail** : le point de départ d'une grande part des flux et des incidents.
- [ ] **Postes des prestataires** : hors inventaire, avec des droits d'administration.
- [ ] **Sauvegardes et leur chemin** : le serveur est parfois dessiné, rarement son trajet.
- [ ] **Services en ligne** : ils ne sont pas chez vous, donc absents.
- [ ] **Liens avec les partenaires** : anciens et oubliés.
- [ ] **Certificats et leur autorité** : invisibles tant qu'ils fonctionnent.
- [ ] **Environnements de recette** : souvent des données de production, moins protégées.
- [ ] **Collecte de journaux** : un flux d'exploitation, rarement représenté.
- [ ] **Versions** : sans elles, on ne peut pas raisonner sur l'obsolescence.
- [ ] **Le temps** : un schéma est un instantané, sans histoire ni migration en cours.

Essayez de tous les dessiner sur votre schéma : la page devient vite illisible. C'est pour cela qu'ils n'y sont pas, et c'est pour cela qu'il faut savoir qu'ils existent.


## Annexe I — Les cinq actions et leurs emplacements

| Action | Où c'est possible | Où c'est difficile ou impossible |
|---|---|---|
| **Observer** | Pare-feu, mandataires, commutateurs, postes, serveurs | Un flux chiffré que l'on ne termine pas, un tiers |
| **Filtrer** | Pare-feu, mandataires, entre segments | Dans un segment sans mécanisme dédié, chez un tiers |
| **Authentifier** | Mandataire inverse, applicatif, annuaire, accès distant | Entre serveurs qui se font confiance par adresse |
| **Segmenter** | Entre zones, entre segments, sur le poste | Dans un segment, sans mesure explicite |
| **Journaliser** | Tout composant qui voit ou qui décide | Là où aucun composant ne journalise |

Les deux points les plus riches sont le **mandataire inverse**, qui voit en clair, filtre, authentifie et journalise, mais seulement ce qui le traverse, et l'**applicatif**, le seul à connaître à la fois l'utilisateur réel et l'action métier.

Face à un emplacement impossible, on déplace l'action, on la remplace, ou l'on déclare la zone non couverte. Sur un service en ligne, « impossible » signifie « pas sur ses couches internes » : il vous reste la configuration, les identités, les données et les journaux exposés.


## Annexe J — Grille de conception et registre des compromis

### J.1 Fiche de contraintes

```text
SERVICE         formulé côté métier :
UTILISATEURS    Combien :            Où :               Quand :
DONNÉES         Nature :             Sensibilité :
DISPONIBILITÉ   Interruption tolérable :
                Perte de données tolérable :
PERFORMANCE     Temps de réponse :   Volume :
COÛT            Investissement :     Récurrent :
EXPLOITATION    Personnes réellement disponibles :      (la ligne décisive)
SÉCURITÉ        Exposition nécessaire :
CONFORMITÉ      Obligations :        Preuve à produire :
HISTOIRE        Existant à intégrer :
                Ce qu'on ne peut pas changer :
```


### J.2 Registre des compromis

| Compromis | Contrainte privilégiée | Contrainte dégradée | Conséquence acceptée | Décideur | Date | Revoir si |
|---|---|---|---|---|---|---|
| | | | | | | |

C'est le vrai livrable d'une conception. Le schéma montre le résultat, le registre montre pourquoi.

### J.3 Ce qui reste à vérifier

| À vérifier | Pourquoi | Qui | Avant quand |
|---|---|---|---|
| | | | |

Une proposition sans cette section est un engagement déguisé.

### J.4 Grille de critique en six points

```text
1. POINT FORT          Ce qui est bien pensé, et pourquoi (toujours en premier)
2. POINT FAIBLE        Ce qui est fragile, et sous quelle condition
3. POINT DE RUPTURE    Ce qui n'a pas de doublure
4. DÉPENDANCE CACHÉE   Ce dont tout dépend et qui n'est pas dessiné
5. RISQUE PRINCIPAL    Le scénario le plus probable et le plus coûteux
6. AMÉLIORATION        Une seule, avec son coût et son effet
```


La restitution tient en cinq lignes : ce qui fonctionne, ce que j'ai observé, ce que je n'ai pas su, le risque, ce que je propose.


## Annexe K — Raccordement aux autres cours

L'architecture détermine une bonne part de ce que les autres disciplines pourront faire. Voici où poursuivre dans la Bibliothèque.

| Ce que l'architecture détermine | Où poursuivre |
|---|---|
| Ce que l'on peut arrêter, donc corriger, et les fenêtres de maintenance | [Maintien en condition de sécurité (MCS)](../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) |
| Les chemins d'administration, la fédération, les comptes privilégiés | [Identités et contrôle d'accès](../../../cyber/hardening/identites-et-controle-d-acces.md) |
| Les points de passage où observer, et la durée de conservation des journaux | [Analyste SOC](../../../cyber/detection/analyste-soc/index.md) |
| Ce que l'on peut isoler, et si l'on peut encore administrer | [Réponse à incident](../../../cyber/detection/reponse-a-incident/index.md) |
| La façon dont une attaque peut traverser l'architecture | [Threat modeling](../../../cyber/notions/threat-modeling.md) |
| Le découpage en zones et le filtrage | [Segmentation réseau](../../../cyber/notions/segmentation-reseau.md), [Zero Trust](../../../cyber/notions/zero-trust.md) |
| L'annuaire et ses dépendances | [Active Directory](../../active-directory/active-directory/index.md) |
| Les certificats, leur autorité et leur renouvellement | [Certificats numériques et PKI en entreprise](../../../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) |
| Les copies, la reprise et leurs tests | [Sauvegardes et reprise d'activité](../../../cyber/gouvernance/sauvegardes-et-reprise-d-activite/index.md) |
| Les bases du réseau | [Réseau](../../reseau/reseau/index.md) |
| Les conteneurs et leur orchestration | [Docker](../../conteneurs/docker/index.md), [Kubernetes](../../conteneurs/kubernetes/index.md), [Conteneurs — Docker & Kubernetes](../../conteneurs/conteneurs-docker-kubernetes/index.md) |

Chacune de ces disciplines a sa limite. Une architecture est un compromis accumulé avec le temps. Un inventaire n'est jamais le système. La détection ne voit que là où l'on regarde. La réponse à incident oblige à décider sans tout savoir. Les droits, eux, s'accumulent et se réduisent rarement d'eux-mêmes. Garder ces limites en tête évite d'attendre d'un outil ce qu'il ne peut pas donner.


## Annexe L — Checklists

### L.1 — Devant un schéma inconnu

- [ ] Y a-t-il une légende ?
- [ ] De quand date-t-il ?
- [ ] Pour qui a-t-il été fait ?
- [ ] De quelle vue s'agit-il : physique, logique, flux ou service ?
- [ ] Que représente une boîte ici ?
- [ ] Que représente un trait ?

### L.2 — Avant de croire à une sauvegarde

- [ ] Est-ce une réplication, un instantané ou une sauvegarde ?
- [ ] Sur quel stockage vit-elle ?
- [ ] Un compte d'exploitation compromis peut-il la supprimer ?
- [ ] Quand a-t-elle été restaurée pour de vrai ?

### L.3 — Avant de croire à une séparation sans fil

- [ ] Combien de réseaux sont annoncés ?
- [ ] Chacun aboutit-il dans un segment distinct ?
- [ ] Qu'est-ce qui filtre entre eux ?
- [ ] Contre quoi authentifie-t-on, et que se passe-t-il si ce service tombe ?

### L.4 — Avant de croire à un découplage asynchrone

- [ ] Que se passe-t-il si le consommateur est arrêté ?
- [ ] Qui supervise la taille de la file et l'âge du plus ancien message ?
- [ ] Le consommateur est-il idempotent ?
- [ ] Qui regarde la file d'échecs ?
- [ ] Les messages en attente sont-ils enregistrés sur disque ?

### L.5 — Avant de conclure à un point de rupture

- [ ] Est-ce un rôle ou une machine ?
- [ ] Combien d'exemplaires existent réellement ?
- [ ] Sont-ils sur des hôtes différents ?
- [ ] Partagent-ils le stockage, le site ou l'alimentation ?
- [ ] La bascule a-t-elle été testée, et quand ?
- [ ] Où vivent les sessions ?

### L.6 — Avant d'affirmer le rôle d'un composant

- [ ] Sur quels indices : port, position, connexions ?
- [ ] Le port peut-il être non standard ?
- [ ] Le composant cumule-t-il deux rôles ?
- [ ] Qu'est-ce qui confirmerait l'hypothèse ?
- [ ] Ai-je écrit « probablement » ?

### L.7 — Avant de critiquer

- [ ] Ai-je demandé la date et le motif ?
- [ ] Ai-je commencé par un point fort ?
- [ ] Ai-je une seule recommandation ?
- [ ] Ai-je chiffré son coût ?

### L.8 — Avant de concevoir

- [ ] Le service est-il formulé du côté du métier ?
- [ ] L'interruption tolérable est-elle chiffrée ?
- [ ] La perte de données tolérable est-elle chiffrée ?
- [ ] Combien d'exploitants sont disponibles ?
- [ ] Qu'accepte-t-on de perdre ?
- [ ] Ai-je envisagé de renoncer à une fonctionnalité ?

### L.9 — Avant de livrer une conception

- [ ] Le registre des compromis est-il écrit ?
- [ ] Contient-il des conditions de réexamen ?
- [ ] Ai-je listé ce qui reste à vérifier ?
- [ ] L'organisation, telle qu'elle est, saura-t-elle exploiter cette architecture ?

### L.10 — Avant de placer un dispositif

- [ ] Que voit-il depuis cet emplacement ?
- [ ] Que ne voit-il pas ?
- [ ] Quelle part des flux y passe ?
- [ ] Est-ce le point le plus riche disponible ?
- [ ] Que déclare-t-on non couvert ?
