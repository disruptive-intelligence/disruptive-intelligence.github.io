---
title: Chapitre 14 — Évolution historique des écosystèmes cybercriminels
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 14.1 Des hackers isolés aux industries (2000-2026) — Quatre phases

**Phase 1 : L'ère artisanale (2000-2010).** Les acteurs sont des individus ou des petits groupes aux compétences techniques élevées. La monétisation est artisanale : vol de numéros de cartes bancaires, fraude en ligne basique, vente de zero-days à des cercles restreints. Les forums émergent (CarderPlanet, ShadowCrew) mais restent des espaces relativement petits. Les briques de l'industrie sont pourtant déjà là : le Russian Business Network invente l'hébergement bulletproof, ZeuS se vend en kit, et Liberty Reserve sert de banque avant le bitcoin. Les forces de l'ordre commencent à peine à comprendre l'ampleur du phénomène. Le profil type est le « hacker-entrepreneur » qui maîtrise toute la chaîne, de la compromission au cash-out.

**Phase 2 : La professionnalisation (2010-2018).** L'écosystème se structure. Les forums deviennent des places de marché sophistiquées avec escrow et arbitrage. Les premiers services « as-a-Service » apparaissent. Le ransomware émerge avec CryptoLocker (2013) ; le modèle RaaS suit avec Tox (2015) et Cerber (2016), puis GandCrab (2018) lui donne sa forme actuelle, avec affiliés, support et partage des gains. Les darknet markets se développent (Silk Road saisi en 2013, AlphaBay en 2017). La spécialisation des rôles s'accélère : les développeurs, les distributeurs, et les blanchisseurs deviennent des métiers distincts. Le Bitcoin permet une monétisation pseudo-anonyme à grande échelle.

**Phase 3 : L'industrialisation (2018-2024).** Le modèle RaaS domine. Conti, REvil, LockBit, BlackCat deviennent des « marques » avec des milliers de victimes. La double extorsion (chiffrement + menace de publication) se généralise. Les infostealers (RedLine, Raccoon, Vidar, Lumma) créent un marché massif de credentials volées qui alimente directement le ransomware. La supply chain criminelle atteint une maturité industrielle. Les rançons versées dépassent le milliard de dollars en 2023, un sommet jamais retrouvé depuis. La convergence crime-État s'intensifie.

**Phase 4 : La fragmentation (depuis 2024).** Cronos, l'exit scam d'ALPHV et la chute de RansomHub cassent le règne des grandes marques.

Le premier effet est l'émiettement : **plus d'acteurs, plus petits**. Au troisième trimestre 2026, 117 marques ont revendiqué au moins une victime, dont 42 pour la première fois. Les dix premières ne pèsent plus que 49 % des victimes publiées, contre 71 % au premier trimestre.[^cp-t3-3]

Le deuxième est économique : **plus d'attaques, moins d'argent**. En 2025, les victimes revendiquées augmentent de 50 %, mais les rançons tracées reculent de 8 %, à 820 millions de dollars. Environ 28 % des victimes auraient payé, un plancher.[^chainalysis-rancon-2]

La méthode change aussi. Le **vol sans chiffrement** se répand, et l'identité devient la porte d'entrée principale. Des **équipes anglophones, jeunes et très présentes sur les réseaux** s'installent à côté du monde russophone (voir Ch.7).

![Courbe des pertes déclarées au FBI, de 17,8 millions de dollars en 2001 à 20,9 milliards en 2025](../../../../assets/cartographie-des-ecosystemes-cybercriminels-ic3-pertes-par-an.webp)

*Les pertes déclarées au FBI : 17,8 millions de dollars en 2001, 20,9 milliards en 2025. Attention, l’axe des années n’est pas régulier. Graphique : FBI, [rapport IC3 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), page 4 (recadré).*

## 14.2 Les leçons des grandes disruptions

Chaque opération de disruption majeure révèle la structure de l'écosystème visé et démontre sa capacité — ou son incapacité — d'adaptation.

**Silk Road (2013).** La saisie du premier darknet market majeur par le FBI et l'arrestation de Ross Ulbricht ont démontré que les marchés Tor n'étaient pas invulnérables, mais ont aussi déclenché une prolifération de successeurs (Agora, AlphaBay, Hansa). L'écosystème a survécu en se dispersant.

**Emotet (janvier 2021).** L'opération coordonnée (Europol, FBI, polices de 8 pays) contre le botnet Emotet — le plus grand loader de malware au monde à l'époque — a démontré l'efficacité de la disruption technique (prise de contrôle de l'infrastructure C2). Emotet a réapparu en novembre 2021 avec une nouvelle infrastructure, démontrant la résilience des acteurs.

**Conti Leaks (février-mars 2022).** La fuite des communications internes du groupe Conti par un chercheur ukrainien après l'invasion russe de l'Ukraine a révélé la structure organisationnelle détaillée d'un opérateur RaaS (hiérarchie, salaires, processus de recrutement, infrastructure technique). Deux causes se mêlent dans la fin du groupe : son soutien public à l'invasion, qui rendait tout paiement risqué au regard des sanctions et divisait ses membres, et l'exposition de ses échanges. La marque disparaît en mai 2022, les équipes se redéploient (Royal/BlackSuit, Black Basta, Karakurt). La disruption par la confiance a tué la marque, pas les gens.

**Genesis Market (avril 2023, Operation Cookie Monster).** La saisie de ce marché de « digital fingerprints » (empreintes de navigateur complètes avec cookies de session permettant de se faire passer pour la victime) par le FBI et Europol a révélé l'ampleur du marché des identités numériques volées : 80 millions de credentials de 1,5 million de machines compromises.

**LockBit / Operation Cronos (février 2024).** L'opération coordonnée par la NCA britannique et le FBI a saisi 34 serveurs, retourné le leak site contre ses auteurs et obtenu plus de 7 000 clés de déchiffrement. En mai 2024, l'administrateur est nommé, sanctionné et inculpé (Dmitri Khorochev, citoyen russe). Leçon pour les victimes : les enquêteurs ont retrouvé sur les serveurs des données que LockBit avait promis de supprimer contre paiement.[^coveware-t2] Leçon pour l'analyste : le groupe a survécu deux ans, mais sans jamais retrouver son rang.

**Lumma Stealer (mai 2025).** Microsoft, le DOJ, Europol et le JC3 japonais ont coordonné la saisie de plus de 2 300 domaines liés à l'infrastructure de l'infostealer Lumma, identifiant plus de 394 000 machines infectées mondialement. L'opération a temporairement perturbé les opérations, mais Trend Micro a observé un retour à l'activité normale dès juin-juillet 2025. Le vrai coup est venu à l'automne, de rivaux qui ont publié l'identité présumée de ses opérateurs : ses clients sont partis vers Vidar et StealC.[^lumma-dox]

**RAMP (janvier 2026).** Saisi par le FBI, son administrateur renonce à le rebâtir. L'activité ne disparaît pas, elle se divise entre un forum fermé et payant et un forum ouvert. Pour la surveillance, c'est une perte de visibilité.[^ramp-apres-3]

**Akira, opération Dystopia (décembre 2026).** Treize pays, plus de 300 serveurs et domaines saisis ou perturbés, 750 serveurs copiés, et l'arrestation en Roumanie de l'hébergeur présumé du groupe. Akira aurait fait plus de 12 000 victimes et extorqué quelque 355 millions d'euros.[^dystopia] La méthode vaut d'être notée : frapper le **prestataire** en même temps que la marque.

**Leçon transversale :** Les disruptions techniques ralentissent mais ne détruisent pas les écosystèmes résilients. Les disruptions de la confiance (fuites internes, exposition d'une identité) usent plus durablement, parce qu'une réputation se reconstruit moins vite qu'un serveur. Les opérations récentes combinent donc les deux.

## 14.3 Tendances actuelles et anticipation (fin 2026)

**Les identifiants volés sont une porte d'entrée majeure, pas la seule.** Verizon a croisé les victimes de rançongiciel publiées et les fuites d'identifiants : 27 % n'avaient subi aucune fuite dans l'année. Parmi les autres, la moitié en avait connu une dans les 95 jours précédents.[^dbir-2] Une corrélation, pas une preuve que cet identifiant-là a servi.

**L'accès se dévalue.** Le DBIR situe la valeur médiane d'un accès simple autour de 700 dollars, celle d'un compte administrateur autour de 1 300.[^dbir-2] L'offre explose, les accès de qualité restent chers.

**L'IA a changé d'échelle en dix-huit mois.** Ses usages criminels sont souvent confondus, alors que trois phénomènes distincts se superposent.

L'**assistance** est généralisée : hameçonnage sans fautes, traduction, clonage de voix, tri des données volées, appui au développement. Certains programmes RaaS en font un argument commercial.[^iocta-4]

L'**automatisation d'une attaque entière** reste rare. En juillet 2026, Sysdig a documenté JADEPUFFER, première extorsion par rançongiciel conduite par un agent. Microsoft voit depuis des intrusions comparables, en petit nombre, entrées par des services exposés aux vulnérabilités connues.[^mddr]

Le **vol d'IA**, enfin, est un marché à part. Des clés d'API et des comptes cloud volés servent à consommer des modèles aux frais de la victime (*LLMjacking*), parfois plus de 100 000 dollars par jour, puis sont revendus.[^llmjacking]

Pour la cartographie : l'IA supprime des rôles (traducteur, négociateur débutant, développeur moyen) et brouille les indices de langue et de style.

**La visibilité recule.** Les forums centraux ferment, le recrutement passe par des espaces payants, des recommandations et des messageries privées. Un analyste voit donc moins d'annonces, sans qu'il y ait moins d'activité.

[^cp-t3-3]: Check Point Research, [état des rançongiciels au troisième trimestre 2026](https://research.checkpoint.com/2026/the-state-of-ransomware-q3-2026/), 18 novembre 2026.
[^chainalysis-rancon-2]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), février 2026, d'après Arete.
[^coveware-t2]: Coveware, [les issues défavorables sont plus fréquentes qu'on ne le dit](https://coveware.com/2026/07/adverse-cyber-extortions-are-more-common-than-commonly-advised/), deuxième trimestre 2026.
[^lumma-dox]: SecurityWeek, [l'activité de Lumma chute après une divulgation d'identités](https://www.securityweek.com/lumma-stealer-activity-drops-after-doxxing/), octobre 2025.
[^ramp-apres-3]: Rapid7, [l'après-RAMP](https://www.rapid7.com/blog/post/tr-post-ramp-allegations-fragmentation-ransomware-underground-rebuild/), 25 février 2026.
[^dystopia]: BleepingComputer, [Akira perturbé par une opération mondiale](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/), décembre 2026.
[^dbir-2]: Verizon, [DBIR 2026](https://www.verizon.com/business/resources/T343/reports/2026-dbir-data-breach-investigations-report.pdf).
[^iocta-4]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^mddr]: Microsoft, [Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf).
[^llmjacking]: InCyber News, [l'industrialisation du LLMjacking](https://incyber.org/article/google-documente-industrialisation-llmjacking/), novembre 2026, d'après Google.

---
