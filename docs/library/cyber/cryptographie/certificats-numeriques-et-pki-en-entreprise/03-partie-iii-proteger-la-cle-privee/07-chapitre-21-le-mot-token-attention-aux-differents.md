---
title: 'Chapitre 21 — Le mot « token » : attention aux différents sens'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

En informatique, un « token » (jeton) ne désigne pas toujours un équipement physique. Le contexte change tout :

| Type de token | Ce que c'est |
|---|---|
| Hardware Token | Équipement physique de sécurité |
| USB Token | Token connecté en USB |
| Soft Token | Identifiant ou mécanisme de sécurité logiciel (certificat logiciel, application d'authentification) |
| OTP Token | Générateur de codes temporaires |
| FIDO2 Token | Clé de sécurité utilisant FIDO2/WebAuthn |
| Access Token | Jeton permettant d'accéder à une ressource (OAuth 2.0) |
| Refresh Token | Jeton permettant d'obtenir de nouveaux jetons d'accès sans se réauthentifier |
| ID Token | Jeton contenant des informations relatives à l'authentification (OpenID Connect) |
| JWT | Format standardisé de jeton numérique (JSON signé) |
| Jeton d'accès Windows | Structure du système qui porte l'identité et les groupes d'un processus (*access token*) |
| Ticket Kerberos (TGT, TGS) | Jeton délivré par le contrôleur de domaine après authentification |

![Porte-clés affichant un code à huit chiffres devant un écran de connexion](../../../../assets/certificats-numeriques-et-pki-en-entreprise-token-otp.webp)

*Un token à code unique : il affiche un code à recopier. Il ne contient aucun certificat. Image : Brian Ronald, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CryptoCard_two_factor.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## Exemple : le certificat et le jeton dans Microsoft 365

Lorsque tu te connectes à Microsoft 365, tu peux t'authentifier avec un mot de passe, Windows Hello, une clé FIDO2 ou un certificat, selon les politiques de l'entreprise. Microsoft Entra ID délivre ensuite des **jetons** (ID token, access token, refresh token) qui permettent à tes applications d'accéder aux ressources autorisées, sans te redemander de t'authentifier à chaque fois.

Le certificat est donc un **moyen de s'authentifier** ; l'access token est **délivré à la suite de l'authentification** pour accéder à une ressource.

Les jetons sont signés par Entra ID avec une clé dont le certificat est publié : c'est encore la même mécanique de signature. Un jeton volé (vol de cookie de session, attaque de type *Adversary-in-the-Middle*) permet de se faire passer pour l'utilisateur jusqu'à son expiration, **sans** avoir sa clé privée ni son token physique. C'est pourquoi les protections récentes lient les jetons à l'appareil (*Token Protection*, jetons liés à une clé du TPM).

---
