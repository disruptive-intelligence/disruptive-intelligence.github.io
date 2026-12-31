---
title: 'Chapitre 22 — Authentification moderne : SSO, OAuth, SAML, OIDC'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie V — Identité et authentification
  - index.md
---

**SSO** (Single Sign-On — s'authentifier une fois, accéder à tout) : avantage UX et sécurité (un seul mot de passe fort + MFA plutôt que 15 mots de passe faibles), risque (si le SSO est compromis, tout est compromis).

**SAML** (Security Assertion Markup Language — protocole de SSO XML, créé pour l'entreprise) : l'IdP (Identity Provider — AD FS, Okta, Azure AD) authentifie l'utilisateur et génère une assertion SAML (un document XML signé contenant l'identité et les attributs). Le SP (Service Provider — l'application) vérifie l'assertion et accorde l'accès. L'attaque **GoldenSAML** (forger des assertions SAML en compromettant la clé de signature de l'IdP → accès à tous les SP sans authentification — utilisé par APT29 dans SolarWinds, cf. cours APT Ch.29).

**OAuth 2.0** (framework d'autorisation — le standard moderne pour les APIs) : l'authorization code flow (le plus sécurisé — redirection vers l'IdP, code d'autorisation, échange contre un token), l'implicit flow (déprécié — le token est directement dans l'URL), le client credentials flow (entre services, pas d'utilisateur). Tokens (access token — durée de vie courte, refresh token — durée de vie longue pour renouveler l'access token). Scopes (permissions granulaires).

**OpenID Connect** (OIDC — couche d'authentification au-dessus d'OAuth 2.0) : ajoute l'ID Token (un JWT qui contient l'identité de l'utilisateur) et le UserInfo endpoint. C'est le standard moderne pour le SSO web.

**JWT** (JSON Web Token — token autoportant signé) : structure header.payload.signature (chaque partie en base64). Le header contient l'algorithme de signature (HS256, RS256). Le payload contient les claims (sub, iss, exp, iat, rôles). La signature garantit l'intégrité. Risques : alg:none (l'attaquant met « none » comme algorithme → la signature n'est pas vérifiée), secret HMAC faible (brute force du secret → forgeage de tokens), pas de vérification côté serveur, et token avec une durée de vie trop longue.

## Trois protocoles, trois phrases

La confusion entre ces noms disparaît quand on écrit ce que chacun affirme. SAML dit : « Voici une attestation signée, cette personne est Alice et elle travaille aux achats. » OAuth dit : « Cette application a le droit de lire l'agenda, pendant une heure. » OpenID Connect ajoute à OAuth : « Et la personne qui vient de se connecter est Alice. »

L'erreur classique est d'utiliser un jeton d'accès OAuth comme preuve d'identité. Ce jeton prouve qu'une permission a été donnée. Il ne dit pas toujours à qui, ni pour quelle application. Une application qui l'accepte comme une carte d'identité peut laisser entrer quelqu'un avec un jeton obtenu ailleurs. L'ID Token existe pour cela, et il doit être vérifié : signature, émetteur, destinataire et date.

## Ce que le SSO centralise, y compris le départ

Le SSO est souvent présenté comme un confort. Son plus grand intérêt apparaît le jour où quelqu'un quitte l'entreprise : on ferme un compte, et trente applications se ferment. Du moins, on l'espère. En réalité, beaucoup d'applications gardent une session ouverte pendant des jours, créent leurs propres jetons ou conservent un ancien mot de passe local.

Il faut donc tester le départ. On désactive un compte de test et l'on regarde, application par application, combien de temps il continue de fonctionner. Le résultat surprend presque toujours. On réduit alors la durée des sessions, on supprime les connexions locales et l'on automatise la fermeture des comptes dans les applications elles-mêmes.

## L'application que l'utilisateur autorise lui-même

Une fenêtre demande : « Cette application souhaite lire vos courriels. Accepter ? » La page est authentique, hébergée par le vrai fournisseur. Si l'application est malveillante, un seul clic lui donne un accès qui survit au changement de mot de passe et ne redemande jamais la double authentification.

La protection la plus simple est d'empêcher les utilisateurs d'accorder seuls des permissions sensibles, avec un circuit de demande rapide pour les besoins réels. On passe aussi en revue les autorisations déjà données. On y trouve souvent des applications essayées une fois, il y a trois ans, qui lisent encore toute la messagerie.

---
