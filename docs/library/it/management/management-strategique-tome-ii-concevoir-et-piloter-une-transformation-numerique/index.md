---
title: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
format: cours
resume: 'Deuxième tome : enquêter sur le travail réel, dessiner l''organisation cible, gouverner un portefeuille et ses fournisseurs, livrer, exploiter et éteindre l''ancien système.'
revue: '2027-01-02'
---

*Du travail observé au système éteint*

**Tome II du cursus « Management stratégique, transformation numérique et conduite du changement » — chapitres 19 à 40 • 4 parties • 4 ateliers de décision**

*Travail réel • Processus • Organisation cible • Données • IA • Portefeuille • Fournisseurs • Pilote • Bascule • Exploitation*

---

## Avant-propos

> Le logiciel a été livré à la date prévue. La répétition technique s'est bien passée. À 3 heures du matin, une technicienne ne sait pas quoi faire d'une pompe qui n'est dans aucune liste. Le projet est-il en avance, en retard, ou ailleurs ?

Un projet numérique se raconte souvent à partir de ses livrables. Ce tome le raconte à partir du service rendu : ce que les gens font aujourd'hui, ce qu'ils feront demain, qui le décidera, avec quel fournisseur, et ce qui disparaîtra à la fin.

**La partie V** enquête. Elle observe le travail avant de le redessiner et mesure une situation de départ sans laquelle aucun progrès ne pourra être démontré. **La partie VI** dessine l'organisation cible : les rôles, les droits de décision, les systèmes, les données, la place de l'intelligence artificielle. **La partie VII** choisit entre des projets qui se disputent les mêmes personnes, et garde la main sur ceux qui les réalisent. **La partie VIII** livre, bascule, exploite, et éteint.

Aucune connaissance du tome I n'est indispensable. Les deux notions qui reviennent le plus sont la valeur actuelle nette (ce que rapporte un projet une fois ses dépenses et ses gains ramenés à aujourd'hui, chapitre 13) et la différence entre un objectif et une contrainte (chapitre 2).

*Documentation arrêtée au 2 janvier 2027.*

## Fil rouge : ce qu'il faut savoir d'HELIOMED

**HELIOMED** est une entreprise industrielle fictive de 1 380 salariés. Elle fabrique des pompes à perfusion connectées et HelioBox, la passerelle qui les relie au réseau des hôpitaux. Ses trois sites sont Lyon (siège), Saint-Étienne (usine) et Nantes (développement logiciel). Elle veut pouvoir **garantir par contrat la remise en service sous 24 heures** d'une passerelle en panne critique. Ses délais sont aujourd'hui trop longs et trop variables pour le promettre.

Les interventions sont réalisées par la direction des services clients, 62 personnes, et par trois prestataires régionaux : Norélis, Médivia et Sud-Assistance. L'entreprise reçoit environ 1 000 demandes par mois, dont une soixantaine de pannes critiques.

Vous êtes ingénieur en cybersécurité, chargé de mission sans équipe ni budget, auprès de **Claire Nadeau**, responsable de la sécurité des systèmes d'information. Vous travaillerez surtout avec **Olivier Sarre** (services clients), **Sonia Weber** (informatique), **Karim Lebrun** (finances), **Thomas Berger** (maintenance de l'usine), **Marianne Tissot** (ressources humaines), **Dr Hélène Fabre** (affaires réglementaires), **Bastien Roche** (technicien d'astreinte) et **Pierre Vasseur**, directeur général.

La simulation est datée en mois.

| Mois | Ce qui se passe | Où |
|---|---|---|
| M1 | Enquête sur le travail réel et mesure de départ | Partie V |
| M4 à M10 | Dessin de l'organisation cible | Partie VI |
| M7 à M13 | Pilote auprès de huit hôpitaux | Chapitre 37 |
| M13 | Le comité accorde 544 k€, pour Lyon et Saint-Étienne | Partie VII |
| M18 | Bascule | Chapitre 38 et atelier 8 |
| M24 | Réexamen de l'extension à Nantes | Chapitre 40 |

**Atelier Martin**, menuiserie de 40 personnes, et **Rivemont**, ville de 48 000 habitants, servent de contrepoint. Tous sont fictifs.

Les exercices sont suivis d'un corrigé replié. Les affirmations vérifiables renvoient à une source en note.

---

## Sommaire

- [Partie V — Enquêter sur le service et le travail réel](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/index.md)
    - [Chapitre 19 — Du besoin exprimé au problème vérifié](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/01-chapitre-19-du-besoin-exprime-au-probleme-verifie.md)
    - [Chapitre 20 — Observer le travail](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/02-chapitre-20-observer-le-travail.md)
    - [Chapitre 21 — Cartographier un service de bout en bout](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/03-chapitre-21-cartographier-un-service-de-bout-en-bo.md)
    - [Chapitre 22 — Établir la situation de référence](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/04-chapitre-22-etablir-la-situation-de-reference.md)
    - [Chapitre 23 — Choisir ce qu'il faut simplifier, supprimer ou automatiser](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/05-chapitre-23-choisir-ce-qu-il-faut-simplifier-suppr.md)
    - [Atelier 5 — L'accès le plus rapide du monde](01-partie-v-enqueter-sur-le-service-et-le-travail-ree/06-atelier-5-l-acces-le-plus-rapide-du-monde.md)
- [Partie VI — Dessiner l'organisation cible](02-partie-vi-dessiner-l-organisation-cible/index.md)
    - [Chapitre 24 — Le modèle opérationnel cible](02-partie-vi-dessiner-l-organisation-cible/01-chapitre-24-le-modele-operationnel-cible.md)
    - [Chapitre 25 — Centraliser, fédérer ou déléguer](02-partie-vi-dessiner-l-organisation-cible/02-chapitre-25-centraliser-federer-ou-deleguer.md)
    - [Chapitre 26 — Trajectoire d'architecture et patrimoine existant](02-partie-vi-dessiner-l-organisation-cible/03-chapitre-26-trajectoire-d-architecture-et-patrimoi.md)
    - [Chapitre 27 — Données et responsabilités](02-partie-vi-dessiner-l-organisation-cible/04-chapitre-27-donnees-et-responsabilites.md)
    - [Chapitre 28 — Décider de la place de l'IA](02-partie-vi-dessiner-l-organisation-cible/05-chapitre-28-decider-de-la-place-de-l-ia.md)
    - [Chapitre 29 — Mettre les contraintes dans le cahier des charges](02-partie-vi-dessiner-l-organisation-cible/06-chapitre-29-mettre-les-contraintes-dans-le-cahier.md)
    - [Atelier 6 — Une journée, puis une nuit sans identités](02-partie-vi-dessiner-l-organisation-cible/07-atelier-6-une-journee-puis-une-nuit-sans-identites.md)
- [Partie VII — Gouverner le portefeuille et les fournisseurs](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/index.md)
    - [Chapitre 30 — Du projet au portefeuille](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/01-chapitre-30-du-projet-au-portefeuille.md)
    - [Chapitre 31 — Arbitrer des ressources rares](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/02-chapitre-31-arbitrer-des-ressources-rares.md)
    - [Chapitre 32 — Gouverner les décisions](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/03-chapitre-32-gouverner-les-decisions.md)
    - [Chapitre 33 — Choisir son mode de financement et de réalisation](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/04-chapitre-33-choisir-son-mode-de-financement-et-de.md)
    - [Chapitre 34 — Garder la maîtrise du fournisseur](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/05-chapitre-34-garder-la-maitrise-du-fournisseur.md)
    - [Atelier 7 — Six spécialistes pour trois programmes](03-partie-vii-gouverner-le-portefeuille-et-les-fourni/06-atelier-7-six-specialistes-pour-trois-programmes.md)
- [Partie VIII — Livrer et exploiter](04-partie-viii-livrer-et-exploiter/index.md)
    - [Chapitre 35 — Choisir un mode de réalisation](04-partie-viii-livrer-et-exploiter/01-chapitre-35-choisir-un-mode-de-realisation.md)
    - [Chapitre 36 — Organiser les équipes](04-partie-viii-livrer-et-exploiter/02-chapitre-36-organiser-les-equipes.md)
    - [Chapitre 37 — Concevoir un pilote qui puisse échouer utilement](04-partie-viii-livrer-et-exploiter/03-chapitre-37-concevoir-un-pilote-qui-puisse-echouer.md)
    - [Chapitre 38 — Préparer et décider la bascule](04-partie-viii-livrer-et-exploiter/04-chapitre-38-preparer-et-decider-la-bascule.md)
    - [Chapitre 39 — Passer en exploitation](04-partie-viii-livrer-et-exploiter/05-chapitre-39-passer-en-exploitation.md)
    - [Chapitre 40 — Retirer l'ancien système](04-partie-viii-livrer-et-exploiter/06-chapitre-40-retirer-l-ancien-systeme.md)
    - [Atelier 8 — La répétition était parfaite](04-partie-viii-livrer-et-exploiter/07-atelier-8-la-repetition-etait-parfaite.md)
- [Ce que vous savez faire à la fin du tome II](05-ce-que-vous-savez-faire-a-la-fin-du-tome-ii.md)
- [Annexes](06-annexes.md)
    - [Annexe E — Observer et cartographier un service](06-annexes.md#annexe-e-observer-et-cartographier-un-service)
    - [Annexe F — Dessiner la cible et le chemin](06-annexes.md#annexe-f-dessiner-la-cible-et-le-chemin)
    - [Annexe G — Répartir et tracer les décisions](06-annexes.md#annexe-g-repartir-et-tracer-les-decisions)
    - [Annexe H — Essayer, basculer, retirer](06-annexes.md#annexe-h-essayer-basculer-retirer)
