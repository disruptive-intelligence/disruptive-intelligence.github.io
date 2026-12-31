---
title: Chapitre 1 — Pourquoi la sécurité applicative
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

Le constat : l'exploitation d'une vulnérabilité est devenue la première porte d'entrée relevée par le rapport Verizon 2026, avec 31 % des violations de données étudiées.[^dbir] Toutes ne touchent pas une application web, mais la tendance montre le poids des failles logicielles. Les firewalls protègent le périmètre réseau, les EDR détectent les malwares — mais quand un attaquant exploite une injection SQL ou un IDOR via HTTPS sur le port 443, il passe comme du trafic légitime. L'application est devenue le périmètre.

AppSec ≠ pentest (diagnostic à un instant T) ≠ infra security (serveurs, réseau) ≠ DevOps (automatisation du déploiement). L'AppSec s'intègre dans le cycle de développement pour prévenir les vulnérabilités à la source, les détecter en continu, les identifier en production, et réduire systématiquement la surface d'attaque applicative.

Le coût d'une correction augmente souvent quand elle arrive tard : il faut modifier davantage de code, refaire les tests et parfois prévenir des clients. Des courbes très diffusées annoncent « 30 à 100 fois plus cher en production », mais leurs chiffres ne se transposent pas à tous les projets. Mesurez plutôt vos propres délais. La surface d'attaque moderne (SPA React → API REST → microservices → bases de données → services cloud → webhooks → SDK tiers — chaque endpoint, chaque formulaire, chaque upload, chaque dépendance npm est un point d'entrée potentiel). L'attaquant pense en graphe (tous les états possibles de l'application), le développeur pense en fonctionnalité (le happy path).

## Une attaque sans logiciel malveillant

Imaginez une clinique où les portes ferment parfaitement. À l'accueil, une personne demande pourtant le dossier 1235, et l'employé le lui donne sans vérifier son nom. Aucun verrou n'a été cassé. L'application web peut faire exactement la même erreur : la connexion est chiffrée, le serveur est à jour, l'antivirus se tait, mais la réponse contient le dossier d'une autre personne.

C'est pour cela que la sécurité applicative regarde les **décisions** prises par le logiciel. Qui peut lire ce document ? Qui peut changer ce prix ? Que se passe-t-il si une étape manque ? Un antivirus ne connaît pas ces règles. L'équipe qui conçoit le service doit les exprimer, les programmer et les tester.

## Que faire le lendemain du rapport

SecureHealth possède quatorze constats. Commencer par le premier de la liste serait une erreur. L'équipe regarde d'abord ce qui est déjà accessible depuis Internet et ce qui permet d'obtenir des données de santé. Elle bloque la recherche vulnérable, corrige les droits sur les dossiers et remplace la clé Stripe publiée.

Supprimer la clé du dépôt ne suffit pas : son ancienne valeur reste dans l'historique, et une autre personne a pu la copier. Il faut la révoquer chez Stripe, en créer une nouvelle et examiner son utilisation passée. Une fois l'urgence contenue, chaque correction reçoit un test qui reproduit l'erreur. Sans ce test, la même faille peut revenir trois mois plus tard dans une simple modification.

> **🎯 SecureHealth — M0 :** le pentest tombe. 14 vulnérabilités, 3 critiques. Le CTO convoque une réunion de crise. « On ne peut plus ignorer la sécurité. »

[^dbir]: Verizon, [2026 Data Breach Investigations Report : principaux résultats](https://www.verizon.com/about/news/breach-industry-wide-dbir-finds), 19 mai 2026.

---
