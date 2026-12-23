---
title: Chapitre 18 — Israël
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie V — Puissances cyber occidentales et alliées
  - index.md
---

cyber, renseignement et supériorité technologique

## 18.1 Un écosystème unique : intégration militaire-renseignement-privé

L’écosystème cyber israélien est **unique au monde** par son intégration militaire-renseignement-privé. Une trajectoire typique : formation à l’**Unité 8200** (cyber militaire) pendant le service national, puis carrière mixte militaire/renseignement, souvent suivie de la création de startups cyber et de surveillance qui vendent leurs capacités au secteur privé mondial.

Cette intégration produit un avantage comparatif majeur : les startups israéliennes de cybersécurité et de surveillance ont accès à des talents formés par l’appareil de défense, et l’appareil de défense bénéficie des innovations civiles. C’est aussi ce qui explique la présence disproportionnée d’entreprises israéliennes dans le marché de la surveillance offensive (NSO, Intellexa, Candiru, Paragon — fondés pour la plupart par d’anciens militaires du renseignement ou de l’Unité 8200).

## 18.2 Unité 8200 : pépinière de talents

**Unité 8200** (Yehida Shmoneh-Matayim — 8200) est l’unité de renseignement SIGINT et cyber de l’**IDF** (Israel Defense Forces). C’est la « NSA israélienne » — avec une différence notable : elle recrute des jeunes (17-18 ans) par le service militaire obligatoire.

**Taille et ressources** : Unité 8200 est l’une des plus grandes unités de l’IDF. Les chiffres exacts sont classifiés mais les estimations la situent entre 5 000 et 10 000 personnes actives. Pour un pays de 9 millions d’habitants, c’est une concentration cyber par capita sans équivalent.

**Sélection et formation** : les candidats à l’Unité 8200 sont identifiés dès le lycée via des tests d’aptitude. Formation technique intensive (mathématiques, cryptographie, informatique, langues). Les meilleurs éléments sont ensuite déployés dans les spécialités opérationnelles (intrusion, analyse, linguistique, etc.).

**Mission** : collecte SIGINT sur les menaces envers Israël (Iran et son axe, Hezbollah, Hamas, groupes palestiniens, autres adversaires régionaux), capacités cyber offensives, contre-espionnage cyber.

**Pipeline vers le privé** : après leur service militaire (3 ans pour les hommes, 2 pour les femmes, avec extensions fréquentes dans les unités techniques), les vétérans de l’Unité 8200 fondent massivement des entreprises cyber. Check Point, Palo Alto Networks (son fondateur Nir Zuk), Wiz (Assaf Rappaport), et bien d’autres. Côté offensif : Candiru et Paragon, dont un ancien commandant de l’unité, Ehud Schneorson, est cofondateur.

**Une dépendance révélée** : en septembre 2025, Microsoft a coupé une partie des services cloud et d’IA utilisés par une unité du ministère israélien de la Défense, après une enquête du *Guardian* sur le stockage massif d’appels palestiniens interceptés. Un service de renseignement qui s’appuie sur un cloud commercial dépend aussi des conditions d’utilisation de son fournisseur.

## 18.3 Mossad : opérations clandestines extérieures

**Ha’Mossad le’Modi’in ule-Tafkidim Meyuhadim** (Institut pour le Renseignement et les Missions Spéciales) est le service de renseignement extérieur israélien. Équivalent approximatif de la CIA américaine ou du SIS britannique.

**Capacités cyber** : le Mossad dispose de capacités cyber intégrées à ses opérations clandestines. Contrairement à l’Unité 8200 (collecte SIGINT de masse), le Mossad conduit des opérations cyber ciblées — souvent combinées avec du HUMINT, des opérations physiques, des sabotages. Son organisation interne n’est pas publique.

**Cas emblématiques** :

- **Stuxnet** : le rôle exact du Mossad n’est pas établi. Une enquête de *de Volkskrant* (2019, complétée en 2024) décrit un ingénieur recruté par le renseignement **néerlandais** pour introduire le code à Natanz, ce qui montre l’importance du renseignement humain dans une opération contre un réseau isolé.
- **Opérations contre le programme nucléaire iranien** : série d’opérations coordonnées (assassinats de scientifiques nucléaires, sabotages physiques et cyber, opérations d’exfiltration de renseignement). L’opération de **vol des archives nucléaires iraniennes** en 2018 (exfiltration physique de centaines de kilos de documents classifiés depuis un entrepôt à Téhéran) a été présentée comme une opération Mossad emblématique.
- **Hizbullah / Hamas** : l’opération des **bipeurs et talkies-walkies piégés** (septembre 2024) n’est pas une cyberattaque : c’est une compromission **physique** de la chaîne d’approvisionnement, par sociétés écrans. Elle rappelle qu’un matériel peut être modifié avant livraison.

## 18.4 Shin Bet : sécurité intérieure

**Shin Bet / Shabak / ISA** (Israel Security Agency) est le service de sécurité intérieure. Mission : contre-espionnage, contre-terrorisme dans les territoires, surveillance intérieure. Dispose de capacités cyber pour la surveillance des menaces envers la sécurité intérieure d’Israël (infiltration des organisations palestiniennes, surveillance des citoyens israéliens soupçonnés de liens avec des menaces).

L’usage par le Shin Bet de capacités cyber domestiques a fait l’objet de débats juridiques et politiques en Israël, notamment lors de la période COVID-19 (usage de capacités cyber pour le traçage de contacts — jugée disproportionnée par certains tribunaux).

## 18.5 INCD : coordination nationale

**Israel National Cyber Directorate** (INCD), créé 2017, est l’agence civile de coordination de la cybersécurité israélienne. Équivalent approximatif de CISA américaine ou de l’ANSSI française.

**Mission** : protection des infrastructures critiques israéliennes, coordination avec le secteur privé, publication d’advisories, gestion des crises cyber majeures. INCD opère un CERT-IL qui coordonne la réponse aux incidents nationaux.

**Rôle** : l’INCD est l’entité qui coordonne les réponses publiques israéliennes aux incidents cyber — publication d’alertes, collaborations avec les secteurs (santé, énergie, transports). Le directorate a un rôle central particulièrement depuis l’intensification des cyberattaques iraniennes post-octobre 2023.

## 18.6 Doctrine de préemption appliquée au cyber

La doctrine israélienne de sécurité nationale — façonnée par l’histoire du pays — inclut traditionnellement un principe de **préemption** : agir avant que les menaces se matérialisent, plutôt que réagir après agression. La **doctrine Begin** (1981) — nommée d’après la frappe israélienne sur le réacteur nucléaire d’Osirak en Irak — codifie l’idée que Israël ne tolère pas que des adversaires régionaux acquièrent des capacités d’armes de destruction massive.

Appliquée au cyber, cette doctrine se traduit par :

- **Action continue plutôt que réactive** : Israël considère le cyberespace comme un espace d’action permanent, pas uniquement une réponse à agression.
- **Ciblage des programmes adverses** : les opérations cyber israéliennes visent souvent à dégrader les capacités adverses en amont — programme nucléaire iranien, capacités du Hezbollah, infrastructures de ciblage du Hamas.
- **Préemption sur les menaces asymétriques** : usage du cyber pour préempter des attentats, des frappes de roquettes, des tentatives d’infiltration.

## 18.7 Stuxnet : la première arme cyber OT

**Stuxnet (2010)** est l’opération cyber israélo-américaine emblématique. Déjà traité au Ch.14 (impact sur l’Iran) et abordé au Ch.21 (OT/ICS). Synthèse pour la dimension israélienne.

**Rôle israélien** : Israël a probablement apporté (selon les reconstructions journalistiques les plus solides, notamment *Confront and Conceal* de David Sanger et *Dark Territory* de Fred Kaplan) l’intelligence précise sur le site de Natanz (HUMINT, connaissance des centrifugeuses IR-1, configuration Siemens), et co-développé certains composants. La répartition exacte reste inconnue. Les États-Unis ont apporté les capacités cyber plus larges (NSA/TAO) et l’autorisation stratégique.

**Impact stratégique pour Israël** : un retard réel mais discuté du programme iranien (Ch.14). Démonstration que le cyber peut produire des effets équivalents à des opérations militaires ciblées, sans les risques politiques d’une frappe conventionnelle sur un pays tiers.

**Conséquences non anticipées** : propagation non contrôlée de Stuxnet, découverte publique (2010), fuite du code et étude par tous les acteurs étatiques — diffusion de l’idée plus que du code. L’Iran a renforcé son programme ; un lien direct avec les outils de Sandworm n’est pas démontré.

**La famille Stuxnet** : Duqu (2011) et Flame (2012), outils d’espionnage apparentés. **Duqu 2.0** (2015) a visé Kaspersky et des hôtels accueillant les négociations nucléaires.

**Predatory Sparrow / Gonjeshke Darande** : se présente comme un groupe hacktiviste opposé au régime iranien. La presse le relie à Israël ; aucune confirmation officielle.

- **2021 et 2023** : paiement en panne dans une grande partie des stations-service iraniennes.
- **Juin 2022** : aciérie de Khouzestan, coulée de métal en fusion filmée. Le groupe affirme avoir attendu l’évacuation des ouvriers.
- **Juin 2025** : données de la banque Sepah détruites, puis environ **90 millions de dollars brûlés** sur la plateforme Nobitex, envoyés à des adresses que personne ne contrôle.[^nobitex] Détruire l’argent plutôt que le voler est un message, pas un gain.

**Guerre de 2026** : la presse a décrit l’usage de caméras de circulation de Téhéran, piratées de longue date, pour suivre les déplacements de responsables. Une caméra municipale est un capteur de renseignement.

## 18.8 Pipeline Unité 8200 → startups → surveillance commerciale

La trajectoire de beaucoup de vétérans Unité 8200 vers la surveillance commerciale mérite un traitement dédié car elle structure une part majeure du marché mondial des PSOA.

**NSO Group** : fondé en 2010 par Niv Carmi, Shalev Hulio et Omri Lavie. Pegasus est devenu le spyware commercial le plus connu. Ventes contrôlées par le **ministère israélien de la Défense** (les exportations de cyber-armes sont considérées comme des exportations d’armement en Israël, nécessitant des licences officielles) — ce qui signifie que le gouvernement israélien approuve la liste des clients étatiques de NSO. Cette structure a des implications géopolitiques : Israël utilise les autorisations NSO comme levier diplomatique (suspension/rétablissement selon les relations).

**Intellexa** : consortium européen avec forte présence israélienne, fondé par Tal Dilian (ancien de l’unité technologique 81). Concurrent direct de NSO ; condamné en première instance à Athènes en février 2026 (Ch.15).

**Candiru** : fondé en 2014 par d’anciens de l’Unité 8200. Spyware desktop.

**Paragon Solutions** : plus récent (2019), fondé par d’anciens de l’Unité 8200. Spyware mobile « Graphite », positionnement plus restrictif que NSO (refus déclaré de vendre à des régimes autoritaires — ). L’affaire italienne de 2025, où des journalistes et militants ont été visés, a mis à mal cette promesse.

**Tensions éthiques** : le marché de la surveillance israélienne a fait l’objet de critiques croissantes (Pegasus Project 2021, usage contre des journalistes et dissidents dans des régimes autoritaires). Les réponses gouvernementales israéliennes ont oscillé entre la défense des entreprises (argumentaire économique et d’influence) et la restriction progressive (suspension de licences pour certains pays après scandales).

## 18.9 NSO / Pegasus : enjeux de gouvernance

**Pegasus** mérite une analyse dédiée comme cas emblématique des enjeux contemporains.

**Capacités techniques** : Pegasus exploite des **0-day iOS et Android** (parfois développés à l’interne, parfois achetés à des brokers). Le malware obtient un accès complet au terminal — messages (y compris messageries chiffrées type Signal, WhatsApp, Telegram lues en post-déchiffrement sur le terminal lui-même), géolocalisation, microphone et caméra activables à distance, extraction de données.

**Clients documentés** : gouvernements de dizaines de pays, incluant des démocraties européennes (Espagne, Hongrie, Pologne), des régimes moins démocratiques (Arabie saoudite, Émirats, Azerbaïdjan, Mexique), et plusieurs régimes autoritaires.

**Usages contestés documentés** :

- **Journalistes** : Jamal Khashoggi (journaliste saoudien dissident, assassiné en 2018 au consulat saoudien d’Istanbul — des traces ont été trouvées sur les téléphones de proches ; NSO conteste tout lien avec le meurtre), Cecilio Pineda (journaliste mexicain assassiné en 2017), des dizaines d’autres documentés par le **Pegasus Project** (consortium de 17 médias coordonnés par Forbidden Stories, 2021).
- **Dissidents** : exilés saoudiens, marocains, azerbaïdjanais, catalans en Espagne, journalistes d’opposition en Pologne.
- **Politiciens** : plusieurs dirigeants européens figuraient sur la liste étudiée par le Pegasus Project. Une présence sur la liste n’est pas une infection prouvée. L’usage par le gouvernement polonais (PiS) contre des opposants a fait scandale en 2022.

**Réponses** :

- **Entity List US** (novembre 2021)[^entity-list-2] : NSO ajouté, restrictions d’accès aux technologies américaines.
- **Justice** : WhatsApp a fait condamner NSO (2024-2025) ; Apple a retiré sa plainte en septembre 2024. Détail au Ch.15.
- **Enquêtes parlementaires** : enquête européenne PEGA (2022-2023) a produit des recommandations pour limiter l’usage des spywares en UE.
- **Difficultés financières de NSO** : sanctions, contentieux, puis rachat par des investisseurs américains en 2025.

## 18.10 Conflit Israël-Hamas post-octobre 2023 : cyber dimension

Le conflit déclenché par l’attaque du Hamas le 7 octobre 2023 a amplifié la dimension cyber des opérations israéliennes et des réponses adverses.

**Cyberopérations israéliennes (peu documentées publiquement pour raisons opérationnelles)** :

- Renseignement sur le Hamas et le Hezbollah, avec des outils d’IA de sélection de cibles dont la fiabilité et la supervision humaine sont très discutées.
- Opérations de disruption contre les infrastructures de communication du Hamas et du Hezbollah.
- Reconnaissance cyber en amont des opérations militaires.

**Cyberopérations adverses** :

- **Iran** : wipers et fuites du MOIS (Agrius, Void Manticore/Handala), automates visés par l’IRGC (Shahid Kaveh), opérations d’influence.
- **Hacktivistes pro-palestiniens / pro-Hamas** : volume massif d’attaques DDoS, défacement, tentatives d’intrusion contre des cibles israéliennes. Sophistication généralement basse.
- **Campagnes d’influence coordonnées** : amplification de narratifs sur les réseaux sociaux, deepfakes ponctuels.

**Cyberespace comme théâtre** : le conflit a illustré comment le cyber est intégré dans un conflit cinétique moderne — pas comme remplaçant du conventionnel, mais comme complément indispensable.

[^entity-list-2]: Département du Commerce, [ajout de NSO et Candiru à l'Entity List](https://www.commerce.gov/news/press-releases/2021/11/commerce-adds-nso-group-and-other-foreign-companies-entity-list), 3 novembre 2021.
[^nobitex]: Elliptic, [Nobitex piraté par un groupe pro-israélien](https://www.elliptic.co/insights/iranian-crypto-exchange-nobitex-hacked-pro-israel-group/), 18 juin 2025.

-----
