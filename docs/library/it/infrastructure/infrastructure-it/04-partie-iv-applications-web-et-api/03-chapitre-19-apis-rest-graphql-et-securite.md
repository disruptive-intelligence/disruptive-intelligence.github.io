---
title: 'Chapitre 19 — APIs : REST, GraphQL et sécurité'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie IV — Applications, web et API
  - index.md
---

**REST** (Representational State Transfer) : ressources identifiées par URL (/api/v1/users/42), verbes HTTP (GET/POST/PUT/DELETE), JSON, stateless. **GraphQL** : requêtes flexibles (le client demande exactement les champs voulus), introspection (par défaut activée → cartographie complète de l'API pour l'attaquant), risques spécifiques (requêtes imbriquées → DoS, injection). **SOAP** (Simple Object Access Protocol — XML, WSDL, legacy mais encore présent en entreprise — interfaces bancaires, ERP).

L'authentification API : **API Keys** (simple token dans le header — à protéger, à restreindre par IP/scope, à roter régulièrement), **OAuth 2.0** (authorization code flow — le standard moderne), **Bearer tokens** (JWT dans le header Authorization), **JWT** (JSON Web Token — structure header.payload.signature, signature HMAC ou RSA ; risques : alg:none → signature désactivée, secret HMAC faible → brute force, pas de vérification de la signature côté serveur, token trop longue durée de vie), **mTLS** (authentification mutuelle pour les API internes).

LIGNE:**OWASP API Security Top 10**, édition 2023 :[^api10] BOLA (lire l'objet d'un autre utilisateur en changeant son identifiant — la première faille des API), Broken Authentication (connexion et jetons fragiles), Broken Object Property Level Authorization (l'API renvoie ou accepte des champs qu'elle aurait dû filtrer), Unrestricted Resource Consumption (aucune limite de volume, de coût ou de débit), Broken Function Level Authorization (une fonction d'administration appelée par un utilisateur ordinaire). Les cinq suivantes concernent l'abus de parcours métier sensibles, la SSRF, la mauvaise configuration, l'inventaire incomplet des API et la confiance excessive dans les API des autres. (accès aux objets d'autres utilisateurs — la vulnérabilité API #1), Broken Authentication (auth faible sur l'API), Excessive Data Exposure (l'API renvoie plus de données que nécessaire — le client filtre au lieu du serveur), Lack of Rate Limiting (pas de throttling → brute force, DoS), Broken Function Level Authorization (accès à des fonctions admin sans vérification).

La documentation comme surface d'attaque : Swagger/OpenAPI exposé publiquement = cartographie complète de l'API pour l'attaquant (endpoints, paramètres, types, exemples).

## Une API a besoin d'un propriétaire

L'API des transporteurs de CargoPlex a été écrite pour un projet pilote. Elle a plu, d'autres partenaires sont arrivés, et la version provisoire est devenue le cœur des échanges. Personne ne l'a jamais relue. La première question de Lucas n'est donc pas technique : qui en est responsable ? Tant qu'il n'y a pas de réponse, aucune correction ne tiendra.

L'inventaire vient ensuite. On compare la documentation, les règles du reverse proxy et le trafic réel. Les différences racontent souvent la même chose : une ancienne version que l'on croyait arrêtée, une adresse de test ouverte, une route d'export connue d'un seul développeur. Une API oubliée est dangereuse justement parce qu'elle fonctionne encore.

## Remplacer une clé partagée sans couper les partenaires

Tous les transporteurs utilisent la même clé. Elle ne permet pas de savoir qui a fait quoi, et la changer arrêterait tout le monde le même jour. La migration se fait donc par recouvrement. Chaque partenaire reçoit sa propre identité, l'ancienne clé reste acceptée pendant une période annoncée, et le journal indique qui l'emploie encore. On appelle les derniers, puis on la coupe.

Une fois les identités séparées, on peut enfin limiter chacun à ses propres livraisons, fixer un débit raisonnable par partenaire et arrêter un seul compte en cas de problème. La séparation des identités n'est pas une formalité. C'est elle qui rend toutes les autres protections possibles.

## Cacher la documentation ne suffit pas

Une documentation Swagger publique aide un attaquant, et on peut la réserver aux partenaires. Mais l'application mobile contient la liste des adresses, et n'importe qui peut observer ce que son propre navigateur envoie. Il faut donc construire l'API en supposant que tout le monde connaît son plan. Si la connaissance d'une adresse suffit pour lire des données, le problème est l'absence de contrôle, pas la page de documentation.

[^api10]: OWASP, [API Security Top 10, édition 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/).

---
