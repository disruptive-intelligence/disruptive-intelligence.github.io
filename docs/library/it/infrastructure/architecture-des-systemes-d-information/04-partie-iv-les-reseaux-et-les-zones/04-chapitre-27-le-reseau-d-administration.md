---
title: Chapitre 27 — Le réseau d'administration
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

Voici une zone invisible sur la plupart des schémas, et décisive en sécurité.

## 27.1 Pourquoi il existe

Administrer un système suppose des accès *plus puissants* que ceux qu'il faut pour l'utiliser. Un utilisateur consulte ses données, un administrateur peut consulter toutes les données. Un utilisateur se sert d'une application, un administrateur peut l'arrêter, la modifier ou la contourner. Un utilisateur ouvre sa session, un administrateur peut agir au nom des autres, et parfois effacer les traces de son passage.

> **Le chemin d'administration est plus puissant que ce qu'il administre.** C'est pour cela qu'il justifie une zone à part.

L'effacement des traces change tout en réponse à incident. Un administrateur, ou quelqu'un qui a pris sa place, peut modifier les journaux locaux. C'est pourquoi les journaux d'administration doivent partir ailleurs immédiatement, comme le demandera le [§34.3](../05-partie-v-les-flux/06-chapitre-34-suivre-un-journal.md#343-le-chemin-dun-journal).

## 27.2 Ce qu'on y trouve

```mermaid
flowchart TB
  P["Poste d'administration dédié"] -- authentification renforcée --> R["Serveur de rebond (bastion)<br/>point de passage unique et journalisé"]
  C[("Coffre de secrets")] -.-> R
  R --> S[Serveurs]
  R --> N[Équipements réseau]
  R --> V["Virtualisation<br/>(plan de gestion)"]
  R --> B[Sauvegarde]
```


Le **poste dédié** ne sert qu'à administrer : sans lui, un poste bureautique compromis donne l'administration. Le **point de rebond**, souvent appelé bastion, est le passage unique et journalisé : sans lui, aucune trace centralisée des actions privilégiées. Le **coffre de secrets** stocke et renouvelle les identifiants : sans lui, on trouve des mots de passe partagés et jamais changés. Le **segment isolé**, enfin, n'est pas joignable depuis la bureautique : sans lui, le rebond est accessible à un poste compromis.

L'ANSSI a consacré à ce sujet un guide de référence, qui place le poste d'administration au premier rang et rappelle qu'un bastion ne le remplace pas[^c27-admin].

## 27.3 Les quatre chemins d'administration qu'on oublie

Le rebond couvre en général les serveurs. Quatre autres chemins lui échappent souvent.

Le premier est le **plan de gestion de la virtualisation**, une interface web parfois accessible depuis la bureautique, qui donne accès aux disques de toutes les machines. Le deuxième est constitué des **interfaces d'administration matérielle**, ces cartes de gestion à distance intégrées aux serveurs, connues sous des noms comme iLO ou iDRAC. Le troisième regroupe les **consoles des équipements réseau**, gérées par une autre équipe, qui commandent le routage et le filtrage. Le quatrième est l'**accès des prestataires**, prévu par contrat, hors des processus habituels, depuis des postes que vous ne maîtrisez pas.

Le deuxième est le plus méconnu. Ces cartes permettent d'allumer, d'éteindre, de réinstaller une machine et d'ouvrir sa console sans passer par son système d'exploitation. Aucun contrôle placé dans le système ne les voit. Elles se trouvent sur un réseau à part, souvent oublié dans les revues.

Un cinquième chemin s'est ajouté avec le cloud : la **console du fournisseur**, accessible par un navigateur depuis n'importe où, et les clés d'interface qui permettent d'automatiser. Elle a exactement la même puissance que les quatre autres réunis.

### À reconnaître — le PAM

Le **PAM**, ou gestion des accès privilégiés, est l'ensemble des dispositifs qui encadrent ces accès. Sans lui, les comptes d'administration sont partagés, leurs mots de passe changent rarement et rien ne dit qui a fait quoi.

Selon les solutions, il apporte un *coffre de secrets*, où l'on emprunte un mot de passe sans le connaître ; une *rotation automatique* après usage ; un *contrôle d'accès* qui précise qui peut emprunter quoi, quand et pour combien de temps ; une *élévation à la demande* ; une *traçabilité* ; et un *enregistrement de session* que l'on peut revoir.

L'élévation à la demande est la plus structurante. Elle transforme un état permanent, « cette personne est administratrice », en un événement daté et motivé. C'est ce qui rend l'accès privilégié vérifiable.

En échange, un composant s'ajoute sur le chemin de toute administration. S'il est indisponible, on ne peut plus administrer. Il détient les clés du système et doit donc être protégé plus que tout. Son adoption est difficile, car il ajoute des étapes à des gens pressés. Et il faut prévoir un *compte de secours* pour intervenir quand il est en panne : c'est l'un des comptes les plus puissants de l'organisation, et souvent l'un des moins surveillés.

Quand on vous dit « on a un PAM », demandez si *tous* les accès privilégiés y passent. Il y a presque toujours des exceptions. Le cours [Identités et contrôle d'accès](../../../../cyber/hardening/identites-et-controle-d-acces.md) développe le sujet.

## 27.4 Les trois configurations réelles

Dans la première, il n'y a **aucune séparation** : on administre depuis son poste bureautique. C'est fréquent, surtout dans les petites structures. Dans la deuxième, il existe un **rebond sans isolation**, joignable depuis le réseau bureautique : la protection est partielle. Dans la troisième, l'**isolation est complète** : poste dédié, segment isolé, rebond journalisé, coffre. Elle demande plus d'efforts et reste la moins répandue.

La deuxième est trompeuse. Un rebond joignable depuis un poste compromis ne protège pas vraiment : il ajoute une étape, pas une frontière. Demandez toujours : *depuis quel poste peut-on l'atteindre ?*

### Scénario — le poste d'un administrateur est compromis

Un administrateur a ouvert une pièce jointe piégée. On pense : « un poste de plus à réinstaller ». En réalité, ce poste atteint le rebond, donc tous les serveurs. Le schéma aurait dû dire depuis quels postes le rebond est accessible. Ce qui décide de la gravité tient en une question : utilise-t-on le même poste pour la messagerie et pour l'administration ?

### Scénario — on ne peut plus administrer pendant l'incident

Une compromission est en cours, et le rebond se trouve dans le périmètre suspect. La tentation est de s'y connecter quand même, parce qu'il faut agir. Mais on exposerait alors des identifiants privilégiés à l'attaquant. Il aurait fallu un chemin d'administration de secours, hors du périmètre courant. C'est une décision d'architecture, prise des années plus tôt, qui ne s'improvise pas en pleine crise. Le [§45.4](../08-partie-viii-la-vue-cybersecurite/03-chapitre-45-ce-que-l-architecture-impose-au-reste.md#454-ce-que-larchitecture-impose-a-la-reponse-a-incident) y reviendra.

## 27.5 Pourquoi il n'est jamais dessiné

On dit qu'il ne sert pas le métier, ce qui est vrai et sans importance. On dit qu'il alourdirait le schéma, ce qui est vrai aussi. La raison la plus fondée est souvent passée sous silence : il révèle comment entrer partout. Mieux vaut alors un schéma séparé, à diffusion restreinte, qu'une omission dont personne n'a conscience.

Un schéma sans chemin d'administration ne montre pas le chemin le plus court vers la compromission totale. Cette omission est très répandue, et il faut la relever à chaque fois.

### Contrainte et coût

Un réseau d'administration empêche qu'un poste bureautique compromis donne l'administration, trace les actions privilégiées et cloisonne les identités. Il coûte un poste supplémentaire par administrateur, un dispositif à exploiter, des identités de plus à gérer, et il crée un point de passage unique, donc un point de rupture.

### Trois tailles — l'administration

Atelier Martin n'a aucune séparation : l'unique informaticien administre depuis son poste, et ce risque est assumé faute de moyens. HELIOMED a un segment dédié et deux postes, accessibles depuis Lyon seulement. Novaris a un rebond avec enregistrement de session et un coffre, parce que 180 personnes ont des droits d'administration et qu'une traçabilité individuelle est exigée.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On passe par le bastion » | Un rebond existe | Depuis quel poste peut-on l'atteindre ? |
| « Les admins ont un compte séparé » | Chaque personne a deux identités | Sur le même poste ? La séparation est alors partielle |
| « L'infogérant se connecte en VPN » | Un prestataire a un accès distant | Vers quoi ? Depuis quel poste ? Avec quelle trace ? |
| « L'iLO est sur un autre réseau » | Les interfaces matérielles sont isolées | Qui peut atteindre ce réseau ? |

[^c27-admin]: ANSSI, *Recommandations relatives à l'administration sécurisée des systèmes d'information*. https://messervices.cyber.gouv.fr/guides/recommandations-relatives-ladministration-securisee-des-si
