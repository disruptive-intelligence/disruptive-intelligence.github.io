---
title: Chapitre 3 — Le modèle de sécurité du navigateur
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

Le navigateur comme sandbox — il exécute du code JavaScript de n'importe quel site. La **Same-Origin Policy** (SOP — le fondement : un script d'un origin ne peut pas accéder aux données d'un autre origin ; un origin = scheme + host + port). Le **CORS** (Cross-Origin Resource Sharing — mécanisme qui assouplit la SOP de manière contrôlée ; l'erreur dangereuse consiste à renvoyer automatiquement l'origine reçue tout en autorisant les cookies ; les navigateurs refusent en revanche la combinaison du caractère `*` et des cookies). La **CSP** (Content Security Policy — header qui contrôle quelles ressources le navigateur peut charger ; défense en profondeur contre le XSS ; une CSP stricte avec nonces est la meilleure protection complémentaire).

Les **cookies** (HttpOnly — non accessible par JavaScript → protège contre le vol par XSS, Secure — uniquement en HTTPS, SameSite — à définir explicitement, car le choix par défaut varie selon les navigateurs → limite le CSRF, Domain/Path — scope). Les **headers de sécurité** : X-Content-Type-Options: nosniff, X-Frame-Options: DENY (anti-clickjacking), Strict-Transport-Security (HSTS — force HTTPS), Referrer-Policy, Permissions-Policy.

## Ce que chaque protection empêche vraiment

Ces mécanismes se ressemblent, mais ils ne protègent pas du même problème. La **Same-Origin Policy** empêche un autre site de lire la réponse. Elle ne l'empêche pas toujours d'envoyer une demande : c'est là que le CSRF intervient. Le CORS ouvre certaines lectures entre sites ; il ne contrôle pas les droits des utilisateurs. Un programme lancé hors du navigateur ignore complètement ses règles.

La **CSP** agit dans la page. Elle peut refuser un script que le serveur n'a pas autorisé. Elle ne corrige pas l'erreur qui a laissé entrer ce script et ne protège pas une API appelée directement. Retenez une question simple pour chaque mesure : « Quel acteur doit obéir à cette règle ? » Si la réponse est « le navigateur », le serveur a encore besoin de ses propres contrôles.

## Installer une CSP sans casser le site

Une politique stricte posée un vendredi soir peut bloquer le paiement ou l'agenda. Commencez en mode observation. Le navigateur signale les ressources qui seraient refusées, sans les bloquer. L'équipe retire les scripts inutiles et ajoute une valeur aléatoire, appelée **nonce**, aux scripts voulus. Cette valeur change à chaque réponse.

```http
Content-Security-Policy-Report-Only: script-src 'nonce-VALEUR_ALEATOIRE' 'strict-dynamic'; object-src 'none'; base-uri 'none'
```


`VALEUR_ALEATOIRE` représente ici une vraie valeur créée par le serveur pour chaque page. La recopier telle quelle annulerait la protection. Après une période sans erreur légitime, l'équipe remplace l'en-tête d'observation par `Content-Security-Policy`. Elle garde les rapports, car ils peuvent révéler une nouvelle injection ou un script publicitaire ajouté sans prévenir.

---
