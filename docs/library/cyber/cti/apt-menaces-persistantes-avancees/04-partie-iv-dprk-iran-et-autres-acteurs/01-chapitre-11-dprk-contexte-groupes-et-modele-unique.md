---
title: 'Chapitre 11 — DPRK : contexte, groupes et modèle unique'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie IV — DPRK, Iran et autres acteurs
  - index.md
---

## 11.1 Le cyber comme instrument économique du régime

La République Populaire Démocratique de Corée (DPRK) présente un cas **unique au monde** : c’est le seul État qui utilise le cyber **principalement comme source de revenus** pour contourner les sanctions internationales et financer le régime et son programme d’armement nucléaire et balistique.

Cette particularité découle de la configuration stratégique nord-coréenne. Sous sanctions internationales sévères depuis les années 2000 (renforcées par les résolutions ONU 2006, 2009, 2013, 2016, 2017), coupée des circuits financiers légaux, la DPRK doit financer son régime et surtout son programme nucléaire/balistique par des canaux alternatifs : commerce illégal (charbon, pêche), trafic d’êtres humains, contrefaçon de devises, et depuis les années 2010, **cybervol**.

Les estimations de revenus générés par le cyber nord-coréen varient selon les sources mais s’accordent sur des ordres de grandeur massifs :

- **Panel d’experts de l’ONU** : environ 3 milliards de dollars entre 2017 et 2023. Le panel a cessé d’exister fin avril 2024, après un veto russe. Une équipe de 11 pays, le **MSMT**, a pris le relais hors de l’ONU ; son deuxième rapport, en octobre 2025, porte sur le cyber et les travailleurs IT.[^msmt]
- **Chainalysis** (rapport annuel) : en 2022, la DPRK a volé environ 1,7 milliard de dollars en crypto-actifs. En 2023, 660 millions. En 2024, 1,34 milliard. En 2025, 2,02 milliards, dont environ 1,5 pour Bybit.[^chainalysis]
- **2026** : année sans précédent. **Binance** perd environ 6,3 milliards de dollars le 29 octobre, le plus gros vol crypto de l’histoire. TRM Labs estime le total de l’année à 7,4 milliards, et le cumul depuis 2017 à 12,8 milliards.[^trm]

> **Lire ces chiffres.** Chaque société compte différemment (attribution, cours au moment du vol, fonds gelés). Chainalysis donnait 6,75 milliards cumulés à fin 2025. Comparer des années **au sein d’une même source**, jamais entre sources. Et un montant volé n’est pas un montant encaissé : une partie est gelée, perdue ou bradée au blanchiment.

Pour situer : le PIB nord-coréen est estimé autour de 30 milliards de dollars par an. Les 2 milliards de 2025 en représentent près de 7 %. À l’échelle de la France, ce serait de l’ordre de 200 milliards d’euros par an. L’ordre de grandeur est macroéconomique.

## 11.2 Le RGB : Reconnaissance General Bureau

Le **RGB** (정찰총국 — Reconnaissance General Bureau) est le service de renseignement militaire nord-coréen. Il supervise l’ensemble des opérations cyber offensives de la DPRK. Les opérateurs cyber sont formés dans des programmes militaires dédiés (Kim Il-sung Military University, autres institutions spécialisées) et intègrent ensuite les bureaux opérationnels du RGB.

Le RGB est structuré en plusieurs bureaux, dont les principaux pour le cyber sont :

- **Bureau 121** : cyberopérations.
- **Lab 110** : développement de malware (certaines sources indiquent une structure fluctuante).
- **Centre de recherche 227** : créé début 2025 selon la presse spécialisée sud-coréenne, orienté vers la recherche offensive et l’IA. Information peu recoupée.

Cette structure est reconstituée à partir de transfuges, d’inculpations et de services alliés. Les organigrammes publiés se contredisent : les traiter comme des hypothèses.

Une caractéristique opérationnelle forte : les **opérateurs cyber nord-coréens sont souvent stationnés à l’étranger**. Principalement en Chine (Shenyang, Dandong — proches de la frontière DPRK), mais aussi en Russie, Malaisie, Singapour, et dans plusieurs pays d’Asie du Sud-Est. Raisons : meilleure connectivité Internet (la Corée du Nord a une bande passante limitée et surveillée), OPSEC (rendre le ciblage plus difficile), et évite la détection automatique par origine IP coréenne du Nord.

Cette configuration produit des artefacts d’attribution parfois trompeurs : certaines opérations Lazarus apparaissent initialement comme provenant de Chine ou de Russie, avant que l’analyse approfondie (comportement, TTP, liens avec d’autres opérations DPRK) ne confirme l’origine nord-coréenne.

## 11.3 Lazarus Group / Diamond Sleet — vue d’ensemble

**Lazarus Group** est le nom générique sous lequel l’écosystème cyber nord-coréen est souvent regroupé. En réalité, **Lazarus est un ensemble de sous-groupes** avec des missions distinctes, tous rattachés au RGB mais avec des spécialisations fonctionnelles.

**Mission globale** : espionnage, cybervol (crypto et traditionnel), opérations ciblées politiques, et, plus rarement, destruction (Sony en 2014, WannaCry en 2017).

**Particularités opérationnelles** :

- **Multi-plateforme** : Lazarus développe des implants Windows, macOS, Linux — l’un des rares écosystèmes APT à couvrir les trois systèmes avec la même profondeur.
- **Sophistication variable selon les opérations** : des opérations ultra-sophistiquées (3CX supply chain) côtoient des opérations plus standards.
- **Réutilisation d’infrastructure et de code** : les liens entre opérations Lazarus sont souvent détectables par des réutilisations d’outils, ce qui a facilité la consolidation du cluster.

**Attention au mot « Lazarus »** : la presse l’emploie pour toute opération nord-coréenne. Les noms utiles désignent des équipes différentes :

| Nom | Mission principale | Exemples |
|---|---|---|
| TraderTraitor / Jade Sleet / UNC4899 | Vols crypto géants par les développeurs et le cloud | Ronin, DMM, Bybit, Binance |
| BlueNoroff / Sapphire Sleet / UNC1069 | Finance et crypto, fausses visioconférences | Banques SWIFT, axios |
| Citrine Sleet / UNC4736 / AppleJeus | Crypto par logiciels piégés | 3CX, Drift, Radiant |
| Contagious Interview / Famous Chollima | Volume : faux entretiens de développeurs | Paquets npm piégés |
| Diamond Sleet | Espionnage défense et aérospatial | Dream Job |
| Andariel / APT45 / Onyx Sleet | Défense, nucléaire et rançongiciel | Maui |
| Kimsuky / APT43 / Emerald Sleet | Renseignement politique | Experts de la péninsule |
| ScarCruft / APT37 | Transfuges et dissidents, rattaché au MSS nord-coréen | Mobiles, failles de navigateur |

Les principales sous-structures dans l’écosystème Lazarus :

## 11.4 APT38 / BlueNoroff / Sapphire Sleet

**Spécialisation** : cyber-braquages financiers. Ciblage : banques, institutions financières, exchanges de crypto, plateformes DeFi.

**Campagnes historiques** :

- **Bangladesh Bank (février 2016)** : compromission du terminal SWIFT de la banque centrale du Bangladesh, transfert de 81 millions de dollars vers des comptes aux Philippines. Sur 951 millions de dollars demandés, environ 850 millions ont été bloqués ; un virement de 20 millions vers le Sri Lanka a été annulé à cause d’une faute de frappe (« fandation » au lieu de « foundation »).[^bangladesh] Premier cyber-braquage bancaire majeur attribué à un État.
- **Ciblage continu SWIFT** : tentatives multiples contre d’autres banques (Vietnam TPBank, Équateur, plusieurs en Asie) avec des succès variables.

**Pivot crypto (2018+)** : BlueNoroff/APT38 a ensuite tourné massivement son attention vers les crypto-actifs, plus faciles à monétiser que les virements bancaires traditionnels. Ciblage d’exchanges, de services DeFi, de bridges cross-chain. Les campagnes emblématiques sont détaillées au Ch.12.

**TTP signature** :

- **Social engineering ciblé** sur employés d’institutions financières et d’exchanges crypto.
- **Malware custom multi-plateforme**, surtout macOS, système préféré du secteur crypto. FALLCHILL, HOPLIGHT ou DTrack sont partagés avec d’autres équipes de Lazarus et ne suffisent pas à désigner APT38.
- **Fausses visioconférences** : compte Telegram volé à un contact réel, faux Zoom ou Teams, « problème de son », puis une commande à coller (ClickFix). Variante FaceStealer, démantelée en novembre 2026 : la victime voit l’enregistrement d’une connaissance déjà piégée.
- **Chaîne d’approvisionnement** : en mars 2026, le mainteneur d’**axios** est piégé par une fausse entreprise sur Slack et Teams. Des versions malveillantes de cette bibliothèque très utilisée restent en ligne environ trois heures.

## 11.5 Kimsuky / Emerald Sleet

**Spécialisation** : espionnage diplomatique et nucléaire. Ciblage : chercheurs spécialisés sur la péninsule coréenne, diplomates, ministères des affaires étrangères, think tanks d’études coréennes, universités, décideurs impliqués dans les négociations sur le programme nucléaire nord-coréen.

**TTP signature** :

- **Spear-phishing extrêmement ciblé** : emails personnalisés adressés à des chercheurs et fonctionnaires nommés, avec contexte précis (invitations à des conférences, demandes d’entretien, thèmes de recherche).
- **Credential harvesting** : fausses pages de login (Gmail, ProtonMail, services académiques coréens, services gouvernementaux sud-coréens).
- **Malware** : **BabyShark** (backdoor légère), **AppleSeed**, **FlowerPower**, plusieurs RAT custom.
- **Ciblage géographique** : Corée du Sud massivement, US (think tanks et universités travaillant sur la DPRK), Europe (centres de recherche sur la non-prolifération), Japon.

**Activité continue** : Kimsuky est l’un des groupes les plus actifs en volume dans l’écosystème DPRK. Volumes élevés de phishing, campagnes quasi permanentes. Sophistication modérée, mais efficacité par persistance. En 2026 : experts ukrainiens interrogés sur les soldats nord-coréens, leurres ClickFix, QR codes, et un cas de rançongiciel (Funhouse, octobre 2026, selon AhnLab).

## 11.6 APT43 : le nom Mandiant de Kimsuky

**Ce n’est pas un groupe distinct.** APT43 est l’étiquette de Mandiant (2023) pour une activité que les autres appellent **Kimsuky**, Emerald Sleet (Microsoft), Velvet Chollima (CrowdStrike) ou TA427 (Proofpoint).[^apt43] Les périmètres ne se recouvrent pas parfaitement, comme toujours entre éditeurs, mais les compter comme deux acteurs revient à compter deux fois les mêmes preuves.

**Ce que Mandiant apporte** : la description d’un groupe d’**espionnage qui s’autofinance**. Il vole de petites sommes en crypto pour payer sa propre infrastructure, puis les blanchit en louant de la puissance de minage, ce qui lui donne des pièces neuves sans lien avec le vol.

**Leçon** : la motivation financière ne sépare pas à elle seule un espion d’un voleur en Corée du Nord. Regarder le **montant** et la **destination** des fonds.

## 11.7 Andariel / APT45 / Onyx Sleet

**Spécialisation** : mix ransomware / cyber-espionnage. Moins connu que Lazarus ou APT38, mais significatif.

**Particularité** : Andariel a déployé des opérations de **ransomware ciblé** dans le passé (notamment contre des institutions de santé américaines), en plus de ses missions d’espionnage. L’inculpation de Rim Jong Hyok (juillet 2024) décrit le circuit : la rançon payée par des hôpitaux américains finance l’infrastructure servant à espionner des entreprises de défense. D’autres équipes sont devenues **affiliées** de rançongiciels criminels : Play en 2024, Qilin pour Moonstone Sleet en 2025.

**Cibles** : secteur de la santé (ciblage ransomware Maui), défense sud-coréenne, ATM et banques (braquages divers).

## 11.8 Les opérateurs IT DPRK : phénomène unique

Un phénomène entièrement distinct des APT traditionnelles mérite une section dédiée : les **opérateurs IT DPRK**.

**Modus operandi** : des **milliers de ressortissants nord-coréens**, envoyés à l’étranger par le régime, travaillent sous **de fausses identités** comme développeurs freelance ou salariés à distance dans des entreprises occidentales. Ils génèrent un revenu en dollars qui est en grande partie reversé au régime.

**Revenu estimé** : le panel de l’ONU avançait entre **250 et 600 millions de dollars par an**.[^it-revenus] Les estimations américaines plus récentes sont plus élevées. L’essentiel du salaire est confisqué par le régime.

**Techniques d’infiltration** :

- **Fausses identités** : achat de documents d’identité volés (américains, sud-coréens, autres), construction de profils LinkedIn complets avec CV, recommandations, photos (parfois générées par IA ou volées).
- **VPN, proxies et KVM** : connexion par Astrill VPN, puis prise en main d’un ordinateur de l’entreprise resté dans le bon pays, par logiciel d’accès à distance ou boîtier KVM sur IP. Le boîtier ne laisse rien dans l’inventaire logiciel.
- **Intermédiaires (facilitators)** : complices locaux qui prêtent leur identité, leur adresse, leurs comptes bancaires. Plusieurs facilitators ont été arrêtés aux US (notamment « l’opération laptop farm » — l’affaire Christina Chapman en 2024[^chapman] qui hébergeait 90 ordinateurs connectés via VPN pour permettre à des travailleurs DPRK d’apparaître comme basés aux US).
- **Entretiens vidéo** : visage modifié en direct, réponses soufflées par une IA, ou une personne pour l’entretien et une autre pour le poste.

**Détection**, du plus au moins probant :

- **Matériel** : adresse de livraison du poste différente de celle du dossier, plusieurs postes livrés au même endroit, périphérique KVM ou capture vidéo USB inconnu.
- **Connexion** : Astrill VPN, plusieurs identités depuis une même adresse, outil d’accès à distance non prévu, sessions actives sans mouvement naturel de souris.
- **Dossier** : photo de profil retouchée, même CV sous plusieurs noms, numéro de téléphone virtuel, compte bancaire changé souvent.
- **Entretien** : demander une présence physique, une pièce d’identité présentée en direct, une question locale imprévue.

Le FBI publie des indicateurs à jour.[^it-fbi] Ne pas filtrer sur l’origine ou l’accent : c’est discriminatoire et inefficace, puisque des complices prêtent leur visage.

**Risques au-delà du financement** : une fois à l’intérieur d’une entreprise, un opérateur IT DPRK peut potentiellement introduire du code malveillant, exfiltrer de la propriété intellectuelle, ou préparer des accès pour d’autres opérations APT nord-coréennes. Depuis fin 2024, certains **volent le code et font chanter** l’employeur après leur licenciement. L’Europe est devenue une cible importante depuis 2025. Couper tous les accès avant d’annoncer la rupture du contrat.

## 11.9 Formation, stationnement à l’étranger, OPSEC

La formation des opérateurs cyber DPRK combine formation militaire (discipline, hiérarchie, sécurité opérationnelle) et formation technique (informatique, langues étrangères, compréhension des plateformes occidentales). Les opérateurs les plus doués sont identifiés très tôt et formés dans des programmes d’élite.

**Stationnement à l’étranger** : comme mentionné (11.2), une grande partie des opérations cyber DPRK est conduite depuis l’étranger — Chine principalement, mais aussi Russie, Asie du Sud-Est. Les opérateurs vivent dans des communautés fermées sous surveillance, avec des contrôles stricts (familles restées en DPRK comme « assurance » contre la défection, rotation régulière des postes).

**OPSEC** : inégale. Les opérateurs DPRK sont formés à l’OPSEC mais l’ampleur du volume d’opérations et les pressions de résultats (le régime attend des revenus) produisent des erreurs régulières qui ont facilité plusieurs attributions. Parmi les artefacts récurrents : réutilisation d’infrastructure, overlaps de TTP entre opérations différentes, quelques cas d’opérateurs identifiés nominativement par les indictments DOJ.

[^chainalysis]: Chainalysis, bilans [2024](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2025/) et [2025](https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/) des vols de crypto-actifs.
[^bangladesh]: CNBC, [la faute de frappe](https://www.cnbc.com/2016/03/10/how-a-hackers-typo-helped-stop-a-billion-dollar-bank-heist.html), 10 mars 2016 ; Fortune, [les 35 ordres de virement](https://fortune.com/2016/05/03/bangladesh-ny-fed-bank-heist/), 3 mai 2016 ; The Star, [le parcours de l'argent](https://www.thestar.com.my/tech/tech-news/2016/07/23/how-millions-from-the-bangladesh-bank-heist-disappeared), juillet 2016.
[^apt43]: Mandiant, [APT43](https://cloud.google.com/blog/topics/threat-intelligence/apt43-north-korea-cybercrime-espionage), 2023.
[^it-revenus]: Radio Free Asia, [les travailleurs nord-coréens selon le panel de l'ONU](https://www.rfa.org/english/news/korea/workers-03212024162926.html), 21 mars 2024.
[^chapman]: Département de la Justice, [condamnation dans l'affaire Chapman](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue), 2025 : plus de 300 entreprises trompées, 17 millions de dollars.
[^it-fbi]: FBI, avis [d'octobre 2023](https://www.ic3.gov/PSA/2023/PSA231018) et [de janvier 2025](https://www.ic3.gov/PSA/2025/PSA250123).
[^msmt]: Gouvernement britannique, [déclaration sur le rapport du MSMT](https://www.gov.uk/government/news/joint-statement-of-the-multilateral-sanctions-monitoring-team-msmt-on-the-report-covering-dprk-cyber-and-it-worker-activities), octobre 2025.
[^trm]: TRM Labs, [la Corée du Nord a volé 12,8 milliards de dollars en crypto](https://www.trmlabs.com/resources/blog/north-korea-has-stolen-usd-128-billion-in-crypto-usd-74-billion-of-it-in-2026), novembre 2026.

-----
