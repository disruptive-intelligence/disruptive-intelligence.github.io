---
title: Chapitre 10 — CSRF, clickjacking et attaques côté client
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

Le **CSRF** (Cross-Site Request Forgery — forcer le navigateur de la victime à envoyer une requête authentifiée vers un site vulnérable). Les protections : CSRF tokens (synchronizer pattern — un token unique par session, vérifié à chaque requête mutante), double submit cookie, et SameSite cookies (`SameSite=Lax`, fixé explicitement, bloque l'envoi du cookie avec les formulaires POST venus d'un autre site ; il ne remplace pas le token CSRF).

Le **clickjacking** (iframe invisible qui trompe l'utilisateur pour qu'il clique sur un bouton caché). Protection : X-Frame-Options: DENY ou CSP frame-ancestors 'none'. Les attaques côté client modernes : DOM clobbering (collision de noms entre les éléments du DOM et les variables JavaScript), prototype pollution (modifier Object.prototype pour injecter des propriétés dans tous les objets), postMessage abuse (messages cross-origin non validés).

## L'histoire d'un clic qui n'a pas eu lieu

Alice est connectée à SecureHealth. Dans un autre onglet, elle ouvre une page piégée. Cette page envoie un formulaire qui demande de changer l'adresse de contact. Le navigateur joint le cookie d'Alice et l'application croit qu'elle a cliqué. C'est le CSRF : l'attaquant n'a pas lu la réponse, mais il a réussi à déclencher l'action.

Le token CSRF demande une valeur que l'autre site ne connaît pas. Pour une opération sensible, on peut aussi vérifier l'origine de la demande et redemander une preuve d'identité. Évitez surtout de modifier une donnée avec une simple adresse GET. Un lecteur d'e-mails ou un outil de sécurité pourrait ouvrir le lien automatiquement et valider l'action à la place d'une personne.

## Autoriser une page dans un cadre

Le clickjacking cache une vraie page sous une autre. Interdire tous les cadres est simple si SecureHealth n'en a pas besoin. Si un hôpital doit intégrer l'agenda dans son portail, la CSP peut autoriser ce portail précis avec `frame-ancestors`. L'équipe teste alors l'agenda dans le portail et vérifie qu'un autre site reste bloqué.

Les messages envoyés entre deux fenêtres suivent la même idée. Le code vérifie l'adresse exacte de l'expéditeur et la forme du message. Se contenter de chercher `securehealth` dans l'adresse est dangereux : un attaquant peut acheter un nom de domaine qui contient ce mot.

---
