---
title: Chapitre 47 — Supply chain, dépendances stratégiques et souveraineté
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome III, Protéger et conquérir.md
note: Intelligence économique — Tome III, Protéger et conquérir
up:
- - Intelligence économique — Tome III, Protéger et conquérir
  - ../index.md
- - 'Partie VII — Protéger : garder ce qui a de la valeur'
  - index.md
---

Une entreprise peut protéger ses murs et rester à la merci de ce qui y entre chaque matin : une matière, une licence, un crédit, un hébergeur. La dépendance n'est pas une faute, elle est la contrepartie de la spécialisation. Le danger vient de celles qu'on n'a pas vues.

## 47.1 La chaîne d'approvisionnement comme surface d'attaque

Un fournisseur peut être trois choses à la fois. Il est un **vecteur de captation**, parce qu'il voit vos plans, vos volumes et vos données. Il est une **dépendance**, si sa perte arrête la production. Il est une **vulnérabilité juridique**, quand le contrat contient une clause déséquilibrée, relève d'un droit étranger ou rend des données accessibles à une autorité étrangère.

Ces trois risques relèvent en général de trois services différents : la sécurité, les achats et le juridique. L'IE a pour rôle de les regarder ensemble.

![Six petits tas de poudre colorée, noire, beige, blanche ou jaune](../../../../assets/intelligence-economique-tome-iii-proteger-et-conquerir-oxydes-terres-rares.webp)

*Des oxydes de terres rares, tels qu’ils sont livrés à l’industrie. Quelques kilos peuvent arrêter une chaîne de production. Image : Peggy Greb, ministère américain de l’Agriculture, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rareearthoxides.jpg), domaine public.*

## 47.2 Cartographier les dépendances

La cartographie des dépendances couvre six dimensions. Les matières premières viennent les premières à l'esprit. Les compétences et le financement sont les plus souvent oubliés.

| Dimension | Question à poser | Exemple |
|---|---|---|
| **Matières** | Un seul pays fournit-il plus de la moitié ? | Terres rares, fibre de carbone, précurseurs |
| **Technologies** | Qui peut nous couper une licence, une mise à jour ? | Logiciel de calcul, composant soumis à l'ITAR |
| **Données** | Sous quel droit est l'hébergeur ? | Messagerie, stockage de la R&D |
| **Compétences** | Combien de personnes savent faire ? | Un seul régleur d'autoclave |
| **Financement** | Qui détient notre dette ? | Fonds de crédit, banque unique |
| **Clients** | Quelle part du chiffre d'affaires avec le premier ? | Donneur d'ordre unique |

Pour chaque ligne, quatre notes : criticité, **substituabilité** (en mois), risque pays, risque juridique. Le deuxième critère est le plus parlant : un composant à 3 euros qu'il faut 14 mois pour remplacer est plus critique qu'une machine à un million qu'on loue demain.

Il faut ensuite **descendre au rang 2 et 3**. Deux fournisseurs qui achètent au même troisième, c'est un seul fournisseur, et le contrat ne le dit pas. La question se pose franchement aux acheteurs du fournisseur, qui répondent plus souvent qu'on ne le croit.

L'Europe fixe désormais ses propres repères. La Commission parle de dépendance à haut risque notamment quand un même pays tiers contrôle **60 %** ou plus de l'approvisionnement de l'UE. Elle réfléchit à encourager le recours à au moins deux fournisseurs dans les secteurs les plus exposés.[^ie-dep]

## 47.3 Cloud et souveraineté des données

Le **problème** est posé au chapitre 4 : une donnée hébergée chez un prestataire soumis au droit américain peut être demandée au titre du Cloud Act, ou collectée au titre de FISA 702, même stockée en France (Ch.9). Cela concerne les grands fournisseurs du marché, donc la plupart des entreprises.

Le **transfert de données personnelles vers les États-Unis** est une question distincte, souvent mélangée avec la première. Il reste permis par le *Data Privacy Framework*, successeur du dispositif annulé par l'arrêt Schrems II. Le Tribunal de l'UE l'a validé en septembre 2025 ; un pourvoi est en cours. Un transfert conforme au RGPD n'empêche pas une demande au titre du Cloud Act.

**Les parades** existent, de la plus forte à la plus faible :

1. Ne pas mettre la donnée C3 dans le cloud.
2. Choisir un hébergement qualifié **SecNumCloud** : l'ANSSI y exige aussi une protection contre les lois extra-européennes.
3. Chiffrer avec des clés dont **vous seul** disposez. Le prestataire ne peut remettre que ce qu'il sait lire.
4. Ajouter des clauses contractuelles, utiles mais sans effet sur un juge étranger.

**Attention aux mots.** « Centre de données en France » et « cloud souverain » ne sont pas synonymes. Il faut demander qui contrôle la société, pas où sont les serveurs.

## 47.4 Réduire une dépendance

Une dépendance identifiée se réduit de plusieurs façons, à combiner selon son coût.

**Diversifier** consiste à qualifier une deuxième source **avant** la crise. Dans l'aéronautique ou la santé, cette qualification prend des mois, et le jour de la rupture il est trop tard pour commencer. **Stocker** permet justement de gagner ce temps, avec un stock stratégique calé sur le délai de substitution plutôt que sur une habitude comptable. **Internaliser** se justifie pour l'étape qui porte l'avantage concurrentiel, rarement pour les autres.

**Contractualiser** ne supprime pas la dépendance, mais en amortit le choc : clause de réversibilité, dépôt du code source chez un tiers, préavis en cas de changement de contrôle du fournisseur. **Surveiller le capital** de ses fournisseurs critiques complète le tout, car leur rachat est un signal IE à part entière.

## 47.5 Le rôle de l'État : contrôler les investissements

L'État peut bloquer une acquisition contraire aux intérêts stratégiques du pays, mais pas toutes, et pas à la demande. En France, l'investisseur étranger doit demander l'**autorisation préalable** du ministre de l'Économie si trois conditions sont réunies (articles L.151-3 et R.151-1 à R.151-3 du Code monétaire et financier) :

1. **Il est étranger.** Toute la chaîne de contrôle est regardée, pas seulement la société qui signe.
2. **L'opération compte.** Prise de **contrôle**, achat d'une branche d'activité, ou, pour un investisseur hors UE et Espace économique européen, franchissement de **25 % des droits de vote**. Le seuil tombe à **10 % si la société est cotée**.
3. **L'activité est sensible.** Défense, double usage, énergie, eau, santé, sécurité alimentaire, technologies critiques.

```mermaid
flowchart LR
    A{"Investisseur<br/>étranger ?"} -- oui --> B{"Activité<br/>sensible ?"}
    B -- oui --> C{"Contrôle, ou<br/>25 % des votes ?<br/>(10 % si cotée)"}
    C -- oui --> D["Autorisation<br/>préalable<br/>du ministre"]
    C -- non --> E["Pas d'IEF :<br/>pacte, refus,<br/>alerte SISSE"]
```


La demande est instruite par la **DG Trésor**, avec les ministères concernés. Ce n'est pas le SISSE, qui donne l'alerte et un avis. L'examen dure 30 jours ouvrés, puis 45 s'il se poursuit. Passer outre coûte cher : l'opération est nulle, et l'amende peut atteindre le double de l'investissement, 10 % du chiffre d'affaires ou 5 millions d'euros pour une société.

**Dans les faits, on autorise sous conditions** : maintien du site, de la R&D, des contrats de défense, parfois une action spécifique de l'État. En 2025, 418 dossiers ont été déposés et 167 opérations soumises à autorisation, dont 82 assorties de conditions. Il n'y a eu que **sept refus** entre 2022 et 2025.[^ie-ief]

![Histogramme : 275 dossiers en 2020, 328, 325, 309, 392, puis 418 en 2025](../../../../assets/intelligence-economique-tome-iii-proteger-et-conquerir-ief-dossiers.webp)

*Les dépôts ont augmenté de moitié en cinq ans, sous l’effet d’un champ élargi et d’entreprises plus prudentes. Graphique du cours, d’après les rapports annuels de la direction générale du Trésor.*

**Quatre dossiers** donnent une idée de la pratique :

| Dossier | Issue |
|---|---|
| **Photonis** / Teledyne (2020) | Refus : optronique militaire |
| **Carrefour** / Couche-Tard (2021) | Opposition publique du ministre, l'offre est retirée |
| **Segault** / Flowserve (2023) | Refus : robinetterie nucléaire |
| **LMB Aerospace** / Loar (2025) | Autorisé avec une action spécifique, malgré l'avis défavorable de la DGA |

**Le dispositif a trois angles morts.** Le premier concerne directement NovaTech : une participation de 15 ou 20 % dans une société non cotée ne déclenche **rien**, sauf si un pacte donne le contrôle de fait. Le deuxième est la **dette**, car des créanciers peuvent prendre le pouvoir sans qu'aucun ne franchisse un seuil. Le troisième vient après l'autorisation : tout dépend alors du **suivi**, et l'administration mène 100 à 120 contrôles par an du respect des conditions.[^ie-alertes14]

Les autres pays filtrent aussi : **CFIUS** aux États-Unis, loi de 2021 au Royaume-Uni, règlement européen obligatoire en 2028 (Ch.11). Une entreprise française qui rachète à l'étranger passe donc par les mêmes guichets, dans l'autre sens.

> **📋 SENTINELLE — Épisode 9**
>
> Meridian demande 15 à 20 % de NovaTech, non cotée. **L'autorisation IEF n'est pas requise à ce niveau.** Camille prévient le CEO : on ne peut pas compter sur l'État pour dire non à notre place.
>
> Ce qui reste :
>
> - **Refuser.** Une société non cotée choisit ses actionnaires ; la clause d'agrément des statuts le permet.
> - **Exiger** la liste des bénéficiaires effectifs. Un fonds honnête la donne.
> - **Prévenir le SISSE**, qui peut alerter les autres cibles et suivre le fonds.
> - **Trouver un autre investisseur** : Bpifrance, un industriel client.
> - **Verrouiller** : si le fonds revenait par les petits actionnaires, droit de préemption et pacte.

[^ie-dep]: Commission européenne, [communication JOIN(2025) 977](https://data.consilium.europa.eu/doc/document/ST-16389-2025-INIT/fr/pdf), 3 décembre 2025, section 3.1.
[^ie-ief]: Assemblée nationale, [rapport n° 3389 sur le contrôle des investissements étrangers](https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3389.raw), 21 octobre 2026.
[^ie-alertes14]: SISSE, [Présentation de la doctrine de sécurité économique](https://www.entreprises.gouv.fr/files/files/Publications/2026/autres-publications/202609-doctrine-securite-economique.pdf), septembre 2026.
