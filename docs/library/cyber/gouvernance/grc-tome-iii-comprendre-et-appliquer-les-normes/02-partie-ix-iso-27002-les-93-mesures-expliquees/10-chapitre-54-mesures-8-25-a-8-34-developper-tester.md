---
title: 'Chapitre 54 — Mesures 8.25 à 8.34 : développer, tester, changer'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

Ces dix dernières mesures concernent ceux qui fabriquent du logiciel, et ceux qui en achètent. Une entreprise qui ne développe rien ne peut pas toutes les écarter. Elle écrit presque toujours des scripts, paramètre un progiciel, ou confie un site à une agence.

## 54.1 Concevoir et écrire : 8.25 à 8.28

**8.25 Cycle de développement sécurisé.** Le but est que la sécurité ait sa place à chaque étape, de l'idée au retrait. On définit peu de points de passage, intégrés aux outils des développeurs. *Preuve :* une fonctionnalité suivie de la demande à la mise en ligne. *Erreur fréquente :* un processus parallèle, avec ses propres formulaires. Il sera contourné.

**8.26 Exigences de sécurité des applications.** Le but est d'écrire ce que l'on attend avant de développer ou d'acheter : authentification, rôles, journaux, protection des données, disponibilité. *Preuve :* des exigences dans le cahier des charges, et leur vérification à la réception. *Erreur fréquente :* « l'application devra être sécurisée ». Cette phrase ne se vérifie pas et ne vaut rien devant un juge.

**8.27 Principes d'architecture et d'ingénierie.** Le but est de poser des règles stables : défense en profondeur, moindre privilège, refus par défaut, méfiance envers toute entrée, surface réduite. *Preuve :* un dossier d'architecture qui les applique et explique ses exceptions. *Erreur fréquente :* une liste de principes affichée, que personne n'utilise pour dire non.

**8.28 Codage sécurisé.** Le but est d'éviter d'introduire des failles. Règles par langage, relecture, outils d'analyse, contrôle des composants et des secrets. Le code produit par une IA suit le même chemin que celui d'un débutant rapide : on le relit. *Preuve :* une alerte de l'outil traitée et une relecture qui a refusé quelque chose. *Erreur fréquente :* activer toutes les règles de l'outil d'un coup. Trois mille alertes plus tard, l'équipe le désactive.

## 54.2 Vérifier et sous-traiter : 8.29 et 8.30

**8.29 Tests de sécurité.** Le but est de trouver les défauts avant les autres, pendant le développement et à la réception. Essais automatiques, scan, test d'intrusion pour les fonctions sensibles. *Preuve :* un rapport, avec les corrections et le nouvel essai qui les confirme. *Erreur fréquente :* un test d'intrusion lancé une semaine avant l'ouverture. Il ne reste plus de temps pour corriger, et la mise en ligne a lieu quand même.

**8.30 Développement externalisé.** Le but est de garder la maîtrise quand d'autres écrivent le code. On précise les règles de codage, les contrôles, la propriété du code, l'accès aux données. *Preuve :* les clauses et un contrôle réalisé. *Erreur fréquente :* découvrir à la fin du contrat que le code se trouve sur le compte personnel d'un prestataire.

## 54.3 Séparer et changer : 8.31 et 8.32

**8.31 Séparation des environnements.** Le but est qu'un essai ne casse pas la production et qu'un développeur n'y accède pas par habitude. Développement, test et production ont des comptes, des réseaux et des données distincts. *Preuve :* un développeur montre ce qu'il voit en production. *Erreur fréquente :* des environnements séparés qui partagent le même mot de passe de base de données.

**8.32 Gestion des changements.** Le but est que les modifications soient évaluées, approuvées, testées, réversibles et tracées. On prévoit une voie rapide pour les urgences, avec une validation après coup (chapitre 17). *Preuve :* cinq modifications observées sur les systèmes et retrouvées dans l'outil. Cet ordre est important, car il révèle les changements non déclarés. *Erreur fréquente :* un comité hebdomadaire qui approuve 60 demandes en vingt minutes.

## 54.4 Les données de test et les audits : 8.33 et 8.34

**8.33 Informations de test.** Le but est de ne pas exposer de vraies données pour essayer un programme. On fabrique des données, ou on les masque. Quand une vraie donnée est indispensable, on l'autorise, on la protège et on l'efface ensuite. *Preuve :* le contenu d'une base de test, ouvert devant l'auditeur. *Erreur fréquente :* ne protéger que la production, alors que la copie est lisible par quarante personnes.

**8.34 Protection des systèmes pendant les audits.** Le but est qu'un audit ne provoque pas l'incident qu'il cherche. On convient du périmètre, des horaires, des accès en lecture seule, d'un numéro d'urgence. *Preuve :* la convention signée avant le test. *Erreur fréquente :* scanner un automate industriel comme un serveur ordinaire, et arrêter une ligne.

## 54.5 Après la dernière mesure

Les 93 mesures tiennent ensemble. Une sauvegarde (8.13) n'a de valeur que si les droits (8.2) empêchent de l'effacer, si une alerte (8.16) signale l'essai, si une procédure (5.37) permet de restaurer et si quelqu'un a essayé (5.30). Quand on prépare un audit, on gagne à raisonner par histoire plutôt que par numéro. Racontez une attaque par rançongiciel du premier courriel à la reprise. En chemin, vous aurez cité une trentaine de mesures, et vous saurez exactement où l'histoire tourne mal.
