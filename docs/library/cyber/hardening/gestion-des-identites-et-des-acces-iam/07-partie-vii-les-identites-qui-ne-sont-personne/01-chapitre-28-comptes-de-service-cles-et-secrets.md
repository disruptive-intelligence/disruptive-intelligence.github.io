---
title: Chapitre 28 — Comptes de service, clés et secrets
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VII — Les identités qui ne sont personne
  - index.md
---

Un programme qui lit une base de données doit prouver qui il est. On lui crée un compte et on lui confie un secret. Ce geste banal, répété pendant vingt ans par des centaines de personnes, produit la population la plus nombreuse et la moins connue du système d'information.

## 28.1 Pourquoi elles échappent à tout

Les identités **non humaines** cumulent les défauts. Elles n'ont pas de responsable hiérarchique ni de date de départ. Elles ne peuvent pas répondre à une demande de second facteur. Elles ont reçu des droits larges « pour que ça marche ». Leur mot de passe ne change jamais, parce que personne ne sait ce qui s'arrêterait. Et personne n'ose les supprimer, pour la même raison.

La fondation OWASP a publié en 2025 une liste des dix principaux risques qui leur sont propres. Le départ mal géré vient en tête, suivi par la fuite de secrets, les intégrations tierces vulnérables, l'authentification non sûre et l'excès de privilèges.[^owasp-nhi] On y reconnaît les problèmes des comptes humains, en plus grave, puisqu'aucun processus de ressources humaines ne vient les corriger.

## 28.2 Des secrets qui se promènent

La société GitGuardian compte chaque année les secrets publiés par erreur sur GitHub. Elle en a trouvé près de 29 millions de nouveaux dans le code public en 2025, soit 34 % de plus que l'année précédente. Son constat le plus gênant est ailleurs : **64 % des secrets repérés en 2022 fonctionnaient encore** quand elle les a testés de nouveau début 2026.[^gitguardian] Les entreprises sont prévenues, et ne changent rien, souvent parce qu'elles ne savent pas à quoi sert la clé.

Le code public n'est que la partie visible. Les secrets se trouvent aussi dans les dépôts internes, les tickets, les messages, les pages de documentation, les images de conteneurs, les sauvegardes et les fichiers de configuration d'assistants d'IA.

## 28.3 Remettre de l'ordre

On commence par **inventorier**, en croisant l'annuaire, le coffre, les consoles du cloud et un outil de détection de secrets dans les dépôts. Chaque identité reçoit quatre informations : un propriétaire, une finalité, la ressource atteinte, une date de revue. Ce qui n'a pas de propriétaire est mis en sommeil par petits lots, selon la méthode d'Inès au chapitre 3.

On cherche ensuite à **supprimer le secret** plutôt qu'à mieux le garder. Dans Windows, un **compte de service géré** voit son mot de passe de 120 caractères renouvelé automatiquement par l'annuaire, sans qu'aucun humain ne le connaisse. Dans le cloud, une **identité managée** ou un rôle attaché à la machine joue le même rôle. Ces mécanismes sont inclus dans les plateformes et restent étonnamment peu utilisés.

Quand un secret est inévitable, il vit dans un **coffre** auquel l'application s'adresse au démarrage, et il a une durée de vie. Le renouvellement doit avoir été répété quand tout allait bien. Une technique simple consiste à accepter **deux secrets valables à la fois** : on crée le nouveau, on bascule les consommateurs, on vérifie que l'ancien ne sert plus, puis on le supprime.

On **restreint** enfin l'usage : pas de connexion interactive, une liste de machines d'origine, aucun droit d'administration du domaine. Un compte de service qui ne sert que depuis une adresse, à heures fixes, est aussi très facile à surveiller. La moindre déviation est un signal.

## 28.4 Quand un secret fuit

Effacer le fichier ne sert à rien : l'historique le garde, et des robots l'ont lu dans la minute. La seule réponse est de **révoquer**, puis de chercher dans les journaux ce qui a été fait avec. L'ordre compte. On révoque d'abord, on enquête ensuite, sauf décision contraire et explicite des enquêteurs.

## 28.5 Le casse-tête des comptes de service anciens

Reste le cas que toutes les équipes redoutent : `svc_prod`, créé en 2011, administrateur du domaine, mot de passe inconnu, utilisé par on ne sait combien de machines. Le changer pourrait arrêter la production. Ne pas le changer laisse une porte ouverte à quiconque l'a croisé en quinze ans.

On procède par observation. Les journaux des contrôleurs de domaine montrent **d'où** le compte s'authentifie. Trente à soixante jours suffisent en général pour dresser la liste des machines, en gardant en tête les tâches annuelles. Pour chacune, on identifie le service, puis on crée une identité **distincte et limitée** qui remplace l'ancienne sur cette seule machine. Le compte historique perd ses usages un à un. Quand il ne lui en reste plus, on lui retire ses droits, on le désactive, et l'on attend un cycle comptable complet avant de le supprimer.

Cette méthode prend des mois et ne provoque pas de panne. Elle a une vertu supplémentaire : chaque étape réduit réellement le risque, même si le chantier s'arrête en chemin.

[^owasp-nhi]: OWASP, [*Non-Human Identities Top 10*](https://owasp.org/www-project-non-human-identities-top-10/2025/), 2025.
[^gitguardian]: GitGuardian, [*The State of Secrets Sprawl 2026*](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/), 17 mars 2026. Mesures de l'éditeur.

---
