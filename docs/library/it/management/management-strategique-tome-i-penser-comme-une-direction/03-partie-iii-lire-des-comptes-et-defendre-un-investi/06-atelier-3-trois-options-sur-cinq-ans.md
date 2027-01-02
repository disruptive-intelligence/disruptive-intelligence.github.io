---
title: Atelier 3 — Trois options sur cinq ans
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

**Votre rôle.** Karim Lebrun vous confie le dossier complet et vous demande une recommandation de financement pour le comité.

**La contrainte.** L'enveloppe est de 2 000 k€ sur les douze prochains mois ; elle couvre la dépense de l'année 0 et la mise en place de l'an 1. Le taux est de 8 %.

**Le dossier.** Les hypothèses ci-dessous suffisent à reconstruire tous les flux. Les montants sont en k€, à la fin de chaque année.

| | Maintien amélioré | Refonte ciblée | Remplacement complet |
|---|---|---|---|
| Dépense à l'année 0 | 120 | 520 | 1 900 |
| Mise en place, an 1 | 0 | 160 | 720 |
| Fonctionnement par an (ans 1 à 5) | 90 | 190 | 410 |
| Établissements gagnés ou conservés (ans 1 à 5) | 0 · 3 · 5 · 6 · 6 | 0 · 10 · 20 · 26 · 30 | 0 · 8 · 24 · 34 · 40 |
| Déplacements évités (ans 1 à 5) | 350 chaque année | 200, puis 600 par an | 0 · 500, puis 900 par an |
| Licences résiliées | aucune | 60 dès l'an 2 | 140 dès l'an 3 |

*Valeurs communes :* 20 k€ de marge annuelle par établissement ; 9 k€ d'équipement pour chaque nouvel établissement, l'année où il arrive ; 180 € par déplacement évité.

*Deux événements à simuler.*

- **Retard.** Le déploiement prend neuf mois de plus. Les gains de chaque année sont remplacés par 25 % de ceux de l'année et 75 % de ceux de l'année précédente. Les établissements arrivent avec le même décalage, et leur équipement se paie quand ils arrivent. Les autres dépenses ne bougent pas.
- **Un seul site.** Seul Lyon change réellement ses pratiques. Il porte 45 % des gains. Les dépenses ne bougent pas.

**Ce que vous devez produire.**

1. La VAN des trois options, dans les trois situations.
2. La réponse à : « et si l'on ne déployait qu'à Lyon ? » Hypothèses : 330 k€ à l'année 0, 70 k€ à l'an 1, 95 k€ par an de fonctionnement, 45 % des gains de la refonte.
3. Une recommandation de dix lignes, avec ce qui la ferait changer.

**Cherchez d'abord seul**, dans un tableur. Comptez deux heures. Si vous obtenez +189 pour la refonte sans événement, votre modèle est juste.

??? success "Corrigé argumenté"

    **1. Les neuf valeurs (VAN à 8 %, k€).**

    | | Maintien amélioré | Refonte ciblée | Remplacement complet |
    |---|---:|---:|---:|
    | Comme prévu | **+29** | **+189** | **−2 176** |
    | Neuf mois de retard | −86 | −247 | −2 784 |
    | Un seul site change | −251 | −700 | −3 291 |

    Flux de la refonte en cas de retard : −520 ; −341 ; −93,5 ; +138 ; +327 ; +468,5. En an 2, par exemple, les gains deviennent 0,25 × 368 + 0,75 × 36 = 119 ; les établissements passent de 0 à 2,5, puis à 12,5 en an 3, et l'équipement suit ce décalage. Flux si un seul site change : −520 ; −333,8 ; −64,9 ; +25,1 ; +95,3 ; +139,4.

    **Une subtilité.** Une partie de la perte due au retard vient de l'horizon, arrêté à cinq ans. Avec une sixième année au rythme de croisière (768 − 190 = 578, soit 364 k€ actualisés), la refonte en retard remonterait à environ +117 k€, et la refonte à l'heure à +553. Il faut le signaler sans s'en servir pour sauver le projet, car allonger l'horizon est le moyen le plus facile de rendre positif n'importe quel calcul.

    **2. Déployer à Lyon seulement.** Gains nets d'équipement de la refonte : 36 ; 278 ; 478 ; 634 ; 732. On en prend 45 %, on retire 95 par an et 70 la première année. Flux : −330 ; −148,8 ; +30,1 ; +120,1 ; +190,3 ; +234,4. VAN ≈ **−47 k€**. C'est légèrement négatif, et bien meilleur que −700. Autrement dit, si l'on craint qu'un seul site change, *le pire choix est de payer pour trois*.

    **3. Une recommandation défendable.**

    > « Nous écartons le remplacement complet : il dépasse l'enveloppe de 620 k€ et il lui faudrait plus de deux fois les gains prévus pour s'équilibrer. La refonte ciblée crée de la valeur si, et seulement si, au moins 25 établissements nous rejoignent et si les trois sites changent leurs pratiques. Nous ne savons ni l'un ni l'autre. Nous demandons donc 90 k€ pour un pilote de six mois, et une décision à M13. Si moins de trois hôpitaux sur huit s'engagent, nous appliquerons le maintien amélioré. Les accès nominatifs sont financés dans tous les cas, pour 65 k€. Nous laissons 1 845 k€ disponibles et nous ne demandons pas au comité de les réserver. »

    **Ce qui la ferait changer.** Un concurrent qui signe des contrats garantis avant M13 augmente le coût de l'attente. Un engagement écrit des trois responsables de site rend le troisième scénario moins probable.

    **Autres réponses recevables.** *Le maintien amélioré tout de suite :* prudent, presque sans valeur créée, et lui aussi sensible au retard ; défendable si les mêmes spécialistes sont attendus ailleurs. *La refonte immédiate :* défendable pour une direction qui accepte quatre chances sur dix de perdre un demi-million parce que la position commerciale lui paraît vitale. C'est un choix de stratégie, pas une erreur de calcul, à condition de l'écrire.

    **Erreurs fréquentes.** Inclure l'année 0 dans la fonction VAN du tableur. Oublier l'équipement des nouveaux établissements. Ajouter les 3 000 heures pour « sauver » le cas d'un seul site. Présenter neuf chiffres sans dire lequel compte.

**Ce que vous emportez dans la partie IV.** Le chiffrage a fait apparaître deux conditions qui n'ont rien de financier : des clients doivent accepter de payer, et trois sites doivent travailler autrement. Il reste à en faire des engagements que l'on pourra constater, ou voir échouer.

---
