---
title: Chapitre 15 — Security Misconfiguration et composants vulnérables
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie III — Authentification et API
  - index.md
---

## 15.1 Security Misconfiguration

*Les erreurs de configuration — le terreau le plus fertile des vulnérabilités, parce qu'il ne nécessite aucune compétence d'exploitation sophistiquée.*

Les configurations dangereuses : debug activé en production (stack traces avec variables d'environnement — `DEBUG=True` en Django, `error_reporting(E_ALL)` en PHP), headers par défaut révélant la technologie (`Server: Apache/2.4.41`, `X-Powered-By: Express`), directory listing activé (l'arborescence du serveur est visible), credentials par défaut non changées (admin/admin, root/root — les scanners automatisés les testent systématiquement), CORS permissif (le serveur recopie n'importe quelle origine et autorise les cookies — un site tiers peut alors lire des réponses authentifiées), et permissions cloud trop larges (buckets S3 publics, security groups ouverts sur `0.0.0.0/0`, rôles IAM avec `*:*`).

La défense : checklists de configuration par environnement (dev, staging, production — chaque environnement a sa checklist), infrastructure as code (Terraform, CloudFormation — la configuration est versionnée, revue, et reproductible), et hardening guides (CIS Benchmarks par technologie).

## 15.2 Composants vulnérables

*Les dépendances avec des CVE connues — la majorité du code d'une application est du code tiers.*

Une application Python typique a 50-200 dépendances directes et transitives. Chaque dépendance est du code tiers, maintenu par des tiers, avec ses propres vulnérabilités. Les outils de **SCA** (Software Composition Analysis) scannent les dépendances en continu : pip-audit (Python), npm audit (Node.js), Snyk (multi-langage), Dependabot (GitHub — PR automatiques de mise à jour), Trivy (conteneurs + dépendances). Le workflow : scan → alerte sur CVE → triage (vrai positif ? exploitable dans notre contexte ?) → mise à jour ou mitigation → vérification → clôture. Les exceptions (vulnérabilité acceptée temporairement) doivent être documentées avec justification et date de revue.

La gestion des **headers de sécurité** (CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy — une checklist à vérifier sur chaque déploiement ; les outils comme securityheaders.com fournissent un scan instantané).

## La configuration change même quand le code ne change pas

Pendant une panne, quelqu'un ouvre un accès large « pour dix minutes ». La panne se termine, l'accès reste. Six mois plus tard, le code n'a pas changé, mais le risque est devenu très différent. C'est pourquoi une bonne configuration initiale ne suffit pas : il faut comparer régulièrement ce qui tourne avec ce qui était prévu.

SecureHealth garde sa configuration dans le dépôt et recherche les écarts chaque jour. Une ouverture temporaire possède une date de fin automatique. Si le service en a encore besoin, une personne explique pourquoi et prolonge l'accès. Le réglage d'urgence cesse ainsi de devenir la norme par oubli.

## Trouver les vulnérabilités qui comptent

Le scanner annonce 180 failles. Certaines touchent un outil présent seulement pendant la construction. Une autre permet d'exécuter du code dans la bibliothèque qui lit les fichiers envoyés par les patients. Cette dernière passe devant, surtout si une attaque réelle existe déjà. Le nombre de gravité seul ne raconte pas toute cette histoire.

L'équipe cherche où le composant est utilisé, s'il est accessible et quelle donnée il touche. Si elle attend la correction, elle peut désactiver la fonction ou limiter son accès. Elle vérifie ensuite la version réellement en ligne. Fermer le ticket parce que le code a été modifié ne prouve pas que la nouvelle version tourne partout.

---
