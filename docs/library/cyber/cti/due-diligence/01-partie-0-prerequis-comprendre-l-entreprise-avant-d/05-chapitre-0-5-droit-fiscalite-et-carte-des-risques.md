---
title: Chapitre 0.5 — Droit, fiscalité et carte des risques
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie 0 — Prérequis : comprendre l''entreprise avant de l''analyser'
  - index.md
---

**Objectifs.** Comprendre d'où viennent les règles qui s'imposent aux entreprises et comment elles s'articulent ; saisir les notions de responsabilité civile, pénale et extraterritoriale ; connaître les bases du contrat, du droit des sociétés, des procédures collectives et de la fiscalité des entreprises ; nommer et définir les grands risques que traite une due diligence ; savoir qui fait quoi parmi les autorités et les professions.

**Prérequis.** Chapitre 0.1.

> 🎯 **Livrable du chapitre.** Une **carte des risques** appliquée à une entreprise réelle : pour chaque grande famille de risque, une phrase sur son exposition probable, la règle concernée et l'autorité compétente.

## 0.5.1 Les sources du droit et leur hiérarchie

**La hiérarchie des normes.** En France, les règles s'organisent en niveaux : la **Constitution** au sommet ; puis les **traités internationaux** et le **droit de l'Union européenne** ; puis les **lois** votées par le Parlement (et les ordonnances prises par le gouvernement sur habilitation) ; puis les **règlements** pris par le gouvernement (décrets, arrêtés). Une norme inférieure doit respecter les normes supérieures.

**Le droit de l'Union européenne** prend principalement deux formes, et la distinction est essentielle pour l'analyste :

| Instrument | Effet | Exemple dans ce cours |
|---|---|---|
| **Règlement** | Directement applicable dans tous les États membres, sans transposition, de manière identique | AMLR (anti-blanchiment, applicable en 2027), règlements de sanctions contre la Russie |
| **Directive** | Fixe un objectif ; chaque État la **transpose** dans son droit national, avec une marge d'adaptation | CSDDD (vigilance), AMLD6 (registres de bénéficiaires effectifs) |
| **Décision** | Obligatoire pour ses seuls destinataires | Décisions de politique étrangère sur les sanctions |

Conséquence pratique : face à une directive, il faut toujours vérifier **la loi nationale de transposition** du pays concerné, qui peut aller plus loin que le texte européen ou arriver en retard.

**La jurisprudence** (les décisions des tribunaux) précise l'interprétation des textes. **La doctrine administrative** (les positions publiées par une administration, comme l'administration fiscale) indique comment celle-ci applique la loi.

**Le droit non contraignant** (*soft law*) regroupe des normes qui ne sont pas obligatoires en elles-mêmes, mais qui servent de référence : les **recommandations du GAFI** en matière de lutte anti-blanchiment, les **Principes directeurs de l'OCDE** à l'intention des entreprises multinationales, les **Principes directeurs des Nations unies** relatifs aux entreprises et aux droits de l'homme, les **recommandations de l'Agence française anticorruption**. Elles ont pourtant des effets réels : les autorités de contrôle s'y réfèrent, et un juge peut s'en inspirer pour apprécier si une entreprise a agi avec diligence.

> ⚠️ **Piège.** Traiter une recommandation comme facultative au motif qu'elle « n'est pas une loi ». En pratique, une entreprise qui s'écarte des recommandations de l'AFA doit pouvoir justifier que sa propre méthode atteint le même résultat. L'analyste qui évalue un dispositif de conformité les utilise comme référentiel.

## 0.5.2 Personnalité juridique, responsabilité et extraterritorialité

**La responsabilité civile** oblige à réparer un dommage causé à autrui, soit parce qu'un contrat n'a pas été respecté (responsabilité contractuelle), soit en dehors de tout contrat (responsabilité délictuelle ou extracontractuelle). Elle se traduit par des dommages-intérêts.

**La responsabilité pénale** sanctionne une infraction définie par la loi (amende, prison, peines complémentaires). Depuis 1994, les **personnes morales** peuvent être pénalement responsables des infractions commises pour leur compte par leurs organes ou représentants (article 121-2 du Code pénal). Une société peut donc être condamnée pour corruption, blanchiment ou violation d'embargo, en plus des personnes physiques impliquées.

**La responsabilité des dirigeants.** Un dirigeant peut engager sa responsabilité personnelle pour faute de gestion, pour infraction pénale (abus de biens sociaux, par exemple), ou être condamné à combler tout ou partie du passif en cas de liquidation lorsque sa faute y a contribué.

**L'extraterritorialité** désigne la capacité d'un État à appliquer sa loi à des faits commis hors de son territoire. Elle est au cœur de la due diligence internationale :

- **Les États-Unis** poursuivent, au titre de leur loi anticorruption (FCPA) ou de leurs sanctions, des entreprises étrangères dès lors qu'existe un lien avec leur territoire ou leur système : transactions en dollars transitant par une banque américaine, cotation aux États-Unis, utilisation de serveurs américains, implication d'une personne américaine.
- **Le Royaume-Uni** peut poursuivre, au titre du Bribery Act, toute entreprise qui exerce une partie de son activité sur son territoire et n'a pas empêché la corruption commise par une personne qui lui est associée.
- **La France**, depuis la loi Sapin II de 2016, peut poursuivre la corruption commise à l'étranger par une personne qui réside habituellement en France ou y exerce tout ou partie de son activité économique (article 435-6-2 du Code pénal).

> 🔎 **En due diligence.** *Pourquoi ?* Une même opération (un contrat obtenu à l'étranger avec l'aide d'un intermédiaire) peut exposer simultanément à plusieurs droits nationaux. *Où trouver ?* Lieux d'activité, devises de facturation, banques utilisées, nationalité des dirigeants. *Comment analyser ?* Identifier tous les points de rattachement possibles. *Quelle décision ?* Déterminer les régimes à couvrir dans l'analyse (approfondi aux chapitres 2 à 4).

## 0.5.3 Le contrat et les obligations contractuelles

**Le contrat** est un accord de volontés destiné à créer des obligations. En droit français, sa validité suppose le consentement des parties, leur capacité à contracter et un contenu licite et certain. Une fois conclu, il s'impose aux parties comme la loi : c'est la **force obligatoire** du contrat.

**Les clauses que l'analyste lit en priorité** dans tout contrat important :

| Clause | Ce qu'elle prévoit | Pourquoi elle compte |
|---|---|---|
| Durée et renouvellement | Date de fin, reconduction tacite | Prévisibilité des revenus |
| Résiliation | Conditions et préavis pour mettre fin au contrat | Risque de perte soudaine d'un client |
| Exclusivité | Interdiction de travailler avec d'autres | Limite la croissance, crée une dépendance |
| **Changement de contrôle** | Droit de résilier ou de renégocier si l'actionnaire change | **Critique en acquisition** : le rachat peut faire perdre le contrat |
| Prix et indexation | Formule de révision | Protection contre l'inflation |
| Responsabilité et plafonds | Limites d'indemnisation | Exposition financière en cas de litige |
| Conformité | Engagements anticorruption, sanctions, droit d'audit | Protection et preuve de diligence |
| Loi applicable et juridiction | Droit et tribunal (ou arbitrage) compétents | Coût et prévisibilité d'un litige |

> 💡 **Exemple.** Une entreprise réalise 25 % de son chiffre d'affaires avec un client dont le contrat contient une clause de changement de contrôle. Si un concurrent de ce client rachète l'entreprise, le client peut résilier. L'acheteur paierait alors pour un chiffre d'affaires qu'il risque de perdre le jour même de l'acquisition.

## 0.5.4 Les bases du droit des sociétés et de la propriété intellectuelle

**Le fonctionnement d'une société** repose sur ses **statuts** (le contrat constitutif), ses **organes de direction** (gérant, président, conseil d'administration) et ses **assemblées d'associés**, qui prennent les décisions les plus importantes : approbation des comptes, distribution de dividendes, modification des statuts, nomination des dirigeants.

**Les conventions réglementées.** Lorsqu'un dirigeant ou un actionnaire important conclut un contrat avec la société (bail d'un local qui lui appartient, prestation de conseil, prêt), le droit français impose une procédure de contrôle et d'information des associés. Ces conventions sont une source majeure de **conflits d'intérêts** et de **transactions avec des parties liées** (chapitre 20).

**L'abus de biens sociaux** est le délit commis par un dirigeant qui utilise les biens ou le crédit de la société contre l'intérêt de celle-ci, à des fins personnelles ou pour favoriser une autre entreprise dans laquelle il est intéressé (articles L. 241-3 et L. 242-6 du Code de commerce). C'est l'une des infractions les plus fréquemment rencontrées dans les enquêtes sur les PME.

**La propriété intellectuelle** protège les créations immatérielles :

| Droit | Objet | Durée de protection (principe) |
|---|---|---|
| Brevet | Invention technique nouvelle | 20 ans, sous réserve du paiement des annuités |
| Marque | Signe distinctif (nom, logo) | 10 ans, renouvelable indéfiniment |
| Dessins et modèles | Apparence d'un produit | Jusqu'à 25 ans |
| Droit d'auteur | Œuvres, y compris les logiciels | Vie de l'auteur + 70 ans |
| Secret des affaires | Information confidentielle à valeur commerciale | Tant que le secret est protégé |

Pour l'analyste, la question essentielle est : **la société possède-t-elle réellement les droits sur ce qui fait sa valeur ?** Un logiciel développé par un prestataire extérieur sans cession écrite des droits peut ne pas lui appartenir (chapitre 25).

## 0.5.5 Les litiges et les procédures collectives

**Les litiges commerciaux** se règlent devant les tribunaux (en France, principalement les tribunaux de commerce, dont douze expérimentent depuis le 1er janvier 2025, sous le nom de « tribunaux des activités économiques », une compétence élargie aux difficultés de la plupart des acteurs économiques), par **arbitrage** (procédure privée et généralement confidentielle) ou par médiation.

**Les procédures collectives** traitent les difficultés financières des entreprises. Leur connaissance est indispensable, car leur ouverture change radicalement la situation d'un partenaire.

| Procédure | Situation | Caractère |
|---|---|---|
| **Mandat ad hoc** | Difficultés, mais pas de cessation des paiements | **Confidentiel** |
| **Conciliation** | Difficultés, cessation des paiements depuis moins de 45 jours possible | **Confidentielle** (sauf homologation) |
| **Sauvegarde** | Difficultés insurmontables seul, mais pas de cessation des paiements | Publique |
| **Redressement judiciaire** | Cessation des paiements, redressement possible | Publique |
| **Liquidation judiciaire** | Cessation des paiements, redressement manifestement impossible | Publique |

**La cessation des paiements** est l'impossibilité de faire face au passif exigible avec l'actif disponible. Le dirigeant doit la déclarer dans les 45 jours. L'ouverture des procédures publiques est annoncée au **BODACC** (Bulletin officiel des annonces civiles et commerciales).

> ⚠️ **Piège.** Conclure qu'une entreprise n'a pas de difficultés parce qu'aucune procédure n'apparaît au BODACC. Les procédures **préventives** (mandat ad hoc, conciliation) sont confidentielles par nature. Seuls d'autres indices (tension de trésorerie, retards de paiement, renégociation bancaire) permettent de les soupçonner, et la question doit être posée directement à la direction en cas de mission collaborative.

## 0.5.6 Les bases de la fiscalité des entreprises

**Pourquoi l'analyste doit comprendre la fiscalité.** Les impôts représentent une part importante des flux d'une entreprise ; les risques fiscaux (redressements, pénalités) peuvent être lourds ; et les choix fiscaux expliquent souvent les structures de groupe complexes.

**L'impôt sur les sociétés (IS)** frappe le bénéfice fiscal des sociétés de capitaux (SA, SAS, SARL, sauf option). Le bénéfice fiscal part du résultat comptable, corrigé de **réintégrations** (charges non déductibles, comme certaines amendes) et de **déductions** (produits exonérés). Le taux normal est de 25 % ; un taux réduit s'applique, sous conditions, à la première tranche de bénéfice des PME. Les **déficits** d'une année peuvent, sous conditions et dans certaines limites, être imputés sur les bénéfices des années suivantes : ce sont des actifs fiscaux qui peuvent avoir une valeur dans une acquisition (chapitre 25).

> 🗓 **Vérifié le 08/10/2026** — La loi de finances pour 2026, promulguée le 19 février 2026, reconduit pour une année la **contribution exceptionnelle sur les bénéfices des grandes entreprises** créée en 2025, et relève son seuil d'application aux entreprises réalisant plus de 1,5 Md€ de chiffre d'affaires (contre 1 Md€ en 2025), ce qui en exclut les ETI. Source : ministère de l'Économie, « Loi de finances 2026 : ce qui change pour les entreprises ».

**La TVA** est un impôt sur la consommation que l'entreprise **collecte** sur ses ventes et reverse à l'État, après déduction de la TVA qu'elle a elle-même payée sur ses achats. Elle ne pèse pas en principe sur le résultat de l'entreprise, mais elle pèse sur sa trésorerie et constitue un terrain de fraude important : la **fraude carrousel** consiste à faire circuler des marchandises entre sociétés de plusieurs pays européens pour collecter de la TVA qui ne sera jamais reversée. Les taux en France sont de 20 % (normal), 10 %, 5,5 % et 2,1 % selon les biens et services.

**Les charges sociales** financent la protection sociale ; elles sont calculées sur les salaires et constituent l'un des postes les plus contrôlés (URSSAF). Un redressement pour **travail dissimulé** ou requalification de prestataires en salariés peut représenter un passif important.

**Les impôts de production et locaux.** La **contribution économique territoriale (CET)** comprend la cotisation foncière des entreprises (CFE) et la cotisation sur la valeur ajoutée des entreprises (CVAE), qui est en cours de suppression progressive.

> 🗓 **Vérifié le 31/12/2026** — La loi de finances pour 2026 maintient la suppression progressive de la CVAE jusqu'en 2030. Le projet de loi initial prévoyait de l'avancer à 2028, mais cette disposition n'a pas été retenue dans le texte final. La loi de finances pour 2027 a été adoptée le 18 décembre 2026, puis soumise au Conseil constitutionnel : lire le texte publié avant tout calcul portant sur 2027. Source : ministère de l'Économie. *Ce point illustre un piège traité au chapitre 0.6 : plusieurs articles publiés pendant les débats parlementaires annonçaient encore une suppression en 2028.*

**La fiscalité des transactions.** La cession de titres d'une société française donne lieu à des **droits d'enregistrement** dont le taux dépend de la nature des titres (actions, parts sociales, sociétés à prépondérance immobilière). La structuration d'une acquisition a aussi des conséquences sur la déductibilité des intérêts d'emprunt et l'intégration fiscale (chapitre 25).

**Les premières notions de fiscalité internationale.** Les **prix de transfert** sont les prix pratiqués entre sociétés d'un même groupe situées dans des pays différents ; ils doivent correspondre aux prix qui seraient pratiqués entre entreprises indépendantes. Mal fixés, ils permettent de déplacer artificiellement les bénéfices vers des pays à faible imposition, et exposent à des redressements. L'**imposition minimale mondiale** (dite « Pilier 2 »), transposée en France par la loi de finances pour 2024, garantit un taux effectif minimal de 15 % pour les groupes réalisant au moins 750 M€ de chiffre d'affaires consolidé.

**La facturation électronique.** La France généralise la facturation électronique entre entreprises assujetties à la TVA selon un calendrier progressif fixé par la loi. À terme, les données de facturation transiteront par des plateformes agréées, ce qui modifiera aussi les sources de données disponibles pour l'analyse. Le calendrier et les modalités doivent être vérifiés à la date de chaque mission.

> 🔎 **En due diligence.** *Pourquoi ?* Un passif fiscal ou social caché se transmet à l'acheteur avec la société. *Où trouver ?* Liasses fiscales, avis de vérification, correspondances avec l'administration, attestations de régularité fiscale et sociale. *Comment analyser ?* Comparer la charge d'impôt au résultat (un taux effectif anormalement bas appelle une explication), identifier les contrôles passés et en cours. *Quelle décision ?* Prévoir une garantie spécifique ou un ajustement de prix (chapitres 24 et 25).

## 0.5.7 La carte des risques d'une due diligence

Voici les grandes familles de risques, avec leur définition simple et les textes de référence en droit français. Chacune est approfondie dans les parties suivantes.

| Risque | Définition simple | Texte de référence (France) | Chapitres |
|---|---|---|---|
| **Corruption** | Offrir, promettre ou accepter un avantage indu pour qu'une personne accomplisse ou s'abstienne d'accomplir un acte de sa fonction | Code pénal (notamment art. 433-1 pour les agents publics, art. 435-3 pour les agents publics étrangers, art. 445-1 pour le secteur privé) | 2, 25, 31 |
| **Trafic d'influence** | Monnayer une influence réelle ou supposée pour obtenir une décision favorable d'une autorité | Code pénal (art. 433-1 et 433-2) | 2 |
| **Favoritisme** | Avantage injustifié accordé dans un marché public | Code pénal (art. 432-14) | 2 |
| **Blanchiment** | Faciliter la justification mensongère de l'origine de biens issus d'un crime ou d'un délit, ou concourir à leur placement | Code pénal (art. 324-1) | 3 |
| **Financement du terrorisme** | Fournir des fonds en sachant qu'ils serviront à un acte terroriste | Code pénal (art. 421-2-2) | 3 |
| **Violation de sanctions et d'embargos** | Commercer avec une personne, une entité ou un pays visé par des mesures restrictives | Code des douanes (art. 459), règlements européens | 4, 33 |
| **Fraude** | Tromper pour obtenir un avantage : escroquerie, faux, abus de confiance | Code pénal (art. 313-1, 441-1, 314-1) | 17, 30 |
| **Abus de biens sociaux** | Utilisation des biens de la société contre son intérêt | Code de commerce (art. L. 241-3, L. 242-6) | 20 |
| **Fraude fiscale** | Soustraction volontaire à l'impôt | Code général des impôts (art. 1741) | 25 |
| **Conflit d'intérêts** | Situation où un intérêt personnel interfère avec une décision professionnelle | Non toujours pénal en soi ; encadré par diverses règles | 20, 22 |
| **Atteintes aux droits humains** | Travail forcé, travail des enfants, conditions indignes, atteintes aux communautés | Loi sur le devoir de vigilance, règlements européens | 5, 32 |
| **Atteintes à l'environnement** | Pollution, déforestation, non-respect des autorisations | Code de l'environnement, règlements européens | 5, 28 |
| **Risque cyber et données** | Intrusion, fuite, indisponibilité, non-respect du RGPD | RGPD, NIS2 | 27 |
| **Risque de réputation** | Dégradation de l'image auprès des clients, investisseurs, autorités | Pas de texte : conséquence des autres risques | 23 |
| **Risque de crédit et d'insolvabilité** | Défaillance d'un partenaire | Livre VI du Code de commerce | 16, 29 |

> ⚠️ **Piège.** Penser qu'un risque n'existe que s'il est pénalement sanctionné. Un conflit d'intérêts non déclaré, une dépendance à un fournisseur ou une controverse médiatique peuvent détruire de la valeur sans qu'aucune infraction n'ait été commise.

## 0.5.8 Qui fait quoi : autorités et professions

**Les principales autorités :**

| Autorité | Rôle principal |
|---|---|
| **AFA** (Agence française anticorruption) | Contrôle des dispositifs anticorruption des entreprises assujetties à Sapin II ; recommandations |
| **PNF** (Parquet national financier) | Poursuites en matière de corruption, de fraude fiscale grave et d'atteintes aux marchés financiers ; conclut les conventions judiciaires d'intérêt public (CJIP) |
| **Tracfin** | Cellule de renseignement financier : reçoit et analyse les déclarations de soupçon |
| **ACPR** | Supervision des banques et assurances, y compris en matière de lutte anti-blanchiment |
| **AMF** | Régulation des marchés financiers et des sociétés cotées |
| **CNIL** | Protection des données personnelles, y compris dans les enquêtes de due diligence |
| **DG Trésor** | Mise en œuvre des mesures de gel des avoirs ; contrôle des investissements étrangers |
| **Douanes** | Contrôle des exportations de biens à double usage, des embargos |
| **Autorité de la concurrence** | Ententes, abus de position dominante, contrôle des concentrations |
| **AMLA** (autorité européenne) | Coordination et, à terme, supervision directe en matière de lutte anti-blanchiment |
| **DOJ, SEC** (États-Unis) | Poursuites au titre du FCPA |
| **OFAC, BIS** (États-Unis) | Sanctions économiques ; contrôle des exportations |
| **SFO, OFSI** (Royaume-Uni) | Fraude grave et corruption ; sanctions financières |

**Les principales professions :**

| Profession | Rôle en due diligence |
|---|---|
| Avocats | Due diligence juridique et fiscale ; protection des échanges par le secret professionnel |
| Experts-comptables et cabinets d'audit | Due diligence financière ; ils peuvent intervenir comme conseils, distincts du commissaire aux comptes de la cible |
| Commissaires aux comptes | Certification des comptes (leur rapport est une source, pas un conseil à l'acheteur) |
| Cabinets d'intelligence économique et d'enquête | Due diligence d'intégrité, investigations, évaluation des tiers |
| Agents de recherches privées | Enquêtes soumises à agrément (chapitre 6) |
| Banques d'affaires | Conduite des processus de vente et d'acquisition |
| Fournisseurs de données | Bases d'entreprises, de sanctions, de presse, de contentieux |
| Experts techniques et sectoriels | Évaluation des actifs, de la technologie, de l'environnement |

## Le fil rouge

> 🧵 **Fil rouge — vendredi 9 octobre 2026.** En lisant le rapport de gestion de Tejo, Léa remarque une mention : « contrat d'équipement hydraulique pour une station de pompage publique en Angola, payé en dollars américains, obtenu avec l'appui d'un partenaire local ». Elle demande à Karim pourquoi il a souligné la phrase trois fois.
>
> « Trois choses, répond-il. Un : un marché public dans un pays où le risque de corruption est élevé. Deux : un "partenaire local" dont on ne sait rien. Trois : des dollars, donc probablement une banque correspondante américaine dans la chaîne de paiement. Si quelque chose s'est mal passé, Tejo pourrait intéresser un procureur portugais, un procureur américain, et demain, si Vercors rachète, le Parquet national financier. »
>
> Léa note : « ✔ Fait : contrat public angolais payé en dollars, via un partenaire local (source : rapport de gestion 2025). ○ Piste : identité et rémunération du partenaire. ○ Piste : rattachements extraterritoriaux possibles. » Karim ajoute : « Et vérifie dans le contrat si le client angolais peut résilier en cas de changement de contrôle. S'il représente une grosse part du chiffre d'affaires, c'est autant un sujet de valeur qu'un sujet d'intégrité. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Lire une directive européenne sans vérifier sa transposition nationale | Toujours chercher la loi de transposition du pays concerné |
| Considérer les recommandations des autorités comme facultatives | Les traiter comme le référentiel des contrôles |
| Limiter l'analyse au droit du pays de la cible | Identifier tous les rattachements extraterritoriaux |
| Conclure à l'absence de difficultés faute de procédure au BODACC | Se rappeler que les procédures préventives sont confidentielles |
| Ignorer le taux effectif d'impôt | Comparer la charge d'impôt au résultat et expliquer les écarts |
| Réduire les risques à ceux qui sont pénalement sanctionnés | Intégrer les risques économiques, de dépendance et de réputation |

## Bonnes pratiques

- ✅ **P0** — Dater et sourcer toute règle citée, en distinguant texte adopté, texte applicable et texte en projet.
- ✅ **P0** — Lire en priorité, dans tout contrat important, les clauses de changement de contrôle, de résiliation et de conformité.
- ✅ **P1** — Pour toute cible internationale, dresser la liste des pays dont la loi pourrait s'appliquer.
- ✅ **P1** — Recourir à un avocat ou à un fiscaliste dès qu'un point juridique ou fiscal dépasse le constat factuel.
- ✅ **P2** — Tenir à jour une fiche des autorités et de leurs publications (sanctions, décisions, recommandations).

## Limites

Ce chapitre donne des repères, pas un conseil juridique ou fiscal. L'analyste de due diligence **identifie** les risques juridiques et fiscaux et en mesure l'exposition probable ; leur **qualification** définitive relève des avocats et fiscalistes. Savoir s'arrêter et demander un avis spécialisé fait partie de la compétence professionnelle.

## Exercice guidé

> 📝 **Exercice.** Pour chacune des situations suivantes, indiquez la famille de risque principale, l'autorité française la plus directement concernée et, le cas échéant, un rattachement étranger possible.
>
> 1. Un distributeur basé à Dubaï revend en Russie des pièces fabriquées en France.
> 2. Un dirigeant de PME fait payer par sa société les travaux de sa résidence secondaire.
> 3. Un agent commercial demande une commission de 15 % sur un marché public obtenu au Maroc, payable sur un compte à Chypre.
> 4. Une société facture des prestations à sa filiale irlandaise à un prix sans rapport avec le marché.
> 5. Une société se trouve en conciliation, mais rien n'apparaît au BODACC.

**Corrigé.**

1. **Violation de sanctions et contournement** ; Douanes et DG Trésor ; rattachement américain possible si des biens d'origine américaine ou des paiements en dollars sont en jeu (chapitres 4 et 33).
2. **Abus de biens sociaux** ; Parquet ; pas de rattachement étranger a priori.
3. **Corruption d'agent public étranger** (risque élevé : commission élevée, compte dans un pays tiers sans lien avec la prestation) ; PNF et, pour une entreprise assujettie à Sapin II, contrôle de son dispositif par l'AFA ; rattachement américain possible en cas de paiement en dollars ou de lien avec les États-Unis (chapitres 2 et 31).
4. **Risque fiscal de prix de transfert** ; administration fiscale ; l'administration irlandaise peut aussi être concernée.
5. **Risque d'insolvabilité** ; aucune autorité n'est publiquement informée, puisque la procédure est confidentielle ; l'analyste ne peut le découvrir que par d'autres indices ou par question directe dans une mission collaborative.

## Synthèse

- Le droit s'organise en hiérarchie ; le **règlement européen** s'applique directement, la **directive** doit être transposée.
- Le **droit non contraignant** sert de référentiel réel aux autorités.
- Les **personnes morales** peuvent être pénalement responsables ; plusieurs pays appliquent leur loi **hors de leur territoire**.
- Les clauses de **changement de contrôle**, de résiliation et de conformité sont prioritaires dans tout contrat.
- Les **procédures préventives** sont confidentielles ; les autres sont publiées au BODACC.
- Les impôts créent des risques de **passif caché** ; les régimes évoluent chaque année et doivent être datés.
- La **carte des risques** et la carte des **autorités** permettent de situer chaque constat.

## Auto-évaluation

1. Quelle est la différence entre un règlement et une directive européens ?
2. Pourquoi une entreprise française peut-elle être poursuivie aux États-Unis pour une corruption commise en Afrique ?
3. Qu'est-ce qu'une clause de changement de contrôle et pourquoi est-elle critique en acquisition ?
4. Pourquoi l'absence de procédure au BODACC ne prouve-t-elle pas l'absence de difficultés ?
5. Qu'est-ce qu'une fraude carrousel à la TVA ?
6. Quelle autorité française contrôle les dispositifs anticorruption des entreprises ?

*Réponses : (1) le règlement s'applique directement et uniformément, la directive doit être transposée par chaque État ; (2) parce qu'un lien avec les États-Unis (paiement en dollars, cotation, serveur, personne américaine) peut suffire à fonder leur compétence ; (3) une clause qui permet au cocontractant de résilier ou renégocier si l'actionnaire change, ce qui peut faire perdre un contrat le jour du rachat ; (4) parce que le mandat ad hoc et la conciliation sont confidentiels ; (5) un circuit de ventes entre sociétés de plusieurs pays européens permettant de collecter une TVA jamais reversée ; (6) l'Agence française anticorruption (AFA).*

---
