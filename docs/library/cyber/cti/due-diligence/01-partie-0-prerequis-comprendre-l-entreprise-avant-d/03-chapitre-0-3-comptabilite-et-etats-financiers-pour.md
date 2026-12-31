---
title: Chapitre 0.3 — Comptabilité et états financiers pour débutants
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie 0 — Prérequis : comprendre l''entreprise avant de l''analyser'
  - index.md
---

**Objectifs.** Comprendre pourquoi et comment une entreprise tient une comptabilité ; distinguer revenu, charge et investissement ; lire un bilan, un compte de résultat et un tableau de flux simples ; comprendre pourquoi une entreprise bénéficiaire peut manquer de trésorerie ; savoir où trouver les comptes et ce qu'on peut légalement en cacher.

**Prérequis.** Chapitre 0.1.

> 🎯 **Livrable du chapitre.** Un **tableau de lecture** des comptes déposés d'une PME réelle sur deux exercices : chiffre d'affaires, résultat d'exploitation, résultat net, capitaux propres, dettes financières, trésorerie, avec une phrase d'interprétation pour chaque poste.

## 0.3.1 Pourquoi les entreprises tiennent une comptabilité

La comptabilité enregistre toutes les opérations d'une entreprise selon des règles communes, pour trois raisons : **informer** (associés, banques, partenaires), **calculer l'impôt** et **prouver** (en cas de litige ou de contrôle).

**Les règles.** En France, les comptes individuels des sociétés suivent le **Plan comptable général (PCG)**, établi par l'Autorité des normes comptables (ANC). Les groupes cotés dans l'Union européenne établissent leurs comptes consolidés selon les **normes internationales IFRS**. Les deux systèmes partagent la même logique, mais divergent sur de nombreux points (chapitre 15).

**L'exercice comptable** est la période, généralement de 12 mois, au terme de laquelle les comptes sont arrêtés. Il ne coïncide pas forcément avec l'année civile : beaucoup d'entreprises clôturent au 31 mars, au 30 juin ou au 30 septembre.

**Les grandes étapes annuelles.** La direction arrête les comptes après la clôture ; les associés les **approuvent** en assemblée dans les six mois suivant la clôture ; la société les **dépose au greffe** du tribunal de commerce dans le mois qui suit l'approbation (deux mois en cas de dépôt électronique). Les comptes déposés deviennent alors, sauf option de confidentialité, consultables par tous.

**Comptabilité générale et comptabilité de gestion.** La comptabilité générale, obligatoire, produit les comptes officiels. La comptabilité analytique ou de gestion, interne et facultative, ventile les coûts et les marges par produit, client, site ou activité. Elle est rarement publique, mais c'est elle qui permet de comprendre réellement une entreprise : l'analyste la demande en data room (chapitre 10).

## 0.3.2 Revenu, charge, investissement : une distinction décisive

**Un produit** (ou revenu) est une ressource gagnée par l'entreprise : principalement le chiffre d'affaires, c'est-à-dire les ventes.

**Une charge** est une ressource consommée pendant l'exercice pour produire ce chiffre d'affaires : achats, salaires, loyers, énergie. Elle diminue le résultat de l'exercice.

**Un investissement** (ou immobilisation) est une dépense qui procure un avantage pendant **plusieurs exercices** : une machine, un bâtiment, un logiciel, un brevet. Il n'est pas passé en charge en une fois : il est inscrit à l'actif du bilan et **amorti** progressivement (0.3.6).

> 💡 **Exemple.** Une entreprise achète une machine de 500 000 € qui servira 10 ans. Si elle l'enregistrait en charge, son résultat de l'année serait amputé de 500 000 €. En la traitant comme un investissement amorti sur 10 ans, elle constate une charge d'amortissement de 50 000 € par an.

> ⚠️ **Piège.** La frontière entre charge et investissement peut être utilisée pour **embellir** un résultat. Inscrire à l'actif des dépenses qui sont en réalité des charges (frais de développement sans perspective réelle, réparations ordinaires présentées comme des améliorations) gonfle artificiellement le bénéfice. C'est un signal classique de manipulation comptable (chapitre 17).

## 0.3.3 Actif, passif et capitaux propres : le bilan

Le **bilan** est une photographie de l'entreprise à une date donnée, la date de clôture. Il répond à deux questions : *qu'est-ce que l'entreprise possède ou contrôle ?* (l'**actif**) et *comment cela a-t-il été financé ?* (le **passif**, qui comprend les **capitaux propres** et les **dettes**).

Il obéit à une équation toujours vraie : **Actif = Capitaux propres + Dettes**.

Voici un bilan simplifié d'une PME industrielle fictive, en milliers d'euros.

| Actif | 31/12/2025 | Passif | 31/12/2025 |
|---|---|---|---|
| **Actif immobilisé** | | **Capitaux propres** | |
| Bâtiments et machines (valeur nette) | 4 200 | Capital social | 1 000 |
| Logiciels et brevets | 300 | Réserves et résultats antérieurs | 2 600 |
| | | Résultat de l'exercice | 450 |
| **Actif circulant** | | **Provisions** | 250 |
| Stocks | 2 100 | **Dettes** | |
| Créances clients | 3 400 | Emprunts bancaires | 3 900 |
| Autres créances | 400 | Dettes fournisseurs | 2 300 |
| Trésorerie | 600 | Dettes fiscales et sociales | 500 |
| **Total actif** | **11 000** | **Total passif** | **11 000** |

**Comment le lire en trente secondes.** L'entreprise possède 4,5 M€ d'actifs durables et 6,5 M€ d'actifs liés à son exploitation courante, dont seulement 0,6 M€ de trésorerie. Elle est financée pour 4,05 M€ par ses actionnaires (capitaux propres) et pour 3,9 M€ par les banques. Ses clients lui doivent 3,4 M€, et elle doit 2,3 M€ à ses fournisseurs.

**Les capitaux propres** représentent ce qui appartient aux actionnaires une fois toutes les dettes payées, en valeur comptable : les apports (capital) et les bénéfices accumulés non distribués (réserves). Ils servent de **coussin** pour absorber les pertes.

> 🚩 **Signal d'alerte.** Des capitaux propres négatifs, ou devenus inférieurs à la moitié du capital social. La loi oblige alors la société à consulter ses associés sur la poursuite de l'activité et à régulariser la situation dans un délai donné ; la décision est publiée. C'est l'un des indicateurs publics les plus nets de fragilité.

## 0.3.4 Bénéfice ou trésorerie

la distinction la plus importante du cours

**Le bénéfice** (ou résultat) est la différence entre les produits et les charges **de l'exercice**, selon les règles comptables. Il est enregistré au moment où la vente est réalisée, pas au moment où le client paie.

**La trésorerie** est l'argent réellement disponible sur les comptes bancaires. Elle varie au rythme des **encaissements et décaissements**.

L'écart entre les deux vient de plusieurs décalages :

- **Les délais clients** : une vente facturée en décembre et payée à 90 jours augmente le bénéfice de l'année, mais n'apporte aucun euro avant mars.
- **Les stocks** : acheter des matières premières consomme de la trésorerie immédiatement, mais ne crée aucune charge tant qu'elles ne sont pas consommées.
- **Les investissements** : une machine payée comptant consomme toute la trésorerie, mais ne pèse sur le résultat que par l'amortissement annuel.
- **Les remboursements d'emprunt** : ils consomment de la trésorerie, mais ne sont pas des charges (seuls les intérêts le sont).

> 💡 **Exemple.** Une entreprise vend pour 1 M€ en décembre avec une marge de 20 %. Son bénéfice augmente de 200 000 €. Mais elle a payé ses fournisseurs 800 000 € en novembre, et ses clients ne paieront qu'en mars. En décembre, elle a donc **décaissé** 800 000 € et encaissé zéro. Si elle n'a pas de réserves ou de crédit, elle ne peut plus payer ses salaires de janvier, alors qu'elle est **bénéficiaire**.

**C'est la première cause de défaillance des entreprises en croissance** : plus elles vendent, plus elles doivent financer les décalages. Cette mécanique s'appelle le **besoin en fonds de roulement** (BFR) ; elle est expliquée en détail au chapitre 16.

> 🔎 **En due diligence.** *Pourquoi ?* Un bénéfice n'est qu'une opinion comptable ; la trésorerie est un fait. Une entreprise ne fait pas faillite parce qu'elle n'est pas rentable, mais parce qu'elle ne peut plus payer. *Où trouver ?* Tableau des flux de trésorerie, relevés bancaires en data room, évolution des créances, des stocks et des dettes fournisseurs d'un bilan à l'autre. *Comment analyser ?* Comparer le résultat et la trésorerie générée par l'activité sur plusieurs années. *Quelle décision ?* Apprécier la **qualité** des résultats (chapitre 17) et les besoins de financement futurs.

## 0.3.5 Les trois états financiers et leur articulation

| État | Question à laquelle il répond | Nature |
|---|---|---|
| **Bilan** | Que possède l'entreprise et comment est-elle financée, à la date de clôture ? | Photographie à une date |
| **Compte de résultat** | Combien a-t-elle gagné ou perdu pendant l'exercice ? | Film de l'exercice, en logique comptable |
| **Tableau des flux de trésorerie** | D'où vient et où est allé l'argent pendant l'exercice ? | Film de l'exercice, en logique de caisse |

**Le compte de résultat** part du chiffre d'affaires et retire successivement les différentes catégories de charges. Une version simplifiée, pour la même PME, en milliers d'euros :

| Poste | 2025 |
|---|---|
| Chiffre d'affaires | 12 000 |
| − Achats consommés | − 5 400 |
| − Charges externes (sous-traitance, loyers, énergie) | − 2 100 |
| − Salaires et charges sociales | − 3 300 |
| − Impôts et taxes | − 150 |
| **= Excédent brut d'exploitation (EBE)** | **1 050** |
| − Dotations aux amortissements et provisions | − 450 |
| **= Résultat d'exploitation** | **600** |
| − Charges financières (intérêts) | − 150 |
| **= Résultat courant avant impôt** | **450** |
| ± Résultat exceptionnel | 150 |
| − Impôt sur les sociétés | − 150 |
| **= Résultat net** | **450** |

**L'excédent brut d'exploitation (EBE)** mesure ce que l'activité courante dégage avant les amortissements, les intérêts et l'impôt. C'est l'équivalent français approximatif de l'**EBITDA** anglo-saxon ; les différences entre les deux sont expliquées au chapitre 15.

> 🗓 **Vérifié le 08/10/2026** — Depuis les exercices ouverts le 1er janvier 2025, le règlement ANC n° 2022-06 réserve le **résultat exceptionnel** aux produits et charges directement liés à un événement majeur et inhabituel. Des éléments autrefois classés en exceptionnel (par exemple les cessions d'immobilisations) relèvent désormais du résultat courant. Pour comparer des comptes de 2024 et de 2025, l'analyste doit donc vérifier si les classements ont changé (chapitre 15).

**Comment les trois états s'articulent.** Le résultat net du compte de résultat vient s'ajouter aux capitaux propres du bilan. La variation de trésorerie du tableau des flux est égale à la variation de la ligne « trésorerie » entre deux bilans. Un analyste vérifie toujours ces liens : s'ils ne tombent pas juste, il y a une erreur dans les données ou dans sa compréhension.

> ⚠️ **Piège.** Chercher le tableau des flux de trésorerie dans les comptes déposés d'une petite société française. Les comptes individuels établis selon le PCG **n'imposent pas** ce tableau ; il est obligatoire dans les comptes consolidés. L'analyste doit souvent le **reconstituer** lui-même à partir de deux bilans successifs et du compte de résultat (méthode enseignée au chapitre 16).

**La liasse fiscale.** Les entreprises déposent auprès de l'administration fiscale une série de formulaires normalisés (tableaux 2050 à 2059 pour le régime réel normal, 2033 pour le régime simplifié). Ces tableaux ne sont pas publics, mais ils sont souvent remis en data room et constituent une source très structurée.

## 0.3.6 Amortissements, provisions et dépréciations

**L'amortissement** répartit le coût d'un investissement sur sa durée d'utilisation. Une machine de 500 000 € utilisée 10 ans donne 50 000 € de charge d'amortissement par an (amortissement linéaire). Sa valeur au bilan diminue d'autant chaque année.

**La provision** constate un **risque ou une charge probable** dont le montant ou la date ne sont pas certains : un litige en cours, une garantie à honorer, une restructuration annoncée. Elle réduit le résultat dès qu'elle est constituée, avant même la sortie d'argent.

**La dépréciation** constate une **perte de valeur** d'un actif : un stock devenu invendable, une créance sur un client en difficulté, une participation dont la valeur a baissé.

Ces trois mécanismes reposent sur des **estimations de la direction**. C'est pourquoi ils sont si importants pour l'analyste : une provision insuffisante embellit le résultat aujourd'hui et crée une mauvaise surprise demain ; une provision excessive peut servir à « lisser » les résultats d'une année sur l'autre.

> 🔎 **En due diligence.** *Pourquoi ?* Les provisions et dépréciations sont le terrain privilégié des jugements comptables, et donc des manipulations. *Où trouver ?* Annexe des comptes (tableau des provisions), rapports du commissaire aux comptes, dossiers contentieux. *Comment analyser ?* Comparer les provisions aux risques identifiés par ailleurs (litiges, créances douteuses). *Quelle décision ?* Ajuster le résultat retenu et identifier les passifs à couvrir contractuellement (chapitre 24).

## 0.3.7 Comptes sociaux, comptes consolidés, commissaire aux comptes et confidentialité

**Les comptes sociaux** (ou individuels) sont ceux d'une seule société. **Les comptes consolidés** présentent un groupe comme s'il s'agissait d'une seule entité : les opérations entre sociétés du groupe sont éliminées, et les filiales sont intégrées ligne à ligne. Pour comprendre un groupe, il faut ses comptes consolidés : les comptes sociaux de la société mère, seuls, ne montrent que des participations et des dividendes.

**Le commissaire aux comptes (CAC)** certifie que les comptes sont réguliers, sincères et donnent une image fidèle. Sa nomination est obligatoire notamment pour les sociétés qui dépassent deux des trois seuils suivants : 5 M€ de total de bilan, 10 M€ de chiffre d'affaires hors taxes, 50 salariés. Son rapport contient une **opinion** :

| Opinion | Signification pour l'analyste |
|---|---|
| Certification sans réserve | Les comptes donnent une image fidèle, selon le CAC |
| Certification avec réserve | Désaccord ou limitation sur un point précis : **lire le point en question** |
| Refus de certifier | Problème grave ou impossibilité de se prononcer : signal d'alerte majeur |

Le rapport peut aussi contenir une **observation** qui attire l'attention sur un point sans le contester (une incertitude sur la continuité d'exploitation, par exemple). Elle doit toujours être lue.

**L'option de confidentialité.** Le droit français permet à certaines sociétés de limiter la publicité de leurs comptes :

| Catégorie comptable | Ce qui peut rester confidentiel |
|---|---|
| Micro-entreprise | L'intégralité des comptes annuels |
| Petite entreprise | Le compte de résultat |
| Moyenne entreprise | Publication possible d'une présentation simplifiée du bilan et de l'annexe |

> 🗓 **Vérifié le 08/10/2026** — Seuils de nomination du CAC et catégories comptables issus du décret n° 2024-152 du 28 février 2024. L'option de confidentialité ne s'applique pas à certaines entités (sociétés cotées, établissements de crédit, assurances, notamment).

**La norme IFRS 18.** Pour les groupes qui appliquent les IFRS, la norme IFRS 18, publiée par l'IASB en 2024, remplacera la norme de présentation actuelle pour les exercices ouverts à compter du 1er janvier 2027. Elle impose de nouveaux sous-totaux dans le compte de résultat et encadre les indicateurs de performance « maison » utilisés par la direction. L'analyste devra en tenir compte pour comparer les exercices avant et après 2027 (chapitre 15).

> 🔎 **En due diligence.** *Pourquoi ?* La confidentialité des comptes est **légale** : son usage n'est pas en soi un signal d'alerte, mais il réduit l'information disponible. *Où trouver ?* Comptes déposés au greffe (via le RNE, Infogreffe ou l'Annuaire des Entreprises) ; à défaut, demande directe à l'entreprise, rapports de solvabilité commerciaux, informations bancaires lorsqu'elles sont accessibles. *Comment analyser ?* Noter précisément ce qui est publié, ce qui ne l'est pas et pourquoi. *Quelle décision ?* Déterminer si une mission purement documentaire suffit ou si un accès à l'entreprise est nécessaire.

## 0.3.8 Pourquoi la comptabilité ne reflète pas toujours la réalité économique

La comptabilité est un langage normalisé, pas une vérité. Plusieurs raisons expliquent l'écart entre les comptes et la réalité :

- **Le coût historique** : un terrain acheté en 1975 figure souvent au bilan à son prix d'achat, très inférieur à sa valeur actuelle.
- **Les estimations** : provisions, dépréciations, durées d'amortissement reposent sur des jugements.
- **Les actifs invisibles** : une marque créée en interne, une équipe d'ingénieurs, une base de clients fidèles n'apparaissent pas au bilan, alors qu'ils font souvent l'essentiel de la valeur.
- **La date de clôture** : le bilan photographie un seul jour. Une entreprise peut améliorer artificiellement ce jour-là sa trésorerie (en retardant ses paiements aux fournisseurs, en accélérant l'encaissement de ses clients) : c'est l'**habillage de bilan** (*window dressing*).
- **La saisonnalité** : une entreprise de jouets qui clôture au 31 décembre présente un bilan très différent de celui qu'elle aurait au 30 septembre.

> 🔎 **En due diligence.** L'analyste ne cherche pas à « croire » ou « ne pas croire » les comptes. Il cherche à comprendre **ce qu'ils montrent, ce qu'ils cachent et pourquoi**, puis à les confronter à d'autres sources (activité observable, données de marché, entretiens).

## Le fil rouge

> 🧵 **Fil rouge — mercredi 7 octobre 2026.** Karim tend à Léa les comptes 2024 et 2025 de Tejo Fluidos, récupérés au registre commercial portugais. « Lis-moi juste quatre lignes : chiffre d'affaires, résultat net, créances clients, trésorerie. »
>
> Léa note : chiffre d'affaires de 37,2 M€ en 2024 et 41,0 M€ en 2025 ; résultat net de 2,1 M€ puis 2,4 M€. Tout semble aller bien. Mais les créances clients passent de 9,8 M€ à 13,6 M€, et la trésorerie de 3,1 M€ à 0,9 M€. « Ils gagnent plus d'argent, mais ils en ont moins en banque », résume-t-elle.
>
> Karim confirme : « Les créances ont augmenté de 3,8 M€ alors que le chiffre d'affaires n'a progressé que de 3,8 M€. Autrement dit, toute la croissance de l'année n'a pas encore été encaissée. Soit un gros client paie très tard, soit une partie de ces ventes pose problème. » Léa inscrit dans sa note : « ◐ Hypothèse probable : allongement des délais de paiement d'un ou plusieurs clients importants. ○ Piste : vérifier la qualité de ces créances. » Elle ignore encore que 31 % du chiffre d'affaires de Tejo provient d'un client public angolais.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Se rassurer parce que l'entreprise est bénéficiaire | Toujours regarder la trésorerie et son évolution |
| Analyser les comptes sociaux d'une société mère pour juger un groupe | Demander les comptes consolidés |
| Ignorer une observation du commissaire aux comptes | Lire intégralement son rapport, y compris les observations |
| Considérer la confidentialité des comptes comme suspecte | C'est une option légale ; il faut en tirer les conséquences sur la méthode, pas une conclusion |
| Prendre la valeur comptable d'un actif pour sa valeur réelle | Se rappeler du coût historique et des actifs invisibles |

## Bonnes pratiques

- ✅ **P0** — Toujours analyser au moins deux exercices, et idéalement cinq, plutôt qu'un seul.
- ✅ **P0** — Vérifier que les trois états s'articulent (résultat et capitaux propres, trésorerie et tableau des flux).
- ✅ **P1** — Lire l'annexe des comptes et le rapport du commissaire aux comptes avant de tirer la moindre conclusion.
- ✅ **P1** — Pour une société qui publie peu, noter précisément ce qui manque et prévoir les demandes à formuler.
- ✅ **P2** — Constituer dès le départ un tableau de saisie homogène pour toutes les années, afin de pouvoir comparer (chapitre 0.4).

## Limites

Les comptes publiés arrivent avec plusieurs mois de retard : au mieux six à sept mois après la clôture, souvent davantage. Ils décrivent donc une situation **passée**. Pour une entreprise en évolution rapide, ils doivent être complétés par des données plus récentes (situations intermédiaires, reporting mensuel, voir chapitre 15).

## Exercice guidé

> 📝 **Exercice.** À partir du bilan et du compte de résultat simplifiés présentés en 0.3.3 et 0.3.5 :
>
> 1. Quel est le montant des capitaux propres ?
> 2. Quelle part de l'actif est financée par les banques ?
> 3. Que représente l'EBE par rapport au chiffre d'affaires ?
> 4. Le résultat net de 450 000 € tient compte d'un résultat exceptionnel de 150 000 €. Quel serait-il sans cet élément, avant impôt ?
> 5. La trésorerie (600 000 €) vous paraît-elle confortable ? Pourquoi ?

**Corrigé.**

1. 1 000 + 2 600 + 450 = **4 050 k€**.
2. 3 900 / 11 000 = **35,5 %**.
3. 1 050 / 12 000 = **8,75 %** du chiffre d'affaires. C'est ce que l'activité courante dégage avant amortissements, intérêts et impôts.
4. Le résultat courant avant impôt, sans l'exceptionnel, est de **450 k€**. L'élément exceptionnel améliore donc le résultat d'un tiers : il faut savoir ce qu'il recouvre (cession d'un actif ? reprise de provision ?) et s'il se reproduira.
5. La trésorerie représente environ 18 jours de chiffre d'affaires (600 / 12 000 × 365). Face à 2,3 M€ de dettes fournisseurs et 0,5 M€ de dettes fiscales et sociales à court terme, elle est **mince** : l'entreprise dépend de l'encaissement régulier de ses 3,4 M€ de créances clients et probablement de lignes de crédit à court terme. À vérifier.

## Synthèse

- Le **bilan** photographie ce que l'entreprise possède et comment elle est financée ; le **compte de résultat** mesure ce qu'elle gagne ; le **tableau des flux** suit l'argent réel.
- **Bénéfice n'est pas trésorerie** : les délais clients, les stocks, les investissements et les remboursements d'emprunt créent des écarts.
- Amortissements, provisions et dépréciations reposent sur des **estimations** et méritent une attention particulière.
- Les comptes consolidés sont indispensables pour juger un groupe.
- Le rapport du commissaire aux comptes et l'annexe sont des lectures obligatoires.
- Certaines sociétés peuvent légalement garder tout ou partie de leurs comptes confidentiels.

## Auto-évaluation

1. Quelle est l'équation fondamentale du bilan ?
2. Pourquoi une entreprise en forte croissance peut-elle manquer de trésorerie ?
3. Qu'est-ce qu'une provision, et pourquoi intéresse-t-elle l'analyste ?
4. Que signifie une certification « avec réserve » ?
5. Une micro-entreprise a gardé ses comptes confidentiels. Est-ce un signal d'alerte ?

*Réponses : (1) actif = capitaux propres + dettes ; (2) parce qu'elle doit financer davantage de créances clients et de stocks avant d'encaisser ses ventes ; (3) la constatation d'une charge probable, fondée sur une estimation qui peut être manipulée ; (4) que le commissaire aux comptes a un désaccord ou une limitation sur un point précis, qu'il faut lire ; (5) non, c'est une option légale, mais elle oblige à obtenir l'information autrement.*

---
