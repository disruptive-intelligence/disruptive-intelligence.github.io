---
title: 'Chapitre 8 — Chine : contexte, doctrine et appareil cyber'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie III — Chine
  - index.md
---

## 8.1 Priorités géopolitiques et principes doctrinaux

La stratégie cyber chinoise ne peut pas se comprendre sans la stratégie globale de la RPC. Quatre priorités structurent l’ensemble.

**Dominance technologique et rattrapage industriel** : depuis Made in China 2025 (2015) et ses successeurs, la Chine veut dominer les semi-conducteurs, l’IA, l’énergie, les biotechnologies, l’aérospatial et les télécoms. Le cyber y contribue par le vol de propriété intellectuelle et le ciblage des centres de R&D. Depuis 2025, la **politique** de l’IA est elle-même une cible : experts, think tanks et cabinets qui conseillent sur les contrôles à l’exportation. Le chiffre souvent cité de centaines de milliards de dollars de pertes par an est une estimation américaine contestée, à ne pas reprendre comme une mesure.

**Question Taïwan** : la réunification avec Taïwan est une priorité stratégique fondamentale du PCC. Le cyber sert la préparation à plusieurs niveaux : collecte de renseignement sur les positions américaines et alliées dans le Pacifique (pré-positionnement dans les infrastructures US de Guam et du Pacifique — documenté par Volt Typhoon), ciblage des institutions taïwanaises (gouvernement, défense, partis politiques), influence sur l’opinion taïwanaise (opérations sur les réseaux sociaux).

**Route de la Soie numérique** : extension géo-économique de la Belt and Road Initiative dans l’espace numérique. Fourniture d’infrastructures télécoms et de surveillance à des partenaires internationaux (Huawei, ZTE, Dahua, Hikvision), exportation de modèles de gouvernance numérique, accès privilégié aux données des partenaires. Le cyber alimente cette stratégie par la collecte sur les concurrents et la présence dans les nouvelles infrastructures.

**Contrôle politique interne et répression étendue** : surveillance des Ouïghours, Tibétains, dissidents, défenseurs des droits humains, médias indépendants, communautés religieuses non-autorisées. Le ciblage de la diaspora (surveillance à l’étranger, pressions sur les familles restées en Chine) est documenté dans de nombreux cas. Le cyber est intégré à cette architecture de contrôle.

*Unrestricted Warfare* (1999), des colonels Qiao Liang et Wang Xiangsui, est souvent cité comme la doctrine chinoise. C’est un **essai de deux officiers**, pas un texte officiel. Les références utiles sont les publications de l’armée elle-même : les *trois guerres* (opinion publique, psychologique, juridique), la *guerre de destruction des systèmes* et, depuis 2021, la *guerre de précision multi-domaines*, qui vise les nœuds dont dépend l’adversaire.

**Le temps long** : la doctrine chinoise privilégie la patience et l’intégration des instruments. Une action destructrice ouverte est rare ; l’espionnage massif et le pré-positionnement sont la norme. La logique est celle de la **dissuasion par la menace sur les systèmes** : un accès dormant a de la valeur parce qu’il pourrait servir. Des intrusions ont été maintenues au moins cinq ans avant découverte.

## 8.2 Le MSS : renseignement civil et décentralisation opérationnelle

Le **MSS** (Ministry of State Security, 国家安全部) est le principal service de renseignement civil chinois. Successeur de plusieurs organes historiques (réorganisé en 1983), il conduit à la fois le renseignement extérieur, le contre-espionnage intérieur, et une partie de la répression politique.

Une spécificité structurante du MSS : la **décentralisation opérationnelle**. Contrairement à une agence centralisée type NSA, le MSS fonctionne via un **réseau de bureaux régionaux** (au niveau des provinces et de certaines grandes villes) qui disposent d’une autonomie opérationnelle significative. Plusieurs bureaux régionaux ont été publiquement identifiés comme conduisant des cyberopérations :

- **MSS Tianjin Bureau** : associé à **APT10** / Stone Panda. Indicté publiquement par le DOJ US en décembre 2018 — noms spécifiques d’opérateurs MSS Tianjin publiés.
- **MSS Hainan State Security Department** : associé à **APT40** / Leviathan. Indicté DOJ en juillet 2021, avec la création d’une société écran (« Hainan Xiandun Technology Development Co. ») pour la couverture opérationnelle.
- **MSS Shanghai (SSSB)** : associé à **Hafnium / Silk Typhoon**, par des prestataires (Shanghai Powerock, Shanghai Firetech).
- **MSS Hubei** : associé à **APT31**, par la société écran Wuhan Xiaoruizhi.
- **MSS Jiangsu** : espionnage aéronautique. Son officier Xu Yanjun, arrêté en Belgique en 2018, a été condamné à 20 ans aux États-Unis.
- **MSS Guangdong** : associé à **APT3**, par la société Boyusec.

Cette décentralisation a des conséquences pour l’analyse : différents bureaux régionaux ont des tradecrafts légèrement différents, des priorités sectorielles distinctes, et parfois des chevauchements qui suggèrent une coordination imparfaite entre bureaux. Le MSS central fournit l’orientation stratégique, mais l’exécution opérationnelle peut varier.

## 8.3 Le PLA : réorganisation post-2015 et SSF

L’appareil cyber militaire chinois a connu une **réorganisation majeure en 2015-2016**. L’emblématique **Unit 61398** (Shanghai, département 3 du PLA — identifiée publiquement par Mandiant en 2013, inculpée par le DOJ en 2014) a disparu de la vue publique ; son devenir exact n’est pas documenté. Les capacités cyber militaires ont été regroupées dans la **Strategic Support Force (SSF)** créée en décembre 2015, qui rassemble cyber, espace, guerre électronique et opérations d’information dans une structure unifiée.

La SSF comprend un **Network Systems Department** (NSD) qui est la branche cyber principale du PLA. Le 19 avril 2024, la SSF a été [dissoute](https://www.defensenews.com/global/asia-pacific/2024/04/23/china-dissolves-strategic-support-force-focused-on-cyber-and-space/) et remplacée par trois forces rattachées à la Commission militaire centrale : la **Cyberspace Force**, qui reprend le NSD, l’**Aerospace Force** et l’**Information Support Force** (réseaux et leur défense).

Des unités de l’armée restent associées à des opérations : **Unit 78020** (région de Chengdu), reliée à **Naikon** et à l’Asie du Sud-Est, **Unit 69010** (Ouroumtsi), reliée à RedFoxtrot et à l’Inde, **Unit 61486** (spatial et communications).

La distinction MSS/PLA pour l’attribution des opérations : **le MSS tend à mener l’espionnage stratégique et économique, le PLA tend à mener les opérations de reconnaissance militaire et le pré-positionnement**. Mais les frontières sont perméables et plusieurs groupes APT ont des liens mixtes ou suspectés avec les deux.

**Un troisième acteur à ne pas oublier** : le **ministère de la Sécurité publique (MPS)**, la police. Il surveille les dissidents à l’étranger et achète aux mêmes prestataires. Deux de ses agents ont été inculpés avec les employés d’i-Soon en mars 2025.

## 8.4 Le modèle des contractors civils

Une caractéristique forte de l’écosystème cyber chinois est l’**utilisation massive de contractors civils** pour les opérations offensives. Des entreprises privées chinoises sont mandatées par le MSS ou le PLA pour conduire des opérations cyber — soit pour la conception d’outils, soit pour l’opération directe.

Ce modèle offre plusieurs avantages pour l’État chinois : déni plausible (les opérateurs ne sont pas formellement des employés de l’État), flexibilité des ressources (monter en capacité sans créer d’emplois publics), accès à des talents (attirer des profils qui ne travailleraient pas dans le secteur public), compartimentation (limiter la visibilité interne sur les opérations).

**Le circuit des vulnérabilités** : depuis septembre 2021, une loi impose de signaler toute faille au ministère de l’Industrie sous **48 heures**, et interdit d’en publier les détails avant correctif. Une base gérée avec le MSS y a accès. L’État peut donc connaître une faille avant l’éditeur ou ses clients. S’y ajoute un vivier de concours et d’écoles (Tianfu Cup) qui alimente les prestataires.

**Deux modèles de prestation** :

- **À la commande** : le service désigne la cible.
- **À la spéculation** : le prestataire pirate d’abord, puis cherche un acheteur. Dans l’inculpation de mars 2025, i-Soon facturait entre 10 000 et 75 000 dollars par boîte aux lettres exploitée.[^isoon-doj] Une victime sans intérêt stratégique évident peut donc avoir été piratée « au cas où ».

## 8.5 Le leak i-Soon de février 2024

**i-Soon (Anxun Information Technology)** est une société basée à Shanghai, spécialisée en outils de surveillance et en opérations cyber pour le compte de multiples clients gouvernementaux chinois (MSS, PLA, polices provinciales). **En février 2024, un leak massif de données internes d’i-Soon** a révélé le fonctionnement de cet écosystème de contractors.[^isoon]

Plus de 500 fichiers ont été publiés sur GitHub par un contributeur anonyme (probablement un mécontent interne). Le leak comprend : échanges internes (WeChat, emails), documentation technique d’outils offensifs, listings de victimes, listings de clients gouvernementaux, négociations commerciales, plaintes d’employés.

**Outils documentés** :

- Implants Windows avec capacités keylogging, capture d’écran, exfiltration.
- Implants Android avec capacités SMS, géolocalisation, microphone.
- Plateforme de Twitter/X monitoring et manipulation (faux comptes, amplification).
- Outils de bruteforce Outlook et de phishing.
- Plateforme de surveillance mobile vendue à des bureaux de sécurité publique chinois pour la surveillance de dissidents et de minorités.
- Outils de ciblage de routeurs et NAS.

**Clients identifiés** : MSS (central et bureaux régionaux), bureaux de sécurité publique de nombreuses provinces, PLA.

**Victimes documentées** : ciblage de gouvernements asiatiques (Mongolie, Népal, Pakistan, Malaisie, Thaïlande, Vietnam, Cambodge, Laos), d’organisations des droits humains, de médias, de militants Hong Kong, et de la diaspora ouïghoure.

**Impact analytique** : confirmation directe de l’écosystème contractor, des relations client-fournisseur entre entités étatiques chinoises et entreprises privées, et de l’ampleur du ciblage de dissidents et de minorités. L’analyse détaillée du leak a été publiée par SentinelOne, Sekoia, Harfang Lab, et plusieurs chercheurs indépendants. 

**Suites** : huit employés d’i-Soon et deux policiers inculpés aux États-Unis (mars 2025) ; la société et ses cofondateurs sanctionnés par l’UE en mars 2026, avec Integrity Technology Group.[^ue-isoon] D’autres fuites ont suivi : VenusTech et un prestataire lié à Salt Typhoon (mai 2025), KnownSec (novembre 2025), avec outils, listes de cibles et contrats.

## 8.6 Ciblage sectoriel : les priorités chinoises

Les priorités de ciblage chinoises révèlent les priorités stratégiques.

**Semiconducteurs et high-tech** : priorité absolue. Ciblage de TSMC, ASML, Applied Materials, Tokyo Electron, Samsung — et de toute la supply chain. Objectif : rattraper le retard technologique dans un secteur où les sanctions américaines (CHIPS Act 2022) ont durci les restrictions d’exportation.

**Aéronautique et défense** : Lockheed Martin, Boeing, BAE Systems, Airbus, Dassault, Thales. Des données du F-35 ont été volées chez des sous-traitants dès la fin des années 2000. En 2016, l’homme d’affaires Su Bin a été condamné pour avoir guidé des pirates militaires vers des documents du C-17, du F-22 et du F-35. L’apport réel aux avions chinois reste discuté.

**Énergie** : pétrole/gaz, nucléaire, énergies renouvelables. Pré-positionnement documenté dans les infrastructures électriques US et du Pacifique (Volt Typhoon).

**Biotechnologies et pharmaceutique** : vol de recherche (vaccins COVID en 2020, thérapies oncologiques, biotechnologies d’avant-garde). Ciblage particulièrement intense depuis 2020.

**Maritime et logistique** : APT40 a été massivement actif contre les entreprises maritimes, les ports, et les chantiers navals. Reflète l’intérêt chinois pour la domination maritime.

**Télécommunications** : infrastructure télécom, équipementiers, opérateurs. **Salt Typhoon** a compromis des opérateurs dans le monde entier et approché les systèmes d’interception légale américains (Ch.10).

**Diaspora et minorités** : Ouïghours, Tibétains, Hongkongais, dissidents. Utilisation du cyber pour la surveillance à l’étranger, la collecte sur les familles restées en Chine, et parfois le harcèlement.

**Think tanks et académique** : producteurs d’analyses sur la Chine (CSIS, Atlantic Council, Chatham House, IFRI, etc.), universités spécialisées en études chinoises, chercheurs individuels.

**Politique** : ciblage de parlementaires (APT31 contre le UK et le US), partis politiques, membres de la société civile engagés dans les politiques Chine.

## 8.7 Fil rouge — BLACKOUT Épisode 4

> **⚡ BLACKOUT — Épisode 4 : la compatibilité avec le profil chinois**
> 
> Le CERT examine si les TTP observées sur BLACKOUT sont compatibles avec les acteurs chinois documentés, notamment Volt Typhoon et clusters similaires.
> 
> **Cohérences** :
> 
> - **Exploitation d’appliance edge (Ivanti)** : cette chaîne a d’abord été exploitée, avant correctif, par **UNC5221**, un acteur chinois ; de nombreux autres ont suivi après publication. **Cohérence réelle, mais peu discriminante** : la date précise de l’exploitation compte plus que la faille.
> - **Living off the Land** : Volt Typhoon se caractérise par un LotL dominant. BLACKOUT montre PsExec et Kerberoasting, mais aussi une DLL malveillante chargée par sideloading : une technique répandue chez les groupes chinois d’espionnage, plutôt **atypique pour Volt Typhoon**. **Cohérence moyenne**.
> - **Pré-positionnement OT sans action** : le comportement décrit pour Volt Typhoon. Mais Berserk Bear a fait de même pendant dix ans. **Cohérence forte, pouvoir de discrimination faible**.
> - **Patience opérationnelle** : 42 jours sans action visible. C’est court pour un pré-positionnement, et compatible avec presque tous les acteurs.
> 
> **Décalages** :
> 
> - **Géographie** : Volt Typhoon a été principalement documenté aux US et dans le Pacifique (Guam). Un opérateur énergie européen est une cible inhabituelle pour ce cluster spécifique, même si des cibles européennes ne sont pas exclues et que des clusters chinois similaires peuvent être actifs en Europe.
> - **Beaconing régulier (27 min ± 3 min)** : Volt Typhoon a plutôt des patterns d’activité très irréguliers (accès ponctuels via les routeurs SOHO compromis). Un beaconing régulier serait plus atypique. Mais d’autres clusters chinois utilisent bien du beaconing classique.
> - **Contexte géopolitique immédiat** : pas de tension Taïwan aiguë à la date de l’incident, ce qui rend un déclenchement de pré-positionnement chinois à ce moment précis moins « naturel » que le pré-positionnement russe (conflit ukrainien actif).
> 
> **Diagnostic CERT** : un **acteur chinois** reste plausible, sans que Volt Typhoon soit le meilleur candidat. Confiance faible.
> 
> **Leçon de méthode** : beaucoup d’indices « cohérents » le sont avec toutes les hypothèses. Ils rassurent sans rien trancher. Au Ch.24, seuls compteront les indices qui **distinguent** les hypothèses entre elles.
> 
> L’incertitude demeure. Le CERT continue l’investigation — notamment pour identifier des artefacts techniques additionnels qui pourraient trancher entre profil russe et profil chinois.

[^isoon]: SentinelLabs, [la fuite i-Soon](https://www.sentinelone.com/labs/unmasking-i-soon-the-leak-that-revealed-chinas-cyber-operations/), février 2024.
[^isoon-doj]: Département de la Justice, [douze prestataires et policiers chinois inculpés](https://www.justice.gov/opa/pr/justice-department-charges-12-chinese-contract-hackers-and-law-enforcement-officers-global), 5 mars 2025.
[^ue-isoon]: BleepingComputer, [l'UE sanctionne des entreprises chinoises et iranienne](https://www.bleepingcomputer.com/news/security/europe-sanctions-chinese-and-iranian-firms-for-cyberattacks/), mars 2026.

-----
