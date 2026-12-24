---
title: Chapitre 36 — Ransomware, extorsion et leak sites
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VII — Cas d'usage, tendances et prospective
  - index.md
---

Le ransomware est le phénomène cyber le plus structurant des années 2020. Ce chapitre complète les Ch.11-12 (leak sites) avec une vision d'ensemble du phénomène, ses évolutions, ses impacts.

## 36.1 L'évolution du modèle ransomware

**Génération 1 (2013-2018) — Ransomware de masse**. CryptoLocker (2013), Locky (2016), WannaCry (2017, attribué à la Corée du Nord, ver plutôt que campagne commerciale). Distribution massive non-ciblée, rançons faibles (300-5 000 USD typiquement), chiffrement local. Modèle : volume × petit paiement.

**Génération 2 (2019-2021) — Big game hunting**. Ryuk, Sodinokibi/REvil, Conti. Ciblage d'organisations spécifiques, reconnaissance approfondie avant déploiement, rançons 100 k - 10 M USD. Modèle : ciblage × gros paiements.

**Génération 3 (2020-présent) — Double extorsion**. Maze a popularisé le modèle fin 2019 : exfiltration **avant** chiffrement, leak site pour pressure, publication si non-paiement. Devenu la norme.

**Génération 4 (2023-présent) — Multi-extorsion**. Au-delà du chiffrement + publication, pressions additionnelles :

- **Chantage direct des clients** de la victime (DarkSide historique, d'autres).
- **Chantage des partenaires et fournisseurs**.
- **DDoS** contre les services de la victime pendant la négociation.
- **Harcèlement téléphonique** des dirigeants.
- **Menace de dénonciation au régulateur** : en novembre 2023, ALPHV a déposé une plainte auprès de la SEC contre sa propre victime.
- **Publication auprès journalistes** pour maximiser impact médiatique.

**Génération 5 (émergente) — Extorsion pure, sans chiffrement**. BianLian (2023), puis Cl0p et des groupes comme ShinyHunters volent et font chanter, sans chiffrer. Raisons : restauration depuis backups annule le levier de chiffrement, le chiffrement déclenche alertes défensives. Contrepartie : la victime garde ses systèmes, et paie moins souvent. Les sauvegardes ne protègent pas de ce chantage-là ; seule la **réduction des données accessibles** le fait.

## 36.2 Les modèles économiques ransomware contemporains

**RaaS (Ransomware-as-a-Service)**. Dominant. Opérateur fournit malware + infrastructure (leak site, portail négociation), affiliés déploient. Partage affiché le plus souvent de 80 à 90 % pour l'affilié.

**Équipe fermée**. Un opérateur ransomware avec équipe interne (pas d'affiliés externes). Moins scalable mais contrôle qualité supérieur. Certains groupes opèrent ainsi (Cl0p, Play selon ses propres déclarations).

**Opérateurs franchisés**. Variante du RaaS aux règles plus strictes (territoires, cibles, comportements).

**Cartels** : coordination entre plusieurs groupes, partage d'infrastructure, coordination d'affiliés. DragonForce se présente ainsi depuis 2025 : chacun garde sa marque et loue l'infrastructure commune. L'étiquette « cartel » relève aussi de la publicité.

## 36.3 Les grands groupes, état à fin 2026

**LockBit** — leader historique, affecté par Operation Cronos (février 2024). Infrastructure saisie, Dmitry Khoroshev (LockBitSupp) identifié et sanctionné. Panneau piraté en mai 2025, version 5.0 en septembre 2025[^lockbit5-2], sans retrouver sa première place.

**ALPHV / BlackCat** — second historique, disparu en mars 2024 en gardant les 22 M USD de Change Healthcare. L'affilié lésé a conservé les données et relancé le chantage : **payer n'a rien garanti**.

**Cl0p** — modus operandi spécifique : exploitation de vulnérabilités d'edge devices et de logiciels de transfert ou de gestion (GoAnywhere et MOVEit en 2023, Oracle EBS en 2025). Silence, puis des dizaines ou centaines de victimes d'un coup.

**Black Basta** — 2022-début 2025, **terminé**. Ses échanges internes ont été publiés en février 2025[^blackbasta-3] ; ses membres et méthodes, dont le faux support sur Teams, sont passés ailleurs.

**Play / PlayCrypt** — actif depuis 2022, ciblage varié, rythme soutenu.

**Akira** — actif depuis mars 2023, l'un des plus constants. Visé par une opération internationale le 9 décembre 2026[^dystopia-3] : effet à mesurer.

**RansomHub** — apparu en février 2024, héritier d'affiliés d'ALPHV et de LockBit, premier en 2024. Infrastructure **éteinte depuis avril 2025** ; affiliés partis surtout chez Qilin et DragonForce.

**Qilin** — parmi les tout premiers en 2025 et 2026.

**Autour, en 2026** : INC, The Gentlemen, DragonForce, Play, et N0n, dont les revendications sont contestées[^bitdef-2].

**Sortis de scène** : 8Base (démantelé en février 2025), Hunters International (fermeture annoncée en juillet 2025), Black Basta, RansomHub.

**Réflexe** : un nom de groupe vit deux ou trois ans, un affilié plus longtemps. Suivre les **méthodes** autant que les marques.

## 36.4 Ampleur et tendances macro

**Rapports Coveware** (trimestriels), sur les dossiers traités par cette entreprise, surtout américains :

- **Montants** : au troisième trimestre 2026, médiane de 400 000 USD, moyenne de 1 025 278[^coveware-t3-2].
- **Taux de paiement** : environ 85 % début 2019, autour d'un quart fin 2024, et une tendance qui reste basse.
- **Biais** : une entreprise qui appelle un négociateur n'est pas une entreprise moyenne.
- **Secteurs et pays** : industrie, services et santé en tête, États-Unis largement devant. Une partie de l'écart vient de ce que les leak sites montrent les victimes qui **n'ont pas payé**.

**Rapports Chainalysis** sur crypto flux ransomware :

- **2023** : record, 1,25 milliard USD. **2024** : forte baisse, d'environ un tiers. **2025** : environ 820 millions[^chainalysis-rancon-2].
- Ces totaux sont **révisés à la hausse** les années suivantes, quand de nouvelles adresses sont identifiées : comparer des chiffres publiés au même moment.
- Le nombre de victimes affichées, lui, augmente. Moins d'argent, plus de cibles : les groupes compensent par le volume.

## 36.5 Les leak sites comme théâtre médiatique

Les leak sites ne sont pas que des outils de coercition — ils sont aussi **des théâtres médiatiques** pour les groupes.

**Construction de réputation**. Un groupe avec leak site flashy, design soigné, countdown dramatique construit sa réputation. Attire affiliés, impressionne futurs victimes, domine la presse.

**Concurrence entre groupes**. Leak sites montrent les trophées — cibles prestigieuses compromises. Les groupes se comparent, se défient, se vantent.

**Communication aux victimes**. Message implicite : « regardez ce qu'on peut faire, payez ou voyez votre nom ici ».

**Communication à la communauté cybercriminelle**. Recruter affiliés (top des ransom payout), attirer autres acteurs.

**Communication aux médias**. Certains groupes soignent leur relation presse — portails avec section « media contact », press kits, mises à jour régulières. Stratégies de RP criminelles.

**Narratifs politiques**. Certains groupes se drapent dans des narratifs (« on cible les corrompus », « on cible les gouvernements oppresseurs »), soit sincèrement, soit comme cover. REvil historique jouait sur cette corde ; certains groupes actuels aussi.

Pour l'analyste, le **ton** du leak site informe sur l'acteur. Ton brutal + minimaliste = groupe pragmatique. Ton élaboré + narratif = groupe attentif à l'image. Ton politique = potentiel de hybridation avec hacktivisme.

## 36.6 Les négociations

Une fois une victime compromise et revendiquée, les **négociations** commencent. Écosystème professionnalisé.

**Portails dédiés**. Chaque groupe maintient un portail de négociation (généralement sur .onion), avec chat, possibilité d'envoyer preuves d'exfiltration, compteur de rançon.

**Négociateurs**. Côté criminel, personnel dédié à la négociation. Souvent anglophones (ou utilisant traduction), patients, adoptant un ton « business ». Certains sont formés.

**Négociateurs côté victime**. Profession émergente. Cabinets spécialisés (Coveware et d'autres) connaissent les habitudes de chaque groupe. Le métier a ses dérives : aux États-Unis, d'anciens professionnels de la réponse à incident ont été poursuivis pour avoir mené des attaques ALPHV. **Vérifier qui l'on mandate**.

**Patterns de négociation** :

- **Demande initiale** souvent calée sur le chiffre d'affaires lu dans une base commerciale, parfois sur la **police d'assurance** trouvée dans les fichiers volés.
- **Rabais** fréquents, très variables : aucun taux ne se prévoit.
- **Preuve de déchiffrement** sur quelques fichiers.
- **« Preuve de suppression »** : un listing ou une vidéo, qui ne prouve rien. Lors de Cronos, la police a retrouvé chez LockBit des données de victimes ayant payé.
- **Délais** : de quelques jours à deux semaines, souvent prolongés.
- **Discuter n'engage pas à payer** : cela peut servir à gagner du temps et à savoir ce qui a été pris.

**Payer ou pas** : débat structurant, Ch.12. Tendance baisse du paiement.

**Sanctions OFAC** : certains groupes sanctionnés. Payer un groupe sanctionné expose à sanctions pour le payeur. En Europe aussi, mettre des fonds à disposition d'une entité listée est interdit. L'incertitude sur l'identité réelle du groupe reste à la charge de celui qui paie.

## 36.7 L'impact des disruptions policières

**Operation Cronos contre LockBit (février 2024)**. Coordination NCA, FBI, Europol, 10+ pays. Saisie infrastructure, publication de clés de déchiffrement (permettant restauration gratuite pour certaines victimes), identification et sanction Khoroshev, leak de communications internes.

**Impact** : LockBit a tenté un relaunch mais avec crédibilité sérieusement entamée. Affiliés ont migré vers concurrents (Akira, RansomHub, puis Qilin).

**Paiements** : la baisse de 2024 est nette au second semestre et **ne s'est pas effacée** : 2025 reste nettement sous le record de 2023[^chainalysis-rancon-2]. Le nombre d'attaques, lui, est reparti. L'opération a donc touché l'argent et la confiance plus que l'activité.

**Enseignements** :

- Les disruptions ont un impact **temporaire** sur le volume d'attaques, plus durable sur la confiance et les revenus.
- Les affiliés ne sont fidèles à aucune marque : ils migrent là où les conditions sont les meilleures.
- La **résilience structurelle** du ransomware est élevée — business model rentable, acteurs nombreux, juridictions permissives disponibles.
- Les **disruptions répétées** peuvent cependant augmenter les coûts opérationnels et réduire la confiance des affiliés — stratégie de long terme vs coup unique.

## 36.8 Les contre-mesures défensives émergentes

**Cyber-insurance**. A évolué — certaines polices excluent désormais les paiements à groupes sanctionnés, imposent due diligence pré-paiement, exigence de contrôles défensifs (MFA, EDR, backups testés) pour couverture. En France, l'indemnisation suppose une plainte déposée dans les 72 heures[^lopmi-2].

**Plans de continuité** éprouvés par exercices (tabletop, simulations). Objectif : récupérer **sans paiement**.

**Backups offline testés**. Le backup qui n'a jamais été testé ne marche pas. Test régulier de restauration partielle et complète.

**Cloisonnement et moindre privilège**. Limite la propagation latérale. Points souvent oubliés : accès à l'**hyperviseur** (chiffrer ESXi suffit à tout arrêter), console de sauvegarde hors du domaine, comptes de service.

**EDR/XDR et détection comportementale**. Détecter le ransomware **avant le chiffrement** — indicateurs d'exfiltration, modifications massives de fichiers, connexions C2.

**Threat hunting proactif** sur TTP ransomware connus.

**Coopération sectorielle** via ISAC pour partage rapide d'IoC.

**Coalitions d'États** : la Counter Ransomware Initiative, lancée par les États-Unis en 2021, compte plus de 70 membres et décourage les paiements des administrations. Son élan faiblit : le sommet de 2026 s'est achevé sans déclaration commune[^cri].

[^lockbit5-2]: Check Point, [LockBit est de retour](https://blog.checkpoint.com/research/lockbit-returns-and-it-already-has-victims/), octobre 2025.
[^blackbasta-3]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.
[^dystopia-3]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.
[^bitdef-2]: Bitdefender, [Threat Debrief, décembre 2026](https://www.bitdefender.com/en-gb/blog/businessinsights/bitdefender-threat-debrief-december-2026).
[^coveware-t3-2]: Coveware by Veeam, [tendances des paiements au troisième trimestre 2026](https://www.veeam.com/blog/cyber-extortion-payment-trends-q3-2026.html), 28 octobre 2026.
[^chainalysis-rancon-2]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), 26 février 2026.
[^lopmi-2]: Article L. 12-10-1 du code des assurances, expliqué par [Osborne Clarke](https://www.osborneclarke.com/fr/insights/cyber-attaque-le-depot-dune-plainte-dans-les-72-heures-devient-obligatoire-pour-etre).
[^cri]: Lawfare, [où en est la Counter Ransomware Initiative ?](https://www.lawfaremedia.org/article/is-the-counter-ransomware-initiative-keeping-up-with-ransomware), 2026.

---
