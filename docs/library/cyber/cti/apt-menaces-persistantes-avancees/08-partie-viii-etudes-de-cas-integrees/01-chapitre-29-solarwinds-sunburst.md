---
title: Chapitre 29 — SolarWinds / SUNBURST
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

la supply chain comme vecteur d’espionnage

SolarWinds est le **cas d’école** de la compromission supply chain à très grande échelle menée par un acteur étatique sophistiqué. Il mérite un traitement détaillé — timeline, TTP, attribution, leçons.

## 29.1 Contexte : APT29, SVR, paradigme supply chain

**Acteur** : APT29 / Cozy Bear / Midnight Blizzard — service de renseignement extérieur russe (SVR).

**Paradigme** : la supply chain logicielle comme vecteur d’espionnage stratégique massif. SolarWinds n’était pas la première compromission supply chain étatique — CCleaner (APT17/APT41, 2017), M.E.Doc (Sandworm, 2017 pour NotPetya) l’ont précédée — mais c’est la plus ambitieuse et sophistiquée documentée publiquement.

**Cible SolarWinds** : éditeur de logiciel de supervision réseau basé au Texas. Son produit phare **Orion** est utilisé par **~33 000 organisations** dans le monde, dont une large part du gouvernement fédéral américain, des entreprises Fortune 500, et des infrastructures critiques. C’est précisément cette base installée privilégiée qui en fait une cible APT idéale.

## 29.2 Timeline détaillée

**Septembre-octobre 2019** : activité suspecte détectable rétrospectivement dans l’environnement de développement SolarWinds. Modifications de « test » dans le code Orion — vraisemblablement la phase de reconnaissance et de préparation de l’attaquant.[^sw-chrono]

**Février 2020** : la porte dérobée **SUNBURST** est compilée pour la première fois dans Orion. L’outil **SUNSPOT** surveillait la machine de construction et remplaçait un fichier source le temps de la compilation, puis remettait l’original. Le mécanisme d’injection ciblait spécifiquement le **processus de build** de SolarWinds — pas une compromission de développeur individuel, mais la compromission de l’infrastructure qui compile le code source en binaires signés.

**Mars 2020** : la mise à jour Orion trojanisée (versions 2019.4 HF5, 2020.2, 2020.2 HF1) est distribuée via les canaux officiels SolarWinds. Tous les clients qui mettent à jour (~18 000 organisations) reçoivent SUNBURST. Le malware est **signé avec le certificat légitime SolarWinds** — rien ne le distingue d’une mise à jour normale.

**Mars-juin 2020** : les clients installent la mise à jour. SUNBURST ne se propage pas seul. Une fois exécuté, il vérifie qu’il est bien dans un domaine Active Directory, qu’aucun outil d’analyse ne tourne, puis **attend 12 à 14 jours** avant de s’activer — technique d’évasion pour échapper aux sandboxes automatisées qui analyseraient le fichier pendant quelques minutes seulement. Puis il contacte son serveur C2 (`avsvmcloud.com`, domaine au nom évocateur de services cloud/antivirus légitimes).

**Printemps-décembre 2020** : APT29 examine les signaux reçus et sélectionne **environ 100 entreprises et neuf agences fédérales** pour l’exploitation approfondie.[^sunburst-bilan-2] En juin 2020, l’attaquant retire lui-même son code des versions suivantes d’Orion. Le ciblage sélectif est une signature de l’opération — APT29 n’a pas intérêt à être partout, seulement dans les cibles stratégiques. Sur les cibles sélectionnées, les opérateurs déploient des **outils de seconde étape** :

- **TEARDROP** : loader en mémoire.
- **RAINDROP** : variant de loader identifié ultérieurement.
- **GoldMax / SUNSHUTTLE** : backdoor Go cross-platform.
- **GoldFinder** : HTTP tracer pour reconnaissance d’infrastructure.
- **SIBOT** : backdoor VBScript.

Les cibles finales incluent : **Département du Trésor**, **Département du Commerce**, **Département de la Sécurité intérieure (DHS)**, **Département d’État**, **Département de l’Énergie** (y compris NNSA — National Nuclear Security Administration), **Pentagone** (partiellement), **Microsoft**, **FireEye/Mandiant**, et plusieurs autres grandes entreprises et agences.

**8 décembre 2020** : **FireEye** annonce publiquement avoir été compromis et avoir eu des outils Red Team volés.

**13 décembre 2020** : FireEye publie ses conclusions — l’intrusion provenait d’Orion. Publication simultanée d’un rapport technique détaillé sur SUNBURST. L’ensemble de l’écosystème CTI commence à enquêter.

**14 décembre 2020** : SolarWinds confirme la compromission, publie des indicateurs.

**15-20 décembre 2020** : Microsoft et d’autres entités confirment des compromissions. **CISA** publie une Emergency Directive (21-01) ordonnant aux agences fédérales de **déconnecter** Orion, dès la nuit du 13 décembre.

**Janvier 2021** : première attribution par le gouvernement américain. ODNI, NSA, FBI et CISA parlent d’un acteur « probablement d’origine russe ». **15 avril 2021** : **attribution officielle** au SVR (APT29), avec le soutien d’alliés.[^svr-2021]

## 29.3 TTP détaillées — mapping ATT&CK

SolarWinds est un cas d’étude très documenté en ATT&CK. Techniques principales observées :

- **T1195.002 — Supply Chain Compromise: Compromise Software Supply Chain** : injection de SUNBURST dans le build pipeline SolarWinds.
- **T1553.002 — Code Signing** : la bibliothèque piégée porte la signature valide de SolarWinds.
- **T1497.003 — Time Based Evasion** : attente de douze à quatorze jours.
- **T1036 — Masquerading** : domaines C2 (avsvmcloud.com, etc.) au nom évocateur de services cloud légitimes. Sous-domaines construits pour ressembler à des requêtes normales.
- **T1568.002 — Domain Generation Algorithms** : le sous-domaine encode l’identifiant et le domaine de la victime. La réponse DNS (**CNAME**) indique où joindre le vrai serveur de commande. **T1071.004 (DNS)** puis **T1071.001 (HTTPS)**, avec un trafic imitant le protocole d’Orion.
- **T1087.002 — Domain Account** : énumération des comptes Active Directory.
- **T1552.004 — Private Keys**, puis **T1606.002 — SAML Tokens** : vol de la clé de signature ADFS, puis fabrication de jetons (**GoldenSAML**).
- **T1098.001 — Additional Cloud Credentials** : ajout de secrets à des applications existantes.
- **T1528 — Steal Application Access Token** : vol de tokens OAuth Azure AD.
- **T1114.002 — Remote Email Collection** : lecture des boîtes par API avec ces accès.
- **T1078 — Valid Accounts** : usage de comptes légitimes pour le mouvement latéral.
- **T1665 — Hide Infrastructure** : adresses de sortie situées dans le pays de la victime, noms de machines copiés sur les siens.

Le chaînage de ces techniques — supply chain → persistence furtive → forgeage d’identité cloud → accès données — est le paradigme que SolarWinds a établi pour les opérations APT cloud modernes.

## 29.4 GoldenSAML : l’innovation pivot

Le pivot **GoldenSAML** mérite une explication technique dédiée car il est devenu une référence.

**Principe ADFS** : Active Directory Federation Services (ADFS) est le composant Microsoft qui permet l’authentification fédérée. Quand un utilisateur se connecte à Azure AD / O365, ADFS (si configuré) génère un **token SAML** signé par la clé privée d’ADFS. Ce token est présenté à Azure AD comme preuve d’authentification — Azure AD fait confiance à la signature ADFS et autorise l’accès.

**L’attaque GoldenSAML** : l’attaquant qui compromet le serveur ADFS et vole la **clé privée de signature** peut **forger ses propres tokens SAML** pour n’importe quel utilisateur, avec n’importe quels attributs. Azure AD ne peut pas distinguer un token légitime d’un token forgé — la signature est valide.

**Conséquences** :

- L’attaquant peut **se faire passer pour n’importe quel utilisateur**, y compris des administrateurs globaux.
- Accès à **Exchange Online** (lecture de tous les emails), **SharePoint** (tous les documents), **Teams**, **OneDrive**.
- **Persistence sans malware** : tant que la clé n’est pas renouvelée, l’attaquant garde l’accès, sans aucun code malveillant déposé côté cloud.
- **Difficile à voir côté cloud seul** : la connexion semble normale, signature correcte.

**Comment le détecter** : comparer les deux côtés. Un jeton légitime laisse une trace sur le serveur ADFS (événements 1200 et 1202) **et** dans Entra ID. Un jeton forgé n’existe que dans Entra ID. Autres signes : durée de validité inhabituelle, export du certificat de signature, lecture de la clé de chiffrement stockée dans l’Active Directory (DKM).

**Remédiation** : renouveler le certificat de signature ADFS **deux fois de suite** (l’ancien reste sinon accepté), reconstruire ADFS ou mieux l’abandonner au profit de l’authentification native d’Entra ID, et l’audit de tous les accès effectués depuis la compromission — opération lourde qui peut durer des mois.

GoldenSAML, décrit par CyberArk en 2017, est devenu célèbre avec SolarWinds. En 2025, des clés ADFS ont été exportées dans des intrusions chinoises (BRICKSTORM).

## 29.5 Découverte par FireEye/Mandiant

La découverte de SolarWinds est elle-même une histoire remarquable. FireEye remarque d’abord un détail : **un second téléphone enregistré pour la MFA** d’un employé, qui n’en avait qu’un. En tirant ce fil, l’équipe découvre l’intrusion et le vol d’outils Red Team. L’investigation interne a remonté jusqu’au vecteur : Orion compromis. FireEye comprend alors que tout client ayant installé ces versions est potentiellement touché.

**La décision de publication** : FireEye aurait pu traiter l’incident en privé. L’entreprise a choisi la **publication rapide et détaillée** (rapport SUNBURST publié dès le 13 décembre 2020). Cette décision, courageuse commercialement (révéler publiquement une compromission est coûteux en réputation), a permis à l’écosystème entier de réagir. C’est devenu un **cas emblématique de l’importance de la transparence** en cybersécurité.

**Kevin Mandia** (alors PDG de FireEye) a conduit les communications publiques. L’entreprise a été saluée pour son approche — le rapport technique est devenu une référence, et la transparence a renforcé (contre-intuitivement) la confiance des clients.

## 29.6 L’attribution et ses suites

**Attribution officielle** :

- **Janvier 2021** : ODNI, NSA, FBI, CISA attribuent à un acteur « probablement d’origine russe », sans nommer de service.
- **Avril 2021** : attribution renforcée, mention explicite du SVR. **Sanctions** — l’administration Biden annonce des sanctions contre la Russie (incluant expulsions de diplomates, sanctions financières ciblées).[^svr-2021]
- **UE et Five Eyes** se coordonnent sur l’attribution.

**Pas d’indictment DOJ** pour SolarWinds (contrairement à certaines autres opérations russes) ; les raisons n’ont pas été données.

**Pas de représailles cyber déclarées** — les États-Unis ont choisi de répondre par sanctions et diplomatie, pas par action cyber offensive publique en représailles directes.

**Les suites pour l’entreprise** : en octobre 2023, la SEC poursuit SolarWinds **et son RSSI**, une première. Un juge écarte l’essentiel en juillet 2024. La SEC abandonne le reste le 20 novembre 2025.[^sec-abandon] L’affaire a tout de même changé les pratiques : une déclaration publique de sécurité doit correspondre à ce que disent les échanges internes.

## 29.7 Impact et réponse structurelle

**Impact immédiat** :

- **Dwell time** : APT29 avait maintenu l’accès aux environnements les plus sensibles pendant **six à neuf mois** avant détection.
- **Renseignement collecté** : quantité et nature classifiées, mais probablement massive — emails gouvernementaux US stratégiques, plans, communications diplomatiques.
- **Impact sur la confiance** : ébranlement de la confiance dans la supply chain logicielle. SolarWinds, grand éditeur respecté, était compromis — la question « qui d’autre ? » s’est imposée.

**Réponse structurelle** :

**Executive Order 14028 (mai 2021)**[^eo-14028-2] — « Improving the Nation’s Cybersecurity » : réponse américaine majeure à SolarWinds. Exigences :

- **SBOM** (Software Bill of Materials) et attestation de développement sécurisé pour les fournisseurs fédéraux. Depuis janvier 2026, chaque agence choisit (Ch.27).
- **Zero Trust** architecture dans les agences fédérales.
- **Amélioration du partage d’information** entre agences et avec CISA.
- **Critical software definition** et contrôles associés.
- **Endpoint Detection and Response** généralisé sur les endpoints fédéraux.

**Cyber Safety Review Board (CSRB)** : création en 2022 sur le modèle du NTSB (investigation d’accidents aériens). Le CSRB investigue les incidents cyber majeurs et publie des rapports. Son premier rapport (juillet 2022) portait sur Log4j ; d’autres ont suivi (Lapsus$, Storm-0558).[^csrb] Ses membres ont été écartés en janvier 2025, en pleine enquête sur Salt Typhoon, et n’ont pas été remplacés.

**Changements dans l’industrie** : durcissement des build pipelines (isolation, reproducibility, signatures multi-factorielles), Zero Trust sur les mises à jour, monitoring du plan de contrôle identity cloud.

## 29.8 Leçons opérationnelles

SolarWinds a produit un **corpus de leçons** qui structurent la pratique cyber contemporaine.

**La supply chain logicielle est un vecteur APT majeur** : tous les éditeurs sont des cibles potentielles. Les acheteurs doivent intégrer ce risque dans leurs évaluations.

**La confiance implicite dans un éditeur ne protège pas** : une mise à jour signée par un éditeur légitime peut contenir une backdoor. Le monitoring comportemental des processus, même légitimes, reste indispensable.

**Le monitoring identity cloud est critique** : GoldenSAML, abus OAuth, tokens SAML forgés — la détection d’anomalies dans le plan de contrôle identity est un domaine à part entière de la défense moderne.

**Zero Trust s’impose** : appliqué aux fournisseurs, aux mises à jour, aux authentifications — la confiance ne peut plus être implicite.

**L’intégrité du build pipeline est un enjeu stratégique** : les éditeurs logiciels doivent investir dans la sécurité de leur processus de build (isolation, signatures, audit, reproducibility).

**La transparence bénéficie à l’écosystème** : la décision FireEye de publier rapidement a permis à tous les défenseurs de réagir. Ce modèle de divulgation coordonnée est devenu une référence.

**L’attribution publique coordonnée impose un coût** : les sanctions et expulsions diplomatiques n’ont pas empêché APT29 de continuer, mais elles ont imposé un coût réel à la Russie. L’effet n’est pas nul.

**À vérifier chez soi** :

- Les serveurs de supervision peuvent-ils joindre **n’importe quelle** adresse sur Internet ? SUNBURST échouait quand la sortie était filtrée.
- Un second facteur ajouté à un compte déclenche-t-il une vérification **auprès de la personne** ?
- Qui peut ajouter un secret à une application Entra ID, et qui le voit ?

[^sw-chrono]: SolarWinds, [chronologie de SUNBURST](https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst) : premiers tests en septembre 2019, code malveillant dans les versions compilées dès le 20 février 2020.
[^sunburst-bilan-2]: Maison-Blanche, [point de presse d'Anne Neuberger](https://bidenwhitehouse.archives.gov/briefing-room/press-briefings/2021/02/17/press-briefing-by-press-secretary-jen-psaki-and-deputy-national-security-advisor-for-cyber-and-emerging-technology-anne-neuberger-february-17-2021/), 17 février 2021 : environ 18 000 entités ont téléchargé la mise à jour.
[^svr-2021]: Maison-Blanche, [mesures contre la Russie](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/15/fact-sheet-imposing-costs-for-harmful-foreign-activities-by-the-russian-government/), 15 avril 2021.
[^eo-14028-2]: [Executive Order 14028](https://www.federalregister.gov/documents/2021/05/17/2021-10460/improving-the-nations-cybersecurity), *Improving the Nation's Cybersecurity*, 12 mai 2021.
[^csrb]: CISA, [Cyber Safety Review Board](https://www.cisa.gov/resources-tools/groups/cyber-safety-review-board-csrb).
[^sec-abandon]: SEC, [communiqué de procédure LR-26423](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423), novembre 2025.

-----
