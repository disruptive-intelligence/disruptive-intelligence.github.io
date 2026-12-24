---
title: 'Chapitre 79 — ACH : Analysis of Competing Hypotheses'
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XI — Analyse structurée, cotation et raisonnement
  - index.md
---

## 79.1 Méthode Heuer

L'**ACH** (Analysis of Competing Hypotheses) a été développée par **Richards Heuer** (CIA, années 1970-80, publié 1999 dans « Psychology of Intelligence Analysis »).

**Idée centrale.** L'esprit humain cherche naturellement à **confirmer** une hypothèse plutôt qu'à la **réfuter** (biais de confirmation). L'ACH inverse cette tendance : on cherche à **infirmer** les hypothèses.

**Méthode.** Lister hypothèses concurrentes, lister évidences, marquer pour chaque élément s'il est compatible, incompatible ou neutre avec chaque hypothèse. **L'hypothèse la moins infirmée** est retenue, pas l'hypothèse la plus confirmée.

## 79.2 Étapes ACH

**Étape 1.** Identifier les hypothèses concurrentes possibles (3-7 en pratique).

**Étape 2.** Lister les évidences et arguments (faits, indices, données).

**Étape 3.** Construire une matrice (hypothèses en colonnes, évidences en lignes).

**Étape 4.** Pour chaque cellule, indiquer :

- C : Compatible.
- I : Incompatible.
- N : Neutre.

![Matrice ACH : quatre éléments croisés avec quatre hypothèses sur la secte Aum Shinrikyo](../../../../assets/osint-cours-complet-ach-tokyo.webp)

*Une matrice remplie par la CIA, sur la secte Aum Shinrikyo. La dernière ligne est compatible avec tout : elle ne sert à rien pour trancher. Figure : CIA, [*A Tradecraft Primer*](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf), 2009 (recadrée).*

**Étape 5.** Refine. Identifier évidences les plus discriminantes.

**Le test qui compte : le pouvoir discriminant.** Un élément compatible avec **toutes** les hypothèses ne sert à rien, même s'il est spectaculaire. Demandez-vous pour chaque ligne : « si l'hypothèse était fausse, verrais-je quand même cet élément ? » Si oui, retirez-le de votre conclusion.

**Étape 6.** Sélectionner l'hypothèse **la moins infirmée**.

**Étape 7.** Identifier les évidences qui pourraient changer la conclusion.

**Test de sensibilité.** Retirez l'élément le plus important et refaites la lecture. Si la conclusion tombe, elle repose sur une seule source : dites-le.

**Étape 8.** Rapport et suivi.

## 79.3 Exemple ACH appliqué à MIRAGE IR1

**IR1.** Marc Delaunay détient-il, contrôle-t-il ou bénéficie-t-il de sociétés offshore non déclarées ?

**Hypothèses.**

- H1 : Détient personnellement ces sociétés et en tire bénéfice.
- H2 : Administrateur nominee, contrôlé par tiers (vrai bénéficiaire ailleurs).
- H3 : Aucun lien réel avec ces sociétés (homonyme, usurpation d'identité).
- H4 : Détient ces sociétés pour un motif licite (activité de conseil déclarée, projet familial).

**Évidences.**

| Élément | H1 | H2 | H3 | H4 |
|---|---|---|---|---|
| Administrateur déclaré de Delta Consulting (Malte) | C | C | I | C |
| Administrateur déclaré de Verde Holdings (Chypre) | C | C | I | C |
| Email personnel dans le WHOIS d'un domaine de 2017 | N | N | N | N |
| Fuite publiée : flux Delta → Verde | C | C | I | C |
| Patrimoine visible supérieur à l'épargne estimée | C | N | N | N |
| Second administrateur au profil de prête-nom (Verde) | C | C | N | I |
| Aucun autre bénéficiaire identifié | C | I | N | C |
| Activité de conseil publique et vérifiable de Delta : aucune | C | C | N | I |

**Analyse.** Lisez la matrice par ses **I**. H3 est contredite par des registres officiels : elle tombe. H2 et H4 ont chacune des éléments contre elles, mais fragiles : une absence d'information (« aucun autre bénéficiaire identifié ») n'est pas une preuve d'absence. H1 est la moins contredite.

**Conclusion préliminaire.** « Il est très probable que Marc Delaunay contrôle personnellement Delta Consulting et Verde Holdings. L'hypothèse d'un tiers dissimulé et celle d'une activité licite ne sont pas exclues. Le caractère non déclaré de ces structures n'est **pas vérifiable** en source ouverte. »

**Confiance dans cette analyse : modérée.** Les registres sont solides, mais les informations décisives (bénéficiaires effectifs, contrats, déclarations) sont hors d'accès. Probabilité et confiance sont deux choses distinctes (Ch.85).

## 79.4 Avantages ACH

**Anti-biais de confirmation.** Force à chercher évidences contre l'hypothèse préférée.

**Transparence.** Matrice publique du raisonnement.

**Robustesse.** Conclusion défendable contre objection (« voici la matrice »).

**Identification points faibles.** Met en évidence ce qui reste à investiguer.

## 79.5 Limites de l'ACH

**Efficacité discutée.** Les études contrôlées ne montrent pas de gain net de justesse : dans une expérience menée avec des analystes du renseignement, l'ACH n'a pas clairement réduit le biais de confirmation, et a parfois rendu les jugements moins cohérents.[^achdhami] Son intérêt le mieux établi est de **rendre le raisonnement visible** et discutable par un tiers.

**Incomplétude.** Toujours possible qu'une hypothèse non listée soit la vraie.

**Subjectivité.** L'attribution C/I/N reste un jugement.

**Inertie.** Pas idéal pour situations très dynamiques.

## 79.6 Variantes

**ACH-CD** (*Counter-Deception*). Pour chaque élément, on ajoute la question : « qui aurait pu le fabriquer pour que je le trouve ? »

**SATs** (Structured Analytic Techniques, IC US). Catalogue de techniques dont ACH.

**Red teaming.** Voir Ch.81.

## 79.7 Outils

**Hand-rolled.** Tableau Excel / Markdown / Obsidian.

**Logiciel dédié.** PARC ACH, ancien mais encore téléchargeable. Un tableur suffit.

**Pour OSINT pratique.** Tableau structuré dans vault d'enquête.

## 79.8 ACH dans rapport

**Bonne pratique.** Inclure la matrice ACH en annexe du rapport, ou résumer dans la section analyse.

**Bénéfice.** Démontre la rigueur, anticipe objections, transparente le raisonnement.

## 79.9 Quand utiliser ACH

**Adapté.**

- Décisions importantes.
- Sujets contestés.
- Plusieurs interprétations plausibles.
- Risque de biais.

**Pas nécessaire pour.**

- Faits simples corroborés.
- Identification routinière.

## 79.10 Synthèse

L'ACH est **l'outil méthodologique central** pour analyse OSINT mature. Tout analyste OSINT senior devrait maîtriser.

> **MIRAGE — Épisode 19 : Hypothèses concurrentes**
>
> L'analyste construit la matrice ACH pour les 5 IR principales. Conclusion :
>
> - IR1 (offshores) : H1 la moins contredite, H2 et H4 ouvertes, H3 écartée.
> - IR2 (flux) : le flux Delta → Verde est documenté (B2). Le flux TechnoVert → Delta est supposé : seuls les comptes de TechnoVert ou une réquisition le confirmeraient.
> - IR3 (patrimoine incohérent) : incohérence visible. Hypothèse alternative (héritage, emprunt, revenus du conjoint) à investiguer.
> - IR4 (désinfo coordonnée) : H1 (campagne coordonnée existe) fortement soutenue (cohérence technique et temporelle).
> - IR5 (contenus IA) : H1 (deepfakes et fausses photos fabriqués) fortement soutenue (originaux retrouvés).
>
> Le rapport inclura les matrices ACH résumées en annexe.

[^achdhami]: Dhami, Belton et Mandel, [The "analysis of competing hypotheses" in intelligence analysis](https://doi.org/10.1002/acp.3550), *Applied Cognitive Psychology*, 2019.

-----
