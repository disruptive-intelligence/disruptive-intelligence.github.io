---
title: Chapitre 9 — Détection cloud, SaaS et identités
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie II — Détection : l''art de voir les menaces'
  - index.md
---

*L'identité est le nouveau périmètre. Avec un compte cloud volé, l'attaquant lit la messagerie et les fichiers sans jamais toucher un poste. Ce chapitre place l'identité au centre de la détection.*

## 9.1 L'identité comme terrain SOC principal

Dans un environnement hybride (annuaire Active Directory interne, Entra ID, Microsoft 365, applications en ligne), l'identité n'est plus un sujet IAM périphérique — c'est devenu le terrain de jeu principal des attaquants et donc du SOC. Un token de session volé donne accès à toutes les ressources cloud de l'utilisateur sans jamais toucher un endpoint. Un mot de passe compromis via un infostealer donne accès au VPN, à M365, et potentiellement à l'AD on-premise. Les règles d'accès conditionnel (MFA, conformité de l'appareil, localisation) jouent le rôle des anciens pare-feu — et leurs exceptions en sont les trous.

Une troisième porte est moins connue : l'**application autorisée**. Quand un utilisateur clique sur « Accepter » pour laisser une application lire ses e-mails, cet accès ne dépend plus de son mot de passe. Il peut le changer dix fois, l'application continue de lire. C'est pour cette raison qu'un compte compromis ne se règle jamais par un simple changement de mot de passe.

## 9.2 Détection Azure AD / Entra ID

Azure AD s'appelle **Entra ID** depuis 2023, et les deux noms circulent encore dans les outils. Plusieurs scénarios méritent une détection.

Le **voyage impossible** est le plus connu : une connexion depuis Paris à 9 h, puis depuis São Paulo à 9 h 30. C'est aussi le plus bruyant, parce qu'un VPN, un réseau mobile ou un proxy cloud produisent le même effet. Il vaut mieux y voir un indice qu'une alerte.

Le **rejeu de jeton** est plus sérieux. L'attaquant attire l'utilisateur sur un faux portail placé entre lui et le vrai (*adversary-in-the-middle*, AitM), récupère le cookie de session une fois la MFA validée, puis le rejoue depuis son propre ordinateur. La MFA apparaît comme satisfaite, et c'est exact : elle l'a été, par la victime. L'indice est ailleurs, dans l'adresse ou l'appareil, qui ne correspondent pas à ceux de la connexion d'origine.

La **modification d'une application** est la persistance cloud par excellence : l'attaquant ajoute un secret à une application qui possède déjà des droits, puis s'en sert comme porte dérobée, même après la réinitialisation du mot de passe de l'utilisateur. Quant à la **modification de l'accès conditionnel**, qui retire la MFA ou ajoute une exclusion, elle doit alerter immédiatement.

Le tableau rassemble ces signaux et les quelques autres à surveiller, avec leur emplacement et leur explication innocente la plus fréquente :

| Signal | Où regarder | Ce que cela peut cacher | Faux positif courant |
|---|---|---|---|
| **Voyage impossible** | Connexions | Compte volé | VPN, réseau mobile, proxy cloud |
| **MFA satisfaite par un jeton, depuis une adresse inconnue** | Connexions non interactives | Session volée par un faux portail (*AitM*), puis rejouée | Changement de réseau |
| **Rafale de demandes MFA refusées** | Connexions | Mot de passe déjà connu | Téléphone changé |
| **Code d'appareil** (*device code*) | Protocole d'authentification | Hameçonnage par code | Salle de réunion, objet connecté |
| **Consentement à une application** | Audit : `Consent to application` | Accès durable aux e-mails | Nouvel outil métier |
| **Secret ajouté à une application** | Audit : gestion des secrets | Porte dérobée | Renouvellement prévu |
| **Accès conditionnel modifié** | Audit : `Update Conditional Access policy` | Protection retirée | Changement planifié |
| **Rôle d'administration attribué** | Audit : `Add member to role` | Prise de contrôle | Arrivée dans l'équipe |

Les quatre derniers sont rares : ils méritent une alerte **systématique**, vérifiée auprès de l'équipe concernée.

## 9.3 Détection M365

**BEC (Business Email Compromise), ou fraude par la messagerie :** création d'une règle de transfert ou de rangement (`New-InboxRule`, `Set-InboxRule`), transfert externe posé sur la boîte (`Set-Mailbox`), accès mailbox depuis une IP suspecte, envoi d'emails inhabituels (demande de virement, changement de RIB). **Exfiltration SharePoint/OneDrive :** téléchargement massif (`FileDownloaded` ou `FileSyncDownloadedFull` en volume anormal dans le journal d'audit), partage externe non autorisé (`SharingSet` avec un domaine externe, `AnonymousLinkCreated`), et synchronisation vers un device non géré. **Hameçonnage par Teams :** messages d'un compte externe ou récemment créé, souvent un faux support informatique (moins surveillé que l'e-mail, c'est fréquemment un angle mort).

L'opération `MailItemsAccessed` complète le tableau : elle indique quels messages ont été consultés, et permet de répondre à la question que la victime posera, « qu'a-t-il lu ? ».

Une règle de messagerie suspecte a souvent un nom minuscule (`.` ou `,`), et déplace les réponses vers un dossier que personne ne lit, comme « Flux RSS ».

## 9.4 Détection AWS

Dans AWS, toute action passe par une API, et presque toutes laissent une trace dans CloudTrail. L'attaquant qui a volé une clé d'accès n'a pas besoin de pirater quoi que ce soit : il appelle les mêmes fonctions que l'administrateur, avec les mêmes droits. On surveille donc moins des outils que des **gestes** : créer un compte, s'accorder des droits, rendre des données publiques, et surtout éteindre les journaux.

| Signal CloudTrail | Pourquoi il compte |
|---|---|
| `ConsoleLogin` sans MFA, ou avec le compte racine | Presque toujours à vérifier |
| `CreateUser`, `CreateAccessKey`, `AttachUserPolicy`, `PutUserPolicy` | Persistance, élévation de droits |
| `PutBucketPolicy`, `PutBucketPublicAccessBlock` | Données rendues publiques |
| `RunInstances` massif, région inhabituelle | Minage de cryptomonnaie |
| `StopLogging`, `DeleteTrail` | **L'attaquant éteint la caméra** : alerte immédiate |
| Beaucoup d'`AccessDenied` | Clé volée en cours d'essai |

La dernière ligne est souvent la première à apparaître. Un attaquant qui trouve une clé ne sait pas ce qu'elle permet ; il essaie tout, et collectionne les refus. Une série d'`AccessDenied` sur des services que cette clé n'utilise jamais est un signal précoce, avant que quoi que ce soit n'ait réussi.

## 9.5 Fil rouge — FALCONWATCH : la dimension identité

> **🛡️ FALCONWATCH — Épisode 4**
>
> La compromission de WKS-PROD-112 n'est pas qu'un problème de poste, c'est un problème d'identité. L'attaquant tient la session de Marc Dubois et s'en sert pour se connecter à d'autres machines par le réseau (4624, type 3).
>
> Plus grave : il demande ensuite les tickets de huit comptes de service, dont `svc-scada`. Si ce mot de passe est cassé, il entre dans la supervision industrielle **sans exploiter la moindre faille**, avec un compte parfaitement valide.
>
> La découverte de cette rafale de 4769 est le moment pivot de l'enquête. Elle transforme un incident « phishing classique » en risque pour la production, et change la liste des personnes à appeler.

---
