---
title: Chapitre 16 — Trésorerie, BFR et endettement
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie III — Analyser l''entreprise : marché, stratégie, finance'
  - index.md
---

**Objectifs.** Reconstituer un tableau des flux de trésorerie à partir de deux bilans et d'un compte de résultat ; calculer la capacité d'autofinancement et le flux de trésorerie disponible ; analyser le BFR en jours, sa saisonnalité, et déterminer un BFR normatif ; calculer une dette nette complète, éléments assimilés compris ; lire les engagements bancaires ; apprécier la capacité de remboursement et le risque de refinancement ; réaliser un test de résistance de la liquidité.

**Prérequis.** Chapitres 0.3, 0.4 et 15.

> 🎯 **Livrable du chapitre.** Une **analyse de trésorerie et d'endettement** : tableau des flux sur trois ans, taux de conversion de l'EBITDA en trésorerie, BFR en jours et BFR normatif, tableau de passage de la dette financière à la dette nette ajustée, ratios bancaires, test de résistance.

## 16.1 Reconstituer les flux de trésorerie

Lorsque le tableau des flux n'est pas fourni (cas fréquent des comptes individuels français, chapitre 0.3), l'analyste le reconstitue en trois blocs.

**Bloc 1 — Flux d'exploitation (méthode indirecte).**

- On part du **résultat net**.
- On ajoute les **charges sans décaissement** (dotations aux amortissements et provisions nettes des reprises) et on retire les **produits sans encaissement** (plus-values de cession, qui relèvent des flux d'investissement) : on obtient la **capacité d'autofinancement** (CAF).
- On retire la **variation du BFR** (une hausse du BFR consomme de la trésorerie, une baisse en libère).

**Bloc 2 — Flux d'investissement** : acquisitions d'immobilisations (*capex*), moins le prix des cessions.

**Bloc 3 — Flux de financement** : nouveaux emprunts, moins remboursements, plus augmentations de capital, moins dividendes versés.

**La somme des trois blocs est égale à la variation de la trésorerie** entre les deux bilans. C'est le contrôle indispensable.

> 💡 **Exemple** (PME du chapitre 0.3, exercice 2025, en milliers d'euros).
>
> | Ligne | Calcul | Montant |
> |---|---|---|
> | Résultat net | | 450 |
> | + Dotations nettes aux amortissements et provisions | | 450 |
> | **= Capacité d'autofinancement** | | **900** |
> | − Hausse des stocks | 2 100 − 1 900 | − 200 |
> | − Hausse des créances clients | 3 400 − 3 000 | − 400 |
> | + Hausse des dettes fournisseurs | 2 300 − 2 150 | + 150 |
> | **= Flux d'exploitation** | | **450** |
> | − Investissements | | − 700 |
> | **= Flux de trésorerie disponible** | | **− 250** |
> | + Nouvel emprunt | | + 500 |
> | − Remboursements d'emprunt | | − 300 |
> | **= Variation de trésorerie** | | **− 50** |
>
> Contrôle : trésorerie 2024 de 650, trésorerie 2025 de 600, variation − 50. Le tableau est cohérent.
>
> **Interprétation.** L'entreprise est bénéficiaire, mais la moitié de sa CAF est absorbée par la hausse du BFR, et ses investissements ne sont pas couverts par ses flux d'exploitation : elle s'endette pour investir.

**Le flux de trésorerie disponible** (*free cash flow*) mesure ce que l'activité génère après les investissements nécessaires. En évaluation (chapitre 18), on utilise souvent une définition avant financement : EBITDA − impôt normatif sur le résultat d'exploitation − investissements − variation du BFR.

**Le taux de conversion de l'EBITDA en trésorerie**, (EBITDA − investissements − variation du BFR) / EBITDA, est l'un des indicateurs les plus parlants en due diligence. Une entreprise dont l'EBITDA est élevé mais qui convertit durablement moins de 50 % en trésorerie appelle des questions : investissements lourds, BFR qui dérive, ou résultats de mauvaise qualité (chapitre 17).

## 16.2 Le besoin en fonds de roulement en jours, sa saisonnalité et le BFR normatif

**Les délais moyens** traduisent le BFR en jours, ce qui le rend comparable dans le temps et entre entreprises.

| Indicateur | Formule | Interprétation |
|---|---|---|
| **Délai clients** (DSO) | Créances clients / chiffre d'affaires × 365 | Nombre moyen de jours avant encaissement |
| **Délai de rotation des stocks** (DIO) | Stocks / coût des ventes (ou achats consommés) × 365 | Nombre moyen de jours de stock |
| **Délai fournisseurs** (DPO) | Dettes fournisseurs / achats × 365 | Nombre moyen de jours avant paiement |
| **Cycle de conversion de trésorerie** | DSO + DIO − DPO | Nombre de jours de financement nécessaires au cycle |

> ⚠️ **Piège.** Mélanger des montants hors taxes et toutes taxes. Les créances clients au bilan incluent généralement la TVA, alors que le chiffre d'affaires est hors taxes : le délai clients est alors surestimé. On rapporte des grandeurs homogènes, ou on corrige (les ventes à l'export sont souvent hors TVA).

**La saisonnalité.** Le BFR varie au cours de l'année. Un bilan arrêté au 31 décembre peut montrer un BFR très différent de sa moyenne annuelle : bas si l'activité est faible en décembre, ou si l'entreprise a pris des mesures ponctuelles (relance des clients, retard de paiement des fournisseurs, cession de créances). C'est pourquoi on analyse le BFR **mois par mois** à partir du reporting (chapitre 15).

**Le BFR normatif** est le niveau de BFR « normal » nécessaire au fonctionnement de l'entreprise, généralement calculé comme la **moyenne des douze derniers mois**, corrigée des éléments exceptionnels. Il joue un rôle central dans les acquisitions : le prix est souvent fixé pour un niveau de BFR de référence, et ajusté si le BFR à la date de la cession est inférieur ou supérieur (chapitre 24).

> 💡 **Exemple.** Le BFR mensuel moyen d'une cible est de 12 M€. Au jour de la cession, le vendeur a retardé ses paiements fournisseurs et accéléré l'encaissement de ses clients : le BFR n'est plus que de 9 M€, et la trésorerie a augmenté d'autant. Sans mécanisme d'ajustement, l'acheteur paie cette trésorerie « en plus » alors qu'il devra reconstituer 3 M€ de BFR dans les mois suivants. Le mécanisme d'ajustement réduit le prix de 3 M€.

## 16.3 La dette nette et les éléments assimilables à de la dette

**La dette nette** de base est égale aux dettes financières (emprunts bancaires, obligations, crédit-bail, comptes courants d'associés rémunérés, concours bancaires) diminuées de la trésorerie et des placements disponibles.

En acquisition, la négociation porte sur une **dette nette ajustée**, qui ajoute les **éléments assimilables à de la dette** (*debt-like items*) : des engagements qui ne sont pas des emprunts mais qui obligeront l'acquéreur à décaisser.

| Élément assimilable à de la dette | Pourquoi |
|---|---|
| **Créances cédées à un organisme d'affacturage sans recours** (affacturage « déconsolidant ») | Les créances sortent du bilan et la trésorerie augmente : la dette réelle est masquée |
| Dettes de loyers (IFRS 16) | Selon les conventions de la transaction |
| Engagements de retraite et indemnités de fin de carrière non financés | Décaissements futurs certains |
| Dividendes votés non versés | Sortie de trésorerie due aux anciens actionnaires |
| Dettes fiscales et sociales anciennes ou issues de redressements | Passif hérité |
| Dettes fournisseurs échues anormalement anciennes | Financement déguisé par les fournisseurs |
| Compléments de prix dus sur des acquisitions passées | Décaissements futurs |
| Investissements différés indispensables | Dette « technique » de l'outil industriel |
| Provisions pour litiges probables | Décaissements probables |
| Subventions et avances remboursables | Remboursement possible |

> ⚠️ **Piège.** Ignorer l'affacturage. Une entreprise qui cède 3 M€ de créances à un organisme d'affacturage le 28 décembre présente, au 31 décembre, 3 M€ de créances en moins et 3 M€ de trésorerie en plus. Sa dette nette paraît plus faible de 3 M€, sans que rien n'ait changé économiquement. Lire l'annexe (engagements hors bilan, cessions de créances) et le reporting mensuel.

## 16.4 Garanties, échéancier et engagements bancaires

**Les garanties et sûretés** accordées aux prêteurs (nantissement des titres de filiales, hypothèques, cautions de la société mère, gages sur stocks) figurent dans l'annexe au titre des engagements donnés. Elles indiquent ce que les prêteurs pourraient saisir, et ce que l'acquéreur ne pourra pas librement utiliser.

**L'échéancier de la dette** indique les remboursements à venir par année. Un « mur de dette » (une forte échéance concentrée sur une année) crée un **risque de refinancement**.

**Les engagements bancaires** (*covenants*) sont des ratios que l'emprunteur s'engage à respecter. Leur non-respect peut rendre la dette immédiatement exigible.

| Ratio | Formule | Exemple de seuil |
|---|---|---|
| **Levier** | Dette financière nette / EBITDA | Inférieur ou égal à 3,0 |
| **Endettement relatif** (*gearing*) | Dette financière nette / capitaux propres | Inférieur ou égal à 1,0 |
| **Couverture des intérêts** | EBITDA / frais financiers | Supérieur ou égal à 4,0 |
| **Couverture du service de la dette** | Flux disponible pour le service de la dette / (intérêts + remboursements) | Supérieur ou égal à 1,2 |

> 🔎 **En due diligence.** *Pourquoi ?* Un ratio proche de son seuil signale une marge de manœuvre faible ; un ratio déjà dépassé, s'il a fait l'objet d'une renonciation de la banque (*waiver*), révèle une tension. *Où trouver ?* Contrats de financement, attestations de respect des ratios remises aux banques, correspondances bancaires en data room. *Comment analyser ?* Recalculer les ratios selon la **définition contractuelle** (souvent différente de la définition comptable). *Quelle décision ?* Apprécier le risque de refinancement et les besoins de financement après l'opération ; vérifier si le contrat contient une clause de changement de contrôle (remboursement anticipé en cas de cession).

## 16.5 Capacité de remboursement et risque de refinancement

**La capacité de remboursement** s'apprécie par le nombre d'années de flux de trésorerie disponible nécessaires pour rembourser la dette nette, et par le ratio dette nette / EBITDA. Un levier de 1 à 2 est généralement considéré comme confortable pour une entreprise industrielle ; au-delà de 3 à 4, la dette pèse lourdement, sauf activités très stables.

**Le risque de refinancement** est celui de ne pas pouvoir remplacer une dette arrivant à échéance, ou de devoir le faire à des conditions beaucoup plus chères. Il dépend de l'échéancier, de la santé de l'entreprise, et des conditions de marché : la remontée des taux en 2026 (chapitre 0.2) renchérit les refinancements.

## 16.6 Tester la résistance de la liquidité

**Un test de résistance** simule l'effet d'un scénario défavorable sur la trésorerie, mois par mois ou trimestre par trimestre, pour vérifier que l'entreprise peut le traverser.

> 💡 **Exemple de scénario.** Baisse du chiffre d'affaires de 15 % pendant douze mois ; retard de paiement de 60 jours du premier client ; hausse des taux de 1 point sur la dette variable. On calcule la trésorerie minimale atteinte et on la compare aux lignes de crédit disponibles et aux engagements bancaires. Si la trésorerie devient négative au-delà des lignes disponibles, ou si un ratio bancaire est franchi, l'entreprise est **vulnérable** à ce scénario.

## Le fil rouge

> 🧵 **Fil rouge — mercredi 9 décembre 2026.** En analysant le reporting mensuel de Tejo, Léa constate que le BFR chute brutalement chaque mois de décembre, puis remonte en janvier. L'annexe des comptes 2025, dans la rubrique des engagements, mentionne un « contrat de cession de créances sans recours ». Les relevés montrent une cession de **3,0 M€** de créances le 28 décembre 2025.
>
> Les créances clients au bilan (13,6 M€) sont donc **après** cession : sans elle, elles seraient de 16,6 M€, soit un délai clients d'environ 148 jours au lieu de 121. Le délai clients était de 96 jours en 2024.
>
> Léa construit le passage de la dette financière à la dette nette ajustée :
>
> | Élément | M€ |
> |---|---|
> | Dettes financières | 9,4 |
> | − Trésorerie | − 0,9 |
> | **= Dette nette publiée** | **8,5** |
> | + Créances cédées sans recours | + 3,0 |
> | + Dettes fournisseurs échues depuis plus de 90 jours | + 0,8 |
> | **= Dette nette ajustée** | **12,3** |
>
> Rapportée à l'EBITDA présenté (5,3 M€), la dette nette publiée donne un levier de 1,6. Rapportée à un EBITDA corrigé (chapitre 17), la dette nette ajustée donne un levier nettement plus élevé. Karim : « Chaque million d'euros de dette ajustée, c'est un million d'euros de moins sur le prix des titres. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Juger le BFR sur le seul bilan de clôture | L'analyser mois par mois |
| Mélanger montants hors taxes et toutes taxes dans les délais | Rapporter des grandeurs homogènes |
| Se limiter à la dette financière publiée | Calculer la dette nette ajustée |
| Ignorer l'affacturage et les cessions de créances | Lire les engagements hors bilan et les relevés de fin d'année |
| Calculer les ratios bancaires selon la définition comptable | Utiliser la définition contractuelle |
| Ne pas tester la résistance de la liquidité | Simuler un scénario défavorable réaliste |

## Bonnes pratiques

- ✅ **P0** — Reconstituer le tableau des flux sur trois exercices et vérifier qu'il boucle sur la variation de trésorerie.
- ✅ **P0** — Calculer la dette nette ajustée en recensant systématiquement les éléments assimilables à de la dette.
- ✅ **P0** — Analyser le BFR mensuel et calculer un BFR normatif.
- ✅ **P1** — Recalculer les ratios bancaires selon les définitions contractuelles et vérifier les clauses de changement de contrôle.
- ✅ **P1** — Réaliser au moins un test de résistance de la liquidité.
- ✅ **P2** — Suivre le taux de conversion de l'EBITDA en trésorerie sur cinq ans.

## Limites

L'analyse de trésorerie dépend de l'accès aux données mensuelles et aux contrats de financement. Sans mission collaborative, l'analyste ne voit que les bilans de clôture, qui peuvent être optimisés. Il doit alors le dire, et signaler les indices (affacturage mentionné, délais anormaux) qui justifieraient un examen approfondi.

## Exercice guidé

> 📝 **Exercice.** Une entreprise réalise 24 M€ de chiffre d'affaires hors taxes (dont 100 % en France, TVA à 20 %), 14 M€ d'achats hors taxes, avec 6,6 M€ de créances clients, 2,8 M€ de stocks et 3,0 M€ de dettes fournisseurs au bilan (créances et dettes toutes taxes comprises). Son coût des ventes est de 15 M€.
>
> 1. Calculez le délai clients, le délai de rotation des stocks et le délai fournisseurs, en corrigeant la TVA.
> 2. Calculez le cycle de conversion de trésorerie.
> 3. Que se passe-t-il si les clients paient 15 jours plus tard ?

**Corrigé.**

1. Délai clients : 6,6 / (24 × 1,2) × 365 = 6,6 / 28,8 × 365 ≈ **84 jours**. Délai stocks : 2,8 / 15 × 365 ≈ **68 jours**. Délai fournisseurs : 3,0 / (14 × 1,2) × 365 = 3,0 / 16,8 × 365 ≈ **65 jours**.
2. 84 + 68 − 65 = **87 jours**.
3. Chaque jour de délai clients représente 28,8 / 365 ≈ 0,079 M€ de créances toutes taxes. 15 jours supplémentaires immobilisent environ **1,2 M€** de trésorerie supplémentaire.

## Synthèse

- Le **tableau des flux** se reconstitue en trois blocs et doit boucler sur la variation de trésorerie.
- La **CAF**, le **flux de trésorerie disponible** et le **taux de conversion** mesurent la capacité réelle à générer de l'argent.
- Le **BFR** s'analyse en jours, mois par mois ; le **BFR normatif** sert de référence dans les acquisitions.
- La **dette nette ajustée** intègre les éléments assimilables à de la dette, dont l'affacturage sans recours.
- Les **engagements bancaires** se recalculent selon leur définition contractuelle.
- Le **test de résistance** vérifie la capacité à traverser un scénario défavorable.

## Auto-évaluation

1. Quel contrôle permet de vérifier un tableau des flux reconstitué ?
2. Pourquoi une hausse du BFR consomme-t-elle de la trésorerie ?
3. Qu'est-ce que le BFR normatif et à quoi sert-il dans une acquisition ?
4. Pourquoi l'affacturage sans recours doit-il être ajouté à la dette nette ?
5. Citez quatre ratios bancaires courants.

*Réponses : (1) la somme des trois blocs doit égaler la variation de trésorerie entre les deux bilans ; (2) parce que l'entreprise finance davantage de stocks et de créances avant d'encaisser ; (3) le niveau normal de BFR, souvent la moyenne des douze derniers mois, servant de référence pour ajuster le prix ; (4) parce qu'il fait disparaître des créances et augmente la trésorerie sans changer la situation économique, ce qui masque une forme de financement ; (5) dette nette / EBITDA, dette nette / capitaux propres, EBITDA / frais financiers, couverture du service de la dette.*

---
