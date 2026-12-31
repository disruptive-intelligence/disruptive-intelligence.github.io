---
title: 'Chapitre 65 — Coopération internationale : Egmont, GAFI, Europol, FIU'
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie X — Cas historiques, coopération et professionnalisation
  - index.md
---

## Objectif

Maîtriser les **principaux canaux de coopération internationale** mobilisables dans une enquête FININT — leurs périmètres, leurs limites, leurs délais.

## Le concept

Aucune enquête FININT multi-juridictionnelle n’aboutit sans coopération. Plusieurs niveaux et canaux coexistent :

**Egmont Group** : réseau mondial des **Cellules de Renseignement Financier (CRF / FIU)**, créé en 1995, dont le secrétariat est installé au Canada. Il compte 186 CRF membres depuis sa plénière de juillet 2026.[^egmont] Coopération CRF-CRF par échange sécurisé via Egmont Secure Web (ESW). Demandes de renseignement, réponses, dissémination. Pas une autorité opérationnelle : un canal d’échange. Délais variables (jours à mois selon membres).

**FIU.NET** : réseau européen des CRF de l’UE et apparentés. Plus rapide et plus structuré qu’Egmont pour les coopérations UE. Longtemps hébergé par Europol, il est géré par la Commission européenne depuis 2021, et sa gestion doit passer à l’AMLA au plus tard le 10 juillet 2027.[^fiunet]

**GAFI / FATF** : organisme intergouvernemental (basé à Paris, OCDE), 40 recommandations sur LCB-FT, listes (noire, grise) des juridictions à risque, méthodologie d’évaluation. Pas un canal de coopération opérationnel, mais cadre normatif.

**Europol** : agence européenne de police, basée à La Haye. ECTC (Centre Européen Contre le Terrorisme), EC3 (Centre Européen de Cybercriminalité), EFECC (Centre Européen Économique et Financier). Coopération entre services nationaux d’enquête (police, gendarmerie).

**Interpol** : organisation mondiale de police, 196 États membres, basée à Lyon. Notices (red notice pour arrestation, blue notice pour information, etc.). Coopération entre forces de police nationales.

**Eurojust** : agence européenne de coopération **judiciaire** (procureurs, magistrats). Particulièrement utile pour l’asset recovery et les saisies transfrontalières.

**Parquet européen (EPPO)** : créé en 2021, compétent pour les infractions portant atteinte aux intérêts financiers de l’UE (fraude TVA, détournement de fonds européens, corruption transnationale). Vingt-cinq États membres y participent, dont la Hongrie, qui vient de le rejoindre. Le Danemark et l’Irlande n’en font pas partie.[^eppo]

**Réseau Camden Asset Recovery Inter-agency (CARIN)** : réseau informel pour l’asset recovery international.

**Conventions** :

- **Convention OCDE Anti-Corruption** (1997).
- **Convention ONU contre la Corruption** (Mérida, 2003).
- **Convention de Strasbourg** sur le blanchiment (1990, révisée Varsovie 2005).
- **Conventions bilatérales d’entraide judiciaire** (MLA — Mutual Legal Assistance).

## Méthode — choix du canal selon le besoin

- **Renseignement entre CRF** : Egmont (mondial), FIU.NET (UE).
- **Coopération policière** : Europol, Interpol.
- **Coopération judiciaire** : Eurojust, EPPO si compétence, MLA bilatéral.
- **Asset recovery** : CARIN, MLA, Eurojust, EPPO selon contexte.
- **Standards et normes** : GAFI (cadre, pas opération).

## Délais réalistes

- FIU.NET : quelques jours à 2 semaines pour réponse standard.
- Egmont : 1 à 8 semaines.
- MLA bilatéral : 3 à 18 mois (parfois plus).
- EPPO : variable, mais procédure intégrée plus rapide.
- Réquisitions judiciaires directes (sans MLA) : impossible dans la grande majorité des cas.

## Mini-walkthrough

Dans CLEARFLOW, Nassim mobilise :

- FIU.NET pour fintechs européennes (réponse 8-11 jours).
- Egmont avec Mokas Chypre (réponse 3 semaines, partielle).
- Egmont avec CRF émiratie (réponse 6 semaines, partielle).
- Egmont avec Liban : pas de réponse exploitable.
- Préparation d’une MLA franco-suisse pour gel et coopération bancaire (délai estimé 3-6 mois).

## Poser une question à laquelle un autre pays peut répondre

Une demande qui commence par « merci de transmettre toutes les informations utiles sur cette personne » a peu de chances d’être traitée rapidement. Le service étranger ignore ce que l’on cherche, la période et l’urgence. Il doit aussi pouvoir justifier son action dans son propre droit. Expliquez donc les faits en dix lignes, identifiez la personne sans ambiguïté, limitez la période et posez trois questions précises.

« Le compte a-t-il été ouvert en ligne ? Qui en est le bénéficiaire effectif ? Où les 90 000 euros reçus le 14 mars ont-ils été envoyés dans les quarante-huit heures ? » Ces questions appellent des réponses utilisables. Indiquez également si la personne risque d’être avertie et quel usage vous souhaitez faire de la réponse. Une information donnée pour le renseignement exige souvent une nouvelle autorisation, ou une demande judiciaire, avant d’être versée à un procès.

Remerciez et rendez compte du résultat. La phrase « votre réponse a permis de relier trois affaires » prend une minute à écrire. Elle explique au correspondant pourquoi son travail comptait et facilitera la prochaine demande. La coopération internationale repose sur des textes, mais aussi beaucoup sur des personnes qui se souviennent les unes des autres.

## Erreurs fréquentes

- **Confondre les canaux** : Interpol n’est pas une autorité judiciaire ; Egmont n’est pas une police.
- **Sous-estimer les délais** : un dossier qui dépend de 5 coopérations parallèles prend des mois.
- **Oublier les coopérations sectorielles** : douanes (OMD), fiscalité (OCDE), sanctions (OFAC liaisons).

## Limites

La qualité et la rapidité de coopération varient énormément. Certaines juridictions sont coopératives (Suisse, UK, Allemagne, Pays-Bas) ; d’autres beaucoup moins (Liban, certains pays en conflit, juridictions opaques).

## Points clés à retenir

- Egmont (CRF mondial), FIU.NET (CRF UE), Europol (police UE), Interpol (police mondiale), Eurojust + EPPO (judiciaire UE).
- Choix du canal selon objectif (renseignement / police / judiciaire / asset recovery).
- Délais réalistes à intégrer dans la planification.

-----

[^egmont]: Groupe Egmont, [déclaration de la plénière de Bakou, juillet 2026](https://egmontgroup.org/news/2026-egmont-plenary-baku-azerbaijan-co-chairs-statement/).
[^fiunet]: Commission européenne, [« Next-Generation » FIU.net](https://finance.ec.europa.eu/news/next-generation-fiunet-2025-02-04_en) ; [directive (UE) 2024/1640, article 73](https://www.springlex.eu/en/packages/aml/aml6-directive/article-73/).
[^eppo]: Parquet européen, [États membres participants](https://www.eppo.europa.eu/en/about/members).
