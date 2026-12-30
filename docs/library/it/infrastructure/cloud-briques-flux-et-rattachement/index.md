---
title: Cloud — briques, flux et rattachement
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
format: cours
revue: '2026-12-30'
---

*Comprendre le cloud, du vocabulaire de base jusqu'aux décisions d'architecture, de sécurité et de gouvernance*

**Cours complet, du niveau débutant au niveau avancé** — 45 chapitres, 7 parties, un laboratoire, 6 fiches réflexes, 6 exercices corrigés, une annexe sur l'administration publique. *À jour au 30 décembre 2026.*

*Modèles de service • Identités • Réseau • Stockage • Flux • Rattachement • Résilience • Coûts • Sécurité • Souveraineté*

---

## Avant de commencer

Le cloud a une étrange réputation. Pour les uns, c'est de la magie : on clique, et une application fonctionne pour un million de personnes. Pour les autres, c'est « l'ordinateur de quelqu'un d'autre ». Les deux images sont justes, et aucune ne suffit pour travailler.

Ce cours part de zéro et va loin. Il ne vous apprendra pas à devenir développeur ou architecte certifié chez un fournisseur. Il doit vous rendre *opérationnel* : comprendre les briques, savoir comment elles s'emboîtent, suivre un flux de bout en bout, relier un système existant au cloud, repérer ce qui est dangereux et poser les questions qui font avancer une réunion.

### Comment il est construit

La première partie explique ce qu'est vraiment le cloud. La deuxième présente les briques, une par une. La troisième les met en mouvement, en suivant des flux. La quatrième traite le rattachement : comment relier au cloud un réseau, un annuaire, une supervision et des sauvegardes qui existent déjà. La cinquième apprend à concevoir, la sixième à sécuriser, la septième à décider et à gouverner. Une annexe est consacrée à l'administration publique et au réseau interministériel de l'État.

Les fournisseurs donnent des noms différents aux mêmes choses. Ce cours emploie d'abord le nom générique, puis indique les équivalents chez Amazon Web Services (AWS), Microsoft Azure et Google Cloud. L'annexe B réunit les correspondances. Si vous comprenez l'idée, le nom se retrouve en dix secondes.

### Comment il se raccorde aux autres

Deux cours aident beaucoup : [Architecture des systèmes d'information](../architecture-des-systemes-d-information/index.md), pour les zones et les flux, et [Virtualisation, conteneurs et automatisation](../../conteneurs/virtualisation-conteneurs-et-automatisation/index.md), pour ce qui se trouve sous le capot. Le cloud est l'héritier direct de la virtualisation. Vous pouvez néanmoins lire celui-ci seul : chaque notion est reprise avant d'être utilisée.

### Le fil rouge

Nous retrouverons **HELIOMED**, le groupe fictif de dispositifs médicaux : 1 380 salariés, avec Lyon, Nantes et l'usine de Saint-Étienne. En 2023, sa direction annonce un « passage au cloud » lors d'un séminaire. Personne n'a défini ce que cela signifie. Nous verrons ce projet hésiter, coûter trop cher, exposer des données, se relever et finir par trouver sa forme.

## Sommaire

- [Partie I — Comprendre le cloud](01-partie-i-comprendre-le-cloud/index.md)
    - [Chapitre 1 — Ce que le mot désigne vraiment](01-partie-i-comprendre-le-cloud/01-chapitre-1-ce-que-le-mot-designe-vraiment.md)
    - [Chapitre 2 — Les modèles de service](01-partie-i-comprendre-le-cloud/02-chapitre-2-les-modeles-de-service.md)
    - [Chapitre 3 — Public, privé, hybride et les autres](01-partie-i-comprendre-le-cloud/03-chapitre-3-public-prive-hybride-et-les-autres.md)
    - [Chapitre 4 — La géographie du cloud](01-partie-i-comprendre-le-cloud/04-chapitre-4-la-geographie-du-cloud.md)
    - [Chapitre 5 — La responsabilité partagée](01-partie-i-comprendre-le-cloud/05-chapitre-5-la-responsabilite-partagee.md)
    - [Chapitre 6 — Le plan de contrôle, cœur invisible](01-partie-i-comprendre-le-cloud/06-chapitre-6-le-plan-de-controle-coeur-invisible.md)
    - [Chapitre 7 — Les acteurs et leurs langues](01-partie-i-comprendre-le-cloud/07-chapitre-7-les-acteurs-et-leurs-langues.md)
- [Partie II — Les briques](02-partie-ii-les-briques/index.md)
    - [Chapitre 8 — Comptes, abonnements et projets](02-partie-ii-les-briques/01-chapitre-8-comptes-abonnements-et-projets.md)
    - [Chapitre 9 — L'identité et les droits](02-partie-ii-les-briques/02-chapitre-9-l-identite-et-les-droits.md)
    - [Chapitre 10 — Le réseau virtuel](02-partie-ii-les-briques/03-chapitre-10-le-reseau-virtuel.md)
    - [Chapitre 11 — Les portes d'entrée](02-partie-ii-les-briques/04-chapitre-11-les-portes-d-entree.md)
    - [Chapitre 12 — Le calcul](02-partie-ii-les-briques/05-chapitre-12-le-calcul.md)
    - [Chapitre 13 — Le stockage](02-partie-ii-les-briques/06-chapitre-13-le-stockage.md)
    - [Chapitre 14 — Les bases de données](02-partie-ii-les-briques/07-chapitre-14-les-bases-de-donnees.md)
    - [Chapitre 15 — Messages et événements](02-partie-ii-les-briques/08-chapitre-15-messages-et-evenements.md)
    - [Chapitre 16 — Clés, secrets et certificats](02-partie-ii-les-briques/09-chapitre-16-cles-secrets-et-certificats.md)
    - [Chapitre 17 — Observer](02-partie-ii-les-briques/10-chapitre-17-observer.md)
    - [Chapitre 18 — L'intelligence artificielle comme brique](02-partie-ii-les-briques/11-chapitre-18-l-intelligence-artificielle-comme-briq.md)
- [Partie III — Suivre les flux](03-partie-iii-suivre-les-flux/index.md)
    - [Chapitre 19 — Le voyage d'une requête](03-partie-iii-suivre-les-flux/01-chapitre-19-le-voyage-d-une-requete.md)
    - [Chapitre 20 — Le voyage d'un administrateur](03-partie-iii-suivre-les-flux/02-chapitre-20-le-voyage-d-un-administrateur.md)
    - [Chapitre 21 — Le voyage d'une nouvelle version](03-partie-iii-suivre-les-flux/03-chapitre-21-le-voyage-d-une-nouvelle-version.md)
    - [Chapitre 22 — Le voyage d'une donnée](03-partie-iii-suivre-les-flux/04-chapitre-22-le-voyage-d-une-donnee.md)
    - [Chapitre 23 — Le voyage d'une facture](03-partie-iii-suivre-les-flux/05-chapitre-23-le-voyage-d-une-facture.md)
- [Partie IV — Rattacher le cloud à l'existant](04-partie-iv-rattacher-le-cloud-a-l-existant/index.md)
    - [Chapitre 24 — Relier les réseaux](04-partie-iv-rattacher-le-cloud-a-l-existant/01-chapitre-24-relier-les-reseaux.md)
    - [Chapitre 25 — L'étoile, ou comment ne pas s'emmêler](04-partie-iv-rattacher-le-cloud-a-l-existant/02-chapitre-25-l-etoile-ou-comment-ne-pas-s-emmeler.md)
    - [Chapitre 26 — Relier les identités](04-partie-iv-rattacher-le-cloud-a-l-existant/03-chapitre-26-relier-les-identites.md)
    - [Chapitre 27 — La résolution de noms, reine des pannes](04-partie-iv-rattacher-le-cloud-a-l-existant/04-chapitre-27-la-resolution-de-noms-reine-des-pannes.md)
    - [Chapitre 28 — Relier la supervision et la sécurité](04-partie-iv-rattacher-le-cloud-a-l-existant/05-chapitre-28-relier-la-supervision-et-la-securite.md)
    - [Chapitre 29 — Sauvegarder ce qui est ailleurs](04-partie-iv-rattacher-le-cloud-a-l-existant/06-chapitre-29-sauvegarder-ce-qui-est-ailleurs.md)
    - [Chapitre 30 — Migrer](04-partie-iv-rattacher-le-cloud-a-l-existant/07-chapitre-30-migrer.md)
- [Partie V — Concevoir](05-partie-v-concevoir/index.md)
    - [Chapitre 31 — Résister aux pannes](05-partie-v-concevoir/01-chapitre-31-resister-aux-pannes.md)
    - [Chapitre 32 — Reprendre après un désastre](05-partie-v-concevoir/02-chapitre-32-reprendre-apres-un-desastre.md)
    - [Chapitre 33 — Élastique, vraiment ?](05-partie-v-concevoir/03-chapitre-33-elastique-vraiment.md)
    - [Chapitre 34 — Décrire plutôt que cliquer](05-partie-v-concevoir/04-chapitre-34-decrire-plutot-que-cliquer.md)
    - [Chapitre 35 — Maîtriser les coûts](05-partie-v-concevoir/05-chapitre-35-maitriser-les-couts.md)
- [Partie VI — Sécuriser](06-partie-vi-securiser/index.md)
    - [Chapitre 36 — Comment les clouds sont attaqués](06-partie-vi-securiser/01-chapitre-36-comment-les-clouds-sont-attaques.md)
    - [Chapitre 37 — Se défendre dans le bon ordre](06-partie-vi-securiser/02-chapitre-37-se-defendre-dans-le-bon-ordre.md)
    - [Chapitre 38 — Détecter et répondre](06-partie-vi-securiser/03-chapitre-38-detecter-et-repondre.md)
    - [Chapitre 39 — Les SaaS, un cloud que l'on oublie](06-partie-vi-securiser/04-chapitre-39-les-saas-un-cloud-que-l-on-oublie.md)
    - [Chapitre 40 — Découvrir un cloud inconnu](06-partie-vi-securiser/05-chapitre-40-decouvrir-un-cloud-inconnu.md)
- [Partie VII — Décider et gouverner](07-partie-vii-decider-et-gouverner/index.md)
    - [Chapitre 41 — Le contrat et la sortie](07-partie-vii-decider-et-gouverner/01-chapitre-41-le-contrat-et-la-sortie.md)
    - [Chapitre 42 — La souveraineté sans slogan](07-partie-vii-decider-et-gouverner/02-chapitre-42-la-souverainete-sans-slogan.md)
    - [Chapitre 43 — Les textes à connaître](07-partie-vii-decider-et-gouverner/03-chapitre-43-les-textes-a-connaitre.md)
    - [Chapitre 44 — Organiser les équipes](07-partie-vii-decider-et-gouverner/04-chapitre-44-organiser-les-equipes.md)
    - [Chapitre 45 — HELIOMED, trois ans plus tard](07-partie-vii-decider-et-gouverner/05-chapitre-45-heliomed-trois-ans-plus-tard.md)
- [Annexes](08-annexes/index.md)
    - [Annexe A — Laboratoire : un stockage que personne ne voit d'Internet](08-annexes/01-annexe-a-laboratoire-un-stockage-que-personne-ne-v.md)
    - [Annexe B — Correspondances entre fournisseurs](08-annexes/02-annexe-b-correspondances-entre-fournisseurs.md)
    - [Annexe C — Fiches réflexes](08-annexes/03-annexe-c-fiches-reflexes.md)
    - [Annexe D — L'administration publique et le réseau interministériel de l'État](08-annexes/04-annexe-d-l-administration-publique-et-le-reseau-in.md)
    - [Annexe E — Exercices corrigés](08-annexes/05-annexe-e-exercices-corriges.md)
    - [Annexe F — Glossaire](08-annexes/06-annexe-f-glossaire.md)
    - [Annexe G — Pour aller plus loin](08-annexes/07-annexe-g-pour-aller-plus-loin.md)
