---
title: Chapitre 19 — Identifier et cartographier une entité
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie IV — Enquêter sur les entités, la gouvernance et les personnes
  - index.md
---

**Objectifs.** Identifier une entité sans ambiguïté grâce à ses identifiants ; exploiter les registres français et étrangers en connaissant leurs différences ; reconstituer l'organigramme d'un groupe ; vérifier les licences et autorisations nécessaires à l'activité ; repérer les signaux d'alerte liés à la structure ; vérifier la réalité opérationnelle d'une société.

**Prérequis.** Chapitres 0.1, 8, 9 et 11.

> 🎯 **Livrable du chapitre.** Une **fiche d'identité d'entité** complète : identifiants, forme, date de création, siège et établissements, objet social, activité réelle observée, licences, historique des modifications, organigramme du groupe, signaux d'alerte, avec la source et la date de chaque élément.

## 19.1 Les identifiants

| Identifiant | Portée | Utilité |
|---|---|---|
| **SIREN / SIRET** | France | Identifiant unique de l'entreprise et de ses établissements (chapitre 0.1) |
| **Numéro de TVA intracommunautaire** | Union européenne | Vérifiable gratuitement via le système européen VIES, qui confirme qu'un numéro est valide à une date donnée |
| **Numéro EORI** | Union européenne | Identifiant douanier, vérifiable en ligne ; indique qu'une entreprise réalise des opérations de dédouanement |
| **LEI** (*Legal Entity Identifier*) | Mondial | Code de 20 caractères, attribué aux entités qui interviennent sur les marchés financiers ; la base de la fondation GLEIF est gratuite et indique, pour beaucoup d'entités, la société mère directe et ultime |
| **Numéros d'immatriculation nationaux** | Par pays | Numéro de société britannique, numéro KRS polonais, NIPC portugais, numéro de registre allemand, numéro de licence d'une zone franche émirienne |
| **Numéro D-U-N-S** | Commercial | Identifiant propriétaire d'un fournisseur de données, utile pour croiser les bases |

> ✅ **Bonne pratique.** Toute entité du dossier reçoit, dès sa première apparition, son **identifiant national** et, s'il existe, son **LEI**. Ces identifiants sont utilisés ensuite pour toutes les recherches, ce qui élimine la plupart des confusions entre homonymes.

## 19.2 Les registres français en pratique

Le chapitre 8 a présenté les sources ; voici ce qu'on y cherche concrètement pour identifier une entité française.

| Information | Où la trouver |
|---|---|
| Dénomination, forme, capital, siège, date d'immatriculation, objet social | Extrait du RNE ou extrait Kbis |
| Dirigeants actuels et passés, commissaires aux comptes | RNE ; historique des annonces au BODACC |
| Statuts et leurs modifications | Actes déposés (RNE, Infogreffe) |
| Établissements, activité principale, tranche d'effectif | Répertoire Sirene, Annuaire des Entreprises |
| Comptes annuels | RNE, Infogreffe (sauf option de confidentialité) |
| Événements : transferts de siège, changements de dirigeants, procédures collectives | BODACC |
| Sûretés, nantissements, privilèges | Infogreffe (inscriptions) |

**L'historique** est souvent plus instructif que la situation actuelle : une société qui a changé quatre fois de dirigeant, trois fois de siège et deux fois d'objet social en cinq ans raconte une histoire.

## 19.3 Les registres étrangers : une grande hétérogénéité

Les registres étrangers diffèrent par ce qu'ils publient, leur coût, leur langue et leur fiabilité.

| Type de registre | Exemples | Ce qu'on y trouve en général |
|---|---|---|
| **Ouvert et gratuit** | Royaume-Uni (Companies House), plusieurs pays nordiques, Allemagne (registre du commerce consultable gratuitement depuis 2022) | Dirigeants, actionnaires ou personnes exerçant un contrôle, comptes, historique |
| **Payant ou partiel** | Portugal (certificat permanent consultable par code), nombreux pays européens | Extraits officiels, souvent sans actionnariat détaillé |
| **Limité** | Zones franches des Émirats, certaines juridictions offshore | Existence, numéro de licence, parfois dirigeants ; actionnariat rarement public |
| **Fragmenté** | États-Unis (registres tenus par chaque État) | Existence, agent d'enregistrement ; très peu sur les propriétaires dans certains États |

> 🗓 **Vérifié le 31/12/2026** — **Royaume-Uni** : depuis le 18 novembre 2025, la vérification d'identité est obligatoire pour les nouveaux dirigeants et les personnes exerçant un contrôle significatif inscrits à Companies House ; la période de transition des personnes déjà inscrites s'est achevée le 17 novembre 2026. À cette date, environ 88 % des sociétés respectaient l'obligation, et plus de 12 millions de fonctions avaient été vérifiées. Le registre poursuit le rattrapage et les sanctions. Source : [gouvernement britannique](https://www.gov.uk/government/news/identity-verification-is-making-the-uks-company-register-more-trustworthy). Le registre indique le statut de vérification de chaque personne. **États-Unis** : depuis 2025, les sociétés américaines sont exemptées de déclaration de leurs bénéficiaires effectifs au registre fédéral prévu par le *Corporate Transparency Act*, qui ne vise plus que certaines sociétés étrangères.

> 🔎 **En due diligence.** Le statut de vérification d'identité au registre britannique est désormais un **indicateur utile** : un dirigeant ou un actionnaire de contrôle non vérifié est un signal qui mérite une question.

**Les registres de pays à faible transparence** obligent souvent à recourir à des correspondants locaux, ou à des sources indirectes (publications officielles de constitution de sociétés, presse, marchés publics, données douanières). Dans certains pays, les statuts des sociétés sont publiés au journal officiel lors de leur constitution : une source primaire précieuse lorsqu'elle existe.

## 19.4 Reconstituer l'organigramme d'un groupe

**Les sources de l'organigramme :**

1. **L'annexe des comptes** (liste des filiales et participations, avec pourcentages) ;
2. **Le périmètre de consolidation** dans les comptes consolidés ;
3. **Les registres** de chaque entité (actionnaires déclarés) ;
4. **Les données de la fondation GLEIF** sur les relations de détention, pour les entités qui ont un LEI ;
5. **Les bases commerciales**, à vérifier lien par lien (chapitre 8) ;
6. **Les documents de la cible** en mission collaborative.

**La méthode** consiste à partir de l'entité étudiée, à remonter vers ses actionnaires (jusqu'aux personnes physiques, chapitre 20) et à descendre vers ses filiales, en notant pour **chaque lien** : le pourcentage de capital, le pourcentage de droits de vote s'il diffère, la date de la situation, la source et son statut.

**La visualisation.** Un organigramme se dessine sous forme de graphe : des nœuds (entités et personnes) reliés par des flèches (détention, direction). Des outils de visualisation de réseaux, y compris des tableurs ou des logiciels libres, facilitent ce travail. Le graphe fait apparaître des structures que les tableaux cachent : détentions circulaires, intermédiaires inutiles, personnes présentes à plusieurs endroits.

## 19.5 Les licences et autorisations

Certaines activités ne peuvent être exercées qu'avec une **autorisation** : services financiers, assurance, transport, santé, sécurité privée, gestion de déchets, installations industrielles à risque, crypto-actifs, jeux d'argent. Vérifier qu'une entité dispose des autorisations exigées par son activité est un contrôle simple et souvent révélateur.

| Domaine (France) | Où vérifier |
|---|---|
| Banques, établissements de paiement et de monnaie électronique | Registre des agents financiers (REGAFI) |
| Intermédiaires en assurance, banque et finance | Registre de l'ORIAS |
| Prestataires de services sur crypto-actifs | Listes de l'AMF |
| Installations classées pour l'environnement | Base Géorisques |
| Transport routier | Registres des transporteurs |
| Activités privées de sécurité et de recherches privées | CNAPS |

À l'étranger, chaque pays a ses registres ; dans les zones franches, la **licence** délivrée par l'autorité de la zone précise l'activité autorisée (commerce général, conseil, logistique). Une société qui exerce une activité non couverte par sa licence est en infraction locale, et révèle peut-être une activité réelle différente de celle déclarée.

## 19.6 Les signaux d'alerte liés à la structure

| Signal | Pourquoi il compte |
|---|---|
| **Adresse de domiciliation partagée** par des centaines de sociétés | Courant et légal, mais typique des sociétés sans activité réelle |
| **Création récente** pour une société qui revendique une longue expérience | Incohérence de présentation |
| **Capital très faible** pour une activité qui suppose des moyens importants | Société sans substance financière |
| **Objet social vague** (« toutes activités commerciales ») ou qui change souvent | Absence de spécialisation réelle, ou adaptation à des opérations ponctuelles |
| **Dirigeants professionnels** inscrits dans des dizaines ou centaines de sociétés | Typique des prête-noms fournis par des sociétés de domiciliation |
| **Transferts de siège répétés**, notamment entre juridictions | Éloignement des créanciers ou des autorités |
| **Comptes non déposés** alors que la loi l'impose | Désorganisation ou dissimulation |
| **Société dormante réactivée** juste avant une opération | Réutilisation d'une coquille pour bénéficier d'une ancienneté apparente |

## 19.7 Vérifier la réalité opérationnelle

Une société peut exister juridiquement sans activité réelle. Pour vérifier sa **substance** :

- **les locaux** : imagerie, visites, cohérence avec l'activité (chapitre 9) ;
- **les personnes** : effectifs déclarés, profils professionnels, offres d'emploi ;
- **l'activité** : comptes cohérents avec l'activité annoncée, références clients vérifiables, présence dans les données douanières ou les marchés publics ;
- **les identifiants actifs** : numéro de TVA valide dans VIES, numéro EORI pour une entreprise qui importe ou exporte ;
- **la cohérence d'ensemble** : la taille déclarée, les moyens observables et les flux financiers concordent-ils ?

## Le fil rouge

> 🧵 **Fil rouge — lundi 4 janvier 2027.** Léa établit la fiche d'identité de Caspian Gate Trading FZE. L'extrait de licence obtenu auprès de l'autorité de la zone franche de Ras Al Khaimah indique : constitution en août 2025, licence de « commerce général », deux actionnaires (M. Aidar Seitkali, 51 %, et M. Nurlan Abenov, 49 %), un directeur, M. Seitkali.
>
> L'adresse est celle d'un centre d'affaires qui héberge, selon une recherche dans une base commerciale, environ **340 sociétés**. Caspian Gate n'a pas de LEI. Sa constitution en 2025 contredit la mention « dix ans d'expérience » de son site, relevée en novembre. La société n'a déposé aucun compte accessible ; les zones franches n'en imposent pas toujours la publication.
>
> Léa remplit la grille des signaux : adresse partagée, création récente, présentation incohérente, licence de commerce général sans spécialisation. Aucun signal n'est décisif seul ; ensemble, ils confirment le niveau d'évaluation renforcé. Elle ajoute une question au questionnaire : « Merci de fournir les références de trois clients finaux en Asie centrale et vos derniers états financiers. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Identifier une société par son nom seul | Utiliser l'identifiant national et le LEI |
| Se limiter à la situation actuelle | Examiner l'historique des modifications |
| Recopier l'organigramme d'une base commerciale | Vérifier chaque lien dans une source primaire, avec sa date |
| Oublier de vérifier les autorisations d'exercer | Contrôler les registres réglementaires du secteur |
| Conclure à une société écran sur un seul signal | Combiner les signaux et vérifier la substance |
| Supposer que tous les registres publient la même chose | Connaître les limites de chaque registre étranger |

## Bonnes pratiques

- ✅ **P0** — Attribuer à chaque entité son identifiant national et, s'il existe, son LEI.
- ✅ **P0** — Dater et sourcer chaque lien de l'organigramme.
- ✅ **P1** — Vérifier les autorisations requises par l'activité.
- ✅ **P1** — Vérifier la substance (locaux, personnes, activité, identifiants actifs).
- ✅ **P2** — Représenter les groupes sous forme de graphe.

## Limites

Les registres décrivent ce qui a été déclaré, avec plus ou moins de contrôle selon les pays. Une société peut être parfaitement en règle sur le papier et n'être qu'une façade. À l'inverse, une petite société légitime peut présenter plusieurs signaux d'alerte sans rien avoir à cacher. Seule la combinaison des sources permet de conclure.

## Exercice guidé

> 📝 **Exercice.** Vous devez identifier « Nordwind Logistics », présentée comme un transitaire allemand. Indiquez les cinq vérifications prioritaires et ce que chacune permet d'établir.

**Corrigé.**

1. **Registre du commerce allemand** : existence, forme (GmbH ?), numéro, siège, dirigeants, objet social, historique, comptes publiés au registre des entreprises.
2. **VIES** : validité du numéro de TVA allemand à la date de la vérification.
3. **EORI** : existence d'un numéro douanier, cohérent avec une activité de transitaire.
4. **LEI et bases commerciales** : éventuelle société mère, filiales, liens avec d'autres entités, à vérifier ensuite dans les registres.
5. **Substance** : imagerie de l'adresse (entrepôt ou bureau de domiciliation ?), effectifs et profils, références clients, cohérence avec l'activité de transitaire.

## Synthèse

- Une entité s'identifie par ses **identifiants** (national, TVA, EORI, LEI), jamais par son nom seul.
- Les **registres français** donnent identité, dirigeants, actes, comptes et événements ; l'**historique** est instructif.
- Les **registres étrangers** sont hétérogènes ; la réforme britannique et le recul américain modifient la transparence disponible.
- L'**organigramme** se reconstitue lien par lien, avec date et source, et gagne à être visualisé.
- Les **licences** et autorisations sont un contrôle simple et révélateur.
- Les **signaux structurels** se combinent ; la **substance** se vérifie.

## Auto-évaluation

1. À quoi sert le système VIES ?
2. Que peut apporter la base de la fondation GLEIF ?
3. Pourquoi l'historique des modifications d'une société est-il instructif ?
4. Citez cinq signaux d'alerte liés à la structure.
5. Comment vérifier la substance d'une société ?

*Réponses : (1) à vérifier la validité d'un numéro de TVA intracommunautaire à une date donnée ; (2) l'identifiant LEI et, souvent, la société mère directe et ultime ; (3) parce que les changements fréquents de dirigeants, de siège ou d'objet révèlent une instabilité ou des opérations ponctuelles ; (4) adresse partagée, création récente, capital faible, objet vague, dirigeants professionnels, transferts de siège, comptes non déposés, coquille réactivée ; (5) par les locaux, les personnes, l'activité, les identifiants actifs et la cohérence d'ensemble.*

---
