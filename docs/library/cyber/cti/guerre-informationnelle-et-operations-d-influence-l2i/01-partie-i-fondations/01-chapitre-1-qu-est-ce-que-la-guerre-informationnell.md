---
title: Chapitre 1 — Qu'est-ce que la guerre informationnelle
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 1.1 Définitions et périmètre

La guerre informationnelle désigne l'ensemble des actions offensives et défensives visant à exploiter, protéger ou dégrader l'environnement informationnel d'un adversaire — c'est-à-dire les systèmes, les contenus et les processus cognitifs par lesquels une société produit, diffuse et interprète l'information. Elle ne se limite pas à la diffusion de faux contenus : elle englobe la manipulation des perceptions, la subversion des processus de décision et l'exploitation des vulnérabilités cognitives d'une population cible.

Plusieurs terminologies coexistent, issues de traditions stratégiques différentes. L'***information warfare*** anglo-saxonne renvoie historiquement à une acception large, incluant la guerre électronique, les opérations psychologiques, la déception militaire et les opérations sur les réseaux informatiques. Les ***influence operations*** (IO) se concentrent sur la seule dimension cognitive : modifier les attitudes, les comportements ou les décisions d'un public cible par des moyens informationnels.

Les **PSYOP**, issues du vocabulaire militaire américain, visent spécifiquement à influencer les émotions, attitudes et comportements d'audiences étrangères. Renommées MISO (*Military Information Support Operations*) en 2010, elles ont retrouvé le nom de PSYOP par un mémorandum du 2 décembre 2025.[^psyop] Les deux termes cohabitent donc dans les textes, et il faut les lire comme des synonymes.

La **propagande**, enfin, est un terme plus ancien, aujourd'hui connoté péjorativement, mais qui reste une catégorie analytique pertinente : la diffusion délibérée et systématique de messages pour influencer les opinions. On la dit *blanche* quand la source est identifiée, *grise* quand elle est incertaine, *noire* quand elle est dissimulée ou faussement attribuée. Cette gradation reste très utile pour décrire une chaîne de diffusion, où un même récit passe souvent du noir au gris, puis au blanc.

La convergence de ces concepts est croissante : les opérations contemporaines combinent typiquement des composantes cyber (compromission de systèmes), informationnelles (diffusion de contenus) et cognitives (exploitation de biais).

Le vocabulaire européen a suivi cette évolution. L'Union européenne parle de **FIMI** (*Foreign Information Manipulation and Interference*), qui décrit un **comportement** étranger, manipulateur, intentionnel et coordonné. Ce comportement est le plus souvent légal, et le terme ne préjuge pas de la véracité du contenu. Le droit français emploie, lui, la notion d'**ingérence numérique étrangère** (INE), définie par quatre critères que la section suivante détaille. Les deux notions se recouvrent largement sans être identiques : la première décrit une menace, la seconde déclenche une compétence.

En France, la **stratégie nationale de lutte contre les manipulations de l'information 2026-2030**, première du genre, sépare trois métiers que l'on confond facilement :[^strat]

| Domaine | Pilote | Objet |
|---|---|---|
| Stratégie d'influence | Ministère de l'Europe et des Affaires étrangères | Porter les positions et l'image de la France |
| Lutte informatique d'influence (L2I) | Ministère des Armées, COMCYBER | Agir dans le champ informationnel hors du territoire national, en appui des opérations |
| Lutte contre les manipulations de l'information (LMI) | SGDSN et VIGINUM | Détecter, caractériser et entraver ce qui vise le débat public français |

> **Piège de vocabulaire.** « L2I » désigne au sens strict la **doctrine militaire** de 2021. Le travail décrit dans ce cours relève surtout de la **LMI**. Confondre les deux dans une note fait croire que les armées agissent sur le débat public national, ce que la doctrine exclut.

## 1.2 Le spectre de la manipulation de l'information

Toute influence n'est pas manipulation. La diplomatie publique, le plaidoyer (advocacy), le lobbying, la communication politique, le journalisme d'opinion sont des pratiques légitimes d'influence dans une société démocratique. Le problème commence quand l'influence recourt à des moyens inauthentiques (faux comptes, identités fictives, coordination clandestine), à des contenus délibérément inexacts ou trompeurs, ou quand elle implique un acteur étranger qui dissimule son rôle.

Aucun de ces trois éléments ne suffit à lui seul. Un compte anonyme n'est pas une manipulation, une erreur de fait non plus, et un État étranger a le droit de défendre publiquement ses positions. C'est leur combinaison qui fait basculer dans la manipulation.

La qualification repose donc sur un faisceau de critères, pas sur le contenu seul. VIGINUM, le service français de vigilance et de protection contre les ingérences numériques étrangères, en utilise quatre, **cumulatifs**, fixés par décret (n° 2021-922, modifié par le n° 2026-70 du 11 février 2026)[^pr27] :

1. des allégations ou imputations de faits **manifestement inexactes ou trompeuses** ;
2. une diffusion **artificielle ou automatisée, massive et délibérée** ;
3. une atteinte, réelle ou potentielle, aux **intérêts fondamentaux de la Nation** ;
4. l'implication, directe ou indirecte, d'un **acteur étranger**, étatique ou non.

Cette grille permet de distinguer le débat public interne, même virulent, de l'ingérence caractérisée. Elle écarte aussi une **opinion**, même extrême ou reprise d'un récit étranger, puisque le premier critère ne porte que sur des faits. Elle écarte enfin un compte officiel d'ambassade qui ment à visage découvert : c'est de l'influence hostile, à laquelle répond la diplomatie, mais pas une INE.

La « ligne grise » entre influence légitime et manipulation hostile est cependant l'un des défis structurants du domaine. D'abord parce que **le vrai peut tromper** : un narratif peut être factuellement exact mais présenté de manière trompeuse, par sélection de faits, décontextualisation ou cadrage émotionnel. Ce n'est pas un cas marginal. Selon le SGDSN, environ 80 % des opérations suivies par VIGINUM instrumentalisent du vrai, et seules 20 % créent du faux.[^aud]

Ensuite parce que **l'ouvert et le clandestin se renforcent**. Un acteur étatique peut exprimer une position officielle, ce qui est légitime, tout en la faisant amplifier par des réseaux inauthentiques, ce qui ne l'est plus. La distinction entre propagande d'État assumée (RT, CGTN) et manipulation clandestine (Storm-1516, Doppelgänger) est analytiquement claire mais opérationnellement poreuse.

Enfin, **ce que l'on voit n'est qu'une fraction de l'ensemble**. Sur un échantillon d'environ 3 000 canaux analysés par le Service européen pour l'action extérieure (SEAE), 9,5 % sont liés ouvertement à un État ; plus de 90 % sont clandestins.[^eeas4] Surveiller les médias d'État est donc nécessaire, mais n'éclaire qu'une petite partie du dispositif.

## 1.3 Mésinformation, désinformation, malinformation (MDM)

Le triptyque MDM, popularisé par le travail de Claire Wardle et Hossein Derakhshan pour le Conseil de l'Europe (2017), reste un cadre de référence utile malgré ses limites.

La **mésinformation** est la diffusion d'informations fausses sans intention de nuire : l'individu qui partage une rumeur en croyant rendre service, le média qui publie une information non vérifiée dans la précipitation. L'absence d'intention malveillante ne réduit pas l'impact : une mésinformation virale peut causer autant de dégâts qu'une désinformation planifiée.

La **désinformation** implique une intention délibérée de tromper. Elle recouvre la création de contenus fabriqués (articles inventés, documents contrefaits, deepfakes), la manipulation de contenus existants (montages, citations hors contexte, images retouchées) et le détournement de contenus réels dans un cadre interprétatif trompeur. La désinformation est le cœur des opérations d'influence documentées dans ce cours.

La **malinformation** est la diffusion d'informations réelles mais dans un but malveillant : fuites ciblées de données privées, doxxing, publication de conversations privées hors contexte. Le hack-and-leak (Ch.9) relève typiquement de cette catégorie quand les documents publiés sont authentiques mais instrumentalisés.

**Limites du triptyque.** En pratique, la distinction est souvent floue. Les opérations sophistiquées mêlent contenus vrais et faux : une technique efficace consiste à injecter des documents falsifiés dans un corpus de vrais documents fuités (*poison pill*). Surtout, le triptyque ne capture pas la dimension comportementale : un contenu factuel diffusé par des milliers de comptes coordonnés inauthentiques constitue une manipulation, même si le message est exact.

C'est pourquoi les cadres d'analyse contemporains complètent la taxonomie MDM en intégrant les acteurs, les comportements et les canaux, pas seulement le contenu. Trois sont à connaître, et ils ne servent pas à la même chose.

**ABCDE** (*Actor, Behaviour, Content, Degree, Effect*) a été formalisé par James Pamment pour la fondation Carnegie en 2020, à la demande du SEAE.[^abcde] Ses cinq lettres forment un bon plan de note d'analyse, parce qu'elles obligent à répondre à cinq questions distinctes : qui, comment, quoi, à quelle échelle, avec quel résultat. **DISARM** est un catalogue de tactiques et de techniques, sur le modèle d'ATT&CK (Ch.6, Annexe B). C'est un langage commun entre équipes. L'***Online Operations Kill Chain***, proposée par Ben Nimmo et Eric Hutchins en 2023, découpe une opération en dix phases, de l'acquisition des moyens à la persistance.[^killchain] Elle est précieuse au moment d'agir, car elle aide à chercher **où** entraver l'opération.

## 1.4 Pourquoi c'est un sujet critique en 2026-2027

Plusieurs dynamiques convergent pour faire de la guerre informationnelle l'un des enjeux stratégiques majeurs de la période actuelle.

L'**IA générative** a transformé l'économie de la désinformation, pas sa logique. Le coût de production d'un texte, d'une image, d'une voix ou d'une vidéo tend vers zéro. Un opérateur peut produire des articles dans des dizaines de langues et des milliers de profils uniques, sans traducteur ni graphiste.

La diffusion et la viralité restent pourtant le verrou. Produire cent articles ne sert à rien si personne ne les lit, et c'est ce qui faisait parler VIGINUM, en février 2025, d'une « évolution » plus que d'une « révolution ».[^vigia] Les chiffres vont dans ce sens. L'IA apparaît dans 27 % des incidents recensés par le SEAE en 2025, soit 147 cas contre 41 un an plus tôt, avec une qualité et un engagement souvent faibles.[^eeas4] Chez Meta, **tous** les réseaux démantelés au premier semestre 2026 l'utilisaient, et tous ont été trouvés par des signaux de comportement, pas par l'analyse des contenus.[^metah2] Le chapitre 27 revient sur ce point en détail.

La **polarisation politique** dans les démocraties occidentales crée un terreau fertile pour les opérations d'influence. Les sociétés fragmentées sont plus vulnérables : les opérations n'ont pas besoin de créer des fractures, elles exploitent et amplifient celles qui existent déjà. Les sujets de polarisation — immigration, identité, coût de la vie, politique étrangère — sont systématiquement instrumentalisés par les campagnes documentées.

Le **cycle électoral** est dense, et il fixe le rythme des opérations. Le SEAE a recensé **540 incidents** FIMI en 2025, portés par environ 10 500 canaux. Les premières cibles étaient l'Ukraine (112 incidents), la France (107), la Moldavie (94), l'Allemagne (71) et les États-Unis (51).[^eeas4] En 2024, les élections européennes avaient à elles seules fait l'objet de 42 tentatives russes documentées.

L'année 2026 a prolongé la série, avec des opérations visant les municipales françaises en mars, la Hongrie en avril et l'Arménie en juin. La **présidentielle française** se tient les 18 avril et 2 mai 2027, et VIGINUM anticipe une accentuation de la menace (Ch.26).

Les **conflits armés** sont devenus des champs de bataille informationnels majeurs. Le conflit russo-ukrainien est le cas le plus documenté de guerre informationnelle moderne, combinant propagande militaire, désinformation massive, contre-narratif stratégique et OSINT citoyenne à une échelle sans précédent. Le conflit au Proche-Orient a ajouté une dimension supplémentaire avec une guerre des images multipartite et un fact-checking sous pression opérationnelle extrême.

L'**effondrement de la confiance institutionnelle** amplifie la vulnérabilité. La défiance envers les médias, les gouvernements, les institutions scientifiques et les plateformes crée un vide que les opérations d'influence comblent. Deux notions décrivent ce phénomène, et il faut les distinguer.

Le ***deep doubt*** est un scepticisme généralisé, où l'on ne croit plus rien parce que tout peut être faux. C'est à la fois une conséquence et un objectif des campagnes : une population qui ne croit plus rien ne se mobilise plus pour rien.

Le **dividende du menteur** (*liar's dividend*) est le bénéfice qu'un menteur tire de ce doute en niant un fait réel. Le concept vient des juristes Robert Chesney et Danielle Citron (2019). Testé sur plus de 15 000 Américains, l'effet existe pour un scandale rapporté par **écrit**, et presque pas quand il existe une **vidéo**.[^liar] La vidéo garde donc une force de preuve particulière, ce qui explique aussi pourquoi les faussaires s'y intéressent.

## 1.5 Articulation avec la bibliothèque

Ce cours couvre la guerre informationnelle comme phénomène stratégique, opérationnel et analytique. Il s'articule avec plusieurs autres cours de la bibliothèque sans en dépendre.

Le cours **Intelligence économique** (IE) traite de l'influence dans un prisme entreprise et souveraineté économique — ses chapitres 60 à 64 et 67 ([tome IV](../../intelligence-economique-tome-iv-influencer-piloter-s-exercer/index.md)) couvrent la guerre économique informationnelle, les campagnes de déstabilisation visant des entreprises, et la protection du patrimoine informationnel. Le présent cours complète cette perspective par le prisme étatique et géopolitique.

Le cours **CTI** (Cyber Threat Intelligence) traite de l'attribution technique des cyberattaques — les méthodes de suivi d'infrastructure, d'analyse de TTPs et d'attribution sont directement transposables aux opérations d'influence (Ch.13, Ch.16). Les opérations de type hack-and-leak (Ch.9) font le pont entre CTI et guerre informationnelle.

Le cours **OSINT Mastery** fournit le socle technique de détection — analyse de réseau social, analyse d'images, investigation d'infrastructure, collecte sur Telegram et plateformes fermées. Le présent cours mobilise ces techniques dans le contexte spécifique de la lutte contre les manipulations de l'information.

Le cours **APT** traite des groupes de menace persistante avancée, dont certains opèrent dans le domaine informationnel (APT28/GRU dans les opérations hack-and-leak, unité 29155 dans la coordination de Storm-1516). La convergence entre cyberespionnage et opérations d'influence est une tendance documentée.

> **🔵 BROUILLARD — Épisode 1**
> Élise Renaud reçoit un signalement automatique un lundi matin : le système de monitoring a détecté 47 comptes X créés en moins de 72 heures, partageant les mêmes URLs vers trois sites web se présentant comme des médias d'actualité alternative en français. Les noms de domaine sont enregistrés depuis moins de deux semaines. Les comptes ont des biographies construites, des photos de profil variées, et ont commencé à publier du contenu non politique avant de pivoter vers des narratifs polarisants sur l'immigration et la politique étrangère européenne. Premier réflexe d'Élise : s'agit-il d'un faux positif — une campagne marketing mal calibrée, un réseau de spam commercial — ou des signaux précurseurs d'une opération coordonnée ? Elle ouvre une fiche de triage et lance les premières vérifications : ancienneté des comptes, cohérence des photos de profil, analyse des URLs partagées, horaires de publication.

[^psyop]: [Changing the Term Military Information Support Operations Back to Psychological Operations](https://media.defense.gov/2025/Dec/08/2003839440/-1/-1/0/CHANGING-THE-TERM-MILITARY-INFORMATION-SUPPORT-OPERATIONS-BACK-TO-PSYCHOLOGICAL-OPERATIONS.PDF), mémorandum du 2 décembre 2025.
[^strat]: SGDSN, *Stratégie nationale de lutte contre les manipulations de l'information 2026-2030*, février 2026. Présentation dans le [rapport du Sénat n° 881](https://www.senat.fr/rap/r25-881/r25-881.pdf), juillet 2026.
[^pr27]: VIGINUM, [Élection présidentielle 2027 : guide de sensibilisation](https://www.sgdsn.gouv.fr/files/files/viginum/Publications/VIGINUM_Guide_Sensibilisation_PR27.pdf), novembre 2026.
[^aud]: Assemblée nationale, [audition du SGDSN et de VIGINUM](https://www.assemblee-nationale.fr/dyn/17/comptes-rendus/cion_afetr/l17cion_afetr2526058_compte-rendu.pdf), 28 avril 2026.
[^eeas4]: SEAE, [4th EEAS Annual Report on Foreign Information Manipulation and Interference Threats](https://www.eeas.europa.eu/eeas/4th-eeas-annual-report-foreign-information-manipulation-and-interference-threats_en), mars 2026.
[^abcde]: James Pamment, [The EU's Role in Fighting Disinformation: Crafting a Disinformation Framework](https://carnegieendowment.org/research/2020/09/the-eus-role-in-fighting-disinformation-crafting-a-disinformation-framework), Carnegie Endowment, septembre 2020.
[^killchain]: Ben Nimmo et Eric Hutchins, [Phase-based Tactical Analysis of Online Operations](https://carnegieendowment.org/research/2023/03/phase-based-tactical-analysis-of-online-operations), Carnegie Endowment, mars 2023.
[^vigia]: VIGINUM, *Défis et opportunités de l'intelligence artificielle dans la lutte contre les manipulations de l'information*, 7 février 2025 ([liste des publications](https://www.sgdsn.gouv.fr/viginum/publications)).
[^metah2]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.
[^liar]: Schiff, Schiff et Bueno, [The Liar's Dividend: Can Politicians Claim Misinformation to Evade Accountability?](https://www.cambridge.org/core/journals/american-political-science-review/article/liars-dividend-can-politicians-claim-misinformation-to-evade-accountability/687FEE54DBD7ED0C96D72B26606AA073), *American Political Science Review*, février 2024.

---
