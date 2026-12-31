---
title: Chapitre 22 — Reprendre un annuaire compromis
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie V — Reconstruire l'identité
  - index.md
---

Ici, les contrôleurs fonctionnent encore, ou l'on vient d'en restaurer un, et l'on sait que l'intrus en a été maître. Le but est de garder les données, comptes, groupes et droits, en le privant de toutes ses prises.

## 22.1 Le principe du pivot

L'ANSSI décrit une méthode fondée sur un contrôleur intermédiaire, le **pivot**.[^t0-22] On installe un serveur neuf, durci et isolé. L'annuaire y est recopié une dernière fois. On coupe le lien avec l'ancien monde, on nettoie la copie dans son bocal, puis on la reproduit vers des contrôleurs neufs. Le pivot est ensuite détruit, car il contient les nouveaux secrets.

L'intérêt tient en une phrase : les anciens contrôleurs et les nouveaux ne se rencontrent jamais. Les programmes cachés sur les anciens systèmes n'ont aucun chemin pour passer. Seules les données traversent, et on les examine.

## 22.2 Les étapes

1. Installer le pivot, à jour et durci, sur un réseau isolé.
2. Transférer tous les rôles sur un dernier contrôleur, vérifier que tout y est répliqué, **éteindre l'ensemble du système d'information** sauf lui.
3. Répliquer ce dernier contrôleur vers le pivot.
4. Couper le lien.
5. Analyser le pivot, système et réseau, pour s'assurer qu'il n'a rien reçu d'autre que des données.
6. Nettoyer et durcir l'annuaire sur le pivot.
7. Pendant ce temps, installer les nouveaux contrôleurs, avec les mêmes noms et adresses que les anciens.
8. Répliquer le pivot vers le premier d'entre eux, qui reprend tous les rôles.
9. Rétrograder et détruire le pivot.
10. Promouvoir les autres contrôleurs.
11. Rouvrir les flux et redémarrer.

L'arrêt général de l'étape 2 surprend toujours les métiers. Il a une justification précise. Certaines applications, comme un serveur Exchange, supportent très mal de tourner sans contrôleur de domaine et peuvent devenir irrécupérables. On prévoit un week-end entier.

## 22.3 Ce que l'on nettoie

Un intrus patient laisse des portes discrètes. Elles tiennent rarement dans un compte nommé « pirate ». On cherche des **chemins de contrôle** : un utilisateur ordinaire qui a le droit de modifier un groupe d'administration, une stratégie modifiable par trop de monde, une délégation oubliée.

| Famille | Exemples à examiner |
|---|---|
| **Groupes privilégiés** | Membres directs et indirects, groupes d'opérateurs de sauvegarde, de serveurs et d'impression |
| **Droits sur les objets sensibles** | Domaine, conteneur des administrateurs protégés, unités d'organisation des contrôleurs |
| **Stratégies de groupe** | Droits de modification, scripts, contenu du dossier partagé |
| **Délégations** | Sur les contrôleurs de domaine, sur les comptes de service |
| **Certificats** | Modèles trop ouverts, certificats émis pendant l'intrusion |
| **Relations d'approbation** | Domaines partenaires, filiales |
| **Services qui pilotent les contrôleurs** | Mises à jour, antivirus, sauvegarde, hyperviseur |

Les certificats méritent une insistance particulière. Un certificat obtenu par l'attaquant pour un compte d'administration reste valable après tous les changements de mot de passe, pendant un an ou plus. Mandiant signale cette exploitation des modèles de certificats mal configurés parmi les techniques observées en 2025.[^mt22] Si l'autorité interne a pu être touchée, on révoque les certificats émis pendant la période et on envisage de la reconstruire. Le cours [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) détaille l'opération.

## 22.4 Une seule fois, partout

La limite de sécurité d'Active Directory est la **forêt**, et non le domaine. L'ANSSI insiste sur la conséquence : les actions se mènent en même temps dans tous les domaines. Nettoyer le premier pendant que le deuxième est encore tenu par l'attaquant revient à lui rendre le premier.

Le même raisonnement vaut pour le moment. Une éviction menée par morceaux avertit l'adversaire et lui laisse le temps de changer de cachette. On prépare tout, on coupe tout, on agit d'un bloc.

> **Fil rouge, épisode 10**
>
> L'exercice d'octobre porte sur l'annuaire seul. Une copie est restaurée dans une bulle réseau. En appliquant la liste de contrôle, l'équipe découvre que le compte de service de l'ancien logiciel de pointage peut modifier l'unité d'organisation des serveurs. Personne n'a attaqué quoi que ce soit : le droit a été donné en 2014 par un installateur pressé.
>
> Le chemin est supprimé en production le lendemain. Soline en tire une remarque pour le comité : l'exercice de reprise vient de fermer une porte d'entrée.

[^t0-22]: ANSSI, [*Remediation of Active Directory Tier 0*](https://messervices.cyber.gouv.fr/documents-guides/cyber-attacks-remediation-remadation-of-active-directory-tier-0.pdf), version 1.0, mars 2025, annexe B.
[^mt22]: Mandiant, [*M-Trends 2026*](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).

---
