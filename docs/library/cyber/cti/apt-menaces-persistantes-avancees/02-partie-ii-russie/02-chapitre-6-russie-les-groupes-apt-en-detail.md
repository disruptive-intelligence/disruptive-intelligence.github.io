---
title: 'Chapitre 6 — Russie : les groupes APT en détail'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie II — Russie
  - index.md
---

Ce chapitre approfondit les groupes APT russes les plus importants. Chaque profil couvre : mission, TTP signature, OPSEC, campagnes emblématiques, évolution récente.

## 6.1 APT29 / Cozy Bear / Midnight Blizzard (SVR)

**Mission** : espionnage stratégique de haut niveau — gouvernements occidentaux, diplomatie, grandes entreprises technologiques, think tanks, ONG actives sur la Russie, recherche médicale (ciblage documenté sur les développeurs de vaccins COVID en 2020).[^vaccins]

**TTP signature** :

- **Accès initial par compromission supply chain** (SolarWinds 2020 — cas d’école), par **phishing OAuth ciblé** (demandes d’autorisation d’applications malveillantes imitant Microsoft Teams ou des applications Azure légitimes), par **password spray** sur Azure AD (tenants avec faibles politiques), et par **spear-phishing** (contrebande HTML, raccourcis LNK, fichiers RDP).
- **Abus Azure AD / Entra ID / M365** : vol de tokens SAML (Golden SAML), manipulation d’applications OAuth, pivotement entre tenants via des relations de partage, abus de permissions Graph API pour lire les emails.
- **Malware custom sophistiqué** : SUNBURST (backdoor injectée dans les builds Orion de SolarWinds), TEARDROP (loader), GoldMax / SUNSHUTTLE (backdoor Go cross-platform), GoldFinder (HTTP tracer pour reconnaissance d’infrastructure), SIBOT (VBScript), FoggyWeb (backdoor ADFS post-exploitation), MagicWeb (malware ADFS plus récent 2022).[^magicweb]
- **C2 via services légitimes** : Azure, AWS, Dropbox, Twitter (pour des canaux secondaires), appels et messages Teams se faisant passer pour le support, depuis des tenants compromis (2023).
- **Minimal footprint** : peu de fichiers déposés, exécution en mémoire privilégiée, nettoyage systématique des traces.

**OPSEC** : parmi la plus élevée du monde APT. Infrastructure compartimentée (chaque cible a sa propre chaîne d’infrastructure C2), opérateurs disciplinés, adaptation rapide aux mitigations (changement de techniques dès qu’une campagne est publiée).

![Schéma comparé des outils et des flux d’APT29 et d’APT28 vers les systèmes visés](../../../../assets/apt-menaces-persistantes-avancees-apt29-apt28-comparaison.webp)

*Deux groupes, une même cible, des méthodes différentes : APT29 et APT28 vus par l’US-CERT en décembre 2016. Image : US-CERT, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:APT28_APT29_Techniques_-_Spearphising.png), domaine public.*

**Campagnes majeures** :

- **SolarWinds / SUNBURST** (2020-2021) : ~18 000 organisations infectées via la mise à jour trojanisée d’Orion, ~100 cibles de haute valeur activement exploitées (Trésor US, Département du Commerce, Département de la Sécurité Intérieure, Microsoft, FireEye/Mandiant, et autres).[^sunburst][^sunburst-bilan] Détaillé au Ch.29.
- **Ciblage des développeurs de vaccins COVID** (2020) : attribué par NCSC, NSA, CSE/Canada — APT29 cible les entreprises pharmaceutiques britanniques, américaines et canadiennes développant les vaccins COVID-19 pour exfiltrer la recherche.
- **Microsoft corporate breach** (novembre 2023 - janvier 2024) : APT29 compromet un tenant Azure AD test de Microsoft via password spray, pivote vers une application OAuth permissive, et accède aux emails de dirigeants Microsoft (y compris de la direction exécutive). Microsoft a publiquement reconnu la compromission. Des entités tierces (Hewlett Packard Enterprise notamment) ont subséquemment confirmé des compromissions liées.
- **Campagnes diplomatiques continues depuis 2021** : leurres d’ambassade (invitation, voiture à vendre, dégustation de vin) contre les ministères des affaires étrangères européens. Chargeurs successifs : ROOTSAW, WINELOADER, puis GRAPELOADER en 2025.
- **MagicWeb** (2022) : backdoor ADFS post-exploitation identifiée par Microsoft. Le malware modifie la gestion des certificats ADFS pour permettre à l’attaquant de se faire passer pour n’importe quel utilisateur.

**Évolution récente (2024-2026)** : APT29 contourne la MFA plutôt que de l’affronter.

- **Octobre 2024** : fichiers RDP signés envoyés à des milliers de personnes dans plus de 100 organisations.
- **2025** : mots de passe d’application Google obtenus par conversation avec des universitaires et critiques de la Russie ; flux « code d’appareil » de Microsoft.
- **Août 2025** : sites légitimes compromis redirigeant une partie des visiteurs vers une fausse page Cloudflare, démantelés par Amazon.
- **Août-septembre 2026** : points d’eau contre des téléphones iOS et Android, **sans interaction**, avec des failles déjà corrigées par les constructeurs. Une bibliothèque d’analyse web ukrainienne a servi de relais vers des milliers de sites. Attribution de Sekoia, confiance modérée à élevée.
- **Usage de l’IA** : Anthropic a décrit en septembre 2026 un acteur rapproché de Midnight Blizzard, qui utilisait Claude pour adapter ses outils et détournait le DNS de fournisseurs de Wi-Fi d’hôtel.[^claude-russie]

**Leçon pratique** : un téléphone non mis à jour devient une cible ordinaire, et plus seulement celle des vendeurs de logiciels espions.

## 6.2 APT28 / Fancy Bear / Forest Blizzard (GRU Unit 26165)

**Mission** : espionnage militaire et politique + opérations d’influence intégrées. Cibles : ministères de la défense, organisations internationales (OTAN, UE, OSCE), organisations anti-dopage (WADA), partis politiques (DNC 2016), médias, think tanks de défense.

**TTP signature** :

- **Spear-phishing** : documents Office piégés (macros VBA longtemps privilégiées, puis failles comme CVE-2026-21509 en 2026), faux portails de login OAuth ou de services corporate (Microsoft OWA, VPN).
- **Exploitation de vulnérabilités** : **CVE-2023-23397** (Outlook, vulnérabilité NTLM hash leak via invitation de calendrier malveillante) a été massivement exploitée par APT28 en 2022-2023 avant sa découverte publique.
- **Credential harvesting** : fausses pages de login imitant les services corporate, password spraying massif sur Azure AD.
- **Outils custom** : **X-Tunnel** (proxy interne), **XAgent** (backdoor modulaire Windows/macOS/iOS/Android), **Zebrocy** (backdoor multi-langages — Delphi, Go, Python, C++ — tradecraft inhabituel qui complique l’analyse), **CredoMap** (stealer de credentials), **Seduploader** (implant). Depuis 2024 : **BeardShell** et une version modifiée du framework libre **Covenant**.
- **Mimikatz** pour le credential dumping.

**OPSEC** : moyen à élevé — nettement moins furtif que le SVR/APT29. APT28 assume un niveau de bruit plus élevé pour l’efficacité opérationnelle. Plusieurs campagnes ont été identifiées par des erreurs d’OPSEC (réutilisation d’infrastructure, horaires compatibles Moscou, artefacts langue russe).

![APT28 envoie un lien vers un faux site, récolte les identifiants, puis accède aux systèmes](../../../../assets/apt-menaces-persistantes-avancees-apt28-vol-identifiants.webp)

*Le vol d’identifiants par APT28, étape par étape : un lien, un faux site, puis une connexion avec un vrai compte. Image : US-CERT, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:APT28_APT29_Techniques_-_Malware.png), domaine public.*

**Campagnes majeures** :

- **DNC hack** (2016) : compromission du Comité National Démocrate américain. Les données (emails, documents internes) sont publiées via DCLeaks et WikiLeaks dans une opération hack-and-leak coordonnée pour impacter l’élection présidentielle. Attribution par FBI, DHS, Office of the Director of National Intelligence (janvier 2017). Indictment DOJ en 2018 qui inculpe nommément 12 officiers du GRU, des unités 26165 et 74455.[^gru-2018]
- **WADA breach** (2016) : vol et publication de données médicales d’athlètes olympiques, en représailles à l’exclusion d’athlètes russes pour dopage systémique.
- **Bundestag breach** (2015) : compromission du réseau informatique du parlement allemand, accès maintenu plusieurs semaines, exfiltration massive de documents. Le réseau a dû être reconstruit. L’UE a sanctionné en 2020 deux officiers et l’unité 26165.[^bundestag]
- **TV5Monde** (2015) : bien que revendiquée par un groupe présenté comme « CyberCaliphate » affilié à l’État islamique, l’attribution technique a pointé vers APT28 (false flag — tradecraft similaire, infrastructure compromise).
- **Exploitation massive CVE-2023-23397** (2022-2023) : APT28 a exploité cette vulnérabilité Outlook contre des dizaines d’organisations européennes (gouvernements, défense, énergie, transport) pendant près d’un an avant découverte publique.
- **Campagnes 2023-2025** : ciblage continu des organisations ukrainiennes, alliés de l’OTAN, ministères européens. En avril 2025, la **France** a attribué officiellement APT28 à l’unité 26165 : une dizaine d’entités françaises visées depuis 2021, dont une organisation liée aux JO 2024, en plus de TV5Monde et de la campagne présidentielle de 2017.[^fr-apt28] En mai 2025, un avis de 11 pays décrit le ciblage de la logistique d’aide à l’Ukraine, y compris des caméras IP aux postes-frontières.[^apt28-advisory]

**Évolution récente** :

- **MooBot** : botnet de routeurs Ubiquiti nettoyé par le FBI en janvier 2024.[^moobot-2]
- **Nearest Neighbor** (révélé fin 2024) : passage par le Wi-Fi d’organisations voisines de la cible.
- **LAMEHUG / PROMPTSTEAL** (juillet 2025) : premier code vu en opération qui interroge un modèle de langage pour générer ses commandes, au lieu de les embarquer.
- **Signal** : documents piégés envoyés par messagerie à des administrations ukrainiennes, pour contourner la protection du courriel.
- **Routeurs et DNS** (avril 2026) : routeurs domestiques reconfigurés pour envoyer les victimes vers de faux portails et capter mots de passe et jetons. Plus de 18 000 adresses dans au moins 120 pays selon Lumen ; opération de nettoyage américaine.[^apt28-dns-2]

## 6.3 Sandworm / Seashell Blizzard (GRU Unit 74455)

**Mission** : opérations destructives et sabotage — le bras armé du cyber russe. Cibles : infrastructures critiques (énergie principalement, télécoms, secteur financier), gouvernements, sous-traitants militaires. Ciblage privilégié : Ukraine, pays OTAN de la première ligne (Pologne, États baltes), occasionnellement infrastructures mondiales (NotPetya a touché le monde entier via la supply chain M.E.Doc).

**TTP signature** :

- **Wipers** : Sandworm est l’un des plus gros producteurs de wipers. **NotPetya / ExPetr** (2017, wiper masqué en ransomware, propagation via supply chain M.E.Doc + EternalBlue), **CaddyWiper** (2022, wiper destructif Ukraine), **HermeticWiper / FoxBlade** (février 2022, veille de l’invasion), **AcidRain** (février 2022, contre les modems satellite Viasat KA-SAT), puis AcidPour, ZEROLOT ou Sting. **IsaacWiper** (février 2022) n’a pas d’attribution publique ferme.
- **Attaques OT/ICS** : **Industroyer / CrashOverride** (2016, premier malware ciblant les protocoles industriels IEC 60870-5-104 et IEC 61850 pour provoquer un blackout), **Industroyer2** (2022, tentative déjouée par CERT-UA et ESET). À part, **CosmicEnergy** (2023, découvert par Mandiant — malware OT conçu pour attaquer les systèmes de protection IEC 60870-5-104, capacités similaires à Industroyer mais sans lien établi avec Sandworm). Détaillé au Ch.21.
- **Supply chain** : compromission de M.E.Doc (logiciel comptable ukrainien utilisé par des milliers d’organisations) pour la propagation initiale de NotPetya — paradigme supply chain.
- **Exploitation d’edge devices et routeurs** : **Cyclops Blink** (botnet 2022 sur routeurs ASUS et WatchGuard — démantelé par le FBI).
- **Mouvement latéral classique** : Mimikatz, PsExec, RDP.
- **False flags sophistiqués** : **Olympic Destroyer** (2018, Jeux Olympiques de Pyeongchang) incluait des fragments de code Lazarus plantés délibérément pour brouiller l’attribution. Kaspersky a démontré que l’en-tête « Rich » du programme avait été copié d’un outil de Lazarus, donc que la piste nord-coréenne était un leurre. L’attribution au GRU est venue ensuite : presse américaine en février 2018, inculpation en octobre 2020.

**Particularité historique** : Sandworm a causé les coupures d’électricité par cyberattaque les mieux documentées.

- **Décembre 2015** : BlackEnergy, prise de main à distance, environ 225 000 clients, jusqu’à 6 heures.[^ukraine-2015]
- **Décembre 2016** : Industroyer, Kiev, environ une heure.
- **Octobre 2022** : disjoncteurs ouverts par une commande native MicroSCADA, au moment de frappes de missiles, puis CaddyWiper. Révélé par Mandiant en novembre 2023.[^sandworm-2022]

D’autres attaques ont eu un effet physique sur l’énergie **sans** être attribuées à Sandworm : chauffage de 600 immeubles à Lviv en janvier 2024 (FrostyGoop, non attribué), énergie polonaise fin 2025 (6.7).

**OPSEC** : variable. Sandworm assume un niveau de bruit élevé pour ses opérations destructives (l’impact est l’objectif, la furtivité post-impact n’est plus nécessaire). Mais les phases de reconnaissance et de déploiement sont menées avec un OPSEC sérieux. Les attributions publiques ont été facilitées par des artefacts (strings, infrastructure) qui suggèrent une discipline OPSEC moindre que celle du SVR.

**Campagnes majeures** :

- **Ukraine 2015-2016** : BlackEnergy et Industroyer (Ch.21).
- **NotPetya** (juin 2017) : déployé initialement via M.E.Doc en Ukraine, propagation mondiale en heures via EternalBlue et credentials Windows. Dommages mondiaux estimés à 10+ milliards de dollars (Maersk, Merck, FedEx/TNT Express, Saint-Gobain, etc.).[^notpetya-wired-2] Attribution au GRU par la CIA (révélée par la presse en janvier 2018), puis attribution publique par le Royaume-Uni et la Maison-Blanche (février 2018). La Maison-Blanche l’a qualifiée de cyberattaque la plus destructrice et la plus coûteuse de l’histoire.[^notpetya-attr]
- **Olympic Destroyer** (2018) : ciblage des Jeux Olympiques d’hiver de Pyeongchang, en représailles à l’exclusion de la délégation russe pour dopage. Plusieurs composants techniques des JO compromis (site web, système Wi-Fi du stade olympique, systèmes de télévision). False flags multiples (code Lazarus, infrastructure iranienne).
- **Campagne Ukraine 2022-présent** : série continue de wipers, tentatives sur les infrastructures critiques (Industroyer2 déjouée), ciblage des télécoms et des médias, opérations OT sur les réseaux électriques ukrainiens coordonnées avec des frappes militaires.
- **Viasat KA-SAT (février 2022)** : attaque via **AcidRain** contre les terminaux satellite du fournisseur Viasat, timing synchronisé avec l’invasion. Impact principal : communications militaires ukrainiennes. Impact collatéral notable : 5 800 éoliennes allemandes reliées par le même service satellite, privées de contrôle à distance (elles ont continué à tourner en mode automatique).[^viasat-eolien] Attribution publique par UE, UK, US (mai 2022).

**Évolution récente (2024-2026)** : Sandworm reste actif en Ukraine et élargit son ciblage. Microsoft a décrit en 2025 **BadPilot**, une sous-équipe spécialisée dans l’accès initial. Elle exploite en masse des équipements exposés, y compris aux États-Unis et au Royaume-Uni, puis trie les victimes utiles.

En **Ukraine**, les wipers ont visé les céréales, l’énergie, la logistique et les universités, après la paralysie de Kyivstar, premier opérateur mobile du pays, en décembre 2023.

Deux affaires montrent la prudence nécessaire dans l’attribution. Pour la **Pologne, en décembre 2025**, ESET rapproche DynoWiper de Sandworm avec une confiance **moyenne**, alors que les gouvernements retiennent le Centre 16 du FSB (6.7). En **septembre 2026**, Talos a signalé une activité liée à Sandworm, avec Cyclops Blink, après exploitation de consoles de gestion de pare-feu Cisco FMC.

## 6.4 GRU Unit 29155

**Identification publique** : avis conjoint FBI/CISA/NSA et partenaires (Royaume-Uni, Pays-Bas, Tchéquie, Allemagne, Estonie, Lettonie, Ukraine, Canada, Australie) en septembre 2024.[^unit-29155] L’Estonie a attribué le même jour des intrusions de 2020 à cette unité.

**Mission** : opérations déstabilisatrices cyber-physiques au soutien d’objectifs stratégiques plus larges. Unit 29155 était historiquement connue pour des opérations clandestines non-cyber (sabotages physiques, empoisonnements — Salisbury 2018 contre les Skripal, impliquée), mais l’advisory 2024 a confirmé son extension au cyber.

**TTP signature** (telles que documentées par l’advisory) :

- **Accès initial** : exploitation de vulnérabilités publiques (VPN, passerelles web), phishing, bruteforce.
- **Malware custom** : **WhisperGate** (wiper déployé contre l’Ukraine en janvier 2022, attribué initialement à Sandworm puis réattribué à Unit 29155 après l’advisory).
- **Outils communs** : Impacket, Mimikatz, PsExec — tradecraft partagé avec le reste de l’écosystème GRU.
- **Reconnaissance OT** : balayage d’équipements exposés, IP de caméras incluses. L’avis ne documente pas de sabotage industriel réussi.

**Distinction avec Sandworm** : Sandworm (Unit 74455) est une unité cyber dédiée de longue date, avec une sophistication technique importante et des malwares signature. Unit 29155 est une unité historiquement non-cyber qui a développé des capacités cyber plus récemment — sophistication technique moindre que Sandworm, mais intégration plus directe avec des opérations clandestines non-cyber. La distinction importe pour l’analyse : attribuer une opération à l’une ou l’autre unité révèle des intentions différentes.

**Campagnes connues** :

- **WhisperGate** (janvier 2022) : wiper déployé contre des organisations ukrainiennes (gouvernement, ONG, IT) quelques semaines avant l’invasion. Masqué en ransomware (note de rançon incohérente). Impact réel : destructive, non récupérable.
- **Campagnes documentées par l’avis de 2024** : vol et publication de données, défigurations, balayage d’infrastructures dans au moins 26 pays de l’OTAN. Des outils publics, peu de code propre.

**Implications opérationnelles** : pour l’analyste, la reconnaissance d’Unit 29155 comme acteur distinct signifie que le GRU dispose d’au moins deux unités capables d’opérations destructives cyber — et que l’étiquette « wiper en Ukraine = Sandworm » est fausse.

## 6.5 Turla / Snake / Secret Blizzard (FSB Centre 16)

**Mission** : espionnage long terme contre cibles gouvernementales et diplomatiques de haute valeur. Ciblage : ministères des affaires étrangères dans le monde, ambassades, organisations internationales, parfois entreprises de défense et think tanks stratégiques.[^turla-attck]

**TTP signature** :

- **Watering hole** : compromission de sites web fréquentés par les cibles pour les infecter lors de leur visite. Sites gouvernementaux, académiques, ou institutionnels pertinents pour la cible.
- **Supply chain** : opérations de longue durée impliquant compromission d’éditeurs ou de prestataires pour atteindre les cibles finales.
- **Malware signature** — Turla développe et maintient un arsenal malware remarquable :
    - **Snake / Uroburos** : rootkit multi-plateforme (Windows, Linux, macOS) actif depuis au moins 2003. Persistence kernel, évasion sophistiquée, communications P2P entre instances. Démantelé par le FBI en mai 2023 (opération Medusa) mais les variants post-Snake continuent.
    - **Kazuar** : backdoor modulaire .NET, vue depuis 2016-2017 et toujours utilisée en 2026 (version 3).
    - **LightNeuron** : backdoor Exchange serveur (transport agent malveillant) — interception d’emails au niveau serveur. Actif depuis au moins 2014, découvert par ESET en 2019.
    - **Crutch** : backdoor Windows utilisée contre des cibles diplomatiques en Europe.
    - **Carbon / Cobra** : framework modulaire historique.
- **Infrastructure par satellite** : Turla est documenté pour avoir utilisé des **liaisons satellite détournées** comme canal C2 — exploitation de liaisons satellite de FAI commerciaux (clients commerciaux des FAI satellites dans des régions où la sécurité est faible) pour masquer l’origine réelle des C2. Technique documentée par Kaspersky en 2015.
- **Piggybacking sur d’autres APT** : Turla a été observé en train d’utiliser l’**infrastructure d’autres groupes APT** pour ses opérations. Le cas le plus documenté : Turla a compromis l’infrastructure d’APT34 (OilRig, Iran) et l’a utilisée pour mener ses propres opérations. Cette technique, documentée publiquement par UK NCSC et NSA en octobre 2019, change la lecture d’un incident : une victime peut voir une intrusion iranienne, criminelle ou pakistanaise alors que l’exploitant est russe.
- **Attaque au niveau de l’opérateur** : à Moscou, Turla se place entre des ambassades et Internet, avec l’aide des fournisseurs d’accès locaux (probablement via le système d’interception légale SORM). Un faux portail captif fait installer **ApolloShadow**, qui ajoute un certificat racine et rend le trafic chiffré lisible.[^apolloshadow] Aucun contrôle sur le poste ne compense un réseau hostile : un VPN de confiance établi avant tout autre trafic est nécessaire.

**OPSEC** : parmi les plus soignées du monde APT. Opérations de longue durée (certaines compromissions gouvernementales ont duré 5-10 ans). Arsenal malware constamment renouvelé. Peu d’erreurs d’OPSEC documentées.

**Campagnes majeures** :

- **Opérations contre les diplomaties européennes** (depuis au moins les années 2000) : ciblage continu des ministères des affaires étrangères, avec des compromissions parfois longues et silencieuses.
- **RUAG breach (Suisse, 2014-2016)** : la société suisse RUAG (défense, détenue par l’État) a été compromise pendant près de deux ans. Exfiltration massive de données.
- **German Federal Foreign Office** (2017-2018) : compromission du réseau du ministère allemand des affaires étrangères, accès maintenu plusieurs mois.
- **France** (rapport du C4, juillet 2026)[^c4-turla-2] : ministères ciblés en 2014 avec Uroburos ; messageries de cadres du ministère des Armées depuis au moins 2017 ; réseau de l’ambassade de France à Moscou en 2018 ; serveur du secteur de la justice en 2019, via une faille SharePoint ; en 2025, un institut de recherche travaillant sur des technologies sensibles.
    - Le rapport distingue les **victimes finales**, espionnées, et les **victimes intermédiaires** (associations, particuliers, PME), dont les machines servent de relais. Une petite structure sans secret peut donc être une cible utile.
- **Exchange gouvernemental** (ESET, novembre 2026) : la boîte à outils **Cereal** s’injecte dans le service de transport d’Exchange, au Kazakhstan puis dans une administration roumaine, et trie les échanges avec l’OTAN et l’UE.
- **Opération Medusa** (mai 2023, côté défense) : démantèlement du malware Snake par le FBI. Le FBI a développé un outil (PERSEUS) qui exploite des fonctionnalités de Snake lui-même pour rendre le malware inopérant sur les machines infectées, sans interagir avec les systèmes au-delà. Coordination internationale (États affectés notifiés). Opération citée comme un modèle d’action offensive law enforcement contre un malware APT.

**Évolution récente (2024-2026)** : Turla a continué ses opérations avec des outils post-Snake. En janvier 2023, Mandiant a décrit le détournement d’infrastructure d’Andromeda — un ancien crimeware — pour piggybacker sur des infections existantes en Ukraine. En décembre 2024, Microsoft a montré que Secret Blizzard continuait dans cette voie : bots Amadey et backdoor d’un autre acteur russe (Storm-1837) réutilisés contre des cibles ukrainiennes, infrastructure du groupe pakistanais Storm-0156 compromise. En 2025, ESET a vu Turla profiter des accès de Gamaredon (5.4) : le parasitage s’étend aux services russes eux-mêmes.

## 6.6 Gamaredon / Aqua Blizzard (FSB Centre 18)

**Mission** : ciblage massif continu de l’Ukraine. Cibles : institutions ukrainiennes (gouvernement, défense, sécurité, énergie, médias, ONG), diaspora ukrainienne.

**TTP signature** :

- **Phishing de masse** : volume extrêmement élevé, thèmes adaptés à l’actualité ukrainienne. Documents Office à modèle distant, archives et raccourcis LNK, contrebande HTML ; en 2025, exploitation de la faille WinRAR CVE-2025-8088.
- **Templates VBA** : Gamaredon maintient une bibliothèque de templates macros mise à jour régulièrement. Les macros sont relativement simples techniquement mais produites en volume.
- **Scripts VBS et PowerShell** : petits scripts de téléchargement et d’exécution, souvent peu obfusqués.
- **Infrastructure Telegram pour C2** : les implants lisent dans un canal Telegram l’adresse du serveur à contacter, ce qui permet d’en changer sans toucher à la victime. Le groupe utilise aussi les tunnels Cloudflare et le DNS sur HTTPS.
- **Persistence agressive** : Gamaredon réinfecte rapidement après éradication. Les victimes ukrainiennes rapportent des cycles infection/détection/éradication/réinfection qui se répètent en jours ou semaines.
- **Malwares signature** : **Pterodo / Pteranodon** (même famille), **GammaLoad**, **LitterDrifter** (ver USB) — moins sophistiqués que les outils SVR ou Sandworm, mais produits et renouvelés en volume.

**Particularité** : Gamaredon est le « marteau » là où Turla est le « scalpel ». Sophistication technique modeste, mais volume massif, persistance, et impact cumulé important. Le CERT-UA classe Gamaredon comme la menace cyber la plus continue contre l’Ukraine — pas la plus dangereuse individuellement, mais la plus omniprésente.

**OPSEC** : faible à moyenne. Pas d’effort majeur pour cacher l’origine — Gamaredon assume son rôle de « bruit de fond » plutôt que d’opération clandestine sophistiquée. Des artefacts linguistiques russes, des patterns d’horaires Moscou, et des réutilisations d’infrastructure sont fréquents.

**Évolution post-invasion** : volume massivement augmenté depuis février 2022. Gamaredon est l’acteur qui génère le plus grand volume de cyberactivité hostile contre l’Ukraine au quotidien. Adaptations techniques marginales (nouveaux thèmes de phishing, quelques variants de malware), mais continuité générale du modèle opérationnel.

## 6.7 Dragonfly / Energetic Bear / Berserk Bear

**Attribution** : **Centre 16 du FSB**, unité 71330. Établie par l’inculpation américaine rendue publique en mars 2022, reprise par le FBI en août 2025 pour le sous-ensemble **Static Tundra**.[^doj-fsb16-2][^static-tundra] Autres noms : Ghost Blizzard (Microsoft), Crouching Yeti (Kaspersky), Iron Liberty (Secureworks).

**Mission** : ciblage énergie historique. Reconnaissance et pré-positionnement dans le secteur énergie (électricité, pétrole, gaz, nucléaire) aux US et en Europe. Longtemps sans action destructive publiquement documentée, avec des patterns cohérents avec une préparation de capacités ; ce constat a changé avec l’attaque de décembre 2025 en Pologne (voir ci-dessous).

**TTP signature** :

- Watering hole sur des sites de publications industrielles fréquentés par les ingénieurs énergie.
- Compromission supply chain via des éditeurs de logiciels industriels (campagne Havex, 2013-2014 : installeurs piégés, dont celui d’**eWON Talk2M** en janvier 2014).
- Exploitation SMB, Mimikatz.
- Développement de connaissances opérationnelles sur les systèmes ICS des cibles (reconnaissance approfondie).
- **Équipements réseau en fin de vie** : exploitation de CVE-2018-0171 (Cisco Smart Install) et de communautés SNMP faibles pour copier des configurations en masse. Le FBI l’a constaté sur des milliers d’équipements américains.

**Campagnes majeures** :

- **Opérations énergie US 2017-2018** : advisory conjoint US-CERT/FBI en mars 2018 détaille une campagne russe de pré-positionnement dans le secteur énergie US, avec des accès confirmés dans plusieurs organisations.[^energie-us] Pas de destructive action.
- **Cibles énergie européenne** : ciblage documenté de sociétés énergie britanniques, allemandes, italiennes (2016-2020).
- **Campagne Havex / Dragonfly 2.0** : l’inculpation compte plus de 17 000 appareils infectés dans la première phase, puis plus de 3 300 utilisateurs visés dans plus de 500 organisations.
- **Secteur énergétique polonais (29 décembre 2025)** : attaque destructive contre plus de 30 parcs éoliens et photovoltaïques, une grande centrale de cogénération et une entreprise industrielle. Côté parcs, des équipements de contrôle ont été endommagés, sans arrêt de la production ; à la centrale, l’EDR a bloqué le wiper. [CERT Polska](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/) relie l’infrastructure au cluster Static Tundra / Berserk Bear / Dragonfly et y voit sa première action destructive décrite publiquement. [ESET](https://www.eset.com/us/about/newsroom/research/eset-research-russian-sandwormapt-attacks-energy-company-poland-with-dynowiper/) rapproche de son côté le wiper DynoWiper de Sandworm, avec une confiance moyenne. En juillet 2026, l’UE a tranché politiquement pour le Centre 16. Le désaccord technique, lui, est analysé au Ch.24.
- **Énergie britannique (juin 2026)** : attribuée en décembre 2026 au Centre 16, « presque certainement ». Effet limité ; Londres n’a publié ni le nom de la victime ni la méthode.[^uk-energie-2]
- **Orlen et Tauron (décembre 2026)** : cyberattaque contre le groupe énergétique polonais Orlen, raffinerie de Płock isolée du réseau, négoce de gaz suspendu. Soupçons russes dans la presse, **aucune attribution officielle** au 23 décembre 2026.

**Lecture** : ce service a changé de rôle. Pendant dix ans, Berserk Bear a accumulé des accès sans les utiliser. Depuis fin 2025, il détruit. C’est l’illustration la plus nette de ce que devient un pré-positionnement quand le commanditaire décide de l’activer.

**Star Blizzard / COLDRIVER / Callisto (FSB Centre 18)**

- **Cibles** : responsables politiques, chercheurs, journalistes, ONG, anciens du renseignement, d’abord au Royaume-Uni et aux États-Unis.
- **Méthode** : échange anodin et long avec une fausse identité connue de la cible, puis lien vers un document « protégé ». Vol du mot de passe et du second facteur, règle de transfert dans la boîte.
- **Hack-and-leak** : fuite de documents commerciaux anglo-américains avant les élections britanniques de 2019, publication d’e-mails de l’ancien chef du MI6 en 2022.
- **Adaptation** : après la saisie de plus de 100 domaines en octobre 2024, passage aux QR codes WhatsApp, puis aux fausses pages CAPTCHA (2025) et, en septembre 2026, à des archives protégées par mot de passe installant **CosmicPulse** (technique que Microsoft appelle RedFlick).
- **Signal et Telegram** : selon *Le Monde*, une unité du FSB a visé en 2026 des journalistes et un député français.

**Void Blizzard / Laundry Bear**

- Révélé en mai 2025 par les services néerlandais et Microsoft, actif depuis au moins avril 2024. Il a volé des données de la police néerlandaise.[^laundry]
- **Méthode** : cookies de session et identifiants achetés à des criminels, puis collecte massive et automatisée de courriels et de fichiers dans le cloud. Peu de technique, beaucoup de volume.
- Proche d’APT28 dans ses cibles, mais **distinct** selon La Haye. Vu en France en 2023-2024 selon l’ANSSI. Un avis conjoint de juillet 2026 décrit son exploitation de Zimbra (CVE-2025-66376).

**TsNIIKhM** : institut de recherche du ministère russe de la Défense, relié à **TRITON**, le code qui visait les automates de sécurité d’un site pétrochimique saoudien en 2017. Sanctions américaines en 2020, inculpation d’un de ses employés en 2022 (Ch.21).

## 6.8 Évolution de l’écosystème russe post-invasion ukrainienne

Post-février 2022, plusieurs évolutions structurantes :

**Intensification opérationnelle** : volume d’attaques historiquement élevé. L’Ukraine est l’environnement de confrontation cyber le plus intense au monde. Les groupes russes sont déployés à plein régime.

**Émergence d’Unit 29155** : publiquement documentée en 2024, avec une branche cyber active depuis au moins 2020.

**Sabotage hors d’Ukraine** : longtemps limité à l’espionnage et au DDoS, le risque pour l’Europe inclut depuis fin 2025 des attaques destructrices contre l’énergie. Le cyber s’ajoute à des sabotages physiques (incendies, colis piégés, câbles) souvent confiés à des recrues payées en ligne.

**Professionnalisation continue** : les unités 26165 et 74455 se sont tournées vers les routeurs, les webmails et les commandes natives plutôt que vers des codes spectaculaires. APT29 vise l’identité cloud et les téléphones.

**Visibilité accrue côté défense** : la coopération entre les services occidentaux et l’Ukraine (notamment via Microsoft Threat Intelligence, Mandiant, ESET) a produit un volume de documentation sans précédent sur les APT russes. Ce qui permet aux défenseurs occidentaux d’anticiper les tactiques.

En résumé : trois services, au moins huit modes opératoires, et des frontières qui bougent. La bonne question n’est pas « est-ce la Russie ? » mais « quel service, avec quelle mission ? ».

[^vaccins]: NCSC, [APT29 vise la recherche sur les vaccins](https://www.ncsc.gov.uk/news/advisory-apt29-targets-covid-19-vaccine-development), juillet 2020.
[^magicweb]: Microsoft, [MagicWeb](https://www.microsoft.com/en-us/security/blog/2022/08/24/magicweb-nobeliums-post-compromise-trick-to-authenticate-as-anyone/), 24 août 2022.
[^sunburst]: Mandiant, [analyse de SUNBURST](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor), 13 décembre 2020.
[^sunburst-bilan]: Maison-Blanche, [point de presse d'Anne Neuberger](https://bidenwhitehouse.archives.gov/briefing-room/press-briefings/2021/02/17/press-briefing-by-press-secretary-jen-psaki-and-deputy-national-security-advisor-for-cyber-and-emerging-technology-anne-neuberger-february-17-2021/), 17 février 2021 : environ 18 000 entités ont téléchargé la mise à jour.
[^gru-2018]: Département de la Justice, [douze officiers du GRU inculpés](https://www.justice.gov/archives/opa/pr/grand-jury-indicts-12-russian-intelligence-officers-hacking-offenses-related-2016-election), 13 juillet 2018.
[^bundestag]: Conseil de l'UE, [règlement d'exécution (UE) 2020/1536](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32020R1536) : attaque d'avril et mai 2015.
[^apt28-advisory]: CISA et partenaires, [campagne de l'unité 26165](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-141a), mai 2025 ; CERT-FR, [ciblage par APT28](https://cert.cyber.gouv.fr/cti/CERTFR-2025-CTI-007/), 2025.
[^moobot-2]: Département de la Justice, [démantèlement du botnet du GRU](https://www.justice.gov/archives/opa/pr/justice-department-conducts-court-authorized-disruption-botnet-controlled-russian), février 2024 (opération menée en janvier).
[^ukraine-2015]: CISA, [attaque contre le réseau électrique ukrainien](https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01) : environ 225 000 clients touchés.
[^notpetya-wired-2]: Wired, [*The Untold Story of NotPetya*](https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/), 2018.
[^notpetya-attr]: [Royaume-Uni](https://www.gov.uk/government/news/foreign-office-minister-condemns-russia-for-notpetya-attacks) et [Maison-Blanche](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/), déclarations du 15 février 2018.
[^viasat-eolien]: pv magazine, [effet sur les éoliennes allemandes](https://www.pv-magazine.com/2022/03/01/satellite-cyber-attack-paralyzes-11gw-of-german-wind-turbines), 1er mars 2022.
[^unit-29155]: CISA et partenaires, [l'unité 29155 du GRU](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-249a), septembre 2024.
[^turla-attck]: MITRE ATT&CK, [Turla (G0010)](https://attack.mitre.org/groups/G0010/).
[^energie-us]: CISA et FBI, [activité russe contre le secteur de l'énergie](https://www.cisa.gov/news-events/alerts/2018/03/15/russian-government-cyber-activity-targeting-energy-and-other-critical-infrastructure-sectors), 15 mars 2018.
[^claude-russie]: The Record, [des espions liés à la Russie ont utilisé Claude](https://therecord.media/anthropic-russia-hackers-claude), septembre 2026.
[^fr-apt28]: Ministère de l'Europe et des Affaires étrangères, [attribution d'APT28 au GRU](https://www.diplomatie.gouv.fr/fr/dossiers-pays/russie/evenements/evenements-de-l-annee-2025/article/russie-attribution-de-cyberattaques-contre-la-france-au-service-de), 29 avril 2025 ; CERT-FR, [CERTFR-2025-CTI-007](https://www.cert.ssi.gouv.fr/cti/CERTFR-2025-CTI-007/).
[^apt28-dns-2]: NCSC, [APT28 détourne le DNS de routeurs](https://www.ncsc.gov.uk/news/apt28-exploit-routers-to-enable-dns-hijacking-operations), 7 avril 2026.
[^sandworm-2022]: Mandiant, [Sandworm perturbe le réseau électrique ukrainien](https://cloud.google.com/blog/topics/threat-intelligence/sandworm-disrupts-power-ukraine-operational-technology), novembre 2023.
[^apolloshadow]: Microsoft, [*Frozen in transit*, la campagne de Secret Blizzard contre les diplomates](https://www.microsoft.com/en-us/security/blog/2025/07/31/frozen-in-transit-secret-blizzards-aitm-campaign-against-diplomats/), 31 juillet 2025.
[^c4-turla-2]: C4 / CERT-FR, [ciblage d'entités françaises au moyen de Turla](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-004/), CERTFR-2026-CTI-004, 13 juillet 2026.
[^doj-fsb16-2]: Département de la Justice, [quatre agents russes inculpés pour des attaques contre l'énergie](https://www.justice.gov/archives/opa/pr/four-russian-government-employees-charged-two-historical-hacking-campaigns-targeting-critical), 24 mars 2022.
[^static-tundra]: Cisco Talos, [Static Tundra](https://blog.talosintelligence.com/static-tundra/), 20 août 2025, publié en même temps que l'alerte du FBI.
[^uk-energie-2]: Infosecurity Magazine, [Londres attribue au Centre 16 du FSB une attaque contre l'énergie](https://www.infosecurity-magazine.com/news/uk-fsb-centre-16-energy-cyber/), décembre 2026 ; [déclaration française de solidarité](https://uk.diplomatie.gouv.fr/en/paris-expresses-its-solidarity-uk-after-it-attributes-cyber-attack-fsb-centre-16).
[^laundry]: AIVD et MIVD, [Laundry Bear](https://therecord.media/laundry-bear-void-blizzard-russia-hackers-netherlands), 27 mai 2025, via The Record.

-----
