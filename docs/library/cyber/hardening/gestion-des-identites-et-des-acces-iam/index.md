---
title: Gestion des identités et des accès (IAM)
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
format: cours
revue: '2026-12-31'
---

*Qui peut faire quoi, et comment on le sait*

**Cours complet — 42 chapitres • 10 parties • 8 annexes**

*Authentification • Fédération • Droits • Cycle de vie • Privilèges • Machines et agents • Détection*

---

## Avant-propos

Presque toutes les intrusions passent, à un moment ou à un autre, par un compte valide. L'attaquant ne casse plus la porte, il présente un badge. Il l'a volé, acheté, obtenu en téléphonant au support, ou trouvé dans un fichier de configuration. Une fois à l'intérieur, il ressemble à un salarié qui travaille.

La gestion des identités et des accès, que l'on abrège en **IAM** pour *Identity and Access Management*, regroupe tout ce qui permet de répondre à une question simple : **qui peut faire quoi, sur quoi, dans quelles conditions, et comment le sait-on ?** Derrière cette phrase se cachent un annuaire vieux de quinze ans, des milliers de comptes dont personne ne connaît le propriétaire, des dizaines d'applications avec leurs propres mots de passe, des prestataires partis depuis longtemps, et désormais des agents d'IA qui agissent au nom de salariés.

Ce cours prend le sujet en entier. Il commence par le vocabulaire et finit par la conduite d'un programme sur deux ans. Il s'adresse à la personne qui débute, à condition de lire dans l'ordre, comme à celle qui administre déjà un annuaire et veut comprendre la gouvernance, ou à celle qui pilote la sécurité et doit arbitrer entre dix projets.

Trois partis pris le guident. Le premier est de **raconter les mécanismes** avant de citer les produits, parce que les produits changent de nom tous les deux ans et que les mécanismes durent. Le deuxième est de partir des **attaques réelles** pour justifier chaque mesure. Le dernier est de traiter les comptes de machines avec le même sérieux que ceux des humains, puisqu'ils sont plus nombreux et moins bien gardés.

Le contenu est à jour de décembre 2026. Les faits susceptibles de vieillir, comme les dates de retrait d'une technologie, sont signalés avec leur source. Deux cours de la Bibliothèque le complètent directement : [Active Directory](../../../it/active-directory/active-directory/index.md) pour l'annuaire de Microsoft dans le détail, et [Certificats numériques et PKI en entreprise](../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) pour tout ce qui touche aux clés et aux certificats. La fiche [Identités et contrôle d'accès](../identites-et-controle-d-acces.md) en donne le résumé.

---

## Fil rouge : Opération SÉSAME

Valmorel est un fabricant de pompes industrielles. Le groupe emploie 3 800 personnes sur cinq sites, dont deux à l'étranger, et fait travailler en permanence 600 prestataires et intérimaires. Son informatique a grandi par rachats successifs. On y trouve trois domaines Active Directory reliés entre eux, un environnement Microsoft 365, une cinquantaine de services en ligne souscrits par les métiers, et un progiciel de gestion dont les droits n'ont pas été revus depuis 2017.

En janvier, un appel au support informatique suffit à faire réinitialiser le mot de passe d'un responsable de la paie. Trois virements partent vers un compte étranger avant que quelqu'un ne s'en étonne. Le montant est supportable. Ce qui l'est moins, c'est la réponse à la question posée ensuite par la direction : combien de personnes peuvent modifier des coordonnées bancaires dans le progiciel ? Il faut onze jours pour l'établir. La réponse est 214, dont 37 ne travaillent plus dans l'entreprise.

**Inès Caradec**, jusque-là en charge de l'annuaire, reçoit une mission : reprendre l'ensemble en vingt-quatre mois. Elle n'a ni équipe dédiée ni budget au départ, mais un mandat signé par la direction générale. Son projet s'appelle SÉSAME. On le suivra à la fin des chapitres clés.

---

## Sommaire

- [Partie I — Comprendre l'identité numérique](01-partie-i-comprendre-l-identite-numerique/index.md)
    - [Chapitre 1 — Pourquoi l'identité est devenue le premier périmètre](01-partie-i-comprendre-l-identite-numerique/01-chapitre-1-pourquoi-l-identite-est-devenue-le-prem.md)
    - [Chapitre 2 — Parler juste : identité, compte, droit](01-partie-i-comprendre-l-identite-numerique/02-chapitre-2-parler-juste-identite-compte-droit.md)
    - [Chapitre 3 — La carte d'un système d'identités](01-partie-i-comprendre-l-identite-numerique/03-chapitre-3-la-carte-d-un-systeme-d-identites.md)
    - [Chapitre 4 — Le cadre : ce que l'on vous demandera de prouver](01-partie-i-comprendre-l-identite-numerique/04-chapitre-4-le-cadre-ce-que-l-on-vous-demandera-de.md)
- [Partie II — Prouver qui l'on est](02-partie-ii-prouver-qui-l-on-est/index.md)
    - [Chapitre 5 — Le premier jour : enrôler la bonne personne](02-partie-ii-prouver-qui-l-on-est/01-chapitre-5-le-premier-jour-enroler-la-bonne-person.md)
    - [Chapitre 6 — Le mot de passe : en finir proprement](02-partie-ii-prouver-qui-l-on-est/02-chapitre-6-le-mot-de-passe-en-finir-proprement.md)
    - [Chapitre 7 — Plusieurs facteurs, et tous ne se valent pas](02-partie-ii-prouver-qui-l-on-est/03-chapitre-7-plusieurs-facteurs-et-tous-ne-se-valent.md)
    - [Chapitre 8 — Les clés d'accès et l'authentification qui résiste](02-partie-ii-prouver-qui-l-on-est/04-chapitre-8-les-cles-d-acces-et-l-authentification.md)
    - [Chapitre 9 — Perdre ses clés : la récupération, vraie porte d'entrée](02-partie-ii-prouver-qui-l-on-est/05-chapitre-9-perdre-ses-cles-la-recuperation-vraie-p.md)
    - [Chapitre 10 — Après la connexion : sessions et jetons](02-partie-ii-prouver-qui-l-on-est/06-chapitre-10-apres-la-connexion-sessions-et-jetons.md)
- [Partie III — Relier les applications](03-partie-iii-relier-les-applications/index.md)
    - [Chapitre 11 — La connexion unique, et ce qu'elle déplace](03-partie-iii-relier-les-applications/01-chapitre-11-la-connexion-unique-et-ce-qu-elle-depl.md)
    - [Chapitre 12 — SAML et OpenID Connect](03-partie-iii-relier-les-applications/02-chapitre-12-saml-et-openid-connect.md)
    - [Chapitre 13 — OAuth : déléguer sans donner son mot de passe](03-partie-iii-relier-les-applications/03-chapitre-13-oauth-deleguer-sans-donner-son-mot-de.md)
    - [Chapitre 14 — L'accès conditionnel : décider à chaque demande](03-partie-iii-relier-les-applications/04-chapitre-14-l-acces-conditionnel-decider-a-chaque.md)
    - [Chapitre 15 — Vivre avec deux annuaires](03-partie-iii-relier-les-applications/05-chapitre-15-vivre-avec-deux-annuaires.md)
    - [Chapitre 16 — Partenaires, filiales et prestataires](03-partie-iii-relier-les-applications/06-chapitre-16-partenaires-filiales-et-prestataires.md)
- [Partie IV — Décider des droits](04-partie-iv-decider-des-droits/index.md)
    - [Chapitre 17 — Les modèles d'autorisation](04-partie-iv-decider-des-droits/01-chapitre-17-les-modeles-d-autorisation.md)
    - [Chapitre 18 — Construire des rôles qui vivent](04-partie-iv-decider-des-droits/02-chapitre-18-construire-des-roles-qui-vivent.md)
    - [Chapitre 19 — La séparation des tâches](04-partie-iv-decider-des-droits/03-chapitre-19-la-separation-des-taches.md)
- [Partie V — Le cycle de vie](05-partie-v-le-cycle-de-vie.md)
- [Partie VI — Les comptes qui peuvent tout](06-partie-vi-les-comptes-qui-peuvent-tout/index.md)
    - [Chapitre 24 — Reconnaître les privilèges et les cloisonner](06-partie-vi-les-comptes-qui-peuvent-tout/01-chapitre-24-reconnaitre-les-privileges-et-les-cloi.md)
    - [Chapitre 25 — Le coffre, le bastion et l'élévation temporaire](06-partie-vi-les-comptes-qui-peuvent-tout/02-chapitre-25-le-coffre-le-bastion-et-l-elevation-te.md)
    - [Chapitre 26 — Les comptes de secours](06-partie-vi-les-comptes-qui-peuvent-tout/03-chapitre-26-les-comptes-de-secours.md)
    - [Chapitre 27 — Quand le système d'identité tombe](06-partie-vi-les-comptes-qui-peuvent-tout/04-chapitre-27-quand-le-systeme-d-identite-tombe.md)
- [Partie VII — Les identités qui ne sont personne](07-partie-vii-les-identites-qui-ne-sont-personne/index.md)
    - [Chapitre 28 — Comptes de service, clés et secrets](07-partie-vii-les-identites-qui-ne-sont-personne/01-chapitre-28-comptes-de-service-cles-et-secrets.md)
    - [Chapitre 29 — L'identité des charges de travail](07-partie-vii-les-identites-qui-ne-sont-personne/02-chapitre-29-l-identite-des-charges-de-travail.md)
    - [Chapitre 30 — Les droits dans le cloud](07-partie-vii-les-identites-qui-ne-sont-personne/03-chapitre-30-les-droits-dans-le-cloud.md)
    - [Chapitre 31 — Les agents d'IA ont-ils une identité ?](07-partie-vii-les-identites-qui-ne-sont-personne/04-chapitre-31-les-agents-d-ia-ont-ils-une-identite.md)
- [Partie VIII — Clients et citoyens](08-partie-viii-clients-et-citoyens.md)
- [Partie IX — Détecter et répondre](09-partie-ix-detecter-et-repondre/index.md)
    - [Chapitre 35 — Voir une identité détournée](09-partie-ix-detecter-et-repondre/01-chapitre-35-voir-une-identite-detournee.md)
    - [Chapitre 36 — Répondre à un compte compromis](09-partie-ix-detecter-et-repondre/02-chapitre-36-repondre-a-un-compte-compromis.md)
    - [Chapitre 37 — Sept affaires, sept leçons](09-partie-ix-detecter-et-repondre/03-chapitre-37-sept-affaires-sept-lecons.md)
- [Partie X — Conduire le changement](10-partie-x-conduire-le-changement.md)
- [Annexes](11-annexes.md)
