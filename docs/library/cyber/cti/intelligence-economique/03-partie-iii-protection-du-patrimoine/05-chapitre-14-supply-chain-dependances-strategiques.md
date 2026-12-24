---
title: Chapitre 14 — Supply chain, dépendances stratégiques et souveraineté
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique.md
note: Intelligence économique
up:
- - Intelligence économique
  - ../index.md
- - Partie III — Protection du patrimoine
  - index.md
---

## 14.1 La chaîne d'approvisionnement comme surface d'attaque

Un fournisseur peut être trois choses à la fois :

- un **vecteur de captation** : il voit vos plans, vos volumes, vos données ;
- une **dépendance** : sa perte arrête la production ;
- une **vulnérabilité juridique** : clause déséquilibrée, droit étranger applicable, données accessibles à une autorité étrangère.

![Six petits tas de poudre colorée, noire, beige, blanche ou jaune](../../../../assets/intelligence-economique-oxydes-terres-rares.webp)

*Des oxydes de terres rares, tels qu’ils sont livrés à l’industrie. Quelques kilos peuvent arrêter une chaîne de production. Image : Peggy Greb, ministère américain de l’Agriculture, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rareearthoxides.jpg), domaine public.*


## 14.2 Cartographier les dépendances

| Dimension | Question à poser | Exemple |
|---|---|---|
| **Matières** | Un seul pays fournit-il plus de la moitié ? | Terres rares, fibre de carbone, précurseurs |
| **Technologies** | Qui peut nous couper une licence, une mise à jour ? | Logiciel de calcul, composant soumis à l'ITAR |
| **Données** | Sous quel droit est l'hébergeur ? | Messagerie, stockage de la R&D |
| **Compétences** | Combien de personnes savent faire ? | Un seul régleur d'autoclave |
| **Financement** | Qui détient notre dette ? | Fonds de crédit, banque unique |
| **Clients** | Quelle part du chiffre d'affaires avec le premier ? | Donneur d'ordre unique |

Pour chaque ligne, quatre notes : criticité, **substituabilité** (en mois), risque pays, risque juridique. Le deuxième critère est le plus parlant : un composant à 3 euros qu'il faut 14 mois pour remplacer est plus critique qu'une machine à un million qu'on loue demain.

- **Descendre au rang 2 et 3.** Deux fournisseurs qui achètent au même troisième, c'est un seul fournisseur.
- **L'Europe fixe ses propres repères.** La Commission parle de dépendance à haut risque notamment quand un même pays tiers contrôle **60 %** ou plus de l'approvisionnement de l'UE. Elle réfléchit à encourager le recours à au moins deux fournisseurs dans les secteurs les plus exposés.[^ie-dep]

## 14.3 Cloud et souveraineté des données

- **Le problème** : une donnée hébergée chez un prestataire soumis au droit américain peut être demandée au titre du Cloud Act, ou collectée au titre de FISA 702, même stockée en France (2.3).
- **Le transfert vers les États-Unis** reste permis par le *Data Privacy Framework*, successeur du dispositif annulé par l'arrêt Schrems II. Le Tribunal de l'UE l'a validé en septembre 2025 ; un pourvoi est en cours.
- **Les parades, de la plus forte à la plus faible** :
    1. ne pas mettre la donnée C3 dans le cloud ;
    2. un hébergement qualifié **SecNumCloud** : l'ANSSI y exige aussi une protection contre les lois extra-européennes ;
    3. un chiffrement dont **vous seul** détenez les clés ;
    4. des clauses contractuelles, utiles mais sans effet sur un juge étranger.
- **Attention** : « centre de données en France » et « cloud souverain » ne sont pas synonymes. Demander qui contrôle la société, pas où sont les serveurs.

## 14.4 Réduire une dépendance

- **Diversifier** : qualifier une deuxième source **avant** la crise.
- **Stocker** : un stock stratégique calé sur le délai de substitution.
- **Internaliser** l'étape qui porte l'avantage.
- **Contractualiser** : réversibilité, dépôt du code source, préavis en cas de changement de contrôle du fournisseur.
- **Surveiller le capital** de ses fournisseurs critiques. Leur rachat est un signal IE.

## 14.5 Le rôle de l'État : contrôler les investissements

En France, l'investisseur étranger doit demander l'**autorisation préalable** du ministre de l'Économie si trois conditions sont réunies (articles L.151-3 et R.151-1 à R.151-3 du Code monétaire et financier) :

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


- **Qui instruit** : la **DG Trésor**, avec les ministères concernés. Pas le SISSE, qui donne l'alerte et un avis.
- **Délais** : 30 jours ouvrés, puis 45 si l'examen continue.
- **Sanction** : opération nulle ; amende pouvant atteindre le double de l'investissement, 10 % du chiffre d'affaires ou 5 M€ pour une société.
- **Dans les faits, on autorise sous conditions** : maintien du site, de la R&D, des contrats de défense, parfois une action spécifique de l'État. En 2025, 418 dossiers déposés, 167 opérations soumises à autorisation, dont 82 assorties de conditions. **Sept refus** seulement entre 2022 et 2025.[^ie-ief]

![Histogramme : 275 dossiers en 2020, 328, 325, 309, 392, puis 418 en 2025](../../../../assets/intelligence-economique-ief-dossiers.webp)

*Les dépôts ont augmenté de moitié en cinq ans, sous l’effet d’un champ élargi et d’entreprises plus prudentes. Graphique du cours, d’après les [rapports annuels de la DG Trésor](https://www.tresor.economie.gouv.fr/Articles/2026/07/28/publication-du-rapport-annuel-sur-le-controle-ief-en-2025).*

**Quatre dossiers à connaître**

| Dossier | Issue |
|---|---|
| **Photonis** / Teledyne (2020) | Refus : optronique militaire |
| **Carrefour** / Couche-Tard (2021) | Opposition publique du ministre, l'offre est retirée |
| **Segault** / Flowserve (2023) | Refus : robinetterie nucléaire |
| **LMB Aerospace** / Loar (2025) | Autorisé avec une action spécifique, malgré l'avis défavorable de la DGA |

**Les angles morts**

- **Une participation de 15 ou 20 % dans une société non cotée ne déclenche rien**, sauf si un pacte donne le contrôle de fait.
- La **dette** : des créanciers peuvent prendre le pouvoir sans qu'aucun ne franchisse un seuil.
- Une fois l'autorisation donnée, tout dépend du **suivi** : 100 à 120 contrôles par an du respect des conditions.[^ie-alertes14]

Les autres pays filtrent aussi : **CFIUS** aux États-Unis, loi de 2021 au Royaume-Uni, règlement européen obligatoire en 2028 (2.5).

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

---
