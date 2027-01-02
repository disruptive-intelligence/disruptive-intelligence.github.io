---
title: Annexe B — Dossier d'investissement et classeur de calcul
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Annexes
  - index.md
---

## B.1 Le dossier en cinq pages

**Vierge.**

1. **La décision demandée**, le montant, la date, et le plus petit engagement possible.
2. **Le problème** et sa mesure de départ.
3. **Les options**, avec la poursuite de la situation actuelle, et la même durée pour toutes.
4. **Les flux** (B.2), les sensibilités, le seuil de rentabilité, l'hypothèse fragile.
5. **Ce qui n'est pas chiffré**, avec son unité propre ; les conditions d'arrêt ; qui répond de chaque bénéfice.

**Rempli.** C'est le dossier des chapitres 11 à 14. Les valeurs actuelles nettes sont de +29 k€ pour le maintien amélioré, +189 k€ pour la refonte et fortement négatives pour le remplacement complet. L'hypothèse fragile est le nombre d'hôpitaux qui signent.

## B.2 Les formules

Elles suffisent pour reconstruire le classeur dans n'importe quel tableur. Les montants sont en k€. L'année 0 est celle de la décision.

| Grandeur | Formule | Dans un tableur |
|---|---|---|
| Flux de l'année *t* | Gains − fonctionnement − mise en place − équipement des **nouveaux** clients | `=B5*marge+B6+B7-B8-B9-(B5-A5)*equip` |
| Coefficient | 1 ÷ (1 + taux)ᵗ | `=1/(1+taux)^B1` |
| Valeur actuelle nette | Somme des flux × coefficients, **année 0 comprise, au coefficient 1** | `=SUMPRODUCT(B10:G10;B11:G11)` |
| Délai de récupération | Première année où le cumul redevient positif, avec une règle de trois sur cette année | Ligne de cumul |
| Seuil | Part des gains pour laquelle la valeur nette est nulle | Valeur cible, ou essais successifs |
| Coût complet | Mise en place + fonctionnement × durée + sortie | `=SUM()` |
| Seuil de probabilité | Coût annuel ÷ dommage évité | `=cout/dommage` |

*Un piège connu : la fonction `VAN` ou `NPV` des tableurs actualise **dès le premier flux**. Il faut donc écrire `=A10+VAN(taux;B10:F10)`, et non inclure l'année 0 dans la plage.*

## B.3 Le classeur

Le classeur « Management stratégique — calculateur » reproduit ces calculs et contient une feuille vide à remplir. Les cellules bleues sur fond jaune sont les seules à modifier. Il est décrit dans l'entrée du cursus.

**Erreurs fréquentes.** Comparer un devis à un budget complet. Compter comme un gain des heures que personne ne réaffectera. Faire varier les hypothèses une par une alors qu'elles se dégradent ensemble. Présenter un résultat au millier d'euros près avec des volumes estimés au doigt mouillé. Oublier que le fonctionnement dure plus longtemps que l'enthousiasme.

## B.4 La fiche de bénéfice

**Vierge.**

| Gain vérifiable | Nature | Où on le verra | Condition | Propriétaire | Première vérification |
|---|---|---|---|---|---|
| … | Recette, dépense évitée, capacité, risque | Ligne de compte ou mesure | … | Une personne | Une date |

**Rempli.**

| Gain vérifiable | Nature | Où on le verra | Condition | Propriétaire | Vérification |
|---|---|---|---|---|---|
| 600 déplacements de moins par an | Dépense évitée | Factures des prestataires | Passer du forfait à l'acte avant M12 | Olivier Sarre | M15 |
| 3 000 heures libérées | Capacité | Plannings | **Décider de leur usage** | Olivier Sarre | M21 |
| 38 comptes sans responsable ramenés à 0 | Risque | Annuaire | Un responsable nommé par entreprise | Claire Nadeau | M6 |

**Erreur fréquente.** Laisser la colonne « condition » vide. C'est elle qui contient le vrai travail.
