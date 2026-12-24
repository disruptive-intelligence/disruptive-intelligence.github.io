---
title: Chapitre 40 — Forces de l'ordre, disruption et coopération internationale
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VII — Cas d'usage, tendances et prospective
  - index.md
---

Ce chapitre couvre l'autre face — comment les autorités luttent contre l'écosystème dark web. Comprendre leurs capacités et leur coordination informe à la fois la défense organisationnelle et la prospective.

## 40.1 Les capacités étatiques

**FBI (US)**. Forces de l'ordre fédérales US, capacités cyber considérables. Opérations Bayonet, Cookie Monster, Cronos. Compétences techniques internes, mandat large, nombreux attachés à l'étranger.

**Europol et EC3 (European Cybercrime Centre)**. Coordination des polices européennes, opérations multi-pays. Pas pouvoir de police directe mais coordination, intelligence sharing, soutien technique. Opérations notables : Endgame (depuis 2024), Alice et Dystopia (2026). **Eurojust** en est le pendant judiciaire.

**NCA (UK)**. National Crime Agency, lead Operation Cronos. Forte expertise cyber.

**BKA (Allemagne)**. Lead saisie Hydra (avril 2022), nombreuses opérations.

**France** :

- **OFAC** (Office anti-cybercriminalité, police nationale), créé fin 2023, qui a pris la suite de la sous-direction de lutte contre la cybercriminalité et de l'OCLCTIC. À ne pas confondre avec l'OFAC **américain**, qui gère les sanctions financières.
- **Unité nationale cyber** de la gendarmerie, et ses enquêteurs territoriaux.
- **BL2C** à la préfecture de police de Paris ; **Cyberdouane** pour les trafics en ligne.
- **Section J3** du parquet de Paris : compétence nationale, à l'origine des dossiers XSS, BreachForums ou Telegram.
- **ANSSI** : défense et assistance, sans pouvoir d'enquête judiciaire. **DGSI** : contre-ingérence, avec aussi une compétence judiciaire. **DGSE** : renseignement extérieur.

**Interpol**. Coordination internationale globale, focal point pour pays moins équipés. Opérations Synergia (hameçonnage, stealers), Serengeti et Secure (Afrique, Asie).

**National CSIRTs**. CERT-FR (ANSSI), BSI (Allemagne), NCSC (UK), CISA (US), JPCERT (Japon), etc.

**Services de renseignement**. NSA (US), GCHQ (UK), DGSE (France), BND (Allemagne) — capacités SIGINT massives. Leur usage sur le dark web est mal connu ; les documents Snowden (2013) montraient un intérêt pour Tor et des succès **ponctuels**, pas un accès général.

## 40.2 La coopération internationale

**Conférence annuelle Europol-Interpol sur la cybercriminalité**. Contacts et partage entre enquêteurs, magistrats et entreprises.

**J-CAT (Joint Cybercrime Action Taskforce)**. Hébergé par Europol, regroupe spécialistes des principaux pays européens + US, UK, Australie, Canada. Coordination opérationnelle.

**Counter Ransomware Initiative (CRI)**. Lancée par US 2021, plus de 70 membres. Coordination contre ransomware, partage intel, déclarations conjointes contre le paiement par les États.

**Pall Mall Process (2024)**. Initiative franco-britannique sur les **capacités commerciales de cyber-intrusion** (logiciels espions, courtiers en failles, piratage à louer). Un code de bonnes pratiques pour les États a suivi en 2025. Non contraignant.

**Convention de Budapest (2001)** et son deuxième protocole (2022), sur les preuves électroniques. À côté, la **convention des Nations unies** signée à Hanoï en octobre 2025, critiquée par des ONG pour la largeur de ses pouvoirs, pas encore en vigueur[^onu-2].

**e-evidence (UE)**. Depuis le 18 août 2026, un magistrat d'un État membre peut s'adresser directement à un fournisseur établi dans un autre[^eevid-2] ; la France n'était pas prête à temps[^eevid-fr-2].

**Mutual Legal Assistance Treaties (MLATs)**. Bilatéraux. Permettent demandes de preuves entre pays, en des mois. Pour des journaux effacés au bout de quelques semaines, la demande de **gel** des données passe avant.

**Limites** : la coopération marche avec **pays alignés** (démocraties occidentales, Five Eyes, UE+). Avec Russie, Chine, certaines autres juridictions, coopération minimale ou nulle. C'est la raison structurelle de la persistance de l'écosystème criminel — sanctuaires juridictionnels existent.

## 40.3 Les grandes opérations 2022-2026

**Saisie de Hydra (avril 2022)**. BKA et autorités américaines. Saisie de Hydra Market (russophone, dominant). Environ 23 M€ en bitcoin saisis. Kraken, Mega, BlackSprut et d'autres se partagent la suite.

**Opération Pacifier (2015-2017)**. L'enquête Playpen et ses suites internationales.

**SpecTor (mai 2023)**. 288 arrestations de vendeurs et d'acheteurs, à partir de données de marchés saisis.

**Operation Cookie Monster (avril 2023)**. FBI + Europol + 17 pays. Saisie Genesis Market (marché de logs leader). 120+ arrestations.

**Operation Endgame (mai 2024)**. Europol-led. Démantèlement infrastructures multiples (IcedID, SystemBC, Pikabot, Smokeloader, Bumblebee) : plus de 100 serveurs, quatre arrestations. Suites en mai et novembre 2025, puis en 2026[^endgame-nov-3].

**Operation Cronos (février 2024)**. NCA, FBI, Europol, 10+ pays. LockBit. Infrastructure saisie, identification Khoroshev (LockBitSupp), publication clés de déchiffrement, sanctions.

**Operation Magnus (octobre 2024)**. Saisie d'infrastructure RedLine et MetaStealer (deux infostealers majeurs). Contre-exemple utile sur les effets : Lumma, puis Vidar et d'autres ont pris la place.

**Operation Kaerb (septembre 2024)**. Démantèlement d'iServer, plateforme qui servait à **déverrouiller des téléphones volés** par hameçonnage. Argentine, Espagne et pays d'Amérique latine.

**Kidflix (mars 2025)**. Plateforme pédocriminelle, 79 arrestations annoncées (§30.3).

**RapTor (mai 2025)**. 270 arrestations, dont 29 en France, grâce aux données de Nemesis, Bohemia, Kingdom et Tor2Door[^raptor].

**Archetyp (juin 2025)**. Marché de drogue saisi ; neuf ans de prison pour l'opérateur en décembre 2026, décision non définitive[^archetyp-6].

**Eastwood (juillet 2025)**. Contre NoName057(16)[^eastwood-2].

**Saisies BreachForums multiples** (mars 2023, mai 2024, octobre 2025). Pompompurin arrêté, arrestation de Baphomet annoncée ensuite, ShinyHunters reprend l'opération, quatre administrateurs présumés arrêtés en France en juin 2025.

**XSS (juillet 2025) et RAMP (janvier 2026)**. Administrateur présumé d'XSS arrêté à Kiev, domaine saisi ; RAMP saisi par le FBI.

**2026** : LeakBase et Alice en mars, TorNado (354 arrestations)[^tor-nado-3], Endgame en novembre, Dystopia contre Akira en décembre[^dystopia-4].

**Pavel Durov (août 2024)**. Arrestation en France. Mise en examen, notamment pour complicité de diffusion de contenus illicites. Restrictions de déplacement levées en novembre 2025, nouvel interrogatoire en juillet 2026 ; enquête ouverte, aucun jugement[^durov]. La Russie le poursuit de son côté.

## 40.4 Les techniques d'opération law enforcement

**Investigation prolongée**. Les grandes opérations sont préparées sur **mois ou années**. Operation Cronos a été préparée depuis 2022. Bayonet mois de préparation.

**Coopération multi-agences**. FBI + Europol + NCA + 10+ pays. Coordination juridique complexe, harmonisation des actions.

**Coordination temporelle**. Saisies simultanées dans multiples pays pour empêcher fuite. Précis à la minute parfois.

**Opérations de takeover** (modèle Hansa). Prise de contrôle de l'infrastructure criminelle, opération sous contrôle pendant période, puis annonce. Objectif : maximiser collecte de données utilisateurs, pas seulement saisir.

**Saisies de cryptoactifs**. Coordination avec exchanges, gel de fonds, identification d'opérateurs via flux. Les émetteurs de stablecoins peuvent **geler** un solde, ce que Bitcoin ne permet pas.

**Communication post-opération**. Stratégique. Les autorités publient parfois avec mise en scène (LockBit a vu son leak site « hijacké » avec messages NCA/FBI), parfois avec discrétion. Objectif : maximiser effet dissuasif tout en protégeant méthodes.

**Coopération avec secteur privé**. Vendors CTI (Mandiant, CrowdStrike, Microsoft, Recorded Future) fournissent intelligence. Exchanges crypto coopèrent. Hébergeurs cooperent (parfois sous contrainte légale).

## 40.5 Les limites et critiques

Malgré succès, limites structurelles.

**Sanctuaires juridictionnels**. Russie, Chine, certains pays — coopération minimale. Acteurs largement protégés tant qu'ils n'y visent personne et n'en sortent pas. La protection n'est pas un droit : arrestations de façade, échanges de prisonniers et condamnations lourdes (créateur de Hydra) existent aussi.

**Asymétrie coût-bénéfice**. Une opération comme Cronos mobilise des ressources énormes, pour un impact temporaire. Les affiliés migrent. Le bénéfice se mesure aussi en victimes prévenues, clés publiées et enquêtes ouvertes.

**Ressources limitées**. Le volume du cybercrime explose, les moyens policiers grandissent moins vite. Triage extreme — seules les opérations les plus impactantes sont menées.

**Frontières juridictionnelles**. Un acteur russe attaque une victime française via un serveur néerlandais et encaisse sur une adresse crypto, qui n'a pas de pays — qui poursuit ?

**Critiques sur méthodes**. Operation Playpen (FBI a opéré CSAM site pendant 2 semaines pour piéger). Multiple cas de NIT contestées. Question : où placer les limites éthiques ?

**Effet temporaire** : disrupter LockBit n'élimine pas le phénomène ransomware. Successeurs émergent.

**Underground innovation** : les acteurs s'adaptent. Plus de OPSEC, plus de fragmentation, plus de chiffrement, plus de cantonnement aux sanctuaires.

## 40.6 La stratégie « pressure permanente »

Plutôt que viser élimination (impossible), la pratique occidentale va vers une **pression permanente** (ce n'est pas une doctrine écrite commune).

**Augmentation des coûts opérationnels** : forcer les acteurs à investir davantage en OPSEC, infrastructure résiliente, fragmentation. Réduit ROI criminel.

**Réduction des espaces sûrs** : sanctions ciblées (Garantex, Grinex, Suex ; Tornado Cash de 2022 à 2025 ; hébergeurs Aeza et Media Land), coopération sur juridictions précédemment permissives.

**Dissuasion par publicité** : grandes opérations communiquées créent doute chez acteurs, démontrent capacités.

**Fragilisation des chaînes** : taper IAB, RaaS opérateurs, blanchisseurs simultanément. Casse confiance écosystémique.

**Coopération public-privé**. Vendors CTI, exchanges, hébergeurs comme partenaires actifs.

**Efficacité** : des revenus de rançon en baisse depuis 2023, un nombre de victimes affichées en hausse. Bilan ambivalent.

## 40.7 Le rôle du privé

Pour les analystes CTI privés, plusieurs rôles dans l'écosystème law enforcement.

**Partenaires d'intelligence**. Vendors CTI fournissent indicateurs, attribution, contexte. Mandiant, CrowdStrike, Microsoft, Recorded Future, etc. — tous ont des liens fonctionnels avec FBI / NCA / Europol.

**Première ligne de détection**. Beaucoup d'incidents sont d'abord détectés par secteur privé (SOC), puis remontés aux autorités. La rapidité de détection privée conditionne l'impact des opérations publiques.

**Forensics et reconstitution**. Cabinets IR (en France, choisir un prestataire qualifié PRIS par l'ANSSI pour un incident sensible) reconstituent attaques, alimentent enquêtes, interviennent en justice si besoin.

**Sensibilisation et formation**. Les analystes privés produisent rapports publics qui informent décideurs, journalistes, public. Sensibilisation de masse.

**Coopération sectorielle**. ISAC (FS-ISAC, H-ISAC, E-ISAC, etc.) facilitent partage rapide d'IoC entre pairs sectoriels.

**Limites du rôle privé** : pas de pouvoir coercitif, pas d'accès aux capacités SIGINT, contraintes commerciales (clients, conflits d'intérêt potentiels).

## 40.8 Fil rouge — DARKSTREAM : conclusion law enforcement

> **🌐 DARKSTREAM — Épisode 20 : transmission DGSI**
>
> Le rapport final est remis à la DGSI le 15 mai 2026, avec l'accord de Vectris. La DGSI accuse réception, indique qu'elle exploitera les éléments selon ses canaux propres.
>
> Lucas n'aura pas de retour direct sur les suites — la DGSI ne communique pas sur ses opérations en cours. Cela peut signifier :
>
> - Investigation interne approfondie sur les acteurs identifiés (aero_source, magnit_ru).
> - Coopération internationale, réquisitions à des plateformes d'échange.
> - Inclusion dans intelligence stratégique sur menaces ciblant aerospace européen.
> - Rien — capacité non priorisée face à autres dossiers.
>
> Pour Vectris, l'investigation DARKSTREAM se conclut sur :
>
> - Confirmation et caractérisation de l'incident.
> - Recommandations défensives détaillées et applicables.
> - Cadre coopératif avec autorités établi.
> - Préparation à possible escalade (publication totale, revente à étatique).
>
> Pour Athéna et Lucas, l'investigation produit :
>
> - Cas documenté qui enrichit la doctrine interne.
> - Contacts opérationnels avec DGSI renforcés.
> - Compétences éprouvées par cas réel.
> - Référence anonymisée pour publications futures et formation.
>
> **6 mois plus tard** (extrapolation) : pas de publication totale du dump observée. aero_source toujours visible. Trois lectures que rien ne départage : vente privée conclue, absence d'acheteur, enquête en cours. **L'absence de publication n'est pas une bonne nouvelle** : une vente à un seul acheteur ne se voit pas.
>
> L'investigation DARKSTREAM aura été **un succès partiel** — pas d'identification personnelle, pas de récupération des données, pas d'arrestation. Mais : origine des fichiers établie, porte d'entrée refermée, plans traités comme perdus, rôles clairs avec les autorités. C'est ce qu'une investigation privée peut produire.

[^onu-2]: ONUDC, [nouvelles signatures de la Convention contre la cybercriminalité](https://www.unodc.org/unodc/en/news/2026/October/momentum-builds-as-new-countries-sign-the-un-convention-against-cybercrime.html), octobre 2026.
[^eevid-2]: Orrick, [les règles européennes d'accès transfrontalier aux preuves électroniques](https://www.orrick.com/fr-FR/Insights/2026/08/New-EU-Rules-on-Cross-Border-Access-to-Electronic-Evidence), août 2026.
[^eevid-fr-2]: Club des juristes, [e-evidence : où en est la France ?](https://www.leclubdesjuristes.com/societe/numerique/e-evidence-ou-en-est-la-france-dans-lacces-aux-preuves-electroniques-17804/), 2026.
[^endgame-nov-3]: Help Net Security, [Endgame, novembre 2026](https://www.helpnetsecurity.com/2026/11/12/europol-operation-endgame-malware-takedown/), 12 novembre 2026.
[^raptor]: Département de la Justice, [opération RapTor](https://www.justice.gov/opa/pr/law-enforcement-seize-record-amounts-illegal-drugs-firearms-and-drug-trafficking-proceeds), mai 2025.
[^archetyp-6]: OCCRP, [neuf ans de prison pour l'opérateur d'Archetyp](https://www.occrp.org/en/news/germany-sentences-darknet-drug-market-operator-to-9-years), décembre 2026. Décision non définitive.
[^eastwood-2]: Eurojust, [opération contre NoName057(16)](https://www.eurojust.europa.eu/news/hacktivist-group-responsible-cyberattacks-critical-infrastructure-europe-taken-down), juillet 2025.
[^tor-nado-3]: BleepingComputer, [354 vendeurs et acheteurs arrêtés](https://www.bleepingcomputer.com/news/security/police-arrest-354-vendors-buyers-in-global-cybercrime-crackdown/), 2026.
[^dystopia-4]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.
[^durov]: State of Surveillance, [les procédures française et russe contre Pavel Durov](https://stateofsurveillance.org/news/pavel-durov-criminal-proceedings-france-russia-telegram-2026/), 2026.

---
