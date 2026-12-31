---
title: Manuel d'enquête de sécurité
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
format: cours
revue: '2026-12-31'
---

*Investigation des personnes, habilitations et enquêtes internes : établir les faits, apprécier un risque, conclure sans accuser à tort*

**Cours complet — 4 tomes • 95 chapitres • 17 parties • 20 annexes**

*Recherche documentaire • OSINT centré sur la personne • Conflits d'intérêts • Contre-ingérence • Habilitation • Entretiens • Rapport • Enquête interne*

---

## Avant-propos

Il existe deux façons de se tromper sur quelqu'un. On peut lui faire confiance sans rien vérifier. On peut aussi le soupçonner à partir de presque rien. Ce manuel apprend à éviter les deux : raisonner, documenter et rédiger comme un analyste chargé d'une enquête de sécurité, avec les seules méthodes que la loi permet et que des textes publics décrivent.

Il se compose de quatre tomes, qui peuvent se lire séparément.

Le **tome I**, parties I à VI, traite de l'**investigation de sécurité des personnes physiques**. Il répond à une question posée *avant* : peut-on confier cette responsabilité à cette personne, et à quelles conditions ? On y suit un dossier complet, de l'ouverture à la remise du rapport. La recherche documentaire en occupe le centre. Chaque chapitre se termine par un exercice corrigé, avec une mission, des documents, une incohérence volontaire et une appréciation à rendre.

Le **tome II**, parties VII et VIII, présente la **dimension institutionnelle** : les services de renseignement, le contrôle de leurs techniques, les enquêtes administratives, l'habilitation, la protection du secret et des laboratoires sensibles.

Le **tome III**, parties IX à XV, concerne ce qui arrive *après* : une information a fuité, un ordinateur a disparu, une personne raconte des mois d'humiliations. Une organisation doit alors établir des faits sans se tromper de coupable, sans abîmer les preuves et sans enfreindre la loi.

Le **tome IV**, parties XVI et XVII, montre **comment travaillent les services** quand ils enquêtent sur une personne et son entourage, reconstituent un patrimoine, recherchent un disparu, un débiteur ou un fugitif, et localisent un téléphone. Il s'appuie sur des documents que ces services ont eux-mêmes publiés. Les annexes N à T en tirent des listes de contrôle, service par service.

Ce manuel s'appuie **uniquement sur des sources publiques**. Il ne prétend reproduire la procédure interne complète d'aucun service : quand une partie est masquée ou inconnue, on le dit. Chaque méthode est présentée avec **la personne qui a le droit de l'employer**. Suivre quelqu'un, poser une balise, obtenir ses relevés ou fouiller la vie de ses proches appartient à des agents habilités, sous contrôle. Pour les autres, ces gestes sont des délits, et l'on verra qu'il existe presque toujours une voie légale plus efficace.

Le droit présenté est le droit français, à la fin de décembre 2026. Il évolue vite. Une enquête réelle se prépare avec un juriste et un délégué à la protection des données ; ce cours permet de comprendre ce qu'ils diront et de leur poser les bonnes questions.

## Les deux fils rouges

**Le dossier ESI-2026-001.** Dans le tome I, l'entreprise fictive **Orvane Défense** souhaite confier un poste sensible à **Alexandre Martin**, ingénieur. **Salomé Kerdoncuff**, analyste, dispose de six questions, de douze pièces et de cinq semaines. Elle découvrira un parcours honnête, quelques dates embellies et un vrai conflit d'intérêts que personne n'avait vu, pas même l'intéressé.

**L'opération BOUSSOLE.** Dans le tome III, **Arvel Composites**, autre entreprise imaginaire de quatre cents personnes, fabrique des pièces légères pour l'aéronautique. En six mois, elle perd trois appels d'offres de très peu : à chaque fois, le même concurrent propose un prix inférieur d'environ un pour cent. Le directeur général n'a aucun doute. Son meilleur commercial, **Marc Aubrac**, a passé un entretien d'embauche chez ce concurrent. « C'est lui, dit-il. Trouvez-moi de quoi le licencier. » **Maud Kerriou**, responsable de la sûreté, travaillera avec **Théo Lanvin**, juriste, et **Samia Boughanem**, responsable de la sécurité informatique. **Lise Ferrand**, assistante commerciale, prépare les offres. Le conseil de Théo tient en une phrase : « On ne cherche pas de quoi licencier Marc. On cherche comment nos prix sont sortis. »

Toute la méthode est dans la différence entre ces deux phrases.

![Une main tient une carte d'orientation et une petite boussole](../../../assets/manuel-d-enquete-de-securite-boussole.webp)

*Une boussole ne dit pas où l'on va, elle empêche de confondre une direction avec une envie. Photo : Laurine1122, [CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Het_duimkompas_met_kaart.jpg).*

Dans les deux affaires, les noms, les entreprises et les faits sont inventés.

## Sommaire

- [Partie I — Méthodologie d'enquête](01-partie-i-methodologie-d-enquete/index.md)
    - [Chapitre 1 — Enquêter sur une personne sans la juger](01-partie-i-methodologie-d-enquete/01-chapitre-1-enqueter-sur-une-personne-sans-la-juger.md)
    - [Chapitre 2 — Le mandat et les limites](01-partie-i-methodologie-d-enquete/02-chapitre-2-le-mandat-et-les-limites.md)
    - [Chapitre 3 — Ouvrir le dossier ESI-2026-001](01-partie-i-methodologie-d-enquete/03-chapitre-3-ouvrir-le-dossier-esi-2026-001.md)
    - [Chapitre 4 — Planifier une investigation individuelle](01-partie-i-methodologie-d-enquete/04-chapitre-4-planifier-une-investigation-individuell.md)
- [Partie II — Recherche documentaire approfondie](02-partie-ii-recherche-documentaire-approfondie/index.md)
    - [Chapitre 5 — Identifier la bonne personne](02-partie-ii-recherche-documentaire-approfondie/01-chapitre-5-identifier-la-bonne-personne.md)
    - [Chapitre 6 — Reconstituer un parcours](02-partie-ii-recherche-documentaire-approfondie/02-chapitre-6-reconstituer-un-parcours.md)
    - [Chapitre 7 — OSINT approfondi et sources publiques](02-partie-ii-recherche-documentaire-approfondie/03-chapitre-7-osint-approfondi-et-sources-publiques.md)
    - [Chapitre 8 — Investigation économique et intérêts](02-partie-ii-recherche-documentaire-approfondie/04-chapitre-8-investigation-economique-et-interets.md)
    - [Chapitre 9 — Environnement professionnel et relations pertinentes](02-partie-ii-recherche-documentaire-approfondie/05-chapitre-9-environnement-professionnel-et-relation.md)
    - [Chapitre 10 — Constituer le dossier documentaire](02-partie-ii-recherche-documentaire-approfondie/06-chapitre-10-constituer-le-dossier-documentaire.md)
- [Partie III — Environnement et relations](03-partie-iii-environnement-et-relations/index.md)
    - [Chapitre 11 — Les engagements professionnels](03-partie-iii-environnement-et-relations/01-chapitre-11-les-engagements-professionnels.md)
    - [Chapitre 12 — Les relations économiques entre organisations](03-partie-iii-environnement-et-relations/02-chapitre-12-les-relations-economiques-entre-organi.md)
    - [Chapitre 13 — Les situations familiales déclarées](03-partie-iii-environnement-et-relations/03-chapitre-13-les-situations-familiales-declarees.md)
    - [Chapitre 14 — Représenter des liens vérifiés](03-partie-iii-environnement-et-relations/04-chapitre-14-representer-des-liens-verifies.md)
- [Partie IV — Analyse des vulnérabilités](04-partie-iv-analyse-des-vulnerabilites/index.md)
    - [Chapitre 15 — Vulnérabilité, menace et compromission](04-partie-iv-analyse-des-vulnerabilites/01-chapitre-15-vulnerabilite-menace-et-compromission.md)
    - [Chapitre 16 — Conflits d'intérêts et dépendance économique](04-partie-iv-analyse-des-vulnerabilites/02-chapitre-16-conflits-d-interets-et-dependance-econ.md)
    - [Chapitre 17 — Pressions extérieures et approches](04-partie-iv-analyse-des-vulnerabilites/03-chapitre-17-pressions-exterieures-et-approches.md)
    - [Chapitre 18 — Exposition, fiabilité et appréciation d'ensemble](04-partie-iv-analyse-des-vulnerabilites/04-chapitre-18-exposition-fiabilite-et-appreciation-d.md)
- [Partie V — Renseignement et analyse](05-partie-v-renseignement-et-analyse/index.md)
    - [Chapitre 19 — Qualifier les sources et recouper](05-partie-v-renseignement-et-analyse/01-chapitre-19-qualifier-les-sources-et-recouper.md)
    - [Chapitre 20 — Formuler et tester des hypothèses](05-partie-v-renseignement-et-analyse/02-chapitre-20-formuler-et-tester-des-hypotheses.md)
    - [Chapitre 21 — De l'analyse à l'appréciation](05-partie-v-renseignement-et-analyse/03-chapitre-21-de-l-analyse-a-l-appreciation.md)
- [Partie VI — Exploitation et restitution](06-partie-vi-exploitation-et-restitution/index.md)
    - [Chapitre 22 — Conduire l'entretien d'éclaircissement](06-partie-vi-exploitation-et-restitution/01-chapitre-22-conduire-l-entretien-d-eclaircissement.md)
    - [Chapitre 23 — Rédiger le rapport](06-partie-vi-exploitation-et-restitution/02-chapitre-23-rediger-le-rapport.md)
    - [Chapitre 24 — Présenter, décider et suivre](06-partie-vi-exploitation-et-restitution/03-chapitre-24-presenter-decider-et-suivre.md)
- [Partie VII — Les services, leurs moyens et leur contrôle](07-partie-vii-les-services-leurs-moyens-et-leur-contr/index.md)
    - [Chapitre 25 — Les services et leurs rôles](07-partie-vii-les-services-leurs-moyens-et-leur-contr/01-chapitre-25-les-services-et-leurs-roles.md)
    - [Chapitre 26 — Les techniques de renseignement et leur contrôle](07-partie-vii-les-services-leurs-moyens-et-leur-contr/02-chapitre-26-les-techniques-de-renseignement-et-leu.md)
    - [Chapitre 27 — Organiser la contre-ingérence dans une entreprise](07-partie-vii-les-services-leurs-moyens-et-leur-contr/03-chapitre-27-organiser-la-contre-ingerence-dans-une.md)
- [Partie VIII — Enquêtes administratives et accès sensibles](08-partie-viii-enquetes-administratives-et-acces-sens/index.md)
    - [Chapitre 28 — À quoi servent les enquêtes administratives](08-partie-viii-enquetes-administratives-et-acces-sens/01-chapitre-28-a-quoi-servent-les-enquetes-administra.md)
    - [Chapitre 29 — Le déroulement d'une enquête administrative](08-partie-viii-enquetes-administratives-et-acces-sens/02-chapitre-29-le-deroulement-d-une-enquete-administr.md)
    - [Chapitre 30 — L'habilitation au secret](08-partie-viii-enquetes-administratives-et-acces-sens/03-chapitre-30-l-habilitation-au-secret.md)
    - [Chapitre 31 — L'habilitation, étape par étape](08-partie-viii-enquetes-administratives-et-acces-sens/04-chapitre-31-l-habilitation-etape-par-etape.md)
    - [Chapitre 32 — Vivre avec des informations classifiées](08-partie-viii-enquetes-administratives-et-acces-sens/05-chapitre-32-vivre-avec-des-informations-classifiee.md)
    - [Chapitre 33 — Les zones à régime restrictif](08-partie-viii-enquetes-administratives-et-acces-sens/06-chapitre-33-les-zones-a-regime-restrictif.md)
    - [Chapitre 34 — Le refus et les recours](08-partie-viii-enquetes-administratives-et-acces-sens/07-chapitre-34-le-refus-et-les-recours.md)
    - [Chapitre 35 — Vivre avec une responsabilité de sécurité](08-partie-viii-enquetes-administratives-et-acces-sens/08-chapitre-35-vivre-avec-une-responsabilite-de-secur.md)
- [Partie IX — Comprendre ce qu'est une enquête interne](09-partie-ix-comprendre-ce-qu-est-une-enquete-interne.md)
- [Partie X — Le cadre juridique](10-partie-x-le-cadre-juridique/index.md)
    - [Chapitre 41 — Ce qu'un employeur peut faire](10-partie-x-le-cadre-juridique/01-chapitre-41-ce-qu-un-employeur-peut-faire.md)
    - [Chapitre 42 — Les données personnelles](10-partie-x-le-cadre-juridique/02-chapitre-42-les-donnees-personnelles.md)
    - [Chapitre 43 — La preuve devant le juge](10-partie-x-le-cadre-juridique/03-chapitre-43-la-preuve-devant-le-juge.md)
    - [Chapitre 44 — Messages, fichiers, caméras, téléphones](10-partie-x-le-cadre-juridique/04-chapitre-44-messages-fichiers-cameras-telephones.md)
    - [Chapitre 45 — Faire appel à un enquêteur privé](10-partie-x-le-cadre-juridique/05-chapitre-45-faire-appel-a-un-enqueteur-prive.md)
    - [Chapitre 46 — Avocats, juristes et confidentialité](10-partie-x-le-cadre-juridique/06-chapitre-46-avocats-juristes-et-confidentialite.md)
    - [Chapitre 47 — Protéger ceux qui alertent](10-partie-x-le-cadre-juridique/07-chapitre-47-proteger-ceux-qui-alertent.md)
    - [Chapitre 48 — Les particularités du secteur public](10-partie-x-le-cadre-juridique/08-chapitre-48-les-particularites-du-secteur-public.md)
- [Partie XI — Ouvrir et préparer](11-partie-xi-ouvrir-et-preparer.md)
- [Partie XII — Rechercher](12-partie-xii-rechercher.md)
- [Partie XIII — Entendre](13-partie-xiii-entendre.md)
- [Partie XIV — Sept affaires types](14-partie-xiv-sept-affaires-types.md)
- [Partie XV — Conclure](15-partie-xv-conclure.md)
- [Partie XVI — Enquêter sur une personne](16-partie-xvi-enqueter-sur-une-personne/index.md)
    - [Chapitre 84 — Qui peut enquêter sur quelqu'un, et avec quels moyens](16-partie-xvi-enqueter-sur-une-personne/01-chapitre-84-qui-peut-enqueter-sur-quelqu-un-et-ave.md)
    - [Chapitre 85 — Du nom à la biographie : la méthode commune](16-partie-xvi-enqueter-sur-une-personne/02-chapitre-85-du-nom-a-la-biographie-la-methode-comm.md)
    - [Chapitre 86 — L'entourage et les proches](16-partie-xvi-enqueter-sur-une-personne/03-chapitre-86-l-entourage-et-les-proches.md)
    - [Chapitre 87 — L'enquête judiciaire sur une personne](16-partie-xvi-enqueter-sur-une-personne/04-chapitre-87-l-enquete-judiciaire-sur-une-personne.md)
    - [Chapitre 88 — L'argent, le patrimoine et le train de vie](16-partie-xvi-enqueter-sur-une-personne/05-chapitre-88-l-argent-le-patrimoine-et-le-train-de.md)
- [Partie XVII — Retrouver quelqu'un](17-partie-xvii-retrouver-quelqu-un/index.md)
    - [Chapitre 89 — Avant de chercher : qui, pourquoi, pour qui](17-partie-xvii-retrouver-quelqu-un/01-chapitre-89-avant-de-chercher-qui-pourquoi-pour-qu.md)
    - [Chapitre 90 — Une disparition : les premières heures](17-partie-xvii-retrouver-quelqu-un/02-chapitre-90-une-disparition-les-premieres-heures.md)
    - [Chapitre 91 — Retrouver une adresse par les voies légales](17-partie-xvii-retrouver-quelqu-un/03-chapitre-91-retrouver-une-adresse-par-les-voies-le.md)
    - [Chapitre 92 — Retrouver une personne en fuite](17-partie-xvii-retrouver-quelqu-un/04-chapitre-92-retrouver-une-personne-en-fuite.md)
    - [Chapitre 93 — Les techniques de localisation](17-partie-xvii-retrouver-quelqu-un/05-chapitre-93-les-techniques-de-localisation.md)
    - [Chapitre 94 — Ne pas être localisé contre son gré](17-partie-xvii-retrouver-quelqu-un/06-chapitre-94-ne-pas-etre-localise-contre-son-gre.md)
    - [Chapitre 95 — Grand exercice : le dossier GOÉLAND](17-partie-xvii-retrouver-quelqu-un/07-chapitre-95-grand-exercice-le-dossier-goeland.md)
- [Annexes](18-annexes.md)
