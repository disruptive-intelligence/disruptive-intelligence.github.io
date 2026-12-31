---
title: Chapitre 8 — Les clés d'accès et l'authentification qui résiste
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

L'idée paraît presque trop simple. Au lieu de partager un secret avec le site, on lui prouve qu'on en détient un, sans jamais le montrer.

## 8.1 Comment cela fonctionne

À l'inscription, l'appareil crée une **paire de clés** propre à ce site. La clé publique est envoyée au service, la clé privée reste dans l'appareil, protégée par une puce et par le geste de déverrouillage habituel. À la connexion, le service envoie un défi aléatoire. L'appareil le signe avec la clé privée. Le service vérifie avec la clé publique.

Deux propriétés en découlent. Rien d'utile ne se vole côté serveur, puisqu'une clé publique ne sert qu'à vérifier. Et surtout, le navigateur **inclut l'adresse du site dans ce qui est signé** et ne propose que la clé enregistrée pour cette adresse. Sur une fausse page, même parfaite, la clé ne se présente pas. L'utilisateur n'a rien à vérifier : la protection ne dépend plus de sa vigilance.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant N as Navigateur et appareil
    participant S as Site
    U->>S: Je veux me connecter
    S->>N: Défi aléatoire + identifiant du site
    N->>N: Clé trouvée pour ce site ? Oui
    U->>N: Empreinte ou code
    N->>S: Défi signé, adresse comprise
    S->>S: Vérification avec la clé publique
    S->>U: Session ouverte
```


La norme s'appelle **FIDO2**, avec sa partie web **WebAuthn**. Le nom grand public est **clé d'accès**, ou *passkey*. La FIDO Alliance, qui promeut la technologie, en compte environ sept milliards en usage dans son indice d'octobre 2026. Elle constate aussi que 57 % des organisations reposent encore sur des méthodes hameçonnables pour la connexion quotidienne de leurs salariés.[^fido26] Le grand public a pris de l'avance sur l'entreprise.

## 8.2 Synchronisée ou liée à l'appareil

Une clé d'accès peut être **synchronisée** entre les appareils d'une personne par son gestionnaire, celui d'Apple, de Google, de Microsoft ou d'un éditeur tiers. Perdre son téléphone n'est plus un drame. La contrepartie est que la sécurité dépend désormais du compte qui synchronise : celui qui s'empare de ce compte s'empare des clés.

Elle peut au contraire être **liée au matériel**, dans une clé de sécurité, une carte à puce ou la puce d'un ordinateur, sans possibilité de copie. C'est le niveau le plus élevé, exigé pour le troisième niveau d'assurance du NIST. Le prix est une gestion plus lourde, avec un second exemplaire et une procédure de remplacement.

![Clé de sécurité USB noire posée sur une table](../../../../assets/gestion-des-identites-et-des-acces-iam-cle-securite.webp)

*Une clé de sécurité. La clé privée ne peut pas en sortir, et le disque central se touche pour confirmer une présence humaine. Photo : Jonathan Molina, [CC BY-SA 2.0](https://commons.wikimedia.org/wiki/File:Black_YubiKey_13.jpg).*

Un choix raisonnable consiste à autoriser les clés synchronisées pour la population générale, qui passe ainsi d'un mauvais second facteur à une méthode solide sans effort, et à réserver les clés matérielles aux administrateurs, aux dirigeants, à la comptabilité et à tous ceux qu'un attaquant viserait en priorité. Les plateformes permettent d'exprimer cette règle par groupe.

Les clés deviennent aussi transférables d'un gestionnaire à l'autre grâce à un format d'échange de la FIDO Alliance, déjà adopté sur les téléphones.[^cxf] C'est une bonne nouvelle contre l'enfermement chez un fournisseur, et un point de plus à surveiller, puisqu'un export est aussi une copie.

## 8.3 Windows Hello, cartes et certificats

En entreprise, **Windows Hello** applique le même principe : une clé dans la puce du poste, un code ou un visage pour la débloquer. Le code à six chiffres surprend souvent les auditeurs, qui y voient un mot de passe affaibli. Il n'en est pas un, car il n'est valable que sur cet appareil et ne circule jamais.

Les **cartes à puce** à certificat, plus anciennes, offrent une résistance équivalente et restent courantes dans les administrations et l'industrie. Elles demandent une infrastructure de clés, présentée dans [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md).

![Carte à puce avec contacts dorés](../../../../assets/gestion-des-identites-et-des-acces-iam-carte-puce.webp)

*Une carte à puce. Elle calcule elle-même les signatures, sans jamais livrer sa clé au lecteur. Photo : Monarch, [CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Chipkarte.jpg).*

## 8.4 Le point faible : la solution de repli

Une porte blindée ne sert à rien à côté d'une fenêtre ouverte. Les chercheurs de Proofpoint l'ont montré : leur relais se présente au service comme un navigateur qui ne sait pas utiliser les clés d'accès. Le service, serviable, propose une autre méthode. La victime choisit le code, et l'attaque classique reprend.[^fido-downgrade] La clé n'a pas été contournée, elle a été **évitée**.

La conséquence est pratique. Tant qu'une méthode faible reste acceptée pour un compte, le compte vaut cette méthode. Pour les populations sensibles, la règle d'accès doit **exiger** la méthode résistante, et non simplement la préférer. Et la fiche de sensibilisation gagne une ligne : si votre clé d'accès ne se présente pas là où elle se présente d'habitude, arrêtez-vous.

## 8.5 Ce que la recherche a montré à l'été 2026

Une technologie qui se généralise attire les chercheurs. En août 2026, plusieurs travaux publiés presque en même temps ont examiné ce qu'il reste des clés d'accès **quand le poste lui-même est déjà compromis**.

Michael Grafnetter, de la société SpecterOps, a montré que des réponses signées pouvaient être récupérées sur un poste Windows, y compris dans un journal d'événements, puis rejouées ailleurs. Combinée à une faiblesse de la vérification côté Entra ID, la technique permettait de se faire passer pour un utilisateur à privilèges malgré une politique exigeant une méthode résistante. L'attaquant n'a jamais la clé, il réutilise une réponse que la clé a produite.[^pass-passkey] De son côté, l'équipe Unit 42 a visé les clés **synchronisées** du gestionnaire de mots de passe de Google dans Chrome sous Windows et décrit comment, depuis un poste compromis, atteindre le secret qui protège l'ensemble du trousseau.[^passtakey]

Les éditeurs ont corrigé ou atténué les points signalés, et aucun usage malveillant n'était rapporté au moment des publications. La conclusion n'est pas que les clés d'accès sont cassées. Elles tiennent leur promesse, qui est d'empêcher l'hameçonnage à distance. Elles n'ont jamais promis de protéger un ordinateur déjà aux mains d'un attaquant. Ces travaux confortent deux choix : la clé **liée au matériel** pour les comptes les plus sensibles, et un poste d'administration séparé, puisque c'est l'état du poste qui devient déterminant.

## 8.6 Réussir le déploiement

Les échecs viennent rarement de la cryptographie. Ils viennent des postes partagés dans un atelier, des téléphones personnels que des salariés refusent légitimement d'utiliser, des applications anciennes, et des gens qui n'ont pas compris ce qu'on leur demandait.

Il est donc prudent de commencer par un groupe volontaire et technique, puis par les comptes d'administration, avant d'élargir site par site. On mesure à chaque étape le taux d'enrôlement et le nombre d'appels au support. On donne une clé physique à ceux qui n'ont pas de téléphone professionnel. On prévoit pour les ateliers des badges ou des clés qui se posent sur un lecteur. Et l'on fixe la date à laquelle l'ancienne méthode sera refusée, sans laquelle la transition ne se termine jamais.

> **Fil rouge, épisode 2**
> Inès commence par les 60 administrateurs et les 45 personnes de la finance, avec deux clés physiques chacune. Le règlement est simple : la clé est obligatoire, sans méthode de repli. Le troisième jour, un directeur oublie la sienne à l'hôtel et exige un retour au SMS. La réponse est préparée : un code temporaire d'une heure, remis en vidéo par son assistante et le support ensemble. L'exception n'a pas été créée. Elle l'aurait été pour toujours.

[^fido26]: FIDO Alliance, [*The State of Passkeys 2026*](https://fidoalliance.org/the-state-of-passkeys-2026-global-consumer-and-workforce-report/), mai 2026, et « 7 billion passkeys and counting ». Estimations de l'alliance ; [second document](https://fidoalliance.org/7-billion-passkeys-and-counting-the-next-chapter-of-passwordless-authentication/).
[^cxf]: FIDO Alliance, [*Credential Exchange Format*](https://fidoalliance.org/specs/cx/cxf-v1.0-ps-20250814.html), version 1.0.
[^fido-downgrade]: Proofpoint, [« Don't Phish-let Me Down: FIDO Authentication Downgrade »](https://www.proofpoint.com/us/blog/threat-insight/dont-phish-let-me-down-fido-authentication-downgrade), août 2025.
[^pass-passkey]: Michael Grafnetter, [*Pass-the-Passkey Family of Attacks*](https://specterops.io/wp-content/uploads/sites/3/2026/08/Pass-the-Passkey_A4_v2.pdf), SpecterOps, juillet 2026.
[^passtakey]: [The Hacker News](https://thehackernews.com/2026/08/new-passkey-attacks-can-recover-synced.html), synthèse des travaux de SpecterOps, de Unit 42 et de Dirk-jan Mollema, août 2026.

---
