---
title: Chapitre 42 — Microservices, fonctions et services en ligne
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VII — Les architectures modernes
  - index.md
---

## 42.1 Pourquoi le schéma explose

Découper une application en dix services multiplie par dix le nombre de boîtes, et par bien davantage le nombre de relations possibles. Une application monolithique est une seule boîte, sans flux réseau interne. Trois niveaux donnent deux liens. Dix services peuvent en avoir jusqu'à quarante-cinq.

On y gagne que chaque service évolue et se déploie indépendamment. On y perd la lisibilité, et la capacité de répondre simplement à la question « qu'est-ce qui tombe si ceci tombe ? ».

## 42.2 Le changement de nature qu'on sous-estime

Dans un monolithe, un appel entre deux modules peut échouer, mais pas *à cause du réseau*. Entre deux microservices, si. Ce qui apparaît n'est donc pas l'échec, c'est une nouvelle famille d'échecs : l'appel peut être perdu, dupliqué, retardé, ou réussir sans que l'appelant le sache.

Il faut alors concevoir ce qui n'existait pas. Si l'appel échoue, on réessaie, au risque de doubler une action. S'il est lent, on fixe un délai maximal, et l'on décide de ce qui se passe quand il expire. Si le service appelé est saturé, un mécanisme appelé *disjoncteur* cesse de l'appeler au lieu d'aggraver la situation. Si l'ordre compte, il faut une orchestration.

Le plus coûteux est la *cohérence*. Dans un monolithe, la base garantit qu'une opération réussit entièrement ou pas du tout. Entre deux services, elle peut réussir d'un côté et échouer de l'autre. Quatre approches y répondent. La **transaction distribuée** fait valider ou annuler partout par un coordinateur ; elle est lourde et souvent évitée. La **compensation** associe à chaque étape une action inverse ; il faut les écrire toutes. La **cohérence différée** accepte un état incohérent pendant un temps ; le métier doit y consentir. L'**idempotence** garantit que rejouer une action donne le même résultat ; elle se conçoit dans chaque service.

Ce n'est donc pas une impossibilité technique. C'est un coût de conception nouveau, et une décision métier : quel état intermédiaire accepte-t-on ?

## 42.3 Comment on lit malgré tout

On ne lit pas un schéma de microservices en entier. Trois questions guident la lecture :

1. **Quel est le chemin d'une requête type ?** Un seul parcours, pas la carte complète.
2. **Quels services sont sur ce chemin ?** Ce sont eux qui comptent.
3. **Lesquels n'ont pas d'alternative ?** Ce sont les points de rupture.

On suit donc un service et l'on remonte ses dépendances, comme au [§35.4](../05-partie-v-les-flux/07-chapitre-35-du-serveur-au-service.md#354-la-methode-en-cinq-etapes). Le *traçage distribué*, qui attribue un identifiant à chaque requête et le propage d'un service à l'autre, fournit ce parcours automatiquement quand il est en place.

### Scénario — un service lent en fait tomber cinq

Cinq services deviennent indisponibles, un sixième est seulement lent. On croit à une panne générale. En réalité, le service lent bloque ceux qui l'appellent, qui bloquent à leur tour leurs propres appelants. Le schéma aurait dû indiquer les délais maximaux et ce qui se passe à leur expiration. Il fallait un disjoncteur.

Cette propagation est contre-intuitive : *la lenteur se propage souvent plus loin que la panne*. Un service arrêté échoue vite. Un service lent immobilise ceux qui l'attendent.

### À reconnaître — la passerelle d'interfaces applicatives

Une **passerelle d'interfaces applicatives**, ou *API gateway*, est une façade contrôlée devant un ensemble d'interfaces. Quand dix services exposent chacun la leur, chacun devrait gérer l'authentification, les quotas, les versions et la journalisation. La passerelle centralise ce qui est commun et laisse aux services ce qui est métier.

Son recouvrement avec le reverse proxy est réel, et un même produit joue souvent les deux rôles. Une question permet de trancher : *existe-t-elle parce que l'on publie des applications, ou parce que l'on gouverne des interfaces ?* Le reverse proxy connaît un nom et un chemin. La passerelle connaît une opération, un appelant et un quota.

Elle crée un point de passage obligé, donc un point de rupture, avec une configuration qui grossit. Elle risque aussi de devenir un fourre-tout où l'on place de la logique métier. Côté sécurité, elle vérifie en général *qui* appelle, pas si cet appelant a le droit de lire *cet objet précis*. Cette vérification reste au service, et son absence est la première faiblesse du classement OWASP consacré aux interfaces applicatives[^c42-owasp].

### À reconnaître — le consensus distribué

Vous n'aurez pas à l'implémenter, mais il faut comprendre pourquoi c'est difficile. Plusieurs machines doivent se mettre d'accord sur un état commun, malgré les pannes, les délais et les messages perdus. Copier une donnée est facile à dessiner. Maintenir un état cohérent entre des nœuds qui ne savent pas si l'autre est lent ou mort est un tout autre problème.

On le retrouve partout où il faut décider collectivement : quel nœud est le maître, quelle configuration est la bonne, dans quel ordre les écritures ont eu lieu. Les orchestrateurs, les bases distribuées et le stockage réparti en dépendent. **Raft** et **Paxos** sont les noms d'algorithmes que vous entendrez. Leur présence signale un système distribué, avec un quorum et ses propres modes de panne.

Une règle générale en découle : un système qui garantit une forte cohérence entre plusieurs nœuds le paie en disponibilité ou en performance. Ce n'est pas un défaut, c'est un arbitrage. Quand on vous dit « c'est du Raft », demandez combien il y a de membres, et ce qui se passe si la majorité est perdue.

## 42.4 La communication asynchrone

Un second modèle de communication change complètement la nature des pannes.

### Le principe

Jusqu'ici, tout était **synchrone** : A appelle B et attend sa réponse. Dans le modèle **asynchrone**, A dépose un message chez un intermédiaire et continue. B le traite quand il peut.

![Un appel direct entre deux services, puis un échange par une file de messages](../../../../assets/architecture-des-systemes-d-information-ch42-synchrone-asynchrone.svg){ width="743" }

*A attend B, ou A dépose un message et continue.*

Cet intermédiaire, appelé file de messages, *broker* (courtier) ou bus d'événements, change trois choses. A ne sait plus si B a traité : il sait seulement qu'il a déposé. Si B tombe, A continue, et les messages s'accumulent. Et le diagnostic change, parce que le lien entre la cause et l'effet se distend dans le temps.

### Ce que le découplage fait gagner

B peut tomber sans arrêter A, et le service reste disponible pour l'utilisateur. La file absorbe les pointes de charge. On peut ajouter des consommateurs pour aller plus vite. Un même événement peut intéresser plusieurs services sans que l'émetteur les connaisse. Et chacun évolue à son rythme.

L'avant-dernier gain est le plus structurant. On peut ajouter un consommateur sans toucher à l'émetteur. Mais on ne sait plus, en lisant le code de A, ce que son message déclenche.

### Les sept problèmes qu'on achète

1. **L'accumulation** : si B est plus lent que A, la file grandit. Que fait-on quand elle est pleine ?
2. **Le retard** : le traitement n'est plus immédiat. Le métier l'accepte-t-il ?
3. **Les doublons** : un message peut être livré deux fois.
4. **L'ordre** : deux messages peuvent être traités dans le désordre.
5. **Le rejeu** : que fait-on d'un message qui échoue, et combien de fois le retente-t-on ?
6. **Le message empoisonné** : un message qui échoue toujours peut bloquer la file.
7. **L'observabilité** : A a déposé à 10 heures, B a échoué à 14 heures. Qui fait le lien ?

Les doublons se découvrent tard et coûtent cher. Beaucoup de systèmes garantissent *au moins une* livraison, pas *exactement une*. Un ordre de débit livré deux fois débite deux fois, sauf si le consommateur sait reconnaître qu'il l'a déjà traité. C'est l'idempotence.

Le message empoisonné, lui, est écarté vers une **file d'échecs**, souvent appelée *dead-letter queue*. Bien souvent, personne ne la regarde, et c'est là que finissent les messages perdus.

### Les trois topologies à reconnaître

La **file point à point** porte des travaux à exécuter : un message, un consommateur, et le message disparaît une fois traité. La **publication avec abonnement** porte des événements métier, comme « une commande a été passée » : un message, plusieurs destinataires, et l'émetteur ignore combien l'écoutent. Le **journal d'événements** conserve les messages dans l'ordre ; chaque consommateur les lit à son rythme et peut rejouer l'historique. Apache Kafka est le nom que vous entendrez le plus souvent.

Ce dernier modèle est à la fois un flux et un stockage. Il contient l'historique, et porte donc des données au sens du [chapitre 32](../05-partie-v-les-flux/04-chapitre-32-suivre-une-donnee.md), avec les copies, les durées de conservation et les obligations qui vont avec.

### Le point de rupture déplacé

Le broker devient le composant dont tout dépend. S'il tombe, les producteurs ne peuvent plus déposer : ils échouent, ou accumulent chez eux. Les consommateurs ne reçoivent plus rien, et ne le signalent pas : ils attendent. Les messages en attente sont perdus s'ils n'étaient pas enregistrés sur disque.

Un consommateur privé de messages ressemble exactement à un consommateur qui n'a rien à faire. C'est la même difficulté que pour une collecte de journaux interrompue. La protection consiste à superviser les messages déposés, les messages consommés, la taille de la file et l'âge du plus ancien message.

### Scénario — les commandes ne partent plus depuis trois jours

Le site de commande fonctionne, les clients reçoivent leur confirmation, et rien n'arrive en logistique. On cherche un problème dans le système logistique. En réalité, le consommateur est arrêté, et les messages s'accumulent. Il n'y a d'erreur nulle part : chaque composant fait exactement ce qu'on lui demande.

C'est le scénario le plus caractéristique de l'asynchrone. Le découplage a parfaitement fonctionné. A n'a pas été affecté par la panne de B, et c'est précisément pour cela que personne n'a rien vu.

### Scénario — le rejeu produit des doublons

Après un incident, des opérations métier apparaissent en double. On croit à un défaut de l'application. En réalité, des messages ont été rejoués, et le consommateur n'était pas idempotent. Le schéma n'aurait rien montré, car il s'agit d'une propriété du consommateur, pas de la topologie.

### Quand choisir l'asynchrone

Si l'utilisateur attend le résultat, ou si ce résultat doit être cohérent immédiatement, le synchrone s'impose. L'asynchrone convient quand le traitement est long, quand plusieurs services doivent réagir au même événement, quand la charge arrive par pointes, ou quand le service appelé est lent et peu fiable.

### Contrainte et coût — l'asynchrone

Il découple la disponibilité de deux services, absorbe les pointes, permet plusieurs consommateurs et autorise le rejeu. Il coûte un broker dont tout dépend, une accumulation silencieuse possible, des doublons à gérer partout et, avec un journal d'événements, un stockage de données à part entière.

### Trois tailles — l'asynchrone

Atelier Martin n'a pas de broker, et rien ne le justifierait. HELIOMED a une file pour les remontées de ses dispositifs médicaux, parce qu'ils émettent en continu et que le traitement ne doit pas les bloquer. Novaris a un bus d'événements central, parce que sept systèmes doivent réagir à une même commande.

### Vocabulaire de réunion — l'asynchrone

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est asynchrone » | Un intermédiaire porte les messages | Que se passe-t-il si le consommateur est arrêté ? |
| « Il y a du retard dans la queue » | Les messages s'accumulent | Quel est l'âge du plus ancien ? |
| « On a mis un retry » | On réessaie automatiquement | Le consommateur est-il idempotent ? |
| « C'est parti dans la DLQ » | Le message est dans la file d'échecs | Qui la regarde ? |
| « On publie un événement » | Publication avec abonnement | Combien de services l'écoutent ? |
| « Le broker est down » | Le courtier de messages est indisponible | Les messages en attente étaient-ils enregistrés ? |

## 42.5 Les fonctions

Une **fonction** est du code exécuté à la demande, sans serveur visible. En lecture, il n'y a presque rien à dessiner entre deux appels. Le point de rupture est la plateforme, ainsi que les services appelés. Ce qui devient difficile, c'est de savoir *ce qui existe* : une fonction oubliée ne se remarque pas, alors qu'elle garde ses droits d'accès.

Deux propriétés surprennent. La première est le *démarrage à froid* : une fonction qui n'a pas été appelée depuis un moment répond plus lentement, le temps que la plateforme la charge. Le comportement dépend donc de la fréquence d'appel, ce qui déroute le diagnostic. La seconde est la *montée en charge presque sans frein* : la plateforme impose bien des plafonds, mais ils sont souvent plus élevés que ce que supporte la suite. Une base dimensionnée pour cent connexions ne survit pas à mille fonctions lancées ensemble. La contrainte s'est déplacée, elle n'a pas disparu.

## 42.6 Le service en ligne, boîte noire sur votre schéma

On le représente comme au [§38.2](../06-partie-vi-lire-une-architecture/03-chapitre-38-les-tiers-sur-un-schema.md#382-comment-on-les-represente), par une boîte noire dont on documente l'interface. Cinq questions l'accompagnent. Que peut-il atteindre chez nous ? Que faisons-nous s'il tombe ? Comment s'authentifie-t-on ? *Où sont nos données chez lui ?* *Que se passe-t-il si nous partons ?* Les deux dernières se posent souvent trop tard : après un incident pour l'une, au moment de partir pour l'autre.

Vous ne pouvez agir sur aucune de ses couches internes. Vous ne le corrigez pas et vous ne le redondez pas. Mais les cinq actions du [chapitre 43](../08-partie-viii-la-vue-cybersecurite/01-chapitre-43-ou-peut-on-agir.md) ne sont pas perdues pour autant : elles se déplacent.

| Action | Ce que vous pouvez malgré tout |
|---|---|
| **Observer** | Lire les journaux d'audit que le service expose |
| **Filtrer** | Restreindre les origines autorisées, passer par un intermédiaire d'accès |
| **Authentifier** | Presque tout : choisir le fournisseur d'identité et exiger un second facteur |
| **Segmenter** | Cloisonner par droits et par espaces, pas par réseau |
| **Journaliser** | Récupérer les journaux exposés et les conserver chez vous |

Vous perdez donc le contrôle de l'infrastructure, pas toute capacité d'action. Ce qui vous reste se situe au niveau de la configuration, des identités et des données. La richesse des journaux, la finesse des droits et la possibilité d'imposer un second facteur varient beaucoup d'un service à l'autre, et parfois selon l'abonnement. Ce sont des critères de choix, à évaluer *avant* de souscrire.

Un point mérite une vigilance particulière : les **applications connectées**. Un utilisateur peut autoriser une application tierce à lire sa messagerie ou ses fichiers, d'un simple clic. Cet accès repose sur un jeton, survit souvent à un changement de mot de passe et n'apparaît sur aucun schéma.

### Contrainte et coût

Les microservices font évoluer et grandir chaque service indépendamment, et font du réseau un composant du système. Les fonctions suppriment l'exploitation de serveurs, contre une dépendance complète à une plateforme. Le service en ligne est prêt à l'emploi, sans action possible sur son infrastructure.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a découpé en microservices » | Il y a plusieurs services indépendants | Combien d'appels sur le chemin d'une requête ? |
| « C'est du serverless » | Ce sont des fonctions | Qu'appellent-elles ? La base derrière tient-elle ? |
| « C'est un SaaS » | C'est un service en ligne | Que peut-il atteindre chez nous ? |
| « L'API est down » | Un service ne répond plus | Le vôtre, ou celui d'un tiers ? |

## Ce que vous savez à la fin des Parties VI et VII

Vous savez appliquer sept passes dans l'ordre et produire une page qui se termine par trois questions. Vous savez reconnaître une strate ancienne, une architecture insuffisante et une architecture excessive. Vous savez qu'un prestataire d'infogérance se trouve au cœur de la zone d'administration, même s'il est dessiné en marge.

Vous savez que, dans le cloud, la responsabilité se lit service par service, et qu'une sauvegarde y est un paramètre. Vous savez que le lien d'identités est le point le plus négligé d'une architecture hybride. Vous lisez un cluster par son entrée, ses services, son état et son plan de contrôle. Vous suivez un chemin plutôt qu'une carte dans un ensemble de microservices, et vous connaissez le prix du découplage asynchrone.

Il reste à savoir *où l'on peut agir* sur tout cela. C'est l'objet de la Partie VIII.

[^c42-owasp]: OWASP, *API Security Top 10*, édition 2023, « API1:2023 Broken Object Level Authorization ». https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/

---
