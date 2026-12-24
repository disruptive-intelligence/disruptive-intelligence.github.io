---
title: Chapitre 37 — Windows Hello for Business
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VI — AUTHENTIFICATION moderne et SIGNATURE électronique
  - index.md
---

Windows Hello for Business permet de s'authentifier avec un **PIN**, une **empreinte digitale** ou une **reconnaissance faciale**, en s'appuyant sur une paire de clés cryptographiques protégée de préférence par le TPM.

```mermaid
flowchart LR
    V["Visage"] --> T
    E["Empreinte"] --> T
    P["Code PIN"] --> T
    T["Clé privée dans le TPM<br/>usage autorisé localement"] --> A["Authentification<br/>AD ou Entra ID"]
```


Le geste biométrique ou le PIN ne quittent jamais le poste : ils servent seulement à **déverrouiller l'usage** de la clé privée dans le TPM. C'est ensuite la clé qui prouve l'identité au serveur, par le mécanisme de défi-réponse vu au chapitre 8.

## Le PIN Windows Hello n'est pas un mot de passe

| | Mot de passe AD | PIN Windows Hello |
|---|---|---|
| Lié à | Au compte | À **un** appareil |
| Utilisable depuis | N'importe quel ordinateur | Seulement le poste où il a été configuré |
| Circule sur le réseau (sous une forme dérivée) | Oui | Non : il reste local |
| Volé par hameçonnage | Réutilisable par l'attaquant | Inutile sans le poste |
| Force brute | Possible hors ligne sur un condensat volé | Bloquée par l'anti-martèlement du TPM |

Un PIN de 6 chiffres sur un poste avec TPM est donc plus sûr qu'un mot de passe complexe : sa sécurité ne repose pas sur sa longueur, mais sur le fait qu'il ne sert à rien sans le matériel.

## Les modèles de confiance

| Modèle | Principe | PKI nécessaire |
|---|---|---|
| Key Trust | Le contrôleur de domaine fait confiance à la **clé publique** de l'utilisateur, enregistrée dans AD (attribut `msDS-KeyCredentialLink`) | Certificats sur les contrôleurs de domaine seulement |
| Certificate Trust | Un **certificat utilisateur** est délivré pour la clé Windows Hello | PKI complète (AD FS en hybride) |
| Cloud Kerberos Trust | Entra ID délivre un ticket Kerberos partiel ; l'accès aux ressources AD se fait sans certificat utilisateur | **Aucune** ; modèle recommandé par Microsoft en hybride, sauf besoin de certificats utilisateur |

Windows Hello for Business n'implique donc pas systématiquement un certificat utilisateur X.509 : cela dépend de l'architecture choisie.

Le choix tient en une question : **quelque chose exige-t-il un certificat utilisateur ?** Le Bureau à distance, un VPN ou une application ancienne peuvent en avoir besoin. Dans ce cas, on peut garder *Cloud Kerberos Trust* et délivrer un certificat à part, plutôt que de déployer AD FS pour *Certificate Trust*.[^whfb]

Remarque de sécurité : l'attribut `msDS-KeyCredentialLink` est sensible. Un compte capable de l'écrire sur un autre compte peut y ajouter sa propre clé et s'authentifier à sa place (*Shadow Credentials*). Les droits d'écriture sur cet attribut doivent être restreints, et ses modifications surveillées (événement 5136 de modification d'objet AD, si l'audit est configuré).

[^whfb]: Microsoft Learn, [Déployer Windows Hello for Business](https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/deploy/).
