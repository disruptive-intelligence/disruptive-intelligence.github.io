---
title: Chapitre 14 — Sécurité des APIs
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie III — Authentification et API
  - index.md
---

Les spécificités : pas d'interface utilisateur → pas de « frontend qui cache les boutons » → chaque endpoint doit être sécurisé indépendamment.

**REST API security** : authentification (API keys, Bearer tokens, OAuth 2.0), autorisation (RBAC/ABAC — middleware systématique, ne jamais vérifier les droits uniquement dans le contrôleur), validation des entrées (schéma JSON strict — rejeter tout ce qui n'est pas conforme au schéma, limites de taille), rate limiting (par IP, par compte, par endpoint — contre la consommation excessive et les abus automatisés), pagination (TOUJOURS une limite de résultats par page — un endpoint sans pagination permet à l'attaquant de dump toute la base), versioning (ne pas exposer d'anciennes versions non maintenues). Le **mass assignment** (l'attaquant envoie des champs non prévus — `{"role": "admin"}` — qui sont appliqués si le framework les accepte automatiquement ; protection : allowlist de champs modifiables — `serializer.validated_data` plutôt que `request.data` directement).

**GraphQL security** : introspection désactivée en production (sinon l'attaquant obtient le schéma complet), query depth/complexity limiting (une requête récursive `{user {friends {friends {friends...}}}}` peut OOM le serveur), batching attacks (envoyer des centaines de requêtes en un seul batch), et autorisation par résolveur (pas par type — vérifier les droits à chaque résolveur, pas seulement au niveau du type).

**gRPC et WebSocket security** : authentification par token/certificat, validation des messages (protobuf pour gRPC, schéma pour WebSocket), timeouts.

L'**API Gateway** comme point de contrôle centralisé (authentification, rate limiting, logging, transformation — Kong, AWS API Gateway, Traefik).

## Lire le contrat, puis essayer ce qu'il ne dit pas

Une documentation OpenAPI décrit les champs attendus. Elle ne dit pas toujours qui peut les utiliser. Pour `PATCH /users/42`, essayez un nom normal, puis ajoutez `role`, `organisation` ou `email_verified`. Le serveur doit refuser les champs interdits, au lieu de les accepter en silence. Vérifiez également la réponse : elle ne doit pas renvoyer des informations internes simplement parce que l'écran ne les affiche pas.

Pour GraphQL, masquer le schéma complique un peu la découverte, mais ne protège pas les données. Un attaquant peut deviner des champs ou lire le code JavaScript. La vraie barrière se trouve dans l'autorisation de chaque donnée et dans le coût maximal de la demande.

## Une limite adaptée au danger

Dix lectures par seconde peuvent être normales pour un tableau de bord. Dix demandes de remboursement par seconde ne le sont pas. Une même limite pour tout le site gêne les utilisateurs et laisse passer certains abus. SecureHealth fixe donc des règles par action, par compte et parfois par dossier.

Elle observe d'abord l'usage habituel, puis commence par signaler les dépassements. Après quelques jours, elle bloque ceux qui n'ont aucune explication. Le message indique quand réessayer, sans révéler d'information inutile. L'équipe peut aussi accorder une limite différente à un hôpital important, avec une date et une raison.

---
