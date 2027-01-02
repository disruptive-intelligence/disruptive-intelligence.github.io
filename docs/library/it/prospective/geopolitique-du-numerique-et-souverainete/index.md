---
title: Géopolitique du numérique et souveraineté
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
format: cours
revue: '2027-01-02'
---

*Qui contrôle les puces, les câbles, le cloud et l'IA, comment ce contrôle devient une arme, et ce qu'une organisation peut faire de ses dépendances*

**Cours complet — 38 chapitres • 8 parties • 9 annexes**

*Souveraineté • Semi-conducteurs • Terres rares • Câbles sous-marins • Satellites • Cloud • Extraterritorialité • Modèles d'IA • Normes • Réversibilité*

---

## Avant-propos

Le 12 juin 2026, des milliers d'entreprises dans le monde ont perdu d'un coup l'accès aux deux modèles d'intelligence artificielle les plus puissants du marché. Aucun pirate, aucune panne : une lettre du ministère américain du Commerce interdisait à leur éditeur de les fournir à toute personne étrangère. Incapable de vérifier la nationalité de ses clients, l'éditeur a tout coupé, pour tout le monde. L'accès à l'un des deux est revenu dix-neuf jours plus tard[^intro-piie][^intro-cnn-fable].

Quatre mois après, dans la nuit du 13 au 14 octobre, des drones ukrainiens ont vu leur liaison se dégrader en plein vol. L'opérateur du réseau de satellites dont ils dépendaient venait de limiter la vitesse à laquelle ses terminaux pouvaient fonctionner[^intro-next-starlink].

Dans les deux cas, le service était payé et la technique marchait. Ce qui a cédé se trouvait ailleurs : quelqu'un, dans un autre pays, avait le pouvoir de couper et a décidé de s'en servir.

Ce cours parle de ce pouvoir. Il répond à quatre questions, dans cet ordre :

1. **Qui contrôle quoi ?** Les puces, les matières premières, les câbles, les satellites, le cloud, les logiciels, les modèles d'IA, les moyens de paiement.
2. **Comment ce contrôle devient-il une arme ?** Licences d'exportation, sanctions, droits de douane, lois qui s'appliquent hors des frontières, normes techniques.
3. **Que font les États ?** Les modèles américain, chinois, russe, européen et français, et ceux des pays qui cherchent une troisième voie.
4. **Que peut faire une organisation ?** Recenser ses dépendances, les classer, choisir un fournisseur en connaissance de cause, préparer une sortie, tenir pendant une coupure.

**Ce qu'il faut savoir avant de commencer : rien de particulier.** Chaque terme est défini au moment où il apparaît. Pour comprendre comment fonctionne une puce, un satellite ou un câble, le cours [Frontières technologiques (vol. 2)](../frontieres-technologiques-vol-2/index.md) fait le travail en détail ; ici, on se demande à qui ils appartiennent et qui peut les arrêter. Le cours [Intelligence économique](../../../cyber/cti/intelligence-economique/index.md) raconte l'affaire Alstom et détaille le droit américain anticorruption ; on y renvoie plutôt que de les répéter.

**Une précaution.** Le sujet est politique et chaque camp a ses mots. « Souveraineté » peut désigner une exigence légitime ou un argument commercial ; « sécurité nationale » peut couvrir une menace réelle ou une protection de marché. On présente donc ce que chaque acteur fait, ce qu'il dit, et ce qui est établi, en séparant les trois.

**Une date.** Les faits sont arrêtés au **1er janvier 2027**. Ce domaine bouge vite : la loi américaine qui occupe une bonne partie du chapitre 7 est entrée en vigueur ce jour-là. Les mécanismes, eux, changent lentement, et ce sont eux qu'il faut retenir.

[^intro-piie]: [Peterson Institute for International Economics, « The Fable-Mythos saga », 2026](https://www.piie.com/blogs/realtime-economics/2026/fable-mythos-saga-ad-hoc-us-ai-model-controls-could-help-china).
[^intro-cnn-fable]: [CNN, sur la levée du contrôle américain, 30 juin 2026](https://edition.cnn.com/2026/06/30/tech/anthropic-export-control-ban-lifted-white-house).
[^intro-next-starlink]: [Next, « L'Ukraine accuse Starlink d'avoir restreint l'accès à Internet de ses forces militaires », octobre 2026](https://next.ink/261713/lukraine-accuse-starlink-davoir-restreint-lacces-a-internet-de-ses-forces-militaires/).

## Fil rouge : l'entreprise Hélianthe

Pour relier la géopolitique à une décision concrète, on suivra une entreprise fictive.

**Hélianthe** fabrique des pompes à perfusion connectées, ces appareils qui délivrent un médicament goutte à goutte au lit du patient. Elle emploie 1 200 personnes, dont 900 en France, 200 en Pologne et 100 au Québec. Ses pompes sont vendues dans 40 pays. Ses données et sa messagerie sont chez un grand fournisseur américain de cloud. Le composant central de chaque pompe, un microcontrôleur, est dessiné aux Pays-Bas, gravé à Taïwan et mis en boîtier en Malaisie. Le moteur contient un aimant à base de terres rares chinoises. Le toit de l'usine porte des panneaux solaires dont l'électronique est pilotée depuis une application asiatique. Et son bureau d'études utilise un assistant d'IA américain pour écrire du logiciel.

Hélianthe n'a rien fait de déraisonnable. Chaque choix a été pris par une personne compétente, pour de bonnes raisons de prix, de qualité ou de délai. Personne n'a jamais regardé l'ensemble.

En septembre 2026, le conseil d'administration pose une question à la directrice générale, Nour Delmas : *« De qui dépendons-nous, et que se passe-t-il si l'un d'eux s'arrête ? »* Elle confie le sujet au directeur des systèmes d'information, Yann Kerbrat, et à la responsable des achats, Inès Roca. On les retrouvera à la fin de plusieurs parties, puis tout au long de la partie VII.

---

## Sommaire

- [Partie I — Comprendre la puissance numérique](01-partie-i-comprendre-la-puissance-numerique/index.md)
    - [Chapitre 1 — Ce que « souveraineté numérique » veut dire](01-partie-i-comprendre-la-puissance-numerique/01-chapitre-1-ce-que-souverainete-numerique-veut-dire.md)
    - [Chapitre 2 — Comment une dépendance devient un levier](01-partie-i-comprendre-la-puissance-numerique/02-chapitre-2-comment-une-dependance-devient-un-levie.md)
    - [Chapitre 3 — Une pile, et qui en tient chaque étage](01-partie-i-comprendre-la-puissance-numerique/03-chapitre-3-une-pile-et-qui-en-tient-chaque-etage.md)
    - [Chapitre 4 — La boîte à outils des États](01-partie-i-comprendre-la-puissance-numerique/04-chapitre-4-la-boite-a-outils-des-etats.md)
- [Partie II — La matière et les puces](02-partie-ii-la-matiere-et-les-puces/index.md)
    - [Chapitre 5 — De quoi est faite la chaîne d'une puce](02-partie-ii-la-matiere-et-les-puces/01-chapitre-5-de-quoi-est-faite-la-chaine-d-une-puce.md)
    - [Chapitre 6 — Taïwan, l'usine du monde](02-partie-ii-la-matiere-et-les-puces/02-chapitre-6-taiwan-l-usine-du-monde.md)
    - [Chapitre 7 — Les contrôles américains, de 2018 à 2027](02-partie-ii-la-matiere-et-les-puces/03-chapitre-7-les-controles-americains-de-2018-a-2027.md)
    - [Chapitre 8 — La réponse chinoise](02-partie-ii-la-matiere-et-les-puces/04-chapitre-8-la-reponse-chinoise.md)
    - [Chapitre 9 — Gallium, germanium, terres rares : le levier de Pékin](02-partie-ii-la-matiere-et-les-puces/05-chapitre-9-gallium-germanium-terres-rares-le-levie.md)
    - [Chapitre 10 — L'Europe des puces](02-partie-ii-la-matiere-et-les-puces/06-chapitre-10-l-europe-des-puces.md)
- [Partie III — Les réseaux](03-partie-iii-les-reseaux/index.md)
    - [Chapitre 11 — Les câbles sous-marins](03-partie-iii-les-reseaux/01-chapitre-11-les-cables-sous-marins.md)
    - [Chapitre 12 — Les satellites, ou la dépendance à un seul homme](03-partie-iii-les-reseaux/02-chapitre-12-les-satellites-ou-la-dependance-a-un-s.md)
    - [Chapitre 13 — Antennes, onduleurs, autobus](03-partie-iii-les-reseaux/03-chapitre-13-antennes-onduleurs-autobus.md)
    - [Chapitre 14 — Noms, adresses et routes : qui gouverne Internet ?](03-partie-iii-les-reseaux/04-chapitre-14-noms-adresses-et-routes-qui-gouverne-i.md)
- [Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/index.md)
    - [Chapitre 15 — Le cloud : louer l'ordinateur de quelqu'un d'autre](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/01-chapitre-15-le-cloud-louer-l-ordinateur-de-quelqu.md)
    - [Chapitre 16 — Quand la loi d'un pays suit ses entreprises](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/02-chapitre-16-quand-la-loi-d-un-pays-suit-ses-entrep.md)
    - [Chapitre 17 — L'interrupteur : sept coupures réelles](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/03-chapitre-17-l-interrupteur-sept-coupures-reelles.md)
    - [Chapitre 18 — Le logiciel libre, bien commun et sujet géopolitique](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/04-chapitre-18-le-logiciel-libre-bien-commun-et-sujet.md)
    - [Chapitre 19 — L'intelligence artificielle : calcul, modèles, accès](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/05-chapitre-19-l-intelligence-artificielle-calcul-mod.md)
    - [Chapitre 20 — Payer, s'identifier, signer](04-partie-iv-le-cloud-le-logiciel-l-ia-et-la-monnaie/06-chapitre-20-payer-s-identifier-signer.md)
- [Partie V — Ce que font les états](05-partie-v-ce-que-font-les-etats/index.md)
    - [Chapitre 21 — Les États-Unis : dominer par les entreprises](05-partie-v-ce-que-font-les-etats/01-chapitre-21-les-etats-unis-dominer-par-les-entrepr.md)
    - [Chapitre 22 — La Chine : bâtir l'intérieur, puis peser dehors](05-partie-v-ce-que-font-les-etats/02-chapitre-22-la-chine-batir-l-interieur-puis-peser.md)
    - [Chapitre 23 — D'autres voies : Russie, Inde, Japon, Golfe](05-partie-v-ce-que-font-les-etats/03-chapitre-23-d-autres-voies-russie-inde-japon-golfe.md)
    - [Chapitre 24 — L'Union européenne : du droit à l'industrie](05-partie-v-ce-que-font-les-etats/04-chapitre-24-l-union-europeenne-du-droit-a-l-indust.md)
    - [Chapitre 25 — La France : une doctrine, des trous](05-partie-v-ce-que-font-les-etats/05-chapitre-25-la-france-une-doctrine-des-trous.md)
- [Partie VI — Les normes et les traités](06-partie-vi-les-normes-et-les-traites/index.md)
    - [Chapitre 26 — La bataille des normes](06-partie-vi-les-normes-et-les-traites/01-chapitre-26-la-bataille-des-normes.md)
    - [Chapitre 27 — Traités, coutumes et listes](06-partie-vi-les-normes-et-les-traites/02-chapitre-27-traites-coutumes-et-listes.md)
- [Partie VII — Agir dans une organisation](07-partie-vii-agir-dans-une-organisation/index.md)
    - [Chapitre 28 — Cartographier ses dépendances](07-partie-vii-agir-dans-une-organisation/01-chapitre-28-cartographier-ses-dependances.md)
    - [Chapitre 29 — Évaluer le risque sans prophétie](07-partie-vii-agir-dans-une-organisation/02-chapitre-29-evaluer-le-risque-sans-prophetie.md)
    - [Chapitre 30 — Évaluer une offre : labels, échelles et façades](07-partie-vii-agir-dans-une-organisation/03-chapitre-30-evaluer-une-offre-labels-echelles-et-f.md)
    - [Chapitre 31 — Choisir un cloud, usage par usage](07-partie-vii-agir-dans-une-organisation/04-chapitre-31-choisir-un-cloud-usage-par-usage.md)
    - [Chapitre 32 — Le contrat : ce que l'on peut obtenir](07-partie-vii-agir-dans-une-organisation/05-chapitre-32-le-contrat-ce-que-l-on-peut-obtenir.md)
    - [Chapitre 33 — Le plan de sortie](07-partie-vii-agir-dans-une-organisation/06-chapitre-33-le-plan-de-sortie.md)
    - [Chapitre 34 — Tenir pendant la coupure](07-partie-vii-agir-dans-une-organisation/07-chapitre-34-tenir-pendant-la-coupure.md)
    - [Chapitre 35 — Acheter, former, payer le prix](07-partie-vii-agir-dans-une-organisation/08-chapitre-35-acheter-former-payer-le-prix.md)
    - [Chapitre 36 — Veiller et avancer : une feuille de route de douze mois](07-partie-vii-agir-dans-une-organisation/09-chapitre-36-veiller-et-avancer-une-feuille-de-rout.md)
- [Partie VIII — Regarder devant](08-partie-viii-regarder-devant.md)
    - [Chapitre 37 — Les rendez-vous de 2027](08-partie-viii-regarder-devant.md#chapitre-37-les-rendez-vous-de-2027)
    - [Chapitre 38 — Trois avenirs, et ce qu'ils ont en commun](08-partie-viii-regarder-devant.md#chapitre-38-trois-avenirs-et-ce-quils-ont-en-commun)
- [Annexes](09-annexes.md)
    - [Annexe A — Repères chronologiques](09-annexes.md#annexe-a-reperes-chronologiques)
    - [Annexe B — Qui tient quoi : l'aide-mémoire](09-annexes.md#annexe-b-qui-tient-quoi-laide-memoire)
    - [Annexe C — La fiche de dépendance](09-annexes.md#annexe-c-la-fiche-de-dependance)
    - [Annexe D — Questionnaire pour un fournisseur](09-annexes.md#annexe-d-questionnaire-pour-un-fournisseur)
    - [Annexe E — Clauses de départ](09-annexes.md#annexe-e-clauses-de-depart)
    - [Annexe F — Exercice sur table : « 8 h 10, lundi »](09-annexes.md#annexe-f-exercice-sur-table-8-h-10-lundi)
    - [Annexe G — Exercices](09-annexes.md#annexe-g-exercices)
    - [Annexe H — Glossaire](09-annexes.md#annexe-h-glossaire)
    - [Annexe I — Pour aller plus loin](09-annexes.md#annexe-i-pour-aller-plus-loin)
