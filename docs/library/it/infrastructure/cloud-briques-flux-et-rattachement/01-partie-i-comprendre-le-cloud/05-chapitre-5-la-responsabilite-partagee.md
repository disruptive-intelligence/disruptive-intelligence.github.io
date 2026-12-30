---
title: Chapitre 5 — La responsabilité partagée
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 5.1 Le contrat implicite

Le fournisseur répond de la sécurité *du* cloud : les bâtiments, le matériel, l'hyperviseur, le réseau interne. Le client répond de la sécurité *dans* le cloud : ce qu'il y met et la façon dont il le règle. La frontière se déplace selon le modèle de service.

| | IaaS | PaaS | SaaS |
|---|---|---|---|
| Bâtiments, matériel, hyperviseur | Fournisseur | Fournisseur | Fournisseur |
| Système d'exploitation et correctifs | **Client** | Fournisseur | Fournisseur |
| Application | **Client** | **Client** | Fournisseur |
| Règles réseau | **Client** | Partagé | Surtout fournisseur |
| Identités et droits | **Client** | **Client** | **Client** |
| Données et classification | **Client** | **Client** | **Client** |
| Réglages du service | **Client** | **Client** | **Client** |

Trois lignes ne changent jamais : les identités, les données et les réglages. C'est exactement là que se produisent la plupart des incidents.

## 5.2 Les zones grises

Le tableau est propre, la réalité l'est moins. Le fournisseur sauvegarde-t-il votre base gérée ? Oui, souvent, mais pendant sept jours seulement, et la sauvegarde peut disparaître avec la base. Conserve-t-il les journaux ? Quelques-uns, parfois trente jours, parfois contre paiement. Corrige-t-il votre conteneur ? Il corrige la plateforme, pas l'image que vous avez apportée.

Pour chaque service important, on écrit donc une page qui répond à six questions :

1. Qui applique les correctifs, et sur quoi ?
2. Qu'est-ce qui est sauvegardé, combien de temps, et qui peut supprimer la sauvegarde ?
3. Quels journaux existent, où sont-ils, et combien de temps ?
4. Qu'est-ce qui est accessible depuis Internet par défaut ?
5. Qui peut créer un accès d'administrateur ?
6. Que se passe-t-il à la fin du contrat ?

## 5.3 Une affaire qui résume tout

Au printemps 2024, des attaquants ont volé les données de nombreux clients de Snowflake, un service d'analyse de données. Environ cent soixante-cinq organisations ont été averties d'une exposition possible. L'enquête de Mandiant n'a pas trouvé de brèche chez le fournisseur : les intrus ont utilisé des identifiants volés auparavant par des logiciels espions, sur des comptes sans authentification multifacteur, avec des mots de passe parfois inchangés depuis des années[^c5-snow].

Le fournisseur n'avait pas failli au contrat. Les clients n'avaient pas compris leur part. Depuis, une question s'est imposée dans tous les audits : le fournisseur *permet-il* une protection, ou l'*impose-t-il* ?

## 5.4 Le partage vu par un incident

Une façon vivante de comprendre le partage consiste à rejouer un incident et à demander, à chaque étape, qui agit.

*Une faille critique est publiée dans un composant du système Linux.* Pour les machines virtuelles de HELIOMED, c'est à elle de corriger. Pour sa base gérée, le fournisseur corrige, pendant une fenêtre de maintenance que HELIOMED a choisie, ou n'a jamais choisie. Pour ses conteneurs, le fournisseur corrige les machines qui les portent, mais les images contiennent leur propre copie du composant : HELIOMED doit les reconstruire. Pour ses fonctions, le fournisseur corrige l'environnement, sauf si elle a figé une version ancienne.

Une même faille, quatre réponses. L'équipe qui répond « nous sommes dans le cloud, c'est géré » a raison dans un cas sur quatre.

## 5.5 Une chaîne et non un couple

Le modèle montre deux acteurs. La réalité en compte souvent cinq : le fournisseur de cloud, l'éditeur du logiciel, l'intégrateur, l'infogérant et le client. Un éditeur de SaaS est lui-même client d'un fournisseur, et porte à son tour la moitié client du partage.

On demande donc à l'éditeur ce que l'on se demande à soi-même : où sont vos journaux, qui possède des droits d'administration sur nos données, vos sauvegardes sont-elles verrouillées, à quand remonte votre dernière restauration ? Une réponse qui cite seulement les certifications de l'hébergeur sous-jacent est une réponse à côté.

> **À retenir.** On peut confier l'exploitation. On ne confie ni la décision d'ouvrir un accès, ni la responsabilité des données.

[^c5-snow]: Mandiant, *UNC5537 Targets Snowflake Customer Instances for Data Theft and Extortion*, juin 2024. https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion
