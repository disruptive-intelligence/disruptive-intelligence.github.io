---
title: Chapitre 17 — Qualité des résultats, ratios et anomalies financières
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie III — Analyser l''entreprise : marché, stratégie, finance'
  - index.md
---

**Objectifs.** Évaluer la qualité des résultats et construire un EBITDA normalisé ; analyser la reconnaissance du chiffre d'affaires, les changements de méthode et les provisions ; rapprocher résultats et trésorerie ; calculer et interpréter les ratios clés, dont la décomposition DuPont et le ROIC ; reconnaître les schémas classiques de fraude comptable ; utiliser les tests statistiques comme signaux faibles ; savoir quand recourir à un spécialiste forensique.

**Prérequis.** Chapitres 15 et 16.

> 🎯 **Livrable du chapitre.** Un **tableau de qualité des résultats** (passage de l'EBITDA présenté à l'EBITDA normalisé, avec justification et source de chaque ajustement) et un **tableau de bord financier** de dix ratios sur cinq ans, assorti d'une liste des anomalies identifiées.

## 17.1 La qualité des résultats et l'EBITDA normalisé

**La qualité des résultats** (*quality of earnings*, souvent abrégée QoE) répond à une question simple : *le résultat présenté reflète-t-il la capacité bénéficiaire récurrente de l'entreprise ?* Un résultat de bonne qualité est **récurrent**, **réel** (adossé à des opérations effectives) et **converti en trésorerie**.

**L'EBITDA normalisé** est l'EBITDA présenté, corrigé des éléments qui faussent la vision de la performance récurrente :

| Type d'ajustement | Exemples | Sens |
|---|---|---|
| **Éléments non récurrents** | Plus-values de cession, indemnités d'assurance, coûts d'un litige ponctuel, frais de préparation de la vente | En général retirés (produits) ou réintégrés (charges) |
| **Éléments hors période** | Reprises de provisions constituées les années précédentes, régularisations d'exercices antérieurs | Retirés de l'exercice |
| **Normalisation des conditions** | Rémunération des dirigeants-actionnaires différente du marché ; loyers versés à une société des dirigeants à un prix hors marché | Ramenés aux conditions normales |
| **Effets de périmètre** | Acquisition ou cession en cours d'année | Calcul en année pleine (*pro forma*) |
| **Changements de méthode** | Nouvelle méthode de valorisation des stocks, changement de durée d'amortissement | Neutralisés pour la comparabilité |

> ⚠️ **Piège.** Accepter les ajustements proposés par le vendeur, qui sont presque toujours **favorables** (réintégration de charges présentées comme « exceptionnelles »). Un même type de charge « exceptionnelle » qui revient chaque année est en réalité **récurrent**. L'analyste examine chaque ajustement, dans les deux sens, et exige une pièce justificative.

## 17.2 Reconnaissance du chiffre d'affaires, changements de méthode et provisions

**La reconnaissance du chiffre d'affaires** est le terrain le plus fréquent des manipulations. Le principe général, formalisé par la norme IFRS 15 et repris pour l'essentiel en normes françaises, est que le chiffre d'affaires est comptabilisé lorsque l'entreprise **transfère le contrôle** du bien ou du service au client. La norme IFRS 15 décrit un raisonnement en cinq étapes : identifier le contrat ; identifier les obligations de prestation ; déterminer le prix ; répartir le prix entre les obligations ; comptabiliser lorsque chaque obligation est remplie.

**Les zones à risque :**

- **Les contrats à long terme** comptabilisés **à l'avancement** : le chiffre d'affaires dépend de l'estimation du degré d'avancement et du coût total, deux jugements de la direction.
- **La séparation des exercices** (*cut-off*) : des ventes livrées en janvier enregistrées en décembre.
- **Les ventes « facturées mais non livrées »** (*bill and hold*) : acceptables dans des conditions strictes, souvent abusées.
- **Le gonflement des canaux de distribution** (*channel stuffing*) : pousser des stocks chez les distributeurs en fin d'exercice, avec des conditions de retour ou de paiement inhabituelles.

**Les changements de méthode et d'estimation** (durées d'amortissement allongées, méthode de valorisation des stocks, taux de dépréciation des créances) peuvent améliorer le résultat sans changement économique. Ils figurent dans l'annexe ; leur effet doit être chiffré.

**Les provisions et dépréciations** (chapitre 0.3) sont examinées en les comparant aux risques identifiés : une provision pour créances douteuses qui baisse alors que les créances échues augmentent est un signal.

## 17.3 Rapprocher résultat et trésorerie

Le rapprochement entre résultat et trésorerie est le test le plus robuste de la qualité des résultats, parce que la trésorerie est beaucoup plus difficile à falsifier que les écritures comptables.

| Indicateur | Formule | Signal |
|---|---|---|
| **Conversion de l'EBITDA** | (EBITDA − investissements − variation du BFR) / EBITDA | Durablement faible ou en baisse : à expliquer |
| **Flux d'exploitation / résultat net** | Flux de trésorerie d'exploitation / résultat net | Durablement inférieur à 1 : résultats peu convertis en trésorerie |
| **Écart cumulé** | Somme des résultats nets sur cinq ans − somme des flux d'exploitation sur cinq ans | Écart croissant : accumulation d'actifs non encaissés (créances, stocks, charges immobilisées) |

## 17.4 Les ratios clés et le tableau de bord financier

| Famille | Ratio | Formule | Interprétation |
|---|---|---|---|
| Croissance | Croissance du chiffre d'affaires | (CA n − CA n−1) / CA n−1 | À décomposer en prix, volume, périmètre |
| Rentabilité | Marge d'EBITDA, marge d'exploitation, marge nette | Solde / chiffre d'affaires | À comparer dans le temps et au secteur |
| Rentabilité des capitaux | **ROE** | Résultat net / capitaux propres | Rentabilité pour l'actionnaire |
| | **ROA** | Résultat net / total de l'actif | Rentabilité de l'ensemble des actifs |
| | **ROIC** | Résultat d'exploitation après impôt / capitaux investis (immobilisations nettes + BFR) | Rentabilité de l'outil économique ; à comparer au coût du capital (chapitre 18) |
| Liquidité | Liquidité générale | Actif circulant / dettes à court terme | Capacité à couvrir les dettes à court terme |
| Solvabilité | Autonomie financière | Capitaux propres / total du bilan | Solidité de la structure |
| | Levier | Dette nette / EBITDA | Poids de la dette (chapitre 16) |
| Efficacité | Rotation de l'actif | Chiffre d'affaires / total de l'actif | Intensité capitalistique |
| | Délais clients, stocks, fournisseurs | Chapitre 16 | Gestion du cycle d'exploitation |

**La décomposition DuPont** explique le ROE par trois facteurs :

- **Formule.** ROE = (résultat net / chiffre d'affaires) × (chiffre d'affaires / total de l'actif) × (total de l'actif / capitaux propres) = marge nette × rotation de l'actif × levier.
- **Exemple** (PME du chapitre 0.3, en milliers d'euros). Marge nette : 450 / 12 000 = 3,75 %. Rotation : 12 000 / 11 000 = 1,091. Levier : 11 000 / 4 050 = 2,716.
- **Calcul.** 0,0375 × 1,091 × 2,716 = **11,1 %**, ce qui correspond bien à 450 / 4 050.
- **Interprétation.** Le ROE de 11 % repose en partie sur le levier financier (2,7) : à marge et rotation égales, une entreprise moins endettée aurait un ROE plus faible. Un ROE élevé obtenu par l'endettement est plus fragile qu'un ROE obtenu par la marge.

**Le tableau de bord financier** rassemble une dizaine de ratios sur cinq ans, avec la moyenne du secteur. Il sert à repérer les **tendances** et les **ruptures**.

> 🚩 **Signaux de dégradation.** Marges en baisse continue ; délais clients en hausse ; stocks qui croissent plus vite que les ventes ; levier en hausse ; conversion de l'EBITDA en baisse ; recours croissant au crédit à court terme ; capitaux propres qui diminuent.

## 17.5 Les schémas classiques de fraude comptable

La fraude comptable consiste à présenter délibérément des comptes inexacts. Elle prend des formes récurrentes :

| Schéma | Mécanisme | Indices |
|---|---|---|
| **Chiffre d'affaires fictif** | Ventes à des clients inexistants ou complices | Créances qui augmentent plus vite que les ventes ; clients sans existence vérifiable ; encaissements depuis des comptes inhabituels |
| **Ventes anticipées** | Comptabilisation avant livraison ou avant transfert de contrôle | Pic de ventes en fin d'exercice, retours importants en début d'exercice suivant |
| **Charges immobilisées à tort** | Dépenses courantes inscrites à l'actif | Hausse des immobilisations incorporelles sans projet identifiable |
| **Passifs dissimulés** | Dettes, garanties ou litiges non comptabilisés | Engagements découverts dans les contrats, les procès-verbaux ou les correspondances |
| **Provisions manipulées** | Insuffisantes pour embellir, excessives pour lisser | Provisions qui évoluent à contre-sens des risques |
| **Opérations avec des parties liées** | Ventes ou achats à des prix hors marché avec des sociétés liées aux dirigeants | Clients ou fournisseurs partageant adresses, dirigeants ou actionnaires avec la cible |
| **Allers-retours** (*round-tripping*) | Fonds envoyés à un tiers puis revenant sous forme de chiffre d'affaires | Flux circulaires, contreparties dans des juridictions opaques |
| **Dépenses fictives** | Paiements à des fournisseurs fictifs, parfois pour constituer des fonds occultes | Fournisseurs sans existence vérifiable, factures vagues, montants ronds, paiements vers des pays tiers |

> 🚩 **Paiements suspects à rechercher dans le grand livre.** Montants ronds ou juste sous des seuils d'autorisation ; paiements fractionnés ; paiements en fin de mois ou de trimestre ; paiements à des intermédiaires sans prestation documentée ; paiements vers des pays sans lien avec la prestation ; écritures manuelles passées par des personnes inhabituelles, en dehors des heures ouvrées.

## 17.6 Les tests statistiques : des signaux faibles, jamais des verdicts

**Le score de Beneish** (*M-score*) combine huit ratios (évolution du délai clients, de la marge brute, de la qualité des actifs, du chiffre d'affaires, des amortissements, des frais commerciaux et administratifs, du poids des produits non encaissés et du levier) pour estimer la probabilité qu'une entreprise manipule ses résultats. Dans sa formulation la plus connue, un score supérieur à environ − 1,78 est considéré comme un signal. Le modèle a été construit sur des sociétés cotées américaines : son application à une PME européenne est indicative.

**La loi de Benford** décrit la distribution attendue du premier chiffre dans de nombreux ensembles de données naturelles : le chiffre 1 apparaît en premier dans environ 30,1 % des cas, le 2 dans 17,6 %, le 3 dans 12,5 %, jusqu'au 9 dans environ 4,6 %. Un ensemble de montants (factures, notes de frais, paiements) qui s'en écarte fortement peut signaler des montants fabriqués. Mais de nombreux ensembles légitimes ne suivent pas cette loi (prix fixés, montants plafonnés, petits échantillons).

> ⚠️ **Piège.** Présenter un score de Beneish élevé ou un écart à la loi de Benford comme une preuve de fraude. Ce sont des **signaux** qui orientent les vérifications, au même titre que tout outil automatique de détection.

## 17.7 Les limites de l'analyse documentaire et le recours aux spécialistes forensiques

L'analyse documentaire repère des anomalies ; elle ne prouve pas une fraude. Elle se heurte à trois limites : l'accès limité aux pièces comptables, l'absence de pouvoir d'investigation, et l'ingéniosité de fraudes conçues pour résister aux contrôles habituels.

**Quand recourir à un spécialiste forensique** (juricomptable) :

- des anomalies convergentes et non expliquées sur des montants matériels ;
- des indices de paiements à des agents publics ou de détournements ;
- la nécessité de produire des éléments utilisables en justice ;
- la nécessité d'analyser des données massives (grand livre complet, messageries, dans un cadre légal et contractuel).

Ces travaux sont souvent menés **sous la direction d'avocats**, pour protéger la confidentialité des échanges et la valeur juridique des constats.

## Le fil rouge

> 🧵 **Fil rouge — vendredi 11 décembre 2026.** L'équipe financière d'Altaris et Léa construisent l'EBITDA normalisé de Tejo pour 2025.
>
> | Élément | M€ | Justification |
> |---|---|---|
> | EBITDA présenté | 5,3 | Présentation de la direction |
> | − Plus-value sur la vente d'un terrain | − 0,6 | Non récurrente (acte de vente en data room) |
> | − Reprise de provision sur stocks incluse dans l'EBITDA | − 0,2 | Hors période |
> | + Honoraires de préparation de la vente | + 0,3 | Non récurrents (factures de la banque d'affaires et des conseils) |
> | − Rémunération du fondateur ramenée au niveau du marché | − 0,2 | Rémunération actuelle de 120 k€, contre 320 k€ pour un dirigeant salarié comparable |
> | **= EBITDA normalisé** | **4,6** | |
>
> En parcourant le grand livre, Léa relève **quatorze paiements à Okavango Consultores** entre 2022 et 2025, tous compris entre 95 000 et 99 500 dollars, versés sur un compte à Dubaï. La procédure interne de Tejo impose une double signature au-delà de 100 000 dollars. Elle note : « ✔ Quatorze paiements juste sous le seuil de double signature, vers un compte dans un pays tiers. ◐ Fractionnement probable pour éviter le contrôle interne. » Karim propose à Claire de recommander à Vercors une **revue forensique** de ces flux, sous la direction d'avocats, avant toute signature.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Accepter les ajustements du vendeur | Examiner chaque ajustement dans les deux sens, avec justificatif |
| Considérer comme non récurrente une charge qui revient chaque année | La traiter comme récurrente |
| Juger la rentabilité sans la trésorerie | Rapprocher systématiquement résultat et flux |
| Interpréter un ROE sans le décomposer | Utiliser DuPont pour identifier le rôle du levier |
| Présenter un test statistique comme une preuve | Le traiter comme un signal |
| Poursuivre seul l'analyse d'une fraude probable | Recourir à des spécialistes forensiques, sous la direction d'avocats |

## Bonnes pratiques

- ✅ **P0** — Construire un passage documenté de l'EBITDA présenté à l'EBITDA normalisé.
- ✅ **P0** — Rapprocher résultat et trésorerie sur cinq exercices.
- ✅ **P1** — Examiner le grand livre à la recherche de paiements atypiques (montants, destinataires, pays, seuils).
- ✅ **P1** — Calculer un tableau de bord de ratios sur cinq ans, comparé au secteur.
- ✅ **P2** — Utiliser les tests statistiques pour orienter les vérifications.

## Limites

La normalisation des résultats repose sur des jugements : deux analystes peuvent aboutir à des EBITDA normalisés différents. La transparence des ajustements (justification, source, montant) permet au décideur de juger, et à la négociation de s'appuyer sur des éléments vérifiables.

## Exercice guidé

> 📝 **Exercice.** Une société présente un EBITDA de 8,0 M€. Vous relevez : une indemnité d'assurance de 0,9 M€ reçue après un incendie ; des « coûts de restructuration exceptionnels » de 0,5 M€, présents chaque année depuis quatre ans ; un loyer de 0,2 M€ versé à une SCI détenue par le dirigeant pour un entrepôt dont le loyer de marché est de 0,4 M€ ; un changement de méthode de dépréciation des stocks qui a réduit les dotations de 0,3 M€ (les dotations sont incluses dans l'EBITDA de cette société).
>
> Calculez l'EBITDA normalisé.

**Corrigé.**

| Élément | M€ |
|---|---|
| EBITDA présenté | 8,0 |
| − Indemnité d'assurance (non récurrente) | − 0,9 |
| Coûts de restructuration : récurrents en pratique, **aucun retraitement** | 0 |
| − Loyer ramené au niveau du marché (0,4 − 0,2) | − 0,2 |
| − Effet du changement de méthode (comparabilité) | − 0,3 |
| **= EBITDA normalisé** | **6,6** |

L'EBITDA normalisé est inférieur de 17,5 % à l'EBITDA présenté. Avec un multiple de 8, cela représente une différence de 11,2 M€ de valeur.

## Synthèse

- La **qualité des résultats** s'apprécie par leur récurrence, leur réalité et leur conversion en trésorerie.
- L'**EBITDA normalisé** corrige les éléments non récurrents, hors période, hors marché, de périmètre et de méthode, dans les deux sens.
- La **reconnaissance du chiffre d'affaires** est la première zone de risque.
- Le **rapprochement résultat-trésorerie** est le test le plus robuste.
- Les **ratios**, dont **DuPont** et le **ROIC**, s'interprètent en tendance et par rapport au secteur.
- Les **schémas de fraude** sont connus ; les **tests statistiques** sont des signaux ; les cas sérieux relèvent des **spécialistes forensiques**.

## Auto-évaluation

1. Quelles sont les trois caractéristiques d'un résultat de bonne qualité ?
2. Pourquoi une charge « exceptionnelle » récurrente ne doit-elle pas être réintégrée ?
3. Décomposez un ROE de 15 % obtenu avec une marge nette de 5 %, une rotation de 1,5. Quel est le levier ?
4. Citez quatre indices d'un chiffre d'affaires fictif ou anticipé.
5. Quand faut-il recourir à un spécialiste forensique ?

*Réponses : (1) récurrent, réel, converti en trésorerie ; (2) parce qu'elle fait partie, en pratique, des coûts normaux de l'entreprise ; (3) 0,15 / (0,05 × 1,5) = 2 ; (4) créances qui croissent plus vite que les ventes, pic de ventes en fin d'exercice, retours en début d'exercice suivant, clients non vérifiables, encaissements depuis des comptes inhabituels ; (5) en cas d'anomalies convergentes et matérielles, d'indices de corruption ou de détournement, de besoin de preuves utilisables en justice ou d'analyse de données massives.*

---
