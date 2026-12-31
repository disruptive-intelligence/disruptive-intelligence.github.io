---
title: Chapitre 25 — Chaînes d'approvisionnement, matières et géographie
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - Partie III — Pourquoi les technologies gagnent, perdent ou stagnent
  - index.md
---

⏱ **Chapitre à forte teneur en information périssable.** Les mécanismes exposés sont durables ; les acteurs, les mesures et les chiffres cités doivent être vérifiés à chaque édition. Voir Annexe I.

## 25.1 Anatomie d'une chaîne

Une chaîne d'approvisionnement n'est pas une ligne : c'est un arbre, généralement profond de cinq à dix niveaux, dont chaque acteur ne connaît que ses voisins immédiats.

Cette structure a une conséquence directe : **personne n'a la vue d'ensemble**. Un constructeur connaît ses fournisseurs de rang 1, souvent ceux de rang 2, presque jamais au-delà. Or les points de fragilité se trouvent fréquemment aux rangs profonds, là où un composant banal et bon marché n'est produit que par deux ou trois usines dans le monde.

Le chapitre 13 a introduit la notion de **dépendance invisible** avec l'exemple d'un certificat expiré ou d'une résolution de noms défaillante : un élément minuscule dont dépend un système entier. La version physique de ce phénomène est identique dans sa structure et plus lente à corriger.

**La cuisine d'un restaurant.** Le chef connaît son maraîcher et son boucher. Il ignore que les deux font livrer leurs caisses par la même petite entreprise de transport, qui loue ses camions réfrigérés à un seul garage. Le jour où ce garage prend feu, le restaurant n'a plus ni légumes ni viande, alors qu'il pensait avoir deux fournisseurs indépendants. Rien, dans ses contrats, ne mentionnait le garage. Remonter une chaîne consiste à poser une question de plus à chaque fournisseur : « et vous, de qui dépendez-vous ? »

**Le paradoxe de la criticité.** Les composants critiques d'une chaîne ne sont presque jamais les composants chers. Ils sont les composants **irremplaçables à court terme** : ceux dont la qualification chez un autre fournisseur prend des mois ou des années. Un joint, un adhésif, un substrat, un produit chimique de gravure.

**La question à poser :** *quel est le composant le moins cher dont l'absence arrête la ligne, et combien de fournisseurs qualifiés existent ?*

## 25.2 Matières : le temps long

Les matières premières imposent une temporalité que rien n'accélère, et c'est ce qui les distingue de toutes les autres conditions étudiées jusqu'ici.

**Le délai de développement d'une mine.** Selon l'Agence internationale de l'énergie, l'analyse des grandes mines entrées en production entre 2010 et 2019 montre qu'il faut en moyenne **plus de seize ans** entre la découverte d'un gisement et la première production, avec des variations importantes selon le minerai, le lieu et le type de mine. Pour le cuivre, les estimations couramment citées se situent autour de quinze à vingt ans.

**Pourquoi une mine demande tant d'années.** Il faut d'abord trouver, puis forer des dizaines ou des centaines de trous pour connaître la forme du gisement. Viennent ensuite les essais de traitement du minerai, l'étude des eaux, la consultation des habitants, les autorisations, le financement, puis la construction d'une route, d'une ligne électrique et d'une usine. Beaucoup de ces étapes attendent la fin de la précédente. L'argent accélère les travaux, il n'accélère pas trois saisons de mesures sur une rivière.

Ce chiffre est l'un des plus utiles de tout le cours. Il signifie qu'**aucune décision prise aujourd'hui ne peut modifier l'offre minière avant le milieu de la décennie suivante**. Toute analyse qui suppose une réponse rapide de l'offre à une hausse de la demande minérale est fausse par construction.

**Ce que cela implique pour les scénarios de déploiement.** L'IEA relève dans ses travaux récents que la demande de plusieurs minéraux devrait croître fortement d'ici 2035, et que le cuivre et le lithium sont les deux exceptions où l'offre issue des projets annoncés reste inférieure à la demande projetée — pour le cuivre, un déficit implicite de l'ordre de 30 % à l'horizon 2035, expliqué par la baisse des teneurs des minerais, la hausse des coûts de projet, la rareté des nouvelles découvertes et précisément ces délais longs. ⏱ *Projections datées, conditionnelles aux politiques et aux prix — à lire selon la distinction scénario/prévision du chapitre 6.*

**La même projection, un an plus tard.** L'édition 2026 du même rapport ramène le déficit de cuivre envisagé pour 2035 d'environ 30 % à 25 %.[^g25-iea] Le changement est instructif. La géologie n'a pas bougé en douze mois ; des projets ont été annoncés et des hypothèses de demande révisées. Une projection sur dix ans se lit donc comme une photographie des intentions à une date donnée. Celui qui aurait retenu « il manquera 30 % de cuivre » aurait gardé en mémoire un nombre, et perdu l'essentiel : le déficit reste probable, et son ampleur se discute chaque année.

**Les trois voies de contournement**, dont aucune n'est immédiate : substituer le matériau (change la conception), réduire la quantité par unité (le levier le plus rapide, souvent négligé), et recycler (dépend du gisement urbain disponible, donc de ce qui a été déployé quinze à vingt ans plus tôt).

## 25.3 Pourquoi la concentration se forme

La production mondiale de nombreux composants et matériaux transformés est fortement concentrée géographiquement. Pour plusieurs minéraux stratégiques, une seule zone assure la majorité du raffinage mondial — la Chine traite ainsi une part comprise entre 60 % et 90 % du lithium, du cobalt et des terres rares selon les estimations de l'IEA. ⏱

Cette concentration n'est pas un accident, et la comprendre importe plus que la déplorer. Cinq mécanismes se renforcent mutuellement :

* **l'économie de capital** du chapitre 22 — le volume amortit, donc le gros grossit ;
* **le savoir-faire tacite** du chapitre 24 — la compétence est localisée et s'accumule ;
* **l'écosystème de fournisseurs** — chaque acteur attire ses voisins de chaîne ;
* **l'acceptabilité locale** — certaines activités de transformation sont polluantes et se déplacent vers les juridictions qui les tolèrent ;
* **la politique industrielle** — soutien délibéré, sur des décennies.

**Un exemple à l'échelle d'une vallée.** Une région produit des lunettes depuis un siècle. On y trouve, à vingt minutes de route, l'atelier qui polit, celui qui fait les charnières, l'école qui forme les apprentis et le réparateur des machines. Un entrepreneur installé à mille kilomètres peut acheter les mêmes machines. Lorsqu'une charnière manque, il attend trois semaines, alors que son concurrent traverse la rue. Aucun de ces voisins, pris séparément, ne semble décisif. Ensemble, ils font une différence de prix et de délai que nulle subvention ponctuelle ne compense.

**Où en est cette concentration.** En 2025, le premier pays raffineur assurait en moyenne 72 % de la production des grands minéraux de l'énergie, contre 70 % deux ans plus tôt, les terres rares mises à part.[^g25-iea] Pour ces dernières, la part a légèrement reculé grâce à de nouveaux sites aux États-Unis et en Malaisie. On a donc sous les yeux les deux mouvements : une concentration qui continue de se renforcer d'elle-même, et une exception, obtenue par des politiques ciblées et des années d'efforts.

**La conséquence analytique est importante.** Reconstituer une capacité concentrée ailleurs ne se décide pas : cela demande de reproduire les cinq mécanismes, sur une durée qui se compte en décennies et non en plans quinquennaux. Le chapitre 24 a montré un cas où le capital seul n'a pas suffi.

## 25.4 Délais, stocks et amplification

Une chaîne longue amplifie les variations. Une petite fluctuation de la demande finale se transforme, en remontant les rangs, en oscillations de plus en plus fortes — chaque acteur ajustant sa commande à la fois pour servir la demande et pour reconstituer ou réduire son stock.

C'est l'**effet coup de fouet**, et il produit deux pathologies opposées : des pénuries brutales lorsque la demande remonte, puis des surcapacités durables lorsqu'elle se stabilise, chacun ayant surcommandé.

**Suivons l'onde.** Un magasin vend d'ordinaire cent vélos par semaine. Il en vend cent dix, y voit une tendance et en commande cent vingt, pour refaire son stock. Le grossiste, qui reçoit plusieurs commandes de ce type, en demande cent quarante à l'usine. L'usine, craignant de manquer, commande de quoi en fabriquer cent quatre-vingts. Le fournisseur de freins ouvre une seconde équipe. Deux mois plus tard, les ventes sont revenues à cent, et tout le monde a trop de freins. Personne n'a commis de faute grossière. Chacun a ajouté une petite prudence, et les prudences se sont empilées. Le meilleur remède consiste à montrer les ventes réelles du magasin à tous les étages.

**Les stocks : un arbitrage, pas une erreur.** Un stock immobilise du capital et peut devenir obsolète. Son absence expose à l'arrêt. Les décennies d'optimisation en flux tendu ont réduit les stocks au point de rendre les chaînes très efficaces et très fragiles ; les épisodes de rupture récents ont conduit à un rééquilibrage partiel. Il n'existe pas de bonne réponse universelle : il existe un arbitrage entre coût du capital immobilisé et coût de l'arrêt, et cet arbitrage dépend du secteur.

**Le lien avec le chapitre 24.** Un délai d'approvisionnement long est un multiplicateur de tous les autres problèmes : il rallonge la boucle de correction, donc la montée en cadence, donc la course avec la trésorerie.

## 25.5 Contrôles à l'export et découplage

Depuis quelques années, les restrictions à l'exportation de matériaux et de technologies critiques se multiplient. L'IEA relève une expansion notable de ces mesures depuis 2023 : en décembre 2024, la Chine a restreint l'exportation vers les États-Unis du gallium, du germanium et de l'antimoine, minéraux clés pour la production de semi-conducteurs, suivies début 2025 de restrictions supplémentaires portant notamment sur le tungstène, le tellure et le bismuth. ⏱ *Ces mesures évoluent rapidement ; à vérifier impérativement à la rédaction finale.*

**Traitement neutre exigé.** Ce cours n'a pas à prendre position sur ces politiques. Il doit en revanche vous permettre d'en comprendre les mécanismes, qui sont symétriques et prévisibles :

**Un contrôle à l'export fonctionne à court terme et s'érode à long terme.** À court terme, il produit une rupture réelle, des hausses de prix et une désorganisation. À long terme, il déclenche chez la partie visée un effort de substitution, de recyclage, de développement de sources alternatives et de réduction d'usage — parfois avec succès, parfois non.

**Il a un coût pour celui qui l'impose.** Perte de débouchés, incitation des clients à se diversifier, accélération de la constitution de capacités concurrentes.

**Il déplace la dépendance plutôt qu'il ne la supprime.** Une chaîne relocalisée conserve généralement des dépendances en amont — équipements de production, produits chimiques, savoir-faire.

**Trois épisodes récents, lus avec ces mécanismes.** La République démocratique du Congo a limité ses exportations de cobalt, et le prix a augmenté d'environ 130 % : l'effet immédiat est net.[^g25-iea] La Chine soumet à licence, depuis le 29 décembre 2026, certains robots à pattes, des articulations intégrées et des mains robotiques, en invoquant leur usage possible à des fins militaires.[^g25-robots] Les États-Unis ont durci en décembre leurs règles sur l'informatique quantique, au nom de la sécurité nationale.[^g25-quantique] Les matières, les composants et le savoir sont donc tous concernés, de la part de pays différents. Dans chaque cas, posez les mêmes questions : combien de mois de stock existe-t-il, qui d'autre sait produire, et combien de temps demande la qualification d'un remplaçant ?

**Ce que vous devez savoir faire.** Devant une annonce de restriction, identifier : quelle est la part réelle du fournisseur visé, quelles alternatives existent et à quel délai de qualification, quel est le stock disponible dans la chaîne, et quel est le coût de la substitution. Ces quatre éléments déterminent l'effet réel, et ils sont rarement dans l'annonce.

## 25.6 Chaîne logicielle et chaîne physique

les limites d'une analogie utile

Le lecteur venant de l'informatique dispose ici d'un modèle mental puissant : la chaîne d'approvisionnement logicielle. Dépendances transitives, composant unique maintenu par une seule personne, mise à jour qui casse tout en aval, difficulté à établir l'inventaire réel de ce dont on dépend. La structure est effectivement la même, et le transfert est légitime.

**Trois différences le limitent, et elles sont toutes dans le même sens.**

**Le temps de substitution.** Remplacer une bibliothèque logicielle se compte en jours ou en semaines. Qualifier un nouveau fournisseur de composant physique se compte en mois, et en années pour un composant critique certifié — aéronautique, médical, automobile.

**L'inventaire.** On peut, avec de la discipline, établir la nomenclature complète d'un logiciel. On ne peut pas établir celle d'un objet physique complexe au-delà de quelques rangs : l'information n'existe simplement pas, chaque acteur protégeant ses propres sources.

**La reproductibilité.** Un logiciel se copie à coût nul. Une capacité de production ne se copie pas : elle se reconstruit, avec le savoir-faire tacite du chapitre 24.

**Conclusion de méthode.** L'analogie est excellente pour comprendre la *structure* du problème — dépendance, transitivité, point unique de défaillance. Elle est trompeuse sur les *délais* et les *coûts de correction*, qui sont supérieurs de deux à trois ordres de grandeur. C'est exactement le type de transfert partiel que ce cours vous demande de savoir manier : utiliser le modèle, connaître sa frontière.

🗣 **Vocabulaire de réunion**

| Ce que vous entendez | Ce que cela signifie probablement | La question à poser |
|---|---|---|
| « On a sécurisé l'approvisionnement » | un contrat existe avec un fournisseur de rang 1 | et ses fournisseurs à lui, les connaissez-vous ? |
| « On va relocaliser » | on envisage de construire ici | avec quelle main-d'œuvre, quels équipements, à quel horizon ? |
| « On a un second fournisseur » | il est identifié | est-il qualifié, et depuis quand livre-t-il réellement ? |
| « Il y a une pénurie de X » | prix en hausse et délais allongés | pénurie de minerai, de raffinage, ou de capacité de transformation ? |
| « C'est une ressource abondante » | l'élément est abondant dans la croûte terrestre | abondant n'est pas disponible : où est la capacité de raffinage ? |

🧪 **Lab 12 — Remonter une chaîne**

**Objectif.** Identifier les points de fragilité réels d'une chaîne d'approvisionnement, et distinguer criticité et coût.
**Durée.** 90 minutes. **Difficulté.** 3/3. **Prérequis.** Chapitres 11, 24, 25.
**Contexte.** La nomenclature simplifiée d'un objet technique vous est fournie, sur trois rangs, avec les origines géographiques et les délais de qualification.
**Travail demandé.** (a) Identifier les trois composants les plus critiques, et justifier — le critère est le délai de substitution, pas le prix. (b) Repérer les dépendances communes entre branches apparemment indépendantes. (c) Évaluer l'effet d'une restriction à l'export sur l'un des rangs profonds, selon les quatre éléments de 25.5. (d) Proposer deux mesures de réduction du risque et chiffrer leur coût en ordre de grandeur. (e) Dire ce que la nomenclature fournie ne vous permet pas de savoir.
**Livrable.** Deux pages, dont un schéma d'arbre annoté.
**Éléments attendus.** En (a), les composants critiques sont volontairement parmi les moins chers de la nomenclature — une copie qui classe par prix a manqué le point du chapitre. En (b), au moins une dépendance commune est masquée par deux raisons sociales différentes appartenant au même groupe. En (e), la bonne réponse est que la nomenclature s'arrête au rang 3 et que les fragilités peuvent se situer au-delà : reconnaître la limite de l'information disponible fait partie de l'exercice.

🎓 **À ce stade, vous savez…**

* décrire une chaîne comme un arbre profond dont personne n'a la vue complète ;
* identifier un composant critique par son délai de substitution et non par son prix ;
* mobiliser le délai de développement minier comme contrainte temporelle dure ;
* expliquer les cinq mécanismes qui produisent la concentration industrielle ;
* raisonner sur l'effet réel d'un contrôle à l'export, à court et à long terme ;
* utiliser l'analogie de la chaîne logicielle en connaissant précisément sa frontière.

**Ce que vous ne savez pas encore :** pourquoi une technologie dont la chaîne fonctionne et dont la demande existe peut malgré tout ne pas se déployer, faute de ce qui doit exister autour d'elle. C'est l'objet du chapitre 26.

[^g25-iea]: Agence internationale de l'énergie, [Global Critical Minerals Outlook 2026, synthèse](https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary), 2026.
[^g25-robots]: The Robot Report, [les contrôles chinois à l'exportation sur la robotique](https://www.therobotreport.com/china-imposes-export-controls-on-robotics/), novembre 2026.
[^g25-quantique]: Le Monde, [les contrôles américains sur l'informatique quantique](https://www.lemonde.fr/economie/article/2026/12/12/les-etats-unis-durcissent-les-regles-d-exportation-sur-l-informatique-quantique-pour-proteger-la-securite-nationale_6820939_3234.html), décembre 2026.

---
