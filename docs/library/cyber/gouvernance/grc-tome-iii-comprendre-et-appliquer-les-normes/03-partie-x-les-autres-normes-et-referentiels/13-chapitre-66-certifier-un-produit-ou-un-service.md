---
title: Chapitre 66 — Certifier un produit ou un service
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Critères communs, CSPN, SecNumCloud

ISO 27001 juge une organisation. Elle ne dit pas si un pare-feu résiste à une attaque. Pour cela, il existe une autre famille : la certification de **produits** et la **qualification** de services. On y fait travailler de vrais attaquants.

## 66.1 Les Critères communs et le schéma européen EUCC

Les **Critères communs** (ISO/IEC 15408) servent à évaluer un produit dans un laboratoire agréé. Tout part d'un document, la **cible de sécurité**, qui dit ce que le produit protège, contre quelles menaces et dans quelles conditions. Le niveau d'assurance, noté de EAL1 à EAL7, mesure la profondeur de l'examen. Il ne mesure pas directement la solidité du produit.

Lire un certificat consiste donc à ouvrir la cible. Un équipement certifié « avec l'administration à distance désactivée » ne l'est plus dans votre réseau, si vous l'activez.

L'Union européenne dispose depuis peu de son propre schéma, **EUCC**, bâti sur ces critères. Il prévoit deux niveaux, *substantiel* et *élevé*. L'ANSSI a émis ses premiers certificats EUCC en 2025[^c66-eucc]. Le schéma remplace les anciens schémas nationaux pour les Critères communs, mais il ne remplace pas la CSPN.

## 66.2 La CSPN, plus courte et plus directe

La **certification de sécurité de premier niveau** est une création française. L'évaluation se fait dans un temps et un budget fixés d'avance, en quelques mois. Le laboratoire vérifie que le produit fait ce qu'il annonce, puis essaie de le contourner. C'est un bon signal pour un acheteur : le produit a déjà survécu à des gens payés pour le casser.

La **qualification** va plus loin. L'ANSSI y ajoute un jugement sur la confiance et l'adéquation aux besoins de l'État. Elle recommande donc le produit, ce qu'une certification ne fait pas. Le chapitre 2 présente l'ensemble de ces visas.

## 66.3 Les prestataires qualifiés

L'ANSSI qualifie aussi des services : audit (**PASSI**), conseil (**PACS**), détection (**PDIS**), réponse aux incidents (**PRIS**), administration et maintenance (**PAMS**), et cloud (**SecNumCloud**). La qualification porte sur une prestation précise, et parfois sur un site. « Prestataire qualifié » ne suffit pas. On demande la décision, sa portée et sa date de fin.

## 66.4 SecNumCloud, technique et juridique

**SecNumCloud** qualifie des offres de cloud. Le référentiel 3.2 comprend des exigences de sécurité classiques et un volet particulier : la protection contre les lois d'États extérieurs à l'Union. Il encadre la localisation, l'exploitation, et la part du capital détenue par des acteurs non européens.

Pour les administrations de l'État et certains organismes, la question n'est plus seulement une bonne pratique. L'article 31 de la loi du 21 mai 2024, dite SREN, impose une protection contre ces accès pour les données d'une sensibilité particulière confiées à un cloud commercial. Un décret du 14 avril 2026 en a fixé les modalités, et un arrêté du 12 août 2026 a approuvé la version 3.2 comme référentiel[^c66-snc]. Une certification européenne équivalente peut être admise.

Deux malentendus reviennent. Un logiciel hébergé sur une offre qualifiée n'hérite pas de la qualification. Et une offre qualifiée ne dispense pas le client de son analyse de risques : elle protège la plateforme, pas vos droits d'accès mal réglés.

## 66.5 Le futur schéma européen pour le cloud

Un schéma européen, **EUCS**, est en préparation depuis des années. Il n'était pas adopté fin 2026. Le désaccord porte sur la souveraineté : faut-il des critères juridiques contre les lois étrangères, comme en France ? En janvier 2026, la Commission a proposé de réviser le *Cybersecurity Act*, qui encadre tous ces schémas[^c66-csa2]. Le texte est en discussion. Un acheteur public prépare donc ses marchés avec les règles actuelles, en prévoyant une clause d'évolution.

## 66.6 Certifié par qui, sur quoi, jusqu'à quand

Ces trois questions suffisent devant n'importe quel logo. Un vendeur sérieux répond par un lien vers la page officielle. Un autre change de sujet, parle de « technologie de niveau militaire », ou présente le certificat de son hébergeur. Notez la réponse. Elle renseigne aussi sur la suite de la relation.

[^c66-eucc]: ANSSI, [Le centre de certification de l'ANSSI émet ses premiers certificats EUCC](https://cyber.gouv.fr/actualites/le-centre-de-certification-de-lanssi-emet-ses-premiers-certificats-eucc), 2025.
[^c66-snc]: Ministère de l'Économie, direction des affaires juridiques, [mise en œuvre de l'article 31 de la loi du 21 mai 2024](https://www.economie.gouv.fr/daj/nouvelle-fiche-technique-sur-la-mise-en-oeuvre-de-larticle-31-de-la-loi-du-21-mai-2024-visant-securiser-et-reguler-lespace-numerique-associee-des), mai 2026 ; Lexis Veille, [la version 3.2 du référentiel SecNumCloud est approuvée](https://www.lexisveille.fr/cloud-de-confiance-la-version-32-du-referentiel-secnumcloud-est-approuvee), août 2026.
[^c66-csa2]: Parlement européen, [Cybersecurity Act 2, procédure 2026/0011(COD)](https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1884092).
