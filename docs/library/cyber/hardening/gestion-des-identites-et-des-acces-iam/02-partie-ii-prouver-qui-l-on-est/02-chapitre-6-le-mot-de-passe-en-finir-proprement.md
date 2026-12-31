---
title: 'Chapitre 6 — Le mot de passe : en finir proprement'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

Le mot de passe a soixante ans et n'a jamais été un bon outil. Un être humain n'en retient que quelques-uns, donc il les réutilise. Il les confie à la première page qui ressemble à la bonne. L'entreprise les stocke, donc elle se les fait voler. On annonce sa disparition depuis vingt ans, et il est encore là, parce qu'il fonctionne partout et ne coûte rien à déployer.

## 6.1 Ce que l'on sait aujourd'hui

Les règles apprises dans les années 2000, une majuscule, un chiffre, un symbole et un changement tous les trois mois, ont produit exactement ce qu'elles voulaient éviter : `Printemps2026!`, puis `Ete2026!`. Le NIST a tranché dans sa version de 2025. Les règles de composition sont **interdites** aux services qui s'y conforment, tout comme le renouvellement périodique sans raison. En revanche, un mot de passe utilisé seul doit compter au moins **quinze caractères**, huit s'il est accompagné d'un second facteur, et être comparé à une liste de mots de passe déjà compromis.[^nist63b] L'ANSSI va dans le même sens pour les comptes ordinaires depuis 2021, et conserve l'idée d'un renouvellement pour les comptes à privilèges.

La longueur l'emporte parce qu'elle multiplie les combinaisons plus vite que la variété. Une phrase de six mots choisis au hasard résiste mieux qu'un mot de huit caractères tarabiscoté, et se tape plus facilement. Le hasard compte cependant autant que la longueur : une citation célèbre est longue et figure dans toutes les listes des attaquants.

## 6.2 Les quatre façons de le perdre

Un mot de passe se **devine**, quand il est court ou banal. L'attaque la plus discrète s'appelle la *pulvérisation* : au lieu d'essayer mille mots de passe sur un compte, ce qui le verrouille, on en essaie un seul, très courant, sur des milliers de comptes.

Il se **réutilise**. Les couples adresse et mot de passe volés sur un site sont rejoués automatiquement sur tous les autres, sous le nom de *bourrage d'identifiants*. Le salarié qui a pris le même pour sa boutique de sport et pour son travail offre une entrée sans avoir rien fait de visible.

Il s'**hameçonne**, par une page qui imite la vraie. Et il se **vole sur le poste**, où un logiciel spécialisé ramasse en quelques secondes tout ce que le navigateur a enregistré.

Chaque méthode appelle une parade différente. Le verrouillage et la liste de mots interdits freinent la première. Un gestionnaire de mots de passe, qui en génère un différent par site, supprime la deuxième. Seule l'authentification résistante à l'hameçonnage traite la troisième. La dernière relève de la protection du poste et de la durée des sessions.

## 6.3 Le stocker sans le trahir

Une application ne conserve jamais un mot de passe, ni en clair, ni chiffré, mais une **empreinte** calculée par une fonction volontairement lente. *Argon2id* est le choix recommandé aujourd'hui, *bcrypt* et *scrypt* restent acceptables. Un **sel**, valeur aléatoire propre à chaque utilisateur, empêche de comparer deux comptes ou de précalculer des tables. Une fonction rapide comme SHA-256 est inadaptée ici, précisément parce qu'elle est rapide : une carte graphique en calcule des milliards par seconde.

Le meilleur stockage reste celui que l'on n'a pas. Chaque application qui délègue la connexion au fournisseur d'identité supprime une base de mots de passe à protéger, et c'est l'un des arguments les plus solides en faveur de la connexion unique.

## 6.4 Organiser la transition

Supprimer les mots de passe d'un coup est irréaliste. On avance par étapes. On cesse d'abord d'en **créer** pour les nouveaux arrivants, on déploie ensuite un **gestionnaire** pour ceux qui subsistent, puis on retire le mot de passe des méthodes acceptées application par application, en commençant par les administrateurs. Entre-temps, on désactive l'authentification dite héritée, ces vieux protocoles de messagerie qui n'acceptent que le mot de passe et contournent tout le reste. Microsoft observe que plus de 99 % des attaques par pulvérisation passent par eux.[^ca-managed]

La fiche [MFA](../../../notions/mfa.md) et le cours [Cybersécurité du quotidien](../../../concepts/cybersecurite-du-quotidien/index.md) traitent le même sujet du côté de l'utilisateur.

[^nist63b]: [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html), SP 800-63B-4, section consacrée aux mots de passe.
[^ca-managed]: Microsoft Learn, [*Microsoft-managed Conditional Access policies*](https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies).

---
