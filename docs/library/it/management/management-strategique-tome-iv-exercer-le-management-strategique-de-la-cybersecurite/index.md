---
title: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
format: cours
resume: 'Quatrième tome : donner un mandat à la sécurité, choisir ce qu''elle fait et ne fait pas, changer des pratiques sans bloquer le travail, décider dans l''incertitude et en répondre.'
revue: '2027-01-02'
---

*Obtenir un mandat, faire des choix, changer des pratiques et en répondre*

**Tome IV du cursus « Management stratégique, transformation numérique et conduite du changement » — chapitres 63 à 80 • 4 parties • 4 ateliers de décision**

*Mandat • Place du RSSI • Services • Portefeuille • Équipe • Authentification • Zero Trust • Usine • Cloud • IA • Post-quantique • Acquisition • Crise • Conseil*

---

## Avant-propos

> Un responsable de la sécurité présente à sa direction quarante-deux risques, dont onze en rouge. La direction demande : « Lequel vous empêche de dormir ? » Il répond : « Tous. » Il n'obtient rien.

Vous connaissez probablement les mesures de sécurité mieux que l'auteur de ce cours. Ce tome n'explique donc ni comment configurer un annuaire ni comment lire un journal. Il traite de ce qui vient avant et après : à quoi la sécurité doit servir ici, qui décide, ce que l'on refuse de faire, comment des centaines de personnes modifient un geste quotidien, et ce que l'on dit quand on s'est trompé.

Les trois premiers tomes reviennent sous forme d'outils. La stratégie du tome I devient un mandat. L'architecture et les contrats du tome II deviennent une sortie de fournisseur. Les résistances du tome III deviennent des administrateurs à qui l'on retire leurs droits. Vous constaterez que les difficultés sont les mêmes, avec une particularité : en sécurité, **le succès ne se voit pas**. Rien ne s'est produit, et l'on ne sait jamais tout à fait pourquoi.

**La partie XIII** construit la fonction : mandat, rattachement, services, portefeuille, équipe. **La partie XIV** fait évoluer cinq pratiques, de l'authentification à l'usine. **La partie XV** place la sécurité dans des transformations qui la dépassent : cloud, IA, obsolescence, acquisition. **La partie XVI** vous met à la table de direction, en crise comme en temps ordinaire, et se termine par une soutenance.

*Documentation arrêtée au 2 janvier 2027. Les textes récents, notamment la loi du 23 décembre 2026 qui transpose la directive NIS 2, attendent encore des décrets : revérifiez-les avant tout usage réel.*

## Fil rouge : vous passez de l'autre côté

M31. Le bilan de la garantie est rendu. Claire Nadeau, responsable de la sécurité d'**HELIOMED** (fabricant fictif de pompes à perfusion connectées, 1 380 salariés), vous propose de devenir son **adjoint**. Vous ne conseillez plus un projet : vous construisez une fonction, avec un budget limité et des gens à diriger. Au chapitre 79, vous prendrez sa place.

| Personne | Rôle | Ce que vous aurez à négocier |
|---|---|---|
| Claire Nadeau | RSSI, rattachée à la direction générale | Votre propre délégation |
| Pierre Vasseur | Directeur général | Un mandat, puis des arbitrages |
| Karim Lebrun | Directeur financier | Des montants que personne ne sait prouver |
| Sonia Weber | Directrice des systèmes d'information | La frontière entre conseiller et faire |
| Farid et Joana | Spécialistes des identités et des accès | Leur temps, leur relève |
| Thomas Berger | Maintenance de l'usine | La ligne 2 ne s'arrête pas |
| Yann Prigent, Amélie Roux | Produit et administration, à Nantes | Livrer vite, sans droits permanents |
| Malik Ferhaoui | Exploitation | La reprise d'activité |
| Numeria | Infogérant, héberge une partie des systèmes | La sortie |

Repères conservés des tomes précédents : 240 M€ de chiffre d'affaires ; usine à Saint-Étienne ; pompe PX-40, passerelle HelioLink ; 210 établissements clients ; garantie de remise en service sous 24 heures. **Atelier Martin** (40 personnes) et **Rivemont** (48 000 habitants) reviennent pour contredire ce qui marche trop bien.

La simulation va de M31 à M49, puis jusqu'à M62 pour le cas final. Elle peut se lire sans les tomes précédents, à condition d'accepter que certaines personnes ont déjà une histoire.

---

## Sommaire

- [Partie XIII — Construire et diriger la fonction cyber](01-partie-xiii-construire-et-diriger-la-fonction-cybe/index.md)
    - [Chapitre 63 — Du problème métier au mandat de sécurité](01-partie-xiii-construire-et-diriger-la-fonction-cybe/01-chapitre-63-du-probleme-metier-au-mandat-de-securi.md)
    - [Chapitre 64 — Choisir la place du RSSI](01-partie-xiii-construire-et-diriger-la-fonction-cybe/02-chapitre-64-choisir-la-place-du-rssi.md)
    - [Chapitre 65 — Concevoir une offre de services cyber](01-partie-xiii-construire-et-diriger-la-fonction-cybe/03-chapitre-65-concevoir-une-offre-de-services-cyber.md)
    - [Chapitre 66 — Arbitrer un portefeuille de sécurité](01-partie-xiii-construire-et-diriger-la-fonction-cybe/04-chapitre-66-arbitrer-un-portefeuille-de-securite.md)
    - [Chapitre 67 — Manager une équipe d'experts](01-partie-xiii-construire-et-diriger-la-fonction-cybe/05-chapitre-67-manager-une-equipe-d-experts.md)
    - [Atelier 13 — Une enveloppe, deux urgences](01-partie-xiii-construire-et-diriger-la-fonction-cybe/06-atelier-13-une-enveloppe-deux-urgences.md)
- [Partie XIV — Faire évoluer les pratiques de sécurité](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/index.md)
    - [Chapitre 68 — Déployer l'authentification multifacteur](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/01-chapitre-68-deployer-l-authentification-multifacte.md)
    - [Chapitre 69 — Retirer les droits permanents d'administration](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/02-chapitre-69-retirer-les-droits-permanents-d-admini.md)
    - [Chapitre 70 — Conduire une trajectoire Zero Trust](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/03-chapitre-70-conduire-une-trajectoire-zero-trust.md)
    - [Chapitre 71 — Transformer la relation entre développement et sécurité](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/04-chapitre-71-transformer-la-relation-entre-developp.md)
    - [Chapitre 72 — Concilier sécurité et production industrielle](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/05-chapitre-72-concilier-securite-et-production-indus.md)
    - [Atelier 14 — Autour de l'armoire 7](02-partie-xiv-faire-evoluer-les-pratiques-de-securite/06-atelier-14-autour-de-l-armoire-7.md)
- [Partie XV — Décider dans des transformations complexes](03-partie-xv-decider-dans-des-transformations-complex/index.md)
    - [Chapitre 73 — Migrer vers le cloud et conserver une possibilité de sortie](03-partie-xv-decider-dans-des-transformations-complex/01-chapitre-73-migrer-vers-le-cloud-et-conserver-une.md)
    - [Chapitre 74 — Généraliser une assistance par IA](03-partie-xv-decider-dans-des-transformations-complex/02-chapitre-74-generaliser-une-assistance-par-ia.md)
    - [Chapitre 75 — Piloter l'obsolescence et les transitions de long terme](03-partie-xv-decider-dans-des-transformations-complex/03-chapitre-75-piloter-l-obsolescence-et-les-transiti.md)
    - [Chapitre 76 — Intégrer une société ou séparer une filiale](03-partie-xv-decider-dans-des-transformations-complex/04-chapitre-76-integrer-une-societe-ou-separer-une-fi.md)
    - [Atelier 15 — Six mois plus tôt](03-partie-xv-decider-dans-des-transformations-complex/05-atelier-15-six-mois-plus-tot.md)
- [Partie XVI — Tenir une position de direction](04-partie-xvi-tenir-une-position-de-direction/index.md)
    - [Chapitre 77 — Décider pendant une crise qui bouscule la transformation](04-partie-xvi-tenir-une-position-de-direction/01-chapitre-77-decider-pendant-une-crise-qui-bouscule.md)
    - [Chapitre 78 — Porter une contradiction jusqu'au conseil](04-partie-xvi-tenir-une-position-de-direction/02-chapitre-78-porter-une-contradiction-jusqu-au-cons.md)
    - [Chapitre 79 — Les cent premiers jours](04-partie-xvi-tenir-une-position-de-direction/03-chapitre-79-les-cent-premiers-jours.md)
    - [Chapitre 80 — Cas de synthèse en trois temps](04-partie-xvi-tenir-une-position-de-direction/04-chapitre-80-cas-de-synthese-en-trois-temps.md)
    - [Atelier 16 — La soutenance](04-partie-xvi-tenir-une-position-de-direction/05-atelier-16-la-soutenance.md)
- [Ce que vous savez faire à la fin du tome IV](05-ce-que-vous-savez-faire-a-la-fin-du-tome-iv.md)
- [Annexes](06-annexes.md)
    - [Annexe L — Le mandat, les services et le portefeuille](06-annexes.md#annexe-l-le-mandat-les-services-et-le-portefeuille)
    - [Annexe M — Tenir un poste](06-annexes.md#annexe-m-tenir-un-poste)
