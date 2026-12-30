---
title: Chapitre 2 — Cycle de vie d’une intrusion APT
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 2.1 Modèles de cycle : Kill Chain, Unified Kill Chain, ATT&CK

Plusieurs modèles structurent l’analyse d’une intrusion APT de bout en bout. Ils ne se contredisent pas ; ils offrent des vues complémentaires.

La **Cyber Kill Chain** (Lockheed Martin, 2011)[^kill-chain] propose sept phases linéaires : Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command & Control, Actions on Objectives. Simple, pédagogique, elle reste la référence conceptuelle d’entrée de gamme. Sa limite : elle suggère une progression linéaire, alors qu’une APT réelle fait des allers-retours (nouvelle reconnaissance interne après chaque étape, re-compromission si éjectée).

![Cycle en douze étapes, de la définition de la cible à l’effacement des traces](../../../../assets/apt-menaces-persistantes-avancees-cycle-apt.webp)

*Le cycle d’une APT en douze étapes. Les anneaux du centre comparent : une menace ordinaire n’en parcourt qu’une partie, l’APT les suit toutes. Image : Dell SecureWorks, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Advanced_persistent_threat_lifecycle.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

La **Unified Kill Chain** (Paul Pols, 2017)[^ukc] enrichit le modèle avec 18 phases couvrant aussi le mouvement latéral, la reconnaissance interne, les pivots vers de nouveaux réseaux, et la persistence multi-couches. Plus complète pour les intrusions sophistiquées, elle est moins pédagogique pour l’introduction mais plus fidèle à la réalité des APT.

![Trois boucles successives : prise de pied, propagation dans le réseau, action sur l’objectif](../../../../assets/apt-menaces-persistantes-avancees-unified-kill-chain.webp)

*La Unified Kill Chain : trois boucles, qui peuvent se répéter. Prendre pied, se propager, agir. Image : Fox-IT, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The_Unified_Kill_Chain.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**MITRE ATT&CK** (2013, enrichi continuellement) est le framework dominant aujourd’hui. Il organise les TTP en **15 tactiques** (Initial Access, Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact, Reconnaissance et Resource Development). Jusqu’en avril 2026, Stealth et Defense Impairment formaient une seule tactique, *Defense Evasion* : la [version 19](https://attack.mitre.org/resources/updates/updates-april-2026/) l’a scindée. Chaque tactique contient de nombreuses **techniques** (200+ au total) et **sous-techniques** (400+). Pour chaque technique, ATT&CK documente les groupes qui l’utilisent, les malwares connus, les mitigations, et les détections. C’est à la fois un langage commun et une base de données. Dans la suite du cours, toutes les TTP sont référencées par leur identifiant ATT&CK (Txxxx).

ATT&CK couvre plusieurs matrices : **Enterprise** (Windows, Linux, macOS, cloud, containers — la plus complète), **Mobile** (iOS, Android), et **ICS** (systèmes industriels, voir Partie VI). Les matrices se complètent pour couvrir les attaques multi-environnements.

La suite du chapitre parcourt le cycle ATT&CK en l’enrichissant des spécificités APT.

## 2.2 Reconnaissance et Resource Development

La **reconnaissance** (TA0043) est la phase où l’attaquant collecte de l’information sur la cible avant tout contact. Pour une APT étatique, cette phase dure des semaines à des mois et mobilise des sources variées : OSINT (LinkedIn pour identifier les employés et leur rôle, sites d’entreprise, conférences, presse), scan technique (Shodan, Censys pour l’infrastructure exposée), breach databases (credentials potentiellement réutilisables), et parfois HUMINT ou SIGINT quand l’acteur dispose de ces capacités.

Les APT les plus sophistiquées investissent lourdement dans la reconnaissance. APT29 est documenté pour avoir passé des mois à identifier les administrateurs SolarWinds avant la compromission initiale. APT35 (Iran) construit des profils d’ingénierie sociale extrêmement détaillés sur ses cibles (chercheurs, journalistes, dissidents) — jusqu’à des faux profils LinkedIn de « collègues » qui interagissent pendant des mois avant d’aborder l’objectif réel.

Le **Resource Development** (TA0042) est la phase où l’attaquant prépare son infrastructure et ses outils : acquisition de domaines (via des registrars permissifs, avec des identités fictives), mise en place des serveurs C2 (VPS chez des hébergeurs peu coopératifs, ou abus de services cloud légitimes), développement ou acquisition du malware, préparation des comptes d’opération (faux profils LinkedIn, faux comptes email pour le spear-phishing). Pour les APT matures, cette infrastructure est **compartimentée** : chaque opération a sa propre infrastructure, ce qui limite le risque de propagation d’une découverte.

## 2.3 Accès initial : les vecteurs dominants 2024-2026

L’**Initial Access** (TA0001) est la phase où l’attaquant obtient son premier foothold. Dans les enquêtes de Mandiant, l’exploitation de vulnérabilités est le premier vecteur identifié, avec 32 % des cas en 2025, devant l’hameçonnage vocal et le phishing par e-mail.[^mtrends26] Pour une APT, les vecteurs suivants comptent le plus, et chacun a changé de visage depuis 2024.

**Phishing** (T1566). Le spear-phishing APT est très différent du phishing de masse. Le message est personnalisé (fonction, projet en cours, relations), le prétexte crédible (invitation à une conférence, message d’un faux collègue, notification d’un service légitime), et la relation parfois entretenue des semaines avant le premier lien. Les leurres ont changé, car Microsoft bloque les macros des fichiers venus d’Internet depuis 2022.

Une première famille détourne **l’authentification elle-même**. Avec le code d’appareil OAuth, la victime saisit sur la vraie page Microsoft un code fourni par l’attaquant. Elle s’authentifie elle-même, MFA comprise, et l’attaquant reçoit les jetons ; l’usage russe est documenté depuis 2024-2025. APT29 a aussi convaincu des universitaires de créer puis de transmettre un mot de passe d’application Google, qui échappe à la MFA (2025). Le consentement OAuth relève de la même logique : une application piégée obtient un accès durable à la boîte aux lettres, sans voler de mot de passe.

Une deuxième famille fait **agir la victime sur son poste**. En octobre 2024, APT29 a envoyé des fichiers `.rdp` signés, qui ouvrent une session vers son serveur et lui exposent les disques et le presse-papiers. ClickFix (T1204.004) affiche une fausse page d’erreur et fait copier-coller une commande par la victime. Cette technique criminelle a été reprise par des groupes russes, iraniens et nord-coréens.

Les **messageries** forment la troisième : codes QR piégés pour lier l’appareil de l’attaquant à un compte Signal ou WhatsApp, appels Teams, faux recruteurs LinkedIn.

**Exploitation d’appliances edge** (T1190). VPN, pare-feu et passerelles sont exposés sur Internet, n’acceptent en général pas d’EDR, gardent peu de journaux et ouvrent directement sur le réseau interne. Les principales vagues :

- **Ivanti Connect Secure** : CVE-2023-46805 (contournement d’authentification) enchaînée avec CVE-2024-21887 (exécution de commandes), exploitées dès décembre 2023 par UNC5221 (Chine), avant correctif. Puis CVE-2025-0282 et CVE-2025-22457 en 2025.
- **Palo Alto GlobalProtect** : CVE-2024-3400, exploitée avant correctif.
- **Barracuda ESG** : CVE-2023-2868, exploitée environ huit mois par UNC4841 (Chine). Le constructeur a demandé de **remplacer** les appareils.
- **Cisco ASA** : campagne ArcaneDoor (2024), puis CVE-2025-20333 et CVE-2025-20362 (2025), avec persistance dans la ROM de démarrage.
- **Citrix NetScaler** : CVE-2023-4966 (« Citrix Bleed »), vol de sessions déjà authentifiées : la mise à jour ne suffit pas, il faut aussi couper les sessions.

Deux temps à distinguer : l’acteur étatique exploite souvent la faille **avant** le correctif ; après publication, tout le monde s’y met. Fin 2026, ce second délai se compte en heures (Ch.27).

**Supply chain compromise** (T1195). Cette catégorie, la plus sophistiquée, a plusieurs variantes à ne pas confondre. La première vise **l’éditeur logiciel**, avec une porte dérobée dans une mise à jour signée : SolarWinds par APT29 (Ch.29), 3CX par un acteur nord-coréen en 2023. La deuxième vise **le dépôt de code**, avec un paquet npm ou PyPI piégé. En mars 2026, un acteur nord-coréen a pris le compte d’un mainteneur d’**axios** ; les versions piégées sont restées en ligne environ trois heures, pour un paquet téléchargé près de 100 millions de fois par semaine.

La troisième passe par **un service en ligne**, en modifiant le code d’une interface web utilisée par la cible (Safe{Wallet} contre Bybit, Ch.30). Passer par **un prestataire** pour atteindre ses clients (Cloud Hopper, APT10) est un cas voisin : c’est la **relation de confiance** (T1199) d’ATT&CK, pas une compromission de logiciel.

**Credential abuse** (T1078) exploite des credentials volés ou réutilisés. Les sources : breaches publiques (un employé utilise le même mot de passe sur un site compromis et sur son compte professionnel), **infostealers** (Lumma, RedLine, Vidar — qui volent les credentials stockés dans les navigateurs), password spray (essais automatisés de mots de passe faibles sur des comptes M365/Azure AD), **AitM** (Adversary-in-the-Middle phishing, avec outils comme Evilginx, qui capture aussi les cookies de session — permettant de contourner la MFA).

**Services web internes exposés** (T1190 aussi). Messagerie et portails collaboratifs restent un vecteur massif. **ProxyLogon** (CVE-2021-26855) a touché Exchange, exploité par Hafnium avant le correctif de mars 2021. **ToolShell** (CVE-2025-53770 et suivantes) a visé en juillet 2025 les serveurs SharePoint sur site, exploités par Linen Typhoon, Violet Typhoon et Storm-2603. Les attaquants volaient les **clés de machine** ASP.NET : sans rotation de ces clés, l’accès survivait au correctif.

Les **webmails** sont une cible plus discrète. APT28 et d’autres groupes russes exploitent des failles XSS dans Roundcube, Zimbra ou MDaemon : ouvrir le message suffit à livrer la boîte.

**Accès par le voisin** : en 2022, APT28 a compromis des organisations proches physiquement de sa cible pour atteindre son Wi-Fi depuis un poste voisin (« Nearest Neighbor »). Le Wi-Fi d’entreprise sans MFA est aussi un accès distant.

Le choix du vecteur dépend du niveau de sophistication de l’acteur, de sa patience, et du profil de la cible. Une APT sophistiquée contre une cible de haute valeur privilégiera supply chain ou exploit 0-day. Une APT opportuniste contre des cibles multiples privilégiera l’exploitation massive d’edge devices non patchés.

## 2.4 Execution, persistence, privilege escalation

Une fois le foothold obtenu, l’attaquant doit **exécuter** son code sur la machine compromise, **persister** à travers les redémarrages et les éjections, et **escalader ses privilèges** pour accéder à plus de ressources.

L’**Execution** (TA0002) se fait via des méthodes qui varient en discrétion. Les plus sophistiquées privilégient la **Living off the Land** : exécuter du code via des outils légitimes du système plutôt qu’en déposant un binaire dédié. PowerShell (T1059.001), wmic (T1047), rundll32 (T1218.011), regsvr32 (T1218.010), mshta (T1218.005), cmd.exe avec des techniques d’obfuscation, Python/Perl interpréteurs sont les LOLBins (Living Off the Land Binaries) de référence. L’exécution sans dépôt sur disque (fileless) via PowerShell en mémoire ou via WMI event consumers est le standard APT moderne.

La **Persistence** (TA0003) doit survivre aux redémarrages et aux tentatives d’éradication. Les mécanismes courants incluent les **tâches planifiées** (T1053, Windows Task Scheduler ou Linux cron), les **services Windows** (T1543.003), les **clés de registre Run/RunOnce** (T1547.001), le **DLL sideloading** (T1574.001 — placer une DLL malveillante dans le répertoire d’une application légitime qui la charge au démarrage ; très utilisée par les APT chinoises), le **COM hijacking** (T1546.015), le **WMI event subscription** (T1546.003 — déclenchement à chaque événement système), et les **bootkits** (T1542 — persistence au niveau UEFI/BIOS, techniquement complexe mais ultra-résiliente).

Les APT les plus sophistiquées déploient de la **persistence multi-couches** : plusieurs mécanismes indépendants, sur des systèmes différents, pour garantir qu’un nettoyage partiel laisse un point de réinfection. Pour APT29, les accès de secours sont souvent dans le cloud (application OAuth, compte de service) alors que l’équipe de réponse nettoie les postes.

La **Privilege Escalation** (TA0004) vise à passer d’un compte limité à un compte administrateur local, puis à un compte de domaine, puis à des credentials de service ou à des comptes hautement privilégiés. Les techniques classiques : exploitation de vulnérabilités locales (Windows local privilege escalation — CVE récentes kernel, print spooler), abus de mauvaises configurations (AlwaysInstallElevated, services mal configurés avec permissions faibles), vol de tokens (T1134), détournement de l’ordre de recherche des DLL (T1574.001 aussi). Les privilèges obtenus conditionnent la suite : sans privilèges admin, l’attaquant est limité ; avec des privilèges de domaine, il peut aller quasiment partout.

## 2.5 Defense evasion et credential access

La **Defense Evasion** est le théâtre principal de l’évolution du tradecraft APT. Depuis avril 2026, ATT&CK la répartit en deux tactiques : **Stealth** (TA0005), se cacher sans toucher aux protections, et **Defense Impairment** (TA0112), dégrader ou désactiver les protections. Les techniques se multiplient avec le renforcement des défenses.

**Obfuscation** (T1027) : brouiller le code pour échapper à la détection signature-based. Scripts PowerShell en base64, binaires packés, strings chiffrées, noms de fonctions randomisés. **Signed binary proxy execution** (T1218) : détourner des binaires Windows signés légitimes (rundll32, regsvr32, mshta, installutil, msiexec) pour exécuter du code malveillant — l’exécution apparaît comme provenant d’un binaire de confiance. **Process injection** (T1055) : injecter du code dans le processus d’une application légitime (explorer.exe, svchost.exe) — le malware n’a pas de processus visible distinct. **Timestomping** (T1070.006) : modifier les timestamps des fichiers pour échapper aux analyses temporelles. **Indicator removal** (T1070) : suppression des traces laissées sur le système. **Disable or Modify Tools** (T1685, ancienne T1562) : désactivation de la télémétrie EDR, effacement des journaux Windows.

La **Credential Access** (TA0006) est une phase critique car elle conditionne le mouvement latéral. Les outils de référence sont bien connus mais évoluent constamment pour échapper aux EDR.

**Mimikatz** reste l’outil emblématique — extraction de credentials depuis la mémoire LSASS. **DCSync** (T1003.006) : simule un contrôleur de domaine pour récupérer les hashs de tous les comptes AD — devient possible dès qu’on dispose d’un compte avec les bons droits (Domain Admin, ou droits de réplication accordés). **Kerberoasting** (T1558.003) : demander des tickets Kerberos pour des comptes de service avec SPN, puis cracker les hashs hors ligne. **AS-REP Roasting** (T1558.004) : cibler les comptes qui ne nécessitent pas de pré-authentification Kerberos. **Credential dumping** de LSASS (T1003.001) directement via procdump, comsvcs.dll, ou des techniques récentes anti-EDR (NanoDump, SafetyKatz). **Cloud credential access** : forgeage de jetons SAML (Golden SAML, T1606.002 — la clé de signature d’ADFS est volée, technique pivot de SolarWinds), abus d’Entra ID (ex-Azure AD) (vol de Primary Refresh Tokens, pass-the-cookie, abus d’applications OAuth sur-permissives).

La sophistication de la phase credential access distingue les APT modernes. Les acteurs de pointe (APT29, Sandworm) combinent plusieurs techniques en chaîne, testent les détections, et adaptent leur approche si l’EDR alerte.

## 2.6 Discovery et lateral movement

Le **Discovery** (TA0007) est la reconnaissance interne au réseau de la victime. L’attaquant cartographie : comptes (net user, net group, AD enumeration via BloodHound / SharpHound), systèmes (net view, DNS enumeration), partages (net share), groupes privilégiés, trusts de domaine, chemins vers les cibles de valeur. **BloodHound** (outil open source, aussi utilisé par les red teamers légitimes) est devenu central : il modélise l’AD en graphe et révèle les chemins d’escalade les plus courts. Les APT sophistiquées l’utilisent couramment.

Le **Lateral Movement** (TA0008) déplace l’attaquant de la machine de foothold vers les cibles de valeur. Plusieurs techniques standards.

**Remote Services** (T1021) : RDP (T1021.001 — le plus courant), SMB/Admin Shares (T1021.002 — `\\target\C$`), WinRM, SSH. Utilisent des credentials légitimes obtenus en phase Credential Access. **PsExec** et **WMI remoting** exécutent des commandes à distance sur des machines du domaine. **Pass-the-Hash** (T1550.002) : authentification avec un hash NTLM sans avoir le mot de passe en clair. **Pass-the-Ticket** (T1550.003) : réutilisation d’un ticket Kerberos volé. **Overpass-the-Hash** : utiliser un hash NTLM pour obtenir un ticket Kerberos (contourne certaines limitations).

Les mouvements latéraux modernes sont **orientés identité** : plutôt que de pivoter machine-à-machine avec des credentials locaux, les attaquants compromettent des comptes de domaine privilégiés et utilisent leurs droits pour accéder aux ressources cibles. La compromission de comptes administrateurs de domaine ou de comptes de service permet un mouvement quasi illimité — d’où l’importance de la segmentation des comptes privilégiés (tiering AD).

Dans le cloud, le mouvement latéral prend des formes différentes : pivoter entre tenants M365 en abusant de relations de partage, se déplacer entre abonnements Azure, exploiter des relations de confiance fédérées SAML.

## 2.7 Collection, Command and Control, Exfiltration

La **Collection** (TA0009) rassemble les données d’intérêt. Pour une APT d’espionnage, ce sont des documents (Office, PDF), des emails (Exchange, O365), des bases de données, des dumps d’AD, des artefacts de messagerie, des fichiers de code source. Les données sont stagées localement (T1074) — rassemblées dans un répertoire de collecte avant l’exfiltration — et souvent compressées et chiffrées pour faciliter le transfert.

Le **Command and Control** (TA0011) est le canal par lequel l’attaquant contrôle ses implants et reçoit les données. Les C2 modernes ont évolué massivement depuis les années 2010.

**HTTPS mimicry** (T1071.001) : C2 transitant par HTTPS vers des domaines qui imitent des services légitimes (cdn-microsoft-updates.com, office365-patches.net). Catégorisation automatique des domaines côté défense, d’où l’innovation constante côté attaquant. **Domain fronting** (T1090.004) : faire transiter le C2 via un CDN légitime (Fastly, Akamai, Azure CDN) pour masquer la destination réelle — technique moins efficace aujourd’hui car les CDN ont restreint la pratique. **Abus de services cloud légitimes** (T1102) : utiliser Slack, Discord, Telegram, GitHub, Pastebin, Dropbox comme canaux C2. APT29 a utilisé OneDrive, Google Drive, Dropbox, Trello ou Notion. **DNS tunneling** (T1071.004) : encoder les communications dans des requêtes DNS — lent mais très difficile à bloquer. **Routeurs SOHO compromis** : Volt Typhoon (botnet KV) et APT28 (MooBot, un botnet criminel détourné) ont utilisé des routeurs de particuliers et de petites entreprises pour faire sortir le trafic C2 depuis des IP résidentielles légitimes — rendant la détection réseau extrêmement difficile.

Le **beaconing** est le pattern caractéristique du C2 APT : l’implant « appelle » à intervalles réguliers (chaque X minutes, avec un jitter pour éviter la détection par périodicité) pour recevoir des ordres. Les intervalles sont longs pour les opérations patientes (30 minutes à 24 heures), courts pour les actions en cours (quelques secondes à quelques minutes). La détection du beaconing repose sur l’analyse statistique des patterns temporels — un domaine consulté à intervalles réguliers est suspect, même si le domaine lui-même n’est pas sur liste noire.

L’**Exfiltration** (TA0010) extrait les données collectées. Elle peut utiliser le même canal que le C2 (T1041 — Exfiltration Over C2), un canal alternatif (T1048 — webshell séparé, upload vers un service cloud), ou des supports physiques si l’accès permet (T1052 — rare en pratique APT).

Les APT sophistiquées maîtrisent l’art du **low and slow** : exfiltration étalée dans le temps, à faible débit, pendant les heures de bureau (pour se fondre dans le trafic légitime), par petits volumes. Exfiltrer 10 Go en continu sur quelques heures est détectable ; exfiltrer 100 Mo chaque jour pendant 3 mois est beaucoup moins.

## 2.8 Impact : espionnage silencieux, destruction, pré-positionnement

La phase **Impact** (TA0040) est l’objectif final. Pour une APT d’espionnage, l’impact est paradoxalement **invisible** : les données ont été collectées et exfiltrées, la cible continue ses activités normales sans le savoir. Pour une APT destructive, l’impact est brutal : wiper qui efface les disques (NotPetya, Shamoon), manipulation OT qui provoque un blackout (Industroyer), chiffrement ransomware déployé par un acteur étatique (Iran contre Albanie 2022 — wiper+ransomware combinés).

Pour une APT de pré-positionnement (Volt Typhoon, Berserk Bear), la phase Impact n’est **pas encore activée**. L’attaquant maintient l’accès et attend un déclencheur (conflit, ordre politique, escalade). « Sans impact » ne veut pas dire « sans vol » : Volt Typhoon a exfiltré des bases Active Directory et des schémas d’installations. Cette configuration est la plus difficile à détecter. C’est l’enjeu central de la Partie VI.

## 2.9 Spécificités APT dans ce cycle

Comparé à un incident de cybercrime opportuniste, une intrusion APT se caractérise par quelques spécificités transversales au cycle.

**Durée** : l’APT investit dans le temps. Une intrusion ransomware typique passe de l’accès initial à l’impact en quelques jours à quelques semaines. Une intrusion APT d’espionnage dure des mois à des années, avec des phases d’activité et de dormance.

**OPSEC** : l’APT sophistiquée limite son bruit quand la mission l’exige. Elle limite ses actions aux minimums nécessaires, évite les outils bruyants, efface ses traces, et adapte son comportement à ce qu’elle détecte de la défense.

Attention à l’image de l’APT invisible : APT28 pulvérise des mots de passe à grande échelle, Gamaredon inonde l’Ukraine de messages peu soignés, et les groupes chinois exploitent en masse une faille dès qu’elle devient publique. Un incident bruyant peut être étatique.

**Adaptation** : quand l’APT est détectée ou éjectée d’une partie du réseau, elle revient via ses accès redondants, change de TTP, modifie son infrastructure. L’éradication complète nécessite une réponse coordonnée — d’où la règle « scope before contain » (Ch.28).

**Objectif stratégique** : l’APT ne monétise pas. Elle collecte du renseignement, prépare un levier, ou dégrade une capacité adverse. Cela implique que l’analyse ne peut pas s’arrêter à la technique — comprendre l’objectif stratégique est indispensable pour calibrer la réponse (Ch.32 BLACKOUT).

[^kill-chain]: Lockheed Martin, [*Cyber Kill Chain*](https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html).
[^ukc]: P. Pols, [*The Unified Kill Chain*](https://www.unifiedkillchain.com/).
[^mtrends26]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).

-----
