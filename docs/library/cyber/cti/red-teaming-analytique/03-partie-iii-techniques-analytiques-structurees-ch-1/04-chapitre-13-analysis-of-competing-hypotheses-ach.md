---
title: Chapitre 13 — Analysis of Competing Hypotheses (ACH)
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

## Synopsis

ACH de Richards Heuer (CIA, 1999) — technique analytique la plus rigoureuse pour évaluer des hypothèses concurrentes.

**L'ACH retournée pour le red teaming** : au lieu de « quel acteur est responsable ? », la question devient « quel scénario est le plus probable ? » ou « quelle hypothèse de défense est la plus fragile ? ».

L'ACH comme outil de priorisation des exercices et stress-tests. L'ACH comme antidote au biais de confirmation. Limites : dépendance à la qualité des hypothèses, sous-évaluation des scénarios « impensables », difficulté avec les hypothèses combinées.

## Construire la matrice

On place les hypothèses en colonnes et les informations en lignes. Dans chaque case, on répond à une seule question : « Si cette hypothèse était vraie, cette information serait-elle normale, étonnante ou sans rapport ? » Prenons l'exemple d'un volume important envoyé vers l'extérieur pendant la nuit.

| Information | H1 : vol par un attaquant | H2 : sauvegarde mal réglée | H3 : employé qui part |
|---|---|---|---|
| Envoi à 2 h 14, une seule fois | Cohérent | Étonnant : une sauvegarde se répète | Possible |
| Destination : espace de stockage personnel | Cohérent | Très étonnant | Cohérent |
| Compte d'un ingénieur présent au bureau la veille | Possible | Étonnant | Cohérent |
| Aucun autre signe sur le poste | Étonnant | Cohérent | Cohérent |
| Ingénieur en congé, départ non annoncé | Possible | Sans rapport | Possible |

Une information compatible avec toutes les hypothèses, comme la dernière ligne, n'aide pas à choisir, même si elle semble très frappante. Celles qui comptent sont les cases « étonnant ». Ici, H2 s'affaiblit nettement. Entre H1 et H3, la matrice indique surtout ce qu'il faut chercher : une connexion depuis un appareil inconnu, par exemple.

![Matrice ACH : quatre éléments croisés avec quatre hypothèses sur la secte Aum Shinrikyo](../../../../assets/red-teaming-analytique-ach-tokyo.webp)

*Un exemple de la CIA, sur la secte Aum Shinrikyo. C : compatible, I : incompatible, N : neutre. La dernière ligne est compatible avec tout : elle ne départage aucune hypothèse. Figure : CIA, [*A Tradecraft Primer*](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf), 2009 (recadrée).*

## Retourner la méthode vers la défense

Le red teaming utilise la même grille avec d'autres colonnes : « Le prochain incident viendra d'un prestataire », « d'un compte volé », « d'une faille d'équipement exposé ». Les lignes deviennent nos observations : les accès existants, les incidents passés, les rapports du secteur, l'état de nos contrôles. On ne retient pas l'hypothèse qui possède le plus d'arguments favorables, mais celle que l'on parvient le moins à réfuter. On regarde ensuite si elle est couverte. L'association « difficile à écarter, faiblement couverte » désigne le prochain exercice.

## Une réputation à nuancer

L'ACH est souvent présentée comme le remède au biais de confirmation. Les expériences sont moins enthousiastes. Dans un essai mené avec cinquante analystes du renseignement, ceux qui suivaient la méthode n'étaient pas plus exacts que les autres ; ils se montraient même un peu moins cohérents dans leurs probabilités et utilisaient moins bien les informations de fréquence.[^mandel]

Faut-il l'abandonner ? Non, mais il faut l'employer pour ce qu'elle apporte réellement. Elle oblige à écrire plusieurs hypothèses, rend le raisonnement visible pour un relecteur et montre quelle information manque. Elle ne transforme pas de mauvaises données en bonne conclusion. Ajoutez toujours une ligne sur la fréquence habituelle : avant d'examiner les indices, demandez combien d'envois nocturnes de ce type étaient malveillants l'an dernier.

> **🪞 MIRRORGATE — Épisode 13 :** ACH sur le vecteur du prochain incident. 5 hypothèses. Après la matrice : H3 (compromission sous-traitant) est l'hypothèse la moins réfutable ET la moins couverte. C'est le scénario prioritaire.

[^mandel]: M. Dhami, I. Belton et D. Mandel, [The "analysis of competing hypotheses" in intelligence analysis](https://strathprints.strath.ac.uk/69049/), 2019 ; D. Mandel, C. Karvetski et M. Dhami, [Boosting intelligence analysts' judgment accuracy](https://www.cambridge.org/core/journals/judgment-and-decision-making/article/boosting-intelligence-analysts-judgment-accuracy-what-works-what-fails/1530E9DAE8F42B2E8FC2B5FE374DB50F), 2018.

---
