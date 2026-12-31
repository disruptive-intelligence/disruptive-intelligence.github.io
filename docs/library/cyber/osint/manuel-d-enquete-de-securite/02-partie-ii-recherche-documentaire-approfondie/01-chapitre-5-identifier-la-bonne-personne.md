---
title: Chapitre 5 — Identifier la bonne personne
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie II — Recherche documentaire approfondie
  - index.md
---

Une seule erreur peut ruiner un dossier entier et nuire gravement à quelqu'un : attribuer à une personne ce qui appartient à une autre. Elle est banale. Elle ne vient pas d'un manque d'outils, mais d'un soulagement. On cherchait un résultat, on en a trouvé un, on s'arrête.

## 5.1 Un nom n'est pas une identité

Alexandre Martin porte volontairement un nom courant. Dans l'archive scientifique HAL, une recherche sur ce prénom et ce nom renvoie soixante-cinq publications à la fin de décembre 2026. Une trentaine relèvent des sciences de l'ingénieur, une douzaine de la biologie. Combien de personnes différentes se cachent derrière ? Le nombre affiché ne le dit pas.

Le raisonnement naïf procède ainsi : même prénom, même nom, même domaine, donc même personne. Or les ingénieurs s'appellent souvent Martin, et les Martin sont souvent ingénieurs. Quand un critère est fréquent dans la population où l'on cherche, il n'apporte presque rien.

Un critère a de la valeur s'il est **rare**, **stable** et **vérifiable**. Rare : peu de gens le partagent. Stable : il ne change pas tous les deux ans. Vérifiable : une source sérieuse l'atteste. Une ville de résidence échoue aux trois. Un numéro d'immatriculation de société réussit les trois.

## 5.2 Les éléments qui distinguent

| Élément | Pouvoir de distinction | Précaution |
|---|---|---|
| Nom et prénom | Faible pour un nom courant | Accents, inversions, nom d'usage |
| Tous les prénoms | Moyen | Présents dans certains registres seulement |
| Mois et année de naissance | Moyen à fort, avec le nom | N'utiliser que si la personne les a communiqués ou s'ils figurent dans un registre légitimement consulté |
| Employeur et dates | Fort lorsqu'ils concordent | Un homonyme peut travailler dans le même groupe |
| Numéro d'immatriculation d'une société | Très fort | Identifie la société ; il faut encore relier la personne |
| Identifiant de chercheur | Fort | Fichiers parfois mélangés entre homonymes |
| Adresse électronique professionnelle | Fort à une date donnée | Peut être réattribuée |
| Photographie | Trompeur | Ressemblance, images reprises ; à exclure |
| Ville, âge approximatif | Faible | Très partagés |

L'adresse personnelle ne figure pas dans ce tableau. Elle distinguerait bien, mais on n'en a pas besoin et sa recherche serait intrusive. Il en va de même du numéro de téléphone privé et de la reconnaissance faciale. **La meilleure méthode d'identification est celle qui se passe d'identifiants privés.**

Le registre national des entreprises facilite ce travail. L'INPI indique qu'il diffuse, pour les personnes physiques inscrites, le nom, le nom d'usage, les prénoms, le mois et l'année de naissance et la commune de résidence, ainsi que les pièces annexées.[^t1-i5-rne] Le jour exact et l'adresse n'y sont pas proposés au public. Des pièces anciennes peuvent toutefois en contenir : on ne les recopie pas.

## 5.3 Combien d'homonymes ? Un calcul de tête

L'intuition sous-estime toujours le nombre d'homonymes. Un petit calcul la corrige. Supposons, pour l'exemple, un prénom et un nom portés par **quatre cents** personnes en France. Leurs naissances se répartissent sur environ soixante ans, soit sept cent vingt mois. En moyenne, 0,55 personne porte ce nom **et** est née un mois donné. Trouver par hasard un homonyme du même mois n'a donc rien d'extraordinaire.

La répartition n'est d'ailleurs pas régulière. Un prénom à la mode pendant dix ans concentre ses porteurs. Pour ces quatre cents personnes, la moitié peut être née dans la même décennie. On compte alors plus d'une personne et demie par mois de naissance. **Pour un nom courant et un prénom de mode, nom, prénom, mois et année ne suffisent pas à identifier quelqu'un.**

Ajoutons un quatrième élément. Si une personne sur mille exerce le métier recherché, la probabilité d'une coïncidence complète tombe sous deux pour mille. À condition que ce métier ne soit pas lui-même répandu dans le milieu où l'on cherche. Parmi les auteurs d'un colloque d'ingénieurs, tout le monde est ingénieur, et ce quatrième élément ne vaut plus rien.

La leçon se retient sans chiffre : **un critère vaut par sa rareté dans l'endroit où l'on cherche**, et non dans la population générale.

## 5.4 La fiche d'identification documentaire

La fiche rassemble les éléments de départ, avec leur origine. Elle n'affirme rien au-delà.

| Champ | Information | Origine | Statut |
|---|---|---|---|
| Identité professionnelle | Alexandre Martin | Candidat | Déclarée |
| Mois et année de naissance | Mai 1992 | Candidat, pour les registres | Déclarés |
| Fonction | Ingénieur systèmes | DOC-001 | Déclarée |
| Organisme actuel | Arcadine Systèmes | DOC-001 | À confirmer |
| Activités antérieures | Dorsale Études, Bastelle Ingénierie | DOC-001 | À confirmer |
| Formation | Diplôme d'ingénieur, 2015 | DOC-001, DOC-002 | À confirmer |
| Sociétés | Cobaltine Conseil, Estuaire Capteurs | DOC-001 | À vérifier |
| Variantes du nom | A. Martin | Publications | À manier avec prudence |

Un point de méthode : la fiche contient des éléments **demandés** à la personne pour éviter de la confondre. Expliquer cette raison suffit presque toujours. « Il existe de nombreux Alexandre Martin. Pour ne pas vous attribuer la société d'un autre, j'ai besoin du mois et de l'année de votre naissance. »

## 5.5 Constituer le dossier initial

Avant la première recherche, on réunit ce que la personne peut fournir elle-même. C'est plus rapide, plus exact et plus respectueux que de le deviner. La demande tient en une page et dit à quoi sert chaque pièce.

| Pièce demandée | À quoi elle sert | Ce que l'on peut masquer |
|---|---|---|
| Parcours détaillé, au mois près | Point de départ de la chronologie | Loisirs, situation familiale, photographie |
| Copie des diplômes utiles au poste | Préparer la confirmation auprès de l'école | Notes |
| Certificats de travail | Dates et fonctions | Rien, ils ne contiennent ni salaire ni motif |
| Liste des mandats et participations en rapport avec le secteur | Recherche dans les registres par société | Valeur du patrimoine |
| Noms professionnels utilisés, identifiant de chercheur | Éviter les confusions | Raison d'un changement de nom |
| Mois et année de naissance | Écarter les homonymes | Jour, lieu |
| Déclaration d'intérêts | Conflits potentiels | Identité des proches |

On n'accepte pas une pièce « tant qu'on y est ». Un candidat zélé envoie parfois son avis d'imposition, son livret de famille ou un bilan médical. On les lui **rend**, on supprime le courriel et on le remercie en expliquant pourquoi. Une donnée que l'on ne possède pas ne peut ni fuiter, ni influencer.

> **Lettre type.** « Pour préparer votre arrivée, nous vérifions l'exactitude du parcours et l'absence de conflit d'intérêts avec le poste. Merci de nous transmettre les pièces de la liste jointe avant le 20 janvier, par l'espace sécurisé. Vous pouvez masquer les éléments indiqués dans la troisième colonne. Nous confirmerons votre diplôme auprès de l'école et vos emplois auprès des employeurs que vous nous autorisez à contacter dès maintenant. N'envoyez aucune information sur votre santé, vos opinions ou vos proches. »

L'expression « que vous nous autorisez à contacter dès maintenant » protège une personne encore en poste. On interroge son employeur actuel plus tard, avec son accord, ou l'on se contente d'une attestation et d'un bulletin de paie dont les montants sont masqués.

## 5.6 La désambiguïsation en cinq gestes

**Premier geste : partir d'un point certain.** On commence par un élément que la personne a donné et qu'un tiers officiel confirme. Pour Alexandre Martin, c'est la société Cobaltine Conseil. Sa fiche au registre mentionne un président né en mai 1992. Nom, prénom, mois, année et société concordent : l'identité est solide.

**Deuxième geste : avancer de proche en proche.** Depuis ce point, on cherche un second élément relié au premier. Les actes de Cobaltine mentionnent-ils une profession, un autre mandat ? On n'élargit jamais d'un seul coup à tout Internet.

**Troisième geste : chercher l'incompatibilité.** Pour chaque résultat, on se demande ce qui prouverait qu'il s'agit de **quelqu'un d'autre**. Une date, une fonction simultanée à l'autre bout du pays, un diplôme différent. Un seul élément incompatible et vérifié pèse plus lourd que cinq ressemblances.

**Quatrième geste : classer.** Quatre catégories suffisent.

| Classement | Condition | Usage |
|---|---|---|
| Attribué | Un élément fort concorde, aucun ne s'oppose | Peut figurer au rapport |
| Probable | Plusieurs éléments moyens concordent | À confirmer avant tout usage |
| Indéterminé | Éléments insuffisants | N'est pas utilisé |
| Écarté | Un élément incompatible est vérifié | Conservé dans le journal, avec la raison |

**Cinquième geste : demander.** Si un résultat important reste probable, on pose la question. « Êtes-vous l'auteur de cette communication de 2019 ? » coûte une minute.

## 5.7 Trois résultats, trois sorts

Salomé trouve trois éléments au nom d'Alexandre Martin.

**Une liquidation judiciaire.** Une annonce légale de 2019 concerne « Martin Rénovation », dont le gérant s'appelle Alexandre Martin. L'information serait délicate si elle le concernait. Le registre donne une naissance en 1978. Il s'agit d'une autre personne. Classement : **écarté**. Le journal indique la raison, sans recopier le détail de la procédure.

**Des articles d'hydrologie.** Ils portent le même nom, avec l'affiliation d'une université. Les dates recouvrent l'emploi chez Bastelle. Rien ne relie les deux. Classement : **indéterminé**, puis écarté lorsque le candidat répond qu'il n'en est pas l'auteur et que la page du chercheur le confirme.

**Une communication de colloque.** Les actes de juin 2022 citent « A. Martin, responsable des essais, Arcadine Systèmes ». L'initiale seule serait faible. L'employeur, la fonction et la date concordent. Classement : **attribué**. Cette pièce devient DOC-007.

Imaginons que la liquidation ait été classée trop vite. Le rapport aurait mentionné une « défaillance passée ». Le candidat aurait été écarté sans explication, et personne ne lui aurait dit pourquoi. C'est ainsi que se produisent les injustices silencieuses.

## 5.8 Les pièges ordinaires

**Le profil agrégé.** Certains sites fabriquent automatiquement une fiche par nom et y mélangent plusieurs personnes. Leur présentation soignée donne une impression de sérieux. On ne les utilise pas comme preuve.

**Le nom d'usage.** Une personne peut publier sous un nom, travailler sous un autre et figurer au registre sous un troisième. On demande simplement quels noms professionnels ont été utilisés. Un changement de nom peut avoir une raison intime. On n'en cherche pas la cause.

**La translittération.** Un nom écrit d'abord en arabe, en cyrillique ou en chinois possède plusieurs graphies latines. Une différence d'orthographe n'indique aucune dissimulation. On établit la liste des graphies avec la personne.

**Le numéro d'identification du chercheur.** Il aide, mais il n'est pas infaillible. Certains catalogues fusionnent deux homonymes, ou coupent une même personne en deux.

**L'assistant conversationnel.** Un modèle de langage à qui l'on demande « qui est Alexandre Martin ? » peut assembler trois vies en une biographie parfaitement fluide. On ne l'emploie jamais pour identifier quelqu'un.

## 5.9 Exercice

**Mission.** Votre dossier porte sur Camille Roussel, ingénieure, née en mars 1987, employée chez Tarnis Énergie depuis 2018. Classez ces cinq résultats.

1. Registre : Camille Roussel, née en mars 1987, présidente de Roussel Études, société créée en 2016 et fermée en 2018.
2. Actes d'un colloque, 2021 : « C. Roussel, Tarnis Énergie ».
3. Article de presse, 2020 : « Camille Roussel, 34 ans, élue d'une commune voisine ».
4. Site de profils : « Camille Roussel, ingénieure, Tarnis Énergie, ancienne avocate ».
5. Registre : Camille Roussel, né en mars 1987, gérant d'une boulangerie depuis 2015.

**Corrigé.** Le premier résultat est **probable** : nom, mois et année concordent, et la fermeture précède de peu l'embauche. Une question ou un acte mentionnant la profession permettra de l'attribuer. Le deuxième est **attribué**, sous réserve qu'aucun autre C. Roussel ne travaille chez Tarnis, ce qu'un annuaire professionnel peut confirmer. Le troisième est **écarté** : une personne née en mars 1987 a 33 ans jusqu'en mars 2021. L'élément est d'ailleurs hors du sujet, car un mandat local n'intéresse le dossier que s'il crée une incompatibilité prévue par les règles du poste. Le quatrième ne prouve rien : la mention « ancienne avocate » suggère un mélange. Le cinquième paraît très proche, et c'est le piège. Deux personnes peuvent partager nom, prénom, mois et année. L'accord au masculin et l'activité à temps plein depuis 2015 invitent à le classer **indéterminé**, puis à consulter l'acte pour l'écarter. On ne retient surtout pas que la candidate « cache une boulangerie ».

[^t1-i5-rne]: INPI, [éléments de conformité du registre national des entreprises](https://www.inpi.fr/sites/default/files/%C3%89l%C3%A9ments_de_conformit%C3%A9_au_CHAPITRE_III_RGPD_sur_la_transparence_des_traitement1-RNE.pdf), qui cite l'article L. 123-52 du code de commerce.
