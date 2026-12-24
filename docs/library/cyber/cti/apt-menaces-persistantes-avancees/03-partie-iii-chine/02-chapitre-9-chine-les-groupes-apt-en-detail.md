---
title: 'Chapitre 9 — Chine : les groupes APT en détail'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie III — Chine
  - index.md
---

Ce chapitre approfondit le profil des groupes APT chinois les plus importants. Chaque profil couvre mission, TTP signature, campagnes emblématiques.

## 9.1 APT41 / Winnti / Barium / Brass Typhoon

**Attribution** : services d’État chinois, probablement MSS. Indictments du DOJ rendus publics en septembre 2020 : 5 ressortissants chinois nommés, dont l’un se vantait de liens avec le MSS, et 2 complices malaisiens.[^apt41-doj]

**Particularité historique** : **la double casquette espionnage étatique et cybercrime personnel**. APT41 mène des opérations d’espionnage validées par l’État chinois **et simultanément** des opérations cybercriminelles personnelles (ciblage de l’industrie du jeu vidéo pour voler de la monnaie virtuelle, ransomware opportuniste, fraude). Cette double activité reflète probablement une tolérance étatique.

**Mission étatique** : espionnage industriel (santé, télécoms, high-tech, défense), ciblage politique, reconnaissance géopolitique.

**TTP signature** :

- **Supply chain compromise** massif : **CCleaner** (2017, 2,27 millions de machines infectées), **ASUS LiveUpdate** (opération ShadowHammer, 2018-2019), divers sites.
- **Exploitation rapide de vulnérabilités** : APT41 exploite des CVE dans les heures ou jours suivant publication, notamment sur Citrix, Microsoft Exchange, Pulse Secure, F5.
- **Rootkits et bootkits** : MoonBounce (implant UEFI, 2022), BlackX (bootkit dérivé de BlackLotus, début 2026), famille Winnti (implant Windows/Linux, la signature), PipeMon, Crosswalk.
- **Mouvement latéral** : RDP, SMB, Impacket, Mimikatz.

**Campagnes majeures** :

- **Opérations supply chain CCleaner et ASUS** : infection massive initiale, ciblage sélectif en phase 2.
- **Ciblage sanitaire COVID-19** (2020) : exfiltration de recherche vaccin.
- **Opérations contre l’industrie du jeu vidéo** : ciblage d’éditeurs asiatiques.
- **Indictment 2020** : 5 ressortissants nommés, responsables d’opérations contre 100+ victimes dans multiple pays.
- **KEYPLUG, Google Agenda** (2025) : événements d’agenda utilisés comme canal de commande (TOUGHPROGRESS).
- **Diplomatie d’Asie centrale** (2026) : BlackX contourne Secure Boot avec une faille de 2022 et neutralise la sécurité avant le démarrage de Windows. Attribution de Kaspersky, confiance **moyenne**. Leçon : installer le correctif ne suffit pas tant que la liste de révocation Secure Boot n’est pas appliquée.

## 9.2 APT40 / Leviathan / TA423 (MSS Hainan)

**Attribution** : MSS Hainan State Security Department, publiquement établie par l’indictment DOJ de juillet 2021 (4 ressortissants chinois nommés, société écran Hainan Xiandun Technology Development).[^apt40-doj]

**Mission** : ciblage maritime, naval, et Five Eyes. Priorités : domaine maritime (ports, chantiers navals, industrie maritime), universités spécialisées en technologies navales, recherche sous-marine, équipementiers militaires alliés.

**TTP signature** (avis conjoint de huit pays, juillet 2024) :

- **Exploitation très rapide de failles publiques** : preuve de concept adaptée en quelques heures ou jours. L’avis cite Log4j (CVE-2021-44228), Confluence (CVE-2021-26084) et Exchange (CVE-2021-31207, CVE-2021-34473, CVE-2021-34523), y compris des années après le correctif.
- **Relais domestiques** : routeurs de particuliers en fin de vie, comme beaucoup d’acteurs chinois.
- **Web shells** : déploiement systématique (China Chopper notamment) pour la persistance.
- **Scripts PowerShell et LotL**.
- **Mouvement latéral** : Impacket, WMI, PsExec.
- **Exfiltration via cloud storage** (MEGA, OneDrive).

**Campagnes majeures** : ciblage maritime et naval (2013-présent) sur universités australiennes, canadiennes, américaines spécialisées maritime ; opérations contre les élections cambodgiennes (2018) ; institutions du Pacifique et parlement néo-zélandais (compromission de 2021, attribuée en 2024).

## 9.3 APT10 / Stone Panda / Red Apollo (MSS Tianjin)

**Attribution** : MSS Tianjin Bureau, établie publiquement par l’indictment DOJ de décembre 2018 (2 ressortissants chinois nommés).[^apt10-doj]

**Mission** : espionnage industriel massif, avec ciblage particulier des **MSP** (Managed Service Providers) pour atteindre leurs clients finaux.

**TTP signature** :

- **Opération Cloud Hopper** (2014-2018, détaillée au Ch.10) : compromission de grands MSP mondiaux pour pivoter vers leurs clients — multiplication du scope d’une seule compromission par des centaines de clients accessibles.
- **Spear-phishing** ciblé avec macros Office.
- **Malware custom** : HAYMAKER, PlugX (partagé avec d’autres APT chinoises), Redleaves, ChChes, UPPERCUT.
- **Living off the Land** et web shells.

**Campagnes majeures** :

- **Opération Cloud Hopper** : compromission de plusieurs grands MSP internationaux (IBM, HPE notamment) entre 2014 et 2018, pivot vers les clients des MSP. Un des cas emblématiques de compromission supply chain via prestataire. Documenté par PwC et BAE Systems (2017).
- **Ciblage industriel** : aéronautique, ingénierie, pharmaceutique, énergie dans de multiples pays.

**Évolution** : le nom APT10 s’efface après l’inculpation de 2018, mais l’activité continue sous d’autres étiquettes, dont **MirrorFace / Earth Kasha**, très active contre le Japon.

## 9.4 APT31 / Judgment Panda / Zirconium

**Attribution** : MSS, établie par indictments DOJ (mars 2024) et actions UK (mars 2024). 7 ressortissants chinois nommés, association explicite au MSS Hubei State Security Department.[^apt31]

**Mission** : espionnage politique ciblé. Cibles particulières : parlementaires, opposants politiques, journalistes critiques, entreprises de défense et aérospatiales.

**TTP signature** :

- **Spear-phishing** très ciblé avec emails de suivi et escalade sociale.
- **Exploitation de vulnérabilités Exchange** (notamment lors de la vague ProxyLogon 2021).
- **Relais domestiques** : routeurs de particuliers, décrits par l’ANSSI dès 2021 lors d’une vaste campagne contre des entités françaises.

**Campagnes majeures** :

- **Ciblage parlementaires UK** : en 2024, le UK a publiquement attribué à APT31 des ciblages de parlementaires britanniques critiques de la Chine (incluant des membres de l’Inter-Parliamentary Alliance on China — IPAC).
- **Ciblage US** : campagnes similaires documentées contre des parlementaires et décideurs US.
- **Ministère tchèque des Affaires étrangères** : réseau non classifié compromis depuis au moins 2022. Prague l’a attribué publiquement à APT31 en mai 2025, avec le soutien de l’UE et de l’OTAN.[^apt31-cz]

**À ne pas confondre** : le piratage de la **Commission électorale britannique** (2021-2022) a été annoncé le même jour que les accusations contre APT31, mais Londres l’attribue à une « entité affiliée à l’État chinois » sans la nommer.

**Impact** : les indictments 2024 ont été accompagnés de **sanctions coordonnées** (US, UK, NZ) contre les personnes nommées et l’entreprise écran associée (Wuhan Xiaoruizhi Science and Technology). Démonstration de la coopération diplomatique renforcée dans la réponse aux APT chinois.

## 9.5 Volt Typhoon

**Attribution** : PRC state-sponsored, probablement PLA ou affilié. Advisory conjoint NSA/CISA/FBI + Five Eyes (mai 2023, réitéré 2024).[^volt] Les agences parlent d’un acteur étatique sans nommer d’unité. Aucune inculpation publique connue au 23 décembre 2026.

**Mission** : **pré-positionnement dans les infrastructures critiques américaines et du Pacifique**. Ni espionnage économique, ni destruction constatée. Mais l’idée d’un groupe qui « n’exfiltre rien » est fausse : l’avis de février 2024 décrit le vol de bases Active Directory (`NTDS.dit`) et de documents sur les systèmes industriels, dont des schémas. C’est du renseignement utile au sabotage.

**Cibles documentées** : opérateurs de télécommunications, fournisseurs d’énergie électrique, systèmes d’eau, infrastructures de transport aux États-Unis et dans les territoires du Pacifique (Guam est particulièrement ciblée — point stratégique en cas de conflit Taïwan).

![Étapes typiques de Volt Typhoon : reconnaissance, accès initial, mouvement latéral, impact potentiel](../../../../assets/apt-menaces-persistantes-avancees-volt-typhoon-activite.webp)

*Une intrusion typique de Volt Typhoon : une application exposée, de vrais identifiants, l’annuaire copié, puis une position gardée près des systèmes industriels. Figure : CISA, NSA, FBI et partenaires, [avis AA24-038A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a), figure 1 (recadrée).*

**TTP signature** — le profil Volt Typhoon est **extrême dans sa pureté opérationnelle** :

- **Exploitation d’appliances edge** : pare-feu et VPN (Fortinet, Ivanti, Citrix, Cisco), avec des failles connues ou **inédites** : Versa Director (CVE-2024-39717) dès 2024, puis N-able N-central, Cisco SD-WAN et VeloCloud.
- **LotL quasi exclusif** : PowerShell, WMI, net.exe, ntdsutil, ping, tracert, ipconfig, netsh, reg.exe, wmic, certutil. Peu de code propre : webshells (dont VersaMem, en mémoire), versions modifiées des proxys libres FRP et EarthWorm, Impacket.
- **Credentials légitimes** : vol de credentials admin via credential dumping puis utilisation prolongée. Peu ou pas de comptes créés, ce qui prive la défense d’un signal classique.
- **C2 via routeurs SOHO compromis** : l’opérateur se connecte par des **routeurs de particuliers et de petites entreprises**, proches de la cible. Le filtrage par pays ou par réputation ne voit rien. Ce qui se voit : un compte d’administration utilisé depuis une adresse résidentielle.
- **Activité très intermittente** : pas de beaconing régulier, accès occasionnels, actions limitées au minimum nécessaire pour maintenir la présence.

**Signification stratégique** : Volt Typhoon est interprété par la communauté de renseignement américaine comme une **capacité de dissuasion/représailles chinoise** liée au scénario Taïwan. Le message implicite : « si vous intervenez militairement pour défendre Taïwan, nous pouvons frapper vos infrastructures critiques ». Selon le *Wall Street Journal*, des responsables chinois l’ont laissé entendre à Genève en décembre 2024, lors d’une rencontre avec l’administration Biden. Le propos était indirect et ambigu, et il n’est connu que par des sources anonymes ; Pékin nie publiquement.[^volt-geneve]

**Démantèlement partiel** : le FBI a démantelé en janvier 2024 un botnet de routeurs Cisco RV domestiques qui servait d’infrastructure C2 à Volt Typhoon. Opération **KV Botnet**, conduite sous mandat judiciaire. Le groupe a aussitôt tenté de le reconstruire.

**Silent Train (octobre 2026)** : Lumen décrit le réseau suivant, suivi depuis trois ans.[^silent-train-2] Des chaînes d’appareils compromis (plus de 27 types, jusqu’à six rebonds) sont montées pour **une** session, puis nettoyées. Elles ont servi à exploiter au moins quatre failles inédites. Cibles : télécoms, administrations, défense, énergie, satellites, services d’urgence, surtout en Californie, au Texas et à Hawaï.

**Traitement détaillé** : Ch.22 (pré-positionnement comme paradigme) et Ch.31 (cas complet).

## 9.6 Salt Typhoon

**Attribution** : État chinois. Les États-Unis ont sanctionné **Sichuan Juxinhe** en janvier 2025. L’avis d’août 2025, signé par 13 pays, cite trois entreprises (Sichuan Juxinhe, Beijing Huanyu Tianqiong, Sichuan Zhixin Ruijie) qui fournissent des unités de l’armée **et** le MSS.[^salt] Les agences y parlent d’une activité qui « recoupe » Salt Typhoon, plutôt que d’un groupe unique.

**Mission** : **espionnage par les opérateurs télécoms**, mais aussi par l’hôtellerie, les transports, les administrations et des réseaux militaires. L’objectif, selon l’avis, est de pouvoir **suivre les communications et les déplacements** de cibles dans le monde entier. Le FBI évoque plus de 200 organisations américaines et 80 pays.

**Révélation publique** (octobre-décembre 2024) : le gouvernement américain a confirmé que Salt Typhoon avait compromis de multiples opérateurs télécoms US et maintenu l’accès pendant potentiellement plus d’un an. Les accès ont concerné des **systèmes d’interception légale**, ceux utilisés par les opérateurs pour se conformer aux demandes légales d’interception des autorités américaines. La compromission de ces systèmes signifie que les attaquants pouvaient potentiellement voir **qui les autorités américaines surveillaient** — information stratégique majeure.

**Impact additionnel** : métadonnées d’un très grand nombre d’abonnés, et **contenu** des communications pour un petit nombre de personnes, surtout gouvernementales et politiques (campagnes Trump et Harris). Ne pas confondre ces deux niveaux : « des millions d’Américains écoutés » n’est pas ce qu’ont dit les agences.

**TTP** (avis d’août 2025) : aucune faille inédite observée.

- **Accès** : failles connues sur les routeurs et pare-feu, dont CVE-2023-20198 et CVE-2023-20273 (Cisco IOS XE), CVE-2018-0171 (Smart Install), CVE-2024-3400 (Palo Alto) et CVE-2024-21887 (Ivanti).
- **Persistance dans le routeur** : listes d’accès modifiées, serveur SSH ouvert sur un port inhabituel (souvent en `22x22`), tunnels GRE ou IPsec, conteneur Guest Shell.
- **Vol d’identifiants** : capture de paquets native sur le port 49 (TACACS+) ou redirection du serveur d’authentification vers une adresse de l’attaquant.
- **Rebond par interconnexion** : passage d’un opérateur à l’autre par les liens de confiance. Un équipement peut être compromis sans que son propriétaire soit la cible : l’ANSSI l’a constaté en France.

## 9.7 Flax Typhoon et Raptor Train

**Attribution** : PRC state-sponsored, liens avec la société **Integrity Technology Group** (basée à Pékin) — entreprise sanctionnée par l’OFAC en janvier 2025.[^integrity]

**Mission** : construction et opération d’un **botnet massif de dispositifs IoT compromis** (routeurs, caméras, NAS) pour servir d’infrastructure d’attaque à d’autres acteurs chinois. Modèle de « cyber-logistique » offensive.

**Opération Raptor Train** : le FBI, coordonné avec des partenaires internationaux, a démantelé en septembre 2024 le botnet **Raptor Train** opéré par Flax Typhoon. Le botnet comprenait **plus de 260 000 dispositifs compromis** dans le monde[^flax] — dont environ la moitié en Amérique du Nord. Les dispositifs compromis étaient utilisés comme nœuds relais pour d’autres opérations APT chinoises, masquant l’origine réelle des attaques.

**Suites (2026)** : l’UE sanctionne Integrity Technology Group en mars pour l’aide apportée au piratage de plus de 65 000 appareils dans six États membres. En octobre, le FBI saisit ses plateformes **MicroScan** (recherche massive de failles) et **FishHub**. Un avis de dix agences décrit la méthode : failles vieilles de plusieurs années, outils libres, puis aspiration des courriels par Exchange Web Services et par des **identifiants d’application** Microsoft 365. Les messages volés étaient ensuite mis à disposition des clients.

**Leçon** : l’écosystème cyber chinois a industrialisé la production d’infrastructure offensive via des contractors spécialisés. Ce modèle rappelle certaines pratiques de cybercriminalité organisée (Infrastructure-as-a-Service) mais appliqué aux opérations étatiques.

## 9.8 Mustang Panda / Bronze President / HoneyMyte

**Attribution** : État chinois. La justice américaine décrit un groupe **payé par le gouvernement chinois** pour développer sa version de PlugX (janvier 2025). Noms : Twill Typhoon, Stately Taurus, RedDelta, Earth Preta, UNC6384.

**Mission** : ciblage principal de la **diaspora chinoise et des minorités** (Tibétains, Ouïghours, opposants politiques Hong Kong), **ASEAN**, **Europe** (depuis 2022 notamment).

**TTP signature** :

- **Spear-phishing** avec documents leurre très contextualisés (thèmes sur la diaspora, les ONG, les affaires asiatiques, les tensions régionales).
- **Malware signature** : **PlugX** (backdoor historique largement utilisée par les APT chinoises, variantes propres à Mustang Panda), **ToneShell**, **Hodur** (variante de PlugX). *Korplug* n’est qu’un autre nom de PlugX.
- **USB-based propagation** : Mustang Panda utilise activement les clés USB comme vecteur de propagation vers des réseaux moins connectés (diaspora, ONG en zones de conflit). Le ver PlugX diffusé ainsi en 2020 a échappé à ses auteurs. Sekoia a repris un de ses serveurs, ce qui a permis à la France et à ses partenaires de désinfecter des milliers de postes en 2024, puis au FBI d’en nettoyer environ 4 200 en janvier 2025.
- **DLL sideloading** massif : signature technique retrouvée dans quasi toutes les opérations Mustang Panda.

**Campagnes récentes** :

- **Ciblage ONG et diaspora tibétaine/ouïghoure** (continu).
- **Ciblage gouvernements européens** (2022-2025) : notamment autour du conflit ukrainien et des sujets Taïwan. En septembre 2025, UNC6384 vise des diplomates en Europe, dont la Belgique et la Hongrie, avec un raccourci Windows piégé (CVE-2025-9491). L’ANSSI relève aussi des cibles diplomatiques françaises.
- **Ciblage ASEAN** : activité continue sur les pays d’Asie du Sud-Est (Philippines, Vietnam, Indonésie, Thaïlande).

## 9.9 APT27 / Emissary Panda / Bronze Union

**Attribution** : État chinois, par des prestataires. Deux d’entre eux, Yin Kecheng et Zhou Shuai, ont été inculpés en mars 2025 ; Yin est aussi sanctionné pour l’intrusion au Trésor américain (décembre 2024). Microsoft l’appelle **Linen Typhoon**.

**Mission** : espionnage industriel (industrie, défense, énergie, aérospatial), avec ciblage historique large (US, Europe, Moyen-Orient).

**TTP signature** :

- **Watering hole attacks** : compromission de sites fréquentés par les cibles.
- **Exploitation de vulnérabilités** sur serveurs exposés.
- **Malware** : **HyperBro** (backdoor signature), **SysUpdate**, **ZxShell**.
- **Web shells** pour persistence.
- **DLL sideloading**.

**Activité récente** : exploitation de **ToolShell** (SharePoint) en juillet 2025, avec Violet Typhoon (APT31).[^toolshell]

**Autres acteurs chinois à connaître**

- **Silk Typhoon (ex-Hafnium)** : MSS Shanghai. Après Exchange en 2021, il vise les **prestataires et le cloud** : clés d’API et applications volées chez un fournisseur, puis descente chez ses clients. Lié à l’intrusion du Trésor américain par BeyondTrust.
- **UNC5221 / Warp Panda** : spécialiste des failles inédites sur équipements de bordure (Ivanti), puis de **BRICKSTORM**, une porte dérobée posée sur vCenter, ESXi et des appliances. Cibles : cabinets d’avocats, éditeurs, sous-traitants informatiques. Durée moyenne d’occupation : 393 jours. Google le distingue de Silk Typhoon.[^brickstorm-2]
- **UNC3886** : hyperviseurs, routeurs Juniper et pare-feu Fortinet, avec rootkits. En février 2026, Singapour a révélé onze mois de lutte contre ce groupe chez ses **quatre** opérateurs télécoms, sans nommer d’État.[^singapour]
- **UAT4356 / Crystal Typhoon** : pare-feu Cisco ASA (ArcaneDoor, 2024 et 2025).
- **Houken / UNC5174** : failles inédites sur Ivanti CSA, septembre 2024. L’ANSSI l’a vu en France dans l’administration, les télécoms, les médias, la finance et les transports. Il corrige parfois la faille derrière lui, revend des accès et a même déposé un mineur de cryptomonnaie.[^houken]
- **APT5 / Mulberry Typhoon** : VPN et équipements réseau, télécoms et défense.
- **Lotus Blossom / Raspberry Typhoon** : Asie du Sud-Est, et compromission du service de mise à jour de Notepad++ en 2025.
- **VAPOR PANDA** : premier cas détaillé d’un opérateur étatique pilotant des **agents d’IA** (ARTEX) contre plus de 200 organisations, octobre 2026 (Ch.27).

[^apt41-doj]: Département de la Justice, [inculpations liées à APT41](https://www.justice.gov/archives/opa/pr/seven-international-cyber-defendants-including-apt41-actors-charged-connection-computer), 16 septembre 2020.
[^apt40-doj]: Département de la Justice, [quatre ressortissants chinois inculpés](https://www.justice.gov/archives/opa/pr/four-chinese-nationals-working-ministry-state-security-charged-global-computer-intrusion), 19 juillet 2021.
[^apt10-doj]: Département de la Justice, [deux membres d'APT10 inculpés](https://www.justice.gov/archives/opa/pr/two-chinese-hackers-associated-ministry-state-security-charged-global-computer-intrusion), 20 décembre 2018.
[^apt31]: Département de la Justice, [sept membres d'APT31 inculpés](https://www.justice.gov/archives/opa/pr/seven-hackers-associated-chinese-government-charged-computer-intrusions-targeting-perceived), et [attribution britannique](https://www.gov.uk/government/news/uk-holds-china-state-affiliated-organisations-and-individuals-responsible-for-malicious-cyber-activity), 25 mars 2024.
[^volt]: CISA et partenaires, [Volt Typhoon, mai 2023](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-144a) et [février 2024](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a). Dans certains réseaux, l'accès durait depuis au moins cinq ans.
[^salt]: CISA et FBI, [déclaration commune](https://www.cisa.gov/news-events/news/joint-statement-fbi-and-cisa-peoples-republic-china-prc-targeting-commercial-telecommunications), novembre 2024 ; CISA et partenaires, [avis d'août 2025](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-239a).
[^integrity]: Trésor américain, [sanctions contre Integrity Technology Group](https://home.treasury.gov/news/press-releases/jy2769), 3 janvier 2025.
[^flax]: FBI et partenaires, [botnet lié à Integrity Technology Group](https://www.ic3.gov/CSA/2024/240918.pdf), 18 septembre 2024 : plus de 260 000 appareils en juin 2024.
[^apt31-cz]: NÚKIB, [attribution à APT31](https://nukib.gov.cz/en/infoservis-en/news/2263-the-czech-government-has-publicly-attributed-cyberattacks-to-china-actor-apt31-linked-to-the-chinese-ministry-of-state-security-has-targeted-the-infrastructure-of-the-czech-ministry-of-foreign-affairs), 28 mai 2025.
[^volt-geneve]: SecurityWeek, [la Chine aurait reconnu Volt Typhoon](https://www.securityweek.com/china-admitted-to-us-that-it-conducted-volt-typhoon-attacks-report/), avril 2025, d'après le *Wall Street Journal*.
[^silent-train-2]: Help Net Security, [Silent Train, le réseau de relais de Volt Typhoon](https://www.helpnetsecurity.com/2026/10/29/volt-typhoon-silent-train-relay-network/), 29 octobre 2026, d'après Lumen.
[^toolshell]: Microsoft, [exploitation de failles SharePoint](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/), 22 juillet 2025.
[^brickstorm-2]: CISA, NSA et Centre canadien pour la cybersécurité, [rapport d'analyse BRICKSTORM](https://media.defense.gov/2025/Dec/04/2003834878/-1/-1/0/malware-analysis-report-brickstorm-backdoor.PDF), AR25-338A, 4 décembre 2025.
[^singapour]: CSA de Singapour, [opération Cyber Guardian contre UNC3886](https://www.csa.gov.sg/news-events/press-releases/largest-multi-agency-cyber-operation-mounted-to-counter-threat-posed-by-advanced-persistent-threat--apt--actor-unc3886-to-singapore-s-telecommunications-sector), 9 février 2026.
[^houken]: CERT-FR, [le mode opératoire Houken](https://cert.ssi.gouv.fr/cti/CERTFR-2025-CTI-009/), CERTFR-2025-CTI-009, 1er juillet 2025.

-----
