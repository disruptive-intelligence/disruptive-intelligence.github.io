---
title: Chapitre 22 — Stratégies de disruption
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie V — Géopolitique, zones grises et disruption
  - index.md
---

## 22.1 Le « et alors ? » de la cartographie

Une cartographie d'écosystème qui reste descriptive est un exercice intellectuel intéressant mais pas opérationnel. La question « et alors ? » est : à quoi sert cette cartographie concrètement ? La réponse est l'identification des points de fragilité exploitables pour la disruption.

La cartographie révèle les dépendances critiques (quels nœuds sont indispensables), les points de concentration (quels nœuds servent beaucoup d'acteurs), et les liens de confiance (quelles relations maintiennent la cohésion). Ces trois informations permettent de concevoir des stratégies de disruption ciblées.

## 22.2 Disruption technique

La disruption technique vise l'infrastructure. Elle prend quatre formes, de la plus visible à la plus insidieuse.

La **saisie** de serveurs C2, de leak sites ou de forums est la plus connue, et suppose une coopération judiciaire internationale. La **copie silencieuse** la précède souvent : accéder à l'infrastructure, observer, puis frapper. Le FBI a ainsi passé des mois dans le réseau du groupe Hive et distribué ses clés de déchiffrement aux victimes avant de fermer le service, en janvier 2023.[^hive]

Le **détournement** (*sinkhole*) des domaines vers un serveur contrôlé coupe le malware et recense les machines infectées. L'**injection de méfiance**, enfin, consiste à montrer au groupe qu'il a été lu. L'opération Cronos a affiché sur le site même de LockBit le pseudonyme de ses affiliés.

L'efficacité de la disruption technique dépend de la centralisation de l'écosystème visé. Un écosystème centralisé (une plateforme unique dont dépendent tous les affiliés) est vulnérable : la saisie de l'infrastructure paralyse les opérations. Un écosystème décentralisé (type affiliés utilisant des services mutualisés) est résilient : les acteurs migrent rapidement vers des alternatives.

## 22.3 Disruption financière

La disruption financière vise les flux de valeur, et dispose de plusieurs leviers.

La **saisie de portefeuilles** est le plus spectaculaire. Le FBI a récupéré environ 2,3 millions de dollars de la rançon de Colonial Pipeline en 2021 ; l'affaire du Prince Group porte sur 15 milliards. Le **gel par l'émetteur** d'un stablecoin est plus rapide, mais dépend du bon vouloir d'une société privée.

Les **mixers** ont été fermés ou sanctionnés l'un après l'autre : ChipMixer et Sinbad en 2023, Cryptomixer en 2025. Tornado Cash, sanctionné en 2022, a été retiré de la liste américaine en mars 2025. Les **sanctions contre des plateformes et leurs réseaux** prennent le relais, avec 73 désignations liées aux cryptomonnaies en 2026 par les États-Unis, le Royaume-Uni et l'Union européenne, un record.[^trm-sanctions-3] Le gel des comptes de sociétés écrans et le ciblage des réseaux de mules complètent l'ensemble.

**Assécher la demande.** Le Royaume-Uni a annoncé le 3 décembre 2026 vouloir interdire le paiement de rançons aux organismes publics et aux opérateurs d'infrastructures critiques, et imposer un signalement aux entreprises privées moyennes et grandes. Ce n'est pas encore une loi.[^uk-rancon] Le pari : rendre la cible sans valeur. L'objection : la plupart des attaques sont opportunistes et ne trient pas leurs victimes à l'avance.

## 22.4 Disruption humaine

L'arrestation d'acteurs clés a un impact proportionnel à leur centralité dans l'écosystème. Arrêter un affilié remplaçable a un impact limité. Arrêter l'opérateur central a un impact majeur. La cartographie permet précisément de distinguer les deux — d'où son utilité opérationnelle.

Le retournement d'informateurs et la coopération de certains acteurs arrêtés permettent d'obtenir des informations de l'intérieur de l'écosystème. Les programmes de récompense (le Département d'État américain offre jusqu'à 10 millions de dollars, parfois 15, pour des informations sur les dirigeants de grands groupes) sont des incitations puissantes.

## 22.5 Disruption de la confiance

La forme de disruption la plus sous-estimée. La publication des échanges internes a précipité la fin de Conti (2022) puis de Black Basta (2025). La révélation de l'identité de LockBitSupp (mai 2024) a tué l'anonymat qui faisait son autorité, et rendu tout paiement à LockBit juridiquement risqué, puisqu'il est sous sanctions. Celle des opérateurs présumés de Lumma, publiée par des rivaux, a fait fuir ses clients.

![Page de saisie du marché Hansa, avec la mention « contrôlé depuis le 20 juin »](../../../../assets/cartographie-des-ecosystemes-cybercriminels-hansa-saisie.webp)

*La page affichée sur Hansa en juillet 2017. La phrase qui sème la méfiance : « contrôlé depuis le 20 juin ». La police gérait donc le marché en secret depuis un mois. Image : FBI, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hansa_market_seizure_notice.png), domaine public.*

La méfiance est l'arme la plus puissante contre un écosystème basé sur la confiance. Si les acteurs soupçonnent que leur forum est infiltré, que leur opérateur partage des informations avec les forces de l'ordre, ou que leurs communications sont surveillées, la coopération devient plus chère et plus lente. Elle ne s'arrête pas : après la saisie de RAMP, les acteurs ont resserré les entrées et reconstruit ailleurs.

## 22.6 Mesurer l'effet d'une disruption

Un communiqué compte des serveurs. L'analyste doit mesurer un effet, sur trois horizons.

| Horizon | Ce qu'on regarde | Piège |
|---|---|---|
| **Jours** | Services coupés, clés récupérées, arrestations | Confondre le nombre de domaines saisis avec l'impact |
| **Semaines** | Migration des affiliés, prix des accès et des logs, méfiance sur les forums | Les victimes publiées après l'opération peuvent dater d'avant |
| **Trimestres** | Part de marché, retour de la marque, coût pour les acteurs restants | Attribuer à l'opération une baisse saisonnière ou un déplacement |

Europol a fait l'exercice sur les réseaux criminels les plus menaçants : de 821 en 2024, on passe à 731 en 2026, dont 198 seulement figuraient déjà dans la première liste. Sortir de la liste ne veut pas dire être démantelé.[^europol-reseaux]

**Et l'entreprise, dans tout cela ?** Elle ne saisit pas de serveurs, mais elle peut : porter plainte vite, transmettre les adresses de paiement et les journaux, signaler les domaines aux registrars, partager ses observations avec le CERT-FR ou son CERT sectoriel, et couper les points de concentration dans son propre réseau (proxys résidentiels, outils d'administration à distance non autorisés, plages d'hébergeurs complaisants).

## 22.7 Fil rouge — NEXUS : recommandations de disruption

> **🔍 NEXUS — Épisode 21**
>
> L'analyse de l'écosystème identifie 3 points de fragilité exploitables.
>
> **Point 1 : L'hébergeur moldave.** Il héberge le C2, le panel PhantomCrypt, le blog de façade, et 15+ autres domaines malveillants. Sa déconnexion (par coopération judiciaire avec la Moldavie, pression sur le fournisseur d'upstream connectivity, ou notification au registrar) impacterait simultanément PhantomCrypt et d'autres opérations. Impact estimé : élevé. Faisabilité : modérée (la Moldavie coopère inégalement mais a un intérêt à démontrer sa bonne volonté européenne).
>
> **Point 2 : L'exchange Dubaï.** C'est le principal point de cash-out (65 % des flux). Une coopération judiciaire avec les EAU (via canal Interpol ou bilatéral) permettrait le gel des comptes et l'identification des titulaires. Impact estimé : élevé sur la chaîne financière. Faisabilité : difficile (la coopération des EAU est lente et politiquement sensible).
>
> **Point 3 : L'IAB ghost_access.** Il fournit au moins cinq affiliés RaaS identifiés. Son arrestation tarirait, pour un temps, l'approvisionnement en accès d'une partie de l'écosystème PhantomCrypt. Impact estimé : modéré (les affiliés trouveraient un autre IAB, mais avec un délai). Faisabilité : dépend de l'identification et de la localisation de l'acteur.

[^hive]: Département de la Justice, [perturbation du rançongiciel Hive](https://www.justice.gov/opa/pr/us-department-justice-disrupts-hive-ransomware-variant), 26 janvier 2023.
[^trm-sanctions-3]: TRM Labs, [sanctions crypto 2026](https://www.trmlabs.com/resources/blog/us-uk-and-eu-crypto-sanctions-designations-rose-70-in-2026-as-enforcement-moved-to-networks), décembre 2026.
[^uk-rancon]: Help Net Security, [le Royaume-Uni veut interdire le paiement de rançons](https://www.helpnetsecurity.com/2026/12/03/uk-ransomware-payments-ban/), 3 décembre 2026.
[^europol-reseaux]: Europol, [Blueprint of criminal opportunism](https://www.europol.europa.eu/publication-events/main-reports/blueprint-of-criminal-opportunism), juin 2026.

---
