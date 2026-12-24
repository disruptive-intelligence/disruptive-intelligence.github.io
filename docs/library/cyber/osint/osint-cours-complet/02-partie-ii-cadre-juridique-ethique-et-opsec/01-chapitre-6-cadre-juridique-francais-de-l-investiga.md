---
title: Chapitre 6 — Cadre juridique français de l'investigation OSINT
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE II — Cadre juridique, éthique et OPSEC
  - index.md
---

## 6.1 Le RGPD comme cadre central

Le **Règlement Général sur la Protection des Données** (RGPD, règlement UE 2016/679, entré en application le 25 mai 2018) est le cadre principal pour toute investigation OSINT en France et dans l'UE. Il s'applique dès qu'une donnée à caractère personnel est traitée, ce qui couvre quasiment toute investigation OSINT sur des personnes physiques.

**Définition d'une donnée personnelle.** Toute information se rapportant à une personne physique identifiée ou identifiable, directement ou indirectement. Un nom, une adresse, un email, un téléphone, une photo, un identifiant en ligne sont des données personnelles. Une adresse IP peut l'être (CNIL et CJUE l'ont confirmé).

**Principes RGPD applicables à l'OSINT.**

- **Licéité du traitement** (art. 6). Une base légale est requise : intérêt légitime de l'investigateur, exécution d'un contrat, mission d'intérêt public, etc. Pour un investigateur privé, l'intérêt légitime est la base la plus fréquente.
- **Finalité déterminée, explicite et légitime**. L'investigateur doit savoir pourquoi il collecte. Une collecte « au cas où » est non conforme.
- **Minimisation des données**. Ne collecter que ce qui est nécessaire à la finalité. Un excès de collecte est une violation.
- **Exactitude**. Les données collectées doivent être exactes et tenues à jour si elles sont conservées.
- **Limitation de la durée de conservation**. Les données ne doivent pas être conservées indéfiniment.
- **Sécurité et confidentialité**. Stockage chiffré, accès restreint, traçabilité.
- **Responsabilité (accountability)**. Capacité à démontrer la conformité.

**Droit des personnes concernées.** Droit d'accès, de rectification, d'effacement, d'opposition. Ces droits peuvent être opposés à l'investigateur dans certains cas, avec des exceptions (intérêt légitime supérieur, mission d'intérêt public, droit à l'information).

**Régimes spécifiques.** Les données sensibles (santé, opinions politiques, religion, orientation sexuelle, biométrie) bénéficient d'une protection renforcée (art. 9). Leur collecte est en principe interdite, sauf exceptions strictes.

**Données « manifestement publiques ».** L'article 9 lève l'interdiction pour les données sensibles que la personne a manifestement rendues publiques elle-même. L'exception se lit étroitement : un « j'aime », une inscription dans une liste de membres ou une photo postée par un tiers n'en relèvent pas.

**L'obligation d'informer, souvent oubliée.** Quand les données ne viennent pas de la personne, l'article 14 impose en principe de l'informer dans le mois. L'investigateur peut s'en dispenser si l'information compromettrait gravement l'objectif du traitement (art. 14-5-b) ou si un secret professionnel s'y oppose (art. 14-5-d). Cette dispense se **documente** au dossier : elle ne se présume pas.

**Les régimes à part.**

- **Journalisme et recherche** : l'article 85 du RGPD et l'article 80 de la loi Informatique et Libertés écartent une partie des règles (information, données sensibles, droit d'accès) quand c'est nécessaire à la liberté d'informer.
- **Usage strictement personnel** : hors RGPD, mais l'exception tombe dès que vous publiez ou transmettez le résultat.
- **Client et enquêteur** : fixez par écrit qui est responsable de traitement et qui est sous-traitant.
- **Analyse d'impact (AIPD)** : à prévoir dès qu'une enquête croise des sources à grande échelle ou profile des personnes.

**Ce que sanctionne la CNIL : l'affaire KASPR.** Le 5 décembre 2024, 240 000 € d'amende pour une extension qui aspirait des coordonnées sur LinkedIn.[^kaspr] Trois leçons pour l'OSINT :

- une donnée dont la personne a **restreint la visibilité** à ses relations n'est pas une donnée publique ;
- une conservation prolongée à chaque mise à jour du profil est excessive ;
- répondre « ces données viennent de sources publiques » ne suffit pas à satisfaire une demande d'accès : il faut pouvoir dire **lesquelles**.

## 6.2 Code pénal : les infractions à connaître

Plusieurs articles du Code pénal français encadrent l'investigation et fixent les limites pénales.

**Article 226-1 — Atteinte à la vie privée.** Punit l'enregistrement ou la transmission de paroles ou d'images d'une personne dans un lieu privé, sans son consentement. Périmètre principalement physique mais peut s'appliquer à certaines captures intrusives en ligne. **1 an d'emprisonnement et 45 000 € d'amende.**

**Article 226-18 — Collecte déloyale.** Punit la collecte de données à caractère personnel par moyen frauduleux, déloyal ou illicite. C'est l'un des articles centraux pour l'OSINT : une collecte qui contourne des protections techniques, qui ruse délibérément, ou qui usurpe une qualité peut tomber sous ce coup. **5 ans d'emprisonnement et 300 000 € d'amende.**

- **Le point que l'on croit réglé et qui ne l'est pas : une donnée en libre accès peut quand même être collectée de façon déloyale.** La Cour de cassation l'a jugé le 30 avril 2024 (n° 23-80.962), à propos d'un enquêteur privé payé par une entreprise pour se renseigner sur des salariés et des candidats.[^ikea]
- **Ce qui a fait basculer** : le recoupement de sites publics, de réseaux sociaux et d'annuaires pour **profiler** des personnes et fouiller leur vie privée, à leur insu, pour un usage sans rapport avec la raison de la mise en ligne.
- **Portée exacte** : la condamnation a été cassée pour un autre motif (la période couverte par les poursuites) et l'affaire renvoyée devant la cour d'appel de Versailles. La règle sur la déloyauté, elle, est bien posée.
- **Traduction pratique** : un mandat écrit, une question précise, un lien direct entre chaque donnée collectée et cette question, et aucun « portrait complet » de la personne.

**Article 226-19 — Conservation illicite de données sensibles.** Punit la conservation illégale de certaines catégories de données (origine raciale, opinions politiques, syndicales, religieuses, mœurs, santé). **5 ans et 300 000 €.**

**Article 226-21 — Détournement de finalité.** Punit le détournement de la finalité d'un traitement. Un investigateur qui réutilise des données pour une autre fin que celle prévue tombe sous ce coup. **5 ans et 300 000 €.** L'article **226-22** vise un cas voisin : divulguer à un tiers non habilité des données dont la diffusion porte atteinte à la considération ou à l'intimité de la personne.

**Article 323-1 — Accès frauduleux à un STAD (Système de Traitement Automatisé de Données).** Punit l'accès ou le maintien frauduleux dans un système informatique. **3 ans et 100 000 €**, 5 ans et 150 000 € si suppression ou modification de données.

**Article 323-3 — Extraction, détention, reproduction ou transmission de données d'un STAD.** C'est le texte qui vise le plus directement la copie d'une fuite. **5 ans et 150 000 €.**

**Article 321-1 — Recel.** Détenir ou transmettre, en connaissance de cause, le produit d'un délit. **5 ans et 375 000 €.** La Cour de cassation a confirmé le 18 février 2026 qu'une **information** peut faire l'objet d'un recel, même sans support matériel.[^recel]

- **Conséquence sur les fuites de données** : le parquet de Paris a dit publiquement en 2025 ne pas poursuivre les professionnels qui exploitent des fuites à des fins d'enquête ou de protection.[^leaksfr] C'est une politique de poursuite, donc révocable, et non une autorisation.
- **Ligne de conduite** : consulter un service qui indique la présence d'une adresse dans une fuite, oui ; télécharger, conserver ou acheter le fichier, non ; tester un mot de passe trouvé, jamais.

**Article 323-3-1 — Mise à disposition de programmes ou données pour accès frauduleux.** **5 ans et 150 000 €.**

**Article 226-4-1 — Usurpation d'identité.** Punit le fait d'usurper l'identité d'un tiers, ou d'utiliser des données qui l'identifient, pour troubler sa tranquillité ou porter atteinte à son honneur, y compris en ligne. **1 an et 15 000 €.** Un avatar au nom inventé n'est pas visé ; un avatar construit avec la photo ou le nom d'une personne réelle peut l'être. L'usurpation de titre (433-17) et de fonctions (433-12) s'ajoute si vous vous présentez comme policier, magistrat ou avocat.

**Articles 226-15 et suivants — Atteinte au secret des correspondances**. L'interception non autorisée de communications privées tombe ici. Risque pénal majeur en cas de tentation d'accéder à un compte.

**Article 223-1-1 — Divulgation d'informations exposant une personne.** Punit la diffusion de données de vie privée, familiale ou professionnelle qui permettent d'identifier ou de localiser quelqu'un, dans le but de l'exposer à un risque direct. **3 ans et 45 000 €**, 5 ans et 75 000 € si la victime est mineure, élue, journaliste ou dépositaire de l'autorité publique. C'est l'infraction de doxxing.

**Article 226-8 — Montages et hypertrucages.** Depuis la loi SREN du 21 mai 2024, vise aussi les contenus générés par IA diffusés sans consentement ni mention. L'article **226-8-1** réprime les hypertrucages à caractère sexuel.

**L'activité elle-même est réglementée.** Rechercher, pour le compte d'autrui, des informations destinées à des tiers en vue de défendre leurs intérêts relève de la profession d'**agent de recherches privées** (code de la sécurité intérieure, livre VI, titre II). Il faut un agrément pour le dirigeant et une carte professionnelle délivrée par le CNAPS.[^arp]

- **Concernés** : le consultant indépendant qui vend des enquêtes sur des personnes ou des litiges.
- **Hors de ce cadre en principe** : le salarié qui enquête pour son propre employeur, le journaliste, le chercheur, l'avocat et ses collaborateurs.
- **Zone à clarifier avant de signer** : la veille, l'intelligence économique et la CTI vendues à un client. Aucun texte ne traite de l'OSINT en tant que tel ; faites valider votre cas.

## 6.3 La jurisprudence Bluetouff — le cas fondateur

L'**arrêt Bluetouff** (Cour de cassation, chambre criminelle, 20 mai 2015) est l'arrêt fondamental pour comprendre la limite OSINT en France.

**Faits.** Olivier Laurelli (alias Bluetouff), blogueur, a téléchargé près de 8 Go de documents de travail de l'ANSES (agence de sécurité sanitaire) trouvés par une simple recherche Google. L'extranet était accessible par erreur, sans authentification. En remontant l'arborescence jusqu'à la page d'accueil, il avait constaté que celle-ci demandait un identifiant et un mot de passe.

**Décision.** Relaxé en première instance, il a été condamné par la cour d'appel de Paris le 5 février 2014, et son pourvoi a été rejeté le 20 mai 2015 : **maintien frauduleux** dans un système de traitement automatisé de données (art. 323-1) et **vol** des fichiers copiés. L'argument central est la conscience : après avoir vu la demande d'authentification, il savait que l'accès ne lui était pas ouvert. Peine : 3 000 € d'amende.

**Conséquences pour l'OSINT.** Cet arrêt établit le principe que **« accessible n'équivaut pas à exploitable sans limite »**. Une donnée techniquement accessible peut être pénalement protégée si l'analyste comprend (ou aurait dû comprendre) qu'il s'agissait d'une donnée non destinée à la diffusion publique.

**Implication pratique.**

- Un bucket S3 mal configuré n'est pas une source OSINT légitime.
- Une page interne accessible via une URL devinée n'est pas exploitable sans précaution.
- Un dump de données apparu en ligne peut être pénalement risqué à consulter et exploiter.
- En cas de doute, **on ne consulte pas, on documente, et on signale**.

## 6.4 Le principe « accessible ≠ public »

C'est le **corollaire pratique** de la jurisprudence Bluetouff.

Une donnée est **publique** quand :

- Elle est volontairement diffusée par son auteur (post sur un réseau social ouvert, communiqué de presse, registre légal).
- Elle est sur un site dont la diffusion est l'objet (presse, blog, page institutionnelle).
- Elle est indexée par les moteurs et reste accessible sans contournement.

Une donnée est **techniquement accessible mais non publique** quand :

- Elle a été exposée par erreur (bucket mal configuré, URL prédictible non protégée).
- Elle a été extraite d'un système compromis (leak provenant d'un piratage).
- Elle suppose un contournement technique pour y accéder (même mineur).

**Règle pratique.** En cas de doute, traiter comme non public. Ne pas consulter, ne pas exploiter, documenter et signaler le cas échéant à la CNIL ou à l'ANSSI.

## 6.5 Mandat, finalité et proportionnalité

Trois principes opérationnels structurent l'enquête OSINT en droit français.

**Le mandat.** L'investigateur agit sur mandat (contrat avec un client, mission interne, mandat judiciaire). Le mandat encadre ce qui peut et ce qui ne peut pas être fait. Une investigation sans mandat clair est juridiquement exposée. Pour un consultant : contrat écrit, périmètre défini, finalité documentée.

**La finalité.** Toute collecte a une finalité. L'utilisation des données pour une finalité autre que celle annoncée tombe sous l'art. 226-21 (détournement de finalité). Si la finalité initiale était la due diligence M&A, on ne peut pas réutiliser les données pour une investigation pénale sans une nouvelle base légale.

**La proportionnalité.** La collecte doit être proportionnée à la finalité. Si l'objectif est de vérifier l'existence d'une société écran, on ne collecte pas l'intégralité du profil familial du dirigeant. La sur-collecte est une violation RGPD.

## 6.6 OSINT pour les LEA versus le secteur privé

Les **services d'État et autorités judiciaires** ont des pouvoirs que le secteur privé n'a pas :

- Réquisitions judiciaires (accès aux données opérateurs, plateformes).
- Interceptions : judiciaires (art. 100 et suivants du code de procédure pénale) ou administratives, pour les services de renseignement (livre VIII du code de la sécurité intérieure).
- Perquisitions et saisies.
- Accès à des bases protégées (FICOBA pour les comptes bancaires, système d'immatriculation des véhicules, FOVeS, etc.).

Les **investigateurs privés** doivent rester strictement dans le périmètre OSINT (accessible publiquement, sans contournement). La tentation d'utiliser des moyens « gris » (bases de données illégalement constituées, paiement de tipsters internes, accès via leaks) expose à des sanctions pénales.

## 6.7 Cas particulier : les leaks

Le statut juridique des **données fuitées** (leaks, dumps) est complexe.

**Pour les LEA.** Peuvent généralement utiliser les leaks comme sources d'orientation. Cadre judiciaire balise l'usage.

**Pour les journalistes.** Liberté de presse et intérêt public sont des protections fortes. Les ICIJ, OCCRP, médias d'investigation utilisent massivement les leaks (Panama, Pandora, Cyprus Confidential). Risque pénal limité dans un cadre journalistique sérieux.

**Pour les analystes privés non-journalistes.** Zone grise. Consulter un leak public reste généralement toléré. **Exploiter** un leak (intégrer ses données dans un rapport, le commercialiser) est juridiquement plus risqué — particulièrement si les données proviennent d'un piratage avéré.

**Règle pratique.** En l'absence de mandat judiciaire ou de qualité journalistique reconnue, prudence maximale sur l'exploitation des leaks. Documenter l'origine, ne pas reproduire les données, citer les analyses publiées par les sources autorisées (ICIJ notamment) plutôt que d'accéder aux dumps bruts.

## 6.8 Recours en cas d'incident

Si l'investigateur est sollicité par la personne ciblée (droit d'accès, droit d'effacement, plainte) :

- Répondre dans les délais RGPD (1 mois en général).
- Documenter la base légale du traitement.
- Évaluer si l'opposition de la personne doit être suivie ou si l'intérêt légitime prévaut (notamment dans le cadre d'investigations en cours).
- En cas de doute, consulter un avocat spécialisé.

## 6.9 La CNIL comme acteur

La **CNIL** (Commission nationale de l'informatique et des libertés) est l'autorité de contrôle française. Elle peut :

- Contrôler les pratiques (sur plainte ou d'office).
- Sanctionner : jusqu'à 20 M€ ou 4 % du chiffre d'affaires mondial, le montant le plus élevé étant retenu.
- Publier des recommandations et guidelines (à suivre).

Pour les professionnels de l'OSINT, la CNIL n'a pas publié de doctrine sectorielle complète, mais ses recommandations générales sur le RGPD s'appliquent. En cas de doute, consulter le **registre des activités de traitement** de l'organisation et désigner un DPO si l'activité OSINT est significative.

## 6.10 Synthèse — les 10 réflexes juridiques

1. Vérifier la base légale RGPD du traitement.
2. Documenter la finalité de la collecte.
3. Minimiser la collecte aux données nécessaires.
4. Respecter le principe « accessible ≠ public ».
5. Refuser tout contournement technique (pas de Bluetouff 2).
6. Documenter le mandat (client + finalité + périmètre).
7. Protéger les données collectées (chiffrement, accès restreint).
8. Encadrer la durée de conservation.
9. Préparer les réponses aux droits des personnes concernées.
10. Consulter un avocat en cas de doute, ne pas improviser.

[^kaspr]: CNIL, [Aspiration de données : sanction de 240 000 euros à l'encontre de la société KASPR](https://www.cnil.fr/fr/node/166438), décembre 2024.
[^ikea]: Cass. crim., 30 avril 2024, n° 23-80.962, [texte de l'arrêt](https://www.dalloz-actualite.fr/document/crim-30-avr-2024-fs-b-n-23-80962) ; Dalloz actualité, [Principe de loyauté dans la collecte de données personnelles](https://www.dalloz-actualite.fr/flash/principe-de-loyaute-dans-collecte-de-donnees-personnelles).
[^recel]: Option Finance, [La chambre criminelle confirme que le recel peut porter sur des informations stratégiques](https://www.optionfinance.fr/entreprise-expertise/la-chambre-criminelle-de-la-cour-de-cassation-confirme-que-le-recel-peut-porter-sur-des-informations-strategiques-non-retranscrites-sur-un-support.html), 2026.
[^leaksfr]: Journal du Net, [Intelligence économique : quand les pouvoirs publics ferment les yeux](https://www.journaldunet.com/cybersecurite/1548233-intelligence-economique-quand-les-pouvoirs-publics-ferment-les-yeux-sur-les-pratiques-illegales-des-agences-cyber/) et [OSINT : autoriser la récupération de leaks](https://www.journaldunet.com/cybersecurite/1541623-osint-des-professionnels-et-deputes-veulent-autoriser-la-recuperation-de-leaks/), 2025.
[^arp]: Bpifrance Création, [Agent de recherches privées : réglementation](https://bpifrance-creation.fr/activites-reglementees/agent-recherches-privees).

-----
