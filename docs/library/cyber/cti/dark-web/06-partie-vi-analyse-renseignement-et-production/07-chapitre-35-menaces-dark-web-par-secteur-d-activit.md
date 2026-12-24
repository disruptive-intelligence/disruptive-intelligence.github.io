---
title: Chapitre 35 — Menaces dark web par secteur d'activité
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VI — ANALYSE, renseignement et production
  - index.md
---

Les menaces dark web ne sont pas homogènes — chaque secteur a ses profils de risque. Ce chapitre cartographie les patterns sectoriels observés 2024-2026 pour orienter les postures défensives.

## 35.1 Services financiers

**Profil** : cible historique de premier rang. Concentre valeur monétaire directe et données sensibles.

**Menaces dominantes** :

- **Carding** et fraude à la carte bancaire. Marchés spécialisés (BriansClub et successeurs), prix affichés de 5 à 50 USD par carte en 2026[^socradar-prix-3].
- **Comptes bancaires compromis** (access credentials + cookies session). Prix affichés de 200 à 500 USD, plus de 1 000 pour un compte bien garni.
- **Fraude à l'identité** : fullz pour ouverture de comptes frauduleux, crédit fraud.
- **Ransomware ciblé banks, assets management, fintech** : rançons élevées, sensibilité régulatoire.
- **Targeted phishing** sur employés clés (trading, IT, SWIFT). Industrialisation via PhaaS.
- **SIM swapping** pour contourner SMS 2FA sur comptes crypto et bancaires. L'eSIM a déplacé le problème : un accès à l'espace client de l'opérateur suffit.
- **Insiders recrutés sur forums** : le recrutement d'employés de banques pour faciliter fraudes est documenté.

**Acteurs typiques** : groupes RaaS (Qilin, Akira et d'autres, sans exclusivité pour la finance), carders spécialisés, IAB banking-focused, fraudeurs opportunistes.

**Impacts** : pertes financières directes, impact régulatoire (CNIL, ACPR ; obligations du règlement DORA depuis janvier 2025), réputationnel, opérationnel (ransomware).

**Priorités défensives** :

- MFA FIDO2 obligatoire (pas SMS).
- Monitoring approfondi des marchés de cartes et logs bancaires.
- Détection de SIM swapping : interroger l'opérateur sur un changement récent de carte avant de valider une opération sensible.
- Veille insiders (anormalités comportement, patterns communications).
- Segmentation forte des systèmes critiques (trading, SWIFT).

## 35.2 Santé

**Profil** : cible en forte croissance. Combinaison de données sensibles + systèmes critiques + budgets souvent plus faibles en cyber = cible privilégiée.

**Menaces dominantes** :

- **Ransomware** : impact vital (hôpitaux, urgences, PACS), urgence → taux de paiement historiquement élevé (en déclin depuis).
- **Vol de dossiers médicaux** : prix affichés autour de 250-310 USD par dossier américain en 2026[^socradar-prix-3], beaucoup moins en Europe. Usages : fraude assurance, chantage, fraude à l'identité enrichie.
- **PHI (Protected Health Information)** et HIPAA breaches US — obligations de notification publique qui génèrent publicité négative.
- **Ciblage des labos et R&D pharma** : propriété intellectuelle (formules, essais cliniques, brevets).
- **Access to provider networks** : vente d'accès à hôpitaux, cabinets médicaux, cliniques sur forums.

**Cas emblématiques** :

- **Change Healthcare (2024)** : ransomware ALPHV, paiement ~22 M USD, impact massif sur chaîne de remboursements US.
- **Hôpitaux français** : Corbeil-Essonnes (août 2022, LockBit, données publiées)[^corbeil], Versailles, site André-Mignot (décembre 2022, transfert de patients)[^versailles], Cannes (avril 2024, LockBit, données publiées)[^cannes].
- **Synnovis (Royaume-Uni, juin 2024)** : Qilin paralyse les analyses sanguines de Londres. En juin 2025, un hôpital a reconnu que l'attente d'un résultat due à l'attaque avait **contribué à la mort d'un patient**[^synnovis].

**Priorités défensives** :

- Backup offline testé et fiable.
- Segmentation IT/OT médicale (PACS, imaging, bloc opératoire).
- Plan de continuité avec procédures dégradées.
- MFA renforcé malgré les contraintes UX des soignants.
- Coopération sectorielle : **CERT Santé** en France, Health-ISAC à l'international.

## 35.3 Industrie / manufacturing

**Profil** : montée en ciblage 2020-2026. Combine OT vulnérable + propriété intellectuelle + supply chain critique.

**Menaces dominantes** :

- **Ransomware** : impact opérationnel direct (arrêt production), pression au paiement.
- **Vol de propriété intellectuelle** : specs, plans, formules. Acheteurs : concurrents, États.
- **Targeted IAB sur OT** : accès aux systèmes SCADA revendus, usage potentiel sabotage ou espionnage.
- **Supply chain attacks** : compromission fournisseur pour atteindre cible en aval.

**Cas emblématiques** :

- **Colonial Pipeline (2021)** : DarkSide, impact infrastructurel US.
- **JBS (2021)** : REvil, impact chaîne alimentaire mondiale.
- **Norsk Hydro (2019)** : LockerGoga, production passée en manuel, refus de payer et communication ouverte restée un modèle.
- **Saint-Gobain (2017)** : touché par NotPetya, un **sabotage** étatique déguisé en rançongiciel. Payer n'aurait rien rendu.
- **Jaguar Land Rover (2025)** : production arrêtée plusieurs semaines, avec des effets jusque chez les petits fournisseurs.

**Ciblage aerospace/defense** : particulièrement sensible. DARKSTREAM s'inscrit dans ce segment. Intérêt étatique parfois, intérêt cybercriminel toujours.

**Priorités défensives** :

- Segmentation IT/OT stricte (modèle Purdue).
- Inventaire et patching des OT assets.
- Isolement ou DMZ pour systèmes critiques, avec contrôle des accès distants des mainteneurs, point d'entrée fréquent.
- Backups offline pour automates et configurations industrielles.
- Lien avec un CERT (CERT-FR, CSIRT régional, CERT de branche).

## 35.4 Énergie et utilities

**Profil** : cible stratégique, souvent OIV. Intérêt étatique potentiel (prépositionnement), cybercriminel (ransomware), hacktiviste (ciblage géopolitique).

**Menaces dominantes** :

- **Pré-positionnement étatique** (Volt Typhoon contre US, patterns similaires contre UE).
- **Ransomware ciblant opérateurs électriques, gaziers, eau** : impact potentiel sur population.
- **Manipulation d'automates exposés** par des groupes pro-russes ou iraniens (eau, petite hydroélectricité) : peu techniques, mais aux effets physiques réels.
- **Exfiltration de données techniques** : topologie réseau, procédures, fournisseurs.

**Cas emblématiques** :

- **Colonial Pipeline** (cité).
- **Cyber Av3ngers contre Unitronics (2023-2024)** : compromissions opérateurs eau US par mot de passe par défaut sur automate.
- **Multiples incidents ukrainien** (cours APT détaille).

**Priorités défensives** :

- Défense en profondeur IT/OT.
- Monitoring OT spécialisé (Dragos, Claroty, Nozomi).
- Plan de continuité incluant dégradés analogiques.
- Coopération ANSSI, ENTSO-E, EE-ISAC (Europe), E-ISAC (Amérique du Nord).

## 35.5 Retail et e-commerce

**Profil** : cible de masse pour fraude et credentials volumineux.

**Menaces dominantes** :

- **Credential stuffing** : comptes clients volés revendus.
- **Skimming / Magecart** : injection de JS malveillant dans sites e-commerce pour voler données de paiement.
- **Ransomware** : grandes chaînes ciblées (Marks & Spencer et Co-op au printemps 2025, après usurpation d'identité auprès du **support informatique**).
- **Fraude à l'identité** sur comptes clients.

**Priorités défensives** :

- Monitoring crédentiels sur stealer markets.
- Sécurité applicative web (OWASP, CSP, SRI pour scripts tiers).
- Détection fraude (ML sur comportements).
- Plan de continuité e-commerce.

## 35.6 Télécoms

**Profil** : infrastructure critique + accès aux communications clients. Cible d'acteurs étatiques (Salt Typhoon contre télécoms US) et cybercriminels.

**Menaces dominantes** :

- **Accès au cœur réseau pour interception** : Salt Typhoon contre opérateurs US (2024).
- **SIM swapping** par insiders corrompus.
- **Ransomware** contre opérateurs.
- **Vol de données d'abonnés** (milliards de lignes potentielles).

**Priorités défensives** :

- Durcissement accès privilégiés réseau.
- Monitoring insiders (insider threat programs).
- Chiffrement des communications de bout en bout ; les métadonnées, elles, restent lisibles par l'opérateur : les protéger, les cloisonner, les conserver peu.
- Coopération ANSSI et homologues internationaux.

## 35.7 Secteur public et gouvernement

**Profil** : cible prioritaire d'APT étatiques. Données sensibles, fonctionnaires à haute valeur, services critiques.

**Menaces dominantes** :

- **Espionnage étatique** : APT28, APT29, APT31 ciblent régulièrement administrations.
- **Ransomware** : multiples collectivités locales victimes (mairies, départements).
- **Vol de données citoyens** : identités, fiscales, sociales.
- **Influence et désinformation** via compromission de comptes officiels.

**Cas emblématiques** :

- **France Travail (2024)** : données de 43 millions de personnes potentiellement exposées, par usurpation de comptes de conseillers d'un organisme partenaire.
- **Multiples collectivités françaises** victimes ransomware.
- **APT31 contre parlementaires britanniques et américains** (documenté 2024).

**Priorités défensives** :

- Alignement ANSSI (OIV, NIS 2).
- Segmentation et zero trust.
- Protection dirigeants et élus (monitoring VIP sur dark web).
- Sensibilisation face aux opérations d'influence.

## 35.8 Éducation et recherche

**Profil** : cible régulière, budgets cyber limités, posture défensive souvent faible.

**Menaces dominantes** :

- **Ransomware** contre universités (multiples cas France 2024-2025).
- **Vol de propriété intellectuelle** : recherche, brevets, données d'essais cliniques.
- **Targeted espionnage** sur chercheurs dans domaines sensibles (quantique, IA, biotech).
- **Compromission d'infrastructures partagées** : sites universitaires hébergeant de multiples services.

**Priorités défensives** :

- Renforcement posture malgré contraintes budgétaires.
- Coopération Renater / CSIRT académique.
- Segmentation entre recherche sensible et usage général.

## 35.9 Cryptomonnaies et fintech crypto

**Profil** : cible de très forte valeur (vols de millions USD possibles en une opération).

**Menaces dominantes** :

- **Vol de wallets** (exchanges, cold wallets). Ronin (2022), FTX (au moment de sa faillite), **Bybit** (février 2025, environ 1,5 milliard de dollars, attribué à la Corée du Nord[^bybit-fbi]).
- **Phishing ciblé** des utilisateurs particuliers.
- **Compromission de smart contracts** (bridges DeFi notamment).
- **Stealers ciblant extensions crypto** (MetaMask, Phantom).

**Priorités défensives** :

- Cold storage pour majorité des fonds.
- Signature multiple sur matériel dédié, en **lisant sur l'appareil** ce que l'on signe : chez Bybit, l'interface affichait une opération normale et les signataires ont validé autre chose.
- Sécurité opérationnelle des validateurs (Ronin a été compromis par vol de clés validateurs).
- Veille active sur marchés de phishing kits crypto.

## 35.10 Fil rouge — DARKSTREAM : le secteur aerospace/defense

> **🌐 DARKSTREAM — Épisode 19 : contextualisation sectorielle**
>
> Lucas inclut dans son rapport final une section sur le **contexte sectoriel aerospace/defense 2024-2026**.
>
> **Observations générales sur le secteur** :
>
> - Menace étatique croissante (Chine et Russie notamment), à côté des rançongiciels.
> - Menace cybercriminelle opportuniste en hausse : le secteur est perçu comme « cible de valeur » avec revenus potentiels élevés via ransomware ou revente de données techniques.
> - Multiple cas 2024-2025 : plusieurs équipementiers aerospace européens et US victimes de ransomware ou exfiltrations.
> - IndustrialLeaks et forums similaires affichent de temps à autre des lots présentés comme aéronautiques ; beaucoup sont recyclés ou surévalués.
> - Acheteurs potentiels : services de renseignement (étatiques), concurrents industriels (via proxies), groupes cybercriminels cherchant à revendre ou exploiter levier chantage.
>
> **Spécificités défense** :
>
> - Données soumises à contrôle (ITAR et EAR américains, régime français des matériels de guerre et des biens à double usage, Diffusion restreinte) — exposition juridique accrue si fuite.
> - Partenariats multi-pays (programmes OTAN, européens) — ripple effects si un partenaire est compromis.
> - Sensibilité gouvernementale : information des autorités selon le statut de l'entreprise, ses contrats et la classification (en France : DGA, DRSD, ANSSI, DGSI).
>
> **Recommandations spécifiques** pour Vectris au-delà des actions DARKSTREAM :
>
> - Contact régulier avec la **DRSD**, le service chargé de la protection de l'industrie de défense.
> - Échanges de branche : GIFAS et CERT de la filière aéronautique, Aviation ISAC et Space ISAC à l'international.
> - Revue des contrôles ITAR/export.
> - Sensibilisation collaborateurs R&D sur menace stealer et hygiène poste de travail.
> - Préparer la communication gouvernementale (client défense) en cas d'escalade.
>
> Cette contextualisation donne à la direction Vectris la dimension **stratégique** — l'incident DARKSTREAM n'est pas isolé, il appelle une réponse durable, pas seulement une réaction.

[^socradar-prix-3]: SOCRadar, [Dark Web Price Index 2026](https://socradar.io/blog/dark-web-price-index-2026/). Prix affichés, pas prix payés.
[^corbeil]: Public Sénat, [la cyberattaque de Corbeil-Essonnes](https://www.publicsenat.fr/actualites/societe/cyberattaque-de-l-hopital-de-corbeil-essonnes-lockbit-contribue-a-attaquer-les), 2022.
[^versailles]: Journal du Net, [la cyberattaque de l'hôpital de Versailles](https://www.journaldunet.com/cybersecurite/1517435-cyberattaque-de-l-hopital-de-versailles-ce-que-l-on-sait/), décembre 2022.
[^cannes]: Security Affairs, [LockBit publie les données de l'hôpital de Cannes](https://securityaffairs.com/162721/uncategorized/lockbit-published-simone-veil-hospital-data.html), mai 2024.
[^synnovis]: The Record, [une attaque a contribué à la mort d'un patient](https://therecord.media/ransomware-attack-contributed-patient-death-uk-nhs?web_view=true), juin 2025.
[^bybit-fbi]: FBI, [la Corée du Nord responsable du vol de Bybit](https://www.ic3.gov/PSA/2025/PSA250226), 26 février 2025.

---
