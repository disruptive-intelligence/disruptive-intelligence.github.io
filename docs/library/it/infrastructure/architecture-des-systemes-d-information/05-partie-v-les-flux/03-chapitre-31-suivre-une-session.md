---
title: Chapitre 31 — Suivre une session
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

## 31.1 Ce qu'une session change

La plupart des échanges web sont *sans mémoire*. Chaque requête arrive sans savoir ce qui la précède. Il faut donc un mécanisme pour se souvenir qu'un utilisateur est déjà authentifié : c'est la session, matérialisée par un cookie ou un jeton que le navigateur présente à chaque requête.

Ce mécanisme a une conséquence d'architecture majeure :

> **L'endroit où la session est stockée détermine ce que la redondance peut réellement apporter.**

## 31.2 Les trois emplacements possibles

```mermaid
flowchart TB
  subgraph A["A. Session locale au serveur"]
    A1["Web 1<br/>la session est ici"]
    A2["Web 2<br/>ne la connaît pas"]
  end
  subgraph B["B. Session partagée"]
    B1[Web 1] --> B3[("Magasin de sessions")]
    B2[Web 2] --> B3
  end
  subgraph C["C. Session portée par le client"]
    C1["Navigateur<br/>jeton signé"] --> C2["Web 1 ou Web 2<br/>vérifie la signature"]
  end
```


Quand la session est **locale au serveur**, un utilisateur qui bascule sur un autre serveur est déconnecté. La redondance existe, mais elle ne le protège pas. Quand la session est **partagée**, la bascule est transparente ; il y a en revanche un composant de plus, qui devient critique. Quand la session est **portée par le client**, sous la forme d'un jeton signé, le serveur n'a rien à stocker ; mais ce jeton reste valable jusqu'à son expiration.

Le premier modèle explique beaucoup d'architectures où la redondance ne tient pas ses promesses. Trois serveurs, un répartiteur, et pourtant des utilisateurs déconnectés dès qu'un serveur redémarre.

Le compromis du troisième modèle est plus intéressant que la formule habituelle, « on ne peut pas révoquer ». Un jeton autoporté se vérifie sans interroger personne, et c'est tout son intérêt. On peut rétablir une révocation, mais chaque moyen réintroduit une part de ce que l'on voulait éviter. Une *durée de vie très courte* impose des appels fréquents au service qui émet les jetons. Une *liste de jetons révoqués* est un état partagé à consulter. Un *numéro de version de session* oblige à une vérification à chaque requête. L'*introspection* du jeton crée une dépendance au service d'émission. Et révoquer seulement le *jeton de renouvellement* ne produit qu'un effet différé.

La question n'est donc pas « peut-on révoquer ? », mais « à quel prix, et dans quel délai ? ». Elle a une portée très pratique : lors d'une compromission, changer le mot de passe ne suffit pas toujours à expulser l'attaquant. Il faut aussi invalider les sessions en cours.

## 31.3 Le magasin de sessions, composant invisible et critique

Le deuxième modèle ajoute un composant qui n'apparaît sur presque aucun schéma. Toutes les requêtes le consultent, ce qui ajoute un délai à chacune. Sa panne déconnecte tout le monde. Et sa compromission permet d'usurper des sessions en cours.

### Scénario — tout le monde est déconnecté d'un coup

Tous les utilisateurs sont déconnectés au même instant, alors que les serveurs web vont bien. On soupçonne un redémarrage de l'application. En réalité, c'est le magasin de sessions. Le schéma aurait dû le montrer, avec toutes les requêtes qui le traversent. On peut le redonder, ou choisir le premier modèle avec ses limites, à condition de le savoir.

## 31.4 Où passe le jeton, et où il fuit

Dans le **navigateur**, une extension malveillante ou un logiciel voleur d'identifiants peut le dérober. Ces logiciels, appelés *infostealers*, visent aujourd'hui en priorité les cookies de session, parce qu'un cookie volé permet de contourner le second facteur : l'authentification a déjà eu lieu. Dans les **journaux**, il apparaît s'il est passé dans une adresse consultée. Au **mandataire inverse**, il est lisible dès que le chiffrement y est terminé. Dans un **cache intermédiaire**, une réponse mal marquée peut être servie à quelqu'un d'autre.

Le cas des journaux est un cas d'école. Un jeton placé dans une adresse est enregistré par le navigateur, le mandataire, le serveur web et la collecte. Il devient lisible par tous ceux qui ont accès à l'un de ces journaux.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a de la persistance de session » | Le répartiteur renvoie toujours vers le même serveur | Les sessions sont probablement locales |
| « Les sessions sont dans Redis » | Un magasin partagé est utilisé | Est-il redondé ? Est-il sur le schéma ? |
| « On utilise des JWT » | Le jeton est porté par le client | Quelle durée de vie ? Comment révoque-t-on ? |
| « Les gens se font déconnecter » | Un symptôme | Tous en même temps, ou un tiers seulement ? |

La dernière question est un excellent outil de diagnostic. Tous en même temps : on pense au magasin partagé. Un tiers seulement : on pense à un serveur redémarré, avec des sessions locales.
