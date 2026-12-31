---
title: Chapitre 24 — Reconnaître les privilèges et les cloisonner
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VI — Les comptes qui peuvent tout
  - index.md
---

Dans presque toutes les attaques graves, il y a un moment où l'attaquant passe d'un compte banal à un compte d'administration. La défense consiste à rendre ce passage aussi difficile que possible.

## 24.1 Les privilèges visibles et les autres

On pense d'abord aux administrateurs du domaine et du cloud. La liste réelle est plus longue. Elle comprend celui qui gère l'outil de déploiement, lequel peut installer un programme sur tous les postes, celui qui administre les sauvegardes, et qui peut lire et effacer toutes les données, l'agent du support autorisé à réinitialiser des mots de passe, le développeur qui modifie la chaîne de livraison, l'administrateur de l'hyperviseur, et le propriétaire d'une application à qui l'on a donné un jour le droit de lire toutes les boîtes de messagerie.

Une question permet de les trouver tous : **si ce compte tombait entre de mauvaises mains, pourrait-il, en une ou deux étapes, mener au contrôle de l'ensemble ?** Des outils libres comme BloodHound dessinent ces chemins dans Active Directory et Entra ID. Ils ont été créés pour l'attaque et rendent un service considérable à la défense.

## 24.2 Le cloisonnement en niveaux

Le principe du **modèle à niveaux**, ou *tiering*, tient en une phrase : un compte puissant ne se connecte jamais à un système moins protégé que lui. S'il le faisait, il y laisserait des traces qu'un attaquant déjà présent récupérerait aussitôt.

```mermaid
flowchart TB
    T0["Niveau 0 : le cœur de confiance<br/>annuaire, identité, PKI, synchronisation, sauvegarde"]
    T1["Niveau 1 : les serveurs<br/>applications, bases de données"]
    T2["Niveau 2 : les postes<br/>ordinateurs, support utilisateur"]
    T0 -. "aucune connexion directe" .- T1
    T1 -. "aucune connexion directe" .- T2
    P0["Poste d'administration dédié 0"] --> T0
    P1["Poste d'administration dédié 1"] --> T1
    P2["Outils du support"] --> T2
```


Un administrateur de domaine qui ouvre une session sur le poste d'une assistante pour dépanner son imprimante vient de déposer les clés du royaume sur la machine la plus exposée. Le cloisonnement interdit ce geste **techniquement**, et ne compte pas sur la discipline.

Le guide de l'ANSSI de 2023 expose cette démarche en détail pour Active Directory.[^anssi-ad-2] Microsoft a élargi le modèle au cloud en 2020 sous le nom de modèle d'accès d'entreprise : le niveau 0 devient le **plan de contrôle**, qui englobe tout ce qui décide des accès, y compris le fournisseur d'identité.[^ms-eam] L'essentiel ne change pas. On commence par le niveau 0, parce qu'il est petit et que tout en dépend. Beaucoup d'organisations veulent tout cloisonner d'un coup et n'aboutissent jamais ; un niveau 0 réellement isolé apporte déjà la plus grande part du bénéfice.

## 24.3 Les règles de base

Un administrateur possède **deux comptes**, l'un pour travailler et l'autre pour administrer, sans messagerie ni navigation sur le second. Il administre depuis un **poste dédié**, durci, qui n'ouvre aucun courriel. L'authentification de ces comptes est résistante à l'hameçonnage et sans repli. Ils sont peu nombreux : on compte les administrateurs du domaine et les administrateurs généraux du cloud sur les doigts d'une main, comptes de secours à part.

Le compte **administrateur local** des postes, longtemps identique partout, est un cas d'école. Un seul poste compromis livrait tous les autres. Un mot de passe différent et renouvelé automatiquement sur chaque machine, fonction incluse gratuitement dans Windows sous le nom de *LAPS*, règle la question en quelques jours.

## 24.4 Le poste d'administration

Un compte protégé par la meilleure clé du monde reste exposé si l'ordinateur sur lequel il est utilisé est infecté. L'attaquant attend que l'administrateur se connecte, puis agit dans sa session. C'est pourquoi l'on parle de **poste d'administration dédié** : une machine qui ne lit pas de courriel, ne navigue pas sur le web, n'accepte que des programmes autorisés et ne se connecte qu'aux systèmes à administrer.

La solution idéale est un second ordinateur. Beaucoup d'équipes choisissent un compromis où le poste **physique** est le poste durci et où la bureautique tourne dans une machine virtuelle ou un bureau distant. Le sens a son importance. L'inverse, une machine d'administration virtuelle posée sur un poste ordinaire, n'apporte presque rien, puisque celui qui contrôle l'hôte voit tout ce qui se passe à l'intérieur.

## 24.5 Les privilèges hors de Windows

La discussion se concentre souvent sur Active Directory, et l'on oublie les autres. Sur **Linux**, les règles de `sudo` accordent parfois une commande anodine qui permet en réalité d'ouvrir un terminal d'administrateur. Les clés SSH, déposées au fil des ans, donnent des accès permanents sans date ni nom ; des certificats SSH de courte durée, délivrés par l'autorité interne, résolvent les deux problèmes à la fois. Dans les **bases de données**, un compte d'application est fréquemment propriétaire de toute la base, si bien qu'une injection dans un formulaire la livre entière.

Dans les **services en ligne**, chaque application a ses propres administrateurs, en général nommés le jour de la souscription : l'acheteur, le chef de projet, le prestataire. Personne d'autre ne le sait. Les relever, puis ramener leur nombre à deux ou trois, est un travail d'une semaine que presque aucune entreprise n'a fait. Les **équipements réseau** et les machines industrielles complètent la liste, avec des comptes d'usine dont le mot de passe figure dans la notice.

[^anssi-ad-2]: ANSSI, [*Recommandations relatives à l'administration sécurisée des systèmes d'information reposant sur Microsoft Active Directory*](https://www.it-connect.fr/un-nouveau-guide-de-lanssi-sur-la-securisation-de-lactive-directory-par-le-cloisonnement/), octobre 2023, présenté par IT-Connect.
[^ms-eam]: Microsoft Learn, [*Enterprise access model*](https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model).

---
