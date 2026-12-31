---
title: Chapitre 24 — MFA, gestion des mots de passe et facteurs d'authentification
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie V — Identité et authentification
  - index.md
---

Les **3 facteurs** : ce que je sais (mot de passe, PIN), ce que j'ai (téléphone/TOTP, clé physique FIDO2/YubiKey, badge), ce que je suis (empreinte, reconnaissance faciale). Le MFA combine au moins 2 facteurs différents. Quels comptes : TOUS les comptes admin (P0), tous les accès distants (VPN, RDP), tous les accès cloud, et idéalement tous les utilisateurs. Quels types : **FIDO2/clés physiques** (résistantes au phishing — le gold standard pour les admins), **push/TOTP** (acceptable pour les utilisateurs standard), SMS (le plus faible — SIM swapping — à éviter).

Les **attaques anti-MFA** : MFA fatigue/prompt bombing (envoyer des dizaines de notifications push jusqu'à ce que l'utilisateur accepte par lassitude), AitM (Adversary-in-the-Middle — proxy qui intercepte le token de session après l'authentification MFA → contourne le MFA car le token est volé post-authentification), SIM swapping (transfert du numéro de téléphone vers une SIM contrôlée par l'attaquant → interception des SMS OTP), et vol de token post-MFA (le MFA protège l'authentification, pas le token de session résultant).

La **politique de mots de passe** : longueur > complexité (le NIST demande depuis 2025 au moins 15 caractères quand le mot de passe est seul, 8 quand il est accompagné d'un second facteur, et interdit d'imposer des caractères spéciaux[^nist]), gestionnaire de mots de passe (un mot de passe unique et fort par service), interdiction de réutilisation (vérification contre les bases de mots de passe compromis — Have I Been Pwned), et pas de changement périodique imposé, mais un changement immédiat en cas de compromission (la rotation forcée pousse les utilisateurs vers des mots de passe prévisibles, du type « Printemps2026! »).

## Ce qui rend une clé de sécurité différente

Avec un code à six chiffres, c'est vous qui décidez où le taper. Une fausse page bien faite vous le demande, le transmet aussitôt au vrai site et récupère la session. Une clé FIDO2 ou une passkey fonctionne autrement : le navigateur lui indique le nom réel du site, et elle ne répond que pour le nom enregistré. L'utilisateur peut être trompé, la clé ne l'est pas.

Cette différence explique pourquoi on parle de méthode « résistante à l'hameçonnage ». Elle ne règle pas tout. Un programme malveillant présent sur le poste peut voler la session une fois ouverte, et une procédure de secours trop souple permet de contourner la clé. Si le support accepte de réinitialiser le second facteur après un appel convaincant, la sécurité du compte est celle de cet appel.

## Réussir le passage à la double authentification

L'ordre compte. On commence par les administrateurs et les accès distants, car le gain est immédiat. On prépare ensuite les cas difficiles avant le lancement : la personne sans téléphone professionnel, celle qui travaille en zone sans réseau, le poste partagé par une équipe de quais, le nouvel arrivant qui n'a pas encore de compte.

Pour chaque personne, prévoyez deux moyens dès le départ. Avec un seul, chaque téléphone perdu devient un appel au support et une occasion de fraude. Annoncez aussi clairement une règle : si une demande arrive sans que vous ayez rien fait, refusez-la et signalez-la. Votre mot de passe est probablement connu de quelqu'un, et ce signalement est l'une des alertes les plus utiles que l'entreprise puisse recevoir.

## Un mot de passe que l'on peut encore retenir

Il restera quelques mots de passe à connaître par cœur : celui de l'ordinateur et celui du gestionnaire. Pour eux, une suite de plusieurs mots sans rapport entre eux est longue et facile à taper. Les autres sont créés et retenus par le gestionnaire, qui offre un avantage peu connu : il ne propose rien sur un faux site, puisque l'adresse ne correspond pas. Ce silence inhabituel est un très bon signal d'alerte.

[^nist]: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), 2025.

---
