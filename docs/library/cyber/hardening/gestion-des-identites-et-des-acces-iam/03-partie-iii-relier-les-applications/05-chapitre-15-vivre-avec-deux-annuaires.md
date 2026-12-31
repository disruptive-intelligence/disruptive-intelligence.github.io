---
title: Chapitre 15 — Vivre avec deux annuaires
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

La grande majorité des entreprises possèdent un annuaire Active Directory dans leurs murs et un annuaire dans le cloud, reliés par une synchronisation. Cette situation, présentée comme transitoire, dure souvent dix ans. Elle comporte des pièges qui lui sont propres.

## 15.1 Trois façons de relier

Avec la **synchronisation des empreintes**, le cloud reçoit une empreinte dérivée du mot de passe et authentifie lui-même. C'est la solution la plus simple et la plus résistante aux pannes, puisque le cloud continue de fonctionner quand le site est coupé.

Avec l'**authentification directe**, le cloud transmet chaque vérification à un agent installé dans l'entreprise. Rien ne quitte les murs, mais une panne locale arrête tout.

Avec la **fédération**, un serveur interne, longtemps AD FS, authentifie et signe les attestations. C'est le schéma le plus souple, le plus lourd, et le plus dangereux si sa clé de signature est volée. Microsoft encourage à en sortir, et il existe peu de bonnes raisons d'en construire un aujourd'hui.

## 15.2 Le pont se traverse dans les deux sens

Le risque central se résume ainsi : **si un compte de l'annuaire local possède des droits élevés dans le cloud, celui qui contrôle l'annuaire local contrôle le cloud**, et réciproquement.

Microsoft a raconté en août 2025 une attaque du groupe Storm-0501 qui suit exactement ce chemin. Les attaquants, déjà maîtres de l'annuaire interne, ont trouvé un compte synchronisé, administrateur général du cloud, sans second facteur enregistré. Ils ont changé son mot de passe localement. La synchronisation l'a fidèlement recopié. À la première connexion, le cloud leur a proposé d'enregistrer une méthode d'authentification, et ils ont enregistré la leur. Ils ont ensuite détruit les sauvegardes et demandé une rançon, sans avoir déployé de rançongiciel classique.[^storm0501-2]

Trois mesures ferment ce passage. Les administrateurs du cloud utilisent des comptes **créés dans le cloud**, jamais synchronisés. Le serveur de synchronisation est traité comme un contrôleur de domaine, avec les mêmes restrictions, car il peut écrire dans les deux mondes. Et tout compte à privilèges a une méthode d'authentification enregistrée **avant** de recevoir son rôle.

## 15.3 Préparer la suite

L'objectif raisonnable n'est pas de supprimer Active Directory à une date fixe, mais de cesser de l'étendre. Les nouveaux postes rejoignent directement l'annuaire du cloud. Les nouvelles applications parlent SAML ou OpenID Connect. Les groupes qui régissent des applications en ligne sont créés dans le cloud. L'annuaire interne se réduit peu à peu à ce qui en dépend vraiment : quelques serveurs, des machines d'atelier, un logiciel ancien. Une surface plus petite se défend mieux.

[^storm0501-2]: Microsoft, [« Storm-0501's evolving techniques lead to cloud-based ransomware »](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/), 27 août 2025.

---
