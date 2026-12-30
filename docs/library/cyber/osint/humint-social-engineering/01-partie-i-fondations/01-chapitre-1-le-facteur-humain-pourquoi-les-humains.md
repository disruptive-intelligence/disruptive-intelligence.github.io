---
title: 'Chapitre 1 — Le facteur humain : pourquoi les humains sont le maillon'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 1.1 La vulnérabilité humaine comme constante

Le social engineering ne repose pas sur l'exploitation d'une faiblesse individuelle. Il exploite des réponses cognitives normales, câblées par l'évolution, que chaque être humain partage : la tendance à faire confiance, le désir de coopérer, la sensibilité à l'autorité, l'aversion au conflit. Un employé qui tient la porte à un inconnu portant un gilet haute visibilité ne fait pas preuve de négligence — il fait preuve de civilité. C'est précisément cette normalité qui rend le social engineering si redoutable : il détourne des comportements sociaux sains pour atteindre des objectifs malveillants.

Aucune technologie ne peut éliminer le facteur humain. Les pare-feux bloquent des paquets, les antivirus détectent des signatures, les systèmes de détection d'intrusion analysent du trafic — mais aucun de ces dispositifs ne peut empêcher un ingénieur R&D de répondre à un faux recruteur sur LinkedIn, ni un comptable de valider un virement demandé par une voix qui ressemble à celle du directeur général. La surface d'attaque humaine n'est pas un résidu de mauvaise hygiène informatique : c'est une constante structurelle de toute organisation qui emploie des êtres humains.

Cette constante ne signifie pas que la défense est impossible. Elle signifie que la défense ne peut pas reposer uniquement sur la technologie. La résilience d'une organisation face au social engineering se construit sur trois piliers : la sensibilisation ciblée (comprendre les mécanismes, pas réciter des règles), les processus vérifiés (double validation, callback, séparation des tâches) et la culture de sécurité (un environnement où signaler un doute est valorisé, pas puni). Le présent cours développe ces trois piliers dans leur dimension offensive et défensive.

## 1.2 Le social engineering dans le spectre des menaces

Le social engineering n'est pas synonyme de phishing. Le phishing est un vecteur — le plus visible, le plus documenté, le plus mesuré — mais il ne représente qu'une fraction du spectre. Le social engineering est un corpus structuré de techniques qui couvre l'ensemble des interactions humaines exploitables : communication numérique (email, téléphone, messagerie), interaction physique (intrusion, tailgating, impersonation), relation interpersonnelle (élicitation, cultivation, recrutement).

Les mesures disponibles convergent sur l'importance du sujet, à condition de bien lire ce que chacune compte. Selon le DBIR 2026 de Verizon, le facteur humain est présent dans 62 % des violations de données, contre 60 % un an plus tôt. La catégorie « Social Engineering » proprement dite n'en représente pourtant que 16 %, au troisième rang. Les deux chiffres ne mesurent pas la même chose : le premier compte aussi les erreurs et les identifiants volés. Le même rapport note que 41 % des violations par ingénierie sociale passent par autre chose que l'email seul : téléphone, SMS, réseaux sociaux ou messageries.[^dbir]

Les équipes de réponse à incident voient le phénomène d'encore plus près. Chez Unit 42, 36 % des dossiers traités entre mai 2024 et mai 2025 ont commencé par une tactique d'ingénierie sociale, sans zero-day ni malware sophistiqué, simplement par l'exploitation de la confiance. Plus d'un tiers de ces cas ne passaient même pas par le phishing, mais par des appels au support, de fausses alertes système ou un référencement piégé.[^unit42se] Chez Mandiant, l'appel vocal est devenu en 2025 le deuxième vecteur initial (11 %), derrière l'exploitation de failles (32 %) et loin devant l'email (6 %).[^mtrends]

Côté pertes, le BEC (*Business Email Compromise*) représente environ 3 milliards de dollars déclarés au FBI en 2025. C'est le deuxième poste, derrière la fraude à l'investissement.[^ic3]

> **Un chiffre à ne pas reprendre.** « 98 % des cyberattaques reposent sur l'ingénierie sociale » circule dans beaucoup de supports de formation, sans étude identifiable derrière. Les pourcentages ci-dessus varient du simple au quadruple parce que chaque source compte autre chose (violations, incidents, vecteur initial). Toujours citer la source, l'année et ce qui est compté.

L'évolution de la menace est marquée par deux tendances convergentes. D'une part, l'industrialisation : les campagnes de phishing sont automatisées, les kits de phishing-as-a-service sont accessibles à des acteurs peu qualifiés, les techniques de contournement MFA (Evilginx, reverse proxy) se démocratisent. D'autre part, la sophistication ciblée : les groupes APT investissent des semaines dans la construction de relations de confiance avant l'envoi du premier payload, le clonage vocal sert déjà dans des fraudes au président, et l'IA générative produit des leurres personnalisés à l'échelle. Entre les deux s'est installée une troisième voie : des groupes criminels qui recrutent des appelants et téléphonent au support informatique ou directement aux salariés (Ch.7 et Ch.10).

## 1.3 Le spectre du social engineering : matrice de positionnement

Pour naviguer dans ce cours, il est essentiel de distinguer clairement les différentes dimensions du social engineering et les disciplines connexes. La matrice ci-dessous pose les fondations terminologiques du cours.

| Dimension | Définition | Exemples | Chapitre(s) de référence |
|---|---|---|---|
| **Social engineering numérique** | Obtenir un accès, une action ou une information par manipulation via un canal numérique | Phishing, vishing, smishing, BEC, quishing | Ch.6-11 |
| **Social engineering physique** | Obtenir un accès physique ou une information par manipulation en personne | Tailgating, impersonation, dumpster diving | Ch.12-16 |
| **Élicitation** | Extraction d'information dans une conversation apparemment normale — la cible ne sait pas qu'elle est interrogée | Conversation de salon, faux recruteur, debriefing informel | Ch.14, 22, 28 |
| **HUMINT** | Collecte structurée de renseignement par des sources humaines — relation dans la durée | Repérage, développement, recrutement, exploitation d'une source | Ch.3, 17 |
| **Contre-ingénierie sociale** | Détection, interruption, signalement, protection et résilience face aux tentatives de SE | Contre-élicitation, formation, processus de vérification, culture de signalement | Ch.21-25 |
| **Red team SE** | Simulation autorisée de techniques de SE dans un cadre contractuel et éthique | Test d'intrusion physique, campagne de phishing contrôlée | Ch.19-20 |
| **Attaquant réel** | Exploitation malveillante des mêmes techniques sans cadre ni consentement | APT, BEC criminel, fraude, espionnage | Ch.17-18 |

Cette matrice n'est pas décorative. Elle structure l'ensemble du cours. Chaque technique abordée sera positionnée sur ce spectre, avec les implications éthiques et juridiques correspondantes. La même technique d'élicitation utilisée par un red teamer dans un cadre autorisé et par un agent de renseignement étranger sans consentement de la cible relève de deux réalités juridiques et éthiques totalement différentes, même si le mécanisme psychologique exploité est identique.

## 1.4 Éthique et cadre légal

la ligne entre test autorisé et manipulation

Le social engineering opère dans un espace éthique et juridique sous tension permanente. Les mêmes techniques qui permettent à un red teamer de tester les défenses d'une organisation sont celles qu'utilise un attaquant réel pour compromettre cette même organisation. La différence ne réside pas dans la technique, mais dans le cadre.

**Le cadre du test autorisé.** Un test de social engineering légitime repose sur quatre piliers indissociables. Premièrement, une autorisation écrite explicite signée par un représentant habilité de l'organisation (le dirigeant, ou le titulaire d'une délégation ; la signature du RSSI seul ne suffit que s'il a reçu cette délégation). Cette lettre de mission doit définir le scope (quels sites, quels employés, quels vecteurs sont autorisés), la durée, les objectifs et les limites. Deuxièmement, un scope clairement borné : les techniques autorisées sont listées, les lignes rouges sont explicites, et les tiers concernés (bailleur, hébergeur, prestataire dont le nom sera utilisé) ont donné leur accord séparément. Troisièmement, un protocole d'urgence : un « safe word » ou un contact de référence permettant au red teamer de s'identifier immédiatement s'il est intercepté ou si une situation dégénère. Ce contact est joignable en permanence, sait vérifier la lettre de mission et connaît la conduite à tenir si la police intervient. Quatrièmement, une clause de confidentialité des résultats individuels : les résultats du test évaluent les processus et la culture, pas les individus.

**Les limites absolues.** Même dans un cadre autorisé, certaines techniques sont proscrites. Le red teamer ne doit jamais exploiter des vulnérabilités personnelles réelles (problèmes de santé, difficultés financières, addictions, situations familiales). Il ne doit jamais recourir au chantage, à l'intimidation réelle, ni créer de détresse psychologique durable. Il ne doit jamais établir de relation intime ou affective avec une cible dans le cadre d'un test. Ces limites ne sont pas des recommandations : ce sont des lignes rouges non négociables qui distinguent le professionnel éthique du manipulateur.

**Le cadre juridique.** En droit français, le social engineering malveillant relève de plusieurs infractions : escroquerie (art. 313-1 du Code pénal), usurpation d'identité (art. 226-4-1), accès frauduleux à un système de traitement automatisé de données (art. 323-1 et suivants), atteinte au secret des correspondances (art. 226-15), captation de paroles sans consentement (art. 226-1). Le RGPD encadre strictement le traitement des données personnelles collectées, y compris dans un contexte de test autorisé. Le droit du travail impose des limites sur la surveillance des employés et les sanctions disciplinaires pouvant résulter d'un test (le cadre juridique complet est détaillé au Ch.19 et à l'Annexe F).

## 1.5 Articulation avec la bibliothèque

Ce cours s'inscrit dans un écosystème de cours spécialisés avec lesquels il entretient des renvois croisés explicites, sans créer de dépendance forte. Chaque cours reste exploitable seul.

Le cours *Cybersécurité du quotidien* adopte le prisme de la victime : reconnaître une tentative de phishing, protéger ses comptes, adopter les bons réflexes. Le présent cours explique comment ces attaques sont construites, pourquoi elles fonctionnent et comment les tester et les détecter à l'échelle d'une organisation.

Le cours *Intelligence économique* traite l'HUMINT d'entreprise légal : collecte d'information en salon professionnel, debriefing de collaborateurs, veille concurrentielle. Le présent cours approfondit les techniques d'élicitation, les étend au contexte du renseignement étatique et traite la dimension contre-ingérence.

Le cours *APT* traite le social engineering comme vecteur d'accès initial dans les campagnes de menaces avancées. Le présent cours détaille les techniques elles-mêmes, leur construction et leur défense.

Le cours *OSINT Mastery* fournit les méthodes de reconnaissance en sources ouvertes. Le présent cours montre comment cette reconnaissance alimente directement la crédibilité des prétextes de social engineering (voir Ch.5).

---

> **🔴 FIL ROUGE — Opération CONFIANCE — Épisode 1**
>
> **Contexte.** Nathan Vilar, 32 ans, consultant en sécurité offensive (red team) au sein du cabinet de conseil en cybersécurité CyberEdge Partners, reçoit un appel de Lucie Ferraro, RSSI d'Helios Aéronautique. Helios est un équipementier aéronautique de 1 200 employés, réparti sur trois sites en France : siège social à Toulouse (direction, commercial, RH, finance), site de production à Bordeaux (atelier, logistique, qualité) et bureau R&D à Paris (ingénierie, prototypage, brevets).
>
> **Le mandat.** Helios vient de remporter un contrat de sous-traitance pour un programme de défense européen. Le comité de direction, alerté par les retours de la DGSI sur les risques d'ingérence économique dans le secteur aéronautique, décide de mandater un test d'intrusion physique et social engineering complet. La lettre de mission est signée par le DG (Marc Tessier) et la RSSI. Le scope couvre les trois sites, tous les employés (y compris le comité de direction), et toutes les techniques de social engineering sauf le chantage et l'exploitation de vulnérabilités personnelles (santé, finance, vie privée). Durée : 6 semaines. Budget : 45 000 € HT.
>
> Nathan constitue son équipe : lui-même (lead, élicitation, intrusion physique), Yasmine Berrada (phishing, vishing, OSINT) et Thomas Schaeffer (infrastructure technique, implants). Première étape : la reconnaissance.

[^dbir]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^unit42se]: Palo Alto Networks, Unit 42, [2025 Global Incident Response Report: Social Engineering Edition](https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/), juillet 2025 (dossiers traités de mai 2024 à mai 2025).
[^mtrends]: Mandiant, [M-Trends 2026](https://cloud.google.com/security/resources/m-trends), rapport sur les enquêtes de 2025.
[^ic3]: FBI, IC3 : [synthèse de l'American Bankers Association](https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/) et [The Register](https://www.theregister.com/2026/04/07/cybercrime_losses_reach_alltime_high/), avril 2026, sur le rapport annuel 2025.

---
