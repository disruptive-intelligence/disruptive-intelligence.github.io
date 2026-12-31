---
title: Chapitre 13 — Bases de données NoSQL
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie III — Données, stockage, messagerie et transferts
  - index.md
---

Pourquoi NoSQL : scalabilité horizontale, schéma flexible, performances sur de gros volumes, cas d'usage spécifiques. Les types : **document** (MongoDB — port 27017), **clé-valeur** (Redis — port 6379), **colonnes** (Cassandra — port 9042), **graphe** (Neo4j — port 7474), **search** (Elasticsearch/OpenSearch — port 9200).

**MongoDB** : documents JSON/BSON dans des collections. Le risque historique : MongoDB sans authentification exposé sur Internet — des dizaines de milliers de bases ransonnées. Les versions récentes n'écoutent par défaut que sur la machine locale ; l'exposition vient alors d'une ouverture volontaire, faite sans activer l'authentification. Toujours faire les deux ensemble : authentification, et écoute limitée à l'adresse utile. **Redis** : base clé-valeur en mémoire, ultra-rapide (cache, sessions). Le risque : un Redis exposé sans authentification permet, selon les droits du service, d'écrire un fichier sur le serveur et d'y exécuter des commandes. Depuis la version 3.2, un mode protégé refuse les connexions distantes tant qu'aucun mot de passe n'est défini,[^redis] mais on le désactive souvent « pour que ça marche ». **Elasticsearch** : moteur de recherche full-text, backend de la stack ELK. Le risque : une API sur le port 9200 sans authentification donne la lecture et la suppression de tous les index, donc de journaux souvent sensibles. Depuis la version 8, la sécurité est activée automatiquement au premier démarrage ;[^elastic] les cas dangereux sont surtout de vieilles versions et des installations où on l'a coupée. **NoSQL injection** : concept similaire à l'injection SQL adapté au langage de requête NoSQL (MongoDB : { username: {$ne: null} } → bypass d'authentification).

## Choisir selon la question posée aux données

NoSQL ne veut pas dire « plus moderne ». Pour des commandes, des factures et des stocks, une base relationnelle reste le meilleur choix, car elle garantit qu'une vente retire bien l'article du stock, ou que rien ne se passe. Les autres familles deviennent intéressantes quand la question change. Garder dix millions de sessions courtes et y accéder en un instant convient à Redis. Chercher un mot dans un milliard de lignes de journaux convient à Elasticsearch. Suivre des liens entre personnes, sociétés et comptes convient à une base orientée graphe.

Beaucoup d'entreprises utilisent plusieurs moteurs, et c'est là que les ennuis commencent. Chacun a ses droits, ses sauvegardes, ses mises à jour et ses réglages. Un moteur ajouté pour gagner trois jours dans un projet demandera de l'attention pendant dix ans. PostgreSQL sait aussi stocker des documents JSON et faire de la recherche de texte ; pour des besoins moyens, il évite souvent d'en ajouter un second.

## Pourquoi ces bases se retrouvent sur Internet

Des vagues entières de bases ont été effacées et remplacées par une demande de rançon, sans aucune faille. L'histoire se ressemble chaque fois. Un développeur lance le moteur dans un conteneur, publie son port pour y accéder depuis son poste, et le serveur possède une adresse publique. Avec Docker, un port publié peut en plus contourner les règles que l'on croyait actives dans le pare-feu de la machine.

Deux habitudes suffisent dans la plupart des cas : ne publier le port que sur l'adresse locale, et mettre un mot de passe dès le premier jour, même en développement. On ajoute un contrôle régulier depuis l'extérieur, qui regarde ce que l'entreprise expose réellement. Un attaquant fait ce contrôle en permanence ; mieux vaut le faire avant lui.

## Une base « temporaire » contient de vraies données

Un cache Redis paraît sans importance puisqu'on peut le vider. Il contient pourtant les sessions des utilisateurs connectés, et qui lit une session prend la place de la personne. Un index de recherche recopie souvent des données que l'on protège soigneusement ailleurs. Quand on classe les systèmes par sensibilité, il faut donc regarder ce qu'ils contiennent à un instant donné, et non l'importance que le projet leur donnait au départ.

[^redis]: Redis, [documentation de sécurité](https://redis.io/docs/latest/operate/oss_and_stack/management/security/).
[^elastic]: Elastic, [configuration automatique de la sécurité](https://www.elastic.co/docs/deploy-manage/security/self-auto-setup).

---
