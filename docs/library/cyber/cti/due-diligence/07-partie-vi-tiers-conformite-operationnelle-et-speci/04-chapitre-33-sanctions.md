---
title: Chapitre 33 — Sanctions
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie VI — Tiers, conformité opérationnelle et spécialisations
  - index.md
---

contournement, juridictions à risque, zones franches

**Objectifs.** Connaître les principaux schémas de contournement des sanctions ; utiliser les signaux d'alerte publiés par les autorités ; analyser des flux commerciaux à partir des données douanières ; comprendre les risques maritimes ; mettre en œuvre les mesures de prévention ; enquêter sur des entités situées dans des juridictions peu transparentes et des zones franches ; travailler avec des correspondants locaux.

**Prérequis.** Chapitres 4, 8, 19 à 21, 30.

> 📌 **Cas, livrable, erreur, limite.** *Cas* : la conclusion du dossier Caspian Gate. *Livrable* : une analyse de risque de contournement et une recommandation motivée. *Erreur fréquente* : considérer qu'un pays tiers non sanctionné est sans risque. *Limite* : le contournement est conçu pour ne laisser aucune trace dans les listes.

## 33.1 Les schémas de contournement

| Schéma | Mécanisme | Où il se rencontre |
|---|---|---|
| **Réexportation via des pays tiers** | Les biens sont vendus à un client d'un pays non sanctionné, qui les réexpédie vers le pays sanctionné | Pays voisins de la Russie, Asie centrale, Caucase, Turquie, Émirats, Hong Kong |
| **Sociétés écrans récentes** | Création de sociétés sans historique pour acheter des biens sensibles | Zones franches, juridictions à registres opaques |
| **Faux utilisateurs finaux** | Certificats d'utilisateur final signés par des entités qui ne sont pas les destinataires réels | Distributeurs, négociants |
| **Fractionnement et reclassification** | Commandes fractionnées pour rester sous des seuils ; codes douaniers modifiés pour éviter les biens contrôlés | Commerce de composants |
| **Changement de nom ou de structure** | Entités listées qui se réorganisent sous un autre nom ou derrière des prête-noms | Groupes visés par des sanctions |
| **Paiements détournés** | Paiements par des tiers, via des banques de pays tiers, ou en crypto-actifs | Toute relation à risque |
| **Flotte fantôme** | Navires vieillissants, propriété opaque, pavillons changeants, transbordements en mer | Pétrole et produits pétroliers |

## 33.2 Les signaux d'alerte publiés par les autorités

Les autorités européennes, américaines et britanniques publient des **guides et alertes** décrivant les signaux de contournement. Ils sont précieux parce qu'ils reflètent les cas réellement observés. Les plus fréquents :

![Grues et conteneurs sur le port d'Aarhus](../../../../assets/due-diligence-terminal.webp)

*Un terminal à conteneurs. Le destinataire inscrit sur le bordereau n'est pas toujours celui qui utilisera la marchandise. Photo : Guillaume Baviere, [CC BY 2.0](https://commons.wikimedia.org/wiki/File:Aarhus_container_terminal.jpg).*

- client **récemment créé**, sans historique dans le secteur, ou dont l'activité a changé brutalement après 2022 ;
- adresse de domiciliation, absence de site industriel, effectifs incohérents avec les volumes ;
- commandes de **biens prioritaires** (liste CHPL) sans justification de l'usage final ;
- **volumes anormaux** par rapport à la taille du marché local ;
- refus ou réticence à fournir des informations sur l'utilisateur final ;
- **paiement par un tiers**, depuis un pays sans lien avec l'opération, ou anticipé et sans négociation ;
- demandes inhabituelles : emballage neutre, étiquetage modifié, livraison à un transitaire ;
- liens (dirigeants, actionnaires, adresses, noms) avec des entités russes ou listées.

## 33.3 Analyser les flux commerciaux

**Les données douanières** permettent de tester une hypothèse de détournement :

- **Les statistiques miroirs** : comparer les exportations déclarées par un pays vers un autre avec les importations déclarées par ce second pays. Les bases officielles (Eurostat pour les échanges de l'Union, la base Comtrade des Nations unies pour le commerce mondial) sont gratuites. Un écart important, ou une explosion soudaine des importations d'un pays de transit pour un produit sensible, est un signal.
- **Les données de connaissements et de déclarations** compilées par des bases commerciales (chapitre 8) identifient les expéditeurs et destinataires réels, lorsqu'elles sont disponibles pour les pays concernés.

> 💡 **Exemple.** Les exportations de l'Union vers un pays d'Asie centrale d'un code douanier de composants mécaniques sont multipliées par six entre 2021 et 2024, alors que l'industrie locale n'a pas changé de taille ; dans le même temps, les exportations de ce pays vers la Russie pour le même code explosent. Ce schéma ne prouve rien pour une entreprise donnée, mais il justifie une vigilance maximale pour tout client de ce pays commandant ces produits.

## 33.4 Le volet maritime

Les données d'identification automatique des navires (AIS) permettent de suivre leurs positions. **Les signaux** : interruptions de la transmission (« navire éteint ») dans des zones sensibles ; transbordements de navire à navire en mer ; changements fréquents de pavillon, de nom ou de propriétaire ; propriété par des sociétés à navire unique dans des juridictions opaques ; assurance inconnue. Ces analyses concernent surtout les entreprises de négoce, de transport et d'assurance, et les banques qui les financent.

## 33.5 Les mesures de prévention

| Mesure | Contenu |
|---|---|
| **Classification des produits** | Savoir quels biens sont contrôlés ou prioritaires (chapitre 4) |
| **Évaluation renforcée** des clients des pays de transit | Bénéficiaires effectifs, substance, clients finaux, cohérence des volumes |
| **Certificat d'utilisateur final** | Engagement écrit de l'utilisateur final sur l'usage et l'absence de réexportation, vérifié |
| **Clause « no Russia »** et clauses de résiliation | Obligatoires pour certains biens (chapitre 4), recommandées plus largement |
| **Droit d'audit** et contrôles postérieurs | Vérification des destinations réelles |
| **Contrôle des paiements** | Paiements uniquement par le client, depuis son pays |
| **Filtrage continu** | Listes, y compris extensions de restrictions à des pays tiers |
| **Documentation** | Preuve de la diligence exercée, exigée par les règlements les plus récents |

> 🗓 **Vérifié le 31/12/2026** — Le **20e paquet** européen (avril 2026) a utilisé pour la première fois l'outil anti-contournement en étendant certaines restrictions commerciales au Kirghizistan. Le **21e paquet** (juillet 2026) a notamment visé 32 banques russes et onze prestataires de services sur crypto-actifs, et prévu, pour les nouveaux codes douaniers inscrits, l'exécution des contrats antérieurs jusqu'au 25 octobre 2026. Le **22e paquet** a été adopté le 17 décembre 2026 ; il vise notamment des plateformes de paiement et de crypto-actifs. Ces éléments évoluent rapidement et doivent être vérifiés à la date de chaque opération.

## 33.6 Enquêter dans des juridictions peu transparentes et des zones franches

**Les zones franches** offrent des avantages fiscaux et douaniers et une constitution rapide de sociétés. Les Émirats arabes unis en comptent plusieurs dizaines, chacune avec sa propre autorité et son propre registre. Le niveau d'information publique varie fortement : certaines publient l'existence et la licence d'une société, rarement ses actionnaires.

**Les méthodes de recherche :**

1. **Registres de la zone** : licence, activité autorisée, date, parfois dirigeants (chapitre 19).
2. **Sources indirectes** : presse locale et économique, bases commerciales internationales, données douanières, sites des sociétés, réseaux professionnels.
3. **Registres d'autres pays** où la société ou ses dirigeants apparaissent (sociétés liées à Chypre, Hong Kong, en Asie centrale).
4. **Questionnaire et documents** demandés directement à la société : un refus est une information.
5. **Correspondants locaux** : avocats ou enquêteurs agréés selon le droit local, capables de consulter des registres sur place ou de recueillir des informations légalement.

**Travailler avec des correspondants locaux** exige de vérifier leur statut et leurs méthodes (chapitre 6), de leur donner des questions précises, de demander les sources de chaque information, et de traiter leurs retours avec la même cotation que toute autre source.

## Le fil rouge

> 🧵 **Fil rouge — vendredi 5 mars 2027.** Léa présente au comité d'éthique de Vercors la conclusion du dossier **Caspian Gate**.
>
> **Les flux.** Les statistiques miroirs montrent que les importations du Kirghizistan, en provenance des Émirats, de distributeurs hydrauliques relevant de codes figurant sur la liste des biens prioritaires ont été multipliées par six entre 2022 et 2025. Une base commerciale de données douanières fait apparaître une société de Bichkek, **Altyn Hydro**, parmi les exportateurs de ces produits vers la Russie. Le registre kirghiz, consulté par un correspondant local, indique que son directeur est **M. Kairat Seitkali**, également administrateur de Silk Meridian Ltd à Hong Kong, la société qui a payé l'avance à Vercors. *(Les personnes et sociétés de ce récit sont fictives.)*
>
> **Le statut des éléments.** « ✔ Silk Meridian, payeur de l'avance, a pour administrateur le directeur d'une société kirghize exportant des produits prioritaires vers la Russie (registres de Hong Kong et du Kirghizistan ; base douanière). ◐ Caspian Gate s'inscrit probablement dans un circuit de réexportation vers la Russie. ○ Le lien familial entre Aidar et Kairat Seitkali n'est pas établi, mais il n'est plus nécessaire pour conclure. »
>
> **La décision.** Le comité refuse l'entrée en relation. Sur l'avis des avocats de Vercors, l'avance de 180 000 dollars est restituée uniquement sur le compte d'origine, en coordination avec la banque, et Vercors informe la Direction générale du Trésor des éléments recueillis. Le filtrage continu est étendu à Silk Meridian, Altyn Hydro et leurs dirigeants. Karim conclut : « On ne prouvera jamais la violation de sanctions. Ce n'est pas notre rôle. Notre rôle était de montrer que le risque était inacceptable, et de le documenter. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Considérer un pays tiers non sanctionné comme sans risque | Examiner son rôle possible de pays de transit |
| Se limiter au filtrage des listes | Analyser la cohérence (produits, volumes, payeurs, structures) |
| Accepter un certificat d'utilisateur final sans vérification | Vérifier l'existence et l'activité de l'utilisateur final |
| Ignorer les statistiques douanières publiques | Les utiliser pour tester les hypothèses de détournement |
| Rembourser un paiement suspect sur un autre compte | Restituer uniquement sur le compte d'origine, avec la banque et les avocats |
| Confier une recherche à un correspondant sans contrôle | Vérifier son statut, ses méthodes et ses sources |

## Bonnes pratiques

- ✅ **P0** — Classer les produits et identifier ceux qui figurent sur la liste des biens prioritaires.
- ✅ **P0** — Appliquer une évaluation renforcée à tout client d'un pays de transit commandant des biens sensibles.
- ✅ **P0** — Exiger des paiements par le client lui-même, depuis son pays.
- ✅ **P1** — Utiliser les statistiques miroirs et les données douanières pour tester la cohérence.
- ✅ **P1** — Documenter chaque diligence, comme l'exigent les règlements récents.
- ✅ **P2** — Constituer un réseau de correspondants locaux vérifiés dans les régions sensibles.

## Limites

L'analyste n'a accès ni aux flux bancaires complets, ni aux enquêtes des autorités. Ses conclusions reposent sur des indices convergents. C'est suffisant pour refuser une relation, mais il faut éviter d'affirmer une infraction : le rapport décrit des faits, des statuts et un niveau de risque.

## Exercice guidé

> 📝 **Exercice.** Un client arménien, créé en 2023, commande pour la première fois des roulements industriels pour 250 000 €, à livrer à un transitaire à Erevan, avec paiement anticipé par une société des Émirats. Proposez l'analyse et la décision.

**Corrigé.**

- **Signaux** : société récente ; pays de transit possible vers la Russie ; roulements souvent présents sur la liste des biens prioritaires ; livraison à un transitaire plutôt qu'à l'utilisateur ; paiement anticipé par un tiers d'un autre pays.
- **Vérifications** : classification des produits ; bénéficiaires effectifs et filtrage du client et du payeur ; substance du client ; identité et activité de l'utilisateur final ; statistiques miroirs pour ces produits et ces pays.
- **Décision** : en l'état, refus. Une acceptation ne serait envisageable qu'avec un utilisateur final identifié et vérifié, un paiement par le client depuis son propre compte, un certificat d'utilisateur final, une clause d'interdiction de réexportation et un droit d'audit, ce qui est peu probable dans ce schéma.

## Synthèse

- Le **contournement** passe par des pays tiers, des sociétés récentes, de faux utilisateurs finaux, des paiements détournés et, pour le pétrole, la flotte fantôme.
- Les **guides des autorités** décrivent les signaux réellement observés.
- Les **statistiques miroirs** et les **données douanières** permettent de tester les hypothèses.
- Les **mesures** combinent classification, évaluation renforcée, certificats, clauses, audits, contrôle des paiements et documentation.
- Les **zones franches** et juridictions opaques exigent des méthodes indirectes et des **correspondants locaux** contrôlés.

## Auto-évaluation

1. Qu'est-ce qu'une statistique miroir ?
2. Citez six signaux de contournement de sanctions.
3. Qu'a introduit le 20e paquet européen en matière de contournement ?
4. Quelles méthodes utiliser pour enquêter sur une société de zone franche ?
5. Pourquoi l'analyste doit-il éviter d'affirmer une violation de sanctions ?

*Réponses : (1) la comparaison entre les exportations déclarées par un pays et les importations déclarées par son partenaire ; (2) société récente, domiciliation sans site, biens prioritaires, volumes anormaux, refus d'information sur l'utilisateur final, paiement par un tiers, demandes d'emballage neutre, liens avec des entités russes ; (3) la première utilisation de l'outil anti-contournement, étendant certaines restrictions commerciales au Kirghizistan ; (4) registre de la zone, sources indirectes, registres d'autres pays, questionnaire, correspondants locaux ; (5) parce qu'il ne dispose que d'indices et que la qualification d'infraction relève des autorités.*

---
