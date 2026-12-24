---
title: Chapitre 39 — Authentification et autorisation
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VI — AUTHENTIFICATION moderne et SIGNATURE électronique
  - index.md
---

Il ne faut pas confondre ces deux concepts :

- **Authentification** : qui es-tu ?
- **Autorisation** : qu'as-tu le droit de faire ?

Un certificat peut prouver que tu es Jean Dupont, mais ce sont ensuite les **groupes Active Directory**, les **rôles applicatifs** ou les **politiques d'accès** (accès conditionnel Entra ID) qui déterminent les ressources auxquelles tu as accès. Le principe de [Moindre privilège](../../../notions/moindre-privilege.md) s'applique à l'autorisation, quel que soit le moyen d'authentification.

Les moyens d'authentification se classent selon leur résistance à l'hameçonnage :

| Moyen | Résiste à l'hameçonnage | Remarque |
|---|---|---|
| Mot de passe seul | Non | Réutilisable par l'attaquant |
| Mot de passe + code SMS ou TOTP | Non | Le code peut être relayé en temps réel |
| Mot de passe + notification push | Non | La saisie d'un numéro arrête les validations machinales (« fatigue MFA »), pas un faux site qui relaie la connexion en direct |
| Certificat sur carte à puce ou token (CBA, PIV) | Oui | La clé privée ne quitte pas la carte |
| Windows Hello for Business | Oui | Clé liée au poste |
| Clé FIDO2 / passkey | Oui | Clé liée au nom de domaine du site |

« Résiste à l'hameçonnage » ne veut pas dire « invulnérable ». Restent possibles : le vol du **jeton** après la connexion, la demande d'un second moyen plus faible (« problème avec votre clé ? recevez un code »), et l'appel au support pour enrôler une nouvelle clé. La chaîne vaut son moyen de secours le plus faible.
