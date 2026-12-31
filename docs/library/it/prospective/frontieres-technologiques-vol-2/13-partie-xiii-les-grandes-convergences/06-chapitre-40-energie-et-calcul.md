---
title: Chapitre 40 — Énergie et calcul
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIII — Les grandes convergences
  - index.md
---

Chaque réponse d'une intelligence artificielle consomme de l'électricité, et les centres de calcul en réclament autant que des villes. On construit un tel centre en deux ans. La ligne électrique qui doit l'alimenter en demande parfois dix. Ce dossier suit les conséquences de ce décalage.

## ① La capacité recherchée

**Ce dossier ne vise pas une capacité mais une question.**

> **Qu'est-ce qui borne réellement la croissance de la capacité de calcul — et le calcul devient-il contraint par l'énergie avant de l'être par les transistors ?**

**Pourquoi ce dossier existe.** Parce que c'est la seule convergence de la partie où **les deux couches en amont de tout l'atlas se rencontrent**, et parce que la réponse détermine des décisions d'implantation, d'investissement et de politique publique.

---

## ② Les briques nécessaires

| Couche | Entrées d'atlas |
|---|---|
| **Calculer** | accélérateurs (8) · chiplets et assemblage (8) · mémoires à forte bande passante (8) · compute-in-memory (8) · calcul faible précision (8) · photonique intégrée (9) · calcul photonique (9) |
| **Alimenter** | réseaux électriques pilotés (23) · raccordement et files d'attente (23) · électronique de puissance (23) · petits réacteurs modulaires (22) |
| **Relier** | edge/on-device/embarqué (25) · continuum cloud-edge (25) |
| **Fabriquer** | semi-conducteurs à grand gap (19) · matériaux critiques (19) |

**Quinze entrées**, et la chaîne qu'elles forment est le sujet du dossier.

---

## ③ Ce qui empêche encore — la chaîne de goulets

**Ce dossier est le seul dont le verrou se lit comme une chaîne**, et le volume 1 en avait établi le mécanisme sans pouvoir l'observer sur un cas ouvert.

```text
   ① capacité de calcul par puce
        ↓  largement améliorée par la spécialisation et l'assemblage
   ② accès mémoire et bande passante
        ↓  attaqué par l'empilement, le calcul en mémoire, la faible précision
   ③ énergie consommée et densité de puissance
        ↓  attaqué par la spécialisation et les semi-conducteurs à grand gap
   ④ évacuation de la chaleur
        ↓  attaqué par le refroidissement liquide
   ⑤ raccordement électrique du site
        ↓  procédures, files d'attente, délais en années
   ⑥ fabrication d'équipements de réseau
        ↓  transformateurs, postes, lignes — carnets en années
```


**Chaque étage a été le goulet dominant, a été partiellement traité, et a révélé le suivant.** C'est le principe P8 du volume 1, observé sur une chaîne complète et documentée.

**Suivons un watt pour comprendre la chaîne.** Une centrale envoie de l'électricité sur le réseau. Un transformateur en abaisse la tension à l'entrée du site. Elle est convertie plusieurs fois avant d'atteindre la puce, et chaque conversion en perd un peu. La puce en utilise une part pour calculer et une autre, souvent plus grande, pour aller chercher des données en mémoire. Tout finit en chaleur, qu'il faut pomper dehors, ce qui consomme encore de l'électricité. Un défaut à n'importe quel endroit de ce parcours suffit à immobiliser l'ensemble : une puce sans mémoire, une baie sans refroidissement et un bâtiment sans transformateur produisent exactement le même calcul, c'est-à-dire aucun.

**La chaîne n'est pas à sens unique.** Le schéma pourrait laisser croire qu'un étage traité l'est pour toujours. Il n'en est rien. Si la demande grandit plus vite que les usines, un étage ancien redevient limitant. La bonne question n'est donc pas « où en est-on dans la liste ? », mais « quel étage manque aujourd'hui, à cet endroit, pour ce projet ? ».

---

## ④ Le maillon le plus en retard

**Le raccordement électrique et les délais d'équipement de réseau.**

**L'argument, et il est arithmétique.** Construire un bâtiment de calcul se compte en mois ; obtenir la puissance se compte en années — sept à dix dans plusieurs marchés développés, jusqu'à une décennie dans certains pôles. **Le rapport des durées est de un à quatre.**

**Une illustration par le calendrier.** Un bâtiment demande deux ans de travaux, un raccordement en demande huit. Une équipe brillante réduit la durée des travaux à un an. La mise en service n'avance pas d'un seul jour, puisque le bâtiment attend désormais sept ans au lieu de six. Pire, les puces commandées trop tôt vieillissent dans des cartons. Commencer par le raccordement est moins valorisant, mais c'est la seule étape qui déplace la date.

**Et une file d'attente n'est pas une capacité.** Sur l'ensemble des demandes de raccordement déposées aux États-Unis entre 2000 et 2019, une petite minorité avait atteint l'exploitation commerciale, l'essentiel ayant été retiré. **Confondre un carnet de projets annoncés avec une capacité future est une erreur d'échelon de preuve.**

**Ce que le dossier doit démontrer.** Une amélioration de l'efficacité par opération **ne change pas le calendrier d'un projet dont le raccordement est attendu dans plusieurs années**. C'est la démonstration la plus nette de tout le volume que le verrou n'est pas dans la couche où l'attention se porte.

**Position par rapport à la thèse.** Les couches éponymes sont *calculer* et *alimenter* ; le maillon en retard est **industriel et institutionnel** — procédure administrative et carnet de commandes de transformateurs. **La thèse est vérifiée.**

---

**Le cas de l'efficacité mérite un calcul.** Une nouvelle génération de puces divise par trois l'énergie d'un calcul. Si l'usage double, la consommation totale baisse d'un tiers. S'il triple, elle reste stable. S'il est multiplié par six, elle double, alors même que chaque calcul est devenu trois fois plus sobre. Les deux affirmations « l'IA devient plus efficace » et « l'IA consomme de plus en plus » peuvent donc être vraies en même temps. Seul le produit des deux renseigne sur le réseau.

## ⑤ Quel mur domine

**La dissipation.** Un centre de calcul transforme la quasi-totalité de son électricité en chaleur — le résultat d'un calcul ne pèse rien et n'emporte aucune énergie. **La densité de puissance évacuable borne ce qu'on peut faire fonctionner**, à l'échelle de la puce comme à celle du bâtiment.

**Le coût du déplacement**, au sens de la bande passante mémoire à l'inférence : c'est l'étage ② de la chaîne, et il reste actif.

---

## ⑥ Ce qui est en train de changer

**L'assemblage avancé** est devenu le principal levier de performance, davantage que la réduction des dimensions.

**Le refroidissement liquide** se généralise, imposé par la densité de puissance par baie — ce n'est pas un raffinement mais un changement de nature de l'installation.

**Les contrats d'approvisionnement électrique dédiés** apparaissent, y compris avec des moyens de production construits pour l'usage.

**Ce qui n'a pas changé.** Les délais de raccordement. Les carnets de commandes des fabricants de transformateurs. Et l'énergie d'un accès à une mémoire externe.

---

## ⑦ Ce que la convergence débloquerait

**Rien de spectaculaire, et c'est le point.** Si le raccordement se desserrait, la capacité de calcul croîtrait au rythme de la production de composants — c'est-à-dire au rythme qu'elle aurait dû suivre.

**La conséquence intéressante est ailleurs, et elle est géographique.** Si le raccordement reste le verrou, **la localisation du calcul suit la disponibilité électrique et non la demande**. Les installations se déplacent vers les zones où la puissance est disponible et raccordable, indépendamment de la proximité des utilisateurs — sauf pour les charges sensibles à la latence, qui restent contraintes.

**C'est une prédiction de déplacement, pas de ralentissement**, et c'est ce que ce dossier apporte au-delà du volume 1.

---

## ⑧ Le verrou suivant

**La production d'équipements de réseau et la disponibilité de matériaux.**

Si les procédures s'accélèrent, le goulet devient industriel : transformateurs, postes, câbles, et les matériaux qu'ils consomment — cuivre notamment, dont l'offre minière ne répond pas avant quinze ans.

**Et un verrou de troisième ordre.** Si la capacité de réseau croît, le goulet devient la **production d'électricité pilotable disponible localement**, ce qui renvoie au chapitre 22.

---

## ⑨ La chronologie conditionnelle

```text
① si les procédures de raccordement se raccourcissent significativement
        → alors la fabrication d'équipements de réseau devient limitante

② si cette capacité industrielle croît
        → alors la production d'électricité pilotable disponible localement
          devient limitante

③ si aucun des trois ne se débloque
        → la localisation du calcul suit la disponibilité électrique,
          et non la demande

④ si l'efficacité énergétique par unité de travail utile progresse
   plus vite que la demande
        → la contrainte se desserre sans que rien ne soit débloqué
```


**L'étape ④ est la seule qui échappe à la chaîne**, et elle dépend d'un effet rebond : si le coût de l'unité de travail baisse et que la demande n'est pas saturée, l'usage augmente et absorbe le gain. **La question est celle de la saturation, et elle n'est pas tranchée.**

---

## ⑩ Signaux, non-signaux, réfutation

**Signaux informatifs.** Les **délais de raccordement publiés par zone**, et leur évolution. Les **carnets de commandes des fabricants de transformateurs**. L'**efficacité énergétique par unité de travail utile** — non par opération, qui ne dit rien du système. Et les **contrats d'approvisionnement dédiés**, qui indiquent que les acteurs contournent le réseau plutôt que de l'attendre.

**Signaux non informatifs.** La puissance de calcul par puce. Les annonces de capacité en construction, qui sont des files d'attente. Les records d'efficacité sur des charges de référence.

**Ce qui réfuterait l'analyse.** Les délais de raccordement baissent nettement dans un marché majeur. La demande de calcul sature. Ou bien l'efficacité progresse assez vite pour que la demande électrique se stabilise — ce qui invaliderait la chaîne entière.

---

## Le dossier relu à la fin de 2026

**Le raccordement est resté le sujet central.** Au Texas, 344 grands projets réclamaient en décembre 180 gigawatts, près du double du record de consommation de l'État. Le gestionnaire du réseau juge improbable que tout soit construit, et il étudie désormais les demandes par lots.[^f40-ercot] En Grande-Bretagne, une réforme a retiré plus de 300 gigawatts de la file d'attente.[^f40-neso] Des opérateurs de centres de calcul y renoncent pourtant à s'installer, faute de raccordement dans un délai acceptable.[^f40-lemonde] Ces deux pays confirment la phrase du dossier : une file d'attente n'est pas une capacité. Le cas britannique ajoute que la vider n'en crée pas non plus.

**L'étage ⑥ est devenu visible.** L'attente de certains transformateurs atteint quatre ans aux États-Unis.[^f40-transfo] Le verrou que la section ⑧ présentait comme le suivant est donc déjà actif, en même temps que le précédent.

**L'étage ② est redevenu limitant, et le dossier ne l'avait pas prévu.** Micron et Samsung annoncent une pénurie de mémoire au moins jusqu'en 2028.[^f40-memoire] En Chine, Huawei demanderait à certains clients de se procurer eux-mêmes la mémoire de leurs accélérateurs.[^f40-hbm] Un site déjà raccordé peut ainsi attendre des composants, alors qu'un autre, bien équipé, attend l'électricité. C'est la correction la plus importante à apporter à ce chapitre. Le maillon le plus en retard dépend du lieu et du client, et l'affirmation selon laquelle l'électricité domine partout serait aujourd'hui trop simple.

**Les réponses se multiplient à plusieurs étages.** L'alimentation des baies en 800 volts passe des démonstrations aux contrats.[^f40-800] AMD a racheté une entreprise qui grave un modèle directement dans le silicium, pour réduire les allers-retours vers la mémoire.[^f40-taalas] Certains exploitants acceptent d'effacer une partie de leur consommation en échange d'un raccordement plus rapide. D'autres cherchent de la place en dehors de la Terre : Google a fait fonctionner un petit modèle en orbite, sans que rien ne soit démontré sur le coût ou sur l'évacuation de la chaleur à grande échelle.[^f40-orbite]

**L'étape ③ se vérifie sur la carte.** En France, la concertation porte sur un seul centre de calcul de 1,2 gigawatt dans l'Indre, loin des grandes métropoles.[^f40-indre] C'est plus que la puissance d'un réacteur nucléaire de 900 mégawatts. La localisation suit donc bien l'électricité disponible. Pour les territoires concernés, la question devient concrète : quelle part du réseau, de l'eau et du foncier réserver à cet usage, et avec quelles contreparties ?

[^f40-ercot]: ActuIA, [le réseau texan et les grands projets](https://www.actuia.com/actualite/le-reseau-texan-ecarte-18-grands-projets-apres-laudit-des-centres-de-donnees/), décembre 2026.
[^f40-neso]: NESO, [les résultats de la réforme des raccordements](https://www.neso.energy/industry-information/connections-reform/connections-reform-results), 2025.
[^f40-lemonde]: Le Monde, [le réseau britannique peine à alimenter les centres de données](https://www.lemonde.fr/economie/article/2026/12/12/vetuste-et-surcharge-le-reseau-electrique-britannique-peine-a-alimenter-les-centres-de-donnees_6821127_3234.html), décembre 2026.
[^f40-transfo]: PV Magazine USA, [quatre ans d'attente pour certains transformateurs](https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market-faces-severe-supply-constraints-as-lead-times-extend-to-four-years/), mai 2026.
[^f40-memoire]: Ars Technica, [la pénurie de mémoire s'aggrave](https://arstechnica.com/information-technology/2026/10/memory-supplies-are-only-getting-tighter-micron-ceo-says/), octobre 2026.
[^f40-hbm]: The Decoder, [Huawei et la mémoire de ses accélérateurs](https://the-decoder.com/huawei-tells-customers-to-find-their-own-ai-chip-memory-effectively-outsourcing-procurement-to-the-black-market/), 2026.
[^f40-800]: Wolfspeed, [l'alimentation des centres de calcul en 800 volts](https://www.wolfspeed.com/company/news-events/news/wolfspeed-and-liteon-partner-to-support-hyperscale-ai-data-center-deployments-with-800-vdc-power-solutions/), août 2026.
[^f40-taalas]: LeMagIT, [AMD rachète Taalas](https://www.lemagit.fr/actualites/366655133/Puces-IA-AMD-consolide-son-offre-avec-les-puces-de-Taalas), 2026.
[^f40-orbite]: Numerama, [les puces de Google répondent depuis l'orbite](https://www.numerama.com/tech/2365065-google-envoie-un-prompt-a-ses-puces-dia-dans-lespace-elles-ont-repondu.html), octobre 2026.
[^f40-indre]: Next, [le projet de centre de calcul dans l'Indre](https://next.ink/265780/google-precise-les-contours-de-son-datacenter-a-10-milliards-de-dollars-dans-lindre/), 2026.

---
