---
title: Chapitre 103 — Corrigé détaillé de l'exercice final
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XII — Production, transmission et cas pratiques
  - index.md
---

## 103.1 Approche du corrigé

Le présent corrigé n'est **pas une solution unique**. Plusieurs cadrages valides sont possibles. Il propose une trame de référence permettant à l'apprenant de comparer ses choix et d'identifier les axes de progression.

## 103.2 Cadrage attendu — IR proposées

**IR1.** Solène Faure bénéficie-t-elle, directement ou indirectement, économiquement de Lumière Stratégie Sàrl (Luxembourg) ?

**IR2.** Les conventions réglementées entre VenturaTech SAS et Lumière Stratégie sont-elles conformes aux processus statutaires (autorisation conseil d'administration, déclaration commissaire aux comptes) ?

**IR3.** Les communiqués positifs récents sur VenturaTech ont-ils été amplifiés artificiellement sur les réseaux sociaux, et si oui, qui est plausiblement à l'origine ?

**IR4.** M. Pierre Vidal a-t-il, dans la période considérée, conduit des opérations boursières publiquement visibles compatibles avec usage d'informations privilégiées concernant la participation de VenturaTech dans une société cotée ?

**IR5.** Y a-t-il d'autres signaux d'alerte (sanctions, PEP, adverse media, contentieux) sur Solène Faure, M. Vidal, ou VenturaTech qui ressortiraient de l'investigation OSINT ?

## 103.3 Bornes et OPSEC

**Bornes.**

- Sources ouvertes exclusivement.
- Pas d'ingénierie sociale active.
- Pas de surveillance physique.
- Pas d'accès aux comptes privés, jamais, quel que soit l'enjeu.
- Respect RGPD strict.

**OPSEC.**

- VPN de confiance, Tor pour les recherches sensibles.
- Comptes d'investigation matures (LinkedIn, X, Instagram).
- Captures Hunchly systématiques.
- Vault Obsidian local chiffré + knowledge graph local (Neo4j).
- LLMs locaux (Ollama ou LM Studio, modèle récent adapté à la machine) pour tâches sensibles.

## 103.4 Plan de collecte sur 3 semaines

**Semaine 1 — Cadrage et fondations.**

- Jours 1-2 : Cartographie sources, configuration outils, OPSEC.
- Jours 3-5 : Identification fiable de Solène Faure (LinkedIn, presse, Pappers).
- Jours 6-7 : Cartographie corporate VenturaTech (Pappers, BODACC, communiqués).

**Semaine 2 — Approfondissement.**

- Jours 8-9 : Investigation Lumière Stratégie Luxembourg (RCS Luxembourg, OpenCorporates, ICIJ leaks).
- Jours 10-11 : Investigation M. Vidal (identité, parcours, publications).
- Jours 12-13 : SOCMINT et analyse cluster communiqués (IR3).
- Jour 14 : Synthèse intermédiaire, ajustement.

**Semaine 3 — Convergence et production.**

- Jours 15-16 : Cross-référencement, ACH sur 5 IR.
- Jours 17-18 : Rédaction fiches entités.
- Jours 19-20 : Rédaction rapport.
- Jour 21 : Validation interne, hash, livraison.

## 103.5 Outils mobilisés par IR

**IR1 — Bénéfice indirect.**

- Pappers / Infogreffe (VenturaTech structure).
- Luxembourg Business Registers (statuts, dirigeants, associés d'une Sàrl) (Lumière Stratégie).
- ICIJ Offshore Leaks Database.
- RESA : publications officielles luxembourgeoises.
- OpenCorporates cross-juridictions.
- Recherche presse sur Faure / Lumière.

**IR2 — Conventions réglementées.**

- BODACC (modifications statutaires VenturaTech).
- Rapport spécial du commissaire aux comptes : remis aux associés, le client peut le demander.
- Comptes annexes déposés (transactions avec les parties liées).
- Presse spécialisée.

**IR3 — Amplification artificielle.**

- X / LinkedIn analyse réseau.
- Comptes amplificateurs : photos profil (répétitions, artefacts, recherche inversée).
- Stylométrie comparative LLM-generated.
- Analyse temporelle (cadence, synchronisations).
- Recherche infrastructure (sites tiers amplifiant).

**IR4 — Usage information privilégiée par Vidal.**

- Presse boursière sur société cotée mentionnée.
- AMF déclarations dirigeants si Vidal lié.
- Franchissements de seuils déclarés à l'AMF.
- LinkedIn / réseaux : indices sur intérêt boursier de Vidal.

**IR5 — Signaux d'alerte généraux.**

- OpenSanctions.
- WorldCheck si accessible.
- Adverse media multi-langues.
- Légifrance, Doctrine.fr (contentieux).

## 103.6 Repères de cotation

**Cotations fréquentes, à confirmer sur chaque pièce.**

| Fait type | Cotation typique |
|---|---|
| Identification corporate via Pappers | A1 |
| Associés d'une Sàrl luxembourgeoise (registre des sociétés) | A1 |
| Bénéficiaire effectif luxembourgeois (RBE) | non accessible sans intérêt légitime |
| Présence dans ICIJ leak | B2, à vérifier dans le document d'origine |
| Compte X verrouillé / privé | non cotable directement |
| Amplification artificielle détectée par signaux convergents | B2 |
| Communiqué officiel | A1 sur l'existence du communiqué, pas sur son contenu |
| Article presse établie | B2 |
| Stylométrie comparative LLM | B3 |
| Photo jugée générée par IA (artefacts, série homogène) | B2 |

## 103.7 ACH sur IR1 et IR3 (illustration)

**ACH IR1 — Bénéfice indirect Faure / Lumière.**

| Évidence | H1 (béné. dir) | H2 (consultante régulière) | H3 (pas de lien éco) |
|---|---|---|---|
| Faure ou famille citée RCS Lumière | (à vérifier) | — | — |
| Conventions réglementées VenturaTech ↔ Lumière | C | C | I |
| ICIJ Pandora mention | (à vérifier) | — | — |
| Taille des flux vs activité réelle | (à vérifier) | (à vérifier) | (à vérifier) |
| Capital symbolique Lumière | C | C | C |
| Pas d'autres clients connus de Lumière | C | I | C |

**ACH IR3 — Amplification artificielle.**

| Évidence | H1 (campagne coordonnée) | H2 (engagement organique) | H3 (mix légèrement amplifié) |
|---|---|---|---|
| Photos IA dans cluster amplificateur | C | I | C |
| Cadence parfois inhumaine | C | I | C |
| Tournures stylométriques répétées | C | I | C |
| Comptes créés en lot | C | I | C |
| Mentions par influenceurs authentiques | N | C | C |

**Lecture.** Sur IR3, H2 est la plus contredite. H1 et H3 résistent toutes deux, car presque toutes les évidences leur conviennent : elles ne les départagent pas. Pour trancher, il faut mesurer la part du volume due au groupe suspect.

## 103.7 bis Lecture des pièces V01 à V06

??? success "Ce que les pièces permettent d'écrire"
    **Après V01 à V04.** M. Vidal était associé en 2023 : établi. La convention a été autorisée, et Mme Faure s'est abstenue : établi aussi, et c'est un élément **à décharge** sur l'IR2. L'article V04 affirme un lien actuel que V01 ne montre qu'en 2023. Un bénéfice indirect est *une chance sur deux*, confiance faible, tant que l'on n'a pas les statuts à jour.

    **Après V05.** La cession précède la convention de sept mois. Un bénéfice par les parts de M. Vidal en 2025 devient **peu probable**, confiance modérée. Restent trois questions pour le client : Lumière Stratégie a-t-elle facturé avant juin 2024 ? Le prix de la cession a-t-il été payé ? Existe-t-il une promesse de rachat ?

    **Après V06.** Le montant net est de 96 − 20 = **76 k€**. On corrige le chiffre partout où il apparaît : résumé, tableau, graphe, chronologie. Les deux montants restent cités, avec leur source, car 96 k€ ont bien été facturés.

    **Ce qui survit à la correction.** La convention existe, elle a été déclarée, et l'IR2 ne change pas. L'IR3 reste ouverte : trois comptes sur onze s'expliquent par l'agence, les huit autres non. L'IR4 et l'IR5 n'ont aucune pièce : on écrit « non déterminable », jamais « rien à signaler ».

    **Le message de correction** part vers les mêmes destinataires, avec la même marque TLP. Il dit en trois lignes ce qui change, ce qui ne change pas et quelle version fait foi.

## 103.8 Limites identifiées

**À documenter dans le rapport.**

- Registre luxembourgeois des bénéficiaires effectifs : accès sur intérêt légitime.
- Conventions réglementées détaillées non publiques (accès actionnaire seul, ou expertise comptable).
- Identification précise de chaque acteur derrière les comptes amplificateurs limitée sans réquisitions plateformes.
- Identification précise du commanditaire derrière la campagne d'amplification limitée.
- Transactions Vidal (si elles existent) non visibles publiquement sans accès aux comptes-titres.
- Cross-recherche crypto limitée (voir [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md) si signaux).

## 103.9 Escalades à recommander

**Vers expertise dédiée.**

- Audit comptable forensique VenturaTech 2020-2025 (sur conventions réglementées et flux Lumière).
- Expertise crypto forensique si signaux apparaissent (voir [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md)).
- Expertise numérique sur contenus IA et campagne d'amplification.

**Vers procédure.**

- Action sociétaire (cabinet mandataire).
- Plainte auprès du PNF, par l'avocat, si les éléments le justifient.
- Signalement AMF si Vidal lié à transaction boursière concrète.
- Tracfin : seuls les professionnels assujettis lui déclarent un soupçon. Le client ou l'analyste n'ont pas cette voie.

## 103.10 Structure du rapport final

**Cohérente avec Ch.88.**

- Page de garde + classification.
- Executive summary 2 pages avec BLUF.
- Cadrage du mandat.
- Méthodologie.
- 5 sections IR avec faits cotés, ACH résumé, conclusion calibrée.
- Synthèse intégrée.
- Recommandations actionnables.
- Limites globales.
- Annexes : fiches entités, matrices ACH, timeline, graphe, catalogue pièces.

## 103.11 Executive summary type

> **BLUF.** L'investigation OSINT conduite sur le périmètre Solène Faure / VenturaTech / Lumière Stratégie / Pierre Vidal identifie : (a) probable lien économique entre Faure et Lumière Stratégie Sàrl (la démonstration demande un accès aux actes), (b) conventions réglementées dont l'existence est documentée, pas les conditions, (c) campagne d'amplification artificielle des communiqués positifs très probable, (d) absence d'élément public direct concernant transactions boursières de M. Vidal, (e) aucune sanction ni fonction publique trouvée à la date de consultation. **Confiance dans l'analyse : modérée**, faute d'accès aux conventions. Le commanditaire de l'amplification reste inconnu.
>
> **Recommandations principales.** (1) Audit comptable forensique VenturaTech 2020-2025 par expert inscrit. (2) Action sociétaire prudente avec demande pièces conventions réglementées. (3) Si une opération précise de M. Vidal apparaît, signalement à l'AMF ; expertise complémentaire sur amplification réseaux sociaux. (4) Si éléments fraude fiscale se précisent, plainte auprès du PNF, sur décision du client.

## 103.12 Pédagogie du corrigé

L'apprenant compare :

- Sa formulation d'IR (cohérence, couverture).
- Son plan de collecte (réalisme).
- Sa mobilisation d'outils (pertinence par IR).
- Sa pratique de cotation (discipline Admiralty + WEP).
- Son anti-biais (ACH, devil's advocate).
- Sa production (BLUF, structure, recommandations).
- Son éthique (bornes, signalements potentiels).

**Indicateurs de qualité dans la réponse.**

- IR précises et vérifiables.
- OPSEC mentionnée explicitement.
- Cotations utilisées correctement.
- ACH mentionné.
- Limites assumées.
- Escalades vers cours spécialisés identifiées.
- Recommandations actionnables proportionnées.

**Indicateurs de faiblesse.**

- IR ouvertes ou vagues.
- Sur-affirmation (« il est certain que »).
- Pas de cotation.
- Pas de devil's advocate.
- Pas de limites mentionnées.
- Recommandations vagues.

## 103.13 Synthèse du master

L'exercice final, et son corrigé, **achèvent** le master OSINT. L'apprenant a parcouru :

- Doctrine et cadre (Parties I-II).
- Méthodologie (Partie III).
- Sources et techniques (Parties IV-VIII).
- IA et automatisation (Partie IX).
- Passerelles spécialisées (Partie X).
- Analyse structurée (Partie XI).
- Production (Partie XII).

L'analyste OSINT 2026 issu de ce master :

- Maîtrise les sources et outils du domaine.
- Applique une cotation rigoureuse.
- Conduit une analyse anti-biais.
- Produit des livrables professionnels.
- Respecte un cadre déontologique strict.
- Coopère avec les domaines spécialisés.
- Évolue avec l'écosystème.

Le master n'est jamais achevé : la formation continue, la pratique sur cas réels (avec déontologie), la veille permanente sur outils et méthodes sont indispensables.

> **Mot final.** L'OSINT mature en 2026 est une discipline d'**équilibre** : entre rigueur et créativité, entre exhaustivité et économie, entre puissance des outils IA et garde de la responsabilité humaine, entre proximité et distance critique avec les sources. Cet équilibre n'est pas un point d'arrivée ; c'est une posture quotidienne. Le présent cours en donne les fondements ; le métier en révèle la profondeur.

-----
