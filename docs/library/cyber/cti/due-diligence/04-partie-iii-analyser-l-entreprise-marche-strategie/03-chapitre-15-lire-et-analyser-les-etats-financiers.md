---
title: Chapitre 15 — Lire et analyser les états financiers
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie III — Analyser l''entreprise : marché, stratégie, finance'
  - index.md
---

**Objectifs.** Savoir quels documents composent un dossier de comptes et comment les lire ; comprendre les différences entre normes françaises et IFRS, et les réformes de 2025 (France) et 2027 (IFRS 18) ; analyser un compte de résultat par les soldes intermédiaires de gestion ; distinguer EBE et EBITDA ; lire un bilan sous l'angle fonctionnel ; analyser plusieurs exercices et comparer au secteur ; exploiter les documents internes de gestion et construire une base financière historique.

**Prérequis.** Chapitres 0.3, 0.4 et 10.

> 🎯 **Livrable du chapitre.** Une **base financière historique** (*databook*) sur cinq exercices : compte de résultat en soldes intermédiaires, bilan fonctionnel, principaux ratios, retraitements de présentation documentés, et rapprochement avec les comptes publiés.

## 15.1 Le dossier de comptes et le rapport du commissaire aux comptes

Un dossier complet comprend :

| Document | Contenu | Ce que l'analyste y cherche |
|---|---|---|
| **Bilan, compte de résultat, annexe** | Les comptes annuels proprement dits | Les chiffres, et surtout les explications et engagements de l'annexe |
| **Rapport de gestion** | Commentaire de la direction sur l'exercice, perspectives, risques, filiales | Les explications données, les risques reconnus, les silences |
| **Rapport du commissaire aux comptes** | Opinion sur les comptes, justification des appréciations, observations | Toute réserve, observation, ou point clé de l'audit |
| **Rapport spécial sur les conventions réglementées** | Conventions entre la société et ses dirigeants ou actionnaires | Parties liées, conflits d'intérêts (chapitre 20) |
| **Comptes consolidés** (si le groupe en établit) | Le groupe vu comme une seule entité | Le périmètre réel, la dette du groupe, les écarts d'acquisition |
| **Liasse fiscale** (non publique, en data room) | Tableaux normalisés transmis à l'administration fiscale | Détails des charges, provisions, déficits |

**Lire le rapport du commissaire aux comptes en premier.** Il oriente toute la lecture. Outre l'opinion (chapitre 0.3), deux rubriques sont précieuses :

- la **justification des appréciations** (ou, pour les entités d'intérêt public, les **points clés de l'audit**) : le commissaire y indique les sujets qui ont demandé le plus de jugement (valorisation des stocks, reconnaissance du chiffre d'affaires sur les contrats longs, dépréciation de créances) ; ce sont des zones de risque ;
- les **observations** : elles attirent l'attention sur un point important sans remettre en cause l'opinion (incertitude sur la continuité d'exploitation, changement de méthode).

## 15.2 Normes françaises, IFRS et réformes récentes

**Les normes françaises** (Plan comptable général, règlement ANC 2014-03, et règlement ANC 2020-01 pour les comptes consolidés) s'appliquent aux comptes individuels de toutes les sociétés françaises et aux comptes consolidés des groupes non cotés qui n'optent pas pour les IFRS. **Les IFRS** s'appliquent obligatoirement aux comptes consolidés des sociétés cotées de l'Union, et sur option à d'autres. Les sociétés étrangères appliquent leurs propres normes nationales (par exemple le référentiel portugais pour Tejo).

**Quelques différences importantes pour l'analyste :**

| Sujet | Normes françaises | IFRS |
|---|---|---|
| Contrats de location | En principe, loyer en charge (sauf crédit-bail retraité en consolidation selon les cas) | IFRS 16 : le locataire inscrit au bilan un droit d'utilisation et une dette de loyers ; le loyer est remplacé par un amortissement et des intérêts |
| Écarts d'acquisition | Amortissables sous conditions, ou non amortis avec test de dépréciation | Non amortis, test de dépréciation annuel |
| Tableau des flux de trésorerie | Non obligatoire dans les comptes individuels | Obligatoire |
| Présentation du compte de résultat | Par nature, modèle normé | Par nature ou par fonction, nouvelle structure avec IFRS 18 |

> ⚠️ **Piège.** Comparer l'EBITDA d'une société en IFRS avec celui d'une société en normes françaises sans retraitement. Avec IFRS 16, les loyers disparaissent des charges d'exploitation : l'EBITDA d'une entreprise qui loue ses locaux et ses véhicules est mécaniquement plus élevé, et sa dette aussi.

**La réforme française de 2025.** Le règlement ANC n° 2022-06, applicable aux exercices ouverts depuis le 1er janvier 2025, modernise les états financiers : le résultat exceptionnel est réservé aux éléments liés à un **événement majeur et inhabituel**, la technique des transferts de charges est supprimée, et la nomenclature des comptes et les modèles d'états financiers sont refondus. Conséquence pour l'analyste : des éléments autrefois classés en exceptionnel (cessions d'immobilisations, certaines indemnités) se retrouvent dans le résultat courant à partir de 2025. **Une comparaison 2024-2025 doit neutraliser ces reclassements.**

**La norme IFRS 18, applicable en 2027.** Adoptée par l'Union européenne par le règlement (UE) 2026/338 du 13 février 2026, elle remplace la norme actuelle de présentation (IAS 1) pour les exercices ouverts à compter du 1er janvier 2027. Elle impose de classer les produits et charges en catégories (exploitation, investissement, financement), introduit des sous-totaux obligatoires (notamment un résultat opérationnel défini), et encadre les **indicateurs de performance définis par la direction** (les « EBITDA ajusté » et autres indicateurs maison), qui devront être expliqués et rapprochés dans l'annexe. Son application est **rétrospective** : les comptes 2027 comporteront des comparatifs 2026 retraités.

> 🗓 **Vérifié le 08/10/2026** — Règlement ANC n° 2022-06 : exercices ouverts à compter du 01/01/2025. IFRS 18 : règlement (UE) 2026/338 du 13/02/2026, publié au JOUE le 16/02/2026, applicable aux exercices ouverts à compter du 01/01/2027.

> 🔎 **En due diligence.** Ces deux réformes créent des **ruptures de séries** : un indicateur peut changer sans que la réalité économique ait changé. L'analyste reconstitue des séries homogènes et documente chaque retraitement. À l'inverse, l'encadrement des indicateurs maison par IFRS 18 facilitera, à partir de 2027, l'analyse des « résultats ajustés » présentés par les sociétés cotées.

## 15.3 Le compte de résultat et les soldes intermédiaires de gestion

**Les soldes intermédiaires de gestion (SIG)** décomposent le compte de résultat en étapes qui ont chacune un sens économique :

| Solde | Calcul | Signification |
|---|---|---|
| **Marge commerciale** | Ventes de marchandises − coût d'achat des marchandises vendues | Pour l'activité de négoce |
| **Production de l'exercice** | Production vendue + production stockée + production immobilisée | Pour l'activité de fabrication |
| **Valeur ajoutée** | Marge commerciale + production − consommations en provenance de tiers | Richesse créée par l'entreprise |
| **Excédent brut d'exploitation (EBE)** | Valeur ajoutée + subventions d'exploitation − impôts et taxes − charges de personnel | Performance de l'activité avant amortissements, financement et impôt |
| **Résultat d'exploitation** | EBE + reprises et autres produits − dotations et autres charges | Performance après usure de l'outil |
| **Résultat courant avant impôt** | Résultat d'exploitation ± résultat financier | Après coût du financement |
| **Résultat exceptionnel** | Produits − charges exceptionnels (définition restreinte depuis 2025) | Éléments majeurs et inhabituels |
| **Résultat net** | Résultat courant ± exceptionnel − participation des salariés − impôt | Résultat final |

**EBE et EBITDA.** L'EBE est un solde défini par les normes françaises. L'**EBITDA** (*Earnings Before Interest, Taxes, Depreciation and Amortization*) n'est défini par aucune norme : chaque entreprise le calcule à sa façon. Les écarts entre les deux tiennent notamment au traitement des autres produits et charges d'exploitation, des provisions, des loyers (IFRS 16) et des éléments non récurrents. **Toujours demander la définition exacte** de l'EBITDA utilisé et le **rapprochement** avec le compte de résultat.

**L'analyse des marges** consiste à suivre chaque solde en pourcentage du chiffre d'affaires sur plusieurs années : taux de marge brute, taux de valeur ajoutée, taux d'EBE, taux de résultat d'exploitation, taux de résultat net. Une variation s'explique toujours : prix, volumes, mix de produits, coûts des matières, salaires, sous-activité.

## 15.4 Le bilan sous l'angle fonctionnel

**Le bilan fonctionnel** reclasse les postes selon leur rôle dans le fonctionnement de l'entreprise, ce qui permet de comprendre l'équilibre de son financement.

| Notion | Calcul | Signification |
|---|---|---|
| **Fonds de roulement net global (FRNG)** | Ressources stables (capitaux propres, provisions, dettes financières à long terme) − emplois stables (immobilisations) | Excédent de ressources durables disponible pour financer le cycle d'exploitation |
| **Besoin en fonds de roulement (BFR)** | Stocks + créances d'exploitation − dettes d'exploitation (fournisseurs, dettes fiscales et sociales) | Argent immobilisé par le cycle d'exploitation |
| **Trésorerie nette** | FRNG − BFR = trésorerie active − concours bancaires courants | Ce qui reste, ou ce qui manque |

> 💡 **Exemple** (bilan de la PME du chapitre 0.3, en milliers d'euros).
> - Ressources stables = 4 050 (capitaux propres) + 250 (provisions) + 3 900 (emprunts) = **8 200** ; emplois stables = 4 500 ; **FRNG = 3 700**.
> - BFR = 2 100 + 3 400 + 400 − 2 300 − 500 = **3 100**.
> - Trésorerie nette = 3 700 − 3 100 = **600**, ce qui correspond bien à la trésorerie du bilan.
>
> **Interprétation.** Le fonds de roulement couvre le BFR, mais de peu : si le BFR augmente de 20 % avec la croissance (+ 620), la trésorerie devient négative et l'entreprise doit recourir à des crédits à court terme.

**La lecture financière** (ou liquidité-exigibilité), utilisée par les prêteurs, classe les actifs selon leur liquidité et les dettes selon leur échéance. Elle sert à apprécier la capacité à rembourser (chapitre 16).

## 15.5 Lecture pluriannuelle et comparaison sectorielle

**L'analyse en pourcentage** (*common size*) exprime chaque poste du compte de résultat en pourcentage du chiffre d'affaires, et chaque poste du bilan en pourcentage du total. Elle rend les années et les entreprises comparables, et fait ressortir les évolutions anormales.

**L'analyse des variations** examine, pour chaque poste, la variation d'une année sur l'autre et son explication. Toute variation significative doit pouvoir être expliquée par un événement identifiable.

**La comparaison sectorielle** situe les ratios de l'entreprise par rapport à ceux de ses concurrents (comptes publiés, bases commerciales, études sectorielles, statistiques publiques). Une marge très supérieure à celle du secteur n'est pas forcément une bonne nouvelle : elle doit être **expliquée** (chapitre 0.2).

## 15.6 Trouver les comptes, exploiter les documents internes et construire la base historique

**Trouver les comptes publiés** : registres (chapitre 8), sites des sociétés cotées. Pour une société étrangère, chaque pays a ses règles de publication. Si les comptes sont confidentiels ou absents, on recourt aux documents internes dans une mission collaborative, ou à des indicateurs indirects dans une mission documentaire (chapitre 11).

**Les documents internes de gestion**, demandés en data room, sont souvent plus utiles que les comptes publiés :

| Document | Intérêt | Point d'attention |
|---|---|---|
| **Reporting mensuel** | Évolution fine de l'activité, saisonnalité, tendance récente | Non audité ; rapprocher avec les comptes annuels |
| **Budget et réalisé** | Capacité de la direction à prévoir | Écarts systématiques révélateurs (chapitre 18) |
| **Situations intermédiaires** | Activité depuis la dernière clôture | Moins de contrôles, retraitements de fin d'année absents |
| **Comptabilité analytique** | Marges par produit, client, site | Méthodes de répartition des coûts parfois arbitraires |
| **Balance âgée clients et fournisseurs** | Ancienneté des créances et dettes | Indispensable pour la qualité des créances (chapitre 16) |
| **Grand livre** | Toutes les écritures | Recherche de paiements atypiques (chapitre 17) |

**La base financière historique** (*databook*) rassemble sur cinq ans, si possible, toutes ces données dans une présentation **homogène** (chapitre 10) : même nomenclature, même périmètre, retraitements documentés (changements de normes, de méthodes, de périmètre), rapprochement avec les comptes publiés ou certifiés. C'est le socle de toute l'analyse des chapitres 16 à 18.

## Le fil rouge

> 🧵 **Fil rouge — lundi 7 décembre 2026.** Léa et l'équipe financière d'Altaris construisent la base historique de Tejo, qui publie ses comptes selon le référentiel comptable portugais. Trois constats ressortent.
>
> **Premier constat.** Le rapport du commissaire aux comptes portugais sur les comptes 2025 contient une **observation** : il attire l'attention sur la recouvrabilité des créances sur le client public angolais, dont une partie est échue depuis plus de 180 jours.
>
> **Deuxième constat.** L'EBITDA 2025 présenté par la direction (5,3 M€) inclut un produit de 0,6 M€ tiré de la vente d'un terrain, classé en « autres produits d'exploitation ». Ce produit ne se reproduira pas.
>
> **Troisième constat.** Le reporting mensuel montre que le chiffre d'affaires du premier semestre 2026 est en baisse de 6 % par rapport au premier semestre 2025, alors que le plan d'affaires du vendeur prévoit une hausse de 9 % sur l'année.
>
> Claire Vasseur résume pour Hélène Marchetti : « Les comptes ne sont pas faux. Mais l'EBITDA présenté est flatté par un élément non récurrent, une partie des créances est douteuse, et l'année en cours ne suit pas le plan. On va le traduire en chiffres au chapitre suivant. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Lire les chiffres avant le rapport du commissaire aux comptes | Commencer par le rapport et l'annexe |
| Utiliser l'EBITDA présenté par la direction sans sa définition | Demander la définition et le rapprochement |
| Comparer IFRS et normes françaises sans retraitement | Neutraliser IFRS 16 et les autres différences |
| Comparer 2024 et 2025 sans tenir compte de la réforme ANC | Neutraliser les reclassements du résultat exceptionnel |
| S'arrêter aux comptes annuels | Exploiter le reporting mensuel et les situations intermédiaires |
| Mélanger des sources dans la base historique | Documenter la source et les retraitements de chaque chiffre |

## Bonnes pratiques

- ✅ **P0** — Lire le rapport du commissaire aux comptes et l'annexe avant toute analyse chiffrée.
- ✅ **P0** — Exiger la définition et le rapprochement de tout indicateur « maison ».
- ✅ **P1** — Construire une base historique homogène sur cinq exercices, rapprochée des comptes certifiés.
- ✅ **P1** — Analyser la période récente (reporting mensuel, situations intermédiaires).
- ✅ **P2** — Anticiper l'effet d'IFRS 18 sur les séries des sociétés cotées à partir de 2027.

## Limites

Les comptes décrivent le passé, selon des conventions. Même certifiés, ils reposent sur des estimations. L'analyse financière documentaire ne remplace pas une due diligence financière approfondie menée par des spécialistes ayant accès à l'ensemble des données comptables, ni un audit.

## Exercice guidé

> 📝 **Exercice.** Une société présente, en milliers d'euros : capitaux propres 6 000 ; provisions pour risques 400 ; emprunts à long terme 5 000 ; immobilisations nettes 9 000 ; stocks 3 000 ; créances clients 4 100 ; dettes fournisseurs 2 800 ; dettes fiscales et sociales 1 200 ; trésorerie active 300 ; concours bancaires courants 1 000.
>
> 1. Calculez le FRNG, le BFR et la trésorerie nette.
> 2. Interprétez.

**Corrigé.**

1. FRNG = (6 000 + 400 + 5 000) − 9 000 = **2 400**. BFR = 3 000 + 4 100 − 2 800 − 1 200 = **3 100**. Trésorerie nette = 2 400 − 3 100 = **− 700**. Vérification : trésorerie active − concours bancaires = 300 − 1 000 = − 700. Les deux calculs concordent. **C'est le réflexe attendu** : quand ils ne concordent pas, un poste manque ou est mal classé (autres créances, autres dettes), et il faut le trouver avant d'interpréter.
2. Le fonds de roulement ne couvre pas le BFR, et l'entreprise finance une partie de son cycle d'exploitation par des **crédits à court terme**, ce qui la rend dépendante du renouvellement de ses lignes bancaires.

## Synthèse

- Un dossier de comptes se lit en commençant par le **rapport du commissaire aux comptes** et l'**annexe**.
- **Normes françaises** et **IFRS** diffèrent sur des points matériels (locations, écarts d'acquisition, présentation).
- La **réforme ANC de 2025** restreint le résultat exceptionnel ; **IFRS 18** transforme la présentation en 2027 : deux ruptures de séries à neutraliser.
- Les **SIG** donnent du sens au compte de résultat ; l'**EBITDA** n'est défini par aucune norme.
- Le **bilan fonctionnel** relie FRNG, BFR et trésorerie nette.
- La **base historique** homogène, nourrie des documents internes, est le socle de l'analyse.

## Auto-évaluation

1. Quelles rubriques du rapport du commissaire aux comptes faut-il lire en priorité ?
2. Pourquoi IFRS 16 augmente-t-il l'EBITDA ?
3. Qu'a changé le règlement ANC n° 2022-06 pour le résultat exceptionnel ?
4. Que change IFRS 18 à partir de 2027 ?
5. Donnez la relation entre FRNG, BFR et trésorerie nette.
6. Pourquoi le reporting mensuel est-il précieux en due diligence ?

*Réponses : (1) l'opinion, la justification des appréciations ou points clés de l'audit, les observations ; (2) parce que les loyers sont remplacés par un amortissement et des intérêts, qui sont sous l'EBITDA ; (3) il le réserve aux éléments liés à un événement majeur et inhabituel ; (4) des catégories et sous-totaux obligatoires dans le compte de résultat et l'encadrement des indicateurs définis par la direction, avec application rétrospective ; (5) trésorerie nette = FRNG − BFR ; (6) parce qu'il montre la tendance récente et la saisonnalité, que les comptes annuels ne montrent pas.*

---
