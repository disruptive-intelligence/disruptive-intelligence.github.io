---
title: 'Chapitre 13 — Iran : contexte, doctrine et groupes APT'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie IV — DPRK, Iran et autres acteurs
  - index.md
---

## 13.1 Priorités iraniennes et doctrine cyber

Les cyberopérations iraniennes s’inscrivent dans une configuration stratégique définie par plusieurs axes.

**Rivalité régionale** : tensions permanentes avec Israël (rivalité existentielle), Arabie saoudite et monarchies du Golfe (rivalité sunnite/chiite + géopolitique). Le cyber est un levier asymétrique pour un pays qui n’égale pas les capacités militaires de ses rivaux.

**Surveillance interne et diaspora** : répression politique contre la dissidence interne et surveillance des opposants à l’étranger (notamment post-Mahsa Amini 2022 et la vague de protestations « Femme Vie Liberté »).

**Sabotage ponctuel** : l’Iran est l’un des rares États à utiliser occasionnellement le **cyber destructif ouvert** (wipers), en réponse à des événements perçus comme des agressions (Stuxnet 2010 a catalysé cette trajectoire).

**Opérations d’influence** : promotion du récit iranien dans les conflits régionaux (Yémen, Liban, Syrie, Irak), influence sur les communautés chiites internationales.

**Contournement de sanctions** : l’Iran subit des sanctions sévères depuis 1979 (renforcées à plusieurs reprises). Le cyber peut servir à contourner certaines sanctions (vol financier, exfiltration de technologies).

**Doctrine** : le cyber iranien est un **levier asymétrique**. Moins sophistiqué que les acteurs de pointe (US, Israël, Russie, Chine), il compense par une grande activité, une acceptation du destructif, et une capacité à causer des dommages à des cibles plus puissantes.

**Le tournant 2025-2026** : guerre de juin 2025 avec Israël, puis conflit ouvert avec les États-Unis et Israël à partir de fin février 2026. Effets observés par les éditeurs :

- **Baisse** momentanée des groupes d’espionnage classiques, liée notamment à la coupure d’Internet en Iran.
- **Hausse** des opérations de sabotage et d’intimidation sous façade hacktiviste.
- **Élargissement** géographique : entreprises américaines, puis distribution alimentaire **française** en octobre 2026.

## 13.2 Structure : MOIS vs IRGC

L’appareil cyber iranien est structuré autour de deux pôles institutionnels distincts qui ont des cultures et des missions différentes.

**MOIS / VAJA** (Ministry of Intelligence and Security — وزارت اطلاعات) est le renseignement civil. Institution relativement classique (comparable à un ministère de l’intérieur étendu), conduit l’espionnage extérieur et le contre-espionnage intérieur. Les groupes APT associés au MOIS font surtout de l’**espionnage** (OilRig, MuddyWater), mais aussi de la **destruction** (Agrius, Void Manticore). Le raccourci « MOIS = renseignement, IRGC = sabotage » est donc faux.

**IRGC / Sepah** (Islamic Revolutionary Guard Corps — سپاه پاسداران انقلاب اسلامی) est le corps des Gardiens de la Révolution. Force militaire parallèle à l’armée régulière, avec des missions idéologiques et révolutionnaires. Conduit les opérations à l’étranger (Quds Force), gère une partie de l’économie iranienne, et a des branches cyber importantes. Les groupes APT associés à l’IRGC tendent à être plus **agressifs**, **idéologiques**, avec une forte composante de surveillance des opposants et des personnalités cibles.

Distinguer les deux aide à anticiper la suite, mais aucun critère isolé ne suffit : les cibles se recoupent et plusieurs groupes travaillent par des sociétés prestataires.

**L’IRGC a une branche cyber structurée** : IRGC Intelligence Organization (IRGC-IO), qui supervise APT42 notamment. L’autre pôle est le **commandement cyber-électronique (IRGC-CEC)**, dont dépendent les unités **Shahid Kaveh** (automates industriels, connue sous l’avatar CyberAv3ngers) et **Shahid Shoostari** (influence, société Emennet Pasargad).

## 13.3 APT33 / Peach Sandstorm (IRGC)

**Mission** : espionnage industriel sur l’énergie, l’aérospatial, la pétrochimie. Cibles privilégiées : entreprises énergétiques du Golfe, sous-traitants aérospatiaux américains et européens, industries pétrochimiques saoudiennes (en cohérence avec la rivalité régionale).

**TTP signature** :

- **Password spraying massif** : APT33 est l’un des acteurs les plus connus pour le password spraying à grande échelle sur Azure AD/M365. Volumes gigantesques, faible taux de succès par tentative mais volume global efficace.
- **Malware custom** : backdoors comme **DropShot** (dropper), **StoneDrill** (wiper apparenté à Shamoon), **TurnedUp** (backdoor).
- **Spear-phishing** sur employés cibles.

**Campagnes** :

- Ciblage de l’industrie aérospatiale US (Boeing, sous-traitants) — documenté par FireEye en 2017.[^apt33]
- Ciblage énergie Golfe (Saudi Aramco, autres) — continu.
- Campagnes 2023-2024 documentées par Microsoft (Peach Sandstorm).[^peach]

**Lien suspecté avec Shamoon** (Ch.14) : certains analystes ont établi des liens entre APT33 et les opérations Shamoon — ce qui placerait APT33 au croisement de l’espionnage et du destructif. Attribution non consolidée. Microsoft a décrit ensuite FalseFont (2023) et Tickler (2024), ce dernier piloté depuis des abonnements Azure créés avec des comptes étudiants compromis.

## 13.4 APT34 / OilRig / Hazel Sandstorm (MOIS)

**Mission** : espionnage régional au service du MOIS. Cibles : gouvernements du Moyen-Orient (Golfe, Liban, Israël), finance régionale, énergie, télécommunications.

**TTP signature** :

- **DNS tunneling** : APT34 a historiquement été l’un des groupes qui ont le plus massivement utilisé le DNS tunneling comme canal C2.
- **Webshells** : déploiement massif sur serveurs web compromis.
- **Credential harvesting** : fausses pages de login, spearphishing avec emails contextualisés.
- **Malware** : **QUADAGENT**, **OopsIE**, **Helminth**, **ISMAgent**.

**Leak 2019** : en mars-avril 2019, un leak anonyme sur Telegram (canal « Lab Dookhtegan » — « labo cousu ») a publié des **outils APT34, des données de victimes, et des noms d’opérateurs**. Le leak a exposé l’infrastructure du groupe et plusieurs de ses techniques. L’origine reste inconnue. Le même canal a revendiqué en 2025 la coupure des communications de plus de cent navires iraniens.

**Détournement par Turla** : comme mentionné au Ch.6, Turla a été documenté pour avoir utilisé l’infrastructure APT34 pour ses propres opérations — démonstration de l’instabilité relative de l’OPSEC APT34.

## 13.5 APT35 / Charming Kitten / Mint Sandstorm (IRGC)

**Mission** : **social engineering ultra-ciblé**. Cibles : chercheurs spécialisés sur l’Iran et le Moyen-Orient, dissidents politiques iraniens à l’étranger, journalistes, universitaires, cadres d’ONG, responsables politiques.

**TTP signature** : ingénierie sociale patiente et personnalisée.

- **Faux profils LinkedIn** complets de « collègues » ou « recruteurs » avec des mois d’activité pour construire la crédibilité.
- **Impersonation de journalistes** : création de faux profils imitant des journalistes réels de médias respectés, pour approcher des cibles (« je voudrais vous interviewer pour mon article »).
- **Impersonation d’universitaires** : faux chercheurs invitant la cible à une conférence, un panel, ou une publication.
- **Malware léger** : backdoors minimales, souvent déployés via documents Office après établissement de confiance.
- **Phishing OAuth** : fausses applications OAuth imitant Google, Microsoft pour obtenir des accès persistants.

**Particularité** : APT35 investit massivement dans la **construction relationnelle** avant l’attaque. Certaines campagnes impliquent des **mois de conversation légitime** avec la cible avant le moindre élément malveillant. En 2025-2026, ses messages sont rédigés avec l’aide d’IA et ses pages imitent des salons Google Meet, avec capture du second facteur en temps réel.

**Campagnes documentées** :

- **Ciblage de journalistes et universitaires spécialisés sur l’Iran** : continu depuis 2015+.
- **Campagnes présidentielles américaines** : tentatives en 2019-2020, puis **intrusion réussie** dans la campagne Trump en 2024, avec envoi des documents à la presse et à l’entourage de Biden. Trois membres de l’IRGC inculpés en septembre 2024 ; cette dernière opération relève plutôt d’APT42.
- **Opérations post-Mahsa Amini (2022-2023)** : ciblage intensif de dissidents à l’étranger, de journalistes couvrant les protestations.
- **Fuite de documents internes** (automne 2025) : rapports d’activité, listes de personnel et présences publiés en ligne, montrant une administration avec objectifs chiffrés.

## 13.6 APT42 / Calanque / Educated Manticore (IRGC-IO)

**Mission** : surveillance ciblée au service de l’IRGC Intelligence Organization. Cibles : opposants politiques iraniens, membres de la diaspora iranienne, personnalités considérées comme menaces par l’IRGC.

**TTP signature** : similaire à APT35 (social engineering, credential harvesting) avec une orientation plus spécifiquement sécuritaire. Surveillance mobile (Android), capture de communications.

**Distinction avec APT35** : les frontières sont parfois floues. Certains analystes considèrent APT42 comme un sous-groupe d’APT35. **CALANQUE** est le nom donné par Google ; Microsoft regroupe les deux sous **Mint Sandstorm**. Un rapport qui dit « APT35 » peut donc parler d’APT42.

## 13.7 MuddyWater / Mango Sandstorm (MOIS)

**Mission** : ciblage régional et international — gouvernements, télécoms, énergie. MuddyWater est l’un des groupes iraniens les plus actifs en volume.

**TTP signature** :

- **PowerShell obfusqué massivement** : MuddyWater a fait du PowerShell obfusqué sa marque de fabrique — scripts lourdement encodés, plusieurs couches d’évasion.
- **Outils d’administration légitimes** : Atera, ScreenConnect, SimpleHelp, Syncro, installés après un courriel envoyé depuis une boîte réellement compromise. Rien n’est malveillant dans le binaire : seule compte la question « cet outil est-il autorisé ici ? ».
- **Outils libres puis code propre** : PSEmpire et Metasploit au début ; depuis 2024, implants maison (BugSleep, Phoenix) et chargeurs en Rust ou Go.
- **Spear-phishing** avec documents Office contenant des macros.

**Cibles** : Moyen-Orient, Asie centrale, Asie du Sud, Europe dans une moindre mesure.

## 13.8 Scarred Manticore (MOIS, Check Point 2023)

**Attribution** : MOIS, identifié publiquement par Check Point en 2023.[^scarred]

**Mission** : espionnage gouvernemental de haut niveau au Moyen-Orient.

**TTP signature** : outillage **plus sophistiqué** que MuddyWater ou OilRig — le cadre **LIONTAIL** s’appuie sur un pilote Windows légitime (`HTTP.sys`) pour écouter en mémoire sur un serveur web, sans webshell sur disque. Il ouvre aussi la porte à un autre groupe : ses accès sont **transmis** à Void Manticore pour la destruction.

**Campagne récente** : compromission de longue durée (18+ mois) d’organisations gouvernementales au Moyen-Orient.

## 13.9 Agrius — wipers sous fausse bannière hacktiviste

**Attribution** : **MOIS**, selon les autorités américaines et israéliennes. Noms : Pink Sandstorm, Agonizing Serpens.

**Particularité** : Agrius déploie des **wipers** (**Apostle**, **DEADWOOD**, **Moneybird**) généralement **masqués en ransomware**. Les victimes reçoivent une demande de rançon, mais il n’y a pas de mécanisme de déchiffrement réel — c’est un destructif pur. Façade associée : « Black Shadow ». **Moses Staff** est un acteur distinct, rattaché à l’IRGC.

**Cibles** : Israël principalement, avec quelques extensions régionales.

**Implication** : Agrius illustre une caractéristique de l’écosystème iranien — l’acceptation des opérations destructives et l’utilisation de fausses bannières pour maintenir un déni plausible, tout en signalant aux audiences cibles (en Iran, dans l’« axe de la résistance ») la capacité de frapper.

## 13.10 Les acteurs qui comptent depuis 2023

**Void Manticore / Storm-0842 / Red Sandstorm (MOIS)** : le spécialiste de la destruction. Façades : *Homeland Justice* contre l’Albanie, *Karma* puis **Handala** contre Israël et les États-Unis. En mars 2026, la justice américaine a saisi quatre domaines et décrit ces façades comme des opérations psychologiques du MOIS.[^handala]

- **Méthode** : comptes d’administration, RDP, scripts, suppression manuelle, outils de gestion du parc. Très peu de code.
- **Stryker (11 mars 2026)** : des dizaines de milliers de postes effacés dans le monde **sans logiciel malveillant**, par un compte administrateur et la fonction d’effacement d’Intune.[^stryker] L’outil de gestion est devenu l’arme.
- **Contre-mesure** : imposer l’approbation par un second administrateur (*Multi Admin Approval*) pour les effacements, limiter leur nombre par heure, réserver ces rôles à des postes dédiés.

**Shahid Kaveh / CyberAv3ngers (IRGC-CEC)** : le spécialiste des automates exposés.

- **2023** : automates Unitronics, mot de passe par défaut, eau américaine.
- **2024** : **IOCONTROL**, implant Linux pour équipements industriels et objets connectés, piloté en MQTT.
- **2026** : automates Rockwell aux États-Unis, avec dépôt de projets malveillants (Ch.21).
- **11-12 octobre 2026, France** : contrôleurs de froid d’environ **700 supermarchés** déréglés, au moins 15 départs de feu. Attribution officielle française le 9 novembre, sanctions de l’UE le 14 décembre.[^cti009][^ue-iran] Téhéran nie.

**Shahid Shoostari / Emennet Pasargad / Cotton Sandstorm (IRGC-CEC)** : piratage au service de l’influence. Base d’abonnés de *Charlie Hebdo* (2023), panneaux d’affichage autour des Jeux de Paris 2024, ingérence dans l’élection américaine de 2020.

**UNC1549 / Nimbus Manticore / Subtle Snail (IRGC)** : espionnage de l’aéronautique, de la défense et des télécoms, y compris en Europe. Faux sites de recrutement et accès par les bureaux virtuels de prestataires.

**Pioneer Kitten / Lemon Sandstorm** : exploite des VPN et **revend l’accès** à des affiliés de rançongiciels, probablement à l’insu de son commanditaire selon le FBI (août 2024).

[^apt33]: Mandiant, [APT33](https://cloud.google.com/blog/topics/threat-intelligence/apt33-insights-into-iranian-cyber-espionage), septembre 2017.
[^peach]: Microsoft, [Peach Sandstorm](https://www.microsoft.com/en-us/security/blog/2023/09/14/peach-sandstorm-password-spray-campaigns-enable-intelligence-collection-at-high-value-targets/), 14 septembre 2023.
[^scarred]: Check Point Research, [Scarred Manticore](https://research.checkpoint.com/2023/from-albania-to-the-middle-east-the-scarred-manticore-is-listening/), 2023.
[^handala]: Département de la Justice, [des opérations psychologiques iraniennes perturbées](https://www.justice.gov/opa/pr/justice-department-disrupts-iranian-cyber-enabled-psychological-operations), 19 mars 2026.
[^stryker]: Forrester, [les leçons de l'attaque contre Stryker](https://www.forrester.com/blogs/the-stryker-attack-enterprise-resiliency-plans-cant-ignore-uem), mars 2026.
[^cti009]: C4 / CERT-FR, [attaque contre des équipements frigorifiques en France](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-009/), CERTFR-2026-CTI-009, 9 novembre 2026 ; [déclaration du ministère](https://www.diplomatie.gouv.fr/en/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france).
[^ue-iran]: Infosecurity Magazine, [l'UE sanctionne l'unité iranienne](https://www.infosecurity-magazine.com/news/eu-sanctions-iranian-fridge/), décembre 2026.

-----
