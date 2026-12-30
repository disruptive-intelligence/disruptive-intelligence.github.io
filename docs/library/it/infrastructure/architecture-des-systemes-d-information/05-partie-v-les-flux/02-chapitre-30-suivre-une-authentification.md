---
title: Chapitre 30 — Suivre une authentification
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

C'est l'un des flux de dépendance les plus universels, et l'un des moins représentés.

## 30.1 Trois questions à ne jamais confondre

*Qui es-tu ?* C'est l'**authentification**. Elle se traite dans l'annuaire, chez un fournisseur d'identité ou au mandataire. *As-tu le droit de faire ceci ?* C'est l'**autorisation**. Elle se traite presque toujours dans l'application. *Qu'as-tu fait ?* C'est la **traçabilité**. Elle se trouve dans l'application et dans les journaux.

Confondre les deux premières est une erreur courante. Un mandataire qui authentifie sait qui entre. Il ne sait pas ce que cette personne a le droit de faire. C'est pourquoi une faille d'autorisation dans l'application n'est pas rattrapée par le mandataire, si bien configuré soit-il. Si l'application affiche le dossier de n'importe quel patient dès que l'on change un numéro dans l'adresse, l'utilisateur est parfaitement authentifié, et la fuite a lieu quand même.

## 30.2 Où l'on prouve son identité, et combien de fois

Dans une journée ordinaire, un utilisateur est authentifié bien plus souvent qu'il ne le croit. Il ouvre sa session, et le voit. Mais son poste s'authentifie aussi pour monter les lecteurs réseau, pour ouvrir la messagerie, pour accéder à une application interne ou à un service en ligne, sans qu'il s'en rende compte. Derrière, des serveurs s'authentifient entre eux avec des certificats ou des secrets. Seuls l'ouverture de session et l'accès d'un administrateur, avec son second facteur, demandent un geste visible.

Presque toutes ces authentifications dépendent d'un composant que le schéma ne montre pas.

## 30.3 Ce qui se passe quand l'annuaire tombe

```mermaid
flowchart TB
  A["L'annuaire cesse de répondre"] --> B["Aussitôt : les sessions ouvertes continuent<br/>rien ne se voit"]
  B --> C["Dans les minutes suivantes : les nouvelles authentifications échouent<br/>partages, connexions aux applications"]
  C --> D["Dans les heures suivantes : les tickets et les jetons expirent<br/>les accès tombent un à un"]
  D --> E["Les comptes sans identifiants en cache<br/>n'ouvrent plus de session"]
```


La panne est progressive, et c'est ce qui la rend difficile à diagnostiquer. Pendant les premières minutes, la majorité des utilisateurs ne constate rien. Les signalements arrivent ensuite par vagues, avec des symptômes différents que rien ne relie en apparence. Un poste Windows garde par défaut les identifiants des dernières personnes connectées : une ouverture de session peut donc réussir alors que l'annuaire est injoignable, ce qui brouille encore les pistes.

### Scénario — l'annuaire répond, personne ne peut se connecter

Les contrôleurs répondent aux tests, mais les ouvertures de session échouent. On croit que l'annuaire est en panne. En réalité, c'est la résolution de noms : le poste ne trouve plus ses contrôleurs. Le schéma aurait dû montrer que l'annuaire se localise grâce à elle. Pour le reconnaître, on interroge un contrôleur par son adresse, puis par son nom : si seule la première tentative fonctionne, la cause est trouvée.

C'est l'un des diagnostics les plus difficiles du cours : deux composants invisibles, dont l'un dépend de l'autre.

## 30.4 Les trois modèles d'authentification

```mermaid
flowchart TB
  subgraph A["A. Chaque application authentifie"]
    A1["Application 1<br/>ses comptes"]
    A2["Application 2<br/>ses comptes"]
  end
  subgraph B["B. Authentification centralisée"]
    B1[Applications] --> B2[Annuaire]
  end
  subgraph C["C. Fédération"]
    C1[Applications] --> C2["Fournisseur d'identité<br/>souvent externe"] --> C3[Annuaire interne]
  end
```


Dans le premier modèle, **chaque application a ses comptes**. Une panne n'affecte qu'une application et la maîtrise est complète. Mais il y a autant de bases d'identités que d'applications, et un départ demande autant de suppressions : on en oublie toujours.

Dans le deuxième, l'authentification est **centralisée**. Un départ se traite en une action, et une politique commune s'applique. En échange, on crée une dépendance universelle : une panne bloque tout, et une compromission donne accès à tout.

Dans le troisième, la **fédération** confie l'authentification à un fournisseur d'identité, souvent externe, auquel les applications font confiance. Elle fonctionne même pour des applications situées hors de votre réseau. Mais la dépendance sort de l'organisation : si le fournisseur est indisponible, vous ne pouvez qu'attendre. C'est un arbitrage classique, où l'on gagne en simplicité et en fonctions ce que l'on perd en maîtrise.

## 30.5 Le second facteur, et où il se place

Un second facteur ne protège que ce qui passe par lui. Placé à l'ouverture de session, il protège l'accès au poste, mais pas ce qui est déjà ouvert. Placé au mandataire inverse, il protège les accès externes, pas les accès internes directs. Placé dans une application, il ne protège qu'elle. Placé sur l'accès distant, il protège l'entrée dans le réseau, pas ce qui se passe ensuite.

Le deuxième cas cache une erreur fréquente : on place le second facteur au mandataire et l'on croit l'application protégée, alors qu'un poste interne l'atteint sans passer par là.

Tous les seconds facteurs ne se valent pas non plus. Un code reçu par message, ou une simple notification à approuver, peut être détourné par une page d'hameçonnage qui relaie la connexion en temps réel. Les clés de sécurité et les *passkeys*, fondées sur le standard FIDO2, y résistent, car elles vérifient l'adresse du site avant de répondre. Pour les comptes d'administration, c'est ce qu'il faut viser.

### Contrainte et coût — l'authentification centralisée

Elle apporte une identité unique, des droits gérés en un point et le retrait d'un accès en une seule action. Elle coûte une dépendance universelle, une panne qui bloque progressivement tout, et une compromission qui donne accès à tout.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a du SSO » | Une authentification unique existe | Contre quoi ? Pour quelles applications ? Et les autres ? |
| « C'est fédéré » | L'authentification est confiée à un fournisseur d'identité | Est-il externe ? Que fait-on s'il tombe ? |
| « On a mis du MFA » | Un second facteur est demandé | Placé où ? Résistant à l'hameçonnage ? |
| « Il a les droits » | La personne est autorisée, ou seulement authentifiée | Qui les lui a donnés, et où sont-ils vérifiés ? |
