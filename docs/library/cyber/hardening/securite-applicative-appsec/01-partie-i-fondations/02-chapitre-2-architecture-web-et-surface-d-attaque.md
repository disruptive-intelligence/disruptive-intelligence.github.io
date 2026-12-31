---
title: Chapitre 2 — Architecture web et surface d'attaque
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

Le modèle client-serveur. **HTTP en profondeur** : méthodes (GET, POST, PUT, DELETE, PATCH, OPTIONS), URL cible, headers (Host, Content-Type, Authorization, Cookie, User-Agent), corps. La réponse : status codes (200, 301, 403, 404, 500), headers (Set-Cookie, Content-Security-Policy, CORS), corps. Chaque élément est manipulable par l'attaquant. **HTTPS/TLS** : TLS 1.2 minimum, 1.3 recommandé. Ce que TLS protège (confidentialité et intégrité en transit) et ce qu'il ne protège PAS (les vulnérabilités de l'application — une injection SQL transite parfaitement en HTTPS). **URLs, routes, paramètres** : path (IDOR, path traversal), query string (injection, XSS), fragment (DOM-based XSS).

Les **architectures modernes** : monolithe (surface limitée, vulnérabilités concentrées), microservices (surface multipliée — chaque service est un point d'entrée, mais isolation possible), SPA + API (le frontend est du code dans le navigateur de l'utilisateur — non fiable par définition, le backend est la seule source de vérité), BFF (Backend For Frontend — proxy entre SPA et APIs), API Gateway (centralise auth, rate limiting, routage). Le reverse proxy (Nginx, Traefik — terminaison TLS, headers de sécurité), le load balancer, le CDN (Cloudflare, CloudFront). Les erreurs de configuration : IP spoofing via X-Forwarded-For, host header injection, cache poisoning.

La cartographie de la surface d'attaque : formulaires (injection, XSS), endpoints API (IDOR, auth bypass, mass assignment), uploads (webshell), webhooks (SSRF), WebSockets (injection, auth bypass), headers HTTP (host injection, CRLF).

## Suivre une demande de bout en bout

Un médecin clique sur « Ouvrir le dossier ». Le navigateur prépare une demande HTTP avec l'adresse, son cookie et parfois d'autres données. Le CDN reçoit cette demande, le répartiteur choisit un serveur, l'API vérifie la session, puis la base renvoie les informations. Chaque étape ajoute ou transforme quelque chose. Pour trouver une faille, il faut savoir où l'information a été contrôlée et quelle étape suivante lui fait confiance.

```mermaid
flowchart TB
    U[Navigateur<br/>code contrôlé par l'utilisateur] --> W[WAF ou proxy<br/>premier filtre]
    W --> A[API<br/>identité et droits]
    A --> B[Base de données<br/>compte limité]
    A --> F[Documents<br/>accès temporaire]
    A --> T[Service extérieur<br/>destination autorisée]
    A --> J[Journaux<br/>sans secret]
```


Prenons l'en-tête `X-Forwarded-For`, qui doit indiquer l'adresse du visiteur. Le répartiteur peut l'écrire pour l'application. Mais si l'application accepte aussi des connexions directes, un attaquant écrit lui-même l'adresse de son choix. La bonne règle n'est donc pas « refuser cet en-tête ». Elle est : n'accepter sa valeur que lorsqu'elle vient d'un serveur connu, et empêcher les connexions qui contournent ce serveur.

## Faire une carte qui reste vraie

Une carte faite une fois par an sera fausse dès la prochaine livraison. SecureHealth part donc du code et des journaux : quelles routes existent, lesquelles sont appelées, quelle équipe les possède ? Une ancienne API encore utilisée par trois clients doit apparaître au même titre que la nouvelle.

Pour chaque entrée, l'équipe note le type de donnée, la preuve d'identité demandée et la personne responsable. Quand personne ne reconnaît une route, on ne la supprime pas au hasard. On observe les appels, on prévient les utilisateurs possibles et on organise son arrêt. Cette petite enquête révèle souvent une ancienne version oubliée, bien plus exposée que l'application visible.

> **🎯 SecureHealth — cartographie :** SPA React (Vercel) → API Django REST Framework (EC2/ALB) → PostgreSQL (RDS) → S3 (documents médicaux). Services tiers : Stripe, SendGrid, Twilio. 47 endpoints API, 3 formulaires, 1 upload, 1 webhook Stripe, 1 WebSocket notifications.

---
