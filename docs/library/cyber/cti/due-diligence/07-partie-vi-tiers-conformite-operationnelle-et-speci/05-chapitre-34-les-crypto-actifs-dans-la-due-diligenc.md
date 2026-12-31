---
title: Chapitre 34 — Les crypto-actifs dans la due diligence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie VI — Tiers, conformité opérationnelle et spécialisations
  - index.md
---

**Objectifs.** Comprendre les notions de base (blockchain, adresses, portefeuilles, stablecoins, mixeurs, ponts) ; connaître le cadre européen (MiCA, règle de voyage, AMLR, échange d'informations fiscales) et sa situation à l'automne 2026 ; évaluer un prestataire de services sur crypto-actifs ; évaluer une contrepartie qui propose de payer en crypto-actifs ; comprendre les principes et les limites de l'analyse de la blockchain ; reconnaître les signaux d'alerte.

**Prérequis.** Chapitres 3, 4, 21, 30.

> ➜ **Pour aller plus loin.** Le cours spécialisé en crypto-actifs approfondit l'analyse de la blockchain, les techniques de traçage et les outils d'investigation.

> 📌 **Cas, livrable, erreur, limite.** *Cas* : un client qui propose de payer 1,2 M€ en stablecoins. *Livrable* : une note d'évaluation d'un paiement en crypto-actifs et une politique d'acceptation. *Erreur fréquente* : croire que les transactions en crypto-actifs sont anonymes et intraçables, ou au contraire que leur traçabilité permet de tout savoir. *Limite* : l'attribution d'une adresse à une personne repose sur des déductions probabilistes de fournisseurs privés.

## 34.1 Les notions de base

| Notion | Définition simple | Ce qui compte en due diligence |
|---|---|---|
| **Blockchain** | Registre public, partagé, dans lequel les transactions sont inscrites de façon quasi irréversible | Les transactions sont **publiques** et **traçables** ; l'identité des détenteurs ne l'est pas directement |
| **Adresse** | Identifiant d'un compte sur une blockchain | Une personne peut en avoir des milliers ; une adresse n'est pas une identité |
| **Portefeuille dépositaire** (*custodial*) | Les crypto-actifs sont détenus par un prestataire (plateforme d'échange) pour le compte du client | Le prestataire connaît son client (obligations KYC) |
| **Portefeuille auto-hébergé** (*self-hosted*, non dépositaire) | La personne détient elle-même les clés | Aucun intermédiaire ne connaît l'identité du détenteur |
| **Stablecoin** | Crypto-actif dont la valeur est adossée à une monnaie (dollar, euro) | Certains émetteurs peuvent geler des avoirs ; tous ne sont pas autorisés au regard de MiCA |
| **Mixeur** | Service qui mélange les fonds de nombreux utilisateurs pour rompre la traçabilité | Signal d'alerte majeur ; certains sont sanctionnés |
| **Pont** (*bridge*) | Service permettant de transférer des actifs d'une blockchain à une autre | Peut être utilisé pour brouiller les pistes |

## 34.2 Le cadre européen à l'automne 2026

| Texte | Contenu | Situation |
|---|---|---|
| **MiCA** — règlement (UE) 2023/1114 | Agrément des prestataires de services sur crypto-actifs (PSCA, ou CASP), règles applicables aux émetteurs de stablecoins | Pleinement applicable depuis le 30 décembre 2024 ; la période transitoire des anciens prestataires nationaux s'est achevée le 1er juillet 2026 |
| **Règle de voyage** — règlement (UE) 2023/1113 | Les prestataires doivent transmettre l'identité du donneur d'ordre et du bénéficiaire avec chaque transfert ; obligations spécifiques pour les transferts avec des portefeuilles auto-hébergés | Applicable depuis le 30 décembre 2024 |
| **AMLR** | Les prestataires de services sur crypto-actifs sont assujettis aux règles uniformes de vigilance | À partir du 10 juillet 2027 (chapitre 3) |
| **DAC8** | Échange automatique d'informations fiscales sur les transactions en crypto-actifs | Depuis le 1er janvier 2026 |
| **Sanctions** | Interdictions visant les prestataires russes et désignations de prestataires de pays tiers | 20e et 21e paquets (chapitre 33) |

> 🗓 **Vérifié le 08/10/2026** — Au lendemain de la fin de la période transitoire, l'AMF recensait 31 prestataires de services sur crypto-actifs autorisés en France et 283 dans l'Union, la France étant le deuxième pays de localisation. Depuis le 1er juillet 2026, seuls les prestataires agréés au titre de MiCA (en France ou dans un autre État membre, avec passeport) peuvent fournir ces services en France ; les autres ont dû mettre en œuvre des plans de cessation ordonnée d'activité.

## 34.3 Évaluer un prestataire de services sur crypto-actifs

| Point | Vérification |
|---|---|
| **Agrément** | Inscription au registre des prestataires agréés tenu au niveau européen (ESMA) et, en France, sur la liste de l'AMF ; services couverts par l'agrément ; passeport pour la France si l'agrément vient d'un autre État |
| **Propriété et dirigeants** | Bénéficiaires effectifs, filtrage, antécédents (chapitres 20 à 22) |
| **Dispositif anti-blanchiment** | KYC des clients, règle de voyage, surveillance des transactions, outils d'analyse de la blockchain, déclarations de soupçon |
| **Sanctions** | Exposition à des pays ou entités sanctionnés ; contrôle des adresses |
| **Garde des actifs** | Ségrégation des actifs des clients, sécurité, assurance ; les « preuves de réserves » publiées par certaines plateformes ne prouvent pas l'absence de dettes cachées |
| **Historique** | Incidents de sécurité, piratages, sanctions des autorités, litiges |

## 34.4 Évaluer une contrepartie qui paie en crypto-actifs

**La première question** est de savoir **pourquoi** le client veut payer en crypto-actifs. Les raisons légitimes existent (trésorerie détenue en stablecoins, paiements internationaux rapides), mais elles doivent être expliquées et cohérentes avec son profil.

**Les vérifications :**

1. **KYB complet** du client (chapitre 30), comme pour tout paiement.
2. **Origine des fonds** : d'où viennent les crypto-actifs ? Depuis quel prestataire ou portefeuille ?
3. **Mode de paiement** : un paiement depuis un portefeuille détenu chez un **prestataire agréé** dans l'Union, soumis à la règle de voyage, est beaucoup moins risqué qu'un paiement depuis un **portefeuille auto-hébergé** dont l'historique est inconnu.
4. **Analyse de l'adresse** d'origine par un outil d'analyse de la blockchain (34.5) : exposition directe ou indirecte à des entités sanctionnées, des mixeurs, des marchés illicites, des fonds volés.
5. **Nature du stablecoin** : émetteur, conformité à MiCA, capacité de gel.
6. **Réception** : le paiement est-il reçu par un prestataire agréé qui en assure la conversion et la conformité, ou directement par l'entreprise ?
7. **Comptabilité, fiscalité, relation bancaire** : la banque de l'entreprise accepte-t-elle les fonds issus de la conversion ?

## 34.5 Principes et limites de l'analyse de la blockchain

**Les principes.** Parce que les transactions sont publiques, il est possible de **suivre les fonds** d'adresse en adresse. Les outils d'analyse (gratuits, comme les explorateurs de blockchain, ou commerciaux, proposés par des sociétés spécialisées) ajoutent deux éléments : le **regroupement** d'adresses supposées appartenir à une même entité, et l'**attribution** de ces groupes à des entités connues (plateformes d'échange, mixeurs, entités sanctionnées, marchés illicites). Ils produisent des **scores de risque** et des mesures d'**exposition** (part des fonds provenant directement ou indirectement d'entités à risque).

**Les limites :**

- l'**attribution** repose sur des heuristiques et des renseignements privés : elle peut être fausse, et deux outils peuvent donner des résultats différents ;
- l'**exposition indirecte** (à plusieurs intermédiaires de distance) est difficile à interpréter : presque toute adresse active a une exposition lointaine à quelque chose ;
- les techniques d'**obscurcissement** (mixeurs, ponts entre blockchains, crypto-actifs à confidentialité renforcée) limitent le traçage ;
- un **score** est un signal, pas une conclusion (chapitre 37).

## 34.6 Les signaux d'alerte

- Insistance pour payer en crypto-actifs sans raison cohérente avec le profil du client.
- Paiement depuis un portefeuille auto-hébergé récent, sans historique.
- Exposition **directe** ou proche à des mixeurs, à des entités sanctionnées, à des marchés illicites.
- Utilisation de ponts ou de conversions multiples juste avant le paiement.
- Refus d'indiquer l'origine des fonds ou d'utiliser un prestataire agréé.
- Montants fractionnés juste sous des seuils.
- Proposition de payer plus cher en crypto-actifs qu'en monnaie classique.

## Le fil rouge

> 🧵 **Fil rouge — mercredi 10 mars 2027.** Un intégrateur industriel basé à Casablanca, client de la filiale marocaine de Vercors, propose de régler une commande de 1,2 M€ en **stablecoins adossés au dollar**, depuis un portefeuille auto-hébergé, « pour éviter les délais des virements internationaux ».
>
> Léa obtient l'adresse et la fait analyser par le prestataire d'analyse de la blockchain avec lequel travaille Altaris. Le rapport indique que l'adresse a été créée trois semaines plus tôt, qu'elle a été alimentée par cinq transferts successifs depuis d'autres portefeuilles auto-hébergés, et qu'environ 22 % des fonds présentent une exposition indirecte, à deux intermédiaires de distance, à un mixeur et à une plateforme d'échange visée par des sanctions.
>
> Léa note : « ✔ Portefeuille récent, alimenté par des transferts successifs (données de la blockchain). ◐ Exposition indirecte significative à des entités à haut risque (attribution du prestataire, non vérifiable indépendamment). Aucune raison économique convaincante au paiement en crypto-actifs. » Hélène Marchetti décide : paiement refusé en crypto-actifs ; seul un virement bancaire depuis le compte du client est accepté. Vercors adopte une politique écrite : pas de paiement en crypto-actifs, sauf exception validée par la conformité, et uniquement via un prestataire agréé dans l'Union. Le client finit par payer par virement, avec deux semaines de retard.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Croire les crypto-actifs anonymes et intraçables | Les transactions sont publiques et traçables ; c'est l'identité qui est masquée |
| Croire que l'analyse de la blockchain permet de tout savoir | L'attribution est probabiliste et peut se tromper |
| Traiter un score de risque comme une conclusion | L'utiliser comme un signal, avec d'autres éléments |
| Accepter un paiement depuis un portefeuille auto-hébergé sans analyse | Exiger un prestataire agréé ou une analyse approfondie |
| Supposer que tout stablecoin est autorisé dans l'Union | Vérifier son statut au regard de MiCA |
| Travailler avec un prestataire sans vérifier son agrément | Consulter les registres européens et de l'AMF |

## Bonnes pratiques

- ✅ **P0** — Adopter une politique écrite sur l'acceptation des paiements en crypto-actifs.
- ✅ **P0** — Vérifier l'agrément MiCA de tout prestataire de services sur crypto-actifs.
- ✅ **P1** — Exiger, pour tout paiement accepté, un prestataire agréé soumis à la règle de voyage et une analyse de l'adresse d'origine.
- ✅ **P1** — Croiser les résultats de l'analyse de la blockchain avec le KYB et l'origine des fonds.
- ✅ **P2** — Former les équipes financières aux signaux d'alerte propres aux crypto-actifs.

## Limites

L'analyse de la blockchain dépend de fournisseurs privés dont les méthodes d'attribution ne sont pas entièrement transparentes. Ses résultats doivent être présentés comme des **hypothèses étayées**, jamais comme des faits établis sur l'identité ou les intentions d'une personne.

## Exercice guidé

> 📝 **Exercice.** Une startup cliente propose de payer 80 000 € en stablecoins depuis un compte qu'elle détient chez un prestataire agréé MiCA en Irlande. Son activité est la vente de services numériques à des clients internationaux, et elle reçoit une partie de ses revenus en stablecoins. Quelle analyse ?

**Corrigé.**

- **Cohérence** : la raison est plausible (revenus en stablecoins) et cohérente avec le profil.
- **Mode de paiement** : prestataire agréé dans l'Union, soumis à la règle de voyage et au KYC : risque nettement plus faible qu'un portefeuille auto-hébergé.
- **Vérifications** : agrément du prestataire dans le registre européen ; KYB du client ; statut du stablecoin au regard de MiCA ; analyse de l'adresse d'origine ; capacité de l'entreprise à recevoir et convertir via son propre prestataire agréé ; accord de sa banque.
- **Décision** : acceptable sous ces conditions, conformément à la politique de l'entreprise.

## Synthèse

- Les transactions en crypto-actifs sont **traçables** ; l'identité des détenteurs ne l'est pas directement.
- **MiCA** est pleinement applicable et la période transitoire s'est achevée le 1er juillet 2026 ; la **règle de voyage**, **DAC8** et bientôt l'**AMLR** encadrent le secteur.
- L'évaluation d'un **prestataire** porte sur son agrément, sa propriété, son dispositif anti-blanchiment et la garde des actifs.
- L'évaluation d'un **paiement** porte sur sa raison, l'origine des fonds, le mode de paiement et l'analyse de l'adresse.
- L'**analyse de la blockchain** est puissante mais probabiliste.

## Auto-évaluation

1. Quelle différence entre un portefeuille dépositaire et un portefeuille auto-hébergé ?
2. Qu'impose la règle de voyage ?
3. Que s'est-il passé le 1er juillet 2026 pour les prestataires de services sur crypto-actifs en France ?
4. Quelles sont les limites de l'attribution d'adresses ?
5. Citez quatre signaux d'alerte propres aux paiements en crypto-actifs.

*Réponses : (1) dans le premier, un prestataire détient les actifs et connaît son client ; dans le second, la personne détient les clés et aucun intermédiaire ne la connaît ; (2) la transmission de l'identité du donneur d'ordre et du bénéficiaire avec chaque transfert ; (3) la fin de la période transitoire : seuls les prestataires agréés MiCA peuvent désormais fournir des services ; (4) elle repose sur des heuristiques et renseignements privés, peut être fausse, diffère selon les outils, et l'exposition indirecte est difficile à interpréter ; (5) insistance sans raison, portefeuille récent auto-hébergé, exposition proche à des mixeurs ou entités sanctionnées, ponts et conversions multiples, refus d'indiquer l'origine, fractionnement, surprime pour payer en crypto.*

---
