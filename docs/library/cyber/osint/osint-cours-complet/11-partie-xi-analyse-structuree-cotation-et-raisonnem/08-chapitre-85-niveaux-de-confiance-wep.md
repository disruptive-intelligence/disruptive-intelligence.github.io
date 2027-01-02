---
title: Chapitre 85 — Niveaux de confiance WEP
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XI — Analyse structurée, cotation et raisonnement
  - index.md
---

## 85.1 Words of Estimative Probability

Les **WEP** (Words of Estimative Probability) sont des expressions standardisées pour dire la **probabilité** qu'une conclusion soit vraie.

Inspirées de **Sherman Kent** (CIA, 1964), formalisées dans la directive **ICD 203** du renseignement américain (2007, révisée en 2015).[^icd203]

**Pour OSINT, c'est le vocabulaire référence.**

**Deux notions à ne jamais confondre.**

| | Probabilité | Confiance |
|---|---|---|
| Question | Quelle chance que ce soit vrai ? | Mon dossier est-il solide ? |
| Échelle | De « très improbable » à « presque certain » | Faible, modérée, élevée |
| Dépend de | La conclusion | Des sources, de leur nombre, des lacunes |
| Exemple | « Il est probable que… » | « Confiance faible : une seule source » |

On peut juger une chose **probable** avec une confiance **faible**. La directive demande de ne pas mêler les deux dans la même phrase, car le lecteur les additionne. Écrivez deux phrases.

## 85.2 L'échelle de ce cours

Les bornes suivent la directive américaine [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf). D'autres services et d'autres cours les placent autrement : joignez toujours votre échelle au rapport.

- **Presque certain** (*almost certain*) : 95 à 99 %.
- **Très probable** (very likely) : 80-95 %.
- **Probable** (likely) : 55-80 %.
- **Environ une chance sur deux** (*roughly even chance*) : 45 à 55 %. Évitez « possible », qui ne dit rien : tout est possible.
- **Peu probable** (unlikely) : 20-45 %.
- **Très peu probable** (very unlikely) : 5-20 %.
- **Presque aucune chance** (*almost no chance*) : 1 à 5 %.
- **Non déterminable** : pas assez d'éléments. Ce n'est pas un degré de probabilité, c'est un refus d'estimer.

## 85.3 Cotation à appliquer aux conclusions

**Différence avec Admiralty.** Admiralty cote **faits** (A-F / 1-6). WEP cote **conclusions probabilistes**.

**Exemple.**

- Fait : « Delaunay est administrateur de Delta Consulting » → A1.
- Conclusion : « Delaunay bénéficie économiquement de Delta Consulting » → **probable** (faisceau d'indices convergents, démonstration directe manquante).

## 85.4 Précision et risque

**Précision.** Plus on est précis, plus on s'engage.

**Risque.** Une conclusion « quasi-certain » qui s'avère fausse détruit la crédibilité de l'analyste.

**Discipline.** Ne pas sur-affirmer. Préférer « probable » à « quasi-certain » quand c'est juste.

## 85.5 Distribution des conclusions

Une enquête mature produit des conclusions à **divers niveaux**, pas toutes au même niveau.

**Pattern type.**

- Quelques conclusions « quasi-certain » (plusieurs sources solides, aucune hypothèse rivale crédible).
- Plusieurs « probable » (faisceaux d'indices).
- Quelques « une chance sur deux » (éléments partagés).
- Quelques « indéterminable » (questions ouvertes).

**Si tout est « quasi-certain », méfiance.** Relisez les preuves une par une : un dossier simple et bien documenté peut le justifier, une habitude d'écriture non.

## 85.6 WEP dans le rapport

**Bonne pratique.**

```
Conclusion : il est très probable que Marc Delaunay contrôle
effectivement Delta Consulting Ltd et Verde Holdings.

Confiance dans cette analyse : modérée (registres solides, bénéficiaires
effectifs non consultés).

Faisceau soutenant :
- Administrateur déclaré (A1).
- Actionnaire unique déclaré de Delta au registre des sociétés (A1).
- Flux Delta → Verde dans une fuite publiée par l'ICIJ (B2).
- Second administrateur de Verde au profil de prête-nom (C3).

Réserves :
- Possible structure nominee (résiduelle, H2 ACH).
- Aucun élément ne permet de dire d'où vient l'argent ni si ces
  sociétés ont été déclarées (vérification judiciaire requise).
```


## 85.7 Vocabulaire calibré complet

**Pour AFFIRMER avec niveau.**

- « Il est quasi-certain que... »
- « Il est très probable que... »
- « Il est probable que... »

**Pour FAITS établis multi-corroborés.**

- « Il est établi que... »
- « Sources convergentes documentent... »

**Pour HYPOTHÈSES.**

- « L'hypothèse [X] est compatible avec les éléments observés. »
- « Plusieurs indices suggèrent [Y]. »

**Pour LIMITES.**

- « Les éléments collectés ne permettent pas de conclure sur... »
- « Une vérification complémentaire serait nécessaire pour... »

**À ÉVITER.**

- « Sans aucun doute. »
- « Prouvé. »
- « Confirmé » (sans cotation).
- « Évident. »
- « Manifestement. »

## 85.8 ICD-203 et standards

**ICD-203** (renseignement américain) impose vocabulaire calibré dans tous les produits IC US.

**NATO** : standards similaires.

**Doctrines françaises** : convergence progressive.

## 85.9 Adaptation au commanditaire

**Pour client non-expert.** Glossaire en début de rapport. WEP explicité.

**Pour magistrat.** Adapter au vocabulaire judiciaire (« éléments convergents ne permettent pas d'écarter... », etc.).

**Pour direction.** Synthèse plus brève, mais maintenir précision.

## 85.10 Synthèse — discipline WEP

> **Règle d'or.** Chaque conclusion porte sa probabilité, et le dossier son niveau de confiance. Pas de verdict. Pas de surenchère. Pas de sous-affirmation. Calibrage à l'évidence disponible.

[^icd203]: ODNI, [ICD 203, Analytic Standards](https://www.dni.gov/files/documents/ICD/ICD-203.pdf).

-----
