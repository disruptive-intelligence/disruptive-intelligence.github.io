---
title: Chapitre 0.4 — Finance d'entreprise, calculs et outils de travail
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie 0 — Prérequis : comprendre l''entreprise avant de l''analyser'
  - index.md
---

**Objectifs.** Comprendre comment une entreprise se finance et ce que cela implique en termes de risque ; distinguer liquidité et solvabilité ; comprendre l'effet de levier, la valeur temps de l'argent et la différence entre valeur et prix ; maîtriser les calculs de base de l'analyste ; construire un tableau de travail propre et extraire des données de documents.

**Prérequis.** Chapitres 0.1 et 0.3.

> 🎯 **Livrable du chapitre.** Un **classeur de travail** sur trois exercices d'une entreprise réelle, avec onglet de données sources, onglet de calculs (croissance, taux de croissance annuel moyen, marges, part de la dette) et onglet de synthèse, sans aucun chiffre saisi en dur dans les formules.

## 0.4.1 Pourquoi et comment une entreprise se finance

Une entreprise a besoin d'argent pour démarrer, investir, financer ses stocks et ses délais clients, et traverser les périodes difficiles. Elle dispose de deux grandes sources.

**Les capitaux propres** sont apportés par les actionnaires ou associés : apport initial, augmentations de capital, levées de fonds auprès d'investisseurs, bénéfices conservés dans l'entreprise. Ils ne sont pas remboursables à une date fixée, et leur rémunération (les **dividendes**) dépend des résultats et de la décision des associés. Pour l'actionnaire, c'est un placement **risqué** : en cas de faillite, il est payé en dernier, après tous les créanciers.

**La dette** est apportée par des prêteurs : banques, investisseurs obligataires, fournisseurs (via les délais de paiement), sociétés de crédit-bail. Elle doit être remboursée selon un échéancier et porte des intérêts, que l'entreprise doit payer même si elle perd de l'argent.

| Instrument | Fonctionnement | Point d'attention pour l'analyste |
|---|---|---|
| Prêt amortissable | Remboursé par échéances régulières | Échéancier, garanties, clauses (*covenants*) |
| Prêt *in fine* | Intérêts pendant la durée, capital remboursé à la fin | Risque de refinancement à l'échéance |
| Ligne de crédit renouvelable | L'entreprise tire selon ses besoins jusqu'à un plafond | Montant tiré à la clôture, conditions de retrait de la ligne |
| Découvert, facilités de caisse | Financement court terme | Usage permanent = financement structurel déguisé |
| Affacturage | L'entreprise cède ses factures clients à un organisme qui l'avance | Peut masquer la dette réelle et les créances (chapitre 16) |
| Crédit-bail et location | L'entreprise utilise un actif sans le posséder et paie des loyers | Engagement assimilable à de la dette |
| Obligations | Titres de dette souscrits par des investisseurs | Clauses, rang de remboursement |
| Compte courant d'associé | L'associé prête à sa société | Peut être remboursé avant les autres créanciers, ou bloqué |
| Obligations convertibles, BSA AIR | Financements hybrides qui peuvent devenir du capital | Risque de **dilution** des actionnaires existants (chapitre 29) |

> 🔎 **En due diligence.** *Pourquoi ?* La structure de financement détermine qui détient des droits sur l'entreprise et qui sera payé en premier en cas de difficulté. *Où trouver ?* Bilan, annexe (échéancier des dettes, engagements hors bilan), contrats de financement en data room. *Comment analyser ?* Recenser **toutes** les formes de dette, y compris celles qui n'en portent pas le nom. *Quelle décision ?* Déterminer la dette à déduire du prix (chapitres 16 et 18).

## 0.4.2 Liquidité et solvabilité

Ces deux notions sont souvent confondues. Elles répondent pourtant à deux questions différentes.

**La liquidité** : *l'entreprise peut-elle payer ses dettes qui arrivent à échéance dans les prochains mois ?* C'est une question de **court terme**, de trésorerie disponible et d'actifs rapidement transformables en argent.

**La solvabilité** : *la valeur de tout ce que possède l'entreprise couvre-t-elle l'ensemble de ses dettes ?* C'est une question de **long terme**, de structure du bilan.

Une entreprise peut être **solvable mais illiquide** : elle possède un bel immeuble mais ne peut pas payer ses salaires à la fin du mois. Elle peut aussi être **liquide mais insolvable** : elle a de la trésorerie aujourd'hui, mais des dettes à long terme qu'elle ne pourra jamais rembourser.

> 🔎 **En due diligence.** La liquidité se juge avec la trésorerie, les lignes de crédit disponibles et les échéances à venir ; la solvabilité avec les capitaux propres et l'endettement global. Les deux sont développées au chapitre 16.

## 0.4.3 Effet de levier, risque et rendement, valeur et prix

**L'effet de levier financier.** S'endetter permet à l'actionnaire d'investir moins pour un même actif. Si l'actif rapporte plus que le coût de la dette, la rentabilité de l'actionnaire augmente. Mais l'effet joue aussi à la baisse.

> 💡 **Exemple.** Une entreprise possède 10 M€ d'actifs et dégage un résultat d'exploitation de 1 M€ (10 %). Impôt ignoré pour simplifier.
>
> | Scénario | Sans dette (10 M€ de fonds propres) | Avec 5 M€ de dette à 4 % (5 M€ de fonds propres) |
> |---|---|---|
> | Résultat d'exploitation 1 M€ | 1 M€ / 10 M€ = **10 %** | (1 M€ − 0,2 M€) / 5 M€ = **16 %** |
> | Résultat d'exploitation 0,3 M€ | 0,3 / 10 = **3 %** | (0,3 − 0,2) / 5 = **2 %** |
> | Résultat d'exploitation 0,15 M€ | 0,15 / 10 = **1,5 %** | (0,15 − 0,2) / 5 = **− 1 %** (perte) |
>
> La dette amplifie les gains quand tout va bien et les pertes quand tout va mal.

**Risque et rendement.** En finance, un rendement attendu plus élevé est la contrepartie d'un risque plus élevé. Un investisseur exige plus d'une startup que d'une entreprise établie, plus d'un actionnaire que d'un prêteur. Cette exigence de rendement sert de **taux d'actualisation** pour estimer la valeur (0.4.4 et chapitre 18).

**Valeur et prix.** La **valeur** est une estimation de ce que vaut une entreprise compte tenu de ce qu'elle rapportera. Le **prix** est ce qui est effectivement payé lors d'une transaction, fruit d'une négociation. Ils peuvent différer fortement : un acheteur stratégique peut payer plus que la valeur pour un actif qui crée des synergies avec ses activités ; un vendeur pressé peut accepter moins.

**Valeur d'entreprise et valeur des titres.** La **valeur d'entreprise** est la valeur de l'outil économique, quel que soit son mode de financement. La **valeur des capitaux propres** est ce qui revient aux actionnaires. Le lien entre les deux, simplifié, est :

**Valeur des capitaux propres = Valeur d'entreprise − Dette nette**

où la dette nette est la dette financière diminuée de la trésorerie. Si une entreprise vaut 40 M€ et porte 10 M€ de dette nette, ses actions valent 30 M€. Cette relation est au cœur de toute acquisition, et c'est pourquoi la définition précise de la dette nette donne lieu à d'âpres négociations (chapitres 16 et 24).

## 0.4.4 La valeur temps de l'argent et l'actualisation

Un euro aujourd'hui vaut plus qu'un euro dans cinq ans : on peut le placer et obtenir des intérêts, et l'avenir est incertain. **L'actualisation** est le calcul qui ramène à aujourd'hui une somme future.

**Capitalisation (vers le futur).**

- **Variables.** VP = valeur présente ; r = taux annuel ; n = nombre d'années ; VF = valeur future.
- **Formule.** VF = VP × (1 + r)ⁿ.
- **Exemple.** 100 € placés à 5 % pendant 3 ans.
- **Calcul.** 100 × 1,05³ = 100 × 1,157625 = 115,76 €.

**Actualisation (vers le présent).**

- **Formule.** VP = VF / (1 + r)ⁿ.
- **Exemple.** Combien vaut aujourd'hui une somme de 1 000 000 € reçue dans 5 ans, si l'on exige un rendement de 8 % par an ?
- **Calcul.** 1,08⁵ = 1,46933 ; 1 000 000 / 1,46933 = **680 583 €**.
- **Interprétation.** Un investisseur qui exige 8 % est indifférent entre recevoir 680 583 € aujourd'hui ou 1 000 000 € dans 5 ans.
- **Limites.** Le résultat dépend énormément du taux choisi : à 12 %, la même somme ne vaut plus que 567 427 €.
- **Erreur courante.** Additionner des sommes reçues à des dates différentes sans les actualiser, comme si 1 € en 2030 valait 1 € aujourd'hui.

> 🔎 **En due diligence.** *Pourquoi ?* La méthode de valorisation par les flux actualisés (DCF), étudiée au chapitre 18, repose entièrement sur ce mécanisme. *Comment analyser ?* Vérifier toujours le taux d'actualisation retenu et tester la sensibilité du résultat à ce taux. *Quelle décision ?* Juger si une valorisation est robuste ou si elle repose sur un taux complaisant.

## 0.4.5 Les calculs indispensables de l'analyste

**Pourcentage et part.** Part = élément / total. Si un client représente 12,7 M€ sur 41 M€ de chiffre d'affaires, sa part est de 12,7 / 41 = 31 %.

**Variation absolue et relative.** Variation absolue = valeur finale − valeur initiale. Variation relative = (valeur finale − valeur initiale) / valeur initiale. Un chiffre d'affaires qui passe de 37,2 à 41,0 M€ progresse de 3,8 M€ en valeur absolue, soit 10,2 % en valeur relative.

**Point de pourcentage et pourcentage.** Si une marge passe de 10 % à 12 %, elle augmente de **2 points** de pourcentage, mais de **20 %** en valeur relative. Confondre les deux est une erreur fréquente, parfois exploitée dans les présentations commerciales.

**Le taux de croissance annuel moyen (TCAM, ou CAGR en anglais).**

- **Variables.** V₀ = valeur initiale ; Vₙ = valeur finale ; n = nombre d'années entre les deux.
- **Formule.** TCAM = (Vₙ / V₀)^(1/n) − 1.
- **Exemple.** Le chiffre d'affaires d'une entreprise passe de 30,0 M€ en 2021 à 41,0 M€ en 2025, soit 4 années de croissance.
- **Calcul.** 41,0 / 30,0 = 1,3667 ; 1,3667^(1/4) = 1,0812 ; TCAM = **8,1 %** par an.
- **Interprétation.** L'entreprise a crû en moyenne de 8,1 % par an, ce qui donne le même résultat final qu'une croissance régulière de 8,1 % chaque année.
- **Limites.** Le TCAM gomme les variations : une année à + 30 % suivie d'une année à − 10 % peut donner un TCAM flatteur qui cache une forte instabilité.
- **Erreur courante.** Diviser la croissance totale (36,7 %) par le nombre d'années (4) pour obtenir 9,2 % : c'est faux, car la croissance se compose d'une année sur l'autre.

**Les ratios.** Un ratio rapporte deux grandeurs pour les rendre comparables : marge (résultat / chiffre d'affaires), endettement (dette / capitaux propres ou dette / EBE), rotation (créances / chiffre d'affaires × 365, exprimée en jours). Un ratio n'a de sens que **comparé** : dans le temps (même entreprise sur plusieurs années) ou dans l'espace (concurrents du même secteur). Les ratios sont étudiés en détail au chapitre 17.

**Les ordres de grandeur.** Avant tout calcul détaillé, l'analyste vérifie que les chiffres sont plausibles. Une PME de 50 salariés qui déclare 200 M€ de chiffre d'affaires réalise 4 M€ par salarié, ce qui est invraisemblable dans l'industrie (mais possible dans le négoce de matières premières). Ce réflexe de plausibilité détecte un nombre étonnant d'erreurs et de fraudes.

## 0.4.6 Statistiques de base

moyenne, médiane, dispersion, corrélation, probabilités

**Moyenne et médiane.** La moyenne additionne toutes les valeurs et divise par leur nombre ; la médiane est la valeur qui sépare l'échantillon en deux moitiés. Quand quelques valeurs extrêmes existent, la médiane est plus représentative.

> 💡 **Exemple.** Les dix clients d'une entreprise achètent respectivement 0,2 ; 0,3 ; 0,3 ; 0,4 ; 0,4 ; 0,5 ; 0,5 ; 0,6 ; 0,8 et 12 M€. La moyenne est de 1,6 M€ ; la médiane de 0,45 M€. Dire que « le client moyen achète 1,6 M€ » est trompeur : un client écrase tous les autres.

**La dispersion** mesure à quel point les valeurs s'écartent les unes des autres (écart-type, écart entre le minimum et le maximum). Deux entreprises avec la même marge moyenne sur cinq ans peuvent avoir des profils très différents : l'une stable, l'autre alternant années excellentes et pertes.

**Corrélation et causalité.** Deux phénomènes qui évoluent ensemble ne sont pas forcément liés par une relation de cause à effet. Une entreprise dont le chiffre d'affaires augmente en même temps que ses dépenses de marketing n'a pas forcément vendu plus *grâce* au marketing : les deux peuvent dépendre d'un troisième facteur, comme une reprise du marché.

**Les probabilités et l'erreur du taux de base.** Cette notion est essentielle pour comprendre les outils de filtrage (chapitre 21). Imaginons un outil qui compare 10 000 noms de clients à une liste de sanctions. Un seul client figure réellement sur la liste. L'outil détecte ce vrai cas dans 99 % des situations, mais il signale aussi à tort 2 % des noms innocents (homonymes, noms proches).

- Faux positifs : 2 % × 9 999 ≈ **200** alertes à tort.
- Vrais positifs : **≈ 1**.
- Probabilité qu'une alerte corresponde à un vrai cas : 1 / 201 ≈ **0,5 %**.

Une alerte n'est donc presque jamais, en elle-même, une preuve. Ignorer la rareté du phénomène recherché, c'est l'**erreur du taux de base**. Elle explique pourquoi le traitement des alertes demande une méthode rigoureuse, et pourquoi tout score automatique doit être traité comme un signal à vérifier, jamais comme un verdict.

## 0.4.7 Scénarios et analyse de sensibilité

Toute prévision repose sur des hypothèses. **L'analyse de sensibilité** consiste à faire varier une hypothèse à la fois pour voir son effet sur le résultat. **L'analyse de scénarios** fait varier plusieurs hypothèses ensemble pour construire des situations cohérentes (central, favorable, défavorable).

> 💡 **Exemple.** Une entreprise vend 100 000 unités à 50 € avec 30 € de coût variable unitaire et 1,5 M€ de coûts fixes. Résultat : 100 000 × (50 − 30) − 1 500 000 = 500 000 €.
>
> | Hypothèse modifiée | Résultat | Variation |
> |---|---|---|
> | Volume − 10 % | 90 000 × 20 − 1 500 000 = 300 000 € | − 40 % |
> | Prix − 5 % (47,5 €) | 100 000 × 17,5 − 1 500 000 = 250 000 € | − 50 % |
> | Coût variable + 5 % (31,5 €) | 100 000 × 18,5 − 1 500 000 = 350 000 € | − 30 % |
>
> Le résultat est très sensible au prix : une baisse de 5 % du prix fait chuter le résultat de moitié. C'est sur cette hypothèse que l'analyste concentrera ses vérifications.

## 0.4.8 Le tableur, les fichiers et les outils de l'analyste

**Le tableur** (Excel, LibreOffice Calc, Google Sheets) est l'outil de base. Les fonctions les plus utiles, dans leur nom français sous Excel : SOMME, MOYENNE, MEDIANE, MIN, MAX, SI, SIERREUR, NB.SI, SOMME.SI.ENS, RECHERCHEX (ou RECHERCHEV dans les versions anciennes), et les **tableaux croisés dynamiques**, qui permettent de regrouper et totaliser des données par catégorie en quelques clics.

**Les règles d'un classeur de travail professionnel :**

1. **Séparer les données, les calculs et la synthèse** dans des onglets distincts.
2. **Ne jamais saisir de chiffre en dur dans une formule** : chaque hypothèse est dans une cellule identifiée, et les formules y font référence.
3. **Indiquer la source** de chaque donnée saisie (document, page, date de consultation).
4. **Utiliser une convention de couleurs** constante : par exemple, chiffres saisis en bleu, formules en noir, liens vers d'autres onglets en vert.
5. **Contrôler les totaux** : vérifier que le bilan est équilibré, que la somme des parties égale le total.

**Les fichiers CSV et les pièges d'import.** Un fichier CSV est un tableau en texte brut, très utilisé pour échanger des données. Trois pièges classiques : le **séparateur** (point-virgule dans les configurations françaises, virgule ailleurs), le **séparateur décimal** (virgule ou point), et l'**encodage** des caractères (un fichier mal ouvert transforme « é » en « Ã© »). Toujours vérifier quelques lignes après import.

**Extraire des données d'un PDF.** Les comptes et rapports arrivent souvent en PDF. Si le PDF contient du texte, on peut copier les tableaux ou utiliser un outil d'extraction de tableaux ; si c'est une image numérisée, il faut une **reconnaissance optique de caractères** (OCR). Dans tous les cas, **contrôler les totaux** après extraction : un chiffre mal lu (un 8 pris pour un 3) fausse toute l'analyse.

**Les bases de données simples.** Dès qu'on suit plusieurs entreprises ou personnes, un tableau structuré (une ligne par entité, un identifiant unique, des colonnes homogènes, une colonne « source » et une colonne « date ») évite les doublons et les incohérences. C'est le premier pas vers la base de connaissances du chapitre 35.

**Première utilisation de l'intelligence artificielle.** Les assistants d'IA générative aident à extraire des données d'un document, à traduire, à reformuler ou à structurer une note. Trois règles s'imposent dès maintenant, et seront développées au chapitre 37 :

- ne **jamais** reprendre un chiffre, un nom ou une citation produits par une IA sans les vérifier dans la source ;
- ne **jamais** transmettre de données confidentielles d'un client à un outil qui n'a pas été autorisé pour cet usage ;
- toujours demander à l'outil d'indiquer **d'où vient** chaque information, et vérifier que la source existe et dit bien cela.

**Sécuriser ses fichiers.** Nommer les fichiers de façon cohérente (date, client, objet, version), conserver les versions successives, stocker les documents confidentiels dans des espaces protégés et chiffrés, et ne jamais transporter de données de mission sur un support personnel non sécurisé.

## Le fil rouge

> 🧵 **Fil rouge — jeudi 8 octobre 2026.** Léa construit son premier classeur sur Tejo. Elle saisit les chiffres de 2021 à 2025, calcule un taux de croissance annuel moyen de 8,1 % et l'écrit fièrement dans sa note. Karim relit le classeur et pointe deux problèmes.
>
> Le premier : dans la cellule du taux de croissance, Léa a écrit « =(41/30)^(1/4)−1 ». « Si demain on reçoit des comptes corrigés, ta formule ne bougera pas. Fais référence aux cellules. » Le second : les comptes 2021 ont été copiés depuis un PDF numérisé, et le total du bilan 2021 ne tombe pas juste. Après vérification, un « 3 » a été lu comme un « 8 » dans les stocks.
>
> Karim conclut : « Le calcul était juste. Le classeur, lui, n'était pas fiable. En due diligence, un chiffre faux dans un tableau propre est plus dangereux qu'une approximation signalée comme telle. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Confondre points de pourcentage et pourcentage | Préciser toujours l'unité : « + 2 points » ou « + 20 % » |
| Calculer un taux de croissance moyen en divisant la croissance totale par le nombre d'années | Utiliser la formule du TCAM |
| Utiliser la moyenne quand quelques valeurs extrêmes dominent | Regarder aussi la médiane et la concentration |
| Croire qu'une alerte de filtrage est probablement un vrai cas | Raisonner avec le taux de base : la plupart des alertes sont des faux positifs |
| Saisir des chiffres en dur dans les formules | Isoler les hypothèses dans des cellules dédiées |
| Faire confiance à une extraction de PDF ou à une sortie d'IA sans contrôle | Vérifier les totaux et revenir à la source |

## Bonnes pratiques

- ✅ **P0** — Vérifier l'ordre de grandeur de chaque chiffre important avant de l'utiliser.
- ✅ **P0** — Contrôler les totaux après toute saisie ou extraction.
- ✅ **P0** — Ne jamais utiliser une donnée produite par une IA sans l'avoir vérifiée dans une source identifiée.
- ✅ **P1** — Structurer chaque classeur en onglets données, calculs et synthèse, avec la source de chaque donnée.
- ✅ **P1** — Accompagner toute prévision d'une analyse de sensibilité sur ses deux ou trois hypothèses principales.
- ✅ **P2** — Adopter une convention de nommage et de couleur commune à toute l'équipe.

## Limites

Les calculs ne valent que ce que valent les données. Un taux de croissance précis au dixième de point, calculé sur des comptes erronés, donne une **fausse impression de rigueur**. L'analyste doit toujours présenter un résultat chiffré avec le niveau de confiance de ses données d'entrée.

## Exercice guidé

> 📝 **Exercice.**
>
> 1. Un chiffre d'affaires passe de 20 M€ en 2020 à 29 M€ en 2025. Calculez le TCAM.
> 2. La marge d'exploitation passe de 8 % à 6 %. Exprimez la baisse en points et en pourcentage.
> 3. Quelle est la valeur actuelle de 500 000 € reçus dans 3 ans, au taux de 10 % ?
> 4. Une entreprise vaut 25 M€ (valeur d'entreprise). Sa dette financière est de 9 M€ et sa trésorerie de 2 M€. Combien valent ses actions ?
> 5. Un outil de filtrage analyse 50 000 noms. On estime que 5 d'entre eux sont réellement sanctionnés. L'outil signale 1 % des noms innocents et détecte tous les vrais cas. Combien d'alertes faut-il examiner pour trouver ces 5 cas ?

**Corrigé.**

1. 29 / 20 = 1,45 ; n = 5 ans ; 1,45^(1/5) = 1,0772 ; TCAM = **7,7 %**.
2. Baisse de **2 points** ; en relatif, (6 − 8) / 8 = **− 25 %**.
3. 1,10³ = 1,331 ; 500 000 / 1,331 = **375 657 €**.
4. Dette nette = 9 − 2 = 7 M€ ; valeur des actions = 25 − 7 = **18 M€**.
5. Faux positifs : 1 % × 49 995 ≈ 500 ; vrais positifs : 5 ; total ≈ **505 alertes**, dont moins de 1 % correspondent à un vrai cas. D'où l'importance d'une méthode de traitement des alertes efficace (chapitre 21).

## Synthèse

- Une entreprise se finance par **capitaux propres** (risqués, non remboursables) et par **dette** (remboursable, prioritaire).
- **Liquidité** = capacité à payer à court terme ; **solvabilité** = couverture de l'ensemble des dettes.
- L'**effet de levier** amplifie les gains comme les pertes.
- **Valeur des capitaux propres = valeur d'entreprise − dette nette.**
- Un euro futur vaut moins qu'un euro aujourd'hui : c'est l'**actualisation**.
- Le **TCAM** mesure une croissance moyenne composée ; la **médiane** résiste aux valeurs extrêmes ; le **taux de base** explique pourquoi la plupart des alertes sont des faux positifs.
- Un classeur professionnel sépare données, calculs et synthèse, cite ses sources et ne contient aucun chiffre en dur dans les formules.

## Auto-évaluation

1. Pourquoi l'actionnaire supporte-t-il plus de risque que le prêteur ?
2. Donnez un exemple d'entreprise solvable mais illiquide.
3. Comment passe-t-on de la valeur d'entreprise à la valeur des actions ?
4. Pourquoi ne faut-il pas diviser une croissance totale par le nombre d'années ?
5. Qu'est-ce que l'erreur du taux de base ?
6. Citez trois règles d'un classeur de travail professionnel.

*Réponses : (1) parce qu'il est payé en dernier en cas de faillite et que sa rémunération n'est pas garantie ; (2) une entreprise qui possède un immeuble de valeur mais ne peut pas payer ses salaires du mois ; (3) en retirant la dette nette ; (4) parce que la croissance se compose d'une année sur l'autre ; (5) oublier la rareté du phénomène recherché, ce qui conduit à surestimer la probabilité qu'une alerte soit un vrai cas ; (6) séparer données, calculs et synthèse ; ne jamais saisir de chiffre en dur dans une formule ; citer la source de chaque donnée ; contrôler les totaux.*

---
