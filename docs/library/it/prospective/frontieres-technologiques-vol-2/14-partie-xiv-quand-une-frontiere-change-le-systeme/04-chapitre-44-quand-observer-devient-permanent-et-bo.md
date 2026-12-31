---
title: Chapitre 44 — Quand observer devient permanent et bon marché
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIV — Quand une frontière change le système
  - index.md
---

Satellites, caméras, compteurs, téléphones : observer un lieu en continu était un luxe, c'est devenu courant. Ce chapitre montre que l'on collecte aujourd'hui bien plus que l'on ne peut regarder. La question difficile devient : qui interprète, et qui agit ?

## ① Ce qui devient abondant

**L'observation exploitable** — c'est-à-dire non pas la captation, mais la captation **suivie d'une lecture**.

**La distinction est tout le chapitre.** Enregistrer est bon marché depuis longtemps : les caméras, les journaux d'accès, les images satellitaires, les relevés de capteurs s'accumulent depuis des décennies. **Le coût dominant a longtemps été celui du regard plutôt que celui du capteur** — quelqu'un devait regarder, comparer, indexer. Une archive que personne n'examine n'a d'effet sur rien.

**C'est ce coût-là qui s'effondre.** L'interprétation automatique de flux — images, sons, séquences, mesures — transforme des archives dormantes en matière consultable. Le chapitre 42 traitait de l'effondrement du coût de production du vraisemblable ; **celui-ci traite de l'effondrement symétrique du coût de lecture du réel.**

**Trois mouvements le rendent possible en même temps**, et aucun ne suffit seul : des capteurs issus des chaînes grand public, dont le prix suit des volumes qui ne sont pas les leurs ; des porteurs accessibles, dont les constellations en orbite basse sont le cas le plus visible ; et une capacité d'interprétation générique, qui n'exige plus un modèle par cas d'usage.

**Précision nécessaire.** Observer davantage ne signifie pas savoir davantage. **Une détection n'est pas un fait**, et le mouvement ③ y revient — c'est le point où ce chapitre se sépare le plus nettement de son récit.

---

## ② Ce qui devient rare

**La non-observation par défaut.**

**Le mécanisme, et il est simple.** Ce qui n'était pas observé ne l'était pas par décision, mais par coût : personne n'avait les moyens de regarder partout, tout le temps, ni de relire trois ans d'enregistrements pour y chercher une occurrence. **Cette protection n'était pas un droit, c'était une contrainte économique** — et elle disparaît sans qu'aucune règle n'ait changé.

**La conséquence la moins intuitive est rétroactive.** Ce qui a été capté hier devient lisible aujourd'hui. Une collecte décidée à une époque où son exploitation était impraticable produit ses effets des années plus tard, sans nouvelle décision.

**Un exemple très ordinaire.** Un immeuble conserve depuis des années les images de son entrée, pour retrouver l'auteur d'un éventuel vol. Personne ne les regarde. Un logiciel installé plus tard permet de demander : « à quelle heure rentre cette personne, et avec qui ? » La caméra est la même, les images aussi. Les habitants avaient accepté une porte filmée. Ils se retrouvent avec un registre de leur vie privée, sans qu'aucune nouvelle caméra ait été posée ni qu'aucune réunion ait été tenue.

**La qualification devient le goulet.** Une détection automatique est une hypothèse assortie d'un taux d'erreur, souvent inconnu hors du domaine où elle a été évaluée — l'entrée *détection de sortie de domaine* du chapitre 30 en donne le mécanisme. **Transformer une détection en élément opposable suppose un étalonnage, une traçabilité, une contradiction possible** : c'est un travail humain et procédural qui n'a pas changé de coût.

**Un calcul que tout le monde devrait connaître.** Un système repère une personne recherchée parmi 100 000 passants. Il se trompe une fois sur mille, ce qui paraît excellent. Il déclenche donc environ 100 fausses alertes, pour une seule personne réellement recherchée, si elle est là. Une alerte prise au hasard a environ une chance sur cent d'être juste. Le système n'est pas mauvais. C'est la rareté de ce que l'on cherche qui produit ce résultat. Annoncer « 99,9 % de fiabilité » sans donner la taille de la foule est donc une information incomplète.

**Et la position d'observateur indépendant devient rare.** Observer à grande échelle suppose un parc, un porteur, du calcul et de la donnée d'entraînement — donc du capital fixe. **La capacité d'observation se concentre chez ceux qui peuvent financer l'installation**, et le dossier 37 a établi que le même mécanisme joue sur l'observation scientifique instrumentée : ce qui devient rare n'est pas l'information, c'est **la capacité de produire une observation qu'on ne tient de personne.**

> **Note de traitement dual.** Le déplacement décrit ici concerne aussi les usages de défense, où il porte le nom d'*économie de l'attrition* : lorsque détecter et engager des plateformes consommables devient peu coûteux, le rapport entre le coût de ce qui est engagé et le coût de ce qu'il oblige à protéger se déforme. **Ce volume traite ce point au niveau économique, industriel, doctrinal et de gouvernance uniquement**, conformément à la règle appliquée aux chapitres 16 et 17, et ne fournit aucun élément d'emploi.

---

## ③ Ce qui ne change pas

**La physique de la mesure.** Un capteur reste borné par la distance, l'ouverture, l'atmosphère, l'occultation et le compromis entre champ et résolution — le chapitre 5 l'a établi bande par bande. **Aucune quantité d'interprétation ne fait voir ce qui n'a pas été capté**, et le SAR, qui traverse la couverture nuageuse, n'échappe pas à ses propres limites.

**La couverture reste un budget.** Observer en continu suppose de l'énergie, de la bande passante, du stockage et — depuis l'espace — des créneaux de revisite fixés par l'orbite. **L'observation permanente est une propriété locale, jamais globale** : elle est obtenue là où on a payé pour l'obtenir.

**Le coût d'établissement d'un fait**, déjà rencontré au chapitre 42 et inchangé ici sous une autre forme. Une observation n'est pas une preuve : il faut établir qu'elle porte sur ce qu'on croit, qu'elle n'a pas été altérée, qu'elle est reproductible. **L'abondance d'observations ne produit aucune abondance de faits établis.**

**Le nombre d'alertes traitables par jour.** Une détection sans destinataire capable d'agir ne produit rien. **Le maillon humain en aval se met beaucoup moins bien à l'échelle que la détection**, et la Partie XIII a montré que le coût complet d'exploitation par capteur, non le prix du capteur, décide des déploiements.

**Et l'impossibilité d'observer une intention.** On observe des comportements. L'écart entre ce qui est observé et ce qui est inféré ne se réduit par aucun progrès de capteur — **c'est une limite de nature, pas de performance.**

---

## ④ Le rythme imposé

**Immédiat du côté de l'exploitation.** Améliorer l'interprétation peut s'appuyer sur un parc existant, sans chantier ni déploiement nouveau : cela s'applique aux flux déjà collectés, et rétroactivement aux archives. **C'est la temporalité la plus rapide de toute la Partie XIV.**

**Moyen du côté du parc.** Les capteurs se renouvellent au rythme des équipements qui les portent. Le spatial fait exception dans un sens inattendu : la durée de vie courte des satellites en orbite basse rend le renouvellement **plus** rapide que celui des infrastructures terrestres.

**Lent du côté du cadre.** Recevabilité d'une détection automatique, régimes de conservation, obligations de journalisation : ces règles évoluent par jurisprudence et par crise, sur des décennies.

**L'asymétrie propre à ce chapitre est la rétroactivité.** Dans les autres transformations de cette partie, une capacité nouvelle agit sur l'avenir. Ici, **elle agit aussi sur le passé déjà enregistré** — ce qui rend toute décision de collecte plus engageante qu'elle n'en a l'air au moment où elle est prise.

---

## ⑤ Les positions en présence

**Sur la vie privée, trois positions sérieuses**, et leurs hypothèses ne sont pas du même ordre.

**Réguler l'usage plutôt que la collecte.** Argument : interdire la collecte est inapplicable et prive d'usages légitimes ; ce qui compte est ce qu'on en fait. **Hypothèse sous-jacente** : l'usage est auditable *a posteriori*, donc l'auditabilité technique existe et l'auditeur a les moyens.

**Réguler la collecte elle-même.** Argument : une donnée conservée finit par être exploitée, et la rétroactivité rend l'engagement d'usage non tenable dans la durée. **Hypothèse sous-jacente** : la limitation à la source est vérifiable, ce qui est plus facile pour un parc déclaré que pour un capteur diffus.

**Tenir que la régulation nationale est structurellement insuffisante.** Argument : l'observation depuis l'espace ignore les frontières et l'exploitation peut être délocalisée. **Hypothèse sous-jacente** : les points de contrôle utiles sont l'accès au marché et l'accès à la donnée, non l'acte d'observer.

**Sur l'effet en matière de sécurité**, le débat est empirique et le niveau de preuve est déséquilibré — il faut le dire plutôt que de fabriquer une symétrie. **Que le coût de l'observation ait chuté est documenté et mesurable.** Que l'observation généralisée réduise le risque ne l'est pas : les évaluations disponibles sont contextuelles, difficilement transférables, et les effets de déplacement y sont mal capturés.

**Sur le versant doctrinal**, une position tient que la transparence du champ d'observation renforce ce qui défend, puisque détecter précède tout ; une autre tient qu'elle avantage ce qui est nombreux et peu coûteux, puisque ce qui est vu doit être protégé et que la protection est chère. **Les deux se réclament du même constat** — l'observation devient bon marché — et divergent sur la grandeur qui décide, ce qui est la signature d'un désaccord de rythme et non de fait.

---

## ⑥ Ce qu'il faudrait observer

**Le coût complet d'exploitation par capteur et par an**, publié par un exploitant. **C'est le signal décisif** — la Partie XIII avait déjà noté qu'il n'est presque jamais publié.

**La part des flux réellement exploités automatiquement**, à distinguer de la part collectée : c'est le seul indicateur qui mesure l'abondance décrite au mouvement ①.

**La recevabilité d'une détection automatique** comme élément de preuve dans les procédures, et les conditions posées à cette recevabilité — étalonnage, journalisation, contradiction.

**L'accès commercial à de l'imagerie récente** pour des acteurs sans capacité propre : la diffusion se lit là, bien mieux que dans les résolutions annoncées.

**Signaux non informatifs.** La résolution annoncée d'un capteur ou d'un satellite. Le nombre de satellites lancés. Les performances de détection sur jeux de données publics, dont le chapitre 30 a montré qu'elles ne prédisent pas le comportement hors domaine.

---

## Le chapitre relu à la fin de 2026

**Les capteurs existent, et c'est leur lecture qui change.** La proposition d'expérimenter la reconnaissance faciale dans les transports franciliens en donne l'exemple le plus direct.[^f44-transports] Le débat ne porte pas sur l'installation de caméras, déjà nombreuses. Il porte sur le droit d'en tirer un nom. C'est exactement le déplacement annoncé par ce chapitre, et il montre que les règles sur la collecte et celles sur l'usage répondent à deux questions différentes.

**Le ciel devient plus lisible pour des clients privés.** Des entreprises proposent des images radar d'une finesse longtemps réservée aux États, avec 16 centimètres chez l'une et 5 centimètres annoncés pour 2028 chez une autre.[^f44-radar] Ces satellites voient la nuit et à travers les nuages. Un accident industriel, une déforestation ou un mouvement de troupes deviennent plus difficiles à nier. En même temps, les accès peuvent être coupés ou retardés par le fournisseur ou par son gouvernement. L'observateur indépendant décrit plus haut l'est donc rarement tout à fait.

**On observe aussi à partir d'objets que l'on ne pensait pas être des capteurs.** Une montre ordinaire repère des signes d'hypertension grâce à un nouveau traitement de ses mesures habituelles.[^f44-montre] Des armées ont restreint l'accès de certaines voitures à leurs sites en raison des caméras embarquées.[^f44-voitures] Dans les deux cas, l'objet a été acheté pour un usage et parle désormais d'autre chose. Demander « que mesure cet appareil ? » ne suffit plus. Il faut demander « que pourrait-on déduire un jour de ce qu'il mesure ? ».

**La réponse prudente est de conserver moins.** La rétroactivité est la vraie nouveauté du chapitre, et elle conduit à une règle simple : ce qui n'a pas été gardé ne pourra pas être relu par un outil que l'on n'imagine pas encore. Une durée de conservation courte, réellement appliquée et vérifiée, protège mieux qu'une promesse sur les usages futurs. Elle a aussi un prix, puisqu'elle prive d'une archive qui aurait pu servir à la recherche ou à la justice. C'est un choix, et il se prend au moment de l'enregistrement.

[^f44-transports]: Clubic, [la reconnaissance faciale envisagée dans les transports franciliens](https://www.clubic.com/actualite-641338-valerie-pecresse-veut-tester-la-reconnaissance-faciale-dans-les-transports-a-paris.html), novembre 2026.
[^f44-radar]: Breaking Defense, [des images radar commerciales de plus en plus fines](https://breakingdefense.com/2026/11/umbra-iceye-tout-higher-resolution-radar-imaging-with-new-satellites/), novembre 2026.
[^f44-montre]: The Decoder, [repérer l'hypertension avec une montre ordinaire](https://the-decoder.com/googles-ai-detects-high-blood-pressure-from-a-regular-smartwatch-without-a-cuff/), 2026.
[^f44-voitures]: Spécial Défense, [des armées se protègent des caméras embarquées dans les voitures](https://specialdefense.over-blog.com/2026/11/les-voitures-chinoises-peuvent-elles-servir-d-outils-d-espionnage-grace-a-leurs-cameras-embarquees-plusieurs-armees-dont-celles-des-etats-unis-du-royaume-uni-d-israel-et-de-la-norvege-ont-pris-des-mesures-de-protection.html), novembre 2026.

---
