---
title: 'Chapitre 13 — OAuth : déléguer sans donner son mot de passe'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

OAuth 2.0 est souvent confondu avec la connexion unique. Il répond à une autre question. OpenID Connect dit **qui est** l'utilisateur. OAuth permet à une application **d'agir** à sa place, dans un périmètre limité, sans connaître son mot de passe.

## 13.1 La procuration

Un outil de prise de rendez-vous demande à consulter votre agenda. Vous voyez une page : « Cette application souhaite lire votre calendrier. » Vous acceptez. L'outil reçoit un jeton limité à cet usage. C'est une procuration, avec un mandataire, un périmètre et, en principe, une durée.

L'image éclaire les risques. Une procuration **survit au changement de serrure** : modifier son mot de passe n'annule pas les autorisations données. Elle peut être **trop large** : « lire, modifier et supprimer tous vos fichiers » pour un simple convertisseur de documents. Et elle s'**oublie**.

## 13.2 L'hameçonnage par consentement

L'attaquant n'a plus besoin de mot de passe. Il crée une application au nom rassurant, envoie un lien, et la page de consentement qui s'affiche est **authentique**, hébergée par Microsoft ou Google. Si la victime accepte, l'attaquant lit la messagerie aussi longtemps qu'il le souhaite. Ni le second facteur ni la clé d'accès n'y changent quoi que ce soit, puisque la personne s'est réellement connectée.

La variante téléphonique a fait des ravages en 2025. Des interlocuteurs se présentant comme l'informatique ont convaincu des utilisateurs de Salesforce d'autoriser une copie malveillante d'un outil d'export connu. Google lui-même a reconnu qu'une de ses instances avait été touchée.[^csa-oauth]

La réponse se règle dans la console en quelques minutes. Les utilisateurs ne peuvent plus consentir seuls, ou seulement pour des applications d'éditeurs vérifiés demandant des droits anodins. Les autres demandes partent vers un administrateur, qui les examine. Il faut simplement que cet administrateur existe et réponde en deux jours, faute de quoi les métiers contourneront.

## 13.3 Quand le mandataire se fait voler

La suite est plus inquiétante encore, car elle ne demande aucune erreur de votre part. En août 2025, des attaquants ont volé chez la société Salesloft les jetons OAuth de son outil de conversation Drift, puis s'en sont servis pour interroger les bases Salesforce de **plus de 700 organisations clientes**. Ils y cherchaient surtout d'autres secrets, clés d'accès et mots de passe collés par des employés dans des tickets.[^drift] En novembre, le même scénario s'est répété avec les applications de Gainsight. En juin 2026, il a touché Klue, un éditeur de veille concurrentielle, par un **identifiant de test dormant depuis quatre ans**, et 195 de ses clients avec lui.[^csa-oauth]

Dans les trois cas, aucune alarme ne s'est déclenchée au moment de la connexion, parce qu'il n'y avait pas eu de connexion. Des applications autorisées faisaient ce qu'elles avaient le droit de faire, simplement pour quelqu'un d'autre. Le salarié parti depuis longtemps avait laissé derrière lui une procuration sans titulaire.

Se protéger demande de traiter chaque connecteur comme un prestataire. On tient la **liste** des applications autorisées et de leur périmètre, avec un propriétaire. On **réduit** ce périmètre à l'usage réel. On restreint, quand la plateforme le permet, les **adresses** depuis lesquelles le jeton est accepté. On **surveille les volumes** exportés, puisque l'identité ne révélera rien. On sait comment **révoquer** en cinq minutes, un samedi. Et l'on cesse d'écrire des secrets dans les tickets.

## 13.4 Ce que recommandent les textes

L'IETF a rassemblé vingt ans d'expérience dans un document de bonnes pratiques, le **RFC 9700**, publié en 2025.[^rfc9700] Il abandonne les anciens parcours qui exposaient les jetons au navigateur ou demandaient le mot de passe de l'utilisateur, généralise PKCE, exige une comparaison exacte des adresses de retour et encourage les jetons liés à leur détenteur. Le mécanisme **DPoP** répond à ce dernier point : l'application signe chaque requête avec une clé qui ne quitte pas l'appareil, si bien que le jeton volé seul ne sert plus à rien.[^dpop] **OAuth 2.1**, qui doit fondre ces règles dans la norme elle-même, était toujours un brouillon en décembre 2026.[^oauth21]

[^csa-oauth]: [Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-shinyhunters-oauth-saas-abuse-20260716-csa/), note de recherche sur ShinyHunters et les jetons OAuth, 16 juillet 2026.
[^drift]: Google Threat Intelligence Group, [« Widespread data theft targets Salesforce instances via Salesloft Drift »](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift), août 2025.
[^rfc9700]: IETF, RFC 9700, [*Best Current Practice for OAuth 2.0 Security*](https://www.rfc-editor.org/rfc/rfc9700.html), 2025.
[^dpop]: IETF, RFC 9449, [*OAuth 2.0 Demonstrating Proof of Possession (DPoP)*](https://www.rfc-editor.org/rfc/rfc9449.html).
[^oauth21]: IETF, [*The OAuth 2.1 Authorization Framework*](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/), document de travail.

---
