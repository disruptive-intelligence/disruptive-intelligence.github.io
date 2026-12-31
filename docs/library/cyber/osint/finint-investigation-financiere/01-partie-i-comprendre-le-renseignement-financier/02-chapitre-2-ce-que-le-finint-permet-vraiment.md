---
title: Chapitre 2 — Ce que le FININT permet vraiment
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie I — Comprendre le renseignement financier
  - index.md
---

## Objectif du chapitre

Cartographier précisément les **résultats utiles** que le FININT peut produire, pour ajuster les attentes et structurer les livrables. Un analyste qui sait ce que sa discipline permet réellement écrit mieux et déçoit moins.

## Le concept

Le FININT permet de produire **six grandes familles de résultats** opérationnels.

1. **Cartographies de réseaux** — qui détient quoi, qui dirige quoi, qui est lié à qui, par quel mécanisme (capital, mandat, parenté, adresse partagée, lien documentaire).
1. **Reconstitutions de flux** — d’où vient l’argent, par où transite-t-il, où va-t-il, sous quelle forme, à quels intervalles, avec quels libellés et quelles contreparties.
1. **Identifications de bénéficiaires effectifs** — la personne physique qui contrôle ultimement une structure, avec un niveau de confiance qualifié.
1. **Profils patrimoniaux** — comparaison entre actifs visibles, revenus déclarés, signaux de train de vie, et activité connue.
1. **Qualifications typologiques** — schéma X est compatible avec une typologie de blanchiment classique, de TBML, de carrousel TVA, de corruption, etc., avec un niveau de confiance.
1. **Recommandations actionnables** — signalement, gel, dissémination, sollicitations complémentaires, escalade vers le judiciaire.

Chaque résultat est livré avec une **traçabilité des sources** et un **niveau de confiance** : c’est ce qui le rend exploitable par d’autres acteurs (parquet, magistrat, équipe d’audit, comité de risque interne).

## L’utilité opérationnelle

Selon le contexte, ces résultats servent des fonctions différentes :

- **En CRF** : alimenter une transmission au parquet, une dissémination Egmont, un gel TRACFIN, ou enrichir une analyse stratégique sectorielle.
- **En conformité bancaire** : qualifier ou écarter un soupçon avant DS, motiver une rupture de relation d’affaires, alimenter un dossier d’audit interne.
- **En due diligence** : établir un rapport KYC/KYB approfondi avant entrée en relation, lors d’une fusion-acquisition, ou avant un partenariat stratégique.
- **En investigation journalistique** : étayer un article ou une enquête longue.
- **En cabinet d’avocat ou expert** : préparer une procédure civile, fiscale, ou pénale ; soutenir un client victime ; assurer une défense documentée.
- **En recouvrement d’actifs** : localiser des biens dissimulés, soutenir une saisie conservatoire ou une exécution forcée à l’international.

## Méthode — qu’est-ce qu’un livrable « utile »

Un livrable FININT utile vérifie cinq propriétés :

1. **Pertinent par rapport au mandat** — il répond aux questions de renseignement formulées au cadrage.
1. **Calibré en confiance** — chaque conclusion est accompagnée de son niveau de confiance.
1. **Sourcé** — chaque élément factuel est traçable.
1. **Actionnable** — il propose des suites, pas seulement des constats.
1. **Lisible par un non-expert** — un magistrat, un comité de risque ou un journaliste doit pouvoir l’exploiter sans avoir besoin de l’expliquer.

À l’inverse, un livrable FININT **non utile** : long, exhaustif, descriptif, sans conclusion claire, sans niveau de confiance, sans recommandation, illisible hors du cercle des analystes.

## Mini-walkthrough

Une demande typique : *« Voici un dirigeant suspect, dis-moi ce que tu peux dire de son patrimoine ».* Que peut produire le FININT ?

- **Patrimoine immobilier identifié** (au degré accessible aux sources ouvertes ou aux droits de communication) : trois biens en France, un en Espagne, peut-être un à Dubaï via une société écran. Niveau de confiance : *probable* à *quasi-certain* selon les sources.
- **Patrimoine financier visible** : participations dans 5 sociétés (registres), 1 fonds d’investissement (presse), comptes étrangers présumés via EAR/CRS (sources fermées, accessibles en CRF uniquement).
- **Train de vie observable** : véhicule de luxe identifié, voyages réguliers visibles sur réseaux sociaux, école privée pour les enfants.
- **Discordance avec revenus déclarés** : oui, significative — *facteur de soupçon élevé*, mais explicable par des sources non identifiées (héritage non documenté ? activités antérieures ?).

Conclusion calibrée : *« Le patrimoine identifié dépasse de plusieurs ordres de grandeur les revenus déclarés sur la période. Les origines des fonds ne sont pas établies par les sources mobilisées. Hypothèses non exclusives : revenus non déclarés, héritage non documenté, prête-nom, financement par tiers. Recommandation : approfondir via […] »*.

## D’un résultat à une décision

Les six familles de résultats n’ont d’intérêt que si quelqu’un en fait quelque chose. Prenons la même information, « cette société est probablement contrôlée par une autre personne que son gérant ». La banque y lit une raison de demander des justificatifs ou de fermer la relation. Le magistrat y voit une personne à identifier et un compte à examiner. Le journaliste y trouve une question à poser, avant toute publication. Le service achats décide de ne pas signer.

Avant de rédiger, demandez-vous donc ce que le lecteur aura à décider lundi matin. Cette question raccourcit la note de moitié. Elle modifie aussi le niveau de preuve nécessaire : refuser un nouveau fournisseur demande un doute raisonnable et documenté ; bloquer les comptes d’une personne exige beaucoup plus.

## Un résultat négatif est un résultat

Une enquête qui n’a rien trouvé n’est pas un échec, à condition d’indiquer où l’on a cherché. « Aucun lien identifié entre les deux sociétés dans les registres français, britannique et luxembourgeois, consultés le 4 mars » est une phrase utile. « Rien à signaler » ne l’est pas, puisque le lecteur ne sait pas si l’on a examiné trois registres ou aucun. Écarter clairement une piste évite à un collègue de la reprendre six mois plus tard, et protège parfois une personne injustement soupçonnée.

## Erreurs fréquentes

- **Promettre l’identification certaine d’un UBO masqué** dans une juridiction opaque sans sources fermées — souvent impossible.
- **Annoncer une « preuve de blanchiment »** : ce vocabulaire appartient au judiciaire, pas au renseignement.
- **Ignorer la dimension temporelle** : une cartographie est valable à une date. Six mois plus tard, l’organisation a peut-être muté.

## Limites

Le FININT **ne dit pas** :

- *« cette personne est coupable »* — c’est le tribunal qui dit cela ;
- *« ce flux prouve le blanchiment »* — il *est compatible avec* un schéma de blanchiment ;
- *« cette société est une société écran »* — sauf à pouvoir le démontrer rigoureusement (chapitre 26) ;
- *« telle juridiction est complaisante »* — c’est un débat politique et diplomatique.

## Lien avec le fil rouge

> **CLEARFLOW — Calibrage des attentes**
> 
> Au cadrage, Nassim explique au coordinateur du dossier ce qu’il pourra et ne pourra pas livrer. Il pourra reconstituer les flux observables, cartographier les sociétés et mandataires, identifier le patrimoine français visible, qualifier les schémas avec un niveau de confiance, et recommander les actions. Il ne pourra pas, sans coopération chypriote et émiratie, identifier de manière certaine les UBO finaux des structures offshore. Ce calibrage initial évite de promettre l’impossible.

## Points clés à retenir

- Six familles de résultats : réseaux, flux, UBO, patrimoine, typologies, recommandations.
- Un livrable utile est pertinent, calibré, sourcé, actionnable, lisible.
- Le FININT répond à un mandat ; il ne produit pas de la connaissance hors mandat.
- Le vocabulaire des conclusions doit être prudent et calibré.

-----
