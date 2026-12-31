---
title: 'Chapitre 85 — Du nom à la biographie : la méthode commune'
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVI — Enquêter sur une personne
  - index.md
---

Un enquêteur d'habilitation, un policier et un agent du fisc ne cherchent pas la même chose. Ils commencent pourtant de la même façon : transformer un nom en une biographie **sans trous**, que l'on peut vérifier ligne par ligne.

## 85.1 Un questionnaire public vaut un manuel

Le meilleur document disponible est un formulaire. Le **SF-86**, que remplit tout candidat à une habilitation américaine, est en ligne, en entier.[^t4-sf86] Il compte vingt-neuf sections. Il montre exactement ce qu'un État juge utile de savoir, sur quelle durée et avec quels témoins. L'annexe O le résume.

Trois choix méritent d'être imités.

**La continuité.** Les domiciles et les emplois couvrent dix ans « sans interruption ». Une période sans travail se déclare comme telle. Le formulaire ne demande pas « où avez-vous travaillé ? », question à laquelle on oublie de répondre complètement. Il demande de remplir une frise où les vides se voient.

**Le témoin de chaque période.** Pour les adresses des trois dernières années, il faut indiquer une personne qui a connu le candidat à cet endroit, et qui n'est pas de sa famille. Il faut aussi trois personnes qui le connaissent bien et qui, à elles trois, couvrent les sept dernières années. L'enquêteur dispose ainsi d'un témoin pour chaque morceau de vie.

**La durée proportionnée.** Dix ans pour le parcours, sept ans pour les voyages, les dettes ou les contacts étrangers, toute la vie pour l'appartenance à un groupe terroriste. Plus le fait est grave, plus on remonte loin.

![Des dizaines de petits tiroirs de fichiers en bois, chacun avec son étiquette](../../../../assets/manuel-d-enquete-de-securite-tiroirs.webp)

*Un fichier n'est utile que si l'on sait dans quel tiroir chercher, et si la fiche porte une date. Photo : Carolina Prysyazhnyuk, [CC BY-SA 2.0](https://commons.wikimedia.org/wiki/File:Card_catalogue_drawers.jpg).*

## 85.2 Les sept couches

On peut ranger tout ce que cherche un service en sept couches. Pour chacune, on note la source la plus solide, la vérification croisée et l'erreur classique.

| Couche | Source la plus solide | Recoupement | Erreur classique |
|---|---|---|---|
| 1. Identité | Acte d'état civil, pièce d'identité | Signature, photographie, noms d'usage | Confondre deux homonymes |
| 2. Domiciles | Bail, facture, avis d'imposition remis par la personne ; fichiers pour un service | Témoin de voisinage, école des enfants citée par la personne | Croire que l'adresse administrative est le lieu de vie |
| 3. Formation et emplois | Établissement, employeur, relevé de carrière | Collègue, publication, brevet | Prendre un titre de poste pour une fonction |
| 4. Situation juridique | Casier et fichiers pour un service ; décisions publiées pour les autres | Procédure complète, suites données | Lire une mise en cause comme une condamnation |
| 5. Argent | Comptes, immeubles, crédits, pour un service | Revenus, train de vie | Oublier le conjoint, l'héritage ou le crédit |
| 6. Relations | Déclaration de la personne, documents de société | Témoin indépendant | Tracer un lien sans nature ni date |
| 7. Mobilité et habitudes | Voyages déclarés, passeport | Billets, dates d'emploi | Déduire une intention d'un trajet |

Les couches 1, 3 et la partie publique de la 6 sont à la portée d'un analyste privé : ce sont celles du tome I. Les couches 2, 4, 5 et 7 lui sont fermées, sauf si la personne remet elle-même les documents et si le mandat les justifie.

## 85.3 Le déroulement, étape par étape

**Première étape : fixer l'identité.** On n'ouvre aucune recherche tant que l'on ne possède pas deux identifiants stables, par exemple une date de naissance et un numéro professionnel. Le chapitre 5 en donne la méthode. Les services y ajoutent les **alias** : nom de naissance, nom d'usage, surnom, transcription d'un autre alphabet.

**Deuxième étape : dessiner la frise.** Une ligne pour les domiciles, une pour les emplois, une pour les études. On remplit d'abord ce que la personne déclare, au crayon si l'on peut dire. Les trous et les chevauchements apparaissent avant toute recherche.

**Troisième étape : interroger ce que l'on possède déjà.** Les dossiers internes d'abord. Le FBI commence par ses propres archives, le fisc américain par ses fichiers. Un cabinet commence par le dossier du client. On évite ainsi de chercher à l'extérieur ce qu'un collègue sait depuis trois ans.

**Quatrième étape : vérifier par la source primaire.** L'université pour le diplôme, l'employeur pour l'emploi, le greffe pour le mandat. Une base commerciale aide à trouver, elle ne prouve pas. Le manuel du fisc américain l'écrit à propos de son propre outil : avant une saisie, il faut consulter le registre officiel, parce que les données revendues peuvent être fausses, périmées ou mal attribuées.[^t4-irm]

**Cinquième étape : entendre des témoins.** On choisit ceux que la personne a cités, puis au moins un qu'elle n'a pas cité, si l'on a le pouvoir de le faire. Le chapitre 86 détaille ces entretiens.

**Sixième étape : revenir vers la personne.** On lui présente les écarts, un par un, sans dire ce que l'on croit. La plupart disparaissent en cinq minutes.

**Septième étape : apprécier.** On relie chaque fait à la question posée. Les faits sans rapport sortent du dossier.

## 85.4 Une frise, un trou, trois explications

Voici un extrait de frise, inventé.

| Période | Domicile déclaré | Emploi déclaré | Source obtenue |
|---|---|---|---|
| 09/2018 – 06/2021 | Rennes | Société Alizé | Certificat de travail |
| 07/2021 – 01/2022 | — | « Voyage » | Aucune |
| 02/2022 – 12/2024 | Lyon | Société Brume | Certificat, collègue |

Sept mois manquent. Un débutant écrit « période dissimulée ». Un enquêteur écrit trois hypothèses et ce qui les départagerait. *Voyage* : tampons, billets, photographies datées que la personne peut montrer. *Maladie ou deuil* : elle n'a pas à le détailler ; une simple phrase suffit, et l'on n'insiste pas. *Emploi omis* : le relevé de carrière qu'elle peut produire le montrera.

On lui demande : « Votre frise ne comporte ni adresse ni emploi entre juillet 2021 et janvier 2022. Comment souhaitez-vous la compléter ? » La question est ouverte, elle n'accuse pas et elle laisse la personne choisir la preuve.

## 85.5 Ce que l'on ne copie pas

Le SF-86 interroge aussi sur la santé, les drogues, l'alcool, la famille et les dettes. Un État le fait pour protéger des secrets, sur le fondement d'une loi, avec des enquêteurs contrôlés et un recours. Un employeur français qui copierait ces sections collecterait des données interdites. **On imite la méthode, pas le périmètre.** La continuité, le témoin par période et la durée proportionnée s'appliquent parfaitement à un diplôme et à un emploi.

## 85.6 Exercice

**Mission.** Un candidat fictif, Loïc Tanguy, déclare trois adresses et trois emplois sur dix ans. Vous constatez : (a) un certificat de travail à Brest de 2019 à 2021 ; (b) une adresse déclarée à Marseille pour la même période ; (c) un ancien collègue qui « ne l'a jamais vu au bureau » ; (d) une publication technique cosignée avec l'équipe de Brest en 2020. Classez les faits, posez vos hypothèses, choisissez la prochaine action.

**Corrigé.** Le certificat et la publication établissent l'emploi. L'adresse à Marseille et l'absence du bureau semblent le contredire. Une hypothèse simple explique tout : le **télétravail**, très répandu en 2020. Une autre : une mission chez un client à Marseille. Une troisième, un emploi fictif, s'accorde mal avec la publication. La prochaine action est une question au candidat sur l'organisation de son travail, puis une question fermée à l'ancien employeur : « Le poste était-il exercé à distance ? » On ne recherche pas ses factures d'électricité à Marseille. **Grille :** hypothèse la plus simple d'abord, 40 % ; usage de la publication, 30 % ; question neutre, 30 %.

[^t4-sf86]: Office of Personnel Management, [*Standard Form 86, Questionnaire for National Security Positions*](https://www.opm.gov/forms/pdf_fill/sf86.pdf).
[^t4-irm]: Internal Revenue Service, [*Internal Revenue Manual*, 5.1.18, « Locating Taxpayers and Their Assets »](https://www.irs.gov/irm/part5/irm_05-001-018r), version consultée en décembre 2026.
