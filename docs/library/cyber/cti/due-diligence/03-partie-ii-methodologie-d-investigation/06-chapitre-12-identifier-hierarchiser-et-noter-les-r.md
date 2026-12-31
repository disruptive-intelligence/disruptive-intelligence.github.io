---
title: Chapitre 12 — Identifier, hiérarchiser et noter les risques
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — Méthodologie d'investigation
  - index.md
---

**Objectifs.** Distinguer risque, problème et incertitude ; repérer et qualifier les signaux d'alerte par catégorie ; mesurer la matérialité, la gravité et la probabilité ; distinguer risque brut et risque résiduel en appréciant les contrôles ; construire une matrice des risques et un modèle de notation pondéré ; segmenter un portefeuille de tiers ; connaître les limites des scores.

**Prérequis.** Chapitres 0.6, 2, 7 et 11.

> 🎯 **Livrable du chapitre.** Une **matrice des risques** pour une mission et un **modèle de notation** des tiers documenté (critères, pondérations, seuils, règles de déclassement automatique, procédure de réévaluation).

## 12.1 Risque, problème et incertitude

| Notion | Définition | Exemple |
|---|---|---|
| **Risque** | Événement incertain qui, s'il se produit, affecte les objectifs | Le client angolais pourrait suspendre ses paiements |
| **Problème** (ou risque matérialisé) | Fait établi qui affecte déjà la situation | Les créances sur le client angolais sont en retard de 120 jours |
| **Incertitude** | Absence d'information qui empêche d'évaluer un risque | On ignore qui détient Okavango Consultores |

La distinction compte pour la décision : un **problème** se traite par le prix, une garantie ou une condition ; un **risque** se traite par une protection conditionnelle ou une mesure de prévention ; une **incertitude** se traite d'abord par une investigation complémentaire, ou, si elle ne peut être levée, par une protection ou un renoncement.

## 12.2 Les signaux d'alerte par catégorie

Un signal d'alerte (*red flag*) est un indice qui augmente la probabilité d'un risque et justifie une vérification. Voici les principaux, regroupés par catégorie ; la liste complète figure en annexe B.

| Catégorie | Exemples de signaux d'alerte |
|---|---|
| **Structure et propriété** | Chaînes de détention dans des juridictions opaques sans justification ; actionnaire prête-nom ; changements d'actionnaires répétés ; refus de communiquer les bénéficiaires effectifs |
| **Gouvernance** | Changements fréquents de dirigeants ou de commissaires aux comptes ; dirigeant de fait distinct du dirigeant de droit ; conventions avec des parties liées importantes |
| **Financiers** | Résultat en hausse et trésorerie en baisse ; délais clients qui s'allongent ; comptes non déposés ; marges très supérieures au secteur sans explication ; transactions importantes en fin d'exercice |
| **Commerciaux** | Dépendance à un client ou un fournisseur ; contrats publics dans des pays à risque ; intermédiaires rémunérés au succès |
| **Paiements** | Paiements vers un pays tiers ; paiements par un tiers ; paiements fractionnés ; demandes de changement de coordonnées bancaires |
| **Réputation et contentieux** | Allégations récurrentes dans la presse ; procédures pénales ; sanctions administratives ; exclusions de marchés publics |
| **Comportement** | Réticence à fournir des documents ; réponses évasives ; pression pour conclure vite ; demande de clauses inhabituelles (confidentialité extrême, absence de droit d'audit) |
| **Sanctions** | Proximité avec une personne listée ; activité dans un pays de transit vers un pays sanctionné ; commandes de biens prioritaires sans justification |

**Indice, soupçon, preuve.** Un **indice** est un élément isolé (une commission élevée). Un **soupçon** naît de la convergence de plusieurs indices non expliqués (commission élevée, compte dans un pays tiers, absence de prestations documentées, lien avec un agent public). Une **preuve** établit le fait (un document montrant le versement à l'agent). La due diligence produit essentiellement des indices et des soupçons ; elle n'a ni le pouvoir ni la vocation de produire des preuves pénales.

## 12.3 Matérialité, gravité et probabilité

**La gravité** (ou impact) se mesure sur une échelle définie à l'avance, qui combine des dimensions financières et non financières :

| Niveau | Impact financier (exemple pour une ETI) | Impact non financier |
|---|---|---|
| 1 — Faible | Moins de 0,5 M€ | Pas d'effet externe |
| 2 — Modéré | 0,5 à 2 M€ | Effet local, réversible |
| 3 — Important | 2 à 10 M€ | Poursuites possibles, couverture médiatique nationale, perte d'un client important |
| 4 — Critique | Plus de 10 M€ | Poursuites pénales, sanctions, exclusion de marchés, atteinte grave aux personnes |

**La probabilité** s'estime aussi sur une échelle, de « rare » à « quasi certaine », avec des définitions écrites.

**La matérialité** combine les deux, mais aussi la **nature** du constat : un fait d'intégrité est souvent matériel quel que soit son montant (chapitre 0.6).

> ⚠️ **Piège.** Laisser chaque analyste interpréter librement les échelles. Les seuils doivent être définis **avant** la mission et adaptés à la taille du client : 2 M€ est critique pour une PME, modéré pour un grand groupe.

## 12.4 Risque brut, risque résiduel et qualité des contrôles

Le **risque brut** (ou inhérent) est évalué avant toute mesure. Le **risque résiduel** tient compte des mesures existantes ou envisagées : contrôles internes, clauses contractuelles, garanties, assurances, surveillance.

**Apprécier la qualité d'un contrôle** suppose trois questions :

1. **Existe-t-il ?** (une procédure écrite) ;
2. **Est-il appliqué ?** (des traces de son application : dossiers d'évaluation, refus, audits) ;
3. **Est-il efficace ?** (a-t-il permis de détecter ou d'éviter des problèmes ?).

Un contrôle qui existe sur le papier mais n'est pas appliqué ne réduit pas le risque résiduel (chapitre 2, conformité de papier).

## 12.5 La matrice des risques et le modèle de notation

**La matrice des risques** croise gravité et probabilité. Chaque risque identifié y est placé, avant puis après mesures. Une représentation en quatre niveaux suffit généralement :

| Probabilité ↓ / Gravité → | 1 Faible | 2 Modéré | 3 Important | 4 Critique |
|---|---|---|---|---|
| **4 Quasi certaine** | Moyen | Élevé | Critique | Critique |
| **3 Probable** | Faible | Moyen | Élevé | Critique |
| **2 Possible** | Faible | Moyen | Élevé | Élevé |
| **1 Rare** | Faible | Faible | Moyen | Élevé |

**Le modèle de notation des tiers** permet de classer un grand nombre de tiers selon leur niveau de risque, afin de leur appliquer un niveau d'évaluation proportionné (chapitre 2). Il comporte des **critères**, des **pondérations**, une **échelle** et des **seuils**.

> 💡 **Exemple de modèle simplifié.** Chaque critère est noté de 1 (faible) à 4 (élevé).
>
> | Critère | Pondération |
> |---|---|
> | Pays (indices de corruption, de sanctions, de blanchiment) | 25 % |
> | Secteur | 15 % |
> | Nature de la relation (fournisseur, client, intermédiaire) | 20 % |
> | Interactions avec des agents publics | 20 % |
> | Montant de la relation | 10 % |
> | Mode de rémunération et de paiement | 10 % |
>
> Seuils : score inférieur à 1,8 = risque faible ; de 1,8 à 2,6 = moyen ; supérieur à 2,6 = élevé.
>
> **Calcul pour un intermédiaire chargé d'un marché public**, noté respectivement 3, 3, 4, 4, 4, 4 :
> 0,25 × 3 + 0,15 × 3 + 0,20 × 4 + 0,20 × 4 + 0,10 × 4 + 0,10 × 4 = 0,75 + 0,45 + 0,80 + 0,80 + 0,40 + 0,40 = **3,60 → risque élevé**.
>
> **Calcul pour un fournisseur industriel allemand sans contact public**, noté 1, 2, 1, 1, 2, 1 :
> 0,25 + 0,30 + 0,20 + 0,20 + 0,20 + 0,10 = **1,25 → risque faible**.

**Les règles de déclassement automatique.** Un score pondéré est **compensatoire** : un critère très défavorable peut être « compensé » par d'autres favorables. C'est dangereux. Un bon modèle prévoit donc des règles qui placent un tiers en risque élevé **quel que soit son score**, par exemple : correspondance confirmée ou probable avec une liste de sanctions ; personne politiquement exposée parmi les propriétaires ou dirigeants ; paiement demandé dans un pays sans lien avec la prestation ; refus de communiquer les bénéficiaires effectifs.

**L'explicabilité.** Pour chaque tiers, le modèle doit permettre d'expliquer **pourquoi** il a obtenu son score. Un contrôleur de l'AFA, un auditeur ou un juge demandera cette justification.

## 12.6 Segmenter les tiers et définir les déclencheurs de réévaluation

**La segmentation** associe à chaque niveau de risque un niveau d'évaluation, une autorité de décision et une fréquence de réévaluation :

| Niveau | Évaluation | Décision | Réévaluation |
|---|---|---|---|
| Faible | Filtrage et vérifications de base | Achats ou commercial | Tous les trois ans, et filtrage continu |
| Moyen | Évaluation standard | Responsable conformité | Tous les deux ans |
| Élevé | Évaluation renforcée, voire investigation | Comité ou direction générale | Annuelle |

**Les événements déclencheurs** imposent une réévaluation immédiate, indépendamment du calendrier : alerte interne ; information défavorable dans la presse ; changement d'actionnaire ou de dirigeant ; nouvelle inscription sur une liste ; modification substantielle du contrat ou de la rémunération ; demande de changement de compte bancaire.

**Le stock et le flux.** Les nouveaux tiers (le flux) sont évalués à l'entrée en relation. Les tiers existants (le stock) doivent aussi l'être, en commençant par les plus risqués, comme le rappelle le guide de l'AFA de septembre 2026 (chapitre 2).

## 12.7 Les limites des scores

- **Le faux confort.** Un score donne une impression de précision scientifique. Il ne fait que traduire des jugements préalables (le choix des critères, des pondérations, des notes).
- **Les effets de seuil.** Un tiers à 2,59 et un tiers à 2,61 sont très proches, mais l'un est « moyen » et l'autre « élevé ». Les cas proches des seuils méritent une revue humaine.
- **La manipulation.** Les équipes commerciales qui renseignent les critères peuvent, consciemment ou non, minorer les risques pour éviter une évaluation lourde. Les données d'entrée doivent être contrôlées.
- **La calibration.** Un modèle doit être confronté à la réalité : les tiers classés « faibles » ont-ils posé des problèmes ? Les tiers « élevés » en ont-ils posé plus souvent ? Cette vérification a posteriori permet d'ajuster le modèle.
- **L'automatisation.** Un score calculé par un outil, ou proposé par un système d'IA, reste un **signal** à valider, jamais une décision (chapitre 37).

## 12.8 Bien se servir du risque pays

Les indices de corruption, dont le plus connu est celui de Transparency International, donnent une note à chaque État. Ils sont construits à partir de **perceptions** recueillies auprès d'experts et de dirigeants, et non d'un comptage des faits. Ils disent quelque chose du contexte, rien de la société que l'on examine. Une entreprise irréprochable travaille dans un pays mal noté, et une société véreuse prospère dans un pays exemplaire.

On les utilise donc pour décider **jusqu'où chercher**, jamais pour conclure. On combine plusieurs indices, puisqu'ils mesurent des choses différentes : corruption, état de droit, liberté de la presse, secret financier. L'indice de liberté de la presse est le plus utile à l'enquêteur. Il indique combien l'absence d'articles gênants a de chances d'être rassurante.

On distingue enfin quatre pays pour un même tiers : celui de l'immatriculation, celui de l'activité, celui du compte bancaire et celui du propriétaire. S'ils sont différents, la question intéressante est de savoir pourquoi.

## Le fil rouge

> 🧵 **Fil rouge — jeudi 26 novembre 2026.** Hélène Marchetti veut traiter le stock des 1 800 tiers de Vercors. Avec Léa et Karim, elle construit un modèle de notation à six critères, proche de l'exemple ci-dessus, et ajoute cinq règles de déclassement automatique.
>
> Le premier passage classe 62 tiers en risque élevé, 310 en risque moyen, le reste en risque faible. Parmi les 62, on trouve sans surprise Caspian Gate, M. El Amrani et la fonderie Seri Maju (cette dernière au titre de la vigilance, avec une grille de critères adaptée). Mais aussi un transitaire turc que personne n'avait signalé : son score pondéré n'était que de 2,3, mais il a été déclassé automatiquement parce que Vercors lui verse des « frais de dédouanement » sur un compte à Chypre.
>
> Léa remarque que 41 tiers ont un score compris entre 2,5 et 2,7. Karim propose une revue humaine de ces cas proches du seuil. Hélène valide, et fixe le calendrier : les 62 tiers à risque élevé seront évalués avant la fin du premier trimestre 2027, en commençant par ceux qui interagissent avec des agents publics.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Confondre risque, problème et incertitude | Les distinguer, car ils appellent des traitements différents |
| Laisser chaque analyste interpréter les échelles | Définir les échelles et seuils avant la mission |
| Évaluer le risque résiduel à partir de procédures non appliquées | Vérifier l'application et l'efficacité des contrôles |
| Utiliser un score purement compensatoire | Ajouter des règles de déclassement automatique |
| Traiter un score comme une décision | Le traiter comme un signal soumis à revue humaine |
| Ne jamais confronter le modèle à la réalité | Le calibrer a posteriori |

## Bonnes pratiques

- ✅ **P0** — Définir par écrit les échelles de gravité et de probabilité, adaptées à la taille du client.
- ✅ **P0** — Prévoir des règles de déclassement automatique pour les signaux critiques.
- ✅ **P0** — Pouvoir expliquer le score de chaque tiers.
- ✅ **P1** — Évaluer le risque résiduel uniquement à partir de contrôles appliqués et efficaces.
- ✅ **P1** — Revoir humainement les cas proches des seuils.
- ✅ **P1** — Définir les événements déclencheurs de réévaluation.
- ✅ **P2** — Calibrer le modèle chaque année à partir des incidents constatés.

## Limites

Les modèles de risque simplifient une réalité complexe. Ils sont indispensables pour gérer des centaines ou des milliers de tiers, mais ils ne remplacent ni le jugement de l'analyste ni l'investigation des cas sensibles. Un modèle bien conçu sert à **orienter l'attention**, pas à la remplacer.

## Exercice guidé

> 📝 **Exercice.** Avec le modèle présenté en 12.5, calculez le score des deux tiers suivants, puis appliquez les règles de déclassement.
>
> 1. Un distributeur basé en Turquie, notes : pays 3, secteur 2, nature (distributeur) 3, agents publics 1, montant 3, paiement 2.
> 2. Un cabinet de conseil espagnol, notes : 1, 2, 3, 3, 2, 2. Le filtrage révèle que l'un de ses associés est l'époux d'une maire en exercice.

**Corrigé.**

1. 0,75 + 0,30 + 0,60 + 0,20 + 0,30 + 0,20 = **2,35 → risque moyen**. Mais un distributeur en Turquie qui revend des biens industriels présente un risque de détournement vers la Russie qui n'est pas capté par les critères anticorruption : une revue humaine doit vérifier la nature des produits et la liste CHPL (chapitre 4), et le modèle devrait comporter un critère « sanctions et contrôle des exportations ».
2. 0,25 + 0,30 + 0,60 + 0,60 + 0,20 + 0,20 = **2,15 → risque moyen**. Mais un associé **proche d'une personne politiquement exposée** (époux d'une élue en exercice) déclenche une règle de déclassement automatique : **risque élevé**, évaluation renforcée, analyse des relations avec la commune concernée.

## Synthèse

- **Risque**, **problème** et **incertitude** appellent des traitements différents.
- Les **signaux d'alerte** se classent par catégorie ; un indice n'est pas un soupçon, un soupçon n'est pas une preuve.
- La **gravité** et la **probabilité** se mesurent sur des échelles définies à l'avance ; la **matérialité** dépend aussi de la nature du constat.
- Le **risque résiduel** ne tient compte que des contrôles **appliqués et efficaces**.
- Un **modèle de notation** combine critères, pondérations et seuils ; il doit comporter des **règles de déclassement automatique** et rester **explicable**.
- La **segmentation** fixe le niveau d'évaluation, la décision et la réévaluation ; les **événements déclencheurs** imposent une réévaluation immédiate.
- Un score est un **signal**, pas une décision.

## Auto-évaluation

1. Comment traite-t-on différemment un risque, un problème et une incertitude ?
2. Pourquoi un score pondéré est-il dangereux sans règles de déclassement ?
3. Quelles trois questions pose-t-on pour apprécier un contrôle ?
4. Citez quatre événements déclencheurs de réévaluation.
5. Pourquoi faut-il revoir humainement les cas proches des seuils ?

*Réponses : (1) le problème par le prix, une garantie ou une condition ; le risque par une protection ou une prévention ; l'incertitude d'abord par une investigation complémentaire ; (2) parce qu'il est compensatoire : un signal critique peut être noyé dans une moyenne favorable ; (3) existe-t-il, est-il appliqué, est-il efficace ; (4) alerte interne, information défavorable, changement d'actionnaire, nouvelle inscription sur une liste, modification du contrat, changement de compte bancaire ; (5) parce que deux tiers très proches peuvent être classés différemment par un simple effet de seuil.*

---

## Point d'étape de la Partie II — Dossier méthodologique sur un tiers à risque moyen

**Objectif.** Appliquer l'ensemble de la méthode à un tiers réaliste : cadrage, notation, plan de sources, registre des preuves, décision. Durée indicative : quatre heures.

### Le dossier : Hydro-Wisła sp. z o.o.

*Entreprise et personnes entièrement fictives.*

Vercors envisage de confier la distribution exclusive de ses produits en Pologne à **Hydro-Wisła sp. z o.o.**, société à responsabilité limitée polonaise créée en 2019 à Cracovie. Les informations disponibles au départ :

- 22 salariés selon son site internet ; chiffre d'affaires 2025 d'environ 4,1 M€ selon une base commerciale.
- Actionnaires selon le registre polonais : M. Marek Nowak (60 %) et Wisła Invest sp. z o.o. (40 %), cette dernière détenue par Mme Anna Zielińska.
- Clients déclarés : industriels privés, et deux régies municipales de distribution d'eau.
- Rémunération proposée : marge sur revente, plus une commission de 6 % sur les ventes aux régies municipales, payable sur un compte polonais.
- Un article de la presse locale de 2023 mentionne une « enquête du parquet sur l'attribution d'un marché de la régie des eaux » d'une ville voisine, sans citer Hydro-Wisła, mais en citant un « distributeur local de matériel hydraulique ».
- Le directeur commercial d'Hydro-Wisła, M. Piotr Kowalski, a travaillé de 2015 à 2019 à la régie municipale des eaux de Cracovie.

### Les questions

1. Rédigez les éléments principaux des termes de référence : décision, questions clés, périmètre, mode d'accès, critères d'approfondissement.
2. Notez Hydro-Wisła avec le modèle du chapitre 12 et appliquez les règles de déclassement. Justifiez chaque note.
3. Construisez une matrice questions/sources de quatre lignes.
4. Rédigez trois entrées du registre des preuves (avec statut et cote) à partir des informations ci-dessus.
5. Formulez une recommandation de décision et les mesures d'atténuation.

### Corrigé

**1. Termes de référence.**

- *Décision* : conclure ou non un contrat de distribution exclusive, et à quelles conditions.
- *Questions clés* : Qui possède et contrôle réellement Hydro-Wisła ? Ses dirigeants et actionnaires présentent-ils des liens avec des agents publics ? L'article de 2023 la concerne-t-il ? La rémunération sur les ventes publiques est-elle justifiée ? L'entreprise est-elle solide financièrement ?
- *Périmètre* : Hydro-Wisła et Wisła Invest (identifiants KRS) ; M. Nowak, Mme Zielińska, M. Kowalski ; Pologne ; depuis 2019 (création), et depuis 2015 pour le parcours de M. Kowalski.
- *Mode d'accès* : collaboratif (questionnaire, documents financiers, entretien) et documentaire indépendant.
- *Critères d'approfondissement* : confirmation d'un lien entre Hydro-Wisła et l'enquête de 2023 ; lien familial ou d'affaires entre un dirigeant et un responsable d'une régie cliente.

**2. Notation.**

| Critère | Note | Justification |
|---|---|---|
| Pays (Pologne) | 1 ou 2 | Pays de l'Union, risque modéré ; 2 retenu par prudence au vu du contexte local |
| Secteur (matériel hydraulique, eau) | 2 | Secteur industriel, avec composante publique |
| Nature (distributeur exclusif) | 3 | Distributeur, rémunéré en partie à la commission |
| Interactions avec des agents publics | 3 | Ventes aux régies municipales |
| Montant | 2 | Relation de taille moyenne pour Vercors |
| Rémunération et paiement | 3 | Commission spécifique sur les ventes publiques, compte en Pologne |

Score : 0,25 × 2 + 0,15 × 2 + 0,20 × 3 + 0,20 × 3 + 0,10 × 2 + 0,10 × 3 = 0,50 + 0,30 + 0,60 + 0,60 + 0,20 + 0,30 = **2,50 → risque moyen**, proche du seuil de 2,6.

*Déclassement* : le passage de M. Kowalski d'une régie municipale (l'un des clients publics) au poste de directeur commercial, et l'article de 2023, ne déclenchent pas automatiquement une règle (il n'est pas PEP au sens strict), mais le cas est proche du seuil : **revue humaine**, qui conduit à appliquer une **évaluation renforcée** sur le volet public.

**3. Matrice questions/sources (extrait).**

| Question | Source prioritaire | Source alternative | Limite |
|---|---|---|---|
| Propriété et bénéficiaires effectifs | Registre polonais des sociétés (KRS) ; registre polonais des bénéficiaires effectifs (selon conditions d'accès) | Questionnaire signé ; base commerciale | Données déclaratives |
| L'enquête de 2023 concerne-t-elle Hydro-Wisła ? | Presse locale en polonais, articles postérieurs ; communiqués du parquet | Question directe à Hydro-Wisła ; décisions de justice accessibles | Enquêtes pénales peu publiques |
| Liens de M. Kowalski avec la régie | Parcours professionnel ; organigrammes publics de la régie | Entretien ; questionnaire sur les conflits d'intérêts | Liens personnels difficiles à établir |
| Solidité financière | Comptes déposés au KRS | Comptes fournis par la société ; rapport de solvabilité | Comptes de petites sociétés non audités |

**4. Registre des preuves (extrait).**

| Id. | Constat | Source | Statut | Cote |
|---|---|---|---|---|
| P-01 | Actionnaires : M. Nowak 60 %, Wisła Invest 40 % | Registre KRS, consulté le …, capture archivée, empreinte … | ✔ (déclaratif) | A2 |
| P-02 | Un distributeur local de matériel hydraulique est visé par une enquête en 2023 | Article de presse locale, publié en 2023, consulté le …, archivé | ✔ sur l'existence de l'article ; ○ sur le lien avec Hydro-Wisła | B3 (non attribuable en l'état) |
| P-03 | M. Kowalski a travaillé à la régie des eaux de Cracovie de 2015 à 2019 | Profil professionnel public, consulté le … | ◐ (déclaratif, à confirmer) | C2 |

**5. Recommandation.** Ne pas conclure en l'état. Conditions préalables : identification complète des bénéficiaires effectifs de Wisła Invest ; réponse écrite d'Hydro-Wisła sur l'enquête de 2023 et vérification indépendante ; déclaration de conflits d'intérêts de M. Kowalski et engagement de ne pas intervenir auprès de son ancien employeur pendant une période donnée. Si les vérifications sont satisfaisantes : contrat avec clauses anticorruption, droit d'audit, résiliation en cas de manquement, suppression de la commission spécifique sur les ventes publiques au profit d'une marge uniforme, et réévaluation annuelle.

### Grille d'évaluation

| Critère | Points |
|---|---|
| Termes de référence précis (décision, questions, périmètre, critères d'approfondissement) | 4 |
| Notation justifiée, calcul exact, revue humaine du cas proche du seuil | 4 |
| Matrice questions/sources réaliste, avec limites | 3 |
| Registre des preuves correct, sans attribution abusive de l'article de 2023 | 4 |
| Recommandation proportionnée, avec conditions et mesures | 5 |
| **Total** | **20** |

**Seuil de validation : 14/20.** Les erreurs les plus fréquentes : attribuer l'enquête de 2023 à Hydro-Wisła sans identifiant ; oublier de remonter jusqu'au bénéficiaire effectif de Wisła Invest ; recommander un refus sec sans avoir tenté de lever les incertitudes.

---
