---
title: Chapitre 12 — Bases de données relationnelles (SQL)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie III — Données, stockage, messagerie et transferts
  - index.md
---

Le modèle relationnel (tables, colonnes, clés primaires/étrangères, relations). SQL en pratique (SELECT, JOIN, INSERT, UPDATE, DELETE — les requêtes qu'un analyste doit comprendre pour investiguer). Les SGBD majeurs : **MySQL/MariaDB** (port 3306, le plus répandu en web — fichiers my.cnf, general_log, slow_query_log), **PostgreSQL** (port 5432, le plus riche fonctionnellement — postgresql.conf, pg_log, pgaudit), **SQL Server** (port 1433, écosystème Microsoft — .mdf/.ldf, SQL Audit), **Oracle** (port 1521, grandes entreprises/legacy — Unified Auditing).

L'**injection SQL** est l'une des vulnérabilités les plus dévastatrices. Le principe : l'attaquant insère du code SQL dans un champ utilisateur que l'application concatène dans une requête sans la nettoyer. Impact : lecture de toute la base, modification ou suppression de données, exécution de commandes OS (xp_cmdshell sur SQL Server, INTO OUTFILE sur MySQL, COPY TO sur PostgreSQL), contournement d'authentification. Défense : requêtes paramétrées (prepared statements), ORM, validation des entrées, moindre privilège sur le compte DB de l'application.

Les **credentials dans les fichiers de configuration** : les mots de passe de connexion à la base sont souvent en clair dans les fichiers de conf — .my.cnf, .pgpass, web.config, .env, wp-config.php, connection strings. Un attaquant qui accède au serveur applicatif trouve souvent les credentials DB.

📋 **Logs & traces à surveiller** — Sources : slow_query_log (MySQL), pg_log (PostgreSQL), SQL Audit (SQL Server). Normal : SELECT sur les tables applicatives, connexions depuis le serveur applicatif. Suspect : UNION SELECT, SLEEP(), tentatives d'export/écriture fichier, accès aux tables système (information_schema, pg_shadow).

## Les droits de l'application, deuxième barrière

La requête paramétrée empêche l'injection. Mais un jour, une requête oubliée passera. Ce qui se produit alors dépend du compte que l'application utilise pour parler à la base. S'il est propriétaire de tout, l'attaquant lit, modifie et supprime tout. S'il ne peut que lire et écrire dans les cinq tables nécessaires, les dégâts s'arrêtent là.

En PostgreSQL, cette séparation s'écrit en quelques lignes. Le compte `portail` peut consulter et ajouter des livraisons, et rien d'autre :

```sql
CREATE ROLE portail LOGIN;
GRANT USAGE ON SCHEMA public TO portail;
GRANT SELECT, INSERT ON livraisons TO portail;
```


Un autre compte, utilisé seulement pendant les mises à jour, peut modifier la structure des tables. L'application en service ne connaît pas son mot de passe. Cette discipline demande un peu d'effort au départ, et elle évite aussi les accidents : un script lancé sur la mauvaise base ne peut pas effacer ce qu'il n'a pas le droit de toucher.

## Surveiller une base sans la noyer

Enregistrer toutes les requêtes d'une base active produit des volumes énormes et recopie des données personnelles dans les journaux. On choisit donc ce qui compte : les connexions, les échecs, les changements de droits, les modifications de structure et les accès aux tables les plus sensibles.

Le signal le plus parlant est souvent le volume. Le portail lit d'habitude une livraison à la fois. Une seule requête qui en ramène deux cent mille mérite un regard, même si elle vient du bon compte et du bon serveur. C'est à cela que ressemble une fuite vue depuis la base : rien d'interdit, mais une quantité que personne n'a jamais demandée.

## Sauvegarder une base n'est pas copier ses fichiers

Une base en service écrit en permanence. Copier ses fichiers pendant ce temps peut donner un ensemble incohérent, impossible à rouvrir. On utilise l'outil prévu par le moteur, qui produit un état cohérent, et l'on conserve en plus le journal des transactions. Ce journal permet de rejouer les modifications jusqu'à un instant choisi, par exemple 14 h 32, juste avant la suppression accidentelle de 14 h 33. C'est ce qui manque dans l'épisode 5 du chapitre 14, où trois jours de transactions sont absents.

---
