---
title: Chapitre 3 — La carte d'un système d'identités
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie I — Comprendre l'identité numérique
  - index.md
---

Avant de réparer, il faut savoir par où passe l'information. Un système d'identités ressemble à un réseau d'eau : une source, des canalisations, des robinets, et beaucoup de fuites aux raccords.

## 3.1 Les sources d'autorité

Quelque part, un système décide qu'une personne existe. Pour les salariés, c'est presque toujours le logiciel des **ressources humaines** : une embauche y crée une fiche, un départ y inscrit une date. On parle de *source d'autorité*, parce que les autres systèmes doivent la croire et non l'inverse.

Le principe est limpide, son application moins. Les ressources humaines enregistrent parfois une arrivée après le premier jour de travail, parce que leur échéance à elles est la paie. Un changement de poste peut y rester invisible pendant des semaines. Et surtout, une partie de la population n'y figure jamais : prestataires, intérimaires, stagiaires de courte durée, partenaires, membres du conseil. Il leur faut une autre source d'autorité, avec un responsable interne nommé et une date de fin obligatoire. Dans la plupart des incidents liés à d'anciens comptes, c'est cette seconde source qui manquait.

## 3.2 L'annuaire, le fournisseur d'identité, les applications

L'**annuaire** conserve les identités et leurs attributs. Active Directory reste le plus répandu en entreprise ; des annuaires LDAP plus anciens subsistent, et les annuaires du cloud, comme Entra ID, Okta ou Google Workspace, prennent une place croissante.

Le **fournisseur d'identité**, ou *IdP*, est le service qui authentifie. Il vérifie la preuve et délivre une attestation à l'application. Celle-ci, appelée **fournisseur de service** ou *partie de confiance*, accepte l'attestation sans jamais voir le mot de passe. C'est le principe de la connexion unique, détaillé dans la partie III.

```mermaid
flowchart TB
    RH["Ressources humaines<br/>salariés"] --> G["Gouvernance des identités<br/>règles, demandes, revues"]
    EXT["Registre des externes<br/>prestataires, partenaires"] --> G
    G --> AN["Annuaire<br/>comptes et groupes"]
    AN --> IDP["Fournisseur d'identité<br/>authentifie, délivre des jetons"]
    IDP --> APP["Applications<br/>internes et en ligne"]
    G -->|création, suppression| APP
    IDP --> J["Journaux<br/>détection et enquête"]
    APP --> J
```


Ce schéma représente l'état souhaité. Dans la réalité, il faut y ajouter les applications qui ont gardé leur propre base d'utilisateurs, celles qui synchronisent la nuit avec un script écrit par quelqu'un qui est parti, et celles que la direction informatique ne connaît pas.

## 3.3 Cartographier l'existant sans y passer un an

La tentation est de tout décrire avant d'agir. Un inventaire exhaustif n'est jamais terminé, et il est périmé le jour où on le rend. Mieux vaut procéder par vagues, en commençant par ce qui ferait le plus de dégâts.

La première vague tient en quatre extractions : la liste des comptes de l'annuaire avec leur dernière connexion, les membres directs et indirects des groupes d'administration, la liste des applications déclarées dans le fournisseur d'identité, et celle du personnel fournie par les ressources humaines. En croisant la première et la dernière, on obtient dès le premier jour la population la plus gênante : **les comptes actifs que personne ne sait rattacher à quelqu'un**.

La deuxième vague cherche ce qui échappe à l'annuaire. Les dépenses par carte bancaire révèlent des abonnements à des services en ligne. Les journaux du serveur mandataire et du fournisseur d'identité montrent les applications réellement utilisées. Les autorisations accordées par les utilisateurs à des applications tierces, visibles dans la console du fournisseur, réservent en général une surprise.

> **Fil rouge, épisode 1**
> Inès croise la liste du personnel avec l'annuaire. Sur 6 900 comptes actifs, 4 400 correspondent à une personne connue. Il en reste 2 500. Un tiers sont des prestataires partis, un autre tiers des comptes techniques sans propriétaire, et le reste mélange des boîtes partagées, des salles de réunion et des essais oubliés. Elle ne supprime rien. Elle désactive par lots de cinquante, un lot par jour, en gardant un numéro de téléphone joignable. En sept semaines, 1 900 comptes disparaissent. Quatre seulement ont dû être rétablis.

---
