---
title: 'Chapitre 67 — Cadre français : TRACFIN, ACPR, AMF, PNF, AGRASC'
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie X — Cas historiques, coopération et professionnalisation
  - index.md
---

## Objectif

Connaître l’**architecture institutionnelle française** en matière de LCB-FT et de criminalité économique, pour savoir qui fait quoi et avec qui interagir.

## Acteurs centraux

**TRACFIN** (Traitement du Renseignement et Action contre les Circuits Financiers clandestins) : la **CRF française**. Service à compétence nationale du ministère de l’Économie. Reçoit les DS des assujettis, produit du renseignement, transmet au parquet et aux services. Membre fondateur d’Egmont. ~250 agents.

**ACPR** (Autorité de Contrôle Prudentiel et de Résolution) : autorité de supervision des banques, assurances, EME, PSP en France. Adossée à la Banque de France. Pouvoir de sanction, contrôle des dispositifs LCB-FT.

**AMF** (Autorité des Marchés Financiers) : autorité de supervision des marchés financiers et — historiquement — des **PSAN** (Prestataires de Services sur Actifs Numériques, régime issu de la loi PACTE de 2019). Pouvoir de sanction. **Évolution majeure** : le règlement européen **MiCA** est entré en application le **30 décembre 2024** pour les nouveaux acteurs (désormais appelés **CASP** — Crypto-Asset Service Providers). Pour les acteurs déjà enregistrés ou agréés PSAN, une **période transitoire** a couru jusqu’au **1er juillet 2026**. Depuis, l’agrément CASP est obligatoire : MiCA remplace le régime PSAN national pour la supervision européenne harmonisée des crypto-actifs.

**Direction Générale du Trésor (DG Trésor)** — service du ministère de l’Économie. Au sein de la DG Trésor, le **pôle sanctions financières internationales** publie et tient à jour le **registre national des gels** et coordonne la mise en œuvre des sanctions financières internationales en France. À distinguer de la **Banque de France** (banque centrale, distincte) et de l’**ACPR** (qui est adossée à la Banque de France mais qui supervise les acteurs financiers, pas les sanctions).

**PNF** (Parquet National Financier) : parquet spécialisé, créé en 2013. Compétence nationale pour les délits financiers complexes : grande corruption, fraude fiscale grave et complexe, manquements aux obligations de transparence des marchés.

**PNACO** (Parquet National Anti-Criminalité Organisée) : créé par la loi du 13 juin 2025, il est entré en fonction le 5 janvier 2026. Il a repris les affaires de criminalité organisée les plus complexes que suivait jusque-là la JUNALCO, une division du parquet de Paris. Le blanchiment figure parmi ses premiers motifs de saisine.[^pnaco] La grande cybercriminalité continue de relever de la section spécialisée du parquet de Paris.

**JIRS** (Juridiction Interrégionale Spécialisée) : 8 JIRS en France, traitent la criminalité économique et financière complexe au niveau interrégional.

**OCLCIFF** (Office Central de Lutte contre la Corruption et les Infractions Financières et Fiscales) : office de police judiciaire spécialisé, sous la direction de la PJ.

**ONAF** (Office National Anti-Fraude) : il a remplacé le SEJF le 1er mai 2024. Placé sous la double tutelle des douanes et des finances publiques, dirigé par un magistrat, il réunit plus de 300 enquêteurs et sert de chef de file pour la fraude fiscale complexe, la fraude douanière et les atteintes aux finances publiques.[^onaf]

**AGRASC** : déjà détaillée (chapitre 66).

**DGFiP — DNEF** (Direction Nationale des Enquêtes Fiscales) : enquêtes fiscales lourdes.

**DGDDI** (Direction Générale des Douanes et Droits Indirects) : enquêtes douanières, contrôles transfrontaliers.

**Tribunal Judiciaire de Paris — pôle financier** : juridiction de jugement des affaires complexes.

## Coordination

- **Article 40 CPP** : tout agent public ayant connaissance d’un crime ou d’un délit doit informer le procureur. Vecteur d’entrée dans le judiciaire.
- **DS TRACFIN** : du périmètre des assujettis vers la CRF.
- **COLB** (Conseil d’orientation de la lutte contre le blanchiment de capitaux et le financement du terrorisme) : coordination entre ministères, autorités de contrôle et services d’enquête.
- **Réunions inter-services** : coordination opérationnelle.

## Méthode — interactions selon profil

- **Cabinet conseil** : alerte client, accompagne déclaration de soupçon (via assujetti), conseille rupture commerciale.
- **Banque assujettie** : DS TRACFIN, KYC, monitoring, droit d’opposition.
- **CRF (TRACFIN)** : produit renseignement, transmet articles 40 CPP au parquet, dissémine internationalement.
- **Magistrat** : ouvre enquête / instruction, confie l’enquête à la police judiciaire (OCLCIFF, ONAF), saisit AGRASC, dialogue avec EPPO si applicable.
- **Police judiciaire** : enquête, réquisitions, auditions, perquisitions.

## Le parcours d’une information

Une notaire remarque qu’un acheteur paie un appartement avec l’argent de trois sociétés inconnues. Elle demande des explications, qui ne la convainquent pas. Elle envoie une déclaration à **TRACFIN**. Le service rapproche son signalement de deux autres, consulte des fichiers auxquels il a accès et rédige une note. Selon les faits, celle-ci part vers l’administration fiscale ou vers un procureur : le **PNF** pour une grande affaire financière, le **PNACO** pour une organisation criminelle de très haut niveau, une **JIRS** ou un parquet local pour d’autres dossiers.

Le magistrat confie ensuite l’enquête à un service, par exemple l’**ONAF** ou l’**OCLCIFF**. L’appartement peut être saisi et géré avec l’aide de l’**AGRASC**. De son côté, l’autorité de contrôle vérifie que les professionnels ont respecté leurs obligations. Pour une banque, il s’agit de l’**ACPR** ; chaque profession possède la sienne.

La notaire n’apprendra peut-être jamais la suite. Cette discrétion frustre, mais elle protège l’enquête et la personne déclarée. TRACFIN peut faire un retour général sur la qualité d’une déclaration. Il ne peut pas raconter le dossier.

Certaines saisines demandent un arbitrage : une même affaire mêle fraude fiscale, trafic et corruption. Les procureurs se coordonnent alors. L’analyste n’a pas à deviner le tribunal compétent avec certitude. Il doit décrire clairement les faits qui permettent à d’autres de choisir.

## Points clés à retenir

- TRACFIN = CRF française, point d’entrée renseignement.
- PNF = parquet financier spécialisé.
- ACPR + AMF = supervision financière.
- AGRASC = gestion des avoirs saisis.
- OCLCIFF + ONAF = police judiciaire spécialisée ; PNACO = criminalité organisée du plus haut niveau.

-----

[^pnaco]: Gouvernement, [le parquet national anti-criminalité organisée entre en fonction](https://www.info.gouv.fr/actualite/lutte-contre-le-narcotrafic-le-parquet-national-anti-criminalite-organisee-entre-en-fonction) ; Actu-Juridique, [entretien avec la procureure](https://www.actu-juridique.fr/penal/parquet-national-anticriminalite-organisee-on-nest-pas-un-fbi-a-la-francaise-mais-un-parquet-qui-joue-collectif/).
[^onaf]: Douane française, [Office national anti-fraude](https://www.douane.gouv.fr/office-national-anti-fraude-onaf).
