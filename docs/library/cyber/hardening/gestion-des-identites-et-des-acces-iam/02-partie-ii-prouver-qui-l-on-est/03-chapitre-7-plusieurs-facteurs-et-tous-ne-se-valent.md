---
title: Chapitre 7 — Plusieurs facteurs, et tous ne se valent pas
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

Demander deux preuves de nature différente est la mesure de sécurité au meilleur rapport entre l'effort et le résultat. Elle a été si efficace que les attaquants ont dû se réinventer, ce qui oblige à regarder aujourd'hui **quel** second facteur l'on utilise.

## 7.1 Ce qu'est un facteur

On distingue ce que l'on **sait**, ce que l'on **possède** et ce que l'on **est**. Deux mots de passe ne font qu'un facteur, puisqu'ils sont de même nature. Un code envoyé par courriel n'en est pas vraiment un second quand la boîte de réception se consulte avec le même mot de passe, et la CNIL rappelle qu'une vérification en deux étapes de ce type n'est pas une authentification multifacteur.

La biométrie appelle une précision. Sur un téléphone ou un ordinateur récent, l'empreinte ne part pas sur le réseau : elle déverrouille localement une clé conservée dans une puce. C'est la clé qui authentifie. Le doigt remplace le code de déverrouillage, avec l'avantage de la commodité et l'inconvénient de ne pas pouvoir être changé.

![Lecteur de carte bancaire avec clavier et écran](../../../../assets/gestion-des-identites-et-des-acces-iam-lecteur-carte.webp)

*Un lecteur bancaire réunit deux facteurs : la carte que l'on possède et le code que l'on connaît. Le code affiché peut cependant être dicté à un escroc. Photo : Ashley Pomeroy, [CC BY 3.0](https://commons.wikimedia.org/wiki/File:Barclays_Pinsentry_5920.jpg).*

## 7.2 L'échelle de résistance

```mermaid
flowchart TB
    A["Mot de passe seul<br/>devinable, réutilisé, hameçonnable"] --> B["SMS ou appel vocal<br/>détournement de ligne, relais"]
    B --> C["Code à usage unique<br/>relayable en temps réel"]
    C --> D["Notification avec nombre à saisir<br/>mieux, encore relayable"]
    D --> E["Clé d'accès synchronisée<br/>résiste à l'hameçonnage"]
    E --> F["Clé liée au matériel, carte à puce<br/>résiste aussi à la copie"]
```


Le **SMS** occupe le bas de l'échelle. Un escroc peut convaincre un opérateur de transférer la ligne, et le code se dicte volontiers au téléphone. Il vaut mieux que rien, et c'est tout ce que l'on peut en dire. Microsoft a annoncé qu'il cesserait au 1er février 2027 de fournir lui-même les SMS et les appels vocaux dans Entra ID ; ceux qui y tiennent devront passer par un opérateur partenaire, à leurs frais.[^entra-passkey] Une entreprise qui dépend encore de ce canal a là une échéance concrète.

Le **code à usage unique** d'une application, renouvelé toutes les trente secondes, supprime le risque lié à l'opérateur. Il reste relayable : la victime le tape sur la fausse page, qui le transmet aussitôt à la vraie.

La **notification** à approuver a créé son propre problème. Des attaquants en possession du mot de passe envoyaient des dizaines de demandes au milieu de la nuit, jusqu'à ce que la victime appuie sur « oui » pour dormir. Demander de recopier un nombre affiché à l'écran a réduit cette *fatigue*, sans rien changer au relais. Dans l'enquête du SANS, elle représente encore 26 % des attaques d'identité rapportées.[^sans-itdr-2]

## 7.3 L'attaquant du milieu

Il faut comprendre cette attaque, parce qu'elle justifie tout le chapitre suivant. La victime reçoit un lien vers une page qui n'imite pas la vraie : elle la **relaie**. Ce que l'utilisateur tape part vers le véritable service, et ce que le service répond revient à l'utilisateur. Le mot de passe est bon, le code aussi, la connexion réussit. Au passage, le relais a copié le jeton de session. L'utilisateur consulte ses courriels sans rien remarquer. L'attaquant aussi.

Ces relais se louent, avec une interface d'administration et un service client. Le second facteur n'a pas été cassé, il a été **transporté**. Ce qui manque aux méthodes classiques, c'est un lien entre la preuve et l'adresse du site à qui elle est destinée.

> **À retenir**
> Demander « avons-nous l'authentification à plusieurs facteurs ? » n'est plus suffisant. La bonne question est : « quel pourcentage de nos connexions utilise une méthode qui résiste à l'hameçonnage, et reste-t-il un chemin pour s'en passer ? »

[^entra-passkey]: [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/07/13/microsoft-entra-id-security-updates-passkeys-are-the-default-authentication-method-in-entra-id/), blog de sécurité, 13 juillet 2026.
[^sans-itdr-2]: SANS Institute, [*2026 State of Identity Threat Detection and Response*](https://www.sans.org/research/identity-threat-detection-response-report), mars 2026. Enquête déclarative, répondants surtout américains.

---
