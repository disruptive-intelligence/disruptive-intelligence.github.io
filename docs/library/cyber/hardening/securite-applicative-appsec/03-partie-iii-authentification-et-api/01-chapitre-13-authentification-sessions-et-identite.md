---
title: Chapitre 13 — Authentification, sessions et identité moderne
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie III — Authentification et API
  - index.md
---

L'authentification locale : stockage des mots de passe (bcrypt/Argon2 — JAMAIS de hash simple), politique de mot de passe NIST SP 800-63B-4 (au moins 15 caractères si le mot de passe est utilisé seul, pas de mélange imposé, liste de mots de passe compromis, pas de rotation forcée sans raison)[^nist]. Les **sessions** : session ID côté serveur (stocké en cookie HttpOnly, Secure, SameSite — le serveur maintient l'état) vs JWT côté client (le token contient les claims, signé par le serveur — stateless mais révocation difficile). Session fixation, session hijacking, invalidation (le logout doit détruire la session côté serveur, pas seulement supprimer le cookie côté client).

Le **MFA** : TOTP (Google Authenticator, Authy — basé sur le temps), WebAuthn/passkeys (clé cryptographique liée au site, conservée sur un appareil ou synchronisée entre plusieurs), push notification. Les SMS sont déconseillés comme second facteur (interception via SIM swapping, SS7 attacks).

**OAuth et OpenID Connect** : OAuth délègue un droit d'accès ; OpenID Connect ajoute l'identité de l'utilisateur. OAuth 2.1 rassemble les bonnes pratiques, mais restait un projet de norme en décembre 2026.[^oauth21] Authorization Code + PKCE pour les SPA et les mobiles (PKCE empêche l'interception du code d'autorisation). Les erreurs courantes : redirect URI ouvertes (l'attaquant redirige le token vers son serveur), token leakage via le header Referer, state/nonce manquants (permet le CSRF sur le flux OAuth), client credentials exposées dans le frontend JavaScript (le client_secret ne doit JAMAIS être dans le frontend).

Les **passkeys/WebAuthn** : authentification sans mot de passe par clé cryptographique — résistant au phishing (la clé est liée au domaine), au credential stuffing, et au brute force. La prise en charge est native dans les navigateurs et les OS modernes (Chrome, Safari, Windows Hello).

L'authentification pour les **microservices** : mTLS (mutual TLS — les services s'authentifient mutuellement par certificat), service mesh (Istio/Linkerd — mTLS automatique), et JWT inter-services (un token signé qui porte l'identité et les droits du service appelant).

## Se connecter ne donne pas tous les droits

La connexion répond à la question « Qui êtes-vous ? ». Les droits répondent à « Que pouvez-vous faire ici ? ». Une passkey très solide n'empêche pas un patient connecté de lire le mauvais dossier si l'API oublie sa seconde vérification. Les deux sujets restent séparés dans le code et dans les tests.

Pour une application web classique, une session conservée par le serveur est souvent plus simple à annuler qu'un JWT. Quand Alice signale le vol de son ordinateur, le serveur supprime ses sessions. Un JWT déjà signé peut rester valable jusqu'à son expiration, sauf si l'application tient aussi une liste des jetons annulés. Choisissez cette technique pour un besoin réel, pas parce qu'elle paraît plus moderne.

## Protéger aussi la récupération du compte

Une passkey résiste très bien à une fausse page de connexion. Mais si le support accepte de changer l'adresse e-mail après un simple appel, l'attaquant passera par le support. Le niveau de contrôle doit rester cohérent pour l'oubli, le changement d'appareil et le retrait d'une protection.

![Clé YubiKey 5C NFC sur un trousseau, à côté d’une clé neuve dans son emballage](../../../../assets/securite-applicative-appsec-cle-fido2.webp)

*Une clé de sécurité FIDO2. Sur un faux site, elle ne répond pas : elle vérifie l’adresse à la place de l’utilisateur. Image : Daniel Aleksandersen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:YubiKey_5C_NFC.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

SecureHealth envoie une alerte à l'ancienne et à la nouvelle adresse, attend avant un changement sensible et permet d'annuler l'opération. Le support voit pourquoi la demande est risquée et ne demande jamais un mot de passe. L'équipe teste cette histoire du début à la fin, car une bonne page de connexion peut être ruinée par une mauvaise procédure de secours.

[^nist]: NIST, [SP 800-63B-4, authentification et gestion des moyens de connexion](https://pages.nist.gov/800-63-4/sp800-63b.html), 2025.
[^oauth21]: IETF, [projet OAuth 2.1](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/), version du 11 décembre 2026.

---
