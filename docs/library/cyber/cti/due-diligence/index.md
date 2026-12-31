---
title: Due diligence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
format: cours
revue: '2026-12-31'
---

*Analyse d'entreprise, enquête, conformité et décision*

**Édition 2026-2027 — état des connaissances au 31 décembre 2026**

*Cours de référence en français, conçu pour un lecteur qui part de zéro et veut atteindre l'autonomie sur une mission de due diligence documentaire complète.*

---

## Avertissement

Ce cours forme à une **méthode d'analyse et d'investigation**. Il ne remplace ni un avocat, ni un expert-comptable, ni un commissaire aux comptes, ni un conseiller en investissement. Trois limites doivent rester présentes à l'esprit tout au long de la lecture.

**Une due diligence documentaire n'est pas un audit certifié.** Un commissaire aux comptes engage sa responsabilité professionnelle sur une opinion portant sur des comptes, selon des normes d'exercice précises. L'analyste de due diligence, lui, rassemble, vérifie et interprète des informations pour éclairer une décision. Ses conclusions sont des appréciations argumentées, assorties d'un niveau de confiance, jamais des certifications.

**Le droit, la fiscalité et la réglementation évoluent vite.** Les mécanismes (comment fonctionne un bilan, comment on corrobore une information) sont enseignés comme des savoirs durables. Les seuils, taux, calendriers et régimes juridiques sont, eux, **datés** : chaque fois qu'un tel élément apparaît, il porte une mention « 🗓 Vérifié le … » avec sa source. Avant toute mission réelle, ces éléments doivent être revérifiés.

**Les outils cités sont des exemples à date.** La méthode prime sur l'outil. Un service peut fermer, changer de modèle tarifaire ou restreindre son accès ; la démarche, elle, reste valable.

---

## Mode d'emploi du cours

### À qui s'adresse ce cours

Au lecteur qui ne connaît rien à la finance, à la comptabilité, au droit des affaires ni à l'investigation, et qui veut apprendre à conduire une due diligence de bout en bout : cadrer une mission, trouver et vérifier l'information, analyser une entreprise sous tous ses angles (marché, finances, gouvernance, intégrité, conformité), mesurer les risques et produire un rapport qui éclaire une décision.

Le lecteur déjà formé dans un domaine (un juriste, un comptable, un analyste OSINT) peut sauter les chapitres correspondants de la Partie 0, à condition de réussir l'évaluation de fin de partie.

### Les conventions visuelles

Le cours utilise des blocs repérables au premier coup d'œil.

| Bloc | Signification |
|---|---|
| 🧵 **Fil rouge** | Épisode du récit qui traverse tout le cours (voir plus bas) |
| 💡 **Exemple** | Illustration concrète d'une notion |
| ⚠️ **Piège** | Erreur fréquente, faux sentiment de sécurité, confusion classique |
| ✅ **Bonne pratique** | Réflexe professionnel recommandé |
| 🚩 **Signal d'alerte** | Indice qui doit déclencher une vérification approfondie |
| 🔎 **En due diligence** | Pourquoi la notion compte, où trouver les données, comment les analyser, quelle décision elles éclairent |
| 🗓 **Vérifié le …** | Élément évolutif (seuil, taux, calendrier, régime) avec sa date de vérification et sa source |
| 📝 **Exercice** | Mise en pratique, suivie de son corrigé |
| 🎯 **Livrable** | Ce que le lecteur doit savoir **produire** à la fin du chapitre |

### Les trois statuts d'une information

Tout au long du cours, chaque élément d'analyse est classé selon trois statuts. Cette distinction est la colonne vertébrale du métier ; elle est expliquée en détail au chapitre 0.6.

| Statut | Notation | Définition courte |
|---|---|---|
| Fait vérifié | ✔ | Établi par au moins une source fiable de premier rang, ou par plusieurs sources réellement indépendantes |
| Hypothèse probable | ◐ | Cohérente avec plusieurs éléments, mais non établie de façon certaine |
| Piste exploratoire | ○ | Indice isolé, rumeur, rapprochement non vérifié : à creuser, jamais à affirmer |

### La priorisation des recommandations

Les bonnes pratiques et mesures d'atténuation sont hiérarchisées :

- **P0** : indispensable, à appliquer immédiatement ou sur chaque mission ;
- **P1** : fortement recommandé, à mettre en place à court terme ;
- **P2** : amélioration utile, selon les moyens et le niveau de risque.

### La trame d'un chapitre

Chaque chapitre suit la même logique, adaptée au sujet :

1. Objectifs, prérequis et livrable attendu.
2. Définitions et mécanismes, sous-section par sous-section.
3. Méthode professionnelle et encadrés « En due diligence ».
4. Exemples simples puis épisodes du fil rouge.
5. Erreurs fréquentes et faux sentiments de sécurité.
6. Signaux d'alerte.
7. Bonnes pratiques priorisées.
8. Limites : faux positifs, contraintes juridiques, ce que la méthode ne permet pas d'établir.
9. Exercice guidé et corrigé.
10. Synthèse et auto-évaluation.

Les exercices autonomes et les grilles d'évaluation sont regroupés dans les **points d'étape** de fin de partie et dans les **cas de synthèse** de la Partie VII.

### Les cinq jalons de progression

Ces jalons sont des repères pédagogiques. Ils ne constituent ni une certification ni une habilitation à exercer une profession réglementée.

| Jalon | Parties | Ce que vous savez faire |
|---|---|---|
| 1. Fondations | 0 et I | Comprendre une entreprise, lire des chiffres simples, situer une due diligence dans son cadre |
| 2. Analyste junior | II et IV | Organiser une recherche, vérifier une information, produire un profil d'entreprise documenté |
| 3. Analyste intermédiaire | III | Analyser un marché, un modèle économique, des comptes et une valeur |
| 4. Analyste confirmé | V et VI | Conduire les due diligences spécialisées, évaluer des tiers et des risques complexes |
| 5. Praticien autonome | VII | Juger, rédiger, décider, outiller et mener seul un dossier complet |

### Les quatre parcours de spécialisation

Le cours se lit dans l'ordre. Après la Partie II, un lecteur qui vise un métier précis peut cependant prioriser certains chapitres.

| Parcours | Chapitres prioritaires | Cas de synthèse |
|---|---|---|
| **M&A et investissement** | 13 à 18, 24 à 29, 36 | Cas A (chapitre 38) |
| **Intelligence économique** | 9, 13, 14, 19 à 23, 35 | Cas D (chapitre 41) |
| **Conformité et évaluation des tiers** | 2 à 5, 12, 21, 30 à 32 | Cas B et C (chapitres 39 et 40) |
| **Investigation d'intégrité** | 6, 9, 11, 19 à 23, 33, 34 | Cas B (chapitre 39) |

### Les renvois vers les autres cours de la bibliothèque

Ce cours est autonome : tout ce qui est nécessaire pour comprendre y est expliqué. Certains sujets disposent toutefois de cours spécialisés qui vont plus loin techniquement. Les renvois (« ➜ Pour aller plus loin ») signalent ces approfondissements, notamment vers le cours **OSINT Mastery** et vers les cours spécialisés en crypto-actifs, en renseignement financier (FININT) et en renseignement sur les menaces cyber (CTI).

---

## Le fil rouge : Léa, Altaris et le plan « Cap 2030 »

### Les personnages

| Personnage | Rôle |
|---|---|
| **Léa Fontaine**, 27 ans | Ancienne juriste junior en droit des contrats. Rejoint le pôle « Intégrité & Enquêtes » d'Altaris Conseil le lundi 5 octobre 2026. Débutante, comme le lecteur. |
| **Karim Benali**, 44 ans | Enquêteur senior, mentor de Léa. Quinze ans d'expérience, dont huit comme responsable KYC dans une banque lyonnaise. |
| **Claire Vasseur** | Associée fondatrice d'Altaris Conseil, ancienne analyste financière. Supervise la qualité des rapports. |
| **Hélène Marchetti** | Directrice conformité de Vercors Hydraulique, interlocutrice principale d'Altaris. |
| **Sophie Kerbrat** | Directrice financière de Vercors Hydraulique. |
| **Pierre-Yves Arnaud** | Directeur général de Vercors Hydraulique, petit-fils du fondateur. |

### Le cabinet : Altaris Conseil

Cabinet lyonnais d'intelligence économique et de due diligence, 45 collaborateurs, fondé en 2011. Trois pôles : « Transactions » (due diligence d'acquisition, analyse financière), « Intégrité & Enquêtes » (due diligence d'intégrité, investigations, évaluation des tiers) et « Veille stratégique ». Ses enquêteurs disposent de l'agrément requis pour les activités de recherches privées (voir chapitre 6).

### Le client : Groupe Vercors Hydraulique (fictif)

| Élément | Donnée |
|---|---|
| Activité | Conception et fabrication de composants hydrauliques (vérins, distributeurs, centrales) pour l'automobile, le machinisme agricole et l'énergie |
| Siège | Grenoble (Isère) |
| Création | 1962 |
| Société tête de groupe | Groupe Vercors Hydraulique SA, non cotée |
| Actionnariat | Vercors Participations SAS (holding de la famille Arnaud) 58 % ; fonds Alpes Croissance II 22 % ; dirigeants 6 % ; fonds d'épargne salariale 4 % ; autres investisseurs 10 % |
| Chiffre d'affaires consolidé 2025 | 740 M€ |
| EBITDA 2025 | 89 M€ (12 % du chiffre d'affaires) |
| Dette financière nette fin 2025 | 210 M€ |
| Effectifs | 3 200 salariés, dont 1 900 en France |
| Filiales | France (2), Italie, Pologne, États-Unis, Maroc, Singapour |
| Statut réglementaire | Assujetti à la loi Sapin II ; hors du champ de la loi française de 2017 sur le devoir de vigilance et de la directive européenne CSDDD révisée, mais soumis aux exigences de ses grands clients |

### Le plan « Cap 2030 » et ses six dossiers

En septembre 2026, le conseil d'administration de Vercors a adopté un plan stratégique, « Cap 2030 ». Six volets nécessitent une due diligence. Altaris est mandaté sur tous.

| Dossier | Objet | Famille de due diligence |
|---|---|---|
| **1. Tejo Fluidos SA** | Acquisition d'une entreprise familiale portugaise (Setúbal), 41 M€ de chiffre d'affaires | Transactionnelle complète : marché, finances, valorisation, juridique, intégrité |
| **2. Caspian Gate Trading FZE** | Entrée en relation avec un distributeur basé en zone franche aux Émirats, pour l'Asie centrale | Intégrité, bénéficiaires effectifs, sanctions |
| **3. Fonderie Seri Maju** | Audit d'un sous-traitant de pièces de fonderie en Malaisie | Chaîne d'approvisionnement, droits humains |
| **4. Agent commercial au Maroc** | Recrutement d'un intermédiaire pour un appel d'offres public de dessalement ; un client propose par ailleurs de payer en stablecoins | Anticorruption, intermédiaires, crypto-actifs |
| **5. Hydrolis GmbH** | Suivi d'un concurrent allemand qui rachète un fournisseur clé de Vercors | Intelligence économique, veille |
| **6. Sensora SAS** | Prise de participation de 20 % dans une startup lyonnaise de capteurs connectés | Due diligence de startup |

Le récit se déroule d'octobre 2026 à juin 2027. Les chapitres d'approfondissement le prolongent jusqu'en octobre 2027. Les épisodes sont placés au moment où la notion correspondante est enseignée. Les documents de travail des quatre cas de synthèse (comptes, extraits de registres, contrats, articles de presse fictifs) sont réunis en **annexe H**, pour que le lecteur puisse découvrir lui-même les indices.

---

## Ce qui a changé récemment : panorama au 31 décembre 2026

Ce panorama signale les évolutions qui structurent le cours. Chacune est détaillée dans le chapitre concerné, avec sa source.

| Domaine | Évolution | Statut | Chapitre |
|---|---|---|---|
| Vigilance européenne | La directive Omnibus I (UE) 2026/470 réduit fortement le champ de la CSDDD (plus de 5 000 salariés et 1,5 Md€ de chiffre d'affaires), supprime le régime harmonisé de responsabilité civile et fixe l'application au 26 juillet 2029 | Adopté, en vigueur depuis le 18 mars 2026 | 5 |
| Anti-blanchiment | Le règlement AMLR (UE) 2024/1624 s'applique directement à partir du 10 juillet 2027 ; l'autorité européenne AMLA exerce son mandat depuis le 1er janvier 2026 | Calendrier fixé | 3 |
| Bénéficiaires effectifs | En France, le décret 2026-310 du 24 avril 2026 réserve l'accès au registre aux personnes justifiant d'un intérêt légitime | En vigueur | 3, 20 |
| Bénéficiaires effectifs (Union) | Le 25 septembre 2026, la Commission met en demeure dix-huit États membres, dont la France, pour transposition incomplète des règles d'accès de la directive AMLD6 | Régimes d'accès hétérogènes | 20 |
| Registre britannique | Vérification d'identité obligatoire des dirigeants et personnes exerçant un contrôle depuis le 18 novembre 2025 ; période de transition terminée le 17 novembre 2026 | En vigueur, rattrapage en cours | 19 |
| Normes comptables françaises | Le règlement ANC 2022-06 restreint le résultat exceptionnel et supprime les transferts de charges (exercices ouverts depuis le 1er janvier 2025) | En vigueur | 0.3, 15 |
| Sanctions | 20e paquet UE contre la Russie (23 avril 2026), avec obligation de due diligence et clauses anti-détournement ; 21e paquet (23 juillet 2026) ; 22e paquet (17 décembre 2026), qui prolonge les sanctions économiques jusqu'à fin décembre 2029 | En vigueur | 4, 33 |
| Anticorruption | L'AFA annonce le 9 juillet 2026 une sanction visant notamment des procédures d'évaluation des tiers insuffisantes, puis publie le 8 septembre 2026 un guide opérationnel sur l'évaluation des tiers | Durcissement et nouveau référentiel | 2, 31 |
| Anticorruption étrangère | Reprise de l'application du FCPA après la pause de 2025 ; infraction britannique de défaut de prévention de la fraude en vigueur depuis le 1er septembre 2025 | En vigueur | 2 |
| Contrôle des exportations (États-Unis) | Règle « des affiliés » du BIS : suspension prolongée jusqu'au 10 janvier 2027 | À vérifier après cette date | 4, 33 |
| Déforestation | Le règlement EUDR s'applique depuis le 30 décembre 2026 aux moyens et grands opérateurs, et au 30 juin 2027 aux micro et petits | En vigueur | 5, 32 |
| Devoir de vigilance (France) | Première condamnation à des dommages-intérêts (mars 2026) ; condamnation de TotalEnergies en matière climatique (juin 2026, appel annoncé, décision exécutoire) | Jurisprudence en construction | 5 |
| Intelligence artificielle | L'« Omnibus numérique sur l'IA », adopté en juin 2026, reporte les obligations de l'AI Act pour les systèmes à haut risque au 2 décembre 2027 (systèmes autonomes) et au 2 août 2028 (systèmes intégrés dans des produits) | Adopté | 27, 37 |
| Cybersécurité (France) | La loi n° 2026-1234 du 23 décembre 2026, dite « Résilience », transpose NIS2 ; des décrets restent attendus | En vigueur pour le volet cybersécurité | 27, 43 |
| Investissements étrangers | Règlement (UE) 2026/1386 sur le filtrage, en vigueur depuis juillet 2026 et applicable en janvier 2028 ; en France, décret n° 2026-718 du 30 juillet 2026 étendant le seuil de 10 % | Adoptés | 28 |
| Crypto-actifs | Fin de la période transitoire MiCA le 1er juillet 2026 : 31 prestataires agréés en France, 283 dans l'Union selon l'AMF | En vigueur | 34 |
| Identité numérique | Chaque État membre devait proposer un portefeuille européen d'identité numérique au plus tard le 24 décembre 2026 ; plusieurs n'étaient pas prêts | Échéance atteinte, déploiement inégal | 30 |
| Fiscalité française | Loi de finances 2026 : contribution exceptionnelle sur les bénéfices des grandes entreprises, seuil de 1,5 Md€ de chiffre d'affaires ; suppression progressive de la CVAE maintenue jusqu'en 2030. La loi de finances 2027, adoptée le 18 décembre 2026, reconduit la contribution | Publication de la loi 2027 à vérifier | 0.5, 25 |
| Taux d'intérêt | La BCE relève ses taux en juin, en septembre puis en décembre 2026 ; taux de la facilité de dépôt à 2,75 % depuis le 23 décembre 2026 | Situation au 31 décembre 2026 | 0.2 |
| Normes comptables IFRS | La norme IFRS 18, adoptée par l'Union le 13 février 2026, transforme la présentation du compte de résultat à partir des exercices ouverts en 2027 | Adoptée, application en 2027 | 0.3, 15 |

---

## Sommaire

- [Partie 0 — Prérequis : comprendre l'entreprise avant de l'analyser](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/index.md)
    - [Chapitre 0.1 — L'entreprise](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/01-chapitre-0-1-l-entreprise.md)
    - [Chapitre 0.2 — Économie et marchés](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/02-chapitre-0-2-economie-et-marches.md)
    - [Chapitre 0.3 — Comptabilité et états financiers pour débutants](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/03-chapitre-0-3-comptabilite-et-etats-financiers-pour.md)
    - [Chapitre 0.4 — Finance d'entreprise, calculs et outils de travail](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/04-chapitre-0-4-finance-d-entreprise-calculs-et-outil.md)
    - [Chapitre 0.5 — Droit, fiscalité et carte des risques](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/05-chapitre-0-5-droit-fiscalite-et-carte-des-risques.md)
    - [Chapitre 0.6 — Penser comme un analyste](01-partie-0-prerequis-comprendre-l-entreprise-avant-d/06-chapitre-0-6-penser-comme-un-analyste.md)
- [Partie I — La due diligence et son cadre](02-partie-i-la-due-diligence-et-son-cadre/index.md)
    - [Chapitre 1 — La due diligence](02-partie-i-la-due-diligence-et-son-cadre/01-chapitre-1-la-due-diligence.md)
    - [Chapitre 2 — Anticorruption](02-partie-i-la-due-diligence-et-son-cadre/02-chapitre-2-anticorruption.md)
    - [Chapitre 3 — Lutte anti-blanchiment : du paquet AML 2024 à l'AMLR 2027](02-partie-i-la-due-diligence-et-son-cadre/03-chapitre-3-lutte-anti-blanchiment-du-paquet-aml-20.md)
    - [Chapitre 4 — Sanctions internationales et contrôle des exportations](02-partie-i-la-due-diligence-et-son-cadre/04-chapitre-4-sanctions-internationales-et-controle-d.md)
    - [Chapitre 5 — Vigilance, durabilité et reporting](02-partie-i-la-due-diligence-et-son-cadre/05-chapitre-5-vigilance-durabilite-et-reporting.md)
    - [Chapitre 6 — Cadre légal, éthique et déontologie de l'analyste](02-partie-i-la-due-diligence-et-son-cadre/06-chapitre-6-cadre-legal-ethique-et-deontologie-de-l.md)
- [Partie II — Méthodologie d'investigation](03-partie-ii-methodologie-d-investigation/index.md)
    - [Chapitre 7 — Cadrer et organiser une mission](03-partie-ii-methodologie-d-investigation/01-chapitre-7-cadrer-et-organiser-une-mission.md)
    - [Chapitre 8 — Stratégie de recherche et panorama des sources](03-partie-ii-methodologie-d-investigation/02-chapitre-8-strategie-de-recherche-et-panorama-des.md)
    - [Chapitre 9 — OSINT appliqué aux entreprises](03-partie-ii-methodologie-d-investigation/03-chapitre-9-osint-applique-aux-entreprises.md)
    - [Chapitre 10 — Collecter auprès de l'entreprise](03-partie-ii-methodologie-d-investigation/04-chapitre-10-collecter-aupres-de-l-entreprise.md)
    - [Chapitre 11 — Vérifier, corroborer et travailler avec des informations incomplètes](03-partie-ii-methodologie-d-investigation/05-chapitre-11-verifier-corroborer-et-travailler-avec.md)
    - [Chapitre 12 — Identifier, hiérarchiser et noter les risques](03-partie-ii-methodologie-d-investigation/06-chapitre-12-identifier-hierarchiser-et-noter-les-r.md)
- [Partie III — Analyser l'entreprise : marché, stratégie, finance](04-partie-iii-analyser-l-entreprise-marche-strategie/index.md)
    - [Chapitre 13 — Comprendre un secteur et mesurer un marché](04-partie-iii-analyser-l-entreprise-marche-strategie/01-chapitre-13-comprendre-un-secteur-et-mesurer-un-ma.md)
    - [Chapitre 14 — Modèle économique, produits, performance commerciale et concurrence](04-partie-iii-analyser-l-entreprise-marche-strategie/02-chapitre-14-modele-economique-produits-performance.md)
    - [Chapitre 15 — Lire et analyser les états financiers](04-partie-iii-analyser-l-entreprise-marche-strategie/03-chapitre-15-lire-et-analyser-les-etats-financiers.md)
    - [Chapitre 16 — Trésorerie, BFR et endettement](04-partie-iii-analyser-l-entreprise-marche-strategie/04-chapitre-16-tresorerie-bfr-et-endettement.md)
    - [Chapitre 17 — Qualité des résultats, ratios et anomalies financières](04-partie-iii-analyser-l-entreprise-marche-strategie/05-chapitre-17-qualite-des-resultats-ratios-et-anomal.md)
    - [Chapitre 18 — Business plan, valorisation et impact sur le prix](04-partie-iii-analyser-l-entreprise-marche-strategie/06-chapitre-18-business-plan-valorisation-et-impact-s.md)
- [Partie IV — Enquêter sur les entités, la gouvernance et les personnes](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/index.md)
    - [Chapitre 19 — Identifier et cartographier une entité](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/01-chapitre-19-identifier-et-cartographier-une-entite.md)
    - [Chapitre 20 — Gouvernance, actionnariat et bénéficiaires effectifs](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/02-chapitre-20-gouvernance-actionnariat-et-beneficiai.md)
    - [Chapitre 21 — Filtrage sanctions, PEP et listes de surveillance](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/03-chapitre-21-filtrage-sanctions-pep-et-listes-de-su.md)
    - [Chapitre 22 — Dirigeants, management et personnes clés](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/04-chapitre-22-dirigeants-management-et-personnes-cle.md)
    - [Chapitre 23 — Médias, contentieux et signaux publics](05-partie-iv-enqueter-sur-les-entites-la-gouvernance/05-chapitre-23-medias-contentieux-et-signaux-publics.md)
- [Partie V — Due diligence transactionnelle et par fonction](06-partie-v-due-diligence-transactionnelle-et-par-fon/index.md)
    - [Chapitre 24 — Anatomie d'une transaction, côté acheteur et côté vendeur](06-partie-v-due-diligence-transactionnelle-et-par-fon/01-chapitre-24-anatomie-d-une-transaction-cote-achete.md)
    - [Chapitre 25 — Due diligence juridique, fiscale et propriété intellectuelle](06-partie-v-due-diligence-transactionnelle-et-par-fon/02-chapitre-25-due-diligence-juridique-fiscale-et-pro.md)
    - [Chapitre 26 — Due diligence sociale, opérationnelle et des actifs](06-partie-v-due-diligence-transactionnelle-et-par-fon/03-chapitre-26-due-diligence-sociale-operationnelle-e.md)
    - [Chapitre 27 — Due diligence technologique, cyber, données et IA](06-partie-v-due-diligence-transactionnelle-et-par-fon/04-chapitre-27-due-diligence-technologique-cyber-donn.md)
    - [Chapitre 28 — ESG et intégrité dans une acquisition](06-partie-v-due-diligence-transactionnelle-et-par-fon/05-chapitre-28-esg-et-integrite-dans-une-acquisition.md)
    - [Chapitre 29 — Cas particuliers](06-partie-v-due-diligence-transactionnelle-et-par-fon/06-chapitre-29-cas-particuliers.md)
- [Partie VI — Tiers, conformité opérationnelle et spécialisations](07-partie-vi-tiers-conformite-operationnelle-et-speci/index.md)
    - [Chapitre 30 — KYC, KYB et fraude à l'identité](07-partie-vi-tiers-conformite-operationnelle-et-speci/01-chapitre-30-kyc-kyb-et-fraude-a-l-identite.md)
    - [Chapitre 31 — Évaluer les tiers](07-partie-vi-tiers-conformite-operationnelle-et-speci/02-chapitre-31-evaluer-les-tiers.md)
    - [Chapitre 32 — Chaîne d'approvisionnement](07-partie-vi-tiers-conformite-operationnelle-et-speci/03-chapitre-32-chaine-d-approvisionnement.md)
    - [Chapitre 33 — Sanctions](07-partie-vi-tiers-conformite-operationnelle-et-speci/04-chapitre-33-sanctions.md)
    - [Chapitre 34 — Les crypto-actifs dans la due diligence](07-partie-vi-tiers-conformite-operationnelle-et-speci/05-chapitre-34-les-crypto-actifs-dans-la-due-diligenc.md)
    - [Chapitre 35 — Intelligence économique et veille stratégique](07-partie-vi-tiers-conformite-operationnelle-et-speci/06-chapitre-35-intelligence-economique-et-veille-stra.md)
- [Partie VII — Livrables, outils et mise en pratique](08-partie-vii-livrables-outils-et-mise-en-pratique/index.md)
    - [Chapitre 36 — Du constat à la décision](08-partie-vii-livrables-outils-et-mise-en-pratique/01-chapitre-36-du-constat-a-la-decision.md)
    - [Chapitre 37 — Outillage, automatisation et intelligence artificielle](08-partie-vii-livrables-outils-et-mise-en-pratique/02-chapitre-37-outillage-automatisation-et-intelligen.md)
    - [Chapitre 38 — Cas A : l'acquisition de Tejo Fluidos](08-partie-vii-livrables-outils-et-mise-en-pratique/03-chapitre-38-cas-a-l-acquisition-de-tejo-fluidos.md)
    - [Chapitre 39 — Cas B : Caspian Gate Trading](08-partie-vii-livrables-outils-et-mise-en-pratique/04-chapitre-39-cas-b-caspian-gate-trading.md)
    - [Chapitre 40 — Cas C : la fonderie, l'agent et le stablecoin](08-partie-vii-livrables-outils-et-mise-en-pratique/05-chapitre-40-cas-c-la-fonderie-l-agent-et-le-stable.md)
    - [Chapitre 41 — Cas D](08-partie-vii-livrables-outils-et-mise-en-pratique/06-chapitre-41-cas-d.md)
    - [Chapitre 42 — Projet final autonome](08-partie-vii-livrables-outils-et-mise-en-pratique/07-chapitre-42-projet-final-autonome.md)
- [Partie VIII — Approfondissements](09-partie-viii-approfondissements/index.md)
    - [Chapitre 43 — Prestataires numériques et fournisseurs d'IA](09-partie-viii-approfondissements/01-chapitre-43-prestataires-numeriques-et-fournisseur.md)
    - [Chapitre 44 — Quand c'est vous que l'on examine](09-partie-viii-approfondissements/02-chapitre-44-quand-c-est-vous-que-l-on-examine.md)
    - [Chapitre 45 — Organiser et faire vivre la fonction](09-partie-viii-approfondissements/03-chapitre-45-organiser-et-faire-vivre-la-fonction.md)
    - [Chapitre 46 — Sept affaires pour relire tout le cours](09-partie-viii-approfondissements/04-chapitre-46-sept-affaires-pour-relire-tout-le-cour.md)
- [Annexes](10-annexes/index.md)
    - [Annexe A — Dictionnaire professionnel français-anglais](10-annexes/01-annexe-a-dictionnaire-professionnel-francais-angla.md)
    - [Annexe B — Formulaire financier et fiches réflexes](10-annexes/02-annexe-b-formulaire-financier-et-fiches-reflexes.md)
    - [Annexe C — Répertoire des sources et des outils](10-annexes/03-annexe-c-repertoire-des-sources-et-des-outils.md)
    - [Annexe D — Checklists de due diligence](10-annexes/04-annexe-d-checklists-de-due-diligence.md)
    - [Annexe E — Modèles de documents et bibliothèque de prompts IA](10-annexes/05-annexe-e-modeles-de-documents-et-bibliotheque-de-p.md)
    - [Annexe F — Cadre juridique comparatif et calendrier réglementaire 2026-2029](10-annexes/06-annexe-f-cadre-juridique-comparatif-et-calendrier.md)
    - [Annexe G — Faux positifs, erreurs fréquentes et formation continue](10-annexes/07-annexe-g-faux-positifs-erreurs-frequentes-et-forma.md)
    - [Annexe H — Dossiers documentaires des cas](10-annexes/08-annexe-h-dossiers-documentaires-des-cas.md)
    - [Annexe H.1 — Tejo Fluidos SA](10-annexes/09-annexe-h-1-tejo-fluidos-sa.md)
    - [Annexe H.2 — Caspian Gate Trading FZE](10-annexes/10-annexe-h-2-caspian-gate-trading-fze.md)
    - [Annexe H.3 — Seri Maju, l'intermédiaire marocain et le paiement en stablecoins](10-annexes/11-annexe-h-3-seri-maju-l-intermediaire-marocain-et-l.md)
    - [Annexe H.4 — Le marché des distributeurs hydrauliques](10-annexes/12-annexe-h-4-le-marche-des-distributeurs-hydraulique.md)
    - [Annexe H.5 — Cellombre SAS, dossier complet pour le projet final](10-annexes/13-annexe-h-5-cellombre-sas-dossier-complet-pour-le-p.md)
