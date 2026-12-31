---
title: Chapitre 39 — L'autonomie mobile
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIII — Les grandes convergences
  - index.md
---

Voitures, camions, trains, drones, navires : beaucoup de véhicules savent désormais se conduire seuls dans de bonnes conditions. Ce dossier étudie ce qui les sépare encore d'un usage banal. Il ne s'agit pas tant de conduire que de démontrer, à un assureur et à un régulateur, que l'on conduit assez bien.

## ① La capacité recherchée

**Formulation retenue.**

> **Confier un déplacement à un système, dans un environnement partagé avec des humains non prévenus, sans supervision continue — et pouvoir le démontrer à un tiers.**

**La dernière clause est le dossier entier.** La capacité technique existe et fonctionne en exploitation commerciale dans un domaine restreint. **Ce qui borne l'extension n'est pas de faire, c'est de démontrer.**

---

## ② Les briques nécessaires

| Couche | Entrées d'atlas |
|---|---|
| **Percevoir** | lidar (6) · radar imageur (6) · bandes infrarouges (5) · optronique (5) · détecteurs (5) · fusion (7) · capteurs inertiels (6) · GNSS (6) · navigation sans GNSS (6) · capteurs quantiques (7) |
| **Apprendre** | modèles du monde (13) · sim-to-real (13) · automatisation-agentivité-autonomie (12) |
| **Agir** | véhicules autonomes (17) · domaine de conception opérationnelle (17) · localisation et cartographie (17) · autres modes (17) · autonomie supervisée (16) |
| **Relier** | edge/on-device (25) · réseaux non terrestres (24) · communications dégradées (24) |
| **Vérifier** | architecture de sûreté (30) · détection de sortie de domaine (30) · vérification formelle (30) · dossiers de sûreté (30) · dégradation maîtrisée (30) |

**Vingt-six entrées** — la dépendance la plus large de l'atlas, et de loin.

---

## ③ Ce qui empêche encore

**Premier — la démonstration de sûreté opposable.** On ne peut pas énumérer les situations d'un système ouvert sur le monde. La vérification exhaustive étant impossible, il faut lui substituer une argumentation acceptée par une autorité — et cette argumentation a longtemps manqué de référentiel pour les systèmes apprenants. Un premier cadre international existe depuis l'été 2026 ; la dernière section en mesure la portée.

**Pourquoi rouler beaucoup ne suffit pas.** Un calcul statistique classique l'explique. Aux États-Unis, on compte de l'ordre d'un mort pour 100 millions de miles parcourus. Pour affirmer avec une bonne confiance qu'un véhicule fait au moins aussi bien, il faudrait donc parcourir environ 275 millions de miles sans aucun décès.[^f39-rand] Pour montrer qu'il fait nettement mieux, il en faudrait bien davantage. Et chaque modification importante du logiciel affaiblit la preuve déjà accumulée, puisque ce n'est plus tout à fait le même conducteur. La démonstration doit donc combiner plusieurs sortes d'arguments : conception, simulation, essais, surveillance en service.

**Deuxième — l'assurabilité.** Un assureur a besoin d'un historique de sinistres, d'une population comparable, de modes de défaillance caractérisés, d'une estimation du sinistre maximal et d'un cadre juridique stable. **Une technologie nouvelle ne fournit aucun des cinq.** Le volume 1 l'a établi : l'assurabilité est un meilleur indicateur avancé de déploiement que n'importe quelle annonce technique.

**Troisième — le ratio de supervision.** Un système supervisé à un opérateur pour un véhicule ne réduit pas le coût du travail : il le déplace. **C'est le paramètre qui décide de l'économie**, et il est presque jamais publié.

**Un exemple de calcul.** Un conducteur coûte, disons, 30 euros de l'heure. S'il est remplacé par un superviseur payé autant qui suit un seul véhicule, rien n'est économisé. S'il en suit dix, la supervision revient à 3 euros par véhicule et par heure. À quarante, elle descend sous un euro et cesse d'être le poste important ; le véhicule, le nettoyage, la recharge et l'entretien prennent la première place. Passer d'un à dix change tout. Passer de quarante à cent ne change presque plus rien.

**Quatrième — l'extension du domaine d'emploi.** Chaque nouvelle ville, chaque nouveau type de voie, chaque nouvelle condition météorologique exige une validation. **L'extension se fait par négociation locale, non par effet d'échelle.**

---

## ④ Le maillon le plus en retard

**La démonstration de sûreté opposable, et son corollaire l'assurabilité.**

**L'argument.** La capacité technique est démontrée : des services commerciaux sans conducteur fonctionnent. Ce qui n'existe pas est un **référentiel permettant de démontrer, une fois, qu'un système est acceptablement sûr dans une classe de conditions** — et de transposer cette démonstration ailleurs.

**Ce qui le prouve.** L'extension se fait ville par ville. Si le verrou était la perception ou la décision, une amélioration du système permettrait une extension générale. **Le fait que l'extension soit géographique et négociée indique que le verrou est institutionnel.**

**Position par rapport à la thèse du volume.** Les couches éponymes sont *agir* et *percevoir*, qui fournissent quinze des vingt-six entrées. Le maillon en retard est dans *vérifier*. **La thèse est vérifiée, et c'est le cas le plus net des six.**

---

## ⑤ Quel mur domine

**La défaillance silencieuse**, sous la forme de la sortie de domaine non détectée : un système qui ne sait pas qu'il est hors de ses conditions de validation continue d'agir avec la même assurance apparente.

**L'incertitude**, au sens de l'impossibilité de vérification exhaustive — ce qui n'est pas un défaut du système mais une propriété du problème.

---

## ⑥ Ce qui est en train de changer

**L'exploitation commerciale sans conducteur existe** dans un nombre limité de villes, avec un domaine d'emploi qui s'étend progressivement. C'est un fait, et il déplace la question.

**Les architectures de sûreté** — enveloppe vérifiable entourant un système apprenant — entrent progressivement dans les référentiels sectoriels.

**La notion de domaine de conception opérationnelle** se normalise, ce qui rend les revendications comparables.

**Le dossier de sûreté devient la pièce centrale de l'autorisation.** Le constructeur n'a plus seulement à passer une liste d'essais. Il doit exposer pourquoi son système est assez sûr, dans quelles conditions, avec quelles preuves et avec quelle surveillance après la mise en service.

**Ce qui n'a pas changé.** Le renouvellement du parc, qui borne toute transformation à l'échelle du parc quel que soit le succès sur le flux — le volume 1 l'a chiffré. Et l'expérience concrète d'une même démonstration acceptée par plusieurs pays, qui reste à constituer.

---

## ⑦ Ce que la convergence débloquerait

**Un transport dont le coût marginal ne comprend pas de conducteur** — ce qui change l'économie de la mobilité, de la logistique et de la desserte des zones peu denses.

**Mais borné par le parc.** Même une adoption totale sur les véhicules neufs mettrait plus d'une décennie à transformer le parc en circulation. **Le service de flotte n'a pas cette contrainte** — c'est pourquoi il précède et précédera le véhicule particulier.

---

## ⑧ Le verrou suivant

**Le renouvellement du parc et l'infrastructure de supervision.**

Si la sûreté se démontre et que l'assurabilité suit, la transformation reste bornée par deux choses : la durée de vie des véhicules en circulation — facteur cinq à dix entre part du flux et part du stock — et le **nombre d'opérateurs de supervision**, qui doit descendre sous un seuil pour que l'économie tienne.

---

## ⑨ La chronologie conditionnelle

```text
① si un référentiel de démonstration de sûreté applicable aux systèmes
   apprenants devient opposable dans une juridiction majeure
        → alors l'assurabilité devient traitable
          et le domaine d'emploi peut s'étendre par cadre et non par négociation

② si le ratio d'opérateurs de supervision descend sous un seuil économique
        → alors le renouvellement du parc devient limitant
          pour la transformation à l'échelle

③ si le référentiel n'apparaît pas
        → l'extension reste ville par ville, sans effet d'échelle,
          et l'économie reste celle d'un service local

④ si un accident majeur survient avant l'établissement du référentiel
        → durcissement des exigences, refermeture du domaine d'emploi,
          et report de plusieurs années
```


**L'étape ③ a décrit la situation jusqu'en 2026** et doit être lue comme une trajectoire possible, non comme un échec. La condition de l'étape ① vient d'être remplie sur le papier, sans avoir encore produit ses effets. **L'étape ④ n'est pas une prédiction** : c'est un mécanisme établi au volume 1, et il doit figurer parce qu'il est le plus probable des facteurs de rupture.

---

## ⑩ Signaux, non-signaux, réfutation

**Signaux informatifs.** La publication d'un **référentiel de certification** pour système apprenant. L'apparition d'une **offre d'assurance standardisée**. Le **ratio opérateurs par véhicule**, publié. L'extension à un **type de voie ou de condition** non couvert jusque-là.

**Signaux non informatifs.** Le nombre de kilomètres parcourus, sans le domaine d'emploi correspondant. Le nombre de villes, sans les conditions. Les levées de fonds. Les comparaisons d'accidentologie sans population de référence comparable.

**Ce qui réfuterait l'analyse.** Le nombre de domaines d'emploi cesse de croître, ce qui indiquerait un verrou technique et non institutionnel. Le ratio de supervision ne baisse pas malgré l'expérience. Ou bien un référentiel apparaît et l'extension ne suit pas — ce qui invaliderait l'identification du maillon.

---

## Le dossier relu à la fin de 2026

**Le référentiel est apparu.** Le 24 juin 2026, le forum compétent des Nations unies a adopté les premières règles mondiales pour les véhicules entièrement automatisés. Elles exigent un système de gestion de la sécurité audité, un dossier de sûreté, un enregistreur de données et un niveau au moins égal à celui d'un conducteur humain compétent.[^f39-onu] Leur entrée en vigueur était prévue pour la fin de juillet, avec l'objectif de valider une seule fois une plateforme pour plusieurs régions du monde.[^f39-ertico] C'est presque mot pour mot la condition ① de la chronologie. Il faut maintenant observer la suite, qui compte davantage : des autorités appliqueront-elles ce cadre de la même manière, et l'extension cessera-t-elle vraiment de se négocier ville par ville ?

**Un ordre de grandeur de la supervision est enfin connu.** En février 2026, sous la pression de parlementaires américains, Waymo a indiqué qu'environ 70 personnes étaient en service à un instant donné dans le monde pour assister ses véhicules à distance.[^f39-waymo] La flotte comptait alors près de 3 000 voitures.[^f39-techcrunch] Cela donne une personne pour une quarantaine de véhicules. Ce rapport doit être lu prudemment. Tous les véhicules ne roulent pas en même temps, l'entreprise précise que ces agents répondent à des questions sans conduire, et les équipes de terrain ne sont pas comptées. Il suffit pourtant à montrer que le troisième verrou est largement desserré pour ce service. Le chiffre n'est pas venu spontanément : il a fallu une enquête publique pour l'obtenir.

**L'extension bute encore sur des situations locales.** Waymo annonce plus de 7 000 véhicules dans 15 villes à la fin de l'année.[^f39-bilan] En novembre, la Californie lui a interdit toutes les autoroutes de l'État après des incursions répétées dans des zones de travaux.[^f39-californie] Un an plus tôt, une panne de courant à San Francisco avait immobilisé une partie de sa flotte, pourtant conçue pour traiter un feu éteint.[^f39-panne] Le maillon désigné par ce dossier, la démonstration, n'est donc pas purement administratif. Ces événements montrent de vraies situations que la démonstration n'avait pas couvertes.

**L'assurance envoie un signal contrasté.** Aux États-Unis, l'organisme qui rédige les contrats types du secteur a introduit des clauses permettant d'exclure les dommages liés à l'IA générative, et les assureurs s'y intéressent de plus en plus.[^f39-assurance] Ces clauses ne visent pas directement les véhicules. Elles indiquent néanmoins que, devant un risque mal connu, le premier réflexe du secteur est de se retirer. L'offre standardisée que ce dossier attend comme signal n'est pas là.

**Bilan.** Des trois grandeurs que le dossier jugeait décisives, une a été publiée, une a reçu un cadre et la troisième, l'assurance, recule. L'analyse tient, mais elle a changé de phase. On ne se demande plus si une démonstration est possible. On va découvrir ce qu'elle vaut.

[^f39-rand]: RAND, [combien de miles pour démontrer la sûreté d'un véhicule autonome](https://www.rand.org/pubs/research_reports/RR1478.html), 2016.
[^f39-onu]: ONU Info, [les premières règles mondiales pour les véhicules sans conducteur](https://news.un.org/en/story/2026/06/1167797), juin 2026.
[^f39-ertico]: ERTICO, [ce que contient le règlement mondial](https://ertico.com/unece-adopts-first-ever-global-rules-allowing-fully-autonomous-vehicles), juin 2026.
[^f39-waymo]: Waymo, [le rôle de l'assistance à distance](https://waymo.com/blog/shorts/advice-not-control-the-role-of-remote-assistance/), 17 février 2026.
[^f39-techcrunch]: TechCrunch, [Waymo présente sa défense](https://www.techcrunch.com/2026/02/22/techcrunch-mobility-waymo-makes-its-defense/), février 2026.
[^f39-bilan]: Waymo, [bilan de l'année 2026](https://waymo.com/blog/2026/12/2026-year-in-review/), décembre 2026.
[^f39-californie]: The Robot Report, [la Californie interdit les autoroutes à Waymo](https://www.therobotreport.com/california-dmv-bars-waymo-avs-from-operating-on-the-states-freeways/), novembre 2026.
[^f39-panne]: TechCrunch, [les robotaxis immobilisés pendant une panne de courant](https://techcrunch.com/2025/12/21/waymo-suspends-service-in-san-francisco-as-robotaxis-stall-during-blackout/), décembre 2025.
[^f39-assurance]: Insurance Journal, [l'intérêt croissant des assureurs pour les exclusions liées à l'IA](https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm), août 2026.

---
