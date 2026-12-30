---
title: Chapitre 35 — Du serveur au service
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

Ce chapitre transforme une lecture technique en décision métier.

## 35.1 Ce qu'est un service

Un service est ce qui produit une valeur pour l'organisation. Il ne correspond à aucun composant : il en mobilise plusieurs, et n'apparaît donc pas en tant que tel sur un schéma technique.

Chez HELIOMED, le service « Télésuivi HelioLink » mobilise neuf éléments : le lien Internet, le mandataire inverse, le répartiteur, les serveurs web, l'applicatif, la base, l'annuaire, la résolution de noms et les certificats. Les trois derniers ne figurent sur aucun schéma.

## 35.2 Ce qui tombe si ceci tombe

C'est la question centrale du cours. L'arbre de dépendance permet d'y répondre.

```mermaid
flowchart TB
  S["SERVICE<br/>Télésuivi HelioLink"] --> A[Accès]
  S --> T[Traitement]
  S --> D[Données]
  A --> A1[Lien Internet]
  A --> A2[Mandataire inverse]
  A --> A3[Répartiteur]
  T --> T1["Web x3"]
  T --> T2["Applicatif x1"]
  D --> D1[("Base x1")]
  A2 -.-> X1["Certificats"]
  A2 -.-> X2["Annuaire"]
  A2 -.-> X3["Résolution de noms"]
  T2 -.-> X2
  T2 -.-> X3
```


La lecture donne au moins cinq points de rupture. Si la **base** tombe, le service s'arrête et des données peuvent être perdues. Si l'**applicatif** tombe, le service s'arrête. Ces deux-là sont visibles. Si la **résolution de noms** tombe, le service devient injoignable. Si l'**annuaire** tombe, plus personne ne s'authentifie. Si un **certificat** expire, les navigateurs refusent le service, *à une date connue d'avance*. Ces trois-là ne figurent pas sur le schéma d'architecture. Restent le lien, le mandataire et le répartiteur, dont il faut vérifier la redondance.

## 35.3 La superposition des flux

C'est la section la plus importante du chapitre. Le lecteur croit voir une ligne simple : un utilisateur, une application, une base. En réalité, dix flux se superposent sur ce même service.

| | Flux | Famille | Dessiné ? | S'il s'interrompt |
|---|---|---|---|---|
| 1 | Résolution de noms | Dépendance | Non | Le service devient injoignable |
| 2 | Requête de l'utilisateur | Métier | Oui | Le service ne remplit plus son objet |
| 3 | Frontal vers application | Métier | Oui | Idem |
| 4 | Application vers base | Métier | Oui | Idem |
| 5 | Authentification | Dépendance | Non | Plus personne ne peut entrer |
| 6 | Secrets | Dépendance | Non | L'application ne redémarre plus |
| 7 | Journaux | Exploitation | Non | Le service continue, on devient aveugle |
| 8 | Administration | Exploitation | Non | On ne peut plus intervenir |
| 9 | Sauvegarde | Exploitation | Non | On ne pourra plus restaurer |
| 10 | Supervision | Exploitation | Non | On ne sait plus si cela fonctionne |

Trois flux sur dix sont dessinés. Les sept autres se partagent entre trois dépendances, dont la rupture arrête le service, et quatre flux d'exploitation, dont la rupture rend aveugle ou impuissant sans arrêter le service.

```mermaid
flowchart TB
  P[Poste] == 2 ==> F[Frontal]
  F == 3 ==> A[Application]
  A == 4 ==> B[(Base)]
  P -. 1 .-> R[Résolution de noms]
  F -. 5 .-> N[Annuaire]
  A -. 6 .-> K[Secrets]
  F -. 7 .-> J[Collecte des journaux]
  A -. 7 .-> J
  M[Administration] -. 8 .-> F
  M -. 8 .-> A
  G[Sauvegarde] -. 9 .-> B
  V[Supervision] -. 10 .-> A
```


## 35.4 La méthode, en cinq étapes

1. **Nommer le service** du point de vue du métier, pas de la technique.
2. **Suivre le flux métier**, à l'aide des douze étapes du [§29.1](01-chapitre-29-suivre-une-requete.md#291-les-douze-etapes-dune-requete-ordinaire).
3. **Ajouter les dépendances** : résolution, identité, certificats, secrets, horloge.
4. **Ajouter l'exploitation** : journaux, supervision, sauvegarde, administration.
5. **Tester chaque nœud** : si celui-ci tombe, le service remplit-il encore son objet ?

Les étapes 3 et 4 distinguent une cartographie utile d'une cartographie décorative. Sans elles, on obtient un arbre où tous les points de rupture étaient déjà connus. Le résultat tient sur une page par service critique :

```text
SERVICE :
FLUX MÉTIER          composants :
DÉPENDANCES          composants :
EXPLOITATION         composants :
POINTS DE RUPTURE    dont invisibles sur le schéma :
CE QUI N'EST PAS TESTÉ :
```


La dernière ligne est celle qui a le plus de valeur devant une direction. Elle transforme une cartographie technique en constat sur lequel décider.

## 35.5 Les trois niveaux de dégradation

Un service peut être **arrêté** : il ne rend plus rien, parce que la base est indisponible. Il peut être **dégradé** : il fonctionne en partie, ou plus lentement, parce qu'un serveur web sur trois est tombé. Il peut être en état de **cécité** : il fonctionne, mais on ne le voit plus, parce que la collecte des journaux est arrêtée.

Ces niveaux correspondent *en général* aux trois familles de flux : le métier donne un arrêt ou une dégradation, la dépendance un arrêt, l'exploitation une cécité. Mais ce n'est pas une loi. La famille décrit la fonction principale d'un flux, pas l'effet garanti de sa panne. Un stockage saturé par les journaux finit par arrêter le service. Une sauvegarde qui verrouille une ressource peut faire de même. Un outil de déploiement indispensable à une bascule devient une dépendance le jour de la panne. À l'inverse, certains flux métier disparaissent sans rien arrêter, comme un export périodique.

Cette classification est donc un modèle de raisonnement. Employez-la pour poser de bonnes questions, pas pour prédire des effets.

### L'erreur que cela évite

On vous demande combien de temps le service « Télésuivi » peut rester indisponible, et en combien de temps vous pouvez le rétablir. La première réponse appartient au métier. Pour la seconde, demandez d'abord de quoi le service dépend. Un service qui mobilise neuf composants, dont trois invisibles, n'a pas un seul délai de reprise : il en a autant que de causes possibles. La mauvaise décision serait de s'engager sur un délai calculé avec les seuls composants dessinés.

## 🔬 Mini-lab 8 — Tracer six flux sur un même schéma

L'objectif est de distinguer les trois familles sur une architecture unique. Comptez quarante minutes. Sur le schéma 1.1, tracez et classez :

1. une requête d'un client externe ;
2. une authentification d'un salarié interne ;
3. une sauvegarde nocturne ;
4. l'envoi d'un journal du mandataire vers la collecte ;
5. le renouvellement d'un certificat ;
6. un export de données vers un tableur.

**Corrigé**

*La requête du client* est un flux métier. Elle va d'Internet au pare-feu, au mandataire, au répartiteur, au web, à l'applicatif, puis à la base. Le schéma la montre en partie, sans la résolution ni l'authentification. *L'authentification interne* est une dépendance, du poste vers l'annuaire ; aucun trait ne la représente. *La sauvegarde* est un flux d'exploitation. Le serveur est dessiné, son chemin ne l'est pas.

*L'envoi du journal* est aussi de l'exploitation, et la collecte ne figure pas sur le schéma. *Le renouvellement du certificat* prépare une dépendance ; rien ne le montre. *L'export vers un tableur* est un flux métier sortant : de la base à l'applicatif, au poste, puis à un fichier local. Le poste n'est pas dessiné.

Un seul flux sur six est donc représenté, et seulement en partie.

Trois erreurs sont attendues. La première est de classer la sauvegarde parmi les dépendances. Son absence n'arrête pas le service : elle empêche de le restaurer. La deuxième est de négliger l'export, qui n'a rien de spectaculaire sur le plan technique, alors que c'est par lui que les données sortent du périmètre contrôlé. La troisième est de tracer l'authentification interne vers le mandataire, alors que le chemin interne ne passe pas par là.

## 🔬 Mini-lab 9 — Les points de rupture d'un service

L'objectif est de construire un arbre de dépendance et d'identifier les ruptures invisibles. Comptez trente-cinq minutes.

Le service s'appelle « Commande en ligne », dans une organisation de distribution. Voici ce que l'on vous a dit : deux serveurs web, un applicatif, une base répliquée, un mandataire inverse, un lien Internet redondé, un service de paiement externe. Construisez l'arbre, trouvez les points de rupture et dites lesquels sont visibles.

**Corrigé**

| Composant | Point de rupture ? | Visible ? | Commentaire |
|---|---|---|---|
| Lien Internet | À vérifier | Oui | Annoncé redondé : mêmes opérateurs ? même arrivée ? |
| Mandataire inverse | À vérifier | Oui | Un seul est mentionné |
| Deux serveurs web | Non | Oui | Sauf si les sessions sont locales |
| Applicatif | **Oui** | Oui | Il est unique |
| Base répliquée | À vérifier | Oui | La bascule a-t-elle été testée ? |
| Résolution de noms | **Oui**, sauf preuve contraire | Non | Personne ne l'a citée |
| Annuaire ou fournisseur d'identité | **Oui**, sauf preuve contraire | Non | Idem |
| Certificats | **Oui**, à une date connue | Non | Idem |
| Paiement externe | **Oui** | Oui | Hors de votre maîtrise |
| Magasin de sessions | À vérifier | Non | Existe-t-il ? |

Deux questions font la différence. *Le mandataire inverse est-il redondé ?* On n'en a cité qu'un, et un seul mandataire annule la redondance de tout ce qui est derrière. *Où sont les sessions ?* Si elles sont locales, la redondance des serveurs web ne protège pas le client en pleine commande. L'énoncé ne disait rien des sessions, et c'est volontaire : le lecteur doit penser à le demander.

## Ce que vous savez à la fin de la Partie V

Vous savez suivre une requête en douze étapes et reconnaître celles qui ne figurent pas sur le schéma. Vous savez qu'un même service peut être atteint par quatre chemins aux contrôles différents. Vous savez décrire la panne progressive d'un annuaire et distinguer l'authentification de l'autorisation.

Vous savez que l'emplacement de la session détermine ce que la redondance apporte réellement, que supprimer une donnée de la base ne la supprime que de la base, et qu'un secret retiré du code reste dans son historique. Vous savez que la rupture d'un journal n'arrête rien et rend aveugle. Vous savez enfin construire l'arbre de dépendance d'un service, en y ajoutant ce que personne n'a cité.

Il reste à appliquer tout cela de façon systématique à une architecture inconnue. C'est l'objet de la Partie VI et de sa grille en sept passes.

---
