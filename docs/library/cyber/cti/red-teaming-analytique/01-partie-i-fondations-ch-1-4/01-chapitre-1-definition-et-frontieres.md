---
title: Chapitre 1 — Définition et frontières
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie I — Fondations (ch.1-4)
  - index.md
---

## Synopsis

Définition opérationnelle : le red teaming analytique est la discipline structurée qui consiste à adopter la perspective de l'adversaire — ou du réel hostile — pour tester les hypothèses, les plans, les stratégies et les processus décisionnels d'une organisation. **Il ne touche pas aux systèmes, il touche aux raisonnements.**

Les trois fonctions : (1) challenge des hypothèses implicites, (2) anticipation des futurs possibles, (3) préparation des réponses dans un environnement où l'échec est sans conséquence.

**Le tableau comparatif des frontières** — section centrale du chapitre, qui ancre l'identité du cours :

| Discipline | Ce qu'elle teste | Ce qu'elle mobilise | Ce qu'elle livre | Ce qu'elle n'est PAS |
|-----------|------------------|---------------------|------------------|---------------------|
| **Red teaming analytique** | Hypothèses, raisonnements, décisions | Pensée structurée, TAS, profilage | Analyses, contre-arguments, angles morts identifiés | Un pentest, un exercice cosmétique, une revue de conformité |
| **Red teaming technique (pentest, adversary simulation)** | Défenses techniques | Outils offensifs, exploitation | Vulnérabilités techniques, chemins d'intrusion | Un test de décision, un test de gouvernance |
| **Wargame cyber** | Coordination et décisions sous pression adversaire | Blue/Red/White Team, tours, injects, adaptation | Rapport de simulation avec constats décisionnels | Un audit statique, un plan validé sur papier |
| **Tabletop exercise (TTX)** | Procédures, coordination, connaissance des playbooks | Discussion structurée, scénario scripté | Identification de gaps procéduraux et organisationnels | Une simulation à haute fidélité, un test technique |
| **Exercice de crise NIS 2 / DORA / TLPT** | Conformité à une obligation réglementaire | Cadre normatif, livrables exigés | Preuve d'exécution pour le régulateur | Une évaluation honnête de la posture réelle |
| **Audit / challenge stratégique** | Conformité à un référentiel ou une stratégie | Checklist, entretiens, revue documentaire | Rapport d'audit, écarts | Une mise à l'épreuve dynamique |
| **Gestion de crise / cellule de crise** | Réponse à un événement réel | Organisation dédiée, procédures activées | Décisions réelles, résolution de l'incident | Un exercice, un apprentissage structuré |

**Le point central** : le red teaming analytique peut emprunter au wargame, au tabletop, et au stress-test — mais il les soumet tous à une même exigence : **servir l'amélioration de la décision, pas la démonstration de la préparation**.

Pourquoi les organisations échouent sans cette discipline : biais de confirmation institutionnel, groupthink, illusion de préparation, surprise stratégique.

## Une même question, posée à quatre métiers

Prenons une phrase tirée d'un plan réel : « En cas d'attaque, les sauvegardes permettent de reprendre l'activité en 48 heures. » L'auditeur demande si le document existe, s'il est signé et s'il a été relu cette année. Le testeur d'intrusion cherche à atteindre le serveur de sauvegarde. L'équipe de crise attend le jour où il faudra s'en servir. Le red teamer analytique, lui, regarde la phrase et demande : « Qu'est-ce qui doit être vrai pour qu'elle soit vraie ? »

La réponse tient en une liste. Les sauvegardes n'ont pas été chiffrées avec le reste. Quelqu'un sait les restaurer. L'annuaire, nécessaire pour ouvrir une session, fonctionne encore. La bande passante suffit. La personne compétente n'est pas en vacances. Aucun de ces points ne figure dans le plan, et pourtant le plan repose entièrement sur eux. Le travail consiste à les faire apparaître, puis à désigner celui dont la solidité n'a jamais été vérifiée.

Cet exemple montre pourquoi la discipline ne touche pas aux systèmes. Elle s'intéresse à l'étape précédente, celle où l'on a cru quelque chose. Une vulnérabilité technique se corrige par une mise à jour. Une croyance fausse, elle, survit à toutes les mises à jour, parce que personne ne sait qu'elle existe.

## Ce que l'on obtient réellement

Il ne faut pas attendre du red teaming analytique une prédiction. Il ne dira pas quel groupe vous attaquera ni à quelle date. Son produit est plus modeste et plus utile : une liste courte d'hypothèses fragiles, accompagnées de leurs conséquences et d'un moyen de les vérifier. Une bonne séance change une décision, une dépense ou une priorité. Si tout le monde repart avec exactement les mêmes projets, même contents, elle n'a servi à rien.

Il existe aussi une limite de principe. Le red teamer raisonne à partir de ce que l'organisation lui dit et de ce qu'il sait du monde. Il peut se tromper, et ses contradictions ne deviennent pas vraies parce qu'elles dérangent. L'inconfort est un indice que l'on a touché une question importante, pas une preuve que l'on a trouvé la bonne réponse. Garder cette nuance évite de remplacer une certitude officielle par une certitude contraire.

## Choisir entre les disciplines voisines

Le tableau précédent sépare nettement les disciplines. Dans la vie courante, la demande arrive rarement avec la bonne étiquette. Un directeur dit : « Je voudrais un exercice red team. » Il faut lui demander ce qu'il souhaite apprendre. S'il veut savoir si l'on peut entrer, il a besoin d'un test technique. S'il veut savoir si ses équipes connaissent leur procédure, un exercice sur table suffit. S'il doute d'une décision déjà prise, ou s'il soupçonne que personne n'ose la contester, il est au bon endroit.

> **À faire cette semaine.** Choisissez une seule phrase d'un plan de votre organisation, de préférence une phrase que tout le monde répète. Écrivez cinq conditions nécessaires pour qu'elle soit vraie. À côté de chacune, notez la date de la dernière vérification. Les cases vides forment votre premier programme de travail.

> **🪞 MIRRORGATE — Épisode 1 :** Diane lit les documents existants : stratégie cyber (75 slides, 2 ans, jamais révisée), plan IR (120 pages, conforme ISO 27035 sur le papier, jamais testé), rapport RETEX (14 recommandations, 3 implémentées). Diagnostic : Hélio Group a des plans. Ce qu'il n'a pas, c'est la moindre idée de si ces plans fonctionnent.

---
