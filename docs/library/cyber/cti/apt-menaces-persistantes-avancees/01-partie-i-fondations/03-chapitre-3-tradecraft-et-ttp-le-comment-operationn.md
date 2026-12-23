---
title: 'Chapitre 3 — Tradecraft et TTP : le comment opérationnel'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 3.1 La Pyramide de la Douleur

La **Pyramide de la Douleur** (David Bianco, 2013)[^pyramide] hiérarchise les indicateurs défensifs par leur coût pour l’attaquant quand ils sont brûlés.

|Niveau                  |Type d’indicateur   |Coût pour l’attaquant                                 |Durée de vie    |
|------------------------|--------------------|------------------------------------------------------|----------------|
|Base (peu douloureux)   |Hash de fichier     |Trivial (recompiler)                                  |Minutes à heures|
|                        |IP                  |Faible (changer de VPS)                               |Heures à jours  |
|                        |Nom de domaine      |Faible (acheter un nouveau)                           |Jours à semaines|
|                        |Artefact réseau/hôte|Modéré (adapter l’implant)                            |Semaines à mois |
|                        |Outils              |Fort (développer de nouveau)                          |Mois à années   |
|Sommet (très douloureux)|TTP / tradecraft    |Maximum (changer les pratiques, former les opérateurs)|Années          |

La leçon défensive fondamentale : **détecter des hashes et des IP, c’est imposer une gêne d’une journée à l’attaquant. Détecter des TTP, c’est imposer un coût qui peut lui prendre des mois à absorber.** La CTI moderne oriente l’effort vers le haut de la pyramide — c’est pour cela qu’ATT&CK est devenu le langage partagé.

Pour l’analyste APT, cela signifie : un IoC (hash, IP) est utile pour une détection immédiate, mais le renseignement qui produit une valeur durable est la description des TTP. Un rapport CTI qui liste 50 hashes a peu de valeur dans trois mois ; un rapport qui décrit précisément comment APT29 abuse des tokens SAML reste utile cinq ans.

## 3.2 Living off the Land (LotL)

Le **Living off the Land** est la pratique qui consiste à atteindre ses objectifs en utilisant exclusivement les outils légitimes présents sur le système, sans déposer de malware custom. L’avantage est la discrétion — aucun binaire suspect à détecter par signature. L’inconvénient est la traçabilité : les commandes restent loguées, et la détection se fait par anomalie comportementale.

Les **LOLBins** sont les binaires Windows qui peuvent être détournés : rundll32, regsvr32, mshta, msiexec, installutil, wmic, PowerShell, cmd, certutil, bitsadmin, schtasks, sc.exe. Le projet **LOLBAS** (lolbas-project.github.io) maintient un catalogue exhaustif avec les techniques de détournement.

Le **LotL dominant** (très peu de code propre) est une signature des acteurs les plus prudents. **Volt Typhoon** en est l’exemple canonique : commandes natives et comptes légitimes pour l’essentiel. Mais « aucun outil » est inexact : l’avis conjoint de février 2024 cite des webshells, le proxy FRP, Impacket et Mimikatz. **APT29** pratique un LotL partiel : code propre pour l’accès, outils natifs ensuite. **Sandworm** combine LotL et code dédié (wipers, outils OT). Depuis 2022, il déclenche aussi la fonction native MicroSCADA pour ouvrir des disjoncteurs : le LotL existe donc aussi en milieu industriel.

Pour la défense, le LotL déplace l’effort vers la **détection comportementale** : surveiller les utilisations anormales des LOLBins (PowerShell exécuté depuis un processus inhabituel, rundll32 avec des paramètres suspects, certutil utilisé pour télécharger un fichier — un usage rare pour cet outil administratif).

Deux compléments utiles aux LOLBins : **GTFOBins** pour Linux, **LOLDrivers** pour les pilotes vulnérables. Sur un équipement réseau, l’équivalent du LotL consiste à utiliser la capture de paquets, les tunnels GRE ou le conteneur Guest Shell du constructeur (Ch.10).

## 3.3 Credential access : l’arsenal moderne

Le credential access mérite un traitement détaillé car c’est la phase la plus sensible et la plus défendable.

**Mimikatz** (Benjamin Delpy, 2011) est l’outil emblématique — extraction de credentials depuis LSASS, génération de Golden Tickets et Silver Tickets, Pass-the-Hash, Pass-the-Ticket, DCSync. Détecté par les EDR modernes, il est souvent remplacé par des **réimplémentations furtives** : NanoDump (dump de LSASS en évitant les méthodes surveillées), SafetyKatz (Mimikatz refondu en C#), Rubeus (Kerberos-focused), Impacket (Python toolkit complet utilisé par quasi tous les opérateurs offensifs).

**DCSync** (T1003.006) : technique qui simule un contrôleur de domaine demandant une réplication, pour récupérer les hashs NTLM de tous les comptes du domaine. Nécessite les droits de réplication (Replicating Directory Changes / Replicating Directory Changes All). Une fois le DCSync réussi, l’attaquant a les hashs de tous les comptes, y compris le compte KRBTGT — qui permet les Golden Tickets.

**Golden Ticket** (T1558.001) : forgeage d’un ticket Kerberos TGT valide avec la clé du compte KRBTGT. L’attaquant peut se présenter comme n’importe quel utilisateur, pour une durée de son choix (dix ans par défaut dans Mimikatz).

- **Ce qu’il évite** : l’étape d’authentification initiale. Le contrôleur ne voit donc pas de demande de TGT (événement 4768).
- **Ce qu’il n’évite pas** : il doit toujours demander ses tickets de service au contrôleur (événement 4769). Un 4769 sans 4768 préalable est un indice, à corréler sur tous les contrôleurs.
- **Remédiation** : changer deux fois le mot de passe KRBTGT, en laissant passer entre les deux au moins la durée de vie maximale des tickets (10 heures par défaut) et la réplication.

**Silver Ticket** (T1558.002) : forgeage d’un ticket Kerberos de service pour un service spécifique, en utilisant le hash du compte de service. Moins puissant qu’un Golden Ticket mais moins détectable (ne sollicite pas le DC).

**Kerberoasting** (T1558.003) : demander des tickets Kerberos (TGS) pour des comptes de service ayant un SPN, puis cracker les hashs hors ligne. Fonctionne si les comptes de service ont des mots de passe faibles — ce qui est fréquent historiquement. Défense : comptes de service gérés (gMSA) ou mots de passe longs et aléatoires. Depuis les mises à jour de 2026, les contrôleurs de domaine n’émettent plus par défaut de tickets de service en RC4, le format le plus facile à casser.[^rc4] Une configuration explicite peut le réactiver, et un mot de passe faible reste cassable en AES.

**AS-REP Roasting** (T1558.004) : cibler les comptes qui n’exigent pas de pré-authentification Kerberos (setting « Do not require Kerberos preauthentication »). Pour ces comptes, un attaquant peut demander directement un AS-REP chiffré avec le hash du compte, et le cracker hors ligne. Défense : éliminer le setting sauf usage documenté.

**Pass-the-Hash** (T1550.002) : s’authentifier avec un hash NTLM sans jamais avoir le mot de passe en clair. Fonctionne pour des services qui acceptent NTLM.

**Pass-the-Ticket** (T1550.003) : réutiliser un ticket Kerberos volé sur une autre machine.

**Overpass-the-Hash** : utiliser un hash NTLM pour demander un ticket Kerberos — permet de passer de NTLM à Kerberos quand seule la deuxième authentification est acceptée.

**Dans le cloud**, l’arsenal évolue : vol de **Primary Refresh Tokens** (Azure AD), **Golden SAML** (T1606.002, forgeage de jetons SAML avec la clé volée d’ADFS — pivot de SolarWinds), vol de cookies de session (**pass-the-cookie** — contourne la MFA en réutilisant des sessions authentifiées), abus d’**applications OAuth** sur-permissives (technique APT29 récurrente).

**Clés de signature** : c’est le niveau au-dessus du mot de passe. Storm-0558 a forgé des jetons d’accès à Exchange Online avec une clé de Microsoft (2023) ; ToolShell volait les clés de machine de SharePoint ; BRICKSTORM a servi à exporter les clés d’un serveur ADFS. Une clé volée donne des accès parfaitement valides : seule sa **rotation** les révoque.

## 3.4 Persistence moderne

La persistence moderne va bien au-delà des clés Run/RunOnce classiques.

**DLL Sideloading** (T1574.001, où ATT&CK a fusionné l’ancienne T1574.002) : placer une DLL malveillante dans le même répertoire qu’une application légitime qui la charge par défaut au lancement. L’application légitime exécute la DLL, qui est donc exécutée dans le contexte du processus légitime. Les APT chinoises en font un usage massif — il est difficile à détecter car la DLL n’est pas exécutée directement, elle est chargée par un processus signé et de confiance.

**COM Hijacking** (T1546.015) : détourner une clé de registre COM pour pointer vers un CLSID malveillant, qui sera chargé quand un composant COM légitime est invoqué par une application Windows normale.

**WMI Event Subscription** (T1546.003) : créer un consommateur WMI qui se déclenche sur un événement système (démarrage, connexion utilisateur, à une heure précise). Exécute le code malveillant sans fichier persistant facilement identifiable.

**Scheduled Tasks** (T1053) : tâches planifiées Windows, avec des mécanismes récents de création sans écrire dans le registre visible (Task Scheduler 2.0 COM interfaces).

**Service Creation / Modification** (T1543.003) : créer un service Windows qui exécute le malware à chaque démarrage, ou modifier un service existant. Techniques avancées : modifier le ServiceDll d’un service svchost.exe existant.

**Scheduled Tasks avec déclencheurs inhabituels** : tâches déclenchées à la connexion d’un périphérique USB, à une heure précise, à un événement du journal système.

**Bootkits / Rootkits UEFI** (T1542) : persistence au niveau du firmware. Survit à la réinstallation complète de l’OS. Techniquement complexe mais démontré : LoJax (APT28, 2018), MoonBounce (APT41, 2022), CosmicStrand (acteur sinophone, 2022).

Trois niveaux à ne pas confondre, car la remédiation diffère :

- **Implant dans la puce SPI** (LoJax, MoonBounce, CosmicStrand) : survit au changement de disque. Il faut réécrire le firmware avec une image saine, ou remplacer la carte mère.
- **Bootkit sur la partition EFI** (BlackLotus, ESPecter) : il est sur le disque. Une réinstallation qui recrée la partition EFI le supprime ; il faut aussi appliquer les révocations Secure Boot.
- **Firmware d’équipement réseau** (Cisco ASA avec RayInitiator en 2025, images de routeur modifiées par BlackTech) : survit au redémarrage et à la mise à niveau. L’intégrité se vérifie avec la procédure du constructeur.

**Hyperviseurs** : BRICKSTORM et les outils d’UNC3886 s’installent dans vCenter ou ESXi, hors de vue de l’EDR des machines virtuelles. L’attaquant peut cloner un contrôleur de domaine éteint et en extraire la base Active Directory sans toucher au système en service.[^brickstorm]

**Cloud persistence** : création de comptes de service Azure AD avec permissions étendues, enregistrement d’applications OAuth avec consentement administrateur, ajout de comptes aux rôles privilégiés d’Entra ID. Une compromission cloud bien installée peut survivre à la réinstallation complète de tous les endpoints.

## 3.5 Defense evasion

La defense evasion (tactiques Stealth et Defense Impairment depuis ATT&CK v19) évolue en symbiose avec les EDR et les mécanismes de détection.

**Obfuscation** (T1027) à plusieurs niveaux : scripts PowerShell en base64 (détecté par beaucoup d’EDR aujourd’hui, donc combiné avec d’autres techniques), obfuscation XOR, chiffrement AES des payloads, strings chiffrées dans les binaires, noms de variables et fonctions randomisés, control-flow flattening.

**Signed Binary Proxy Execution** (T1218) : détourner des binaires Windows signés pour exécuter du code malveillant. Outil de référence : InstallUtil.exe, MSBuild.exe, RegAsm.exe, rundll32.exe, mshta.exe. L’exécution apparaît comme provenant d’un binaire légitime signé par Microsoft, ce qui contourne beaucoup de contrôles.

**Process Injection** (T1055) : injecter du code dans un processus légitime déjà en cours (explorer.exe, svchost.exe, un processus Office). Variantes techniques : classic DLL injection, reflective DLL injection, process hollowing, AtomBombing, Early Bird APC injection, Module Stomping. Chaque nouvelle technique cherche à échapper aux contrôles EDR de la génération précédente.

**EDR Bypass** : désactivation de l’EDR via des privilèges élevés, exploitation de vulnérabilités dans les drivers EDR eux-mêmes (technique « Bring Your Own Vulnerable Driver » — BYOVD, où l’attaquant déploie un driver signé mais vulnérable pour obtenir un contexte kernel et désactiver l’EDR). Cas célèbre : **RTCore64.sys** exploité par plusieurs acteurs, **PROCEXP.SYS** (un driver Sysinternals abusé). Le rançongiciel RobbinHood a popularisé la méthode en 2020 ; Lazarus l’a employée avec un pilote Dell. Parade : la liste de blocage des pilotes vulnérables de Microsoft, avec l’intégrité du code protégée par l’hyperviseur (HVCI).

**Timestomping** (T1070.006) : modifier les timestamps des fichiers malveillants pour qu’ils ressemblent à des fichiers système anciens, échappant aux analyses temporelles des investigateurs.

**Log Clearing** (T1685.005) : nettoyage des logs Windows (Security, System, Application, Sysmon). Détectable si les logs sont exfiltrés en temps réel vers un SIEM — d’où l’importance du log forwarding.

**Masquerading** (T1036) : nommer les fichiers malveillants avec des noms de binaires légitimes (svchost.exe placé dans un répertoire non standard, fichier malveillant nommé « Microsoft Update »), ou modifier les métadonnées (champ Description, CompanyName).

**Anti-forensics** : détection de sandbox / VM (l’implant refuse de s’exécuter si l’environnement ressemble à une sandbox analyste), effacement auto après un délai si pas de C2 reçu, mécanismes de kill switch.

## 3.6 Command and Control moderne

Le C2 moderne a évolué pour rendre la détection réseau beaucoup plus difficile.

**HTTPS comme standard** : la quasi-totalité des C2 APT passent par HTTPS, avec des certificats Let’s Encrypt (gratuits, faciles à obtenir). Le contenu est chiffré, seul le domaine/SNI et les patterns de trafic sont visibles au défenseur sans déchiffrement.

**Catégorisation des domaines** : les attaquants enregistrent des domaines plausibles (lookalike des marques connues, domaines techniques type `cdn-updates-microsoft.net`, domaines dans des TLD peu surveillés). Les domaines récents sont suspects, d’où la mise en **aging** — l’acteur enregistre un domaine, le laisse « vieillir » plusieurs mois sans activité, puis l’active.

**Domain Fronting** (T1090.004) : le client annonce un domaine anodin dans la partie visible de la connexion (DNS et champ **SNI** de TLS), puis demande un autre domaine dans l’en-tête **Host** de la requête HTTP, chiffrée. Le CDN, qui héberge les deux, achemine selon le Host. Un observateur réseau ne voit que le domaine anodin.

- Très utilisé de 2015 à 2018, puis interdit par la plupart des grands CDN.
- **Variantes actuelles** : domaine caché derrière un CDN légitime, fonctions sans serveur (Cloudflare Workers, fonctions Azure), tunnels de développement (Dev Tunnels de VS Code, cloudflared).
- **Détection** : l’inspection TLS permet de comparer SNI et Host ; sans elle, il reste le processus à l’origine de la connexion.

**Abus de services légitimes** (T1102) : utiliser Slack, Discord, Telegram, GitHub, Pastebin, Google Drive, OneDrive, Dropbox comme canaux C2. Le trafic semble légitime, les domaines sont blanc-listés par défaut. APT29 excelle dans cette technique : charges utiles récupérées sur Dropbox, Trello ou Notion. Autres exemples récents : Google Agenda (APT41), Google Sheets, dépôts GitHub, et la blockchain elle-même : des acteurs nord-coréens stockent du code dans des contrats intelligents (**EtherHiding**), que personne ne peut faire retirer.

**DNS Tunneling** (T1071.004) : encoder les données dans les requêtes DNS (particulièrement les requêtes TXT et CNAME). Lent (limité par la taille des enregistrements et le throughput DNS), mais très difficile à bloquer car le DNS doit rester fonctionnel pour le réseau. Souvent utilisé comme canal secondaire en cas de blocage du canal primaire.

**Réseaux de relais** (ORB, *operational relay box*, ou « réseaux clandestins » dans les avis officiels) : l’attaquant passe par des routeurs de particuliers, des caméras ou des serveurs loués, et sort près de sa victime, avec une adresse de fournisseur d’accès ordinaire.

- **Botnet KV** (Volt Typhoon) : routeurs Cisco RV320/RV325, Netgear ProSAFE et DrayTek en fin de vie. Démantelé par le FBI en décembre 2023-janvier 2024.[^kv-botnet]
- **MooBot** (APT28) : routeurs Ubiquiti Edge OS déjà infectés par des criminels, puis repris par le GRU. Nettoyé en janvier 2024.[^moobot]
- **Raptor Train** (Flax Typhoon) : plus de 200 000 appareils, géré par une **entreprise** chinoise, Integrity Technology Group.
- **Silent Train** (Volt Typhoon, révélé en octobre 2026) : plus de 27 types d’appareils, jusqu’à six rebonds, sessions à usage unique.[^silent-train]
- **Routeurs détournés par leur DNS** (APT28, 2026) : la configuration DNS de routeurs TP-Link est modifiée pour envoyer les victimes vers de faux portails et voler leurs jetons.[^apt28-dns]

**Ce que cela change pour la défense.** En avril 2026, seize agences de dix pays ont averti que la plupart des acteurs chinois utilisent ces réseaux, et qu’un même réseau sert à plusieurs groupes.[^reseaux-clandestins] Deux conséquences :

- Une adresse IP malveillante perd sa valeur en quelques jours (« extinction des IoC ») et ne désigne plus un groupe.
- Le blocage géographique ne protège plus. Il faut connaître les connexions **habituelles** de chaque compte et traiter une adresse résidentielle sur un accès d’administration comme une anomalie.

**Beaconing** : le pattern temporel est caractéristique. Interval de 30 minutes à 24 heures pour les opérations patientes ; quelques secondes pour l’interactif. **Jitter** (variation aléatoire) ajouté pour éviter la détection par analyse de périodicité. La détection statistique du beaconing (RITA, machine learning sur les timeseries de connexions) est une parade efficace — d’où les attaquants expérimentent des patterns moins réguliers (beacon irrégulier, synchronisation avec les horaires de travail pour se fondre).

## 3.7 OPSEC des attaquants sophistiqués

L’OPSEC distingue l’APT mature de l’amateur.

**Infrastructure compartimentée** : chaque opération a sa propre infrastructure C2, ses propres domaines, ses propres identités fictives. Une compromission découverte sur une cible ne propage pas le risque aux autres opérations. Les ORB font exactement l’inverse : ils mélangent volontairement plusieurs groupes sur la même infrastructure, ce qui brouille l’attribution d’une autre façon.

**Infrastructure renouvelable** : les domaines, IP, certificats sont prévus pour être jetables. Quand une infrastructure est brûlée publiquement, l’opérateur migre vers une infrastructure de remplacement déjà préparée.

**Opérateurs formés** : les APT matures ont des opérateurs entraînés, qui connaissent les techniques récentes, testent leurs actions avant de les déployer, et évitent les erreurs de débutant. Les services étatiques investissent dans la formation continue.

**Séparation des rôles** : développeurs de malware, opérateurs d’intrusion, analystes du renseignement collecté sont des rôles distincts. Le développeur ne sait pas quelle cible utilisera son implant ; l’opérateur ne voit pas le renseignement final. Cette compartimentation limite l’impact d’une trahison ou d’une infiltration.

**Heures de travail** : les opérateurs étatiques travaillent à des heures de bureau du pays sponsor. Les analyses timing ont permis d’identifier des fuseaux horaires : APT29 travaille aux heures de Moscou, les APT chinoises aux heures de Pékin (avec des variations selon les bureaux régionaux MSS), Lazarus aux heures de Pyongyang. Ce signal, seul, n’est pas probant — il peut être manipulé — mais il contribue au faisceau d’attribution.

**Langage et artefacts culturels** : les commentaires dans le code, les noms de variables, les chaînes de debug trahissent parfois la langue maternelle de l’opérateur. Les APT sophistiquées nettoient systématiquement ces artefacts, mais les erreurs arrivent.

## 3.8 L’ATT&CK framework en pratique

ATT&CK est à la fois un langage commun et une base de connaissance exploitable opérationnellement.

**Lire une matrice ATT&CK** : les colonnes sont les 15 tactiques (objectifs adversaires), les lignes sous chaque colonne sont les techniques et sous-techniques. Une intrusion est « cartographiée » en sélectionnant les techniques effectivement observées.

**Utiliser ATT&CK pour la défense** : mapper les détections existantes (quelles techniques votre SIEM/EDR/NDR détecte déjà, avec quelle fiabilité), identifier les **gaps** (quelles techniques importantes ne sont pas détectées), construire un **détection roadmap** priorisé par fréquence d’usage et impact. Des outils comme **ATT&CK Navigator** permettent la visualisation interactive.

**Prioriser par acteur** : les techniques utilisées par les acteurs pertinents pour votre secteur/géographie sont à prioriser. Si vous êtes un opérateur énergie européen, les TTP de Berserk Bear / Static Tundra, de Sandworm et de Volt Typhoon sont plus importantes que les TTP d’APT32 (Vietnam) ou d’un groupe régional ciblant l’Amérique latine. **ATT&CK Groups** liste pour chaque groupe les techniques documentées — point de départ pour une priorisation.

**Ingérer les rapports CTI via ATT&CK** : un bon rapport CTI d’incident référence les TTP observées par leur identifiant ATT&CK. Cela permet de confronter rapidement les TTP au profil connu de groupes, et de construire des détections transférables d’un incident à l’autre.

**Les matrices spécialisées** : ATT&CK ICS (pour l’OT, voir Ch.20-21), ATT&CK Mobile (pour iOS/Android), ATT&CK Cloud (intégré à Enterprise mais avec des techniques spécifiques par plateforme). À chaque environnement sa grammaire.

La maturité CTI d’une organisation se mesure notamment à sa capacité à parler ATT&CK : non seulement connaître les techniques, mais les utiliser pour prioriser défenses, détections, exercices, et communications avec les partenaires.

[^pyramide]: D. Bianco, [*The Pyramid of Pain*](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html), 1er mars 2013.
[^kv-botnet]: Département de la Justice, [démantèlement du botnet KV](https://www.justice.gov/archives/opa/pr/us-government-disrupts-botnet-peoples-republic-china-used-conceal-hacking-critical), janvier 2024.
[^moobot]: Département de la Justice, [démantèlement du botnet du GRU](https://www.justice.gov/archives/opa/pr/justice-department-conducts-court-authorized-disruption-botnet-controlled-russian), février 2024 (opération menée en janvier).
[^rc4]: Microsoft, [gestion de l'usage de RC4 par le KDC](https://support.microsoft.com/kb/5073381), KB5073381.
[^brickstorm]: CISA, NSA et Centre canadien pour la cybersécurité, [rapport d'analyse BRICKSTORM](https://media.defense.gov/2025/Dec/04/2003834878/-1/-1/0/malware-analysis-report-brickstorm-backdoor.PDF), AR25-338A, 4 décembre 2025.
[^silent-train]: Help Net Security, [Silent Train, le réseau de relais de Volt Typhoon](https://www.helpnetsecurity.com/2026/10/29/volt-typhoon-silent-train-relay-network/), 29 octobre 2026, d'après Lumen.
[^apt28-dns]: NCSC, [APT28 détourne le DNS de routeurs](https://www.ncsc.gov.uk/news/apt28-exploit-routers-to-enable-dns-hijacking-operations), 7 avril 2026.
[^reseaux-clandestins]: NCSC, CISA et partenaires, [se défendre contre les réseaux clandestins liés à la Chine](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-113a), 23 avril 2026.

-----
