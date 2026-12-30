---
title: Chapitre 17 — L'infrastructure de clés
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 17.1 À quoi ça sert

L'infrastructure de clés, ou **PKI**, émet, publie et révoque des certificats. Le cours [Certificats numériques et PKI en entreprise](../../../../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) la détaille ; ce chapitre retient ce qui compte pour lire une architecture.

La formulation courante, « un certificat chiffre », est imprécise.

> Un certificat **lie une identité, ou un attribut, à une clé publique**, et cette liaison est attestée par une autorité au sein d'une chaîne de confiance.

Un certificat ne chiffre donc rien par lui-même. Il permet à un protocole de vérifier à qui l'on parle ; le chiffrement est ensuite assuré par le protocole. Il peut aussi servir à signer un document ou un logiciel, sans qu'aucun transport ne soit chiffré.

## 17.2 La chaîne de confiance, en une image

```mermaid
flowchart TB
  R["Autorité racine<br/>son certificat est installé sur les machines,<br/>elle reste hors ligne"] --> I["Autorité intermédiaire<br/>elle signe au quotidien"]
  I --> S["Certificat du serveur<br/>présenté au client"]
  S --> Q{"Le client fait-il confiance<br/>à cette chaîne ?"}
  Q -- oui --> OK[Connexion acceptée]
  Q -- non --> KO[Avertissement ou refus]
```


Le point décisif est la question que se pose le client : *à quelles autorités est-ce que je fais confiance ?* Un navigateur s'appuie sur une liste préinstallée d'autorités publiques. Une machine de votre organisation fait en plus confiance à votre autorité interne, si vous l'y avez déployée.

Un certificat émis par une autorité privée n'est donc reconnu que par les systèmes qui font confiance à cette chaîne : vos machines, si vous l'y avez installée ; celles d'un partenaire, si vous la lui avez transmise. Partout ailleurs, il provoquera un avertissement.

## 17.3 La révocation, et pourquoi elle est le maillon faible

Un certificat a une date d'expiration. Que faire s'il faut l'invalider avant ? L'autorité publie une liste de certificats révoqués, que le client télécharge, ou bien le client interroge un service dédié. Il vérifie alors que le certificat présenté n'y figure pas.

Mais que se passe-t-il si cette vérification échoue ? En mode strict, le client refuse la connexion, et l'on crée une indisponibilité. En mode souple, il l'accepte, et la révocation ne sert à rien. Le comportement varie fortement selon le client, le mécanisme et la configuration. Certains refusent, beaucoup acceptent, d'autres ne vérifient pas du tout. Les navigateurs s'appuient de plus en plus sur leurs propres listes compactes, tenues à jour par leur éditeur.

En architecture, on ne peut donc pas supposer qu'une révocation sera effective partout et tout de suite. Le remède consiste à raccourcir la durée de vie des certificats, ce qui réduit la fenêtre d'exposition sans dépendre d'un mécanisme fragile. C'est d'ailleurs la direction prise pour les certificats publics des sites web : leur durée maximale est passée à 200 jours en mars 2026, passera à 100 jours en mars 2027, puis à 47 jours en mars 2029[^c17-sc081]. Un renouvellement manuel n'est plus tenable à ce rythme. L'automatisation devient une exigence d'architecture, et non un confort.

### À reconnaître — le HSM

Un **HSM**, ou module matériel de sécurité, est un équipement qui protège des clés cryptographiques et exécute lui-même les opérations qui les utilisent. Il répond à une question fondamentale : *où vit réellement la clé privée ?*

Si elle se trouve dans un fichier sur un serveur, quiconque accède à ce serveur, ou à ses sauvegardes, peut l'obtenir. Avec un HSM, la clé peut être *utilisée* sans jamais être *exportée* comme un simple fichier. L'application demande une signature ou un déchiffrement, l'équipement l'exécute et renvoie le résultat. La clé ne sort pas.

![Une carte HSM au format PCIe, destinée à être installée dans un serveur](../../../../assets/architecture-des-systemes-d-information-hsm.webp)

*Un HSM sous forme de carte : la clé reste à l'intérieur, et le bloc noir protège les composants. Image : Alexander Klink, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NCipher_nShield_F3_Hardware_Security_Module.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

On le rencontre à la racine d'une autorité de certification, pour signer du code ou des micrologiciels, dans les paiements, et partout où une clé compromise aurait des conséquences difficiles à réparer. Les fournisseurs cloud en proposent aussi sous forme de service.

Il ajoute une dépendance : s'il est indisponible, les opérations échouent. Il pose une question de sauvegarde délicate, puisqu'une clé que l'on ne peut pas exporter ne se copie pas comme un fichier ; des mécanismes de séquestre existent, eux-mêmes sensibles. Il est onéreux et demande une exploitation spécialisée, avec parfois une *cérémonie de clés* réunissant plusieurs porteurs.

Quand on vous dit « la racine est dans un HSM », c'est bon signe : demandez s'il est redondé et où se trouve le séquestre. Quand on vous dit « la clé est dans un fichier sur le serveur », rappelez-vous qu'elle est aussi dans les sauvegardes.

## 17.4 S'il disparaît

Rien ne se passe immédiatement. Puis, à chaque expiration de certificat, un service tombe, sans préavis et sans lien apparent avec la panne. Avec des certificats de courte durée, ce délai se compte en jours plutôt qu'en mois : l'infrastructure de clés devient alors une dépendance quotidienne, à redonder et à surveiller comme telle.

### Scénario — un service tombe sans que rien n'ait changé

Un service refuse les connexions à une heure précise, alors que personne n'est intervenu. On accuse une tâche planifiée. En réalité, un certificat a expiré. Les schémas ne montrent pas les certificats, et ne pouvaient donc pas aider.

Une panne à un horaire net, sans intervention, doit orienter vers une échéance : expiration de certificat, rotation de secret, fin de durée de vie. La date exacte est inscrite dans le certificat, et ce n'est pas nécessairement minuit. Le remède est de surveiller les dates et d'automatiser le renouvellement.

### Scénario — la chaîne fonctionne, la révocation non

Certains clients, souvent les plus stricts, refusent la connexion ; la plupart l'acceptent. On cherche un défaut sur ces postes. En réalité, le service de révocation est injoignable. Le schéma aurait dû montrer que cette vérification est un flux sortant, vers un service souvent externe.

Le cas est classique : une organisation bloque les sorties Internet non autorisées et bloque au passage la vérification de révocation. Tout fonctionne, jusqu'au jour où un client strict apparaît.

## 17.5 Ce qu'il faut en savoir pour raisonner

L'**autorité** est celle qui signe ; qu'elle soit publique ou interne change tout. La **chaîne de confiance** doit être complète : si un maillon n'est pas reconnu, le certificat est refusé. L'**expiration** est une cause très courante d'incident. La **révocation** est un mécanisme fragile, rarement testé. L'**inventaire des certificats**, enfin, est rarement tenu, et c'est ce qui produit les expirations surprises.

## 17.6 Sur un schéma

Presque jamais. Les certificats sont invisibles tant qu'ils fonctionnent.

### Contrainte et coût

Une infrastructure interne permet d'émettre des certificats sans passer par un tiers, y compris pour des noms ou des usages que les autorités publiques ne couvrent pas, et d'authentifier des machines entre elles. En échange, il faut maintenir une hiérarchie pendant des années, suivre des expirations, faire fonctionner une révocation et tenir un inventaire. Un certificat qui couvre plusieurs noms simplifie la gestion, mais élargit la portée d'une compromission.

### Trois tailles — l'infrastructure de clés

Atelier Martin n'en a pas ; elle n'utilise que des certificats publics. HELIOMED en a une, parce qu'elle doit émettre des certificats pour des noms internes et pour ses dispositifs, et parce qu'elle veut maîtriser sa propre chaîne. Novaris a une hiérarchie à deux niveaux, pour séparer l'émission par entité.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le certif a expiré » | Une date est dépassée | Combien d'autres expirent dans les 90 jours ? Existe-t-il un inventaire ? |
| « On a notre propre PKI » | Une autorité interne existe | Sa chaîne est-elle déployée partout où elle doit l'être ? |
| « Il y a une erreur de certificat » | Le client refuse ou avertit | Expiration, chaîne non reconnue ou nom qui ne correspond pas ? |
| « On a mis un wildcard » | Un certificat couvre plusieurs noms | Sa compromission les affecte tous à la fois |

## 🔬 Mini-lab 4 — Dix composants sans légende

L'objectif est de *proposer le rôle le plus probable* de chaque composant et de dire ce qu'il faudrait vérifier. Comptez trente minutes. Il suppose les chapitres 8 à 17.

```mermaid
flowchart TB
  I((Internet)) --- A[A]
  A --- B[B]
  A --- C[C]
  B --- D[D]
  D --- E1[E1]
  D --- E2[E2]
  D --- E3[E3]
  E1 --- F[F]
  E2 --- F
  E3 --- F
  G[G]
  H[H]
```


Quatre indices : C reçoit les courriels. G répond à des requêtes sur le port 53. H répond sur les ports 389 et 636. F contient les données. Remarquez que G et H n'ont aucun trait.

Pour chaque composant, proposez un rôle, indiquez ce qui le confirmerait et dites s'il s'agit probablement d'un point de rupture. Le principe d'hypothèse s'applique : un port, une position et des connexions forment un faisceau d'indices, pas une preuve.

**Corrigé**

| Réf. | Rôle probable | Sur quels indices | À vérifier | Point de rupture ? |
|---|---|---|---|---|
| **A** | Pare-feu | En bordure, tout y converge | Pare-feu seul, ou boîtier cumulant routage et accès distant ? | Probable, sauf redondance non dessinée |
| **B** | Mandataire inverse | Reçoit de l'extérieur, relaie vers l'intérieur | Mode de terminaison ? Redondé ? | Probable, pour les accès externes |
| **C** | Relais de messagerie | L'indice fourni | Relaie-t-il vers un serveur interne ou un service en ligne ? | Probable, pour le courriel |
| **D** | Répartiteur de charge | Placé avant un groupe identique | La répartition se fait-elle bien ici ? | Probable |
| **E1 à E3** | Serveurs web | Trois exemplaires derrière un répartiteur | Sur des hôtes différents ? Où vivent les sessions ? | Indéterminé |
| **F** | Base de données | L'indice, et la position en bas | Unique, ou répliquée sans que le schéma le dise ? | Probable, et lourd de conséquences |
| **G** | Résolution de noms | Le port 53 | Récursif, faisant autorité, ou les deux ? Combien ? | Probable, et invisible |
| **H** | Annuaire | Les ports 389 et 636 | Ces ports ne montrent que l'interrogation, pas l'authentification | Probable, et invisible |

Quatre erreurs sont attendues. La première est de répondre avec certitude, alors qu'aucune de ces identifications n'est établie. La deuxième est de confondre A et B, tous deux proches de la bordure : c'est ce qui les suit qui les distingue, A recevant tout et B ne relayant que le web. La troisième est d'oublier G et H parmi les points de rupture, parce qu'aucun trait ne les relie. C'est le piège central : leur isolement apparent signifie seulement que le dessinateur a renoncé à représenter des dépendances universelles. La quatrième est de conclure que E1 à E3 forment une redondance. Ils peuvent partager un hôte, et les sessions peuvent être locales. Le schéma montre une intention.

La plupart de ces composants sont donc des ruptures probables, dont deux ne sont reliées à rien, et la seule redondance apparente n'est pas vérifiée.

## 🔬 Mini-lab 5 — Que se passe-t-il si on retire cette boîte ?

L'objectif est de prévoir l'effet de la disparition d'un composant, y compris quand il est différé. Comptez vingt-cinq minutes. Pour chacun des dix composants, dites ce qui tombe, quand, et si l'utilisateur comprend ce qui lui arrive.

**Corrigé**

| Composant retiré | Ce qui tombe | Délai | L'utilisateur comprend-il ? |
|---|---|---|---|
| **Commutateur d'un étage** | Tout l'étage | Immédiat | Oui : « plus de réseau ici » |
| **Routeur inter-sites** | Les échanges entre sites | Immédiat | En partie : « le serveur de Lyon ne répond plus » |
| **Pare-feu en coupure** | Tout ce qui le traverse | Immédiat | Non, tout paraît fonctionner sur place |
| **Mandataire sortant** | L'accès Internet des postes | Immédiat | Non : « j'ai du réseau, mais pas Internet » |
| **Mandataire inverse** | Les accès externes | Immédiat | Non, l'intérieur fonctionne |
| **Répartiteur de charge** | Tout le service, malgré des serveurs sains | Immédiat | Non, c'est très contre-intuitif |
| **Résolution de noms** | Presque tout | Différé : les caches masquent, puis tout tombe | Non, c'est la panne la plus déroutante |
| **Attribution d'adresses** | Les machines, une par une | Différé de quelques heures à plusieurs jours | Non, aucun lien apparent |
| **Annuaire** | Les nouvelles authentifications, puis presque tout | Progressif | En partie |
| **Infrastructure de clés** | Un service à chaque expiration | Différé de plusieurs jours ou plusieurs mois | Non, le diagnostic est très difficile |

Le tableau enseigne une chose, qui est le cœur de cette partie :

> **Les composants dont la panne est la plus incompréhensible sont ceux que l'on ne dessine pas.**

Résolution de noms, attribution d'adresses, annuaire, certificats : quatre dépendances, quatre pannes différées ou inexplicables, et presque aucune représentation sur les schémas. C'est le principe des trois flux démontré par ses conséquences.

## Ce que vous savez à la fin de la Partie II

Vous savez ce que fait chacun des dix composants d'infrastructure et ce qui se passe s'il disparaît. Vous distinguez le routeur, qui dit où ça va, du pare-feu, qui dit si ça a le droit. Vous distinguez le mandataire sortant et le mandataire inverse, deux fonctions opposées sous un même mot. Vous savez que le répartiteur crée un point de rupture en en supprimant un.

Vous savez aussi que LDAP interroge et que Kerberos authentifie, que le chiffrement peut se terminer à trois endroits et que le schéma ne le dit pas. Pour chaque composant, vous pouvez énoncer la contrainte résolue et le coût introduit, et vous savez qu'aucun n'apparaît à cause de la taille de l'organisation.

Vous ne savez pas encore ce qui s'exécute sur les serveurs, ni pourquoi on les sépare. C'est l'objet de la Partie III.

[^c17-sc081]: CA/Browser Forum, *Ballot SC-081v3 : Introduce Schedule of Reducing Validity and Data Reuse Periods*, avril 2025. https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/

---
