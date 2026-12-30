---
title: Chapitre 23 — Git, la relecture et les secrets
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie V — Écrire l'infrastructure
  - index.md
---

## 23.1 Git comme centre de gravité

Tout ce qui précède se range dans Git. Pour qui n'est pas développeur, quatre notions suffisent. Un **dépôt** est un dossier avec toute son histoire. Un **commit** est une modification signée et datée, avec une explication. Une **branche** est une version parallèle où l'on travaille sans gêner personne. Une **demande de fusion**, appelée *pull request* ou *merge request*, propose d'intégrer cette branche et invite les autres à la relire.

Cette dernière étape est un contrôle remarquable. Une ouverture de port, un nouveau compte ou un changement de version passent sous les yeux d'une seconde personne, avec leur justification. Bien des procédures de gestion des changements cherchent exactement cela, avec beaucoup plus de réunions.

## 23.2 Protéger le dépôt

Celui qui modifie le dépôt modifie l'infrastructure. Ses règles de protection sont donc des règles de sécurité :

- la branche principale ne reçoit que des modifications relues ;
- l'auteur ne peut pas approuver son propre changement ;
- les fichiers les plus sensibles exigent l'accord d'une personne désignée ;
- l'authentification multifacteur est obligatoire ;
- les accès des personnes parties sont retirés le jour même ;
- une analyse automatique refuse tout secret avant l'envoi.

## 23.3 Où mettre les secrets

Un automate a besoin de mots de passe et de clés. Plusieurs solutions existent, de la plus mauvaise à la meilleure.

En clair dans un fichier : jamais. Chiffrés dans Git, avec Ansible Vault ou SOPS : acceptable pour une petite équipe, à condition de bien garder la clé. Dans un **coffre à secrets**, comme HashiCorp Vault ou OpenBao : préférable, car on y gère les droits, le renouvellement et la traçabilité.

La meilleure solution consiste à *ne pas avoir de secret durable*. Avec la **fédération d'identité**, le pipeline prouve qui il est au moyen d'un jeton signé, valable quelques minutes, et reçoit un accès temporaire. Il n'y a plus rien à voler dans la configuration. On rencontre cette méthode sous le nom d'OIDC, et tous les grands fournisseurs la proposent.

> **À retenir.** Dans une infrastructure écrite, le dépôt devient la salle des machines. On le protège en conséquence.
