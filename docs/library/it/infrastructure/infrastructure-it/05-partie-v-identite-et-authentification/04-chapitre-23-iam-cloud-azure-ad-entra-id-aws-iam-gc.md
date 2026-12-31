---
title: 'Chapitre 23 — IAM cloud : Azure AD/Entra ID, AWS IAM, GCP IAM'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie V — Identité et authentification
  - index.md
---

*L'IAM cloud est le terrain de jeu des APT modernes — Volt Typhoon, APT29 compromettent l'identité cloud.*

**Azure AD / Entra ID** : tenants (l'organisation), utilisateurs, groupes, applications enregistrées, rôles (Global Admin — le plus puissant, équivalent Domain Admin en cloud), Conditional Access (politiques d'accès contextuelles — autoriser/bloquer selon l'appareil, la localisation, le risque), et PIM (Privileged Identity Management — activation temporaire des rôles admin, just-in-time access).

**AWS IAM** : users, groups, roles, policies (documents JSON qui définissent les permissions). Le principe du moindre privilège : chaque entité a uniquement les permissions nécessaires. Les erreurs courantes : politique AdministratorAccess sur tous les utilisateurs, access keys (credentials programmatiques) en clair dans le code source, pas de MFA sur le compte root.

**GCP IAM** : service accounts, roles (predefined/custom), bindings (liaison role → identité → ressource).

L'**identité comme nouveau périmètre** : en cloud, il n'y a pas de firewall au sens traditionnel — l'identité EST le contrôle d'accès. Le token est la clé — token theft (vol de token OAuth/SAML), OAuth abuse (application malveillante demandant des scopes excessifs), et MFA bypass (AitM — Adversary-in-the-Middle, intercepte le token post-MFA) sont les vecteurs d'attaque cloud dominants. Le **monitoring identity** est indispensable : Azure AD sign-in logs (connexions, risques détectés), CloudTrail (toutes les actions API AWS), et les anomalies (connexion depuis un pays inhabituel, token utilisé depuis 2 IP simultanément).

## Les identités qui ne sont pas des personnes

On surveille les employés, et l'on oublie les programmes. Une chaîne de déploiement, un script de sauvegarde et une fonction cloud ont chacun une identité et des droits. Elles sont souvent plus nombreuses que les humains, ne prennent pas de vacances, n'ont pas de double authentification, et leur clé reste parfois valable pendant des années.

La meilleure clé est celle qui n'existe pas. Une machine dans le cloud peut recevoir une identité gérée par le fournisseur, avec des accès temporaires renouvelés sans intervention. Une chaîne de déploiement externe peut échanger une preuve signée contre un accès de quelques minutes. Il n'y a alors plus rien de durable à voler. Pour les clés que l'on ne peut pas éviter, on note leur usage, leur responsable et leur date de remplacement.

## Les comptes de secours du cloud

Une règle d'accès trop stricte peut bloquer tous les administrateurs, y compris celui qui vient de l'écrire. On garde donc deux comptes de secours, exclus des règles qui pourraient les bloquer mais protégés par des clés physiques rangées dans deux endroits différents. Toute connexion avec eux envoie une alerte immédiate.

Avant de rendre une règle active, on utilise le mode d'observation, qui montre qui aurait été bloqué. Ce mode évite les lundis matin difficiles. Il révèle aussi les vieux protocoles de messagerie et les scripts qui se connectaient avec un simple mot de passe.

## Quand l'annuaire local et le cloud se tiennent par la main

Dans une organisation hybride, chacun peut devenir la porte de l'autre. Un administrateur du cloud peut agir sur des postes gérés ; un administrateur local peut modifier un compte qui se synchronise vers le cloud. On coupe ce lien pour les rôles les plus puissants : les administrateurs du cloud utilisent des comptes créés uniquement dans le cloud, et les administrateurs du domaine ne sont pas synchronisés. Si l'un des deux mondes tombe, il reste quelqu'un pour reprendre l'autre.

---
