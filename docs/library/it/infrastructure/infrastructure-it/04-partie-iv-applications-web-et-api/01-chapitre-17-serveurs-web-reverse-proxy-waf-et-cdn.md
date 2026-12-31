---
title: Chapitre 17 — Serveurs web, reverse proxy, WAF et CDN
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie IV — Applications, web et API
  - index.md
---

Les 3 serveurs web majeurs : **Apache httpd** (configuration par fichiers .conf et .htaccess, modules mod_ssl/mod_security/mod_rewrite, logs access_log et error_log), **Nginx** (configuration déclarative, reverse proxy natif, performant en charge, logs access.log et error.log), **IIS** (Internet Information Services — intégré à Windows Server, configuration via GUI ou web.config, logs IIS dans W3SVC).

La configuration sécurisée : headers de sécurité (Strict-Transport-Security — HSTS, X-Content-Type-Options: nosniff, Content-Security-Policy — CSP, dont la directive frame-ancestors remplace aujourd'hui X-Frame-Options, et Referrer-Policy), masquage de la version serveur (ServerTokens Prod sur Apache, server_tokens off sur Nginx), désactivation du directory listing (Options -Indexes), permissions strictes sur les fichiers web (pas de world-writable), et HTTPS obligatoire (redirect 80 → 443, Let's Encrypt + certbot pour l'automatisation).

Le **reverse proxy** est un intermédiaire entre les clients et les serveurs backend — il masque l'IP et la technologie du backend, centralise les certificats TLS, ajoute des headers de sécurité, et fournit un point unique de logging. **TLS termination** (le reverse proxy déchiffre TLS → trafic interne en clair sauf rechiffrement) et **mTLS** (authentification mutuelle — les deux côtés présentent un certificat, utilisé entre microservices et en Zero Trust).

Le **load balancer** répartit les requêtes entre serveurs backend (round-robin, least connections, IP hash, weighted) avec des health checks pour retirer les serveurs en panne. Le **WAF** (Web Application Firewall) filtre les requêtes HTTP malveillantes (ModSecurity + OWASP CRS, WAF cloud — AWS WAF, Cloudflare) — limite : ne remplace pas le secure coding, contournable par encodage/obfuscation. Le **CDN** (Cloudflare, Akamai, CloudFront) distribue le contenu géographiquement, absorbe les DDoS, et masque l'IP d'origine.

Les **logs web** comme source d'investigation : patterns suspects dans access_log — rafales de 404 (scan de répertoires), POST vers des fichiers uploadés (web shell), caractères spéciaux dans les URLs (' -- UNION <script>), user-agents d'outils de scan (sqlmap, nikto, dirsearch).

## Qui a vraiment fait la demande ?

Derrière un reverse proxy, le serveur d'application voit toutes les connexions arriver de la même adresse : celle du proxy. L'adresse d'origine est transmise dans un en-tête, souvent `X-Forwarded-For`. Mais un en-tête s'écrit librement. Si l'application le croit sans condition, un visiteur peut se faire passer pour une adresse interne, contourner une limite de débit ou salir les journaux.

La règle est de n'accepter cet en-tête que s'il vient du proxy connu, et de demander au proxy d'écraser la valeur reçue au lieu de la compléter. Il faut aussi que le serveur d'application refuse les connexions directes. Sinon, tous les filtres placés devant deviennent facultatifs, pour qui connaît l'adresse du serveur.

## Le CDN voit tout ce qu'il transporte

Un CDN rapproche le contenu des visiteurs et absorbe des attaques qu'aucune entreprise ne pourrait encaisser seule. Pour cela, il déchiffre en général le trafic, l'examine, puis le rechiffre vers votre serveur. Il voit donc les pages, les cookies et parfois les formulaires. C'est un choix raisonnable pour beaucoup de sites, à condition de le faire en le sachant et de vérifier ce que dit le contrat.

Le cache apporte un second piège. Une page personnelle mise en cache par erreur peut être servie au visiteur suivant. Tout ce qui dépend d'un compte doit donc porter l'instruction `Cache-Control: no-store`, et l'on vérifie avec deux comptes différents plutôt que de faire confiance au réglage. Enfin, une panne du CDN rend tous ses clients indisponibles en même temps. Décidez à l'avance si vous savez passer sans lui, et ce que vous perdez en le faisant.

## Lire un journal web comme une histoire

Une ligne seule dit peu de choses. En regroupant par adresse et par ordre d'heure, une histoire apparaît : deux cents erreurs 404 en une minute, puis une page d'administration trouvée, puis plusieurs essais de connexion, puis un envoi de fichier, puis des appels réguliers à un fichier PHP qui n'existait pas la veille. Ce n'est pas la quantité d'erreurs qui inquiète, c'est la réussite qui vient après.

Notez que le contenu d'une requête POST n'est en général pas enregistré. Vous verrez que quelqu'un a envoyé quelque chose, pas ce qu'il a envoyé. Pour le savoir, il faut les journaux de l'application, ou le fichier lui-même sur le disque.

---
