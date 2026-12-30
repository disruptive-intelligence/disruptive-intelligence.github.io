---
title: Chapitre 6 — Le poste utilisateur
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

Ce chapitre est placé dans la première partie parce que c'est du poste que partent la plupart des flux et beaucoup d'incidents, alors qu'il ne figure presque jamais sur un schéma.

## 6.1 Le grand absent

Le premier réflexe d'un débutant est de lire une architecture de gauche à droite : Internet, puis le pare-feu, puis le serveur. Dans une organisation ordinaire, pourtant, la plupart des connexions partent d'un poste, pas d'Internet. Et nombre de compromissions commencent là.

Pourquoi n'est-il pas dessiné ? D'abord parce qu'il y en a des centaines, et que les représenter rendrait le schéma illisible. Ensuite parce qu'on les croit uniformes, ce qu'ils ne sont pas. Souvent, ils relèvent d'une autre équipe. Enfin, on considère qu'ils ne « produisent » rien. C'est une erreur : ils consomment tout et accèdent à tout.

Sur un schéma sans poste, vous ne voyez donc ni le point de départ de la plupart des flux, ni une part essentielle de la surface d'attaque. C'est l'une des omissions les plus lourdes des schémas d'architecture.

## 6.2 Ce qu'un poste contient et ce qu'il ouvre

```mermaid
flowchart TB
  P["POSTE"]
  P --> I((Internet))
  P --> SL[Services en ligne]
  P --> SI["Serveurs internes<br/>fichiers, applications,<br/>messagerie, bases"]
  P -.dépendance.-> AN[Annuaire]
  P --- SA[Stockage amovible]
```


Un poste contient des identifiants en mémoire : le compromettre donne accès à ce que son utilisateur peut atteindre. Il contient des documents locaux, donc souvent des copies de données sensibles. Il garde des accès enregistrés, comme des mots de passe de navigateur, des clés et des jetons, dont le [chapitre 33](../05-partie-v-les-flux/05-chapitre-33-suivre-un-secret.md) parlera. Il héberge des logiciels que l'on ne maîtrise pas toujours, à commencer par les extensions de navigateur et, de plus en plus, des assistants d'intelligence artificielle capables d'agir au nom de l'utilisateur.

Il contient surtout des sessions déjà ouvertes vers des services en ligne, et c'est ce que l'on sous-estime le plus. Un second facteur d'authentification protège la connexion ; il ne protège pas une session en cours. Un poste compromis peut donc hériter des sessions actives sans avoir à s'authentifier. C'est le modèle économique des logiciels voleurs d'informations, décrits dans [Cartographie des écosystèmes cybercriminels](../../../../cyber/cti/cartographie-des-ecosystemes-cybercriminels/index.md).

Ce que le poste ouvre, c'est tout ce que son utilisateur a le droit d'atteindre. Et le poste ne fait, par lui-même, aucune distinction entre un accès légitime et un accès détourné.

## 6.3 Les quatre types de postes

Le poste **fixe interne**, raccordé au réseau de l'organisation, est le cas de référence. Le poste **nomade** est partout ; il n'est plus derrière le pare-feu, sauf quand un tunnel l'y ramène. Le poste **virtualisé** s'exécute dans le centre de données, et l'utilisateur n'en voit que l'écran : les données ne sortent pas, mais tout dépend du réseau. Le poste **non maîtrisé**, personnel ou appartenant à un prestataire, est souvent le cas le plus mal traité, et le [§38.4](../06-partie-vi-lire-une-architecture/03-chapitre-38-les-tiers-sur-un-schema.md#384-le-cas-du-prestataire-dinfogerance) y reviendra.

Le poste nomade bouscule le raisonnement en zones du [chapitre 5](05-chapitre-5-les-grandes-zones.md). Il n'est plus dans la zone interne, et pourtant il y accède. Deux configurations existent.

```mermaid
flowchart TB
  subgraph A["A. Tunnel complet"]
    PA[Poste] == tunnel ==> RA[Réseau interne]
    RA --> SA[Serveurs internes]
    RA --> IA((Internet))
  end
  subgraph B["B. Tunnel partiel"]
    PB[Poste] == tunnel ==> RB[Réseau interne] --> SB[Serveurs internes]
    PB --> IB((Internet))
  end
```


Avec un tunnel **complet**, tout le trafic remonte vers le réseau interne et les contrôles de l'organisation s'appliquent, au prix d'un lien central qui porte tout le trafic Internet des nomades. Avec un tunnel **partiel**, seul le trafic interne passe par le tunnel. Le lien est soulagé, mais le trafic Internet du poste échappe au filtrage et aux journaux centraux, sauf si un autre dispositif prend le relais sur le poste ou dans le cloud.

Ce second mode crée une situation que l'on interdirait sur un serveur : le poste est relié en même temps au réseau interne et à Internet, sans équipement entre les deux. C'est un composant à cheval, et il y en a des centaines. L'ANSSI recommande d'ailleurs, pour le nomadisme, de faire passer l'ensemble des flux par le système d'information de l'organisation[^c6-nomade]. D'autres organisations choisissent un troisième modèle, où l'accès se fait application par application, après vérification de l'identité et de l'état du poste ; c'est l'approche dite *Zero Trust*, présentée dans [Zero Trust](../../../../cyber/notions/zero-trust.md).

Devant un schéma, demandez donc toujours : *les postes nomades passent-ils par le même chemin que les postes internes ?*

### Trois tailles — les postes

| | Atelier Martin | HELIOMED | Novaris |
|---|---|---|---|
| Nombre | 35 | 620 | Environ 11 000 |
| Nomades | 3 | 180 | Environ 4 000 |
| Postes non maîtrisés | Oui, le portable personnel du gérant | Prestataires, encadrés en principe | Encadrés, avec un accès dédié |
| Postes virtualisés | Non | Pour certains prestataires | Pour plusieurs métiers |

Atelier Martin n'a pas de poste virtualisé, mais pas *parce qu'elle est petite*. Elle n'en a pas parce qu'aucune contrainte ne le justifie : pas de prestataire distant, pas de données à confiner, pas de parc hétérogène à uniformiser. Une entreprise de 35 personnes avec des sous-traitants dans trois pays en aurait peut-être un.

## 6.4 Le poste dans les flux

Reprenons les trois familles de flux du point de vue du poste. Ses *flux métier* sont les requêtes web, l'ouverture de fichiers, la messagerie et l'impression. Ses *flux de dépendance* commencent dès le démarrage : obtention d'une adresse, résolution de noms, ouverture de session auprès de l'annuaire, validation de certificats. Ses *flux d'exploitation* comprennent la remontée d'inventaire, la télémétrie de sécurité, la distribution de logiciels et, parfois, la sauvegarde.

Le moment le plus méconnu est l'ouverture de session. Un poste interne interroge l'annuaire, applique des politiques, monte des lecteurs réseau, synchronise son horloge. Si l'un de ces éléments manque, l'utilisateur voit un poste « lent » ou « bloqué », et le diagnostic est difficile parce qu'aucun de ces flux n'est sur le schéma.

### Scénario — l'ouverture de session prend cinq minutes

Sur un seul site, les sessions s'ouvrent très lentement. La première idée est que les postes sont vieux. En réalité, l'un des flux d'ouverture attend l'expiration d'un délai : un lecteur réseau injoignable, un contrôleur d'annuaire trop lointain, une politique qui fait référence à un serveur disparu. Le schéma aurait dû montrer ce que fait un poste au démarrage, ce qu'il ne fait presque jamais.

Un indice aide à s'orienter. Une lenteur qui *varie* évoque une question de charge. Une lenteur *constante*, reproductible à la seconde près, évoque un délai d'attente sur quelque chose d'injoignable. C'est une piste à explorer en premier, pas une conclusion : une lenteur constante peut aussi venir d'un traitement systématiquement coûteux, d'une résolution de noms lente mais réussie ou d'un chiffrement mal négocié.

## 6.5 🔬 Mini-lab 3 — Où commence le flux ?

L'objectif est de reconstituer le point de départ réel d'un incident. Comptez vingt minutes.

Une organisation de 400 personnes a subi une attaque : un rançongiciel a chiffré un serveur de fichiers. Le schéma d'architecture montre Internet, puis le pare-feu, la zone démilitarisée, les serveurs internes et le serveur de fichiers.

1. À en croire ce schéma, par où l'attaquant est-il entré ?
2. Qu'est-ce que le schéma ne permet pas d'envisager ?
3. Quelles hypothèses testeriez-vous en premier ?

**Corrigé**

Le schéma suggère une entrée par Internet, à travers la zone démilitarisée. C'est la seule voie qu'il représente.

Il ne permet pas d'envisager le poste utilisateur, qui n'y figure pas, ni le poste nomade, ni le prestataire, ni un support amovible, ni un message piégé. Il ne montre pas davantage la passerelle d'accès distant.

Deux familles d'hypothèses méritent d'être testées en premier. La première est le poste ou l'identité de l'utilisateur : pièce jointe ouverte, identifiants dérobés, session détournée. La seconde est l'équipement de bordure, passerelle d'accès distant ou pare-feu, dont les vulnérabilités sont très exploitées depuis quelques années. Dans les deux cas, le serveur de fichiers a probablement été atteint avec des droits valides, depuis l'intérieur.

La leçon est la suivante : un schéma qui ne montre pas les postes oriente le diagnostic vers la mauvaise hypothèse. Ce n'est pas un défaut du dessin ; c'est un défaut de lecture, si le lecteur oublie ce qui n'est pas dessiné.

## 6.6 🔴 FIL ROUGE — décembre 2025 : 620 postes invisibles

Amélie demande à Malik où sont les postes sur le schéma 1.1. « Ils ne sont pas dessinés. Il y en a 620, ça n'aurait pas de sens. » Elle pose alors trois questions.

Combien de postes nomades ? Cent quatre-vingts, près d'un tiers du parc. Comment reviennent-ils sur le réseau interne ? Par un tunnel, vers une passerelle d'accès distant qui n'est pas dessinée non plus. Y a-t-il des postes non maîtrisés ? Oui : ceux des prestataires de l'infogérant, qui administrent des serveurs.

La troisième réponse est celle qui compte. Des postes qu'HELIOMED ne maîtrise pas disposent d'un accès d'administration à ses serveurs. Ils ne figurent sur aucun schéma ni dans aucun inventaire, et personne n'en connaît le nombre. La deuxième soulève une question qu'Amélie ne sait pas encore formuler : le tunnel est-il complet ou partiel ? En décembre 2025, personne chez HELIOMED ne connaît la réponse.

Elle note : *le schéma montre ce qui est à nous. Il ne montre ni ce qui vient de l'extérieur, ni ce qui appartient à d'autres, alors que c'est par là que passent les accès les plus puissants.*

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « L'utilisateur a cliqué » | Un poste est peut-être compromis | Ce qui compte n'est pas le clic, c'est ce que ce poste atteint |
| « Ils sont en télétravail » | Ce sont des postes nomades | Tunnel complet, partiel, ou accès par application ? |
| « C'est un poste perso » | Un poste non maîtrisé | Qu'atteint-il, et avec quels droits ? |
| « Le poste rame » | Une lenteur | Constante ou variable ? La réponse oriente, elle ne conclut pas |

## Synthèse mentale du chapitre 6

Le poste est le point de départ de la plupart des flux et le grand absent des schémas. Il contient des identifiants, des documents, des accès enregistrés et des sessions déjà ouvertes, que le second facteur ne protège pas. Il ouvre tout ce que son utilisateur peut atteindre.

Il existe des postes fixes, nomades, virtualisés et non maîtrisés. Le nomade remet en cause le raisonnement en zones, et il faut toujours savoir si son tunnel est complet ou partiel. Une ouverture de session lente et constante évoque un flux de dépendance injoignable. Enfin, un schéma sans postes conduit à chercher l'origine d'un incident au mauvais endroit.

**Questions de vérification**

1. Un poste protégé par un second facteur d'authentification est compromis. Pourquoi l'attaquant peut-il tout de même accéder à des services en ligne ?
2. Quelle différence y a-t-il entre un tunnel complet et un tunnel partiel, et que perd-on avec le second ?
3. Citez trois flux de dépendance utilisés à l'ouverture d'une session.

[^c6-nomade]: ANSSI, *Recommandations sur le nomadisme numérique*. https://messervices.cyber.gouv.fr/guides/recommandations-sur-le-nomadisme-numerique
