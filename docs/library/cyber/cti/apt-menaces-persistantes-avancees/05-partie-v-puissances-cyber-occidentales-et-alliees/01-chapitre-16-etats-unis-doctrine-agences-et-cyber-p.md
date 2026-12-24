---
title: 'Chapitre 16 — États-Unis : doctrine, agences et cyber power'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie V — Puissances cyber occidentales et alliées
  - index.md
---

## 16.1 Vue d’ensemble de l’appareil cyber américain

L’appareil cyber américain est le plus puissant et le plus structuré au monde. Sa caractéristique distinctive est la **séparation institutionnelle** entre plusieurs fonctions qui, dans d’autres pays, sont confondues : le renseignement (NSA, CIA) est séparé de l’action militaire offensive (USCYBERCOM), elle-même séparée du law enforcement (FBI), elle-même séparée de la protection des infrastructures civiles (CISA).

Cette séparation n’est pas parfaite — les fonctions se chevauchent (USCYBERCOM et la NSA partagent un même directeur, le « dual-hat » arrangement), et la coordination est permanente — mais elle structure les missions, les responsabilités, et les cadres juridiques. Elle contraste avec les modèles russe (GRU conduit simultanément espionnage et destruction), chinois (MSS et PLA avec fragmentation et contractors), et iranien (IRGC intègre action et renseignement).

Les quatre piliers de l’appareil cyber américain sont : **USCYBERCOM** (commandement militaire), **NSA** (renseignement SIGINT/cyber), **FBI** (law enforcement cyber), **CISA** (protection des infrastructures critiques). La CIA dispose également de capacités cyber intégrées à ses opérations clandestines, et d’autres agences (DIA, Treasury/OFAC, DOJ) interviennent dans leurs domaines respectifs.

## 16.2 USCYBERCOM : le commandement militaire cyber

**US Cyber Command** (USCYBERCOM) est le combatant command unifié du Département de la Défense chargé des opérations cyber. Annoncé en 2009, opérationnel en 2010 sous STRATCOM, devenu commandement unifié en 2018.

**Mission** : défendre les réseaux du Département de la Défense, soutenir les commandements militaires régionaux et fonctionnels par des opérations cyber, et conduire les opérations cyber militaires offensives autorisées.

**Structure** : USCYBERCOM comprend les **Cyber Mission Forces (CMF)**, environ **6 200 personnes** réparties à l’origine en **133 équipes**, avec un plan d’extension à 147 :

- **Cyber National Mission Teams (CNMT)** : défendent le pays contre les cybermenaces majeures, coordonnent avec les agences civiles.
- **Cyber Combat Mission Teams (CCMT)** : soutiennent les commandements militaires régionaux dans leurs opérations (supporting CENTCOM, INDOPACOM, EUCOM, etc.).
- **Cyber Protection Teams (CPT)** : défendent les réseaux DoD spécifiques.
- **Cyber Support Teams (CST)** : soutien analytique et planning.

**Dual-hat arrangement** : le directeur de la NSA est simultanément commandant d’USCYBERCOM. Cet arrangement, critiqué périodiquement pour les risques de confusion de missions (renseignement vs action militaire), est maintenu : la NSA fournit l’accès technique, USCYBERCOM les autorités d’action. Après le limogeage du général Haugh en avril 2025, le poste est resté sans titulaire confirmé près d’un an ; le général Joshua Rudd l’occupe depuis mars 2026.[^rudd]

**Le commandement est aussi une cible** : en décembre 2026, NBC News a rapporté la compromission de deux de ses réseaux internes par un adversaire étranger. Le Pentagone n’a pas confirmé.

## 16.3 La NSA : renseignement SIGINT et capacités cyber offensives

La **National Security Agency** (NSA) est l’agence de renseignement d’origine électromagnétique des États-Unis. Elle collecte le SIGINT mondial et développe des capacités cyber offensives majeures.

![Vue aérienne du siège de la NSA, deux grands immeubles de verre sombre entourés de parkings](../../../../assets/apt-menaces-persistantes-avancees-nsa-fort-meade.webp)

*Le siège de la NSA, à Fort Meade (Maryland). Image : NSA, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:National_Security_Agency_headquarters,_Fort_Meade,_Maryland.jpg), domaine public.*

**Tailored Access Operations (TAO)**, dont le nom a changé lors de réorganisations internes, est la branche historique de la NSA pour les opérations cyber offensives. TAO développait et déployait des outils d’intrusion pour la collecte de renseignement. Les capacités TAO ont été partiellement révélées par les fuites **Shadow Brokers** (2016-2017), qui ont publié des outils internes dont **EternalBlue** (exploit SMB utilisé ensuite par WannaCry et NotPetya), **DoublePulsar**, **Fuzzbunch**, et d’autres. Ces fuites ont été l’un des événements les plus graves de l’histoire du renseignement américain — des outils offensifs étatiques passés dans le domaine public ont été exploités massivement par des acteurs criminels et étatiques.

**Cybersecurity Directorate** (depuis 2019) : le volet défensif public, avec le *Cybersecurity Collaboration Center* qui travaille avec l’industrie de défense. Selon The Record, l’agence remplace depuis septembre 2026 ses directions par cinq centres de mission (Chine, cybersécurité, IA, soutien aux opérations, renseignement mondial), sans confirmation officielle du détail.

**Opérations documentées** :

- **Stuxnet** (avec Israël, découvert en 2010) : sabotage du programme nucléaire iranien. Attribué par des enquêtes journalistiques solides, jamais reconnu officiellement.
- **Collecte SIGINT mondiale** : révélée par les fuites Snowden (2013) qui ont documenté des programmes comme PRISM, XKeyscore, la collecte massive de métadonnées téléphoniques.

La NSA est également l’une des agences qui publient le plus d’**advisories techniques** de haute qualité en coordination avec CISA et le FBI — une transformation majeure depuis les années 2010, où la NSA partageait peu publiquement ses analyses.

## 16.4 La CIA et ses capacités cyber clandestines

La **Central Intelligence Agency** dispose de capacités cyber intégrées à ses opérations de renseignement humain et clandestines. Le **Center for Cyber Intelligence** (CCI) a été révélé partiellement par les fuites **Vault 7** (2017), où WikiLeaks a publié des documents internes de la CIA documentant des outils d’intrusion pour Windows, macOS, iOS, Android, systèmes IoT, et voitures connectées.

Contrairement à la NSA (collecte SIGINT massive) et USCYBERCOM (opérations militaires), la CIA cible des cas très spécifiques dans le cadre d’opérations clandestines plus larges. Son empreinte publique cyber est volontairement limitée — les capacités révélées par Vault 7 ont conduit à des enquêtes internes et à des arrestations (Joshua Schulte, ancien employé, reconnu coupable en 2022 et condamné à 40 ans de prison en février 2024).

## 16.5 Le FBI : investigation, démantèlement, indictments

Le **Federal Bureau of Investigation** conduit les investigations cyber, les démantèlements d’infrastructure, et les poursuites judiciaires. Son **Cyber Division** coordonne avec les bureaux régionaux qui enquêtent sur les incidents.

Le FBI a acquis un rôle central dans la réponse aux APT via plusieurs fonctions :

- **Investigation des incidents majeurs** : compromission de victimes US, collecte de preuves, coordination avec les cibles.
- **Démantèlements d’infrastructure** : opérations judiciaires de saisie de serveurs, de domaines, de cryptomonnaies. Quelques cas emblématiques : **Emotet** (janvier 2021, coordination Europol), **Hive** (janvier 2023, infiltration et déchiffrement pour les victimes), **Qakbot** (août 2023, « Operation Duck Hunt »), **LockBit** (février 2024, « Operation Cronos » coordonnée NCA/FBI/Europol), **Volt Typhoon KV Botnet** (janvier 2024), **Flax Typhoon Raptor Train** (septembre 2024), **Snake/Turla Medusa** (mai 2023), **PlugX** (janvier 2025), **routeurs détournés par APT28** (avril 2026), **outils d’Integrity Tech** (octobre 2026).
- **Indictments** : mise en accusation formelle d’opérateurs APT étrangers. Les indictments DOJ sont devenus un instrument diplomatique central. Exemples emblématiques : Unit 61398/PLA (2014, 5 officiers chinois), APT10/MSS Tianjin (2018), APT28/GRU (2018, 12 officiers), APT41 (2020, 5 ressortissants chinois), APT40/MSS Hainan (2021, 4 ressortissants), APT31/MSS Hubei (2024, 7 ressortissants, avec sanctions coordonnées).

L’effet des indictments est débattu. La plupart des inculpés ne seront pas jugés, car leur pays ne les extrade pas. Mais ils perdent la liberté de voyager : Xu Yanjun a été arrêté en Belgique (2018) et condamné à 20 ans, Xu Zewei arrêté à Milan (2025) puis extradé. L’effet de **naming and shaming** existe aussi : il réduit la marge de déni plausible, impose un coût diplomatique au sponsor, et fournit à la CTI des faits rares : noms, employeurs, tarifs, horaires, outils. L’effet dissuasif sur l’État, lui, n’est pas démontré.

## 16.6 CISA : protection des infrastructures critiques

**Cybersecurity and Infrastructure Security Agency** (CISA), créée en 2018 au sein du Département de la Sécurité Intérieure (DHS), est l’agence civile de coordination de la cybersécurité aux États-Unis. Elle protège les infrastructures critiques, publie des advisories, coordonne avec le secteur privé et les gouvernements locaux, et conduit des exercices nationaux.

**Publications CISA** : les advisories CISA (souvent conjoints avec NSA, FBI, et alliés Five Eyes) sont devenus une référence mondiale. Les **Joint Cybersecurity Advisories (JCSA)** documentent les TTP d’acteurs étatiques avec un niveau de détail opérationnel exceptionnel. Exemples : advisories Volt Typhoon (2023, 2024), APT40 (2024), Salt Typhoon (2024-2025), et des dizaines d’autres.

**Known Exploited Vulnerabilities (KEV)** : CISA maintient une liste publique des vulnérabilités activement exploitées par les acteurs menaçants. Les agences fédérales doivent les corriger dans des délais imposés par la directive **BOD 26-04** (juin 2026), qui remplace la BOD 22-01 et descend à **trois jours** pour les cas les plus graves.[^bod] Le KEV est utilisé mondialement comme référence de priorisation.

**Shields Up** : posture de vigilance renforcée annoncée par CISA post-invasion ukrainienne (février 2022), recommandations pratiques à toutes les organisations américaines.

**Secure by Design** : initiative CISA pour responsabiliser les éditeurs logiciels (designs sécurisés par défaut, transparence sur les vulnérabilités).

**Une agence affaiblie** : depuis janvier 2025, la CISA a perdu environ un tiers de ses effectifs et n’a pas de directeur confirmé par le Sénat. Ses équipes électorales et une partie de l’aide aux États ont été supprimées ; le CSRB, qui enquêtait sur les grands incidents, n’a plus de membres.[^cisa-effectifs] Ses avis techniques restent une référence, mais un défenseur européen ne doit pas en faire sa **seule** source : suivre aussi le CERT-FR, le NCSC, le BSI et la base européenne EUVD.

## 16.7 Defend Forward et Persistent Engagement

La **doctrine du defend forward / persistent engagement** est l’innovation doctrinale américaine majeure de la décennie 2010-2020. Formulée publiquement par le général Paul Nakasone (directeur NSA et commandant USCYBERCOM de 2018 à 2024) et codifiée dans la **Cyber Strategy du DoD** (2018), elle marque une rupture avec la posture défensive classique.

**Principe** : ne pas attendre l’attaque pour agir, mais **opérer en continu dans les réseaux adverses** pour dégrader leurs capacités, collecter du renseignement tactique, et démontrer une présence dissuasive.

**Concept de « contestation permanente »** : le cyberespace n’est pas un domaine de paix ponctuée d’incidents, mais un domaine de confrontation continue. USCYBERCOM opère quotidiennement dans les réseaux adverses, pas uniquement en réponse à une attaque identifiée.

**Différence avec les doctrines précédentes** : avant defend forward, la doctrine américaine était largement défensive — réagir après compromission, protéger les réseaux nationaux. Defend forward inverse la logique : l’initiative doit être américaine, pas adverse.

**Débats** : la doctrine est critiquée par certains analystes comme favorisant l’escalade (risque d’incidents non désirés), par d’autres comme insuffisamment agressive. Le fait qu’elle soit publique — une doctrine offensive ouvertement assumée — est lui-même une rupture notable avec la tradition de discrétion autour des capacités offensives.

**Où en est la doctrine fin 2026** : la stratégie publiée en mars 2026 met l’offensive en avant et veut inciter le **secteur privé** à perturber les réseaux adverses.[^us-strat] Le cadre juridique de cette participation reste à préciser. Une entreprise européenne n’a, elle, aucun droit à la riposte : pénétrer le système de l’attaquant est une infraction, même en réponse.

## 16.8 Hunt Forward : les opérations en territoire allié

Le concept de **Hunt Forward Operations (HFO)** est dérivé de defend forward. Il consiste à déployer des équipes USCYBERCOM **dans les réseaux de pays alliés** pour détecter des menaces que les alliés n’ont pas les moyens de détecter seuls.

**Principe** : l’équipe USCYBERCOM arrive chez l’allié à l’invitation de ce dernier, avec un cadre juridique et opérationnel négocié. Elle opère sur les réseaux de l’allié (sensor placement, chasse aux menaces, analyse), partage les résultats avec l’allié et rentre aux États-Unis avec l’expérience et les IoC collectés. Bénéfice croisé : l’allié gagne en sécurité, les États-Unis gagnent en connaissance des TTP adverses observées dans des environnements variés.

**Opérations documentées** :

- **Ukraine** : équipes présentes à partir de 2018, puis de décembre 2021 à la veille de l’invasion ; le soutien s’est ensuite poursuivi **à distance**. Retour d’expérience direct sur les TTP russes (Sandworm, APT28, Gamaredon, Unit 29155). Pour les Ukrainiens : détection renforcée. Pour les Américains : connaissance de terrain des TTP russes qui alimente ensuite les défenses des autres alliés.
- **Europe de l’Est** : Estonie, Lettonie, Lituanie, Croatie, Macédoine du Nord, Monténégro, Albanie après l’attaque iranienne de 2022.
- **Autres alliés** : déployments documentés également dans des pays non européens.

USCYBERCOM annonce plus de **cent déploiements** dans plus de 30 pays, dont une vingtaine de missions au moins pour la seule année 2025.[^rudd-2026] Ce sont aussi des opérations de **collecte** : l’hôte doit accepter qu’un allié voie son réseau.

## 16.9 Opérations documentées majeures

**Stuxnet (découvert en 2010)** : sabotage du programme nucléaire iranien à Natanz, attribué aux États-Unis et à Israël. Détaillé au Ch.14, Ch.18, Ch.21.

**Démantèlement d’Emotet (janvier 2021)** : opération coordonnée FBI/Europol/Eurojust qui a saisi l’infrastructure d’Emotet (l’un des plus grands botnets et loaders criminels du monde). Emotet s’est partiellement reconstitué en 2021-2022 mais n’a jamais retrouvé son niveau précédent.

**Démantèlement de Qakbot (août 2023)** : « Operation Duck Hunt », FBI et partenaires internationaux. Le FBI a exploité le protocole de contrôle de Qakbot pour désinstaller le malware d’un parc de plus de 700 000 machines infectées — opération offensive law enforcement sur le modèle de Medusa/Snake.

**Opération Medusa / Snake (mai 2023)** : neutralisation de l’implant Snake (Turla) sur les machines infectées via un outil développé par le FBI, exploitant des fonctionnalités du malware lui-même. Détaillé au Ch.6.

**Démantèlement LockBit (février 2024)** : Operation Cronos, NCA britannique en lead avec FBI et Europol.[^lockbit] Saisie de l’infrastructure, publication de contenus moqueurs sur le site .onion de LockBit (ironie retournée — les forces de l’ordre ont utilisé l’interface du groupe pour afficher des messages à leur encontre), arrestations, offre gratuite de déchiffreur.

**Démantèlement KV Botnet Volt Typhoon (janvier 2024)** : neutralisation du botnet de routeurs Cisco RV/NetGear compromis utilisé par Volt Typhoon comme infrastructure C2.

**Démantèlement Raptor Train Flax Typhoon (septembre 2024)** : neutralisation du botnet de 260 000+ dispositifs IoT compromis opéré par Flax Typhoon.[^flax-2]

**Caracas (3 janvier 2026)** : pendant le raid qui a capturé Nicolás Maduro, une partie de la capitale a perdu l’électricité et l’accès à Internet. Le chef d’état-major américain a parlé d’effets « superposés » avec Cyber Command ; le *New York Times* cite des responsables confirmant une intrusion contre le réseau électrique et les radars. **Ni le Pentagone ni Cyber Command n’ont confirmé** que la panne était cyber.[^caracas] Des frappes et un réseau vétuste suffisent aussi à l’expliquer. Si le fait est avéré, c’est le premier cas connu où une démocratie coupe le courant par ce moyen en appui d’une opération militaire.

## 16.10 Le droit et les sanctions comme instruments

Les États-Unis ont **instrumentalisé le droit** comme réponse aux cybermenaces étatiques d’une manière qu’aucun autre pays n’a égalée en ampleur.

**Indictments DOJ** (section 16.5) : mise en accusation formelle d’opérateurs APT étrangers, effet de naming and shaming.

**Sanctions OFAC** : le Département du Trésor peut désigner des personnes, entités, et adresses crypto comme « Specially Designated Nationals » (SDN), interdisant aux entités américaines tout commerce avec elles. La sanction de **Tornado Cash** (août 2022) a été un précédent majeur — première sanction d’un smart contract dans l’histoire. Une cour d’appel fédérale l’a jugée illégale en novembre 2024 et le Trésor l’a [levée le 21 mars 2025](https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions). Les sanctions OFAC ont ciblé des opérateurs APT nommés, des contractors (Integrity Technology Group — chinois, sanctionné janvier 2025), des entités PSOA (Intellexa, 2024), et des adresses crypto utilisées pour le blanchiment nord-coréen.

**Entity List du Commerce** : liste d’entités interdites d’accès aux technologies américaines. Usage étendu contre Huawei (2019), ZTE, plusieurs fournisseurs de surveillance chinois (Hikvision, Dahua), NSO, Candiru, Intellexa.

**Executive Orders** : **EO 14028** (mai 2021, Biden — « Improving the Nation’s Cybersecurity ») a restructuré la réponse fédérale au cyber suite à SolarWinds.[^eo-14028] **EO sur les spywares commerciaux** (mars 2023) restreint l’acquisition de spywares commerciaux par le gouvernement fédéral américain.[^eo-14093] L’**EO 14306** (juin 2025) a allégé une partie des exigences imposées aux fournisseurs de logiciels par l’administration précédente.

## 16.11 Particularités doctrinales vs les autres blocs

Synthèse comparative des spécificités américaines :

- **Séparation institutionnelle** : renseignement (NSA, CIA), militaire (USCYBERCOM), law enforcement (FBI), protection civile (CISA) sont distincts. Modèle atypique — la Russie, la Chine, l’Iran intègrent davantage ces fonctions.
- **Usage massif du droit** : indictments, sanctions, Entity List, Executive Orders. Aucun autre pays ne le fait à cette échelle, même si l’UE et le Royaume-Uni s’en rapprochent depuis 2026.
- **Publicité des attributions** : les États-Unis communiquent publiquement sur les attributions avec un niveau de détail élevé, sur leurs adversaires et non sur leurs propres opérations. Advisory techniques (NSA/CISA/FBI), rapports annuels, déclarations officielles.
- **Defend forward / hunt forward** : doctrine d’initiative plutôt que de réaction, opérations ouvertement assumées dans les réseaux adverses et alliés.
- **Coordination Five Eyes** : partage de renseignement et d’attribution avec UK, Canada, Australie, Nouvelle-Zélande (Ch.17).
- **Contrôle démocratique et judiciaire** : les opérations cyber américaines sont encadrées par des autorités légales (Title 10 pour le militaire, Title 50 pour le renseignement), des supervisions congressionnelles (Senate Intelligence Committee, House Intelligence Committee), et des contrôles judiciaires (FISA Court pour certaines collectes). Ces mécanismes ne sont pas parfaits mais distinguent le modèle américain de celui d’autres grandes puissances cyber.

Pour l’analyste : face à une activité attribuée aux États-Unis, les considérations différent de celles sur les autres acteurs — question de l’autorité légale invoquée, cadre de commandement (Title 10 vs Title 50), probabilité d’attribution publique à terme, possibilité de réponse diplomatique publique.

[^lockbit]: National Crime Agency, [opération contre LockBit](https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group), 20 février 2024.
[^flax-2]: FBI et partenaires, [botnet lié à Integrity Technology Group](https://www.ic3.gov/CSA/2024/240918.pdf), 18 septembre 2024 : plus de 260 000 appareils en juin 2024.
[^eo-14028]: [Executive Order 14028](https://www.federalregister.gov/documents/2021/05/17/2021-10460/improving-the-nations-cybersecurity), *Improving the Nation's Cybersecurity*, 12 mai 2021.
[^eo-14093]: [Executive Order 14093](https://www.federalregister.gov/documents/2023/03/30/2023-06730/prohibition-on-use-by-the-united-states-government-of-commercial-spyware-that-poses-risks-to) sur les spywares commerciaux, 27 mars 2023.
[^rudd]: DefenseScoop, [le Sénat confirme le général Rudd](https://defensescoop.com/2026/03/10/gen-rudd-cyber-command-commander-nsa-director/), 10 mars 2026.
[^bod]: Tenable, [ce que change la BOD 26-04](https://www.tenable.com/blog/cisa-bod-26-04-FAQ-vulnerability-remediation-impact), juin 2026.
[^cisa-effectifs]: Nextgov, [l'agence interrogée sur ses réductions d'effectifs](https://www.nextgov.com/cybersecurity/2026/01/democrats-press-cisas-acting-chief-over-major-staffing-cuts/410841/), janvier 2026 ; Lawfare, [quel avenir pour le CSRB ?](https://www.lawfaremedia.org/article/what-s-next-for-the-cyber-safety-review-board).
[^us-strat]: Maison-Blanche, [stratégie cyber de mars 2026](https://www.whitehouse.gov/wp-content/uploads/2026/03/President-Trumps-Cyber-Strategy-for-America.pdf).
[^rudd-2026]: USCYBERCOM, [déclaration du général Rudd au Sénat](https://www.cybercom.mil/Media/News/Article/4509631/posture-statement-of-general-joshua-m-rudd/), avril 2026.
[^caracas]: RUSI, [l'ambiguïté du rôle cyber dans le raid contre Maduro](https://www.rusi.org/explore-our-research/publications/commentary/layered-ambiguity-us-cyber-capabilities-raid-extract-maduro-venezuela), janvier 2026 ; Axios, [les signes d'une coupure assistée par le cyber](https://www.axios.com/2026/01/08/venezuela-maduro-raid-blackout-cyber-operation).

-----
