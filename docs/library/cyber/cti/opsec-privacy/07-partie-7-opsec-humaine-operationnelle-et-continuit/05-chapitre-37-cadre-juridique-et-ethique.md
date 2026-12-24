---
title: Chapitre 37 — Cadre juridique et éthique
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 7 — OPSEC humaine, opérationnelle et continuité
  - index.md
---

> **Note** : cette section est informative et générale, pas un avis juridique. Le droit évolue rapidement (Chat Control, AI Act, transpositions diverses). En cas d’enjeu réel, consulter un avocat spécialisé.

## 37.1 Vie privée et CEDH article 8

L’article 8 de la Convention européenne des droits de l’homme garantit le droit au respect de la vie privée et familiale, du domicile et de la correspondance. Restrictions admises sous trois conditions cumulatives :

- **Prévue par la loi**.
- **Légitime** (sécurité nationale, ordre public, etc.).
- **Nécessaire dans une société démocratique** (proportionnée).

Jurisprudence CEDH abondante. Toute mesure de surveillance massive doit passer ce triple test ; trois repères :

- **Big Brother Watch c. Royaume-Uni** (CEDH, 25 mai 2021) : l’interception de masse n’est pas interdite en soi, mais exige des garanties à chaque étape ; le régime britannique ne les avait pas.
- **La Quadrature du Net** (CJUE, 6 octobre 2020) : pas de conservation généralisée des données de connexion, sauf menace grave et actuelle contre la sécurité nationale ; assouplie en 2024 pour les adresses IP.
- **Podchasov c. Russie** (CEDH, 13 février 2024) : obliger une messagerie à affaiblir le chiffrement de tous pour surveiller quelques-uns n’est pas nécessaire dans une société démocratique.

## 37.2 RGPD : droits utilisables

Articles directement utilisables par un individu :

- **Article 15** : droit d’accès. Tu peux demander à tout responsable de traitement quelle donnée il détient sur toi.
- **Article 17** : droit à l’effacement (« droit à l’oubli »).
- **Article 21** : droit d’opposition au traitement.
- **Article 20** : droit à la portabilité.

Réponse due en un mois, prolongeable de deux mois. Le détail des démarches est au Ch 6.

Recours : CNIL (FR), équivalent national (APD en Belgique, AEPD en Espagne, etc.), avec amendes croissantes en cas de violation.

## 37.3 LCEN : chiffrement libre en France

L’article 30 de la loi sur la confiance dans l’économie numérique (LCEN, 2004) consacre la liberté d’usage des moyens de cryptologie en France. Le chiffrement personnel est **légal et libre**. Il peut en revanche alourdir une peine : l’article 132-79 du Code pénal relève le maximum encouru quand un moyen de cryptologie a servi à préparer ou commettre un crime ou un délit, sauf si l’auteur remet les clés.

Limites : obligations de déclaration pour les fournisseurs de moyens de cryptologie ; régime spécifique pour l’exportation ; obligation de déchiffrer sur réquisition judiciaire (cf. 37.5).

**Les tentatives d’accès par la loi, 2025-2026** :

- **Loi « narcotrafic » du 13 juin 2025** : la disposition qui aurait obligé les messageries à donner accès aux échanges chiffrés a été **supprimée** pendant les débats. Le texte autorise en revanche l’activation à distance d’appareils (micro, caméra, localisation) pour la criminalité organisée grave, avec des réserves du Conseil constitutionnel et des professions protégées[^narco-2].
- **Loi « Résilience »** (transposition de NIS 2) : un article protégeant explicitement le chiffrement contre les portes dérobées a été discuté, puis retiré en novembre 2026.

## 37.4 Secret des sources des journalistes

Loi française du 4 janvier 2010 sur la protection du secret des sources : pas d’atteinte au secret des sources sans impératif prépondérant d’intérêt public, et selon procédures strictes.

Règlement (UE) 2024/1083 dit *European Media Freedom Act* (EMFA) : renforcement, harmonisation européenne, encadrement strict de l’usage du spyware contre journalistes, protection des sources, transparence de la propriété des médias. Applicable pour l’essentiel depuis le 8 août 2025. Le texte n’est pas une directive (qui aurait laissé une marge de transposition nationale) mais un règlement directement applicable.

**En pratique** : la protection a des trous. En septembre 2023, la journaliste **Ariane Lavrilleux** a été placée 39 heures en garde à vue et perquisitionnée pour des articles sur une opération militaire en Égypte. Un non-lieu prononcé en octobre 2025 a été **annulé en appel le 8 juillet 2026** et l’instruction rouverte[^lavrilleux]. L’OPSEC technique du journaliste reste un complément indispensable à la protection légale.

## 37.5 Obligation de remettre une convention secrète de déchiffrement

Cas français : l’article 434-15-2 du Code pénal sanctionne le **refus de remettre aux autorités judiciaires une convention secrète de déchiffrement d’un moyen de cryptologie susceptible d’avoir été utilisé pour préparer, faciliter ou commettre un crime ou un délit**. Peines : trois ans d’emprisonnement et 270 000 € d’amende ; aggravées à cinq ans et 450 000 € si le refus a empêché la prévention d’un crime ou délit.

**L’état du droit fin 2026** :

- **Le code d’un téléphone peut entrer dans ce délit.** L’assemblée plénière de la Cour de cassation l’a jugé le 7 novembre 2022 (n° 21-83.146) : le code de déverrouillage est une « convention de déchiffrement » **si** le téléphone est équipé d’un moyen de cryptologie et que le code permet de mettre au clair des données chiffrées.
- **Ce n’est pas automatique.** Le 14 avril 2026 (n° 25-86.258), la chambre criminelle a cassé une condamnation parce que les juges n’avaient pas vérifié ces deux points[^crim2026].
- **Conditions** : enquête en cours, demande émanant d’une autorité judiciaire ou d’un enquêteur sous son contrôle, personne avertie que le refus est un délit, soupçon que le moyen de cryptologie a servi à l’infraction.
- **Conseil constitutionnel** : texte conforme (décision n° 2018-696 QPC du 30 mars 2018).
- **CEDH** : dans *Minteh c. France* (décision du 19 mai 2026), la Cour a déclaré la requête irrecevable. Le droit de ne pas s’auto-incriminer ne couvre pas des données qui existent indépendamment de la volonté de la personne ; la question de la vie privée n’a pas été tranchée[^minteh].
- **Exploiter un téléphone** est une mesure distincte, elle aussi encadrée et contestable. C’est un point à soulever avec l’avocat.

**Cas comparés** :

- **Royaume-Uni** : RIPA section 49 prévoit une obligation équivalente (jusqu’à deux ans de prison pour refus, cinq ans pour sécurité nationale ou pédocriminalité).
- **États-Unis** : le Cinquième Amendement protège contre l’auto-incrimination forcée ; la jurisprudence sur l’usage forcé de la biométrie par rapport au code mémoire mémorisé reste mouvante (plusieurs décisions divergentes selon circuits fédéraux).
- **Suisse** : pas d’obligation équivalente à 434-15-2 ; un prévenu n’a pas à collaborer.
- **Belgique** : l’obligation existe aussi ; un juge d’instruction peut ordonner de donner un code, et le refus est puni. La Cour constitutionnelle l’a validé en 2020. Léa et ses sources belges sont donc concernées.

**Implication pratique** : il ne revient pas à ce cours de recommander une attitude (refuser ou non) face à une demande de communication d’une convention de déchiffrement, ni d’évaluer ce qui constitue ou non une telle convention dans un cas concret. Ces questions relèvent d’une analyse juridique individuelle. **Si tu es confronté à une telle demande, la seule action raisonnable est de consulter immédiatement un avocat spécialisé** (droit pénal, droit numérique, ou droit de la presse selon contexte). Refus mal calibré comme communication imprudente peuvent l’un et l’autre aggraver la situation.

Au plan opérationnel préventif, en revanche, ce cours observe que :

- Le code utilisateur **mémorisé** (non biométrique) est structurellement plus difficile à obtenir d’une personne sous contrainte qu’une empreinte digitale ou un visage qui peuvent être utilisés sans coopération active.
- L’état BFU (cf. Ch 12.8) protège les données mieux que l’état AFU contre les outils forensics commerciaux, indépendamment de la question juridique.
- **Ne rien effacer une fois la procédure engagée.** Détruire ou altérer une preuve est un délit distinct (art. 434-4 du Code pénal). L’effacement automatique se règle avant, pour tout le monde, comme une habitude.

## 37.6 Sapin II : lanceurs d’alerte en France

Loi Sapin II (2016), modifiée par la loi du 21 mars 2022 transposant la directive UE 2019/1937.

Protection accordée aux personnes signalant des faits :

- **Crimes ou délits**.
- **Violations graves de la loi**.
- **Menaces ou préjudices** pour l’intérêt général.

Procédure :

1. **Signalement interne**, si la personne pense que ce sera efficace et sans représailles. **Ce n’est plus une étape obligatoire** depuis le 1er septembre 2022.
1. **Signalement externe**, directement si l’on préfère : autorité compétente désignée par décret, Défenseur des droits, justice.
1. **Divulgation publique**, dont la presse : protégée seulement dans trois cas. Pas de réponse appropriée après un signalement externe dans les délais ; danger grave et imminent, ou danger imminent ou manifeste pour l’intérêt général s’il s’agit d’informations obtenues dans le cadre professionnel ; risque de représailles ou de preuves détruites si l’on passe par l’autorité.

Protections : nullité des représailles, irresponsabilité civile et pénale pour les informations signalées de bonne foi et sans contrepartie financière, confidentialité de l’identité, protection étendue aux proches et aux facilitateurs. Le Défenseur des droits peut **certifier** la qualité de lanceur d’alerte. Le secret de la défense nationale, le secret médical et le secret de l’avocat restent **exclus**.

**Limite** : les sanctions effectives contre représailles restent partielles. Beaucoup de lanceurs d’alerte ont payé un prix professionnel et personnel important malgré la loi. **Avant d’écrire à un journaliste**, consulter la Maison des Lanceurs d’Alerte ou un avocat : l’ordre des étapes décide de la protection.

## 37.7 Anti-doxxing

En France, plusieurs qualifications mobilisables :

- **Atteinte à la vie privée** (art. 226-1 CP).
- **Divulgation d’informations dans le but de nuire** (art. 223-1-1 CP, loi du 24 août 2021) : c’est **le** délit de doxxing. Révéler des éléments sur la vie privée, familiale ou professionnelle permettant d’identifier ou de localiser quelqu’un pour l’exposer à un risque direct : 3 ans et 45 000 €. 5 ans et 75 000 € si la victime est mineure, journaliste, élue ou dépositaire de l’autorité publique[^doxx].
- **Harcèlement moral** ou en meute (art. 222-33-2-2 CP).

Signalement PHAROS. Plainte, au commissariat ou au procureur. Référé pour faire retirer le contenu. Numéro 3018 pour le cyberharcèlement.

## 37.8 Chat Control / CSAR : suivi

Cf. Ch 26.12 pour le détail. En résumé, fin décembre 2026 : détection **volontaire** autorisée jusqu’au 3 avril 2028 hors communications chiffrées de bout en bout ; règlement permanent toujours **non adopté** après l’échec des négociations du 8 décembre 2026.

Si la version finale impose un scanning côté client sur l’E2EE, l’impact serait majeur pour la disponibilité de la messagerie E2EE européenne grand public.

## 37.9 AI Act UE

Règlement UE 2024/1689 (« AI Act ») : encadrement de l’IA dans l’UE, appliqué par étapes. Un règlement de simplification de 2026 (dit *omnibus*, 2026/1744) a repoussé une partie des échéances[^aiact]. Pertinence privacy :

- **Article 5** : interdictions, depuis février 2025 (notation sociale, constitution de bases de visages par aspiration d’Internet, certaines reconnaissances biométriques en temps réel par les autorités, avec des exceptions).
- **Article 6+** : systèmes à haut risque, dont certains usages de reconnaissance faciale. Obligations reportées à décembre 2027.
- **Article 50** : transparence, depuis août 2026 : signaler qu’on parle à une IA, signaler les deepfakes. Marquage technique des contenus par les systèmes déjà en service depuis décembre 2026.

Sanctions importantes pour fournisseurs IA.

## 37.10 Comparaison FR / UE / US / UK / CH (synthèse)

|Aspect                  |France           |UE                   |US                   |UK               |Suisse                |
|------------------------|-----------------|---------------------|---------------------|-----------------|----------------------|
|**Chiffrement libre**   |Oui (LCEN 30)    |Oui                  |Oui                  |Oui mais IPA 2016|Oui                   |
|**Obligation clé**      |Oui (434-15-2 CP)|Variable selon l’État|5e amendement, jurisprudence partagée|Oui (RIPA s.49)|Non pour le prévenu|
|**Surveillance massive**|Loi de 2015, étendue en 2021 et 2025|Encadrée (CJUE)|FISA 702, prolongée en décembre 2026|IPA 2016|Loi sur le renseignement, réseau câblé|
|**Anti-doxxing**        |Oui (223-1-1 CP) |Variable national    |Variable selon l’État|Partiel (harcèlement)|Partiel (protection des données)|
|**Lanceurs d’alerte**   |Sapin II / 2022  |Directive 2019/1937  |Patchwork sectoriel  |PIDA 1998        |Pas de loi générale pour le privé|

## 37.11 Cadre éthique du cours

Ce cours forme à des compétences défensives. Il ne couvre pas :

- Attaque, intrusion, exploitation.
- Contournement d’une enquête judiciaire légitime.
- Dissimulation d’activités illicites.
- Doxxing, harcèlement, fraude à pseudonymes.
- Usurpation d’identité.

Le pseudonymat, le chiffrement, l’anonymat sont des droits exercés dans un cadre légal. Leur usage à des fins illicites engage la responsabilité pénale de l’auteur, indépendamment de l’efficacité technique de l’outil.

[^narco-2]: Conseil constitutionnel, [décision n° 2025-885 DC du 12 juin 2025, communiqué](https://www.conseil-constitutionnel.fr/sites/default/files/2025-06/2025-885-dc-cp.pdf).
[^lavrilleux]: Marsactu, [La journaliste marseillaise Ariane Lavrilleux obtient un non-lieu](https://marsactu.fr/bref/la-journaliste-marseillaise-ariane-lavrilleux-obtient-un-non-lieu/), octobre 2025 (avant l’annulation de juillet 2026).
[^crim2026]: Cour de cassation, crim., 14 avril 2026, [n° 25-86.258](https://www.legifrance.gouv.fr/juri/id/JURITEXT000054026374).
[^minteh]: CEDH, [Minteh c. France](https://hudoc.echr.coe.int/fre?i=001-250852), n° 23624/20, décision du 19 mai 2026.
[^doxx]: Cour de cassation, crim., 11 février 2025, [n° 24-82.090](https://www.dalloz-actualite.fr/document/crim-11-fevr-2025-f-b-n-24-82090).
[^aiact]: Orrick, [EU AI Act Update: Digital Omnibus finalizes 8 compliance changes](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes), juillet 2026.

-----
