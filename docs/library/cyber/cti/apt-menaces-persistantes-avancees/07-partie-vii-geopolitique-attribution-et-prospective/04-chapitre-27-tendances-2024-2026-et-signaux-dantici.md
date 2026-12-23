---
title: Chapitre 27 — Tendances 2024-2026 et signaux d’anticipation
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VII — Géopolitique, attribution et prospective
  - index.md
---

## 27.1 Exploitation massive des appliances edge

La tendance n°1 du paysage cyber contemporain : l’**exploitation des appliances edge exposées sur Internet**. VPN, firewalls, passerelles mail, appliances de sécurité elles-mêmes sont devenues le vecteur d’entrée privilégié des APT sophistiquées.

En 2025, l’exploitation de failles était la première porte d’entrée relevée par Mandiant : **32 %** des intrusions dont l’origine est connue.[^mtrends26-2]

**Vagues notables 2023-2026** :

- **Ivanti Connect Secure** : CVE-2023-46805, CVE-2024-21887, CVE-2024-21893. Exploitées d’abord par **UNC5221** (Chine), puis par beaucoup d’autres après divulgation, début 2024.[^ivanti] Nouvelle vague en 2025 (CVE-2025-0282, CVE-2025-22457).
- **Fortinet FortiOS** : CVE-2022-42475, exploitée par un acteur chinois avec l’implant **COATHANGER**, qui survit aux mises à jour (renseignement néerlandais, 2024).
- **Citrix ADC/NetScaler** : CVE-2023-4966 (« Citrix Bleed ») vole des **sessions déjà authentifiées** : corriger sans fermer les sessions ne suffit pas. Exploitée notamment par des affiliés de LockBit. Même logique avec CVE-2025-5777 en 2025.
- **Barracuda Email Security Gateway** : CVE-2023-2868 exploitée par UNC4841 (Chine) pendant 8 mois avant découverte.[^barracuda]
- **Palo Alto GlobalProtect** : CVE-2024-3400 exploitée dès le 26 mars 2024, avant sa divulgation le 12 avril.[^panos]
- **Cisco IOS XE** : CVE-2023-20198, exploitée en masse fin 2023, puis réutilisée par Salt Typhoon.
- **SharePoint sur site (juillet 2025)** : ToolShell, exploitée par trois acteurs chinois. Le vol des **clés machine** permet de revenir après le correctif.
- **Cisco ASA (2024 et 2025)** : campagne ArcaneDoor, avec modification du micrologiciel de démarrage.
- **PHP2Shell (octobre 2026)** et **NemesIIS (décembre 2026)** : pour la seconde, tentatives en France **treize heures** après le correctif.[^cti011]
- **VMware vCenter (novembre 2026)** : CVE-2026-123890, exploitée depuis septembre par des acteurs liés à la Chine.[^vcenter]

**Pourquoi cette concentration** :

- **Pas d’EDR sur les appliances** : les appliances réseau ne peuvent pas faire tourner d’agents de détection endpoint. La visibilité est limitée aux logs (parfois insuffisants).
- **Exposition Internet par construction** : une VPN gateway doit être accessible depuis Internet, donc exposée aux scans massifs des attaquants.
- **Credentials privilégiés en aval** : compromettre une appliance de sécurité donne souvent un accès privilégié au réseau interne (VPN → accès réseau, firewall → capacité de manipulation des flux, passerelle mail → accès aux communications).
- **Patching complexe** : les appliances sont souvent en production continue, leur patching est planifié et parfois retardé.
- **Vulnérabilités nombreuses** : les appliances de sécurité ont des vulnérabilités comme les autres logiciels — le paradoxe consiste à ce que les outils de défense deviennent des vecteurs d’attaque.

**Défense** : quatre réflexes précis.

- **Sortir l’interface d’administration d’Internet**, sans exception.
- **Exporter les journaux** : ceux de l’équipement sont effacés les premiers.
- **Après un correctif de faille exploitée, supposer l’intrusion** : fermer toutes les sessions, renouveler secrets, certificats et comptes de service, vérifier l’intégrité avec l’outil de l’éditeur, réinstaller en cas de doute.
- **Savoir couper** : le C4 recommande de pouvoir isoler sans délai tout système d’Internet, car le correctif arrive parfois après l’attaque.

## 27.2 Ciblage de l’identité cloud

L’**identité cloud** est devenue le nouveau périmètre. Les APT ciblent massivement Azure AD/Entra ID, les tokens SAML/OAuth, les mécanismes MFA.

**Tactiques dominantes** :

- **Password spraying sur Azure AD** : volume massif, taux de succès faible par tentative mais cumul efficace. APT33 (Iran) et APT29 (Russie, contre Microsoft fin 2023) l’ont utilisé.
- **Abus OAuth** : création d’applications OAuth malveillantes ou détournement d’applications existantes avec des permissions Graph API excessives. Accès persistant sans mot de passe, contourne la MFA. Très utilisé par APT29.
- **Code d’appareil** (*device code phishing*) : la victime saisit un code sur la **vraie** page Microsoft et autorise l’appareil de l’attaquant. Le lien est légitime, donc les conseils habituels échouent. Campagne Storm-2372, 2025.
- **Mot de passe d’application** : en 2025, UNC6293 a convaincu des universitaires de créer ce mot de passe, qui échappe à la MFA, et de l’envoyer.
- **Vol de tokens (pass-the-cookie, pass-the-token)** : réutilisation de sessions authentifiées volées via infostealers ou AitM phishing. Contourne la MFA.
- **AitM phishing avec Evilginx et équivalents** : proxy malveillant qui intercepte les credentials ET les cookies de session. Contourne la MFA. Utilisé massivement par acteurs étatiques et cybercriminels.
- **GoldenSAML** : forgeage de tokens SAML via compromission d’ADFS. Connue par SolarWinds. En 2025, des clés ADFS ont encore été exportées dans des intrusions BRICKSTORM.
- **MFA fatigue** : bombardement de notifications push pour inciter la victime à en accepter une par lassitude. Technique de base mais efficace.
- **Compromission de comptes de service** : les comptes de service (applications, systèmes) ont souvent des permissions larges et des mécanismes d’authentification plus faibles (clés API, secrets partagés).
- **Console de gestion détournée** : en mars 2026, l’attaque iranienne contre Stryker a effacé des dizaines de milliers d’appareils avec Intune, sans logiciel malveillant (Ch.14).

**Vulnérabilité structurelle** : une compromission cloud bien installée peut survivre à la réinstallation complète de tous les endpoints. La remédiation nécessite de révoquer les tokens, recréer les applications OAuth, auditer les permissions, changer les secrets — opérations complexes et souvent incomplètes.

**Défense** :

- **MFA résistant au phishing** : FIDO2, WebAuthn, clés matérielles ou passkeys. Résiste à l’AitM, **à condition de supprimer les méthodes de secours** plus faibles. Ne protège ni d’un jeton volé sur le poste, ni du code d’appareil.
- **Conditional Access** : exiger un appareil géré, bloquer le flux par code d’appareil, lier les jetons à la machine quand c’est possible.
- **Monitoring OAuth et consents** : détecter les applications OAuth avec consent admin, les permissions Graph API excessives, les anomalies d’authentification.
- **Privileged Identity Management (PIM)** : activation just-in-time des rôles privilégiés, pas de standing admin.
- **Double validation** des actions massives dans la console de gestion des appareils.
- **Comptes de secours** (*break glass*) : deux, hors fédération, avec clé matérielle, et une alerte à chaque usage.
- **Identity threat detection** : outils dédiés (Microsoft Defender for Identity, CrowdStrike, Okta).

## 27.3 Convergence crime-État

La **convergence entre cybercrime et action étatique** est une tendance structurelle déjà largement évoquée dans les parties précédentes.

**Manifestations principales** :

- **APT41** (Chine) : double mission espionnage/cybercrime personnel assumée.
- **Ransomware russophone sous tolérance tacite** : Qilin, Akira, Play, Cl0p, LockBit. ALPHV (2024), Black Basta et BlackSuit, ex-Royal (2025) ont disparu ; leurs affiliés travaillent ailleurs.
- **DPRK/Lazarus** : méthode criminelle (cybervol crypto), finalité étatique (financement régime).
- **Groupes étatiques et rançongiciels** : Moonstone Sleet (Corée du Nord) a déployé Qilin ; des outils de modes opératoires chinois ont été vus avec RA World et NailaoLocker.
- **Courtiers d’accès liés à un État** : le CERT-FR soupçonne l’opérateur de **Houken** de revendre des accès à des clients étatiques.
- **Infostealers et IAB** : cybercriminels qui fournissent involontairement des accès aux APT étatiques via la revente sur marchés dark web.
- **Hacktivisme instrumentalisé** : KillNet, NoName057(16), IT Army of Ukraine.

**Implications** :

- **Attribution plus complexe** : face à une compromission, distinguer si l’acteur est purement criminel, purement étatique, ou entre les deux est souvent difficile.
- **Réponse adaptée** : les mesures qui fonctionnent contre le cybercrime (démantèlements d’infrastructure, sanctions économiques) sont moins efficaces contre les APT étatiques. Les mesures diplomatiques qui fonctionnent contre les APT sont sans effet sur les cybercriminels. La zone grise nécessite des approches mixtes.
- **Tendance à la professionnalisation** : le cybercrime devient plus sophistiqué sous l’influence des TTP étatiques ; les APT empruntent les techniques criminelles (infostealers, IAB) pour l’efficacité.

**Trajectoire 2024-2026** : la convergence s’approfondit. Conséquence pratique : ne pas classer trop vite un rançongiciel ou un cryptomineur en « simple crime ». Vérifier qui était entré avant.

## 27.4 LotL comme standard

Le **Living off the Land** est passé d’une technique avancée à un **standard** des APT sophistiquées.

**Volt Typhoon** a montré qu’un pré-positionnement peut reposer **surtout** sur des outils déjà présents. Il n’y renonce pas toujours : proxys FRP modifiés, web shell VersaMem en 2024.

**Implications pour la défense** :

- Les signatures EDR classiques (hash de fichiers, strings de malware) détectent moins.
- La détection doit être **comportementale** : patterns d’usage des LOLBins, contextes d’exécution, chaînes de processus.
- Les baselines comportementales deviennent cruciales — identifier qu’un `ntdsutil` exécuté par un compte admin depuis un serveur non-DC est anormal nécessite de savoir ce qui est normal.
- Le **threat hunting proactif** prend de l’importance sur la détection automatique passive.

**Outils défensifs adaptés** : EDR modernes qui surveillent les **chaînes de processus** et les **patterns comportementaux** (Microsoft Defender for Endpoint, CrowdStrike Falcon, SentinelOne, Carbon Black, Palo Alto Cortex XDR) plutôt que les signatures seules. Sur un serveur au rôle fixe, le **contrôle des applications** (WDAC, AppLocker) reste plus efficace qu’une alerte de plus.

## 27.5 IA offensive : phishing, deepfakes, aide au développement

L’**IA générative** (LLM et génération multimédia) entre dans l’arsenal offensif. En 2026, elle a changé d’échelle.

**Phishing** : la faute de langue n’est plus un indice. Un groupe iranien, chinois ou russe écrit dans la langue et le ton du destinataire, et peut tenir une longue conversation.

**Deepfakes vocaux** : impersonation vocale de dirigeants pour des attaques BEC (Business Email Compromise) au téléphone. Cas documentés : un employé finance convaincu par téléphone que le CFO lui demande un virement urgent, pour découvrir plus tard qu’il s’agissait d’une voix synthétique. Les deepfakes audio sont techniquement plus accessibles que les deepfakes vidéo et leur utilisation criminelle s’industrialise.

**Deepfakes vidéo** : cas documentés en Asie (cabinet Arup, Hong Kong, 2024 : environ 25 millions de dollars virés après une visioconférence truquée). La Corée du Nord s’en sert aussi pour ses faux entretiens et ses faux salariés. Parade : **rappeler** la personne sur un numéro déjà connu.

**Aide au développement de malware** : les LLM peuvent aider à générer du code offensif — scripts d’exploitation, évasions EDR, obfuscations. Les garde-fous des LLM commerciaux (OpenAI, Anthropic, Google) filtrent beaucoup de demandes manifestement malveillantes, mais les LLM open source ou partiellement contournés offrent moins de résistance. Impact : accélération du développement par les acteurs sophistiqués, accessibilité accrue pour les acteurs moyens.

**Reconnaissance et profilage assistés** : LLM utilisés pour agréger des données OSINT sur des cibles, identifier des vulnérabilités humaines (points d’approche social engineering), générer des leurres personnalisés.

**Ce qui a changé : l’IA agit, elle ne fait plus qu’aider**

| Date | Fait | Ce que cela montre |
|---|---|---|
| Juillet 2025 | **LAMEHUG**, attribué à APT28 avec une confiance modérée, demande ses commandes à un modèle en ligne | Le code malveillant change à chaque exécution |
| Novembre 2025 | **GTG-1002** (Chine) : Anthropic décrit une campagne contre une trentaine de cibles, menée à 80-90 % par des agents | Un humain n’intervient qu’aux étapes de décision |
| Octobre 2026 | **VAPOR PANDA** (Chine) lance ARTEX contre environ 290 organisations dans près de 60 pays (bilan revu le 10 décembre) ; neuf intrusions confirmées en octobre | Un seul opérateur mène plusieurs intrusions |
| Octobre 2026 | L’armée américaine développerait **ECHOTRIBBLE**, des agents capables de se propager seuls | L’usage n’est pas réservé aux adversaires |
| Novembre 2026 | La Commission européenne confirme une attaque ; ARTEX serait en cause | Les institutions européennes sont touchées |
| 30 novembre 2026 | La CISA recense de nombreux incidents avec ARTEX, Cairn, PentAGI, HexStrike et Cyber Strike AI | Phénomène de masse |
| 21 décembre 2026 | Le C4 décrit des incidents en France dans plusieurs secteurs | Tous les secteurs, sans distinction |

Sources : LAMEHUG,[^lamehug] GTG-1002,[^gtg1002] VAPOR PANDA,[^vapor] CISA,[^aof] C4.[^cti011]

**Lire ces chiffres avec prudence** :

- « 80-90 % » est l’estimation d’Anthropic, sans indicateurs publiés. Le rapport note aussi que l’IA **inventait** des résultats.
- « Visé » ne veut pas dire « compromis » : neuf intrusions confirmées au premier bilan, pour plus de 200 cibles.
- L’usage d’ARTEX **n’attribue rien** : outil public, il sert aussi à des criminels. En Corée du Sud, un ancien testeur d’intrusion l’a utilisé contre plus de 90 organisations.

**Ce qui n’a pas changé** : ces agents exploitent surtout des failles connues, des mots de passe faibles et des services exposés. L’avantage est la **vitesse** et le **nombre**, plus que l’invention.

**Reconnaître une attaque par agents** (C4) :

- enchaînement d’actions trop rapide pour un humain ;
- **rafales** séparées de pauses, pendant lesquelles le modèle décide ;
- pulvérisation de mots de passe en parallèle d’autres actions.

Aucun de ces signes ne suffit seul.

**S’adapter** : réduire l’exposition, limiter le débit et les volumes par compte, déclencher une réponse **automatique** sur les cas nets, et pouvoir couper l’accès Internet. Une équipe qui réagit en quatre heures ne suit pas une intrusion de quinze minutes.

## 27.6 Pré-positionnement dans les infras critiques

la menace structurelle

Le **pré-positionnement** (Ch.22) reste une menace de long terme. Plusieurs dynamiques l’amplifient :

**Volt Typhoon comme modèle** : démontre qu’un pré-positionnement prolongé sans détection est possible. La Russie l’a déjà appliqué, puis **activé** en Pologne.

**Extension géographique** : au-delà des US, l’Europe est désormais une cible crédible de pré-positionnement (par la Russie et la Chine). L’Asie-Pacifique également (par la Chine).

**Dilemmes de réponse non résolus** : éradiquer vs surveiller, communiquer publiquement vs rester discret — ces dilemmes restent non tranchés systématiquement. Chaque cas fait l’objet de décisions ad hoc.

**Manque de maturité défensive** : beaucoup d’opérateurs d’infrastructures critiques n’ont toujours pas les moyens (visibilité OT, threat hunting, collaboration) pour détecter un pré-positionnement sophistiqué. La maturité nécessite des années à construire.

**Tensions géopolitiques** : Taïwan, Ukraine, Moyen-Orient, rivalités économiques. Les tensions croissantes augmentent la probabilité d’**activations** potentielles de pré-positionnements existants — ce qui augmente la gravité du problème.

## 27.7 Ciblage des télécoms et interception

**Salt Typhoon** (révélé en 2024) a montré l’ampleur du ciblage. Depuis, des opérateurs ont été touchés au Canada, en Norvège, à Singapour (quatre opérateurs, UNC3886) et en Corée du Sud (SK Telecom, auteur non établi officiellement).

**Pourquoi les télécoms** :

- **Accès aux communications** : appels, SMS, métadonnées de millions d’utilisateurs.
- **Systèmes d’interception légale** : compromettre les systèmes CALEA permet de voir qui les autorités surveillent — contre-espionnage de haute valeur.
- **Position centrale** : les télécoms ont accès à tout le trafic de leurs clients — un point de collecte privilégié.
- **Compromission difficilement détectable** : les infrastructures télécoms sont complexes, avec beaucoup d’équipements hérités et de sous-traitance.

**Implications** :

- Les personnalités à haut risque (opposants politiques, journalistes, militants, dirigeants d’entreprise critique) doivent supposer que leurs communications **non chiffrées de bout en bout** peuvent être compromises.
- Les messageries chiffrées de bout en bout sont désormais recommandées, y compris par la CISA depuis décembre 2024. Elles protègent le **contenu en transit**, pas les métadonnées, pas un téléphone compromis, ni un compte dont on a scanné par erreur le code d’**appareil lié** (technique russe contre Signal, 2025).
- Le SMS ne doit plus servir de second facteur : un opérateur compromis peut le lire.

## 27.8 Supply chain continues et éditeurs logiciels

Les **compromissions supply chain** restent un vecteur APT majeur. Tendances 2024-2026 :

**Ciblage des éditeurs logiciels tier 1** : SolarWinds (2020), Microsoft (Storm-0558 en 2023, APT29 en 2023-2024) et F5 (2025, vol de code source) ont été compromis. À distinguer des **produits** exploités chez les clients, comme Kaseya VSA (REvil, 2021) ou TeamCity de JetBrains (APT29, 2023).

**Cascades supply chain** (modèle 3CX) : compromission d’un éditeur via un autre éditeur compromis. Niveau d’imbrication qui complique l’attribution et la remédiation.

**Compromission de dépendances open source** : packages npm, PyPI, GitHub compromis pour injecter du malware dans les chaînes de build de multiples projets. Quatre cas à connaître :

- **XZ Utils (2024)** : deux ans à gagner la confiance du mainteneur pour glisser une porte dérobée. Auteur inconnu.
- **Notepad++ (juin-décembre 2025)** : le **serveur de mise à jour** est détourné chez l’hébergeur, seulement pour certaines victimes. Attribué à Lotus Blossom (Chine), confiance modérée.[^notepad]
- **Shai-Hulud (depuis septembre 2025)** : ver qui vole les jetons des développeurs et republie leurs paquets npm. Origine criminelle probable.
- **axios (31 mars 2026)** : un faux échange professionnel piège le mainteneur principal ; deux versions vérolées restent en ligne quelques heures. Attribué à la Corée du Nord (UNC1069).[^axios-npm]

**Contractors et MSP** : les prestataires IT sont des cibles indirectes. Compromettre un MSP donne accès à ses clients (modèle Cloud Hopper d’APT10, toujours réplicable).

**Défense** :

- Épingler les versions, et **attendre quelques jours** avant d’installer une nouvelle version non urgente : axios et Shai-Hulud ont été retirés en quelques heures.
- Software Bill of Materials (SBOM) : exigé en Europe par le Cyber Resilience Act ; aux États-Unis, laissé au choix de chaque agence depuis janvier 2026.[^sbom]
- Bloquer les scripts d’installation des paquets et isoler les secrets des machines de construction.
- Monitoring des processes fournisseurs (intégrité du build pipeline, signatures, reproductibilité).
- Évaluation de risques de la supply chain (obligation NIS 2).

## 27.9 Signaux géopolitiques à surveiller

Les analystes cyber doivent suivre plusieurs signaux géopolitiques qui affectent le paysage de la menace.

**Tensions autour de Taïwan** : une escalade militaire dans le détroit de Taïwan pourrait conduire à activer des accès chinois existants. Les indicateurs : augmentation des exercices militaires PLA, déclarations politiques, mouvements diplomatiques.

**Évolution de la guerre en Ukraine** : intensification ou désescalade affectera les opérations russes destructives et d’influence. Les cessations de conflit ne signifient pas la fin des opérations cyber — elles peuvent simplement changer de forme.

**Conflit avec l’Iran** : la guerre ouverte fin février 2026 a montré deux effets opposés. L’espionnage iranien a d’abord ralenti, faute d’accès à Internet dans le pays. Les attaques destructrices et les façades hacktivistes ont, elles, augmenté, jusqu’aux supermarchés français.

**Élections majeures** : élections présidentielles et législatives dans les grandes démocraties sont des cibles récurrentes d’ingérence étrangère. En France, la présidentielle d’avril 2027 est la prochaine échéance majeure.

**Sanctions et escalade économique** : l’introduction de nouvelles sanctions peut déclencher des ripostes cyber (Iran contre l’Albanie en 2022 après hébergement du MEK — précédent).

**Crises énergétiques** : tensions sur l’approvisionnement énergétique (Europe post-2022, tensions Moyen-Orient) augmentent le ciblage des infrastructures énergétiques.

**Crises médicales ou sanitaires** : pandémies ou crises sanitaires majeures produisent des vagues de cyberattaques opportunistes + étatiques (ciblage santé COVID par APT russes et chinois en 2020).

Pour l’analyste, maintenir une **veille géopolitique** parallèle à la veille technique est essentiel. Les deux s’alimentent réciproquement.

[^ivanti]: CISA et partenaires, [exploitation d'Ivanti Connect Secure](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-060b), 29 février 2024.
[^barracuda]: Mandiant, [exploitation de Barracuda ESG](https://cloud.google.com/blog/topics/threat-intelligence/barracuda-esg-exploited-globally), juin 2023 : exploitation dès le 10 octobre 2022.
[^panos]: Volexity, [exploitation de CVE-2024-3400](https://www.volexity.com/blog/2024/04/12/zero-day-exploitation-of-unauthenticated-remote-code-execution-vulnerability-in-globalprotect-cve-2024-3400/), 12 avril 2024.
[^mtrends26-2]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).
[^cti011]: C4 / CERT-FR, [menace associée aux environnements agentiques offensifs](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/), CERTFR-2026-CTI-011, 21 décembre 2026.
[^vcenter]: BleepingComputer, [faille vCenter exploitée depuis septembre](https://www.bleepingcomputer.com/news/security/vmware-patches-vcenter-zero-day-exploited-in-attacks-since-september/), novembre 2026.
[^lamehug]: MITRE ATT&CK, [LAMEHUG](https://attack.mitre.org/software/S9035), d'après le CERT-UA, juillet 2025.
[^gtg1002]: Anthropic, [première campagne d'espionnage orchestrée par IA](https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf), novembre 2025 ; [doutes de chercheurs](https://www.bleepingcomputer.com/news/security/anthropic-claims-of-claude-ai-automated-cyberattacks-met-with-doubt/), BleepingComputer.
[^vapor]: The Hacker News, [des pirates chinois utilisent ARTEX contre plus de 200 organisations](https://thehackernews.com/2026/10/chinese-hackers-use-ai-powered-artex-to.html), octobre 2026, d'après CrowdStrike.
[^aof]: Help Net Security, [se défendre contre les cadres offensifs agentiques](https://www.helpnetsecurity.com/2026/12/01/defend-against-agentic-offensive-frameworks/), 1er décembre 2026, d'après la CISA.
[^notepad]: The Register, [Lotus Blossom derrière le détournement de Notepad++](https://www.theregister.com/2026/02/02/notepad_hijacking_lotus_blossom/), février 2026, d'après Rapid7.
[^axios-npm]: Google Threat Intelligence, [un acteur nord-coréen vise le paquet axios](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package/), mars 2026.
[^sbom]: Maison-Blanche, [mémorandum M-26-05](https://www.whitehouse.gov/wp-content/uploads/2026/01/M-26-05-Adopting-a-Risk-based-Approach-to-Software-and-Hardware-Security.pdf), 23 janvier 2026.

-----
